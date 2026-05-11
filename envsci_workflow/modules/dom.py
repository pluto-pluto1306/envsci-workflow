"""DOM 模块:吸收光谱、稳态荧光、PARAFAC 组分指标计算。

支持的指标
----------
SUVA254, a350, E2/E3, SR (spectral slope ratio),
FI (fluorescence index), HIX (humification index), BIX (biological index),
FmaxC1...FmaxCn, ΣFmax (parafac components)。
"""
from __future__ import annotations

from typing import Iterable, Optional

import numpy as np
import pandas as pd
from scipy.stats import linregress

from ..utils import safe_div, get_logger

log = get_logger(__name__)


# ---------------------------------------------------------------------------
# 工具函数
# ---------------------------------------------------------------------------
def _napierian(absorbance: np.ndarray, path_length_m: float) -> np.ndarray:
    """从十进制吸光度 A 转 Napierian 吸收系数 a (m^-1) = 2.303 * A / L。"""
    return 2.303 * np.asarray(absorbance, dtype=float) / path_length_m


def _interp(wave_arr: np.ndarray, vals_arr: np.ndarray, target: float) -> float:
    """线性插值 - 在波长数组中取 target 点的值。"""
    return float(np.interp(target, wave_arr, vals_arr))


# ---------------------------------------------------------------------------
# 吸收光谱指标
# ---------------------------------------------------------------------------
def compute_absorbance_indices(
    abs_df: pd.DataFrame,
    doc_series: Optional[pd.Series] = None,
    path_length_cm: float = 1.0,
    sample_col: str = "SampleID",
) -> pd.DataFrame:
    """从吸光度宽表计算 SUVA254、a350、E2/E3、SR。

    abs_df: 第一列为 SampleID,其余列为波长 (数值,单位 nm) 的吸光度 A。
    doc_series: index = SampleID,值 = DOC (mg C / L)。
    path_length_cm: 比色皿光程 (cm),默认 1 cm。
    """
    L = path_length_cm / 100.0  # m
    sample_ids = abs_df[sample_col].astype(str).values
    wave_cols = [c for c in abs_df.columns if c != sample_col]
    waves = np.array([float(c) for c in wave_cols])
    order = np.argsort(waves)
    waves = waves[order]
    A = abs_df[wave_cols].values[:, order]

    # 关键波长的吸光度
    A254 = np.array([_interp(waves, row, 254) for row in A])
    A350 = np.array([_interp(waves, row, 350) for row in A])
    A250 = np.array([_interp(waves, row, 250) for row in A])
    A365 = np.array([_interp(waves, row, 365) for row in A])

    # Napierian 吸收系数 (m^-1)
    a254 = _napierian(A254, L)
    a350 = _napierian(A350, L)

    # SUVA254 = A254 / (DOC * L_cm * 100) -> L mg^-1 m^-1
    suva254 = np.full(A.shape[0], np.nan)
    if doc_series is not None:
        doc = pd.Series(doc_series).reindex(sample_ids).astype(float).values
        # SUVA = A254 / (DOC × pathlength_in_m × 100)? 标准定义:
        # SUVA254 (L mg^-1 m^-1) = A254 / (DOC * path_length_m)
        suva254 = safe_div(A254, doc * L)
    else:
        log.warning("缺少 DOC,SUVA254 无法计算")

    # E2/E3 = A250/A365
    e2_e3 = safe_div(A250, A365)

    # SR = S275-295 / S350-400, S 是 ln(a) 对 wave 的线性回归斜率(取负值或绝对值)
    sr = np.full(A.shape[0], np.nan)
    for i, row in enumerate(A):
        a_row = _napierian(row, L)
        # 子区间索引
        m1 = (waves >= 275) & (waves <= 295)
        m2 = (waves >= 350) & (waves <= 400)
        if m1.sum() < 3 or m2.sum() < 3:
            continue
        valid1 = a_row[m1] > 0
        valid2 = a_row[m2] > 0
        if valid1.sum() < 3 or valid2.sum() < 3:
            continue
        x1, y1 = waves[m1][valid1], np.log(a_row[m1][valid1])
        x2, y2 = waves[m2][valid2], np.log(a_row[m2][valid2])
        s1 = abs(linregress(x1, y1).slope)
        s2 = abs(linregress(x2, y2).slope)
        if s2:
            sr[i] = s1 / s2
    return pd.DataFrame({
        sample_col: sample_ids,
        "A254": A254, "A350": A350, "A250": A250, "A365": A365,
        "a254": a254, "a350": a350,
        "SUVA254": suva254, "E2_E3": e2_e3, "SR": sr,
    })


# ---------------------------------------------------------------------------
# 稳态荧光指标 (FI/HIX/BIX)
# ---------------------------------------------------------------------------
def compute_eem_indices(
    eem_long: pd.DataFrame,
    sample_col: str = "SampleID",
    ex_col: str = "Excitation",
    em_col: str = "Emission",
    int_col: str = "Intensity",
) -> pd.DataFrame:
    """从长格式 EEM (SampleID, Ex, Em, Intensity) 计算 FI / HIX / BIX。"""
    out = []
    eem_long[sample_col] = eem_long[sample_col].astype(str)
    for sid, sub in eem_long.groupby(sample_col, dropna=False):
        # FI: Em(470)/Em(520) at Ex=370
        fi = _eem_pick(sub, 370, 470, ex_col, em_col, int_col) / \
             max(_eem_pick(sub, 370, 520, ex_col, em_col, int_col), 1e-12)
        # HIX: ∫(435-480) / ∫(300-345) at Ex=254
        hix = _eem_area(sub, 254, 435, 480, ex_col, em_col, int_col) / \
              max(_eem_area(sub, 254, 300, 345, ex_col, em_col, int_col), 1e-12)
        # BIX: Em(380)/Em(430) at Ex=310
        bix = _eem_pick(sub, 310, 380, ex_col, em_col, int_col) / \
              max(_eem_pick(sub, 310, 430, ex_col, em_col, int_col), 1e-12)
        out.append({sample_col: sid, "FI": fi, "HIX": hix, "BIX": bix})
    return pd.DataFrame(out)


def _eem_pick(sub: pd.DataFrame, ex: float, em: float,
              ex_col: str, em_col: str, int_col: str) -> float:
    """在 EEM 长表中,挑出最近 (ex, em) 的强度。"""
    if sub.empty:
        return np.nan
    d = (sub[ex_col].astype(float) - ex).abs() + (sub[em_col].astype(float) - em).abs()
    return float(sub.loc[d.idxmin(), int_col])


def _eem_area(sub: pd.DataFrame, ex: float, em_lo: float, em_hi: float,
              ex_col: str, em_col: str, int_col: str) -> float:
    """指定 ex 下,em ∈ [em_lo, em_hi] 的强度积分(梯形法)。"""
    s = sub[(sub[ex_col].astype(float) - ex).abs() < 1.5]
    s = s[(s[em_col].astype(float) >= em_lo) & (s[em_col].astype(float) <= em_hi)]
    if len(s) < 2:
        return np.nan
    s = s.sort_values(em_col)
    return float(np.trapz(s[int_col].values, s[em_col].values.astype(float)))


# ---------------------------------------------------------------------------
# 直接消费已有指标 (旁路计算)
# ---------------------------------------------------------------------------
def use_existing_dom_indices(df: pd.DataFrame) -> pd.DataFrame:
    """如果 dom_optics 表已经包含 SUVA254、a350、E2/E3、SR、FI、HIX、BIX,直接挑出来。"""
    keep = ["SampleID", "SUVA254", "a350", "E2_E3", "E2/E3", "SR", "FI", "HIX", "BIX",
            "S275_295", "S350_400"]
    cols = [c for c in keep if c in df.columns]
    out = df[cols].copy() if cols else pd.DataFrame()
    if "E2/E3" in out.columns:
        out = out.rename(columns={"E2/E3": "E2_E3"})
    return out


# ---------------------------------------------------------------------------
# PARAFAC 组分指标
# ---------------------------------------------------------------------------
def compute_parafac_indices(parafac_df: pd.DataFrame, sample_col: str = "SampleID") -> pd.DataFrame:
    """计算每个样品的 ΣFmax 和每个组分的相对贡献。

    parafac_df: SampleID + FmaxC1, FmaxC2, ... 列。"""
    cols = [c for c in parafac_df.columns if c.lower().startswith("fmax")]
    if not cols:
        log.warning("未找到 Fmax 列")
        return parafac_df.copy()
    out = parafac_df[[sample_col, *cols]].copy()
    out["SumFmax"] = out[cols].sum(axis=1, skipna=True)
    for c in cols:
        out[f"{c}_pct"] = out[c] / out["SumFmax"] * 100
    return out


# ---------------------------------------------------------------------------
# 综合接口
# ---------------------------------------------------------------------------
def compute_dom_indices(
    dom_optics: Optional[pd.DataFrame],
    parafac: Optional[pd.DataFrame],
    dissolved_pool: Optional[pd.DataFrame] = None,
) -> pd.DataFrame:
    """从 dom_optics + parafac_components + dissolved_pool 表合并出 DOM 指标主表。"""
    pieces = []
    if dom_optics is not None:
        existing = use_existing_dom_indices(dom_optics)
        if not existing.empty:
            pieces.append(existing)
    if parafac is not None:
        pieces.append(compute_parafac_indices(parafac))
    if dissolved_pool is not None and "SampleID" in dissolved_pool.columns:
        keep = ["SampleID"] + [c for c in ["DOC", "TDN", "DON", "DOP", "NH4", "NO3"]
                               if c in dissolved_pool.columns]
        pieces.append(dissolved_pool[keep])

    if not pieces:
        return pd.DataFrame()
    out = pieces[0]
    for p in pieces[1:]:
        out = out.merge(p, on="SampleID", how="outer")
    return out
