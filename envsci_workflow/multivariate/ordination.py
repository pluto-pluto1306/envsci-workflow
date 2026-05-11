"""排序分析:PCA、RDA。"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from ..utils import get_logger

log = get_logger(__name__)


def run_pca(
    df: pd.DataFrame,
    n_components: Optional[int] = None,
    standardize: bool = True,
    sample_col: str = "SampleID",
) -> dict:
    """主成分分析。

    Returns
    -------
    dict 含:
        - scores: DataFrame, index = sample, cols = PC1..
        - loadings: DataFrame, index = variable, cols = PC1..
        - explained_var: np.array, 各 PC 的方差解释比例
        - eigenvalues: np.array
    """
    if sample_col in df.columns:
        sids = df[sample_col].astype(str).values
        X = df.drop(columns=[sample_col])
    else:
        sids = df.index.astype(str).values
        X = df
    X = X.select_dtypes(include=[np.number]).dropna(axis=1, how="all")
    X = X.dropna()
    sids = sids[: len(X)] if len(sids) >= len(X) else sids
    var_names = X.columns.tolist()
    Xv = X.values
    if standardize:
        Xv = StandardScaler().fit_transform(Xv)
    n = min(n_components or min(Xv.shape), min(Xv.shape))
    pca = PCA(n_components=n)
    sc = pca.fit_transform(Xv)
    pc_cols = [f"PC{i+1}" for i in range(n)]
    scores = pd.DataFrame(sc, columns=pc_cols, index=sids[: len(X)])
    loadings = pd.DataFrame(pca.components_.T, columns=pc_cols, index=var_names)
    return {
        "scores": scores,
        "loadings": loadings,
        "explained_var": pca.explained_variance_ratio_.tolist(),
        "eigenvalues": pca.explained_variance_.tolist(),
        "model": pca,
    }


def run_rda(
    response: pd.DataFrame,
    explanatory: pd.DataFrame,
    n_components: Optional[int] = None,
    standardize_y: bool = True,
    standardize_x: bool = True,
) -> dict:
    """冗余分析 (RDA),自实现:对 Y 的标准化值在 X 上做 OLS 拟合,然后对拟合值做 PCA。

    Parameters
    ----------
    response : DataFrame, index = sample, columns = response variables
    explanatory : DataFrame, index = sample, columns = explanatory variables
    """
    common = response.index.intersection(explanatory.index)
    Y = response.loc[common].select_dtypes(include=[np.number]).dropna(axis=1, how="all")
    X = explanatory.loc[common].select_dtypes(include=[np.number]).dropna(axis=1, how="all")
    common = Y.dropna().index.intersection(X.dropna().index)
    Y, X = Y.loc[common], X.loc[common]
    if standardize_y:
        Y_std = (Y - Y.mean()) / Y.std(ddof=1)
    else:
        Y_std = Y - Y.mean()
    if standardize_x:
        X_std = (X - X.mean()) / X.std(ddof=1)
    else:
        X_std = X - X.mean()
    # OLS: Y_std = X_std β + ε  -> Y_hat = X_std β
    Xm = X_std.values
    Ym = Y_std.values
    # β_hat = (X' X)^-1 X' Y
    beta, *_ = np.linalg.lstsq(Xm, Ym, rcond=None)
    Y_hat = Xm @ beta
    Y_res = Ym - Y_hat
    # 拟合值的 PCA -> 约束轴
    n = min(n_components or min(Y_hat.shape), min(Y_hat.shape))
    pca = PCA(n_components=n)
    constrained_scores = pca.fit_transform(Y_hat)
    biplot_x = beta @ pca.components_.T  # explanatory loadings
    pc_cols = [f"RDA{i+1}" for i in range(n)]
    return {
        "site_scores": pd.DataFrame(constrained_scores, columns=pc_cols, index=common),
        "species_scores": pd.DataFrame(pca.components_.T, columns=pc_cols, index=Y.columns),
        "biplot_scores": pd.DataFrame(biplot_x, columns=pc_cols, index=X.columns),
        "explained_var_constrained": pca.explained_variance_ratio_.tolist(),
        "total_variance_explained": float(np.var(Y_hat, axis=0).sum() / np.var(Ym, axis=0).sum()),
        "residual": pd.DataFrame(Y_res, columns=Y.columns, index=common),
        "beta": pd.DataFrame(beta, index=X.columns, columns=Y.columns),
    }
