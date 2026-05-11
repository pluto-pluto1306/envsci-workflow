"""自动组间比较:t-test / Welch / Mann-Whitney / ANOVA / Welch ANOVA / Kruskal-Wallis / two-way ANOVA。
v1.4.0 新增:样本量分层处理、置换检验。
"""
from __future__ import annotations

from typing import Iterable, Optional
from math import comb

import numpy as np
import pandas as pd
from scipy import stats as sps

from ..utils import get_logger, stars
from .normality import _shapiro, levene_test
from .posthoc import (
    tukey_hsd, games_howell, dunn_test, compact_letter_display,
)

log = get_logger(__name__)


def _is_normal(series: pd.Series, alpha: float = 0.05) -> bool:
    _, p = _shapiro(series)
    return (not np.isnan(p)) and (p > alpha)


def _sample_size_tier(ns: list[int]) -> tuple[str, int, int]:
    """根据每组 n 返回 (tier, min_n, max_n)。"""
    min_n, max_n = min(ns), max(ns)
    if min_n >= 10:
        return "adequate", min_n, max_n
    elif min_n >= 5:
        return "moderate", min_n, max_n
    elif min_n >= 3:
        return "small", min_n, max_n
    else:
        return "insufficient", min_n, max_n


def _build_tier_warnings(
    tier: str, all_normal: bool, equal_var: bool,
    min_n: int, max_n: int, any_normal_fail: bool,
) -> list[str]:
    """根据样本量 tier 和假设检验结果构建警告列表。"""
    warnings = []
    if tier == "small":
        warnings.append(
            "small_n: Shapiro-Wilk unreliable at n<5; "
            "method choice does not depend on normality test alone"
        )
    elif tier == "moderate" and any_normal_fail:
        warnings.append(
            "moderate_n: Shapiro-Wilk may lack power (n<10); "
            "normality assumption should be cross-checked with Q-Q plots"
        )
    if max_n / min_n > 2:
        warnings.append(
            f"unequal_n: max_n/min_n = {max_n/min_n:.1f} > 2; "
            "variance homogeneity test may be insensitive to small groups"
        )
    return warnings


def auto_compare(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    alpha: float = 0.05,
    do_posthoc: bool = True,
    sample_size_stratify: bool = True,
) -> dict:
    """自动选择检验方法 (v1.4.0: 增加样本量分层处理)。

    - 2 组: 正态+方差齐 -> Student t,正态不齐 -> Welch t,非正态 -> Mann-Whitney U
    - >2 组: 正态+方差齐 -> one-way ANOVA + Tukey
              正态+方差不齐 -> Welch ANOVA + Games-Howell
              非正态 -> Kruskal-Wallis + Dunn
    - 小样本(n<5): Shapiro-Wilk 不可靠,默认使用非参数方法,
      同时附加置换检验作为敏感性分析
    - 样本不足(n<3): 阻断分析

    返回 dict: method、stat、p、posthoc(DataFrame)、letters(dict)、rationale、
    sample_size_tier、min_n、max_n、tier_warnings、sensitivity。
    """
    sub = df[[value_col, group_col]].dropna()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    groups = [g[value_col].values for _, g in sub.groupby(group_col, dropna=False)]
    group_names = [str(k) for k, _ in sub.groupby(group_col, dropna=False)]
    n_groups = len(groups)

    if n_groups < 2:
        return {"method": None, "stat": np.nan, "p": np.nan, "rationale": "n_groups<2"}

    # 样本量分层
    ns = [len(g) for g in groups]
    tier, min_n, max_n = _sample_size_tier(ns)

    base_result = {
        "variable": value_col, "group_col": group_col,
        "n_groups": n_groups,
        "sample_size_tier": tier, "min_n": min_n, "max_n": max_n,
    }

    # tier 4: 样本不足,阻断分析
    if tier == "insufficient":
        return {
            **base_result,
            "method": None, "statistic": np.nan, "p": np.nan, "stars": "",
            "all_normal": np.nan, "equal_var": np.nan,
            "rationale": "blocked: insufficient_replicates (min_n<3)",
            "tier_warnings": ["insufficient: min_n<3, group comparison blocked"],
            "posthoc": pd.DataFrame(), "letters": {},
            "sensitivity": None,
        }

    # 正态性 (各组是否都正态)
    normals = [_is_normal(pd.Series(g), alpha) for g in groups]
    all_normal = all(normals)
    any_normal_fail = any(not n for n in normals)

    # 方差齐性
    lev = levene_test(sub, value_col, group_col, alpha=alpha)
    equal_var = bool(lev["equal_var"]) if not pd.isna(lev["equal_var"]) else False

    posthoc, letters, method, stat, p, rationale = pd.DataFrame(), {}, "", np.nan, np.nan, ""
    sensitivity = None

    if n_groups == 2:
        a, b = groups
        if tier == "small":
            # 小样本: 默认非参数,附加置换检验作为敏感性分析
            method = "Mann-Whitney U"
            u, p = sps.mannwhitneyu(a, b, alternative="two-sided")
            stat = float(u)
            rationale = "two_groups; small_n; nonparametric_default"
            try:
                perm = permutation_two_sample(a, b, n_permutations=9999)
                sensitivity = {
                    "method": "Permutation Test",
                    "statistic": perm["mean_diff"],
                    "p": perm["p"],
                    "stars": stars(perm["p"]),
                    "n_permutations": perm["n_permutations"],
                    "exact": perm["exact"],
                }
            except Exception as e:
                log.warning(f"置换检验失败: {e}")
        else:
            # 标准流程 (adequate + moderate)
            if all_normal and equal_var:
                method = "t-test (Student)"
                t, p = sps.ttest_ind(a, b, equal_var=True)
                stat = float(t)
                rationale = "two_groups; normal; equal_var"
            elif all_normal and not equal_var:
                method = "Welch's t-test"
                t, p = sps.ttest_ind(a, b, equal_var=False)
                stat = float(t)
                rationale = "two_groups; normal; unequal_var"
            else:
                method = "Mann-Whitney U"
                u, p = sps.mannwhitneyu(a, b, alternative="two-sided")
                stat = float(u)
                rationale = "two_groups; non-normal"
    else:
        if tier == "small":
            # 小样本多组: 默认 Kruskal-Wallis + Dunn
            method = "Kruskal-Wallis"
            h, p = sps.kruskal(*groups)
            stat = float(h)
            rationale = "multi_group; small_n; nonparametric_default"
            if do_posthoc:
                posthoc = dunn_test(sub, value_col, group_col)
        else:
            # 标准流程
            if all_normal and equal_var:
                method = "one-way ANOVA"
                f, p = sps.f_oneway(*groups)
                stat = float(f)
                rationale = "multi_group; normal; equal_var"
                if do_posthoc:
                    posthoc = tukey_hsd(sub, value_col, group_col)
            elif all_normal and not equal_var:
                method = "Welch ANOVA"
                try:
                    import pingouin as pg
                    anova = pg.welch_anova(data=sub, dv=value_col, between=group_col)
                    f = float(anova["F"].iloc[0])
                    # 兼容 pingouin <0.6 ('p-unc') 与 >=0.6 ('p_unc')
                    pcol = "p-unc" if "p-unc" in anova.columns else "p_unc"
                    p = float(anova[pcol].iloc[0])
                    stat = f
                except Exception as e:
                    log.warning(f"Welch ANOVA 失败,降级为 ANOVA: {e}")
                    f, p = sps.f_oneway(*groups)
                    stat = float(f)
                rationale = "multi_group; normal; unequal_var"
                if do_posthoc:
                    posthoc = games_howell(sub, value_col, group_col)
            else:
                method = "Kruskal-Wallis"
                h, p = sps.kruskal(*groups)
                stat = float(h)
                rationale = "multi_group; non-normal"
                if do_posthoc:
                    posthoc = dunn_test(sub, value_col, group_col)

        if do_posthoc and not posthoc.empty:
            letters = compact_letter_display(posthoc, group_names, alpha=alpha)

    tier_warnings = _build_tier_warnings(
        tier, all_normal, equal_var, min_n, max_n, any_normal_fail
    )

    return {
        **base_result,
        "method": method, "statistic": stat, "p": p, "stars": stars(p),
        "all_normal": all_normal, "equal_var": equal_var,
        "rationale": rationale,
        "tier_warnings": tier_warnings,
        "posthoc": posthoc, "letters": letters,
        "sensitivity": sensitivity,
    }


def two_way_anova(
    df: pd.DataFrame,
    value_col: str,
    factor_a: str,
    factor_b: str,
    interaction: bool = True,
) -> pd.DataFrame:
    """双因素 ANOVA(II 型方差分解,使用 statsmodels)。"""
    import statsmodels.api as sm
    from statsmodels.formula.api import ols
    sub = df[[value_col, factor_a, factor_b]].dropna()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    formula = f"Q('{value_col}') ~ C(Q('{factor_a}'))"
    formula += f" + C(Q('{factor_b}'))"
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


def permutation_two_sample(
    a: np.ndarray,
    b: np.ndarray,
    n_permutations: int = 9999,
    statistic: str = "mean_diff",
    random_state: int | np.random.Generator | None = None,
) -> dict:
    """两组独立样本的置换检验 (Permutation Test)。

    当 total N <= 20 时优先使用完全置换(exact permutation),
    否则使用蒙特卡洛近似。零假设为两组来自同一分布。

    Parameters
    ----------
    a, b : array-like
        两组观测值。
    n_permutations : int
        蒙特卡洛近似时的置换次数。完全置换时此参数被忽略。
    statistic : str
        检验统计量,当前仅支持 "mean_diff"(均值差)。
    random_state : int or Generator, optional
        随机种子,仅影响蒙特卡洛近似。

    Returns
    -------
    dict
        mean_diff: 观测到的均值差
        p: 双尾置换 p 值
        n_permutations: 实际使用的置换次数(完全置换时为组合数)
        exact: 是否使用了完全置换
    """
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a = a[np.isfinite(a)]
    b = b[np.isfinite(b)]

    if len(a) == 0 or len(b) == 0:
        raise ValueError("a 和 b 必须均包含至少一个有限值")

    obs_diff = float(np.mean(a) - np.mean(b))
    pooled = np.concatenate([a, b])
    n_a, n_b = len(a), len(b)
    n_total = n_a + n_b

    n_combinations = comb(n_total, n_a)
    exact = n_combinations <= n_permutations

    if exact:
        # 完全置换: 枚举所有 C(n_total, n_a) 种分组方式
        count = 0
        from itertools import combinations
        indices = set(range(n_total))
        for combo in combinations(range(n_total), n_a):
            perm_a = pooled[list(combo)]
            perm_b = pooled[list(indices - set(combo))]
            perm_diff = np.mean(perm_a) - np.mean(perm_b)
            if abs(perm_diff) >= abs(obs_diff):
                count += 1
        p = count / n_combinations
        n_perm_used = int(n_combinations)
    else:
        # 蒙特卡洛近似
        rng = np.random.default_rng(random_state)
        count = 0
        for _ in range(n_permutations):
            perm = rng.permutation(pooled)
            perm_a = perm[:n_a]
            perm_b = perm[n_a:]
            perm_diff = np.mean(perm_a) - np.mean(perm_b)
            if abs(perm_diff) >= abs(obs_diff):
                count += 1
        p = count / n_permutations
        n_perm_used = n_permutations

    return {
        "mean_diff": obs_diff,
        "p": float(p),
        "n_permutations": n_perm_used,
        "exact": exact,
    }


def summary_pvalue_table(results: Iterable[dict]) -> pd.DataFrame:
    """把若干个 auto_compare 的结果整合成一张 p 值汇总表。"""
    rows = []
    for r in results:
        if r.get("method") is None:
            continue
        rows.append({
            "variable": r.get("variable"),
            "group_col": r.get("group_col"),
            "method": r["method"],
            "n_groups": r.get("n_groups"),
            "statistic": r.get("statistic"),
            "p": r.get("p"),
            "stars": r.get("stars"),
            "all_normal": r.get("all_normal"),
            "equal_var": r.get("equal_var"),
            "letters": ";".join(f"{k}={v}" for k, v in (r.get("letters") or {}).items()),
        })
    return pd.DataFrame(rows)
