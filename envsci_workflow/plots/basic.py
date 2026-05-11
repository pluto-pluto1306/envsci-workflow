"""boxplot 和 barplot,均支持显著性字母。"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

# theme 模块负责设置 matplotlib backend、中文字体、默认调色板
from . import theme
from .theme import DEFAULT_PALETTE, get_palette

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def _save_or_show(fig, save_path: Optional[str | Path]):
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
        plt.close(fig)
    else:
        plt.show()


def _resolve_palette(palette, n: int) -> Sequence[str]:
    """统一处理 palette 参数:None / 'default' / list / seaborn 名称。"""
    if palette is None or palette == "default":
        return get_palette(n)
    if isinstance(palette, (list, tuple)):
        return get_palette(n) if len(palette) == 0 else list(palette)
    # seaborn 内置名称(允许用户显式覆盖)
    return sns.color_palette(palette, n_colors=n)


def _auto_figsize(n_groups: int, base: tuple = (6, 5)) -> tuple:
    """根据组数自适应画幅宽度,避免 x 轴拥挤。"""
    bw, bh = base
    if n_groups <= 4:
        return (bw, bh)
    if n_groups <= 6:
        return (bw + 1.5, bh)
    return (max(bw + 2.5, 0.9 * n_groups), bh)


def _xtick_rotation(labels: Sequence[str]) -> int:
    """长 label 或多组时旋转,避免重叠。"""
    if len(labels) >= 6:
        return 30
    if any(len(str(l)) > 6 for l in labels):
        return 20
    return 0


def boxplot(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    letters: Optional[dict] = None,
    title: Optional[str] = None,
    palette=None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    add_points: bool = True,
    order: Optional[Sequence[str]] = None,
):
    """箱线图,可显示组间显著性字母 (CLD)。

    order: 显式指定 x 轴分组顺序;为 None 时按字母序。"""
    sub = df[[value_col, group_col]].dropna().copy()
    sub[group_col] = sub[group_col].astype(str)
    if order is None:
        order = sorted(sub[group_col].unique())
    else:
        # 只保留数据中确实存在的分组,避免空 cell
        order = [g for g in order if g in sub[group_col].unique().tolist()]
    n = len(order)

    fig, ax = plt.subplots(figsize=figsize or _auto_figsize(n))
    colors = _resolve_palette(palette, n)
    sns.boxplot(data=sub, x=group_col, y=value_col, hue=group_col,
                order=order, hue_order=order, palette=list(colors),
                ax=ax, fliersize=0, legend=False)
    if add_points:
        sns.stripplot(data=sub, x=group_col, y=value_col, order=order,
                      color="black", size=3, alpha=0.6, jitter=True, ax=ax)
    if letters:
        ymax = sub[value_col].max()
        ymin = sub[value_col].min()
        yrange = ymax - ymin if (ymax - ymin) > 0 else abs(ymax) or 1.0
        # 提升字母位置(0.10 而非 0.05),且把整体上限拉高 15% 给字母留位
        for i, g in enumerate(order):
            ch = letters.get(g, "")
            if ch:
                ax.text(i, ymax + yrange * 0.10, ch,
                        ha="center", va="bottom", fontsize=12, fontweight="bold")
        ax.set_ylim(ymin - yrange * 0.05, ymax + yrange * 0.20)

    rot = _xtick_rotation(order)
    if rot:
        for t in ax.get_xticklabels():
            t.set_rotation(rot)
            t.set_ha("right")
    ax.set_title(title or f"{value_col} by {group_col}")
    ax.set_xlabel(group_col)
    ax.set_ylabel(value_col)
    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def barplot(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    error: str = "se",
    letters: Optional[dict] = None,
    title: Optional[str] = None,
    palette=None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    order: Optional[Sequence[str]] = None,
):
    """带误差棒的柱状图,error='se'(默认) 或 'sd'。

    order: 显式指定 x 轴分组顺序;为 None 时按字母序。"""
    sub = df[[value_col, group_col]].dropna().copy()
    sub[group_col] = sub[group_col].astype(str)
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    grouped = sub.groupby(group_col, dropna=False)[value_col]
    means = grouped.mean()
    sds = grouped.std(ddof=1)
    ns = grouped.size()
    if error == "se":
        errs = sds / np.sqrt(ns)
    elif error == "sd":
        errs = sds
    else:
        errs = pd.Series(0, index=means.index)
    if order is None:
        order = sorted(means.index.astype(str))
    else:
        order = [g for g in order if g in means.index.astype(str).tolist()]
    n = len(order)

    fig, ax = plt.subplots(figsize=figsize or _auto_figsize(n))
    colors = list(_resolve_palette(palette, n))
    bars = ax.bar(order, [means[g] for g in order],
                  yerr=[errs[g] for g in order],
                  color=colors, edgecolor="black", capsize=4)
    if letters:
        ymax = float((means + errs.fillna(0)).max())
        for i, g in enumerate(order):
            ch = letters.get(g, "")
            if ch:
                e = errs[g] if not np.isnan(errs[g]) else 0.0
                ax.text(i, means[g] + e + abs(ymax) * 0.06,
                        ch, ha="center", va="bottom",
                        fontsize=12, fontweight="bold")
        ax.set_ylim(top=ymax * 1.20 if ymax > 0 else ax.get_ylim()[1])

    rot = _xtick_rotation(order)
    if rot:
        for t in ax.get_xticklabels():
            t.set_rotation(rot)
            t.set_ha("right")
    ax.set_title(title or f"{value_col} by {group_col}")
    ax.set_xlabel(group_col)
    ax.set_ylabel(f"{value_col} (mean ± {error.upper()})")
    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)
