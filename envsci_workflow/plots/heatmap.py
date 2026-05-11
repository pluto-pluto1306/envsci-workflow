"""相关性热图(可显示 p 值显著性星号)。"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

from . import theme  # noqa: F401  应用全局字体/调色板

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats as sps

from ..utils import stars
from .basic import _save_or_show


def _auto_figsize_for_corr(n: int) -> tuple:
    """变量越多,figsize 越大,避免 cell 字符堆叠。"""
    side = max(8, min(0.45 * n + 4, 22))
    return (side, side)


def correlation_heatmap(
    df: pd.DataFrame,
    columns: Optional[Iterable[str]] = None,
    method: str = "pearson",
    cluster: bool = False,
    annot_p: bool | str = "auto",
    title: str = "Correlation heatmap",
    figsize: Optional[tuple] = None,
    cmap: str = "RdBu_r",
    save_path: Optional[str | Path] = None,
) -> dict:
    """变量间相关性热图,method='pearson'/'spearman'/'kendall'。

    annot_p:
        - True: 总是在每格上打 r + 显著性星号
        - False: 不打 annotation
        - 'auto'(默认): 变量数 <= 15 才打 annotation,否则关闭以避免遮挡

    返回 dict: {'r': r_matrix, 'p': p_matrix}。"""
    cols = list(columns) if columns else df.select_dtypes(include=[np.number]).columns.tolist()
    sub = df[cols].apply(pd.to_numeric, errors="coerce").dropna(how="all", axis=1)
    cols = sub.columns.tolist()
    n = len(cols)
    r = pd.DataFrame(np.zeros((n, n)), index=cols, columns=cols)
    p = pd.DataFrame(np.zeros((n, n)), index=cols, columns=cols)
    for i, ci in enumerate(cols):
        for j, cj in enumerate(cols):
            x = sub[ci]; y = sub[cj]
            both = (x.notna() & y.notna())
            if both.sum() < 3:
                r.iat[i, j] = np.nan
                p.iat[i, j] = np.nan
                continue
            x2, y2 = x[both].values, y[both].values
            # 常数列直接置 NaN,避免触发 ConstantInputWarning
            if np.std(x2) == 0 or np.std(y2) == 0:
                r.iat[i, j] = np.nan
                p.iat[i, j] = np.nan
                continue
            if method == "pearson":
                rr, pp = sps.pearsonr(x2, y2)
            elif method == "spearman":
                rr, pp = sps.spearmanr(x2, y2)
            elif method == "kendall":
                rr, pp = sps.kendalltau(x2, y2)
            else:
                raise ValueError(f"未知 method: {method}")
            r.iat[i, j] = rr
            p.iat[i, j] = pp

    if annot_p == "auto":
        do_annot = n <= 15
    else:
        do_annot = bool(annot_p)

    annot = None
    if do_annot:
        try:
            stars_df = p.map(stars)
        except AttributeError:
            stars_df = p.applymap(stars)
        annot = r.round(2).astype(str) + stars_df

    if figsize is None:
        figsize = _auto_figsize_for_corr(n)

    if cluster:
        annot_kws = {"size": max(6, 10 - max(n - 10, 0) * 0.3)} if do_annot else None
        g = sns.clustermap(r, cmap=cmap, center=0, vmin=-1, vmax=1,
                           annot=annot, fmt="", figsize=figsize,
                           annot_kws=annot_kws,
                           xticklabels=True, yticklabels=True)
        g.fig.suptitle(title, y=1.02)
        plt.setp(g.ax_heatmap.get_xticklabels(), rotation=45, ha="right")
        plt.setp(g.ax_heatmap.get_yticklabels(), rotation=0)
        if save_path:
            Path(save_path).parent.mkdir(parents=True, exist_ok=True)
            g.savefig(save_path, dpi=300, bbox_inches="tight")
            plt.close(g.fig)
        else:
            plt.show()
    else:
        fig, ax = plt.subplots(figsize=figsize)
        annot_kws = {"size": max(6, 10 - max(n - 10, 0) * 0.3)} if do_annot else None
        sns.heatmap(r, cmap=cmap, center=0, vmin=-1, vmax=1,
                    annot=annot, fmt="", linewidths=0.5,
                    annot_kws=annot_kws,
                    cbar_kws={"label": f"{method} r"}, ax=ax)
        ax.set_title(title, pad=12)
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
        plt.setp(ax.get_yticklabels(), rotation=0)
        plt.tight_layout()
        _save_or_show(fig, save_path)
    return {"r": r, "p": p}
