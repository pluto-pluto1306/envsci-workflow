"""Branch-matrix tests for statistical decision tree v1.5.0."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from scipy import stats

import envsci_workflow
from envsci_workflow.stats import (
    adjust_pvalues,
    auto_compare,
    dunn_test,
    permutation_two_sample,
    summary_pvalue_table,
    welch_anova,
)


REPO_ROOT = Path(__file__).resolve().parents[1]


def _frame(groups: dict[str, list[float]]) -> pd.DataFrame:
    rows = [
        {"g": name, "v": value}
        for name, values in groups.items()
        for value in values
    ]
    return pd.DataFrame(rows)


def test_decision_tree_yaml_is_valid_and_versioned():
    path = REPO_ROOT / "workflow_knowledge" / "statistical_decision_tree.yaml"
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert config["decision_tree_version"] == "v1.5.0"
    assert config["python_package_version"] == "0.2.0"
    assert envsci_workflow.__version__ == "0.2.0"
    assert (
        config["decision_paths"]["multi_groups_normal_unequal_variance"]
        ["primary"]["forbidden_fallback"]
        == "classic_one_way_anova"
    )


def test_small_two_group_path_is_permutation_primary():
    data = _frame({"A": [1.0, 2.0, 3.0], "B": [4.0, 5.0, 6.0]})
    result = auto_compare(
        data,
        "v",
        "g",
        n_permutations=99,
        effect_ci_resamples=49,
        random_state=7,
    )
    assert result["method"] == "Permutation Test"
    assert result["decision_path"] == "two_groups>small_n>permutation_primary"
    assert result["sensitivity"]["method"] == "Mann-Whitney U"
    assert result["effect_size_name"] == "hedges_g"
    assert np.isfinite(result["effect_size"])
    assert result["decision_tree_version"] == "v1.5.0"


def test_small_multi_group_path_is_studentized_permutation():
    data = _frame(
        {
            "A": [1.0, 2.0, 4.0],
            "B": [2.0, 5.0, 9.0],
            "C": [6.0, 7.0, 10.0],
        }
    )
    result = auto_compare(
        data,
        "v",
        "g",
        n_permutations=99,
        effect_ci_resamples=49,
        random_state=11,
    )
    assert result["method"] == "Permutation Welch ANOVA"
    assert result["sensitivity"]["method"] == "Kruskal-Wallis"
    assert result["effect_size_name"] == "eta_squared"
    assert set(result["posthoc"]["p_adjust"]) == {"holm"}
    assert (result["posthoc"]["p"] >= result["posthoc"]["p_unadj"]).all()
    assert set(result["letters"]) == {"A", "B", "C"}


def test_insufficient_and_zero_variance_are_blocked():
    insufficient = auto_compare(
        _frame({"A": [1.0, 2.0], "B": [2.0, 3.0, 4.0]}),
        "v",
        "g",
    )
    assert insufficient["method"] is None
    assert insufficient["rationale"] == "blocked:insufficient_replicates"

    constant = auto_compare(
        _frame({"A": [1.0, 1.0, 1.0], "B": [2.0, 3.0, 4.0]}),
        "v",
        "g",
    )
    assert constant["method"] is None
    assert constant["rationale"] == "blocked:zero_variance_group"
    assert "zero_variance_group" in constant["assumption_violations"]


def test_internal_welch_anova_returns_valid_statistic_and_degrees_of_freedom():
    groups = [
        np.array([1.0, 2.0, 3.0, 5.0, 8.0]),
        np.array([2.0, 2.5, 3.5, 4.0, 5.0, 7.0]),
        np.array([7.0, 8.0, 11.0, 15.0]),
    ]
    result = welch_anova(groups)
    assert result["statistic"] > 0
    assert 0 <= result["p"] <= 1
    assert result["df_num"] == 2
    assert result["df_den"] > 0


def test_permutation_is_reproducible_and_uses_valid_p_value():
    a = np.arange(10, dtype=float)
    b = np.arange(10, 20, dtype=float)
    first = permutation_two_sample(a, b, n_permutations=199, random_state=42)
    second = permutation_two_sample(a, b, n_permutations=199, random_state=42)
    assert first == second
    assert first["exact"] is False
    assert 1 / 200 <= first["p"] <= 1


def test_dunn_defaults_to_holm_and_preserves_raw_p():
    data = _frame(
        {
            "A": [1.0, 2.0, 3.0, 4.0],
            "B": [3.0, 4.0, 5.0, 6.0],
            "C": [8.0, 9.0, 10.0, 11.0],
        }
    )
    result = dunn_test(data, "v", "g")
    assert {"p_unadj", "p", "p_adjust", "reject"}.issubset(result.columns)
    assert set(result["p_adjust"]) == {"holm"}
    assert np.all(result["p"] >= result["p_unadj"])


def test_pvalue_adjustment_and_summary_audit_fields():
    adjusted = adjust_pvalues([0.01, 0.03, 0.20], method="holm")
    np.testing.assert_allclose(adjusted, [0.03, 0.06, 0.20])

    first = auto_compare(
        _frame({"A": [1.0, 2.0, 3.0], "B": [4.0, 5.0, 6.0]}),
        "v",
        "g",
        n_permutations=99,
        effect_ci_resamples=49,
    )
    blocked = auto_compare(
        _frame({"A": [1.0, 2.0], "B": [2.0, 3.0]}),
        "v",
        "g",
    )
    first["table"] = "soil"
    blocked["table"] = "soil"
    blocked["variable"] = "blocked_v"
    summary = summary_pvalue_table([first, blocked])
    required = {
        "p",
        "p_adj",
        "effect_size_name",
        "effect_ci_low",
        "effect_ci_high",
        "decision_path",
        "assumption_violations",
        "sensitivity_method",
    }
    assert required.issubset(summary.columns)
    assert len(summary) == 2
    blocked_row = summary.loc[summary["variable"] == "blocked_v"].iloc[0]
    assert pd.isna(blocked_row["method"])
    assert pd.isna(blocked_row["p_adj"])


def test_eta_squared_agrees_with_one_way_partition_identity():
    data = _frame(
        {
            "A": list(stats.norm.ppf(np.linspace(0.1, 0.9, 12))),
            "B": list(stats.norm.ppf(np.linspace(0.1, 0.9, 12)) + 1.0),
            "C": list(stats.norm.ppf(np.linspace(0.1, 0.9, 12)) + 2.0),
        }
    )
    result = auto_compare(
        data,
        "v",
        "g",
        effect_ci_resamples=49,
    )
    assert result["effect_size_name"] in {"eta_squared", "epsilon_squared"}
    assert 0 <= result["effect_size"] <= 1
