"""soil 模块:基础土壤理化数据处理与衍生指标。"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from ..utils import safe_div, get_logger

log = get_logger(__name__)

# 常见列别名 -> 标准名
COLUMN_ALIASES = {
    "soc": "SOC", "TC": "TC", "TN": "TN", "TP": "TP", "TS": "TS",
    "ph": "pH", "PH": "pH", "moisture": "Moisture", "MC": "Moisture",
    "ec": "EC", "BD": "BulkDensity",
}


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """重命名常见别名,使列名统一。"""
    out = df.copy()
    out.columns = [COLUMN_ALIASES.get(c, c) for c in out.columns]
    return out


def derive_indices(df: pd.DataFrame) -> pd.DataFrame:
    """从基础参数派生比值指标:C/N、C/P、N/P。"""
    out = df.copy()
    if {"TC", "TN"}.issubset(out.columns):
        out["C_N"] = safe_div(out["TC"], out["TN"])
    if {"SOC", "TN"}.issubset(out.columns) and "C_N" not in out.columns:
        out["C_N"] = safe_div(out["SOC"], out["TN"])
    if {"TC", "TP"}.issubset(out.columns):
        out["C_P"] = safe_div(out["TC"], out["TP"])
    if {"TN", "TP"}.issubset(out.columns):
        out["N_P"] = safe_div(out["TN"], out["TP"])
    if {"SOC", "TC"}.issubset(out.columns):
        out["SOC_TC_ratio"] = safe_div(out["SOC"], out["TC"])
    return out


def soil_summary(
    df: pd.DataFrame,
    metadata: Optional[pd.DataFrame] = None,
    group_col: Optional[str] = None,
) -> pd.DataFrame:
    """合并 metadata 后做简单的列存在性 / 数据范围摘要。"""
    df = normalize_columns(df)
    df = derive_indices(df)
    if metadata is not None and "SampleID" in df.columns and "SampleID" in metadata.columns:
        df = df.merge(metadata, on="SampleID", how="left", suffixes=("", "_meta"))

    rows = []
    for c in df.select_dtypes(include=[np.number]).columns:
        rows.append({
            "variable": c,
            "n": df[c].notna().sum(),
            "n_missing": df[c].isna().sum(),
            "mean": df[c].mean(),
            "min": df[c].min(),
            "max": df[c].max(),
        })
    summary = pd.DataFrame(rows)
    return summary
