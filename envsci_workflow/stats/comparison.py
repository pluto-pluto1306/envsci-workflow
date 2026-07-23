"""Automatic group comparisons with sample-size-aware statistical decisions."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from itertools import combinations
from math import comb
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats as sps

from ..utils import get_logger, stars
from .effect_size import effect_size_for_test
from .normality import _shapiro, levene_test
from .posthoc import (
    adjust_pvalues,
    compact_letter_display,
    dunn_test,
    games_howell,
    tukey_hsd,
)

log = get_logger(__name__)

DECISION_TREE_VERSION = "v1.5.0"


def _is_normal(series: pd.Series, alpha: float = 0.05) -> bool:
    clean = pd.to_numeric(series, errors="coerce").dropna()
    if len(clean) > 5000:
        _, p_value = sps.normaltest(clean.to_numpy())
        return bool(np.isfinite(p_value) and p_value > alpha)
    _, p_value = _shapiro(series)
    return bool(np.isfinite(p_value) and p_value > alpha)


def _sample_size_tier(ns: list[int]) -> tuple[str, int, int]:
    """Return (tier, min_n, max_n) from per-group sample sizes."""
    min_n, max_n = min(ns), max(ns)
    if min_n >= 10:
        return "adequate", min_n, max_n
    if min_n >= 5:
        return "moderate", min_n, max_n
    if min_n >= 3:
        return "small", min_n, max_n
    return "insufficient", min_n, max_n


def _build_tier_warnings(
    tier: str,
    min_n: int,
    max_n: int,
    any_normal_fail: bool,
) -> list[str]:
    warnings: list[str] = []
    if tier == "small":
        warnings.append(
            "small_n: normality tests have very low power; the primary method "
            "does not switch on Shapiro-Wilk alone"
        )
        warnings.append(
            "small_n_ci: confidence intervals are unstable and must be reported "
            "with the raw observations"
        )
    elif tier == "moderate" and any_normal_fail:
        warnings.append(
            "moderate_n: inspect residual and Q-Q diagnostics because "
            "Shapiro-Wilk may have limited power"
        )
    if max_n / min_n > 2:
        warnings.append(
            f"unequal_n: max_n/min_n={max_n / min_n:.2f}>2; interpret "
            "homogeneity tests and unbalanced contrasts cautiously"
        )
    return warnings


def _welch_t_df(a: np.ndarray, b: np.ndarray) -> float:
    v1, v2 = np.var(a, ddof=1), np.var(b, ddof=1)
    n1, n2 = len(a), len(b)
    numerator = (v1 / n1 + v2 / n2) ** 2
    denominator = (v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1)
    return float(numerator / denominator) if denominator > 0 else np.nan


def welch_anova(groups: Sequence[np.ndarray]) -> dict[str, float]:
    """Welch's one-way ANOVA without an optional third-party dependency."""
    clean = [np.asarray(group, dtype=float) for group in groups]
    clean = [group[np.isfinite(group)] for group in clean]
    if len(clean) < 2 or any(len(group) < 2 for group in clean):
        raise ValueError("Welch ANOVA requires at least two groups with n>=2")

    ns = np.asarray([len(group) for group in clean], dtype=float)
    variances = np.asarray([np.var(group, ddof=1) for group in clean], dtype=float)
    means = np.asarray([np.mean(group) for group in clean], dtype=float)
    if np.any(~np.isfinite(variances)) or np.any(variances <= 0):
        raise ValueError("Welch ANOVA is undefined for a zero-variance group")

    weights = ns / variances
    weight_sum = np.sum(weights)
    weighted_mean = np.sum(weights * means) / weight_sum
    k = len(clean)
    df_num = float(k - 1)
    correction_sum = np.sum((1 - weights / weight_sum) ** 2 / (ns - 1))
    denominator_correction = 1 + 2 * (k - 2) * correction_sum / (k**2 - 1)
    f_stat = (
        np.sum(weights * (means - weighted_mean) ** 2)
        / df_num
        / denominator_correction
    )
    df_den = float((k**2 - 1) / (3 * correction_sum))
    p_value = float(sps.f.sf(f_stat, df_num, df_den))
    return {
        "statistic": float(f_stat),
        "p": p_value,
        "df_num": df_num,
        "df_den": df_den,
    }


def permutation_two_sample(
    a: np.ndarray,
    b: np.ndarray,
    n_permutations: int = 9999,
    statistic: str = "mean_diff",
    random_state: int | np.random.Generator | None = 0,
) -> dict[str, Any]:
    """Two-sided independent-sample permutation test of the mean difference."""
    if statistic != "mean_diff":
        raise ValueError("Only statistic='mean_diff' is supported")
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    if len(a) == 0 or len(b) == 0:
        raise ValueError("Both groups must contain finite values")

    observed = float(np.mean(a) - np.mean(b))
    pooled = np.concatenate([a, b])
    n_a = len(a)
    n_total = len(pooled)
    n_combinations = comb(n_total, n_a)
    exact = n_combinations <= n_permutations

    if exact:
        all_indices = set(range(n_total))
        exceedances = 0
        for selected in combinations(range(n_total), n_a):
            selected_set = set(selected)
            perm_a = pooled[list(selected)]
            perm_b = pooled[list(all_indices - selected_set)]
            difference = float(np.mean(perm_a) - np.mean(perm_b))
            exceedances += abs(difference) >= abs(observed)
        p_value = exceedances / n_combinations
        n_used = int(n_combinations)
    else:
        rng = np.random.default_rng(random_state)
        exceedances = 0
        for _ in range(n_permutations):
            permuted = rng.permutation(pooled)
            difference = float(
                np.mean(permuted[:n_a]) - np.mean(permuted[n_a:])
            )
            exceedances += abs(difference) >= abs(observed)
        p_value = (exceedances + 1) / (n_permutations + 1)
        n_used = n_permutations

    return {
        "mean_diff": observed,
        "statistic": observed,
        "p": float(p_value),
        "n_permutations": n_used,
        "exact": exact,
        "random_state": random_state if isinstance(random_state, int) else None,
    }


def permutation_welch_anova(
    groups: Sequence[np.ndarray],
    n_permutations: int = 9999,
    random_state: int | np.random.Generator | None = 0,
) -> dict[str, Any]:
    """Monte Carlo permutation test using Welch's studentized F statistic."""
    clean = [np.asarray(group, dtype=float) for group in groups]
    clean = [group[np.isfinite(group)] for group in clean]
    observed = welch_anova(clean)
    pooled = np.concatenate(clean)
    sizes = [len(group) for group in clean]
    rng = np.random.default_rng(random_state)
    exceedances = 0
    valid = 0

    for _ in range(n_permutations):
        shuffled = rng.permutation(pooled)
        permuted_groups: list[np.ndarray] = []
        start = 0
        for size in sizes:
            permuted_groups.append(shuffled[start : start + size])
            start += size
        try:
            permuted = welch_anova(permuted_groups)
        except ValueError:
            continue
        valid += 1
        exceedances += permuted["statistic"] >= observed["statistic"]

    if valid == 0:
        raise ValueError("No valid permutations were available")
    return {
        **observed,
        "p": float((exceedances + 1) / (valid + 1)),
        "n_permutations": valid,
        "exact": False,
        "random_state": random_state if isinstance(random_state, int) else None,
    }


def _blocked_result(
    base_result: dict[str, Any],
    rationale: str,
    warning: str,
    *,
    violations: list[str],
) -> dict[str, Any]:
    return {
        **base_result,
        "method": None,
        "statistic": np.nan,
        "p": np.nan,
        "stars": "",
        "df_num": np.nan,
        "df_den": np.nan,
        "all_normal": np.nan,
        "equal_var": np.nan,
        "rationale": rationale,
        "decision_path": rationale,
        "assumption_violations": violations,
        "tier_warnings": [warning],
        "posthoc": pd.DataFrame(),
        "letters": {},
        "sensitivity": None,
        **effect_size_for_test(None, []),
    }


def auto_compare(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    alpha: float = 0.05,
    do_posthoc: bool = True,
    sample_size_stratify: bool = True,
    *,
    n_permutations: int = 9999,
    effect_ci_resamples: int = 999,
    random_state: int | np.random.Generator | None = 0,
    p_adjust: str = "holm",
) -> dict[str, Any]:
    """Select and run a documented group-comparison path.

    The minimum per-group sample size determines the evidence tier. At n=3-4,
    permutation tests are primary and Shapiro-Wilk is diagnostic only. Every
    successful comparison includes an effect size and confidence interval.
    """
    sub = df[[value_col, group_col]].copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    grouped = list(sub.groupby(group_col, dropna=False))
    groups = [group[value_col].to_numpy(dtype=float) for _, group in grouped]
    group_names = [str(name) for name, _ in grouped]
    n_groups = len(groups)

    if n_groups < 2:
        return _blocked_result(
            {
                "variable": value_col,
                "group_col": group_col,
                "n_groups": n_groups,
                "sample_size_tier": "insufficient",
                "min_n": min((len(group) for group in groups), default=0),
                "max_n": max((len(group) for group in groups), default=0),
                "decision_tree_version": DECISION_TREE_VERSION,
            },
            "blocked:n_groups<2",
            "At least two groups are required",
            violations=["n_groups_lt_2"],
        )

    ns = [len(group) for group in groups]
    tier, min_n, max_n = _sample_size_tier(ns)
    base_result: dict[str, Any] = {
        "variable": value_col,
        "group_col": group_col,
        "n_groups": n_groups,
        "sample_size_tier": tier,
        "min_n": min_n,
        "max_n": max_n,
        "decision_tree_version": DECISION_TREE_VERSION,
        "sample_size_stratify": sample_size_stratify,
    }
    if tier == "insufficient":
        return _blocked_result(
            base_result,
            "blocked:insufficient_replicates",
            "insufficient: min_n<3; group comparison blocked",
            violations=["min_n_lt_3"],
        )

    constant_groups = [
        group_names[index]
        for index, group in enumerate(groups)
        if np.unique(group).size < 2
    ]
    if constant_groups:
        return _blocked_result(
            base_result,
            "blocked:zero_variance_group",
            "zero_variance: inference blocked for constant group(s): "
            + ", ".join(constant_groups),
            violations=["zero_variance_group"],
        )

    normals = [_is_normal(pd.Series(group), alpha) for group in groups]
    all_normal = all(normals)
    any_normal_fail = not all_normal
    lev = levene_test(sub, value_col, group_col, alpha=alpha)
    equal_var = bool(lev["equal_var"]) if pd.notna(lev["equal_var"]) else False
    violations: list[str] = []
    if tier == "small":
        violations.append("small_sample")
    if any_normal_fail:
        violations.append("non_normal_diagnostic")
    if not equal_var:
        violations.append("unequal_variance")
    if max_n / min_n > 2:
        violations.append("strongly_unequal_n")

    posthoc = pd.DataFrame()
    letters: dict[str, str] = {}
    sensitivity: dict[str, Any] | None = None
    method = ""
    statistic_value = np.nan
    p_value = np.nan
    df_num = np.nan
    df_den = np.nan
    rationale = ""

    if n_groups == 2:
        a, b = groups
        if tier == "small" and sample_size_stratify:
            perm = permutation_two_sample(
                a,
                b,
                n_permutations=n_permutations,
                random_state=random_state,
            )
            method = "Permutation Test"
            statistic_value = perm["statistic"]
            p_value = perm["p"]
            rationale = "two_groups>small_n>permutation_primary"
            u_stat, u_p = sps.mannwhitneyu(a, b, alternative="two-sided")
            sensitivity = {
                "method": "Mann-Whitney U",
                "statistic": float(u_stat),
                "p": float(u_p),
                "stars": stars(float(u_p)),
            }
        elif all_normal and equal_var:
            statistic_value, p_value = sps.ttest_ind(a, b, equal_var=True)
            method = "t-test (Student)"
            df_num = float(len(a) + len(b) - 2)
            rationale = "two_groups>normal_diagnostic>equal_variance>student_t"
        elif all_normal:
            statistic_value, p_value = sps.ttest_ind(a, b, equal_var=False)
            method = "Welch's t-test"
            df_num = _welch_t_df(a, b)
            rationale = "two_groups>normal_diagnostic>unequal_variance>welch_t"
        else:
            statistic_value, p_value = sps.mannwhitneyu(
                a, b, alternative="two-sided"
            )
            method = "Mann-Whitney U"
            rationale = "two_groups>non_normal_diagnostic>mann_whitney"
            if tier == "moderate":
                perm = permutation_two_sample(
                    a,
                    b,
                    n_permutations=n_permutations,
                    random_state=random_state,
                )
                sensitivity = {
                    "method": "Permutation Test",
                    "statistic": perm["statistic"],
                    "p": perm["p"],
                    "stars": stars(perm["p"]),
                    "n_permutations": perm["n_permutations"],
                    "exact": perm["exact"],
                }
    else:
        if tier == "small" and sample_size_stratify:
            perm = permutation_welch_anova(
                groups,
                n_permutations=n_permutations,
                random_state=random_state,
            )
            method = "Permutation Welch ANOVA"
            statistic_value = perm["statistic"]
            p_value = perm["p"]
            df_num, df_den = perm["df_num"], perm["df_den"]
            rationale = "multi_group>small_n>studentized_permutation_primary"
            h_stat, h_p = sps.kruskal(*groups)
            sensitivity = {
                "method": "Kruskal-Wallis",
                "statistic": float(h_stat),
                "p": float(h_p),
                "stars": stars(float(h_p)),
            }
            if do_posthoc:
                posthoc = dunn_test(
                    sub, value_col, group_col, p_adjust=p_adjust
                )
        elif all_normal and equal_var:
            statistic_value, p_value = sps.f_oneway(*groups)
            method = "one-way ANOVA"
            df_num = float(n_groups - 1)
            df_den = float(sum(ns) - n_groups)
            rationale = "multi_group>normal_diagnostic>equal_variance>anova"
            if do_posthoc:
                posthoc = tukey_hsd(sub, value_col, group_col)
        elif all_normal:
            welch = welch_anova(groups)
            method = "Welch ANOVA"
            statistic_value = welch["statistic"]
            p_value = welch["p"]
            df_num, df_den = welch["df_num"], welch["df_den"]
            rationale = "multi_group>normal_diagnostic>unequal_variance>welch_anova"
            if do_posthoc:
                posthoc = games_howell(sub, value_col, group_col)
        else:
            statistic_value, p_value = sps.kruskal(*groups)
            method = "Kruskal-Wallis"
            df_num = float(n_groups - 1)
            rationale = "multi_group>non_normal_diagnostic>kruskal_wallis"
            if do_posthoc:
                posthoc = dunn_test(
                    sub, value_col, group_col, p_adjust=p_adjust
                )
            if tier == "moderate":
                perm = permutation_welch_anova(
                    groups,
                    n_permutations=n_permutations,
                    random_state=random_state,
                )
                sensitivity = {
                    "method": "Permutation Welch ANOVA",
                    "statistic": perm["statistic"],
                    "p": perm["p"],
                    "stars": stars(perm["p"]),
                    "n_permutations": perm["n_permutations"],
                }

        if do_posthoc and not posthoc.empty:
            letters = compact_letter_display(posthoc, group_names, alpha=alpha)

    statistic_value = float(statistic_value)
    p_value = float(p_value)
    effect = effect_size_for_test(
        method,
        groups,
        statistic=statistic_value,
        n_resamples=effect_ci_resamples,
        random_state=random_state if isinstance(random_state, int) else None,
    )
    tier_warnings = _build_tier_warnings(
        tier, min_n, max_n, any_normal_fail
    )
    return {
        **base_result,
        "method": method,
        "statistic": statistic_value,
        "p": p_value,
        "stars": stars(p_value),
        "df_num": df_num,
        "df_den": df_den,
        "all_normal": all_normal,
        "equal_var": equal_var,
        "levene_p": lev.get("p"),
        "rationale": rationale,
        "decision_path": rationale,
        "assumption_violations": violations,
        "tier_warnings": tier_warnings,
        "posthoc": posthoc,
        "letters": letters,
        "sensitivity": sensitivity,
        **effect,
    }


def two_way_anova(
    df: pd.DataFrame,
    value_col: str,
    factor_a: str,
    factor_b: str,
    interaction: bool = True,
) -> pd.DataFrame:
    """Two-factor type-II ANOVA using statsmodels."""
    import statsmodels.api as sm
    from statsmodels.formula.api import ols

    sub = df[[value_col, factor_a, factor_b]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    formula = f"Q('{value_col}') ~ C(Q('{factor_a}')) + C(Q('{factor_b}'))"
    if interaction:
        formula += f" + C(Q('{factor_a}')):C(Q('{factor_b}'))"
    model = ols(formula, data=sub).fit()
    table = sm.stats.anova_lm(model, typ=2)
    table = table.reset_index().rename(columns={"index": "term"})
    if "PR(>F)" in table.columns:
        table["stars"] = table["PR(>F)"].apply(stars)
    table["value_col"] = value_col
    table["factor_a"] = factor_a
    table["factor_b"] = factor_b
    return table


def summary_pvalue_table(
    results: Iterable[dict[str, Any]],
    *,
    p_adjust: str = "holm",
) -> pd.DataFrame:
    """Combine comparisons and control multiplicity within each source table."""
    rows: list[dict[str, Any]] = []
    for result in results:
        sensitivity = result.get("sensitivity") or {}
        rows.append(
            {
                "table": result.get("table"),
                "variable": result.get("variable"),
                "group_col": result.get("group_col"),
                "method": result.get("method"),
                "n_groups": result.get("n_groups"),
                "sample_size_tier": result.get("sample_size_tier"),
                "min_n": result.get("min_n"),
                "max_n": result.get("max_n"),
                "statistic": result.get("statistic"),
                "df_num": result.get("df_num"),
                "df_den": result.get("df_den"),
                "p": result.get("p"),
                "stars": result.get("stars"),
                "effect_size_name": result.get("effect_size_name"),
                "effect_size": result.get("effect_size"),
                "effect_ci_low": result.get("effect_ci_low"),
                "effect_ci_high": result.get("effect_ci_high"),
                "effect_ci_method": result.get("effect_ci_method"),
                "all_normal": result.get("all_normal"),
                "equal_var": result.get("equal_var"),
                "levene_p": result.get("levene_p"),
                "decision_tree_version": result.get("decision_tree_version"),
                "decision_path": result.get("decision_path"),
                "assumption_violations": ";".join(
                    result.get("assumption_violations") or []
                ),
                "tier_warnings": ";".join(result.get("tier_warnings") or []),
                "sensitivity_method": sensitivity.get("method"),
                "sensitivity_p": sensitivity.get("p"),
                "letters": ";".join(
                    f"{key}={value}"
                    for key, value in (result.get("letters") or {}).items()
                ),
            }
        )

    summary = pd.DataFrame(rows)
    if summary.empty:
        return summary
    summary["p_adj"] = np.nan
    summary["multiplicity_family"] = None
    family_cols = ["table"] if "table" in summary and summary["table"].notna().any() else []
    families = summary.groupby(family_cols, dropna=False) if family_cols else [(None, summary)]
    for family_name, family in families:
        valid = pd.to_numeric(family["p"], errors="coerce").notna()
        if not valid.any():
            continue
        adjusted = adjust_pvalues(
            family.loc[valid, "p"].to_numpy(dtype=float), method=p_adjust
        )
        summary.loc[family.index[valid], "p_adj"] = adjusted
        family_label = family_name[0] if isinstance(family_name, tuple) else family_name
        summary.loc[family.index, "multiplicity_family"] = (
            str(family_label) if family_cols else "all_comparisons"
        )
    summary["p_adjust"] = p_adjust
    summary["stars_adj"] = summary["p_adj"].apply(
        lambda value: stars(value) if pd.notna(value) else ""
    )
    summary["reject_adj"] = summary["p_adj"] < 0.05
    return summary
