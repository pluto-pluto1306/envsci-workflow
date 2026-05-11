"""多变量绘图:PCA biplot 等。"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

from . import theme  # noqa: F401  应用全局字体/调色板
from .theme import get_palette

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from .basic import _save_or_show


def pca_biplot(
    scores: pd.DataFrame,
    loadings: pd.DataFrame,
    explained_var: list,
    group: Optional[pd.Series] = None,
    pcs: tuple = (0, 1),
    arrow_scale: float = 1.0,
    title: str = "PCA biplot",
    palette=None,
    figsize: tuple = (9, 7),
    top_n_loadings: Optional[int] = 12,
    save_path: Optional[str | Path] = None,
):
    """绘制 PCA biplot(样本散点 + 变量箭头)。

    scores: index 为 SampleID,列为 PC1, PC2, ...
    loadings: index 为变量名,列为 PC1, PC2, ...
    explained_var: 各 PC 的方差解释比例 (0-1 之间的小数)
    group: Series, index 与 scores 一致,表示样本分组(用于上色)
    top_n_loadings: 只画 |载荷| 最大的前 N 个变量箭头(避免标签拥挤);
                    None 时全部画出。
    """
    pc1, pc2 = pcs
    fig, ax = plt.subplots(figsize=figsize)
    x = scores.iloc[:, pc1].values
    y = scores.iloc[:, pc2].values

    if group is not None:
        group = group.astype(str)
        cats = sorted(group.unique())
        if palette is None or palette == "default":
            colors = get_palette(len(cats))
        elif isinstance(palette, (list, tuple)):
            colors = list(palette) if len(palette) >= len(cats) else get_palette(len(cats))
        else:
            colors = sns.color_palette(palette, n_colors=len(cats))
        for c, col in zip(cats, colors):
            m = group.values == c
            ax.scatter(x[m], y[m], c=[col], s=60, edgecolor="black", label=c, alpha=0.85)
        ax.legend(title=group.name or "group", loc="best", frameon=False)
    else:
        ax.scatter(x, y, c="steelblue", s=60, edgecolor="black", alpha=0.85)

    # 选 top-N 载荷(按 PC1, PC2 上的合成长度)
    lx_full = loadings.iloc[:, pc1].values
    ly_full = loadings.iloc[:, pc2].values
    mag = np.sqrt(lx_full ** 2 + ly_full ** 2)
    if top_n_loadings is not None and len(mag) > top_n_loadings:
        idx = np.argsort(mag)[-top_n_loadings:][::-1]
    else:
        idx = np.arange(len(mag))
    sub_loadings = loadings.iloc[idx]
    lx = lx_full[idx]
    ly = ly_full[idx]

    # 箭头缩放至样本散点的 ~70%
    sx = max(abs(x).max(), 1e-9)
    sy = max(abs(y).max(), 1e-9)
    lscale = arrow_scale * 0.75 * min(sx / max(abs(lx).max(), 1e-9),
                                      sy / max(abs(ly).max(), 1e-9))
    for i, var in enumerate(sub_loadings.index):
        # 简化变量名:去掉 "table__" 前缀
        var_short = str(var).split("__", 1)[-1]
        ax.arrow(0, 0, lx[i] * lscale, ly[i] * lscale,
                 color="firebrick", alpha=0.8,
                 head_width=0.025 * max(sx, sy), length_includes_head=True)
        # 文字稍偏离箭头末端
        tx, ty = lx[i] * lscale * 1.12, ly[i] * lscale * 1.12
        # 根据象限自动微调对齐
        ha = "left" if tx >= 0 else "right"
        va = "bottom" if ty >= 0 else "top"
        ax.text(tx, ty, var_short, color="firebrick",
                ha=ha, va=va, fontsize=9,
                bbox=dict(facecolor="white", alpha=0.6, edgecolor="none", pad=0.5))

    ax.axhline(0, color="grey", lw=0.5, ls="--")
    ax.axvline(0, color="grey", lw=0.5, ls="--")
    ax.set_xlabel(f"PC{pc1+1} ({explained_var[pc1]*100:.1f}%)")
    ax.set_ylabel(f"PC{pc2+1} ({explained_var[pc2]*100:.1f}%)")
    ax.set_title(title)
    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)
