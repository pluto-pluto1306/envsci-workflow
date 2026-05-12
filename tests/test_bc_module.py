"""测试 bc_dbc 模块 v1.4.0 新功能:土壤基/碳基 BPCA 分类与计算。"""
import pandas as pd
import numpy as np
from envsci_workflow.modules.bc_dbc import (
    normalize_bpca_columns, _detect_bpca_groups, classify_bpca_columns,
    compute_bpca_to_bc, compute_ratios, compute_bc_dbc_pipeline,
)


def test_bpca_normalize_and_detect():
    bpca = pd.DataFrame({
        "SampleID": ["S01", "S02", "S03", "S04", "S05", "S06"],
        "B3CA":    [4.0, 4.5, 3.8, 5.0, 4.2, 3.9],
        "B4CA":    [1.5, 1.8, 1.3, 2.0, 1.6, 1.4],
        "B5CA":    [2.0, 2.2, 1.9, 2.5, 2.1, 1.8],
        "B6CA":    [3.0, 3.5, 2.8, 4.0, 3.2, 2.6],
        "B3CA-C":  [0.04, 0.045, 0.038, 0.05, 0.042, 0.039],
        "B4CA-C":  [0.015, 0.018, 0.013, 0.02, 0.016, 0.014],
        "B5CA-C":  [0.02, 0.022, 0.019, 0.025, 0.021, 0.018],
        "B6CA-C":  [0.03, 0.035, 0.028, 0.04, 0.032, 0.026],
        "BC-C*2.27": [0.25, 0.27, 0.22, 0.30, 0.26, 0.23],
    })

    # normalize 应把 BC-C*2.27 映射到 BC-C
    df = normalize_bpca_columns(bpca)
    assert "BC-C" in df.columns, f"BC-C*2.27 not mapped, cols={list(df.columns)}"
    assert "B3CA-C" in df.columns
    print("[PASS] normalize_bpca_columns: BC-C*2.27 -> BC-C")

    # _detect_bpca_groups
    groups = _detect_bpca_groups(df)
    assert groups["has_soil"], "should detect soil BPCA"
    assert groups["has_carbon"], "should detect carbon BPCA"
    assert groups["bc_precalc"] == "BC-C", f"bc_precalc={groups['bc_precalc']}"
    assert groups["soil_bpca"] == ["B3CA", "B4CA", "B5CA", "B6CA"]
    assert groups["carbon_bpca"] == ["B3CA-C", "B4CA-C", "B5CA-C", "B6CA-C"]
    print("[PASS] _detect_bpca_groups")

    # classify_bpca_columns
    cls = classify_bpca_columns(df)
    assert len(cls) == 9, f"expected 9 classified cols, got {len(cls)}"
    soil_cls = cls[cls["basis"] == "soil"]
    carbon_cls = cls[cls["basis"] == "carbon"]
    assert len(soil_cls) == 4
    assert len(carbon_cls) == 5  # 4 BPCA + 1 precalc BC
    print("[PASS] classify_bpca_columns")


def test_bpca_to_bc_computation():
    bpca = pd.DataFrame({
        "SampleID": ["S01", "S02"],
        "B3CA":    [4.0, 5.0],
        "B4CA":    [1.5, 2.0],
        "B5CA":    [2.0, 2.5],
        "B6CA":    [3.0, 4.0],
        "B3CA-C":  [0.04, 0.05],
        "B4CA-C":  [0.015, 0.02],
        "B5CA-C":  [0.02, 0.025],
        "B6CA-C":  [0.03, 0.04],
        "BC-C*2.27": [0.25, 0.30],
    })
    df = normalize_bpca_columns(bpca)
    df = compute_bpca_to_bc(df)

    # 土壤基 BC = (4+1.5+2+3)*2.27 = 10.5*2.27 = 23.835
    expected_soil = (4.0 + 1.5 + 2.0 + 3.0) * 2.27
    assert abs(df["BC"].iloc[0] - expected_soil) < 0.01
    print(f"[PASS] BC_soil = {df['BC'].iloc[0]:.2f} (expected {expected_soil:.2f})")

    # BC-C 预计算列应保留
    assert df["BC-C"].iloc[0] == 0.25
    print(f"[PASS] BC-C preserved: {df['BC-C'].iloc[0]}")


def test_ratios_with_carbon_bpca():
    bpca = pd.DataFrame({
        "SampleID": ["S01", "S02", "S03"],
        "B3CA":    [4.0, 5.0, 3.5],
        "B5CA":    [2.0, 2.5, 1.8],
        "B6CA":    [3.0, 4.0, 2.6],
        "B5CA-C":  [0.02, 0.025, 0.018],
        "B6CA-C":  [0.03, 0.04, 0.026],
    })
    soil = pd.DataFrame({
        "SampleID": ["S01", "S02", "S03"],
        "SOC": [20, 24, 18],
    })
    df = compute_ratios(bpca, soc_series=soil.set_index("SampleID")["SOC"])

    # 土壤基比值
    assert "BC_SOC" in df.columns
    assert "B6CA_B5CA" in df.columns
    assert not df["BC_SOC"].isna().all()

    # 碳基比值
    assert "B6CA-C_B5CA-C" in df.columns, f"cols: {list(df.columns)}"
    print(f"[PASS] B6CA-C/B5CA-C = {df['B6CA-C_B5CA-C'].iloc[0]:.3f}")

    # 一致性比值
    assert "BC_soil_over_carbon" in df.columns
    print(f"[PASS] BC_soil_over_carbon = {df['BC_soil_over_carbon'].iloc[0]:.3f}")


def test_pipeline_with_soil_and_carbon():
    bpca = pd.DataFrame({
        "SampleID": ["S01", "S02"],
        "B3CA": [4.0, 5.0], "B5CA": [2.0, 2.5], "B6CA": [3.0, 4.0],
        "B3CA-C": [0.04, 0.05], "B5CA-C": [0.02, 0.025], "B6CA-C": [0.03, 0.04],
    })
    soil = pd.DataFrame({"SampleID": ["S01", "S02"], "SOC": [20, 24]})
    result = compute_bc_dbc_pipeline(bpca, basic_soil=soil)

    print(f"[PASS] Pipeline output cols: {list(result.columns)}")
    assert "BC" in result.columns
    assert "BC_carbon" in result.columns or "BC-C" in result.columns
    assert "BC_SOC" in result.columns
    assert "BC_carbon_SOC" in result.columns
    print(f"  BC = {result['BC'].iloc[0]:.2f}")
    print(f"  BC/SOC = {result['BC_SOC'].iloc[0]:.4f}")


if __name__ == "__main__":
    test_bpca_normalize_and_detect()
    test_bpca_to_bc_computation()
    test_ratios_with_carbon_bpca()
    test_pipeline_with_soil_and_carbon()
    print("\n=== ALL BC MODULE TESTS PASSED ===")
