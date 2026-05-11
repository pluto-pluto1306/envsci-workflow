"""FT-ICR MS 模块:H/C、O/C、DBE、AImod、NOSC、化合物分类、Van Krevelen 图。"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from ..plots import theme  # noqa: F401  应用全局字体/调色板
from ..plots.basic import _save_or_show
from ..plots.theme import get_palette
from ..utils import get_logger, safe_div

log = get_logger(__name__)


REQUIRED = ["C", "H", "O"]
OPTIONAL = ["N", "S", "P"]


# ---------------------------------------------------------------------------
# 分子指标
# ---------------------------------------------------------------------------
def compute_molecular_indices(formula_df: pd.DataFrame) -> pd.DataFrame:
    """对分子式表(列含 C、H、O,可选 N、S、P)计算 H/C、O/C、DBE、AImod、NOSC。"""
    df = formula_df.copy()
    miss = [c for c in REQUIRED if c not in df.columns]
    if miss:
        raise KeyError(f"FT-ICR formula 表缺列: {miss}")
    for c in OPTIONAL:
        if c not in df.columns:
            df[c] = 0
    for c in REQUIRED + OPTIONAL:
        df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)

    df["H_C"] = safe_div(df["H"], df["C"])
    df["O_C"] = safe_div(df["O"], df["C"])
    df["N_C"] = safe_div(df["N"], df["C"])
    df["DBE"] = 1 + (2 * df["C"] - df["H"] + df["N"]) / 2
    # Modified aromaticity index (AImod, Koch & Dittmar 2006/2016)
    num = 1 + df["C"] - 0.5 * df["O"] - df["S"] - 0.5 * (df["H"] + df["N"] + df["P"])
    den = df["C"] - 0.5 * df["O"] - df["N"] - df["S"] - df["P"]
    df["AImod"] = np.where(den > 0, num / den, np.nan)
    # NOSC (LaRowe & Van Cappellen 2011)
    # NOSC = 4 - (4C + H - 3N - 2O - 2S - z) / C, z = 净电荷, 默认 0
    df["NOSC"] = 4 - (4 * df["C"] + df["H"] - 3 * df["N"] - 2 * df["O"] - 2 * df["S"]) / df["C"]
    return df


# ---------------------------------------------------------------------------
# 元素分类 / Van Krevelen 类别
# ---------------------------------------------------------------------------
def classify_chnops(df: pd.DataFrame) -> pd.DataFrame:
    """根据存在的元素分类 CHO / CHON / CHOS / CHOP / CHONS / CHONSP 等。"""
    out = df.copy()

    def _cls(row) -> str:
        present = ["C", "H", "O"]
        for el in ["N", "S", "P"]:
            if row.get(el, 0) > 0:
                present.append(el)
        return "".join(present)

    out["element_class"] = out.apply(_cls, axis=1)
    return out


def classify_van_krevelen(df: pd.DataFrame) -> pd.DataFrame:
    """根据 H/C, O/C, AImod 分类 Van Krevelen 区。"""
    out = df.copy()

    def _vk(row):
        hc, oc = row.get("H_C", np.nan), row.get("O_C", np.nan)
        ai = row.get("AImod", np.nan)
        if pd.isna(hc) or pd.isna(oc):
            return "Unknown"
        if ai >= 0.67:
            return "CondensedAromatic"
        if 0.5 <= ai < 0.67:
            return "PolycyclicAromatic"
        if hc >= 1.5 and oc < 0.3:
            return "Lipid"
        if 1.5 <= hc <= 2.2 and 0.3 <= oc <= 0.67 and row.get("N", 0) > 0:
            return "Protein"
        if 0.7 <= hc < 1.5 and 0.1 <= oc <= 0.67:
            return "Lignin"
        if 0.6 <= hc < 1.5 and 0.55 <= oc <= 0.85:
            return "Tannin"
        if 1.5 <= hc <= 2.4 and oc >= 0.67:
            return "Carbohydrate"
        if hc < 1.5 and oc < 0.1:
            return "UnsaturatedHC"
        return "Other"

    out["VK_class"] = out.apply(_vk, axis=1)
    return out


# ---------------------------------------------------------------------------
# 样品级别统计
# ---------------------------------------------------------------------------
def aggregate_by_sample(
    formula_df: pd.DataFrame,
    intensity_cols: Iterable[str],
    weight_by_intensity: bool = True,
) -> pd.DataFrame:
    """对每个样品(intensity 表的一列)计算加权均值的分子指标 + 类别占比。

    formula_df 行 = 分子式,列 = SampleID 的 intensity 强度(或 0/1 存在矩阵)。
    """
    df = formula_df.copy()
    cols = list(intensity_cols)

    rows = []
    for sid in cols:
        if sid not in df.columns:
            continue
        intens = pd.to_numeric(df[sid], errors="coerce").fillna(0)
        present = intens > 0
        if present.sum() == 0:
            continue
        w = intens if weight_by_intensity else present.astype(float)

        def _wmean(s):
            v = pd.to_numeric(s, errors="coerce")
            mask = present & v.notna()
            if mask.sum() == 0:
                return np.nan
            return float(np.average(v[mask], weights=w[mask]))

        rec = {
            "SampleID": sid,
            "n_formula": int(present.sum()),
            "mean_HC": _wmean(df["H_C"]),
            "mean_OC": _wmean(df["O_C"]),
            "mean_DBE": _wmean(df["DBE"]),
            "mean_AImod": _wmean(df["AImod"]),
            "mean_NOSC": _wmean(df["NOSC"]),
        }

        if "element_class" in df.columns:
            for cls, sub in df[present].groupby("element_class"):
                cls_w = w[sub.index].sum()
                rec[f"pct_{cls}"] = float(cls_w / w[present].sum() * 100)
        if "VK_class" in df.columns:
            for cls, sub in df[present].groupby("VK_class"):
                cls_w = w[sub.index].sum()
                rec[f"pct_VK_{cls}"] = float(cls_w / w[present].sum() * 100)

        rows.append(rec)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# Van Krevelen 图
# ---------------------------------------------------------------------------
def van_krevelen_plot(
    df: pd.DataFrame,
    color_by: Optional[str] = "VK_class",
    size_by: Optional[str] = None,
    title: str = "Van Krevelen plot",
    palette=None,
    figsize: tuple = (7, 6),
    save_path: Optional[str | Path] = None,
):
    """绘制 Van Krevelen 图 (O/C vs H/C),按 VK_class 或元素类别上色。"""
    sub = df.dropna(subset=["O_C", "H_C"]).copy()
    fig, ax = plt.subplots(figsize=figsize)
    if color_by and color_by in sub.columns:
        cats = sub[color_by].astype(str).unique()
        cats = sorted(cats)
        if palette is None or palette == "default":
            cols = get_palette(len(cats))
        elif isinstance(palette, (list, tuple)):
            cols = list(palette) if len(palette) >= len(cats) else get_palette(len(cats))
        else:
            cols = sns.color_palette(palette, n_colors=len(cats))
        for c, col in zip(cats, cols):
            m = sub[color_by].astype(str) == c
            sz = sub.loc[m, size_by].values if size_by in (sub.columns) else 25
            ax.scatter(sub.loc[m, "O_C"], sub.loc[m, "H_C"],
                       c=[col], s=sz, alpha=0.6, edgecolor="none", label=c)
        ax.legend(title=color_by, loc="best", frameon=False, fontsize=8)
    else:
        ax.scatter(sub["O_C"], sub["H_C"], s=15, alpha=0.5, c="steelblue")
    ax.set_xlabel("O/C")
    ax.set_ylabel("H/C")
    ax.set_xlim(0, max(1.5, sub["O_C"].max() * 1.05))
    ax.set_ylim(0, max(2.5, sub["H_C"].max() * 1.05))
    ax.set_title(title)
    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def compute_fticr_pipeline(
    formula_df: pd.DataFrame,
    intensity_cols: Optional[Iterable[str]] = None,
) -> dict:
    """一键计算:分子指标 + 元素 + VK 分类 + 样品级聚合。"""
    df = compute_molecular_indices(formula_df)
    df = classify_chnops(df)
    df = classify_van_krevelen(df)
    sample_summary = pd.DataFrame()
    if intensity_cols:
        sample_summary = aggregate_by_sample(df, intensity_cols)
    return {"formula_indices": df, "sample_summary": sample_summary}
