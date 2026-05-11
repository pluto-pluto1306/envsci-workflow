"""正态性 (Shapiro-Wilk) 与方差齐性 (Levene)。"""
from __future__ import annotations

from typing import Iterable, Optional

import numpy as np
import pandas as pd
from scipy import stats as sps

from ..utils import numeric_columns


def _shapiro(values) -> tuple[float, float]:
    """对一维数据做 Shapiro-Wilk 检验,返回 (W, p);n<3 返回 NaN。"""
    v = pd.Series(values).dropna().astype(float).values
    if v.size < 3:
        return (np.nan, np.nan)
    if v.size > 5000:
        # Shapiro-Wilk 对 n > 5000 可能不可靠,改 Anderson-Darling
        ad = sps.anderson(v, dist="norm")
        # 转 p:近似,Anderson 没有直接 p,这里返回 NaN 表明用其他方法
        return (float(ad.statistic), np.nan)
    w, p = sps.shapiro(v)
    return (float(w), float(p))


def normality_test(
    df: pd.DataFrame,
    columns: Optional[Iterable[str]] = None,
    group_col: Optional[str] = None,
    alpha: float = 0.05,
) -> pd.DataFrame:
    """Shapiro-Wilk 正态性检验。

    返回每个 (变量[, group]) 的 W 统计量、p 值、是否服从正态。"""
    cols = list(columns) if columns else numeric_columns(df, exclude=["SampleID"])
    rows = []
    if group_col and group_col in df.columns:
        for grp, sub in df.groupby(group_col, dropna=False):
            for c in cols:
                if c not in sub.columns:
                    continue
                w, p = _shapiro(sub[c])
                rows.append({"group": grp, "variable": c, "W": w, "p": p,
                             "normal": (p > alpha) if not np.isnan(p) else np.nan})
    else:
        for c in cols:
            w, p = _shapiro(df[c])
            rows.append({"variable": c, "W": w, "p": p,
                         "normal": (p > alpha) if not np.isnan(p) else np.nan})
    return pd.DataFrame(rows)


def levene_test(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    center: str = "median",
    alpha: float = 0.05,
) -> dict:
    """Levene 方差齐性检验 (默认 center='median' = Brown-Forsythe)。"""
    groups = [pd.to_numeric(g[value_col], errors="coerce").dropna().values
              for _, g in df.groupby(group_col, dropna=False)]
    groups = [g for g in groups if g.size >= 2]
    if len(groups) < 2:
        return {"variable": value_col, "group_col": group_col,
                "W": np.nan, "p": np.nan, "equal_var": np.nan, "n_groups": len(groups)}
    w, p = sps.levene(*groups, center=center)
    return {"variable": value_col, "group_col": group_col,
            "W": float(w), "p": float(p),
            "equal_var": bool(p > alpha), "n_groups": len(groups)}


def normality_summary(
    df: pd.DataFrame,
    value_cols: Iterable[str],
    group_col: str,
    alpha: float = 0.05,
) -> pd.DataFrame:
    """对多个变量同时做正态性 + 方差齐性,生成综合摘要。"""
    rows = []
    for c in value_cols:
        norm = normality_test(df, [c], group_col=group_col, alpha=alpha)
        all_normal = norm["normal"].dropna().all() if "normal" in norm else False
        lev = levene_test(df, c, group_col, alpha=alpha)
        rows.append({
            "variable": c,
            "all_normal": bool(all_normal) if not norm["normal"].isna().all() else np.nan,
            "shapiro_min_p": float(norm["p"].min()) if "p" in norm else np.nan,
            "levene_W": lev["W"], "levene_p": lev["p"],
            "equal_var": lev["equal_var"],
            "n_groups": lev["n_groups"],
        })
    return pd.DataFrame(rows)
