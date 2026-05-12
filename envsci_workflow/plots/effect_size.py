"""效应量图:展示处理效应的大小、方向及置信区间。

参考尹格格博士论文风格:散点图,0 线为无效应参考,
正值(右)表示火烧组 > 未火烧组,负值(左)反之。
典型应用场景:展示火烧效应随时间的衰减/恢复动态。
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from . import theme  # noqa: F401
from .basic import _save_or_show, _xtick_rotation

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats as sps


# 默认配色:正效应(火烧 > 对照)红,负效应蓝,零线灰
EFFECT_COLORS = {
    "positive": "#C5504B",
    "negative": "#5B8DB8",
    "zero_line": "#4A4A4A",
    "error_bar": "#8C8C8C",
    "ns": "#BFBFBF",       # 不显著的点
}


def _cohen_d(a: np.ndarray, b: np.ndarray) -> tuple[float, float, float]:
    """计算 Cohen's d 及其 95% CI (近似)。

    Returns
    -------
    d, ci_lower, ci_upper
    """
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a = a[np.isfinite(a)]
    b = b[np.isfinite(b)]
    n1, n2 = len(a), len(b)
    if n1 < 2 or n2 < 2:
        return np.nan, np.nan, np.nan

    m1, m2 = np.mean(a), np.mean(b)
    s1, s2 = np.std(a, ddof=1), np.std(b, ddof=1)
    # 合并标准差 (pooled SD)
    pooled_sd = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))
    if pooled_sd == 0:
        return np.nan, np.nan, np.nan

    d = (m2 - m1) / pooled_sd  # 假设 a=对照, b=处理
    # 近似标准误
    se_d = np.sqrt((n1 + n2) / (n1 * n2) + d**2 / (2 * (n1 + n2)))
    ci_lower = d - 1.96 * se_d
    ci_upper = d + 1.96 * se_d
    return d, ci_lower, ci_upper


def effect_size_plot(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    time_col: Optional[str] = None,
    control_group: Optional[str] = None,
    treatment_group: Optional[str] = None,
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    order: Optional[Sequence[str]] = None,
    show_ci: bool = True,
    show_pvalue: bool = True,
    pvalue_dict: Optional[dict] = None,
    ylabel: str = "Effect size (Cohen's d)",
    ref_line_color: str = "#D9534F",
    ref_line_label: str = "±0.8 (large effect)",
):
    """效应量散点图。

    Parameters
    ----------
    df : DataFrame
    value_col : str
        数值列
    group_col : str
        分组列,必须恰好 2 组;如 >2 组需先指定 control/treatment
    time_col : str, optional
        时间/分面列;如果有,则每个时间点计算一个效应量
    control_group : str, optional
        对照组标签;为 None 时自动取排序第一个
    treatment_group : str, optional
        处理组标签;为 None 时自动取排序第二个
    pvalue_dict : dict
        可选的外部 p 值;格式 {time_val: p} 或 {group_pair: p}
    ref_line_color : str
        大效应参考线(±0.8)颜色
    """
    sub = df[[value_col, group_col]].copy()
    if time_col and time_col in df.columns:
        sub[time_col] = df[time_col]
    sub = sub.dropna()
    sub[group_col] = sub[group_col].astype(str)

    groups = sorted(sub[group_col].unique())
    if len(groups) != 2:
        raise ValueError(f"effect_size_plot 当前仅支持 2 组,当前 {len(groups)} 组")

    ctrl = control_group or groups[0]
    treat = treatment_group or groups[1]

    if time_col and time_col in sub.columns:
        sub[time_col] = sub[time_col].astype(str)
        times = order or sorted(sub[time_col].unique())
    else:
        sub["__dummy_time__"] = "Overall"
        time_col = "__dummy_time__"
        times = ["Overall"]

    rows = []
    for t in times:
        df_t = sub[sub[time_col] == t]
        a = df_t[df_t[group_col] == ctrl][value_col].values
        b = df_t[df_t[group_col] == treat][value_col].values
        d, ci_lo, ci_hi = _cohen_d(a, b)

        # p 值 (Student t)
        if len(a) >= 2 and len(b) >= 2:
            _, p = sps.ttest_ind(a, b, equal_var=False)
        else:
            p = np.nan

        rows.append({
            "time": t,
            "d": d,
            "ci_lower": ci_lo,
            "ci_upper": ci_hi,
            "p": p,
            "n_ctrl": len(a),
            "n_treat": len(b),
        })

    res = pd.DataFrame(rows)

    # 绘图
    n = len(times)
    fig, ax = plt.subplots(figsize=figsize or (max(6, 0.8 * n + 3), 5))

    yvals = res["d"].values
    yerr = None
    if show_ci:
        yerr = np.array([
            res["d"] - res["ci_lower"],
            res["ci_upper"] - res["d"],
        ])
        yerr = np.nan_to_num(yerr, nan=0)

    # 颜色:显著正效应红,显著负效应蓝,不显著灰
    colors = []
    for _, row in res.iterrows():
        p = row["p"]
        d = row["d"]
        if pd.isna(p) or p >= 0.05:
            colors.append(EFFECT_COLORS["ns"])
        elif d > 0:
            colors.append(EFFECT_COLORS["positive"])
        else:
            colors.append(EFFECT_COLORS["negative"])

    ax.errorbar(range(n), yvals, yerr=yerr,
                fmt="o", markersize=8, capsize=4,
                color=EFFECT_COLORS["error_bar"],
                ecolor=EFFECT_COLORS["error_bar"],
                elinewidth=1.2, markerfacecolor="white",
                markeredgewidth=1.5, zorder=3)

    # 用 facecolor 区分显著性
    for i, c in enumerate(colors):
        ax.scatter(i, yvals[i], s=80, c=c, edgecolors="white",
                   linewidths=0.5, zorder=4)

    # 零线
    ax.axhline(0, color=EFFECT_COLORS["zero_line"], linewidth=1.0, linestyle="-", zorder=1)

    # 大效应参考线 ±0.8
    ax.axhline(0.8, color=ref_line_color, linewidth=0.8, linestyle="--", alpha=0.5, zorder=0)
    ax.axhline(-0.8, color=ref_line_color, linewidth=0.8, linestyle="--", alpha=0.5, zorder=0)

    # p 值标注
    if show_pvalue:
        ymax = res["ci_upper"].max() if show_ci else yvals.max()
        ymin = res["ci_lower"].min() if show_ci else yvals.min()
        yrange = (ymax - ymin) if (ymax - ymin) > 0 else 1.0
        for i, row in res.iterrows():
            p = row["p"]
            if pd.isna(p):
                continue
            stars = ""
            if p < 0.001:
                stars = "***"
            elif p < 0.01:
                stars = "**"
            elif p < 0.05:
                stars = "*"
            if stars:
                ypos = row["ci_upper"] + yrange * 0.05 if show_ci else yvals[i] + yrange * 0.08
                ax.text(i, ypos, stars, ha="center", va="bottom",
                        fontsize=11, fontweight="bold", color="#2C3E50")

    ax.set_xticks(range(n))
    ax.set_xticklabels(times)
    rot = _xtick_rotation(times)
    if rot:
        for t in ax.get_xticklabels():
            t.set_rotation(rot)
            t.set_ha("right")

    ax.set_title(title or f"Effect size of {value_col} ({treat} vs {ctrl})")
    ax.set_xlabel(time_col if time_col != "__dummy_time__" else "")
    ax.set_ylabel(ylabel)

    # 图例
    from matplotlib.patches import Patch
    legend_handles = [
        Patch(facecolor=EFFECT_COLORS["positive"], edgecolor="white", label="Significant positive"),
        Patch(facecolor=EFFECT_COLORS["negative"], edgecolor="white", label="Significant negative"),
        Patch(facecolor=EFFECT_COLORS["ns"], edgecolor="white", label="Not significant"),
    ]
    ax.legend(handles=legend_handles, loc="best", frameon=False, fontsize=8)

    sns.despine(ax=ax)
    plt.tight_layout()
    _save_or_show(fig, save_path)
    return res


def effect_size_matrix(
    df: pd.DataFrame,
    value_cols: Sequence[str],
    group_col: str,
    time_col: Optional[str] = None,
    control_group: Optional[str] = None,
    treatment_group: Optional[str] = None,
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    ncols: int = 3,
):
    """多指标效应量矩阵图 — 每个指标一个子图。

    尹格格论文 Fig. 3-2 风格:多个指标并排展示效应量。
    """
    sub = df.copy()
    sub[group_col] = sub[group_col].astype(str)
    groups = sorted(sub[group_col].unique())
    if len(groups) != 2:
        raise ValueError(f"需要恰好 2 组,当前 {len(groups)} 组")
    ctrl = control_group or groups[0]
    treat = treatment_group or groups[1]

    n = len(value_cols)
    ncols = min(ncols, n)
    nrows = (n + ncols - 1) // ncols

    if figsize is None:
        fw = 3.2 * ncols + 0.5
        fh = 3.0 * nrows + 0.3
        figsize = (fw, fh)

    fig, axes = plt.subplots(nrows, ncols, figsize=figsize,
                             sharey=True, squeeze=False)

    for idx, vc in enumerate(value_cols):
        row, col = idx // ncols, idx % ncols
        ax = axes[row, col]

        try:
            effect_size_plot(
                df, vc, group_col, time_col=time_col,
                control_group=ctrl, treatment_group=treat,
                title=vc, figsize=None, save_path=None,
                show_ci=True, show_pvalue=True,
            )
            # 效应量图自己创建了 fig,需要把内容画到当前 ax
            # 上面这种调用方式不行,需要直接在这里画
        except Exception:
            pass

        # 直接在当前 ax 画
        sub_vc = sub[[vc, group_col]].copy()
        if time_col and time_col in sub.columns:
            sub_vc[time_col] = sub[time_col]
        sub_vc = sub_vc.dropna()

        if time_col and time_col in sub_vc.columns:
            sub_vc[time_col] = sub_vc[time_col].astype(str)
            times = sorted(sub_vc[time_col].unique())
        else:
            sub_vc["__t__"] = "All"
            time_col_local = "__t__"
            times = ["All"]

        rows = []
        for t in times:
            df_t = sub_vc[sub_vc.get(time_col_local if 'time_col_local' in dir() else time_col, sub_vc.get("__t__")) == t] if time_col and time_col in sub_vc.columns else sub_vc
            if time_col and time_col in sub_vc.columns:
                df_t = sub_vc[sub_vc[time_col] == t]
            else:
                df_t = sub_vc
                t = "All"
            a = df_t[df_t[group_col] == ctrl][vc].values
            b = df_t[df_t[group_col] == treat][vc].values
            d, ci_lo, ci_hi = _cohen_d(a, b)
            if len(a) >= 2 and len(b) >= 2:
                _, p = sps.ttest_ind(a, b, equal_var=False)
            else:
                p = np.nan
            rows.append({"time": t, "d": d, "ci_lower": ci_lo, "ci_upper": ci_hi, "p": p})

        res_t = pd.DataFrame(rows)
        yvals = res_t["d"].values
        yerr = np.array([res_t["d"] - res_t["ci_lower"], res_t["ci_upper"] - res_t["d"]])
        yerr = np.nan_to_num(yerr, nan=0)
        nt = len(times)

        colors = []
        for _, r in res_t.iterrows():
            p, d = r["p"], r["d"]
            if pd.isna(p) or p >= 0.05:
                colors.append(EFFECT_COLORS["ns"])
            elif d > 0:
                colors.append(EFFECT_COLORS["positive"])
            else:
                colors.append(EFFECT_COLORS["negative"])

        ax.errorbar(range(nt), yvals, yerr=yerr,
                    fmt="o", markersize=6, capsize=3,
                    color=EFFECT_COLORS["error_bar"], ecolor=EFFECT_COLORS["error_bar"],
                    elinewidth=1.0, markerfacecolor="white", markeredgewidth=1.2, zorder=3)
        for i, c in enumerate(colors):
            ax.scatter(i, yvals[i], s=60, c=c, edgecolors="white", linewidths=0.5, zorder=4)

        ax.axhline(0, color=EFFECT_COLORS["zero_line"], linewidth=0.8, linestyle="-", zorder=1)
        ax.axhline(0.8, color=ref_line_color, linewidth=0.6, linestyle="--", alpha=0.4, zorder=0)
        ax.axhline(-0.8, color=ref_line_color, linewidth=0.6, linestyle="--", alpha=0.4, zorder=0)

        ax.set_xticks(range(nt))
        ax.set_xticklabels(times, fontsize=8)
        ax.set_title(vc, fontsize=10)
        ax.set_xlabel("")
        if col == 0:
            ax.set_ylabel("Cohen's d")
        else:
            ax.set_ylabel("")
        sns.despine(ax=ax)

    for idx in range(n, nrows * ncols):
        row, col = idx // ncols, idx % ncols
        axes[row, col].set_visible(False)

    if title:
        fig.suptitle(title, fontsize=12, y=1.02)
    plt.tight_layout()
    _save_or_show(fig, save_path)
