"""变化总览热图(log2FC vs Control,带显著性星号)。

- 行 = 变量(按用户提供的模块/顺序排列)
- 列 = 各 Treatment(不含 Control)
- 格子颜色 = log2(treatment_mean / control_mean)
- 格子注释 = 倍数变化(数值)或显著性星号
- 显著性来自 posthoc(Control vs each treatment 的 p)

公开 API:
- overview_heatmap(comparison_csv, posthoc_csv, data_dir, horizon_label,
                   group_order, control, save_path, modules=None)
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from ..plots import theme  # noqa: F401  应用全局字体/调色板
from ..utils import stars

from .narrative import (
    DEFAULT_MODULES,
    _load_within_horizon_long,
    _means_per_treatment,
)


def _ordered_variables(
    available: Sequence[str],
    modules: Optional[dict[str, list[str]]] = None,
) -> tuple[list[str], dict[str, tuple[int, int]]]:
    """按模块顺序排列变量,返回 (有序变量列表, {模块名: (start_idx, end_idx)})。"""
    modules = modules or DEFAULT_MODULES
    available_set = set(available)
    ordered: list[str] = []
    bounds: dict[str, tuple[int, int]] = {}
    for module_name, var_list in modules.items():
        block = [v for v in var_list if v in available_set]
        if not block:
            continue
        start = len(ordered)
        ordered.extend(block)
        bounds[module_name] = (start, len(ordered))
    # 未归类的放最后
    leftover = [v for v in available if v not in ordered]
    if leftover:
        bounds["其他"] = (len(ordered), len(ordered) + len(leftover))
        ordered.extend(leftover)
    return ordered, bounds


def overview_heatmap(
    comparison_csv: Path,
    posthoc_csv: Optional[Path],
    data_dir: Path,
    horizon_label: str,
    group_order: Sequence[str],
    save_path: Path,
    control: str = "Control",
    modules: Optional[dict[str, list[str]]] = None,
    title: Optional[str] = None,
):
    """生成单个 Horizon 的变化总览热图。"""
    comp = pd.read_csv(comparison_csv)
    if comp.empty:
        return

    # 计算 means(within-Horizon)
    long = _load_within_horizon_long(data_dir, horizon=horizon_label)
    means_lookup = _means_per_treatment(long)

    # 整理变量顺序
    available_vars = comp["variable"].tolist()
    ordered_vars, bounds = _ordered_variables(available_vars, modules)

    treats = [g for g in group_order if g != control]
    if not treats or not ordered_vars:
        return

    # log2FC 矩阵
    fc = pd.DataFrame(index=ordered_vars, columns=treats, dtype=float)
    for v in ordered_vars:
        m = means_lookup.get(v, {})
        c_val = m.get(control, np.nan)
        for t in treats:
            t_val = m.get(t, np.nan)
            if pd.isna(c_val) or pd.isna(t_val) or c_val <= 0 or t_val <= 0:
                fc.at[v, t] = np.nan
            else:
                fc.at[v, t] = float(np.log2(t_val / c_val))

    # 显著性标记
    annot = fc.round(2).astype(str).replace("nan", "")
    if posthoc_csv is not None and posthoc_csv.exists():
        ph = pd.read_csv(posthoc_csv)
        # 找 Control vs each treatment 的 p
        for v in ordered_vars:
            sub = ph[ph["variable"] == v]
            for t in treats:
                m1 = (sub["group1"] == control) & (sub["group2"] == t)
                m2 = (sub["group1"] == t) & (sub["group2"] == control)
                hits = sub[m1 | m2]
                if hits.empty:
                    continue
                p = hits["p"].iloc[0]
                if pd.isna(p):
                    continue
                star = stars(p)
                if star and not pd.isna(fc.at[v, t]):
                    annot.at[v, t] = f"{fc.at[v, t]:.2f}{star}"

    # 颜色范围:对称,基于 95 分位
    vals = fc.values.flatten()
    vals = vals[~np.isnan(vals)]
    if len(vals) == 0:
        return
    vmax = float(np.nanpercentile(np.abs(vals), 95))
    vmax = max(vmax, 0.3)

    # 模块短名,用作 ytick label 的前缀
    module_short = {
        "基础土壤理化": "[基础土壤]",
        "溶解态库 (DOC / TDN)": "[溶解态]",
        "DOM 光学指标": "[DOM 光学]",
        "PARAFAC 荧光组分": "[PARAFAC]",
        "消毒副产物 (DBP) 物种": "[DBP]",
        "毒性指标": "[毒性]",
        "其他": "[其他]",
    }
    yticks = list(ordered_vars)
    for module_name, (start, _end) in bounds.items():
        prefix = module_short.get(module_name, f"[{module_name}]")
        yticks[start] = f"{prefix} {ordered_vars[start]}"

    # 画图
    n_var = len(ordered_vars)
    fig, ax = plt.subplots(figsize=(max(5.0, len(treats) * 1.6 + 3.5),
                                     max(6.0, 0.32 * n_var + 1.5)))
    sns.heatmap(
        fc, cmap="RdBu_r", center=0, vmin=-vmax, vmax=vmax,
        annot=annot, fmt="", linewidths=0.4, linecolor="white",
        cbar_kws={"label": f"log2(value / {control})"},
        ax=ax,
    )
    ax.set_title(title or f"{horizon_label} 层 — 各 Treatment 相对 {control} 的变化总览",
                 pad=10)
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.set_yticklabels(yticks, rotation=0)
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")

    # 模块分隔横线(每个模块边界)
    for module_name, (start, end) in bounds.items():
        if start > 0:
            ax.axhline(start, color="black", lw=1.2)

    plt.tight_layout()
    save_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
