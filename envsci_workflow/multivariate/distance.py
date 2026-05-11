"""距离 / 相似性分析:Mantel 检验、PERMANOVA。"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform


def _ensure_dist(d) -> np.ndarray:
    """接受方阵或 1D condensed 距离,统一返回 condensed 1D。"""
    arr = np.asarray(d, dtype=float)
    if arr.ndim == 2:
        return squareform(arr, checks=False)
    return arr


def mantel_test(
    d1, d2, method: str = "pearson", n_permutations: int = 999, seed: int = 0,
) -> dict:
    """Mantel 检验,返回 r、p、置换分布。

    d1, d2 : pd.DataFrame (方阵) 或 condensed 1D 距离向量。"""
    rng = np.random.default_rng(seed)
    a = _ensure_dist(d1.values if isinstance(d1, pd.DataFrame) else d1)
    b = _ensure_dist(d2.values if isinstance(d2, pd.DataFrame) else d2)
    if a.shape != b.shape:
        raise ValueError("两个距离矩阵的样品数不一致")
    if method == "pearson":
        from scipy.stats import pearsonr
        r_obs = pearsonr(a, b)[0]
    elif method == "spearman":
        from scipy.stats import spearmanr
        r_obs = spearmanr(a, b)[0]
    else:
        raise ValueError(method)

    # 置换:对其中一个矩阵的标签做置换,再算相关
    n = int((1 + np.sqrt(1 + 8 * len(a))) / 2)  # 反推 n × n
    null = np.zeros(n_permutations)
    sq_b = squareform(b)
    for k in range(n_permutations):
        perm = rng.permutation(n)
        permuted = sq_b[np.ix_(perm, perm)]
        b_perm = squareform(permuted, checks=False)
        if method == "pearson":
            from scipy.stats import pearsonr
            null[k] = pearsonr(a, b_perm)[0]
        else:
            from scipy.stats import spearmanr
            null[k] = spearmanr(a, b_perm)[0]
    p = (np.sum(np.abs(null) >= abs(r_obs)) + 1) / (n_permutations + 1)
    return {"r": float(r_obs), "p": float(p), "n_perm": n_permutations, "null": null}


def permanova(
    distance,
    grouping,
    n_permutations: int = 999,
    seed: int = 0,
) -> dict:
    """PERMANOVA (Anderson 2001):返回 pseudo-F 和置换 p 值。

    distance : 方阵 (pd.DataFrame) 或 condensed 1D。
    grouping : pd.Series / list,与样品顺序一致。"""
    rng = np.random.default_rng(seed)
    if isinstance(distance, pd.DataFrame):
        D = distance.values
    else:
        D = np.asarray(distance)
    if D.ndim == 1:
        D = squareform(D)
    g = np.asarray(grouping).astype(str)
    n = len(g)
    if D.shape[0] != n:
        raise ValueError("距离矩阵和分组长度不一致")
    groups, _ = np.unique(g, return_inverse=True)
    a = len(groups)
    SS_T = (D ** 2).sum() / (2 * n)

    def _ss_within(g_arr):
        ssw = 0.0
        for grp in np.unique(g_arr):
            idx = np.where(g_arr == grp)[0]
            if len(idx) < 2:
                continue
            sub = D[np.ix_(idx, idx)]
            ssw += (sub ** 2).sum() / (2 * len(idx))
        return ssw

    SS_W = _ss_within(g)
    SS_A = SS_T - SS_W
    df_a = a - 1
    df_w = n - a
    F_obs = (SS_A / df_a) / (SS_W / df_w) if (SS_W > 0 and df_w > 0) else np.nan

    null = np.zeros(n_permutations)
    for k in range(n_permutations):
        perm = rng.permutation(g)
        ssw = _ss_within(perm)
        ssa = SS_T - ssw
        null[k] = (ssa / df_a) / (ssw / df_w) if (ssw > 0 and df_w > 0) else np.nan
    p = (np.sum(null >= F_obs) + 1) / (n_permutations + 1) if not np.isnan(F_obs) else np.nan
    return {
        "F": float(F_obs) if not np.isnan(F_obs) else np.nan,
        "p": float(p) if not np.isnan(p) else np.nan,
        "df_between": int(df_a),
        "df_within": int(df_w),
        "SS_total": float(SS_T),
        "SS_between": float(SS_A),
        "SS_within": float(SS_W),
        "n_perm": n_permutations,
        "n_groups": int(a),
    }


def compute_distance_matrix(
    df: pd.DataFrame,
    metric: str = "euclidean",
    sample_col: str = "SampleID",
    standardize: bool = True,
) -> pd.DataFrame:
    """从特征矩阵计算样品间距离(默认 Euclidean,可用 'braycurtis' 等)。"""
    if sample_col in df.columns:
        sids = df[sample_col].astype(str).values
        X = df.drop(columns=[sample_col])
    else:
        sids = df.index.astype(str).values
        X = df
    X = X.select_dtypes(include=[np.number]).dropna(axis=1, how="all").dropna()
    sids = sids[: len(X)]
    if standardize and metric != "braycurtis":
        X = (X - X.mean()) / X.std(ddof=1).replace(0, 1)
    d = pdist(X.values, metric=metric)
    return pd.DataFrame(squareform(d), index=sids, columns=sids)
