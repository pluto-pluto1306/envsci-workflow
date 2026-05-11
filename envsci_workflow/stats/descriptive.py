"""描述统计:mean、SD、SE、CV。"""
from __future__ import annotations

from typing import Iterable, Optional

import numpy as np
import pandas as pd

from ..utils import numeric_columns


def descriptive_stats(
    df: pd.DataFrame,
    columns: Optional[Iterable[str]] = None,
    group_col: Optional[str] = None,
) -> pd.DataFrame:
    """对指定数值列计算 mean、SD、SE、CV、min、max、median、n、n_missing。

    若 group_col 给定,则按组分别计算。"""
    cols = list(columns) if columns else numeric_columns(df, exclude=["SampleID"])

    def _stat(s: pd.Series) -> dict:
        s = pd.to_numeric(s, errors="coerce")
        n = s.notna().sum()
        m = s.mean()
        sd = s.std(ddof=1)
        se = sd / np.sqrt(n) if n else np.nan
        cv = sd / m * 100 if (m not in (0, np.nan) and m != 0 and not np.isnan(m)) else np.nan
        return {
            "n": int(n), "n_missing": int(s.isna().sum()),
            "mean": m, "SD": sd, "SE": se, "CV(%)": cv,
            "median": s.median(), "min": s.min(), "max": s.max(),
            "Q1": s.quantile(0.25), "Q3": s.quantile(0.75),
        }

    rows = []
    if group_col and group_col in df.columns:
        for grp, sub in df.groupby(group_col, dropna=False):
            for c in cols:
                if c not in sub.columns:
                    continue
                rec = {"group": grp, "variable": c, **_stat(sub[c])}
                rows.append(rec)
    else:
        for c in cols:
            rows.append({"variable": c, **_stat(df[c])})
    out = pd.DataFrame(rows)
    return out
