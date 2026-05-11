"""基础冒烟测试,检查各模块导入与基本功能。"""
from __future__ import annotations

import numpy as np
import pandas as pd

from envsci_workflow.modules import bc_dbc, dom, fticr, soil
from envsci_workflow.multivariate.distance import (
    compute_distance_matrix,
    mantel_test,
    permanova,
)
from envsci_workflow.multivariate.ml import random_forest_regression
from envsci_workflow.multivariate.ordination import run_pca, run_rda
from envsci_workflow.qc import (
    check_missing,
    check_replicates,
    check_sample_id_consistency,
    detect_outliers,
)
from envsci_workflow.stats import (
    auto_compare,
    compact_letter_display,
    descriptive_stats,
    levene_test,
    normality_test,
    summary_pvalue_table,
    two_way_anova,
)


# ---------------------------------------------------------------------------
# 测试用 fixtures
# ---------------------------------------------------------------------------
def _sample_data(seed: int = 0):
    rng = np.random.default_rng(seed)
    meta = pd.DataFrame({
        "SampleID": [f"S{i:02d}" for i in range(1, 13)],
        "Treatment": ["CK"] * 4 + ["T1"] * 4 + ["T2"] * 4,
        "Time": ["D0"] * 6 + ["D30"] * 6,
    })
    soc = pd.DataFrame({
        "SampleID": meta["SampleID"],
        "SOC": rng.normal(20, 1, 12) + np.array([0]*4 + [3]*4 + [-1]*4),
        "TN":  rng.normal(2, 0.2, 12),
    })
    return meta, soc


# ---------------------------------------------------------------------------
# QC
# ---------------------------------------------------------------------------
def test_qc_consistency():
    meta, soc = _sample_data()
    rep = check_sample_id_consistency({"metadata": meta, "soil": soc})
    assert (rep["status"] == "ok").all()


def test_qc_replicates():
    meta, _ = _sample_data()
    rep = check_replicates(meta, ["Treatment"], min_n=3)
    assert rep["sufficient"].all()


def test_qc_missing_outlier():
    _, soc = _sample_data()
    soc2 = soc.copy()
    soc2.loc[0, "SOC"] = np.nan
    soc2.loc[1, "SOC"] = 9999  # 异常值
    miss = check_missing(soc2, exclude=["SampleID"])
    assert miss.loc[miss["column"] == "SOC", "n_missing"].iloc[0] == 1
    out = detect_outliers(soc2, columns=["SOC"], method="iqr")
    assert "S02" in set(out["SampleID"])


# ---------------------------------------------------------------------------
# stats
# ---------------------------------------------------------------------------
def test_descriptive():
    _, soc = _sample_data()
    d = descriptive_stats(soc, columns=["SOC", "TN"])
    assert {"mean", "SD", "SE", "CV(%)"}.issubset(d.columns)
    assert (d["n"] > 0).all()


def test_normality_levene():
    meta, soc = _sample_data()
    df = soc.merge(meta, on="SampleID")
    n = normality_test(df, columns=["SOC"], group_col="Treatment")
    assert "p" in n.columns
    lev = levene_test(df, "SOC", "Treatment")
    assert "equal_var" in lev


def test_auto_compare_two_groups():
    rng = np.random.default_rng(1)
    df = pd.DataFrame({
        "v": np.concatenate([rng.normal(0, 1, 20), rng.normal(2, 1, 20)]),
        "g": ["A"] * 20 + ["B"] * 20,
    })
    res = auto_compare(df, "v", "g")
    assert res["method"] in {"t-test (Student)", "Welch's t-test", "Mann-Whitney U"}
    assert res["p"] < 0.05


def test_auto_compare_multi_groups():
    rng = np.random.default_rng(2)
    df = pd.DataFrame({
        "v": np.concatenate([rng.normal(0, 1, 15), rng.normal(2, 1, 15), rng.normal(4, 1, 15)]),
        "g": ["A"] * 15 + ["B"] * 15 + ["C"] * 15,
    })
    res = auto_compare(df, "v", "g")
    assert res["method"] in {"one-way ANOVA", "Welch ANOVA", "Kruskal-Wallis"}
    assert "letters" in res
    assert set(res["letters"].keys()) == {"A", "B", "C"}


def test_compact_letter_display():
    posthoc = pd.DataFrame({
        "group1": ["A", "A", "B"],
        "group2": ["B", "C", "C"],
        "p":      [0.01, 0.001, 0.5],
    })
    letters = compact_letter_display(posthoc, ["A", "B", "C"])
    assert letters["B"] == letters["C"]  # B 与 C 不显著 -> 共字母
    assert letters["A"] != letters["B"]


def test_two_way_anova():
    rng = np.random.default_rng(3)
    n = 30
    df = pd.DataFrame({
        "v": rng.normal(0, 1, n),
        "A": np.tile(["x", "y"], n // 2),
        "B": np.repeat(["p", "q"], n // 2),
    })
    out = two_way_anova(df, "v", "A", "B")
    assert {"F", "PR(>F)"}.issubset(out.columns)


def test_summary_pvalue_table():
    rng = np.random.default_rng(4)
    df = pd.DataFrame({
        "v": np.concatenate([rng.normal(0, 1, 20), rng.normal(2, 1, 20)]),
        "g": ["A"] * 20 + ["B"] * 20,
    })
    res = auto_compare(df, "v", "g")
    s = summary_pvalue_table([res])
    assert {"variable", "p"}.issubset(s.columns)


# ---------------------------------------------------------------------------
# 专题模块
# ---------------------------------------------------------------------------
def test_soil_indices():
    df = pd.DataFrame({"SampleID": ["A"], "TC": [20.0], "TN": [2.0], "TP": [0.5], "SOC": [18.0]})
    s = soil.derive_indices(soil.normalize_columns(df))
    assert "C_N" in s.columns
    assert abs(s["C_N"].iloc[0] - 10) < 1e-6


def test_dom_parafac():
    pf = pd.DataFrame({"SampleID": ["A", "B"], "FmaxC1": [1.0, 2.0], "FmaxC2": [1.0, 1.0]})
    out = dom.compute_parafac_indices(pf)
    assert "SumFmax" in out.columns
    assert (out["SumFmax"] == out[["FmaxC1", "FmaxC2"]].sum(axis=1)).all()


def test_fticr_indices():
    df = pd.DataFrame({
        "Formula": ["C10H12O5", "C20H30O2N"],
        "C": [10, 20], "H": [12, 30], "O": [5, 2], "N": [0, 1], "S": [0, 0], "P": [0, 0],
    })
    out = fticr.compute_molecular_indices(df)
    assert {"H_C", "O_C", "DBE", "AImod", "NOSC"}.issubset(out.columns)
    out = fticr.classify_chnops(out)
    assert "CHO" in out["element_class"].values
    out = fticr.classify_van_krevelen(out)
    assert "VK_class" in out.columns


def test_bc_dbc():
    df = pd.DataFrame({"SampleID": ["A"], "B3CA": [0.1], "B4CA": [0.2],
                       "B5CA": [0.3], "B6CA": [0.4]})
    out = bc_mod_compute(df)
    assert "BC" in out.columns
    assert "DBC_BC" in out.columns or "DBC_DOC" in out.columns or "B6CA_B5CA" in out.columns


def bc_mod_compute(df):
    return bc_dbc.compute_ratios(
        df,
        soc_series=pd.Series([20.0], index=["A"]),
        doc_series=pd.Series([30.0], index=["A"]),
    )


# ---------------------------------------------------------------------------
# 多变量
# ---------------------------------------------------------------------------
def test_pca_and_rda():
    rng = np.random.default_rng(5)
    df = pd.DataFrame(rng.normal(0, 1, (20, 5)), columns=list("ABCDE"))
    df.insert(0, "SampleID", [f"S{i:02d}" for i in range(20)])
    pca = run_pca(df)
    assert "scores" in pca and pca["scores"].shape[0] == 20
    Y = df.set_index("SampleID")[list("ABC")]
    X = df.set_index("SampleID")[list("DE")]
    rda = run_rda(Y, X)
    assert "site_scores" in rda


def test_distance_mantel_permanova():
    rng = np.random.default_rng(6)
    df = pd.DataFrame(rng.normal(0, 1, (12, 4)), columns=list("ABCD"))
    df.insert(0, "SampleID", [f"S{i:02d}" for i in range(12)])
    D1 = compute_distance_matrix(df, sample_col="SampleID")
    D2 = compute_distance_matrix(df.iloc[:, :3], sample_col="SampleID")
    m = mantel_test(D1, D2, n_permutations=99)
    assert "r" in m and "p" in m
    grouping = ["A"] * 6 + ["B"] * 6
    pna = permanova(D1, grouping, n_permutations=99)
    assert "F" in pna


def test_random_forest():
    rng = np.random.default_rng(7)
    n = 60
    X = pd.DataFrame({
        "x1": rng.normal(0, 1, n),
        "x2": rng.normal(0, 1, n),
    })
    y = 2 * X["x1"] + rng.normal(0, 0.5, n)
    res = random_forest_regression(X, y, cv=3)
    assert "performance" in res
    assert "importance" in res
    assert res["importance"].iloc[0]["feature"] in {"x1", "x2"}


if __name__ == "__main__":
    # 简易自检
    test_qc_consistency()
    test_qc_replicates()
    test_qc_missing_outlier()
    test_descriptive()
    test_normality_levene()
    test_auto_compare_two_groups()
    test_auto_compare_multi_groups()
    test_compact_letter_display()
    test_two_way_anova()
    test_summary_pvalue_table()
    test_soil_indices()
    test_dom_parafac()
    test_fticr_indices()
    test_bc_dbc()
    test_pca_and_rda()
    test_distance_mantel_permanova()
    test_random_forest()
    print("所有冒烟测试通过")
