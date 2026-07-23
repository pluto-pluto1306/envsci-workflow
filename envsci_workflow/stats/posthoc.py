"""Post-hoc comparisons and compact-letter displays."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats as sps


def adjust_pvalues(
    pvalues: Sequence[float] | np.ndarray,
    method: str = "holm",
) -> np.ndarray:
    """Adjust finite p-values while preserving input order and missing values."""
    values = np.asarray(pvalues, dtype=float)
    adjusted = np.full(values.shape, np.nan, dtype=float)
    finite_positions = np.flatnonzero(np.isfinite(values))
    if not len(finite_positions):
        return adjusted
    finite = np.clip(values[finite_positions], 0, 1)
    method = method.lower().replace("-", "_")
    m = len(finite)

    if method in {"none", "raw", "unadjusted"}:
        corrected = finite
    elif method == "bonferroni":
        corrected = np.minimum(finite * m, 1)
    elif method == "holm":
        order = np.argsort(finite)
        ordered = finite[order]
        ordered_adjusted = np.maximum.accumulate(
            ordered * np.arange(m, 0, -1)
        )
        ordered_adjusted = np.minimum(ordered_adjusted, 1)
        corrected = np.empty(m, dtype=float)
        corrected[order] = ordered_adjusted
    elif method in {"fdr_bh", "bh"}:
        order = np.argsort(finite)
        ordered = finite[order]
        ranks = np.arange(1, m + 1)
        ordered_adjusted = ordered * m / ranks
        ordered_adjusted = np.minimum.accumulate(ordered_adjusted[::-1])[::-1]
        ordered_adjusted = np.minimum(ordered_adjusted, 1)
        corrected = np.empty(m, dtype=float)
        corrected[order] = ordered_adjusted
    else:
        raise ValueError(
            "Unsupported p-value adjustment. Use holm, bonferroni, fdr_bh, or none."
        )

    adjusted[finite_positions] = corrected
    return adjusted


def tukey_hsd(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    alpha: float = 0.05,
) -> pd.DataFrame:
    """Tukey HSD pairwise comparisons."""
    from statsmodels.stats.multicomp import pairwise_tukeyhsd

    sub = df[[value_col, group_col]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    result = pairwise_tukeyhsd(
        sub[value_col].to_numpy(),
        sub[group_col].astype(str).to_numpy(),
        alpha=alpha,
    )
    out = pd.DataFrame(
        data=result._results_table.data[1:],
        columns=result._results_table.data[0],
    ).rename(columns={"meandiff": "mean_diff", "p-adj": "p"})
    out["p_unadj"] = out["p"]
    out["statistic"] = np.nan
    out["p_adjust"] = "tukey_familywise"
    out["method"] = "Tukey HSD"
    columns = [
        "group1",
        "group2",
        "mean_diff",
        "statistic",
        "p_unadj",
        "p",
        "reject",
        "p_adjust",
        "method",
    ]
    return out[columns]


def games_howell(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    alpha: float = 0.05,
) -> pd.DataFrame:
    """Games-Howell comparisons, with an internal implementation fallback."""
    sub = df[[value_col, group_col]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    try:
        import pingouin as pg

        pairwise = pg.pairwise_gameshowell(
            data=sub, dv=value_col, between=group_col
        )
        p_values = (
            pairwise["pval"]
            if "pval" in pairwise
            else pairwise["p-corr"]
        )
        out = pd.DataFrame(
            {
                "group1": pairwise["A"].astype(str),
                "group2": pairwise["B"].astype(str),
                "mean_diff": (
                    pairwise["diff"]
                    if "diff" in pairwise
                    else pairwise["mean(A)"] - pairwise["mean(B)"]
                ),
                "statistic": (
                    pairwise["T"]
                    if "T" in pairwise
                    else pairwise.get("t", np.nan)
                ),
                "p_unadj": p_values,
                "p": p_values,
                "reject": p_values < alpha,
                "p_adjust": "games_howell_familywise",
                "method": "Games-Howell",
            }
        )
        return out
    except (ImportError, KeyError, ValueError):
        pass

    groups = {
        str(name): pd.to_numeric(group[value_col], errors="coerce")
        .dropna()
        .to_numpy()
        for name, group in sub.groupby(group_col, dropna=False)
    }
    rows: list[dict[str, object]] = []
    for name_a, name_b in combinations(groups, 2):
        a, b = groups[name_a], groups[name_b]
        n_a, n_b = len(a), len(b)
        if n_a < 2 or n_b < 2:
            continue
        mean_a, mean_b = np.mean(a), np.mean(b)
        var_a, var_b = np.var(a, ddof=1), np.var(b, ddof=1)
        standard_error = np.sqrt(var_a / n_a + var_b / n_b)
        t_stat = (
            (mean_a - mean_b) / standard_error
            if standard_error > 0
            else np.nan
        )
        denominator = (
            (var_a / n_a) ** 2 / (n_a - 1)
            + (var_b / n_b) ** 2 / (n_b - 1)
        )
        df_welch = (
            (var_a / n_a + var_b / n_b) ** 2 / denominator
            if denominator > 0
            else np.nan
        )
        q_stat = abs(t_stat) * np.sqrt(2)
        p_value = float(
            sps.studentized_range.sf(q_stat, len(groups), df_welch)
        )
        rows.append(
            {
                "group1": name_a,
                "group2": name_b,
                "mean_diff": float(mean_a - mean_b),
                "statistic": float(t_stat),
                "p_unadj": p_value,
                "p": p_value,
                "reject": p_value < alpha,
                "p_adjust": "games_howell_familywise",
                "method": "Games-Howell",
            }
        )
    return pd.DataFrame(rows)


def dunn_test(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    p_adjust: str = "holm",
    alpha: float = 0.05,
) -> pd.DataFrame:
    """Dunn rank comparisons with an explicit multiplicity correction."""
    sub = df[[value_col, group_col]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    sub["_rank"] = sps.rankdata(sub[value_col].to_numpy())
    groups = {
        str(name): group
        for name, group in sub.groupby(group_col, dropna=False)
    }
    mean_ranks = {
        name: float(group["_rank"].mean())
        for name, group in groups.items()
    }
    sizes = {name: len(group) for name, group in groups.items()}
    total_n = len(sub)
    rank_counts = sub["_rank"].value_counts()
    ties = ((rank_counts**3 - rank_counts).sum()) / (12 * (total_n - 1))
    variance_factor = total_n * (total_n + 1) / 12 - ties

    rows: list[dict[str, object]] = []
    for name_a, name_b in combinations(groups, 2):
        difference = mean_ranks[name_a] - mean_ranks[name_b]
        standard_error = np.sqrt(
            variance_factor * (1 / sizes[name_a] + 1 / sizes[name_b])
        )
        z_stat = difference / standard_error if standard_error > 0 else np.nan
        p_unadjusted = float(2 * sps.norm.sf(abs(z_stat)))
        rows.append(
            {
                "group1": name_a,
                "group2": name_b,
                "mean_diff": float(difference),
                "statistic": float(z_stat),
                "p_unadj": p_unadjusted,
            }
        )

    out = pd.DataFrame(rows)
    if out.empty:
        return out
    out["p"] = adjust_pvalues(out["p_unadj"].to_numpy(), method=p_adjust)
    out["reject"] = out["p"] < alpha
    out["p_adjust"] = p_adjust
    out["method"] = f"Dunn ({p_adjust})"
    return out


def compact_letter_display(
    posthoc_df: pd.DataFrame,
    groups: Iterable[str],
    alpha: float = 0.05,
    p_col: str = "p",
    g1: str = "group1",
    g2: str = "group2",
) -> dict[str, str]:
    """Create a compact-letter display with an insert-and-absorb algorithm."""
    group_names = [str(group) for group in groups]
    if posthoc_df.empty:
        return {group: "a" for group in group_names}

    pairwise = posthoc_df.copy()
    pairwise[g1] = pairwise[g1].astype(str)
    pairwise[g2] = pairwise[g2].astype(str)
    significant_pairs = [
        frozenset([row[g1], row[g2]])
        for _, row in pairwise.iterrows()
        if pd.notna(row[p_col]) and row[p_col] < alpha
    ]
    columns: list[set[str]] = [set(group_names)]

    for pair in significant_pairs:
        name_a, name_b = list(pair)
        split_columns: list[set[str]] = []
        for column in columns:
            if name_a in column and name_b in column:
                without_a = column - {name_a}
                without_b = column - {name_b}
                if without_a:
                    split_columns.append(without_a)
                if without_b:
                    split_columns.append(without_b)
            else:
                split_columns.append(column)

        kept = [
            candidate
            for index, candidate in enumerate(split_columns)
            if not any(
                index != other_index and candidate < other
                for other_index, other in enumerate(split_columns)
            )
        ]
        seen: set[frozenset[str]] = set()
        columns = []
        for column in kept:
            key = frozenset(column)
            if key and key not in seen:
                seen.add(key)
                columns.append(column)

    columns.sort(key=min)
    display = {group: "" for group in group_names}
    for index, column in enumerate(columns):
        letter = chr(ord("a") + index) if index < 26 else f"L{index}"
        for group in column:
            if group in display:
                display[group] += letter
    return {
        group: letters or "a"
        for group, letters in display.items()
    }
