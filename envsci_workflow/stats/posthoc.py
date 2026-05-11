"""事后多重比较:Tukey HSD、Games-Howell、Dunn,以及显著性字母分组 (CLD)。"""
from __future__ import annotations

from itertools import combinations
from typing import Iterable, List

import numpy as np
import pandas as pd
from scipy import stats as sps


# ---------------------------------------------------------------------------
# 三种 post-hoc 检验, 返回统一格式: ['group1', 'group2', 'mean_diff',
# 'statistic', 'p', 'reject', 'method']
# ---------------------------------------------------------------------------
def tukey_hsd(df: pd.DataFrame, value_col: str, group_col: str, alpha: float = 0.05) -> pd.DataFrame:
    from statsmodels.stats.multicomp import pairwise_tukeyhsd
    sub = df[[value_col, group_col]].dropna()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    res = pairwise_tukeyhsd(sub[value_col].values, sub[group_col].astype(str).values, alpha=alpha)
    out = pd.DataFrame(data=res._results_table.data[1:], columns=res._results_table.data[0])
    # 列: group1, group2, meandiff, p-adj, lower, upper, reject
    out = out.rename(columns={
        "group1": "group1", "group2": "group2",
        "meandiff": "mean_diff", "p-adj": "p", "reject": "reject",
    })
    out["statistic"] = np.nan
    out["method"] = "Tukey HSD"
    cols = ["group1", "group2", "mean_diff", "statistic", "p", "reject", "method"]
    return out[cols]


def games_howell(df: pd.DataFrame, value_col: str, group_col: str, alpha: float = 0.05) -> pd.DataFrame:
    """Games-Howell 多重比较。优先用 pingouin,失败时自实现。"""
    sub = df[[value_col, group_col]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    try:
        import pingouin as pg
        ph = pg.pairwise_gameshowell(data=sub, dv=value_col, between=group_col)
        out = pd.DataFrame({
            "group1": ph["A"].astype(str),
            "group2": ph["B"].astype(str),
            "mean_diff": ph["diff"] if "diff" in ph else (ph["mean(A)"] - ph["mean(B)"]),
            "statistic": ph["T"] if "T" in ph else ph.get("t", np.nan),
            "p": ph["pval"] if "pval" in ph else ph["p-corr"],
            "reject": (ph["pval"] if "pval" in ph else ph["p-corr"]) < alpha,
            "method": "Games-Howell",
        })
        return out
    except Exception:
        pass

    # 自实现 Games-Howell
    groups = {str(k): pd.to_numeric(v[value_col], errors="coerce").dropna().values
              for k, v in sub.groupby(group_col, dropna=False)}
    rows = []
    for a, b in combinations(groups.keys(), 2):
        x, y = groups[a], groups[b]
        nx, ny = len(x), len(y)
        if nx < 2 or ny < 2:
            continue
        mx, my = np.mean(x), np.mean(y)
        vx, vy = np.var(x, ddof=1), np.var(y, ddof=1)
        se = np.sqrt(vx / nx + vy / ny)
        t = (mx - my) / se if se else np.nan
        df_w = (vx / nx + vy / ny) ** 2 / ((vx / nx) ** 2 / (nx - 1) + (vy / ny) ** 2 / (ny - 1))
        # Studentized range -> approx 用 2*t 代替 q  (q = sqrt(2)*|t|)
        q = abs(t) * np.sqrt(2)
        # p 值用 studentized range distribution (近似)
        try:
            from scipy.stats import studentized_range
            p = 1 - studentized_range.cdf(q, len(groups), df_w)
        except Exception:
            # fallback: 双尾 t
            p = 2 * (1 - sps.t.cdf(abs(t), df_w))
        rows.append({"group1": a, "group2": b, "mean_diff": mx - my,
                     "statistic": t, "p": p, "reject": p < alpha,
                     "method": "Games-Howell"})
    return pd.DataFrame(rows)


def dunn_test(
    df: pd.DataFrame, value_col: str, group_col: str,
    p_adjust: str = "bonferroni", alpha: float = 0.05,
) -> pd.DataFrame:
    """Dunn 检验(适用 Kruskal-Wallis 后),Bonferroni 校正。"""
    sub = df[[value_col, group_col]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    sub["_rank"] = sps.rankdata(sub[value_col].values)
    grouped = sub.groupby(group_col, dropna=False)
    means = grouped["_rank"].mean()
    ns = grouped.size()
    N = len(sub)
    rows = []
    pairs = list(combinations(means.index.astype(str), 2))
    n_compare = len(pairs)
    # ties correction
    counts = sub["_rank"].value_counts()
    ties = ((counts ** 3 - counts).sum()) / (12 * (N - 1))
    var_factor = (N * (N + 1)) / 12 - ties
    for a, b in pairs:
        diff = means[a] - means[b]
        se = np.sqrt(var_factor * (1.0 / ns[a] + 1.0 / ns[b]))
        z = diff / se if se else np.nan
        p = 2 * (1 - sps.norm.cdf(abs(z)))
        if p_adjust == "bonferroni":
            p_adj = min(p * n_compare, 1.0)
        elif p_adjust == "holm":
            p_adj = p  # 后面统一调整
        else:
            p_adj = p
        rows.append({"group1": str(a), "group2": str(b),
                     "mean_diff": float(diff), "statistic": float(z),
                     "p": float(p_adj), "reject": p_adj < alpha,
                     "method": f"Dunn ({p_adjust})"})
    out = pd.DataFrame(rows)
    if p_adjust == "holm" and not out.empty:
        # Holm-Bonferroni
        out = out.sort_values("p").reset_index(drop=True)
        n = len(out)
        adj = []
        for i, p in enumerate(out["p"].values):
            adj.append(min(max(p * (n - i), adj[-1] if adj else 0), 1.0))
        out["p"] = adj
        out["reject"] = out["p"] < alpha
    return out


# ---------------------------------------------------------------------------
# Compact Letter Display
# ---------------------------------------------------------------------------
def compact_letter_display(
    posthoc_df: pd.DataFrame,
    groups: Iterable[str],
    alpha: float = 0.05,
    p_col: str = "p",
    g1: str = "group1",
    g2: str = "group2",
) -> dict:
    """显著性字母分组(Insert-and-Absorb 算法,Piepho 2004 简化版)。

    输入 posthoc_df 至少含 [group1, group2, p],返回 {group: 'a' / 'ab' / ...}。"""
    groups = [str(g) for g in groups]
    if posthoc_df.empty:
        return {g: "a" for g in groups}

    pdf = posthoc_df.copy()
    pdf[g1] = pdf[g1].astype(str)
    pdf[g2] = pdf[g2].astype(str)

    sig_pairs: List[frozenset] = []
    for _, row in pdf.iterrows():
        if pd.notna(row[p_col]) and row[p_col] < alpha:
            sig_pairs.append(frozenset([row[g1], row[g2]]))

    # 初始化:一个字母组,所有 group 都活跃
    columns: List[set] = [set(groups)]

    for pair in sig_pairs:
        a, b = list(pair)
        new_cols: List[set] = []
        for col in columns:
            if a in col and b in col:
                c1 = col - {a}
                c2 = col - {b}
                if c1:
                    new_cols.append(c1)
                if c2:
                    new_cols.append(c2)
            else:
                new_cols.append(col)
        # 吸收:若 col_i 是 col_j 的真子集, 移除 col_i
        kept: List[set] = []
        for i, ci in enumerate(new_cols):
            absorbed = False
            for j, cj in enumerate(new_cols):
                if i != j and ci < cj:
                    absorbed = True
                    break
            if not absorbed:
                kept.append(ci)
        # 去重
        seen, unique = set(), []
        for col in kept:
            key = frozenset(col)
            if key and key not in seen:
                seen.add(key)
                unique.append(col)
        columns = unique

    # 排序: 按最小成员名 -> 稳定字母顺序
    columns.sort(key=lambda c: min(c))

    out = {g: "" for g in groups}
    for i, col in enumerate(columns):
        ch = chr(ord("a") + i) if i < 26 else f"L{i}"
        for g in col:
            if g in out:
                out[g] += ch
    # 没分到字母的(理论不发生): 给 'a'
    for g in groups:
        if not out[g]:
            out[g] = "a"
    return out
