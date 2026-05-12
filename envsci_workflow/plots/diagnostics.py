"""统计假设诊断图: Q-Q 图、残差诊断、方差对比、综合面板、假设检验热图。

用于支撑统计方法选择——当正态性/方差齐性假设不满足时,
这些图就是选择非参数检验(Mann-Whitney U 等)的视觉证据。
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from . import theme  # noqa: F401
from .theme import get_palette, TREATMENT_COLORS
from .basic import _save_or_show, _auto_figsize

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats as sps


def qq_plot(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
    ncols: int = 3,
):
    """Q-Q 图 — 按 group 分面,检查正态性。

    数据点偏离红色对角线越远 = 偏离正态越严重。
    """
    sub = df[[value_col, group_col]].dropna().copy()
    sub[group_col] = sub[group_col].astype(str)
    groups = sorted(sub[group_col].unique())
    palette = dict(zip(groups, get_palette(len(groups))))
    n_groups = len(groups)
    ncols_actual = min(ncols, n_groups)
    nrows = (n_groups + ncols_actual - 1) // ncols_actual

    fig, axes = plt.subplots(
        nrows, ncols_actual,
        figsize=figsize or (3.5 * ncols_actual, 3.5 * nrows),
        squeeze=False,
    )

    for idx, grp in enumerate(groups):
        row, col = idx // ncols_actual, idx % ncols_actual
        ax = axes[row, col]
        data = sub[sub[group_col] == grp][value_col].dropna().values
        if len(data) < 5:
            ax.set_title(f"{grp} (n<5, skip)", fontsize=10)
            continue

        # shapiro p
        _, sw_p = sps.shapiro(data) if len(data) <= 5000 else (np.nan, np.nan)

        sps.probplot(data, dist="norm", plot=ax)
        # 自定义样式
        ax.get_lines()[0].set_markerfacecolor(palette[grp])
        ax.get_lines()[0].set_markeredgecolor(palette[grp])
        ax.get_lines()[0].set_markersize(4)
        ax.get_lines()[1].set_color("#D9534F")  # 参考线红色
        ax.get_lines()[1].set_linewidth(1.0)
        ax.set_title(f"{grp}\nSW p={sw_p:.4f}", fontsize=10)
        ax.set_xlabel("Theoretical")
        ax.set_ylabel("Sample")
        sns.despine(ax=ax)

    for idx in range(n_groups, nrows * ncols_actual):
        axes[idx // ncols_actual, idx % ncols_actual].set_visible(False)

    fig.suptitle(title or f"Q-Q plot: {value_col}", fontsize=12, y=1.02)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def residual_vs_fitted_plot(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    title: Optional[str] = None,
    figsize: tuple = (10, 5),
    save_path: Optional[str | Path] = None,
):
    """残差 vs 拟合值 + 残差 vs 顺序 (双图)。

    左:残差 vs 拟合值 — 喇叭形扩散=方差不齐
    右:残差 vs 观测顺序 — 趋势=系统偏差
    """
    sub = df[[value_col, group_col]].dropna().copy()
    sub[group_col] = sub[group_col].astype(str)
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()

    group_means = sub.groupby(group_col)[value_col].transform("mean")
    grand_mean = sub[value_col].mean()
    residuals = sub[value_col] - group_means

    # Levene test
    groups_list = [g[value_col].values for _, g in sub.groupby(group_col)]
    _, lev_p = sps.levene(*groups_list) if len(groups_list) >= 2 else (np.nan, np.nan)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
    palette = dict(zip(sorted(sub[group_col].unique()),
                       get_palette(len(sub[group_col].unique()))))

    for grp in sorted(sub[group_col].unique()):
        mask = sub[group_col] == grp
        ax1.scatter(group_means[mask], residuals[mask],
                    c=palette[grp], label=grp, alpha=0.6, s=30, edgecolors="white")
    ax1.axhline(0, color="#D9534F", linewidth=1.0, linestyle="--")
    ax1.set_xlabel("Group mean (fitted)")
    ax1.set_ylabel("Residual")
    ax1.set_title(f"Residual vs Fitted\nLevene p={lev_p:.4f}")
    ax1.legend(fontsize=8, frameon=False)
    sns.despine(ax=ax1)

    ax2.scatter(range(len(residuals)), residuals.values,
                c=[palette[g] for g in sub[group_col]], alpha=0.6, s=30)
    ax2.axhline(0, color="#D9534F", linewidth=1.0, linestyle="--")
    ax2.set_xlabel("Observation order")
    ax2.set_ylabel("Residual")
    ax2.set_title("Residual vs Order")
    sns.despine(ax=ax2)

    fig.suptitle(title or f"Residual diagnostics: {value_col}", fontsize=12, y=1.02)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def sd_comparison_plot(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
):
    """各组标准差对比 + 变异系数(CV%)对比。

    SD 差异大 + Levene p < 0.05 = 方差不齐的证据。
    """
    sub = df[[value_col, group_col]].dropna().copy()
    sub[group_col] = sub[group_col].astype(str)
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()

    groups = sorted(sub[group_col].unique())
    n_groups = len(groups)
    palette = dict(zip(groups, get_palette(n_groups)))

    stats_rows = []
    for grp in groups:
        d = sub[sub[group_col] == grp][value_col]
        stats_rows.append({
            "group": grp, "mean": d.mean(), "SD": d.std(ddof=1),
            "CV%": d.std(ddof=1) / d.mean() * 100 if d.mean() != 0 else np.nan,
            "n": len(d),
        })
    stats_df = pd.DataFrame(stats_rows)

    # Levene
    groups_list = [sub[sub[group_col] == g][value_col].values for g in groups]
    _, lev_p = sps.levene(*groups_list) if len(groups_list) >= 2 else (np.nan, np.nan)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize or (8, 4))

    # SD bar
    bars = ax1.bar(range(n_groups), stats_df["SD"],
                   color=[palette[g] for g in groups],
                   edgecolor="#4A4A4A", linewidth=0.5)
    ax1.set_xticks(range(n_groups))
    ax1.set_xticklabels(groups)
    ax1.set_ylabel("SD")
    ax1.set_title(f"SD by group\nLevene p={lev_p:.4f}")
    sns.despine(ax=ax1)

    # CV bar
    ax2.bar(range(n_groups), stats_df["CV%"],
            color=[palette[g] for g in groups],
            edgecolor="#4A4A4A", linewidth=0.5)
    ax2.set_xticks(range(n_groups))
    ax2.set_xticklabels(groups)
    ax2.set_ylabel("CV%")
    ax2.set_title(f"CV% by group")
    sns.despine(ax=ax2)

    fig.suptitle(title or f"Variance homogeneity: {value_col}", fontsize=12, y=1.02)
    plt.tight_layout()
    _save_or_show(fig, save_path)
    return stats_df


def normality_dashboard(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    title: Optional[str] = None,
    figsize: tuple = (12, 10),
    save_path: Optional[str | Path] = None,
):
    """4合1诊断面板 — 每个组一行。

    每行: Q-Q图 | 直方图+密度 | 残差vs拟合 | 残差vs顺序

    这是最常用的综合诊断图。
    """
    sub = df[[value_col, group_col]].dropna().copy()
    sub[group_col] = sub[group_col].astype(str)
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()

    groups = sorted(sub[group_col].unique())
    palette = dict(zip(groups, get_palette(len(groups))))
    n_groups = len(groups)

    fig, axes = plt.subplots(n_groups, 4, figsize=figsize, squeeze=False)

    for row_idx, grp in enumerate(groups):
        data = sub[sub[group_col] == grp][value_col].dropna().values
        if len(data) < 5:
            continue
        _, sw_p = sps.shapiro(data) if len(data) <= 5000 else (np.nan, np.nan)
        color = palette[grp]
        ax_qq, ax_hist, ax_rvf, ax_rvo = [axes[row_idx, c] for c in range(4)]

        # 1) Q-Q
        sps.probplot(data, dist="norm", plot=ax_qq)
        ax_qq.get_lines()[0].set_markerfacecolor(color)
        ax_qq.get_lines()[0].set_markeredgecolor(color)
        ax_qq.get_lines()[0].set_markersize(3)
        ax_qq.get_lines()[1].set_color("#D9534F")
        ax_qq.set_title(f"Q-Q (SW p={sw_p:.4f})", fontsize=9)
        ax_qq.set_xlabel("")
        ax_qq.set_ylabel("")
        sns.despine(ax=ax_qq)

        # 2) 直方图 + 密度 + 正态参考
        from scipy.stats import norm as norm_dist
        ax_hist.hist(data, bins=min(20, len(data)//3), density=True,
                     color=color, alpha=0.6, edgecolor="white")
        # 正态参考曲线
        x_min, x_max = data.min(), data.max()
        x_range = np.linspace(x_min - (x_max-x_min)*0.1, x_max + (x_max-x_min)*0.1, 200)
        mu, sd = data.mean(), data.std(ddof=1)
        ax_hist.plot(x_range, norm_dist.pdf(x_range, mu, sd),
                     color="#D9534F", linewidth=1.5, linestyle="--", label="Normal ref")
        sns.kdeplot(data, ax=ax_hist, color="#2C3E50", linewidth=1.0, label="KDE")
        ax_hist.set_title(f"Hist + Density", fontsize=9)
        ax_hist.set_xlabel("")
        ax_hist.legend(fontsize=7, frameon=False)
        sns.despine(ax=ax_hist)

        # 3) 残差 vs 拟合
        group_mean = sub[sub[group_col] == grp][value_col].mean()
        res = data - group_mean
        ax_rvf.scatter(np.full_like(res, group_mean), res,
                       c=color, alpha=0.6, s=25, edgecolors="white")
        ax_rvf.axhline(0, color="#D9534F", linewidth=1.0, linestyle="--")
        ax_rvf.set_title("Residual vs Fitted", fontsize=9)
        ax_rvf.set_xlabel("")
        ax_rvf.set_ylabel("")
        sns.despine(ax=ax_rvf)

        # 4) 残差 vs 顺序
        ax_rvo.scatter(range(len(res)), res, c=color, alpha=0.6, s=25)
        ax_rvo.axhline(0, color="#D9534F", linewidth=1.0, linestyle="--")
        ax_rvo.set_title("Residual vs Order", fontsize=9)
        ax_rvo.set_xlabel("")
        ax_rvo.set_ylabel("")
        sns.despine(ax=ax_rvo)

        # 行标题
        axes[row_idx, 0].set_ylabel(f"{grp}\n(n={len(data)})", fontsize=10,
                                     rotation=0, labelpad=40, va="center")

    fig.suptitle(title or f"Normality dashboard: {value_col}", fontsize=13, y=1.01)
    plt.tight_layout()
    _save_or_show(fig, save_path)


def assumption_heatmap(
    df: pd.DataFrame,
    value_cols: Sequence[str],
    group_col: str,
    title: Optional[str] = None,
    figsize: Optional[tuple] = None,
    save_path: Optional[str | Path] = None,
) -> pd.DataFrame:
    """假设检验汇总热图: 所有指标×所有组的正态性 p + 方差齐性 p。

    Returns
    -------
    DataFrame with columns: indicator, group, shapiro_p, shapiro_normal, levene_p, levene_equal
    """
    sub = df.copy()
    sub[group_col] = sub[group_col].astype(str)

    rows = []
    for vc in value_cols:
        if vc not in sub.columns:
            continue
        # 按组计算 Shapiro
        for grp in sorted(sub[group_col].unique()):
            data = sub[sub[group_col] == grp][vc].dropna().values
            if len(data) >= 3:
                _, sw_p = sps.shapiro(data) if len(data) <= 5000 else (np.nan, np.nan)
            else:
                sw_p = np.nan
            rows.append({
                "indicator": vc,
                "group": grp,
                "shapiro_p": sw_p,
                "shapiro_normal": "Yes" if (not np.isnan(sw_p) and sw_p > 0.05) else "No",
            })
        # Levene (whole indicator)
        groups_list = []
        for grp in sorted(sub[group_col].unique()):
            gd = sub[sub[group_col] == grp][vc].dropna().values
            if len(gd) >= 2:
                groups_list.append(gd)
        if len(groups_list) >= 2:
            _, lev_p = sps.levene(*groups_list)
        else:
            lev_p = np.nan
        rows.append({
            "indicator": vc,
            "group": "ALL (Levene)",
            "shapiro_p": np.nan,
            "shapiro_normal": "",
            "levene_p": lev_p,
            "levene_equal": "Yes" if (not np.isnan(lev_p) and lev_p > 0.05) else "No",
        })

    result = pd.DataFrame(rows)

    # 绘图: 热图
    sw_pivot = result[result["group"] != "ALL (Levene)"].pivot(
        index="indicator", columns="group", values="shapiro_p")
    lev_series = result[result["group"] == "ALL (Levene)"].set_index("indicator")["levene_p"]

    # 合并
    sw_pivot["Levene"] = lev_series.reindex(sw_pivot.index).values
    annot = sw_pivot.copy()
    for c in annot.columns:
        annot[c] = annot[c].apply(
            lambda x: f"{x:.3f}" if (not np.isnan(x)) and (isinstance(x, float)) else "")

    fig, ax = plt.subplots(figsize=figsize or (
        max(6, 0.5 * len(sw_pivot.columns) + 4),
        max(5, 0.35 * len(sw_pivot) + 2),
    ))
    # 二值色: 绿色=通过(p>0.05), 红色=不通过(p<0.05)
    binary = (sw_pivot > 0.05).astype(int)
    sns.heatmap(binary, annot=annot.values, fmt="",
                cmap=sns.color_palette(["#D9534F", "#A6B89F"]),
                vmin=0, vmax=1, linewidths=0.5, cbar=False,
                ax=ax)
    ax.set_title(title or "Assumption checks: Shapiro-Wilk & Levene\n(Green=pass p>0.05, Red=fail p<0.05)", fontsize=11)
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    plt.tight_layout()
    _save_or_show(fig, save_path)

    return result
