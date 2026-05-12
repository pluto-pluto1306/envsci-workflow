"""小提琴图:支持分组并排(grouped violin)、左右分色(split violin)、分面(facet)、显著性标注。

尹格格论文风格:蓝(Unburned) + 红(Burned)并排,按时间点分组,
内置箱线图(inner=box),组间显著性标注。
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from . import theme  # noqa: F401
from .theme import get_palette
from .basic import _save_or_show, _auto_figsize, _xtick_rotation

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import seaborn as sns


# 尹格格论文中火烧 vs 未火烧的经典配色
TREATMENT_COLORS = {
    "Unburned": "#5B8DB8",   # 蓝
    "Burned":   "#C5504B",   # 红
}

# 向后兼容
SPLIT_VIOLIN_COLORS = {
    "left":  "#5B8DB8",
    "right": "#C5504B",
}


def grouped_violin(
    df: pd.DataFrame,
    value_col: str,
    x_col: str,
    hue_col: str,
    hue_order: Optional[Sequence[str]] = None,
    x_order: Optional[Sequence[str]] = None,
    palette: Optional[dict] = None,
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    inner: str = "box",
    ylabel: Optional[str] = None,
    ylim: Optional[tuple] = None,
    show_significance: bool = False,
    pvalue_dict: Optional[dict] = None,
    linewidth: float = 1.2,
    add_strip: bool = False,
):
    """分组并排小提琴图 — 核心图型。

    X 轴每个位置并排显示两个(或多个)完整小提琴,而非半边镜像。
    典型用法: x=Time(M1-M12), hue=Treatment(Unburned/Burned),
    每个时间点蓝红两个 violin 并排。

    Parameters
    ----------
    df : DataFrame
    value_col : str — Y 轴数值列
    x_col : str — X 轴分类列(如 Time: M1~M12)
    hue_col : str — 分组列(如 Treatment: Unburned/Burned)
    hue_order : list[str] — hue 顺序;[Unburned, Burned]
    x_order : list[str] — X 轴分类顺序
    palette : dict — {hue_value: color}
    show_significance : bool — 是否标注显著性括号和星号
    pvalue_dict : dict — {x_value: p_value} 每个 x 位置的两组比较 p 值
    add_strip : bool — 是否叠加原始数据点
    """
    sub = df[[value_col, x_col, hue_col]].dropna().copy()
    sub[x_col] = sub[x_col].astype(str)
    sub[hue_col] = sub[hue_col].astype(str)

    hues = sorted(sub[hue_col].unique())
    if hue_order is None:
        hue_order = hues
    else:
        hue_order = [str(h) for h in hue_order]

    if x_order is None:
        x_order = sorted(sub[x_col].unique(), key=_natural_sort_key)
    else:
        x_order = [str(x) for x in x_order if x in sub[x_col].unique().tolist()]

    if palette is None:
        default_colors = [TREATMENT_COLORS.get(h, c) for h, c in zip(hue_order, get_palette(len(hue_order)))]
        palette = dict(zip(hue_order, default_colors))

    n_x = len(x_order)
    n_hue = len(hue_order)
    fig, ax = plt.subplots(figsize=figsize or _auto_figsize(n_x, base=(max(5, 0.7 * n_x * n_hue + 2), 5)))

    sns.violinplot(
        data=sub, x=x_col, y=value_col, hue=hue_col,
        order=x_order, hue_order=hue_order,
        palette=palette, inner=inner,
        linewidth=linewidth, ax=ax, cut=0,
        split=False,  # ← 关键:完整小提琴并排,不切半边
    )

    if add_strip:
        sns.stripplot(
            data=sub, x=x_col, y=value_col, hue=hue_col,
            order=x_order, hue_order=hue_order,
            color="black", size=2, alpha=0.4,
            dodge=True, ax=ax, legend=False,
        )

    # 显著性标注
    if show_significance and pvalue_dict:
        _add_grouped_significance(ax, sub, value_col, x_col, hue_col,
                                  x_order, hue_order, pvalue_dict)

    if ylim:
        ax.set_ylim(ylim)

    rot = _xtick_rotation(x_order)
    if rot:
        for t in ax.get_xticklabels():
            t.set_rotation(rot)
            t.set_ha("right")

    ax.set_title(title or f"{value_col}")
    ax.set_xlabel(x_col)
    ax.set_ylabel(ylabel or value_col)

    # 图例
    handles = [mpatches.Patch(color=palette[h], label=h) for h in hue_order if h in palette]
    ax.legend(handles=handles, loc="best", frameon=False, title=hue_col, fontsize=9)

    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def _natural_sort_key(s: str):
    """自然排序:M1, M2, ..., M10, M12。"""
    import re
    parts = re.split(r'(\d+)', str(s))
    result = []
    for p in parts:
        result.append(int(p) if p.isdigit() else p.lower())
    return tuple(result)


def _add_grouped_significance(ax, sub, value_col, x_col, hue_col,
                              x_order, hue_order, pvalue_dict):
    """在 grouped violin 每对组间添加显著性括号和星号。"""
    ymax = sub[value_col].max()
    ymin = sub[value_col].min()
    yrange = ymax - ymin if (ymax - ymin) > 0 else abs(ymax) or 1.0

    star_map = [(0.001, "***"), (0.01, "**"), (0.05, "*")]

    for i, x_val in enumerate(x_order):
        p = pvalue_dict.get(x_val)
        if p is None or (isinstance(p, float) and np.isnan(p)):
            continue
        stars = ""
        for thresh, s in star_map:
            if p < thresh:
                stars = s
        if not stars:
            continue

        # 在每组两个 violin 之间上方画线+星号
        # violin 位置: i-d/2 (hue[0]), i+d/2 (hue[1])
        d = 0.4 / max(len(hue_order), 2)  # dodge width
        x_left = i - d
        x_right = i + d
        y_top = ymax + yrange * 0.06

        # 括号
        ax.plot([x_left, x_left, x_right, x_right],
                [y_top, y_top + yrange * 0.02, y_top + yrange * 0.02, y_top],
                color="#4A4A4A", linewidth=0.8, clip_on=False)
        ax.text(i, y_top + yrange * 0.04, stars, ha="center", va="bottom",
                fontsize=11, fontweight="bold", color="#2C3E50")

    ax.set_ylim(ymin - yrange * 0.05, ymax + yrange * 0.15)


def _validate_split_data(df: pd.DataFrame, value_col: str, split_col: str,
                         hue_col: str, hue_order: Optional[Sequence[str]] = None):
    """验证 split violin 所需的列存在且 hue 恰好两组。"""
    for c in (value_col, split_col, hue_col):
        if c not in df.columns:
            raise ValueError(f"缺少列: {c}")
    hues = df[hue_col].dropna().unique()
    if len(hues) != 2:
        raise ValueError(f"split violin 要求 hue 恰好 2 组,当前 {len(hues)} 组: {hues}")
    if hue_order is None:
        hue_order = sorted(hues.astype(str))
    else:
        hue_order = [str(h) for h in hue_order]
    return hue_order


def split_violin(
    df: pd.DataFrame,
    value_col: str,
    split_col: str,
    hue_col: str,
    hue_order: Optional[Sequence[str]] = None,
    left_color: str = SPLIT_VIOLIN_COLORS["left"],
    right_color: str = SPLIT_VIOLIN_COLORS["right"],
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    order: Optional[Sequence[str]] = None,
    show_significance: bool = True,
    pvalue_dict: Optional[dict] = None,
    inner: str = "box",
    ylabel: Optional[str] = None,
    ylim: Optional[tuple] = None,
    zero_line: bool = False,
):
    """左右分色小提琴图(核心图型)。

    Parameters
    ----------
    df : DataFrame
    value_col : str
        Y 轴数值列
    split_col : str
        X 轴分类列(如时间点 M3/M6/M12/M24/M36)
    hue_col : str
        分组列,必须恰好 2 组(如 Unburned/Burned)
    hue_order : list[str], optional
        显式指定 hue 的左右顺序;[左组, 右组]
    left_color, right_color : str
        左右半边的颜色
    show_significance : bool
        是否在 x 轴上方用星号标注显著性
    pvalue_dict : dict
        {split_value: p_value} 或 {(split_value, hue_pair): p_value}
    inner : str
        violin 内部标记: 'box' | 'quartile' | 'point' | 'stick'
    zero_line : bool
        是否在 y=0 处画虚线(用于效应量等场景)
    """
    hue_order = _validate_split_data(df, value_col, split_col, hue_col, hue_order)
    left_hue, right_hue = hue_order[0], hue_order[1]

    # 避免 split_col == hue_col 时创建重复列导致 df[col] 返回 DataFrame
    cols_to_select = [value_col]
    cols_to_select.append(split_col)
    if hue_col != split_col:
        cols_to_select.append(hue_col)
    sub = df[cols_to_select].dropna().copy()
    sub[split_col] = sub[split_col].astype(str)
    if hue_col == split_col:
        # split_col 和 hue_col 相同，sub 只有一列分组列
        sub[hue_col] = sub[split_col]
    else:
        sub[hue_col] = sub[hue_col].astype(str)

    if order is None:
        order = sorted(sub[split_col].unique())
    else:
        order = [str(o) for o in order if o in sub[split_col].unique().tolist()]

    n = len(order)
    fig, ax = plt.subplots(figsize=figsize or _auto_figsize(n, base=(6, 5)))

    # seaborn violinplot 不支持原生 split + 自定义双色,
    # 这里用两层 violinplot:先画整体(透明),再用 matplotlib Path 裁剪左右
    # 简化方案:用 seaborn 的 split=True + palette
    palette = {left_hue: left_color, right_hue: right_color}

    sns.violinplot(
        data=sub, x=split_col, y=value_col, hue=hue_col,
        split=True, inner=inner, order=order, hue_order=hue_order,
        palette=palette, linewidth=1.2, ax=ax, cut=0,
    )

    # 显著性星号
    if show_significance and pvalue_dict:
        _add_significance_stars(ax, sub, value_col, split_col, hue_col,
                                order, hue_order, pvalue_dict)

    if zero_line:
        ax.axhline(0, color="#4A4A4A", linewidth=0.8, linestyle="--", zorder=0)

    # y 轴必须从 0 起算的特殊变量
    if ylim:
        ax.set_ylim(ylim)

    rot = _xtick_rotation(order)
    if rot:
        for t in ax.get_xticklabels():
            t.set_rotation(rot)
            t.set_ha("right")

    ax.set_title(title or f"{value_col} by {split_col}")
    ax.set_xlabel(split_col)
    ax.set_ylabel(ylabel or value_col)

    # 图例
    handles = [
        mpatches.Patch(color=left_color, label=left_hue),
        mpatches.Patch(color=right_color, label=right_hue),
    ]
    ax.legend(handles=handles, loc="best", frameon=False, title=hue_col)

    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def _add_significance_stars(ax, sub, value_col, split_col, hue_col,
                            order, hue_order, pvalue_dict):
    """在 violin 上方添加星号显著性标记。"""
    ymax = sub[value_col].max()
    ymin = sub[value_col].min()
    yrange = ymax - ymin if (ymax - ymin) > 0 else abs(ymax) or 1.0

    star_map = {
        (0.01, 0.05): "*",
        (0.001, 0.01): "**",
        (0.0, 0.001): "***",
    }

    for i, split_val in enumerate(order):
        p = pvalue_dict.get(split_val)
        if p is None:
            # 尝试 (split_val, tuple) 格式
            for k, v in pvalue_dict.items():
                if isinstance(k, tuple) and k[0] == split_val:
                    p = v
                    break
        if p is None or np.isnan(p):
            continue
        stars = ""
        for (lo, hi), s in star_map.items():
            if lo <= p < hi:
                stars = s
                break
        if not stars:
            continue
        # 位置: violin 顶部上方
        ypos = ymax + yrange * 0.08
        ax.text(i, ypos, stars, ha="center", va="bottom",
                fontsize=14, fontweight="bold", color="#2C3E50")
    # 抬高 ylim 给星号留位
    ax.set_ylim(ymin - yrange * 0.05, ymax + yrange * 0.18)


def facet_violin(
    df: pd.DataFrame,
    value_col: str,
    facet_col: str,
    hue_col: str,
    x_col: Optional[str] = None,
    hue_order: Optional[Sequence[str]] = None,
    facet_order: Optional[Sequence[str]] = None,
    x_order: Optional[Sequence[str]] = None,
    left_color: str = SPLIT_VIOLIN_COLORS["left"],
    right_color: str = SPLIT_VIOLIN_COLORS["right"],
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    inner: str = "box",
    ylabel: Optional[str] = None,
    sharey: bool = True,
    ncols: int = 3,
):
    """分面小提琴图 — 按 facet_col 分多个子图。

    典型用法: facet_col='Time'(M3/M6/M12/M24/M36), x_col='Site',
    hue_col='Treatment'(Unburned/Burned)

    如果 x_col 为 None,则每个 facet 只画一组 violin(不分 x)。
    """
    sub = df.copy()
    for c in (value_col, facet_col, hue_col):
        if c not in sub.columns:
            raise ValueError(f"缺少列: {c}")

    sub[facet_col] = sub[facet_col].astype(str)
    sub[hue_col] = sub[hue_col].astype(str)

    hues = sub[hue_col].dropna().unique()
    if hue_order is None:
        hue_order = sorted(hues.astype(str))
    else:
        hue_order = [str(h) for h in hue_order]

    facets = sub[facet_col].unique()
    if facet_order is None:
        facet_order = sorted(facets.astype(str))
    else:
        facet_order = [str(f) for f in facet_order]

    n_facets = len(facet_order)
    ncols = min(ncols, n_facets)
    nrows = (n_facets + ncols - 1) // ncols

    if figsize is None:
        fw = 3.0 * ncols + 1.0
        fh = 3.5 * nrows + 0.5
        figsize = (fw, fh)

    fig, axes = plt.subplots(nrows, ncols, figsize=figsize,
                             sharey=sharey, squeeze=False)
    palette = {hue_order[0]: left_color, hue_order[1]: right_color} if len(hue_order) == 2 else None

    for idx, facet_val in enumerate(facet_order):
        row, col = idx // ncols, idx % ncols
        ax = axes[row, col]
        df_f = sub[sub[facet_col] == facet_val]
        if df_f.empty:
            ax.set_visible(False)
            continue

        if x_col and x_col in df_f.columns:
            df_f[x_col] = df_f[x_col].astype(str)
            xo = x_order or sorted(df_f[x_col].unique())
            sns.violinplot(data=df_f, x=x_col, y=value_col, hue=hue_col,
                           split=len(hue_order) == 2, inner=inner,
                           order=xo, hue_order=hue_order,
                           palette=palette or get_palette(len(hue_order)),
                           linewidth=1.0, ax=ax, cut=0)
            if len(hue_order) == 2:
                ax.legend_.remove()
            rot = _xtick_rotation(xo)
            if rot:
                for t in ax.get_xticklabels():
                    t.set_rotation(rot)
                    t.set_ha("right")
        else:
            # 无 x 轴分类,只按 hue 分组
            sns.violinplot(data=df_f, x=hue_col, y=value_col,
                           order=hue_order, inner=inner,
                           palette=palette or get_palette(len(hue_order)),
                           linewidth=1.0, ax=ax, cut=0)

        ax.set_title(facet_val, fontsize=12)
        ax.set_xlabel("")
        if col > 0 and sharey:
            ax.set_ylabel("")
        else:
            ax.set_ylabel(ylabel or value_col)
        sns.despine(ax=ax)

    # 隐藏多余子图
    for idx in range(n_facets, nrows * ncols):
        row, col = idx // ncols, idx % ncols
        axes[row, col].set_visible(False)

    # 总图例
    if palette and len(hue_order) == 2:
        handles = [
            mpatches.Patch(color=left_color, label=hue_order[0]),
            mpatches.Patch(color=right_color, label=hue_order[1]),
        ]
        fig.legend(handles=handles, loc="upper right",
                   frameon=False, title=hue_col, fontsize=9,
                   bbox_to_anchor=(0.98, 0.98))

    if title:
        fig.suptitle(title, fontsize=14, y=1.02)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def violin_matrix(
    df: pd.DataFrame,
    value_cols: Sequence[str],
    split_col: str,
    hue_col: str,
    hue_order: Optional[Sequence[str]] = None,
    left_color: str = SPLIT_VIOLIN_COLORS["left"],
    right_color: str = SPLIT_VIOLIN_COLORS["right"],
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    inner: str = "box",
    ncols: int = 3,
    sharey: bool = False,
):
    """多个指标的小提琴图矩阵 — 每个指标一个子图。

    尹格格论文中常见布局: 3×3 或 2×4 的 violin 网格。
    """
    hue_order = _validate_split_data(df, value_cols[0], split_col, hue_col, hue_order)
    n = len(value_cols)
    ncols = min(ncols, n)
    nrows = (n + ncols - 1) // ncols

    if figsize is None:
        fw = 3.0 * ncols + 0.5
        fh = 3.0 * nrows + 0.3
        figsize = (fw, fh)

    fig, axes = plt.subplots(nrows, ncols, figsize=figsize,
                             sharey=sharey, squeeze=False)
    palette = {hue_order[0]: left_color, hue_order[1]: right_color}

    for idx, vc in enumerate(value_cols):
        row, col = idx // ncols, idx % ncols
        ax = axes[row, col]
        cols_sel = [vc, split_col]
        if hue_col != split_col:
            cols_sel.append(hue_col)
        sub = df[cols_sel].dropna().copy()
        sub[split_col] = sub[split_col].astype(str)
        if hue_col == split_col:
            sub[hue_col] = sub[split_col]
        else:
            sub[hue_col] = sub[hue_col].astype(str)
        order = sorted(sub[split_col].unique())

        sns.violinplot(data=sub, x=split_col, y=vc, hue=hue_col,
                       split=False, inner=inner, order=order,
                       hue_order=hue_order, palette=palette,
                       linewidth=1.0, ax=ax, cut=0)
        ax.legend_.remove()
        ax.set_title(vc, fontsize=11)
        ax.set_xlabel("")
        if col > 0 and sharey:
            ax.set_ylabel("")
        else:
            ax.set_ylabel(vc)
        sns.despine(ax=ax)

    for idx in range(n, nrows * ncols):
        row, col = idx // ncols, idx % ncols
        axes[row, col].set_visible(False)

    handles = [
        mpatches.Patch(color=left_color, label=hue_order[0]),
        mpatches.Patch(color=right_color, label=hue_order[1]),
    ]
    fig.legend(handles=handles, loc="upper right",
               frameon=False, title=hue_col, fontsize=9,
               bbox_to_anchor=(0.98, 0.98))

    if title:
        fig.suptitle(title, fontsize=14, y=1.02)
    plt.tight_layout()
    _save_or_show(fig, save_path)
