"""BC / DBC 模块:黑碳与溶解态黑碳指标计算。

支持
----
BC, DBC, BC/SOC, DBC/DOC, DBC/BC, DBC/SOC, B6CA/B5CA。"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from ..utils import get_logger, safe_div

log = get_logger(__name__)


def normalize_bpca_columns(df: pd.DataFrame) -> pd.DataFrame:
    """常见列名别名归一化。"""
    out = df.copy()
    aliases = {
        "B3CA": ["B3", "B3CA_uM", "B3_CA"],
        "B4CA": ["B4", "B4CA_uM", "B4_CA"],
        "B5CA": ["B5", "B5CA_uM", "B5_CA"],
        "B6CA": ["B6", "B6CA_uM", "B6_CA"],
        "BC":   ["BC_mg_g", "BC_mgC_g", "BC_soil"],
        "DBC":  ["DBC_mgL", "DBC_mgC_L", "DBC_dissolved"],
    }
    rename = {}
    for std, alts in aliases.items():
        if std in out.columns:
            continue
        for a in alts:
            if a in out.columns:
                rename[a] = std
                break
    return out.rename(columns=rename)


def compute_bpca_to_bc(
    df: pd.DataFrame,
    coefficient: float = 2.27,
) -> pd.DataFrame:
    """根据 BPCA (B3+B4+B5+B6) 计算 BC / DBC(若没现成列)。

    经典换算:BC = (B3CA + B4CA + B5CA + B6CA) × coefficient (Glaser et al. 1998)。
    DBC 同理,使用同一系数。"""
    out = df.copy()
    bpca_sum_cols = ["B3CA", "B4CA", "B5CA", "B6CA"]
    avail = [c for c in bpca_sum_cols if c in out.columns]
    if avail:
        out["sumBPCA"] = out[avail].sum(axis=1, skipna=True)
    if "BC" not in out.columns and "sumBPCA" in out.columns:
        out["BC"] = out["sumBPCA"] * coefficient
    if "DBC" not in out.columns and "sumBPCA" in out.columns:
        out["DBC"] = out["sumBPCA"] * coefficient
    return out


def compute_ratios(
    bpca_df: pd.DataFrame,
    soc_series: Optional[pd.Series] = None,
    doc_series: Optional[pd.Series] = None,
) -> pd.DataFrame:
    """计算 BC/SOC、DBC/DOC、DBC/BC、DBC/SOC、B6CA/B5CA。

    soc_series / doc_series: pd.Series, index = SampleID。"""
    df = normalize_bpca_columns(bpca_df).copy()
    df = compute_bpca_to_bc(df)
    if "SampleID" in df.columns:
        sid = df["SampleID"].astype(str)
    else:
        sid = pd.Series(np.arange(len(df)).astype(str))

    if soc_series is not None:
        soc = pd.Series(soc_series).reindex(sid).astype(float).values
    else:
        soc = df["SOC"].values if "SOC" in df.columns else np.full(len(df), np.nan)

    if doc_series is not None:
        doc = pd.Series(doc_series).reindex(sid).astype(float).values
    else:
        doc = df["DOC"].values if "DOC" in df.columns else np.full(len(df), np.nan)

    if "BC" in df.columns:
        df["BC_SOC"] = safe_div(df["BC"], soc)
    if "DBC" in df.columns:
        df["DBC_DOC"] = safe_div(df["DBC"], doc)
        df["DBC_SOC"] = safe_div(df["DBC"], soc)
    if "BC" in df.columns and "DBC" in df.columns:
        df["DBC_BC"] = safe_div(df["DBC"], df["BC"])
    if {"B5CA", "B6CA"}.issubset(df.columns):
        df["B6CA_B5CA"] = safe_div(df["B6CA"], df["B5CA"])
    return df


def compute_bc_dbc_pipeline(
    bpca_df: pd.DataFrame,
    basic_soil: Optional[pd.DataFrame] = None,
    dissolved_pool: Optional[pd.DataFrame] = None,
) -> pd.DataFrame:
    """一键流程:BPCA -> BC/DBC -> 比值。"""
    soc_series, doc_series = None, None
    if basic_soil is not None and {"SampleID", "SOC"}.issubset(basic_soil.columns):
        soc_series = basic_soil.set_index("SampleID")["SOC"]
    if dissolved_pool is not None and {"SampleID", "DOC"}.issubset(dissolved_pool.columns):
        doc_series = dissolved_pool.set_index("SampleID")["DOC"]
    return compute_ratios(bpca_df, soc_series=soc_series, doc_series=doc_series)
