"""BC / DBC 模块:黑碳与溶解态黑碳指标计算。

v1.4.0: 自动区分土壤基(B3CA, B4CA...)和碳基(B3CA-C, B4CA-C...)两套 BPCA,
分别计算 BC_soil 和 BC_carbon 及其比值。
"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from ..utils import get_logger, safe_div

log = get_logger(__name__)

# BPCA 基础列（无 -C 后缀）= 土壤基; 带 -C / _C 后缀 = 碳基
BPCA_BASE = ["B3CA", "B4CA", "B5CA", "B6CA"]

# Glaser 经验系数
DEFAULT_BC_COEFFICIENT = 2.27


def normalize_bpca_columns(df: pd.DataFrame) -> pd.DataFrame:
    """常见列名别名归一化 + 自动识别土壤基/碳基列。

    识别规则:
    - B3CA, B4CA, B5CA, B6CA (及别名) → 土壤基(μmol/g soil)
    - B3CA-C, B3CA_C, B3CAC 等 → 碳基(μmol/g C)
    - BC-C*2.27, BC_carbon 等 → 预计算碳基 BC
    - BC_soil, BC_mg_g 等 → 预计算土壤基 BC
    """
    out = df.copy()
    rename = {}

    # --- 土壤基别名 ---
    soil_aliases = {
        "B3CA": ["B3", "B3CA_uM", "B3_CA", "B3CA_soil"],
        "B4CA": ["B4", "B4CA_uM", "B4_CA", "B4CA_soil"],
        "B5CA": ["B5", "B5CA_uM", "B5_CA", "B5CA_soil"],
        "B6CA": ["B6", "B6CA_uM", "B6_CA", "B6CA_soil"],
        "BC":   ["BC_mg_g", "BC_mgC_g", "BC_soil", "BC_mg_g_soil"],
        "DBC":  ["DBC_mgL", "DBC_mgC_L", "DBC_dissolved"],
    }

    for std, alts in soil_aliases.items():
        if std in out.columns:
            continue
        for a in alts:
            if a in out.columns:
                rename[a] = std
                break

    # --- 碳基 BPCA 别名: B3CA-C, B3CA_C, B3CAC, B3CA_C_gC ---
    carbon_bpca_patterns = {
        "B3CA-C": ["B3CA_C", "B3CAC", "B3CA_C_gC", "B3CA_carbon", "B3_C"],
        "B4CA-C": ["B4CA_C", "B4CAC", "B4CA_C_gC", "B4CA_carbon", "B4_C"],
        "B5CA-C": ["B5CA_C", "B5CAC", "B5CA_C_gC", "B5CA_carbon", "B5_C"],
        "B6CA-C": ["B6CA_C", "B6CAC", "B6CA_C_gC", "B6CA_carbon", "B6_C"],
    }
    for std, alts in carbon_bpca_patterns.items():
        if std in out.columns:
            continue
        for a in alts:
            if a in out.columns:
                rename[a] = std
                break

    # --- 预计算的碳基 BC 别名: BC-C*2.27, BC_carbon 等 ---
    carbon_bc_aliases = {
        "BC-C": ["BC-C*2.27", "BC-C", "BC_carbon", "BC_mg_g_C", "BC_per_gC", "BC_C"],
    }
    for std, alts in carbon_bc_aliases.items():
        if std in out.columns:
            continue
        for a in alts:
            if a in out.columns:
                rename[a] = std
                break

    return out.rename(columns=rename)


def _detect_bpca_groups(df: pd.DataFrame) -> dict:
    """自动检测并分类 BPCA 列。

    Returns
    -------
    dict with keys:
        soil_bpca: list[str] — 土壤基 BPCA 列名
        carbon_bpca: list[str] — 碳基 BPCA 列名
        has_soil: bool
        has_carbon: bool
        bc_precalc: str or None — 预计算的 BC 列名
    """
    cols = df.columns.tolist()

    soil_bpca = [c for c in BPCA_BASE if c in cols]
    carbon_bpca = [c for c in ["B3CA-C", "B4CA-C", "B5CA-C", "B6CA-C"] if c in cols]

    # 如果 carbon_bpca 为空，尝试从列名中自动发现含 "-C" 后缀的 BPCA 列
    if not carbon_bpca:
        for c in cols:
            if c in BPCA_BASE:
                continue
            # 匹配: B3CA-C, B3CA_C, B4CA_C 等
            if any(base in c for base in BPCA_BASE) and ("-C" in c or "_C" in c):
                carbon_bpca.append(c)

    bc_precalc = None
    for candidate in ["BC-C", "BC_carbon", "BC_mg_g_C"]:
        if candidate in cols:
            bc_precalc = candidate
            break
    if bc_precalc is None and "BC" in cols and soil_bpca:
        # 如果 BC 列存在但不确定性质，检查是否有碳基 BPCA
        bc_precalc = "BC"

    return {
        "soil_bpca": soil_bpca,
        "carbon_bpca": carbon_bpca,
        "has_soil": len(soil_bpca) > 0,
        "has_carbon": len(carbon_bpca) > 0,
        "bc_precalc": bc_precalc,
    }


def compute_bpca_to_bc(
    df: pd.DataFrame,
    coefficient: float = DEFAULT_BC_COEFFICIENT,
) -> pd.DataFrame:
    """根据 BPCA 计算 BC / DBC,区分土壤基和碳基。

    土壤基: BC_soil = (B3CA + B4CA + B5CA + B6CA) × coefficient
    碳基:   BC_carbon = (B3CA-C + B4CA-C + B5CA-C + B6CA-C) × coefficient
            或直接使用预计算的 BC-C 列

    如果存在 BC-C 预计算列,优先使用而非重新计算,保留原始列名。
    """
    out = df.copy()
    groups = _detect_bpca_groups(out)

    # --- 土壤基 BC ---
    if groups["has_soil"]:
        avail = groups["soil_bpca"]
        out["sumBPCA_soil"] = out[avail].sum(axis=1, skipna=True)
        if "BC" not in out.columns:
            out["BC"] = out["sumBPCA_soil"] * coefficient
            log.info(f"土壤基 BC 已计算: {avail} × {coefficient}")
        else:
            log.info("土壤基 BC 列已存在,跳过计算")

    # --- 碳基 BC ---
    if groups["has_carbon"]:
        avail = groups["carbon_bpca"]
        out["sumBPCA_carbon"] = out[avail].sum(axis=1, skipna=True)
        bc_carbon_col = "BC_carbon"
        if "BC-C" in out.columns:
            bc_carbon_col = "BC-C"
            log.info(f"碳基 BC: 使用预计算列 'BC-C'")
        elif bc_carbon_col not in out.columns:
            out[bc_carbon_col] = out["sumBPCA_carbon"] * coefficient
            log.info(f"碳基 BC 已计算: {avail} × {coefficient}")
        elif bc_carbon_col in out.columns:
            log.info(f"碳基 BC 列 '{bc_carbon_col}' 已存在,跳过计算")

    # --- 碳基 BC 的土壤归一化(如果同时有 SOC) ---
    # 如果 BC-C 是每克C的值，而 BC 是每克土的值
    # BC_soil_from_carbon = BC-C × SOC (仅在 SOC 可用时)
    if groups["has_soil"] and groups["has_carbon"]:
        if "SOC" in out.columns:
            bc_c_key = "BC-C" if "BC-C" in out.columns else "BC_carbon"
            if bc_c_key in out.columns and "BC_soil_from_carbon" not in out.columns:
                # BC-C 单位: mg-C/g C, SOC 单位: mg-C/g soil → BC_soil = BC-C × SOC/1000
                # 假设 SOC 是 g/kg 或 mg/g... 这里需要确认单位
                # 典型: SOC in mg/g soil, BC-C in mg/g C
                # BC_soil_from_carbon (mg/g soil) = BC-C (mg/g C) × SOC (g C/g soil)
                pass  # 单位转换依赖 variable_dictionary,仅在有明确单位时启用

    return out


def classify_bpca_columns(df: pd.DataFrame) -> pd.DataFrame:
    """数据分析辅助:输出 BPCA 列的分类摘要。

    Returns
    -------
    DataFrame with columns: column, basis, is_bpca, is_precalc_bc
    """
    groups = _detect_bpca_groups(df)
    rows = []
    for c in df.columns:
        if c in groups["soil_bpca"]:
            rows.append({"column": c, "basis": "soil", "is_bpca": True, "is_precalc_bc": False})
        elif c in groups["carbon_bpca"]:
            rows.append({"column": c, "basis": "carbon", "is_bpca": True, "is_precalc_bc": False})
        elif groups["bc_precalc"] and c == groups["bc_precalc"]:
            rows.append({"column": c, "basis": "carbon", "is_bpca": False, "is_precalc_bc": True})
    return pd.DataFrame(rows)


def compute_ratios(
    bpca_df: pd.DataFrame,
    soc_series: Optional[pd.Series] = None,
    doc_series: Optional[pd.Series] = None,
) -> pd.DataFrame:
    """计算所有 BC/DBC 比值,包括土壤基和碳基。

    新增碳基比值:
    - BC_carbon_SOC: 碳基 BC / SOC (当两者单位不同时需换算)
    - B6CA-C_B5CA-C: 碳基 B6CA/B5CA
    """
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

    # --- 土壤基比值 ---
    if "BC" in df.columns:
        df["BC_SOC"] = safe_div(df["BC"], soc)
    if "DBC" in df.columns:
        df["DBC_DOC"] = safe_div(df["DBC"], doc)
        df["DBC_SOC"] = safe_div(df["DBC"], soc)
    if "BC" in df.columns and "DBC" in df.columns:
        df["DBC_BC"] = safe_div(df["DBC"], df["BC"])
    if {"B5CA", "B6CA"}.issubset(df.columns):
        df["B6CA_B5CA"] = safe_div(df["B6CA"], df["B5CA"])

    # --- 碳基比值 ---
    # 优先使用预计算列 BC-C，否则用 BC_carbon
    bc_carbon_col = None
    for c in ["BC-C", "BC_carbon"]:
        if c in df.columns:
            bc_carbon_col = c
            break

    if bc_carbon_col and bc_carbon_col in df.columns:
        df["BC_carbon_SOC"] = safe_div(df[bc_carbon_col], soc)
        if doc is not None:
            df["BC_carbon_DOC"] = safe_div(df[bc_carbon_col], doc)

    # 碳基 B6CA/B5CA
    if {"B5CA-C", "B6CA-C"}.issubset(df.columns):
        df["B6CA-C_B5CA-C"] = safe_div(df["B6CA-C"], df["B5CA-C"])

    # 一致性比值:土壤基 BC / 碳基 BC (反映碳归一化的影响)
    if bc_carbon_col and bc_carbon_col in df.columns and "BC" in df.columns:
        df["BC_soil_over_carbon"] = safe_div(df["BC"], df[bc_carbon_col])

    return df


def compute_bc_dbc_pipeline(
    bpca_df: pd.DataFrame,
    basic_soil: Optional[pd.DataFrame] = None,
    dissolved_pool: Optional[pd.DataFrame] = None,
) -> pd.DataFrame:
    """一键流程:BPCA → BC/DBC → 比值(含土壤基和碳基两套)。

    输入 bpca_df 可包含:
    - B3CA, B4CA, B5CA, B6CA (土壤基, μmol/g soil)
    - B3CA-C, B4CA-C, B5CA-C, B6CA-C (碳基, μmol/g C)
    - BC-C*2.27 / BC-C / BC_soil 等(预计算列)

    输出包含:
    - 土壤基: BC, BC/SOC, B6CA/B5CA
    - 碳基: BC-C(或BC_carbon), BC_carbon/SOC, B6CA-C/B5CA-C
    - DBC 相关: DBC/DOC, DBC/SOC, DBC/BC
    """
    soc_series, doc_series = None, None
    if basic_soil is not None and {"SampleID", "SOC"}.issubset(basic_soil.columns):
        soc_series = basic_soil.set_index("SampleID")["SOC"]
    if dissolved_pool is not None and {"SampleID", "DOC"}.issubset(dissolved_pool.columns):
        doc_series = dissolved_pool.set_index("SampleID")["DOC"]

    # 先做列分类,方便用户了解数据结构
    groups = _detect_bpca_groups(normalize_bpca_columns(bpca_df))
    log.info(
        f"BPCA 列分类: 土壤基 {groups['soil_bpca']}, "
        f"碳基 {groups['carbon_bpca']}, "
        f"预计算BC: {groups['bc_precalc']}"
    )

    return compute_ratios(bpca_df, soc_series=soc_series, doc_series=doc_series)
