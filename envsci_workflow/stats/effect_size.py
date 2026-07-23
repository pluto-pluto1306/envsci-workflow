"""Effect sizes and confidence intervals for group-comparison workflows."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

import numpy as np
from scipy import stats


ArrayLike = Sequence[float] | np.ndarray


def _clean(values: ArrayLike) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    return arr[np.isfinite(arr)]


def hedges_g(group1: ArrayLike, group2: ArrayLike) -> float:
    """Bias-corrected standardized mean difference, oriented group1 - group2."""
    a, b = _clean(group1), _clean(group2)
    n1, n2 = len(a), len(b)
    if n1 < 2 or n2 < 2:
        return np.nan
    df = n1 + n2 - 2
    pooled_var = ((n1 - 1) * np.var(a, ddof=1) + (n2 - 1) * np.var(b, ddof=1)) / df
    if pooled_var <= 0 or not np.isfinite(pooled_var):
        return np.nan
    d = (np.mean(a) - np.mean(b)) / np.sqrt(pooled_var)
    correction = 1 - 3 / (4 * df - 1)
    return float(correction * d)


def hedges_g_ci(
    group1: ArrayLike,
    group2: ArrayLike,
    confidence: float = 0.95,
) -> tuple[float, float]:
    """Approximate normal-theory confidence interval for Hedges' g."""
    a, b = _clean(group1), _clean(group2)
    n1, n2 = len(a), len(b)
    g = hedges_g(a, b)
    if n1 < 2 or n2 < 2 or not np.isfinite(g):
        return np.nan, np.nan
    df = n1 + n2 - 2
    correction = 1 - 3 / (4 * df - 1)
    se = correction * np.sqrt((n1 + n2) / (n1 * n2) + g**2 / (2 * df))
    z = stats.norm.ppf(0.5 + confidence / 2)
    return float(g - z * se), float(g + z * se)


def rank_biserial_from_u(u_statistic: float, n1: int, n2: int) -> float:
    """Rank-biserial correlation oriented group1 > group2."""
    if n1 <= 0 or n2 <= 0 or not np.isfinite(u_statistic):
        return np.nan
    return float(2 * u_statistic / (n1 * n2) - 1)


def eta_squared(groups: Sequence[ArrayLike]) -> float:
    """One-way eta-squared; identical to partial eta-squared for one factor."""
    clean_groups = [_clean(group) for group in groups]
    clean_groups = [group for group in clean_groups if len(group)]
    if len(clean_groups) < 2:
        return np.nan
    pooled = np.concatenate(clean_groups)
    grand_mean = np.mean(pooled)
    ss_between = sum(len(group) * (np.mean(group) - grand_mean) ** 2 for group in clean_groups)
    ss_total = np.sum((pooled - grand_mean) ** 2)
    if ss_total <= 0:
        return np.nan
    return float(np.clip(ss_between / ss_total, 0, 1))


def epsilon_squared(kruskal_h: float, groups: Sequence[ArrayLike]) -> float:
    """Bias-reduced epsilon-squared for a Kruskal-Wallis omnibus test."""
    clean_groups = [_clean(group) for group in groups]
    k = len(clean_groups)
    total_n = sum(len(group) for group in clean_groups)
    if k < 2 or total_n <= k or not np.isfinite(kruskal_h):
        return np.nan
    return float(np.clip((kruskal_h - k + 1) / (total_n - k), 0, 1))


def bootstrap_ci(
    groups: Sequence[ArrayLike],
    statistic: Callable[[list[np.ndarray]], float],
    *,
    confidence: float = 0.95,
    n_resamples: int = 999,
    random_state: int | None = 0,
) -> tuple[float, float]:
    """Percentile bootstrap CI using within-group resampling."""
    if n_resamples <= 0:
        return np.nan, np.nan
    clean_groups = [_clean(group) for group in groups]
    if any(len(group) < 2 for group in clean_groups):
        return np.nan, np.nan
    rng = np.random.default_rng(random_state)
    estimates: list[float] = []
    for _ in range(n_resamples):
        resampled = [
            rng.choice(group, size=len(group), replace=True)
            for group in clean_groups
        ]
        try:
            value = float(statistic(resampled))
        except (ValueError, ZeroDivisionError, FloatingPointError):
            continue
        if np.isfinite(value):
            estimates.append(value)
    if len(estimates) < max(20, n_resamples // 5):
        return np.nan, np.nan
    alpha = (1 - confidence) / 2
    low, high = np.quantile(estimates, [alpha, 1 - alpha])
    return float(low), float(high)


def effect_size_for_test(
    method: str | None,
    groups: Sequence[ArrayLike],
    *,
    statistic: float | None = None,
    confidence: float = 0.95,
    n_resamples: int = 999,
    random_state: int | None = 0,
) -> dict[str, Any]:
    """Return a consistent effect-size payload for a selected omnibus test."""
    clean_groups = [_clean(group) for group in groups]
    payload: dict[str, Any] = {
        "effect_size_name": None,
        "effect_size": np.nan,
        "effect_ci_low": np.nan,
        "effect_ci_high": np.nan,
        "effect_ci_method": None,
        "effect_direction": None,
    }
    if not method or len(clean_groups) < 2:
        return payload

    method_lower = method.lower()
    if len(clean_groups) == 2 and "mann-whitney" in method_lower:
        a, b = clean_groups
        u_value = (
            float(statistic)
            if statistic is not None and np.isfinite(statistic)
            else float(stats.mannwhitneyu(a, b, alternative="two-sided").statistic)
        )
        value = rank_biserial_from_u(u_value, len(a), len(b))

        def rank_effect(samples: list[np.ndarray]) -> float:
            u_stat = stats.mannwhitneyu(
                samples[0], samples[1], alternative="two-sided"
            ).statistic
            return rank_biserial_from_u(float(u_stat), len(samples[0]), len(samples[1]))

        low, high = bootstrap_ci(
            clean_groups,
            rank_effect,
            confidence=confidence,
            n_resamples=n_resamples,
            random_state=random_state,
        )
        payload.update(
            effect_size_name="rank_biserial_r",
            effect_size=value,
            effect_ci_low=low,
            effect_ci_high=high,
            effect_ci_method="percentile_bootstrap",
            effect_direction="group1_greater_than_group2",
        )
        return payload

    if len(clean_groups) == 2:
        value = hedges_g(clean_groups[0], clean_groups[1])
        low, high = hedges_g_ci(
            clean_groups[0], clean_groups[1], confidence=confidence
        )
        payload.update(
            effect_size_name="hedges_g",
            effect_size=value,
            effect_ci_low=low,
            effect_ci_high=high,
            effect_ci_method="normal_approximation",
            effect_direction="group1_minus_group2",
        )
        return payload

    if "kruskal" in method_lower:
        h_value = (
            float(statistic)
            if statistic is not None and np.isfinite(statistic)
            else float(stats.kruskal(*clean_groups).statistic)
        )
        value = epsilon_squared(h_value, clean_groups)

        def epsilon_effect(samples: list[np.ndarray]) -> float:
            h_stat = float(stats.kruskal(*samples).statistic)
            return epsilon_squared(h_stat, samples)

        low, high = bootstrap_ci(
            clean_groups,
            epsilon_effect,
            confidence=confidence,
            n_resamples=n_resamples,
            random_state=random_state,
        )
        payload.update(
            effect_size_name="epsilon_squared",
            effect_size=value,
            effect_ci_low=low,
            effect_ci_high=high,
            effect_ci_method="percentile_bootstrap",
        )
        return payload

    value = eta_squared(clean_groups)
    low, high = bootstrap_ci(
        clean_groups,
        eta_squared,
        confidence=confidence,
        n_resamples=n_resamples,
        random_state=random_state,
    )
    payload.update(
        effect_size_name="eta_squared",
        effect_size=value,
        effect_ci_low=low,
        effect_ci_high=high,
        effect_ci_method="percentile_bootstrap",
    )
    return payload
