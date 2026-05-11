"""自动生成中文叙述报告:基于 03_group_comparison_*.csv + 03b_posthoc_*.csv +
04_two_way_anova.csv 的统计输出,产出分模块详写的 Markdown 报告。

核心思想
--------
- p < 0.05 才进入叙述
- 与 Control 的关系基于 CLD 字母是否共享(共享=ns,不共享=显著)
- 升高/降低方向基于均值
- 检测趋势:沿处理强度单调,加性 vs 交互(W+N 相对 W+N-C 的预期偏差)

公开 API
--------
- compose_narrative(tables_dir, data_dir, group_order, horizons=("Organic","Mineral"),
                    control="Control", modules=None) -> str
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

import numpy as np
import pandas as pd

# 默认变量分模块(中文标题 → 变量名列表)
DEFAULT_MODULES: dict[str, list[str]] = {
    "基础土壤理化": ["pH", "EC", "SOC", "TN_soil", "CN_ratio"],
    "溶解态库 (DOC / TDN)": ["DOC", "TDN"],
    "DOM 光学指标": ["UV254", "UV254_actual", "SUVA254", "beta_alpha", "FI", "HIX", "SR"],
    "PARAFAC 荧光组分": ["Fmax1", "Fmax2", "Fmax3", "Fmax4"],
    "消毒副产物 (DBP) 物种": [
        "ChloralHydrate", "DBCP", "BDCM", "TBM", "TCM", "DBCM",
        "TCP", "DCP", "BCAN", "DBAN", "DCAN", "TCAN",
    ],
    "毒性指标": ["G_value", "IR"],
}


# ---------------------------------------------------------------------------
# 工具函数
# ---------------------------------------------------------------------------
def _sig_mark(p: float) -> str:
    if pd.isna(p):
        return "ns"
    if p < 0.001:
        return "***"
    if p < 0.01:
        return "**"
    if p < 0.05:
        return "*"
    return "ns"


def _parse_letters(s) -> dict[str, str]:
    """'Control=ab;Nitrogen=b;...' -> {'Control': 'ab', ...}"""
    if s is None or (isinstance(s, float) and pd.isna(s)) or not str(s).strip():
        return {}
    out: dict[str, str] = {}
    for part in str(s).split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def _share_letter(a: str, b: str) -> bool:
    return bool(set(a) & set(b))


def _arrow(treat_mean: float, ctrl_mean: float) -> str:
    if pd.isna(treat_mean) or pd.isna(ctrl_mean):
        return "≠"
    return "↑" if treat_mean > ctrl_mean else "↓"


def _pct_change(treat_mean: float, ctrl_mean: float) -> str:
    if pd.isna(treat_mean) or pd.isna(ctrl_mean) or ctrl_mean == 0:
        return ""
    pct = (treat_mean - ctrl_mean) / abs(ctrl_mean) * 100.0
    sign = "+" if pct > 0 else ""
    return f"{sign}{pct:.1f}%"


# ---------------------------------------------------------------------------
# 从 _data/ 加载长表(为了 within-Horizon 算 means)
# ---------------------------------------------------------------------------
def _load_within_horizon_long(
    data_dir: Path,
    horizon: str,
    horizon_col: str = "Horizon",
    treatment_col: str = "Treatment",
    metadata_name: str = "metadata",
) -> pd.DataFrame:
    """把 _data/ 下所有表 (除了 metadata) 与 metadata 合并,过滤 Horizon,
    返回长表 SampleID, Treatment, variable, value。"""
    meta_path = data_dir / f"{metadata_name}.csv"
    if not meta_path.exists():
        raise FileNotFoundError(f"找不到 {meta_path}")
    meta = pd.read_csv(meta_path)
    if horizon_col not in meta.columns:
        raise KeyError(f"metadata 缺少 {horizon_col} 列")
    meta = meta[meta[horizon_col].astype(str) == horizon][["SampleID", treatment_col]]

    longs: list[pd.DataFrame] = []
    for csv in sorted(data_dir.glob("*.csv")):
        if csv.stem == metadata_name:
            continue
        df = pd.read_csv(csv)
        if "SampleID" not in df.columns:
            continue
        # 只保留数值列 + SampleID
        num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if not num_cols:
            continue
        sub = df[["SampleID"] + num_cols].merge(meta, on="SampleID", how="inner")
        long = sub.melt(id_vars=["SampleID", treatment_col],
                        value_vars=num_cols,
                        var_name="variable", value_name="value")
        longs.append(long)
    if not longs:
        return pd.DataFrame(columns=["SampleID", treatment_col, "variable", "value"])
    return pd.concat(longs, ignore_index=True)


def _means_per_treatment(long_df: pd.DataFrame, treatment_col: str = "Treatment"
                          ) -> dict[str, dict[str, float]]:
    """{variable: {treatment: mean}}"""
    out: dict[str, dict[str, float]] = {}
    if long_df.empty:
        return out
    grouped = (long_df.dropna(subset=["value"])
               .groupby(["variable", treatment_col])["value"].mean())
    for (var, t), m in grouped.items():
        out.setdefault(var, {})[t] = float(m)
    return out


# ---------------------------------------------------------------------------
# 单变量趋势识别
# ---------------------------------------------------------------------------
def _trend_note(means: dict[str, float], group_order: Sequence[str],
                control: str = "Control") -> str:
    """从 means 中判断常见趋势:单调、加性偏离、Warming/Nitrogen 反向等。"""
    if not means or not all(g in means for g in group_order):
        return ""

    vals = [means[g] for g in group_order]
    notes: list[str] = []

    # 单调
    if all(b > a for a, b in zip(vals, vals[1:])):
        notes.append("沿处理强度单调上升")
    elif all(b < a for a, b in zip(vals, vals[1:])):
        notes.append("沿处理强度单调下降")

    # 加性 vs 交互(W+N 相对 W + N - C 的偏差占总动态范围)
    if all(g in means for g in (control, "Warming", "Nitrogen", "Warming+Nitrogen")):
        wn_obs = means["Warming+Nitrogen"]
        wn_add = means["Warming"] + means["Nitrogen"] - means[control]
        rng = max(vals) - min(vals)
        if rng > 0:
            dev = (wn_obs - wn_add) / rng
            if dev > 0.30:
                notes.append("W+N 高于 W、N 加性预期(协同放大)")
            elif dev < -0.30:
                notes.append("W+N 低于 W、N 加性预期(交互抵消)")

    # Warming 与 Nitrogen 反向
    if all(g in means for g in (control, "Warming", "Nitrogen")):
        dW = means["Warming"] - means[control]
        dN = means["Nitrogen"] - means[control]
        if dW * dN < 0 and abs(dW) > 0 and abs(dN) > 0:
            notes.append("Warming 与 Nitrogen 单一处理作用方向相反")

    return "; ".join(notes)


def _describe_variable(
    row: pd.Series,
    means: Optional[dict[str, float]],
    group_order: Sequence[str],
    control: str,
) -> Optional[str]:
    p = row.get("p", float("nan"))
    if pd.isna(p) or p >= 0.05:
        return None
    var = row["variable"]
    method = row.get("method", "")
    sig = _sig_mark(p)
    letters = _parse_letters(row.get("letters", ""))

    # 各处理 vs Control 的方向描述
    parts: list[str] = []
    ctrl_mean = (means or {}).get(control, float("nan"))
    ctrl_letter = letters.get(control, "")
    for g in group_order:
        if g == control:
            continue
        g_letter = letters.get(g, "")
        if ctrl_letter and g_letter and _share_letter(ctrl_letter, g_letter):
            continue  # 与 Control 不显著
        treat_mean = (means or {}).get(g, float("nan"))
        arrow = _arrow(treat_mean, ctrl_mean)
        pct = _pct_change(treat_mean, ctrl_mean)
        pct_str = f"({pct})" if pct else ""
        parts.append(f"{g}{arrow}{pct_str}")

    if not parts:
        # 与 Control 都不显著,但整体 p<0.05 → 是 Treatment 之间的差异
        non_ctrl = [g for g in group_order if g != control]
        if len(non_ctrl) >= 2:
            # 两两找出字母组差异最显著的对
            letter_pairs = []
            for i, gi in enumerate(non_ctrl):
                for gj in non_ctrl[i + 1:]:
                    li = letters.get(gi, "")
                    lj = letters.get(gj, "")
                    if li and lj and not _share_letter(li, lj):
                        letter_pairs.append(f"{gi}≠{gj}")
            if letter_pairs:
                parts.append("处理间差异: " + ", ".join(letter_pairs))
            else:
                parts.append("仅总体存在显著差异(两两 posthoc 未达 0.05)")
        else:
            parts.append("处理间存在显著差异")

    direction_str = ", ".join(parts)
    letter_str = "/".join(letters.get(g, "") for g in group_order)
    trend = _trend_note(means or {}, group_order, control)
    trend_str = f" — {trend}" if trend else ""

    return (f"- **{var}** ({method}, p={p:.3g}{sig}; CLD {letter_str}): "
            f"{direction_str}{trend_str}")


# ---------------------------------------------------------------------------
# 主函数
# ---------------------------------------------------------------------------
def describe_horizon(
    comparison_csv: Path,
    data_dir: Path,
    horizon_label: str,
    group_order: Sequence[str],
    control: str = "Control",
    modules: Optional[dict[str, list[str]]] = None,
) -> str:
    """生成单个 Horizon 的分模块详细描述。"""
    modules = modules or DEFAULT_MODULES
    df = pd.read_csv(comparison_csv)
    if df.empty:
        return f"## {horizon_label} 层\n*无可用数据。*\n"

    long = _load_within_horizon_long(data_dir, horizon=horizon_label)
    means_lookup = _means_per_treatment(long)

    n_total = len(df)
    sig_mask = df["p"] < 0.05
    n_sig = int(sig_mask.sum())
    n_sig_strong = int((df["p"] < 0.01).sum())
    n_sig_very = int((df["p"] < 0.001).sum())

    out = [f"## {horizon_label} 层 (n_var = {n_total})"]
    out.append(
        f"\n**总览**:在 4 个 Treatment 之间,有 **{n_sig}/{n_total}** "
        f"个指标显著响应(p<0.05),其中 {n_sig_strong} 个高度显著(p<0.01)、"
        f"{n_sig_very} 个极显著(p<0.001)。\n"
    )

    accounted: set[str] = set()
    for module_name, var_list in modules.items():
        sub = df[df["variable"].isin(var_list)]
        if sub.empty:
            continue
        sig_sub = sub[sub["p"] < 0.05]
        out.append(f"### {module_name}")
        out.append(f"*共 {len(sub)} 个指标,显著 {len(sig_sub)} 个。*\n")
        if sig_sub.empty:
            out.append("(本模块所有指标对处理均无显著响应。)\n")
        else:
            for _, row in sig_sub.iterrows():
                line = _describe_variable(row, means_lookup.get(row["variable"]),
                                          group_order, control)
                if line:
                    out.append(line)
            out.append("")
        accounted.update(sub["variable"].tolist())

    # 未归类到模块的变量(防漏)
    leftover = df[~df["variable"].isin(accounted)]
    leftover_sig = leftover[leftover["p"] < 0.05]
    if not leftover_sig.empty:
        out.append("### 其他显著指标")
        for _, row in leftover_sig.iterrows():
            line = _describe_variable(row, means_lookup.get(row["variable"]),
                                      group_order, control)
            if line:
                out.append(line)
        out.append("")

    return "\n".join(out)


def cross_horizon_summary(
    o_csv: Path, m_csv: Path,
    horizon_labels: tuple[str, str] = ("Organic", "Mineral"),
) -> str:
    """对比 O 层和 M 层的显著性模式,找出'层敏感'的指标。"""
    if not o_csv.exists() or not m_csv.exists():
        return ""
    o = pd.read_csv(o_csv).set_index("variable")
    m = pd.read_csv(m_csv).set_index("variable")
    common = sorted(set(o.index) & set(m.index))
    if not common:
        return ""

    only_o, only_m, both, neither = [], [], [], []
    for v in common:
        op = o.at[v, "p"] if "p" in o.columns else float("nan")
        mp = m.at[v, "p"] if "p" in m.columns else float("nan")
        op_ok = (not pd.isna(op)) and op < 0.05
        mp_ok = (not pd.isna(mp)) and mp < 0.05
        if op_ok and mp_ok:
            both.append(v)
        elif op_ok:
            only_o.append(v)
        elif mp_ok:
            only_m.append(v)
        else:
            neither.append(v)

    a, b = horizon_labels
    out = [f"## {a} 层 vs {b} 层 响应模式对比 (共 {len(common)} 个指标)"]
    out.append("")
    out.append(f"- **两层均显著** ({len(both)}): {', '.join(both) if both else '无'}")
    out.append(f"- **仅 {a} 层显著** ({len(only_o)}): {', '.join(only_o) if only_o else '无'}")
    out.append(f"- **仅 {b} 层显著** ({len(only_m)}): {', '.join(only_m) if only_m else '无'}")
    out.append(f"- **两层都不显著** ({len(neither)})")
    return "\n".join(out)


def describe_two_way_anova(
    twa_csv: Path,
    factor_a_label: str = "Treatment",
    factor_b_label: str = "Horizon",
) -> str:
    """汇总 two-way ANOVA:每个变量 Treatment / Horizon / 交互 三个 p。"""
    if not twa_csv.exists():
        return ""
    df = pd.read_csv(twa_csv)
    # 过滤掉 Residual
    df = df[~df["term"].str.contains("Residual", na=False)]
    if df.empty:
        return ""

    # 解析 term -> short label
    def _term_short(t: str) -> str:
        if "C(Q('" + factor_a_label + "'))" in t and ":" in t:
            return "interaction"
        if "C(Q('" + factor_a_label + "'))" in t:
            return factor_a_label
        if "C(Q('" + factor_b_label + "'))" in t:
            return factor_b_label
        return t

    df = df.copy()
    df["term_short"] = df["term"].apply(_term_short)

    # 按 value_col 透视: term_short × p
    p_col = "PR(>F)" if "PR(>F)" in df.columns else "p"
    if p_col not in df.columns:
        return ""
    wide = df.pivot_table(index="value_col", columns="term_short",
                           values=p_col, aggfunc="first")

    out = [f"## 双因子方差分析 ({factor_a_label} × {factor_b_label})"]
    out.append("")
    if factor_a_label in wide.columns:
        sig_a = wide[wide[factor_a_label] < 0.05].index.tolist()
        out.append(f"- **{factor_a_label} 主效应显著** ({len(sig_a)}): "
                   f"{', '.join(sig_a) if sig_a else '无'}")
    if factor_b_label in wide.columns:
        sig_b = wide[wide[factor_b_label] < 0.05].index.tolist()
        out.append(f"- **{factor_b_label} 主效应显著** ({len(sig_b)}): "
                   f"{', '.join(sig_b) if sig_b else '无'}")
    if "interaction" in wide.columns:
        sig_i = wide[wide["interaction"] < 0.05].index.tolist()
        out.append(f"- **{factor_a_label} × {factor_b_label} 交互显著** ({len(sig_i)}): "
                   f"{', '.join(sig_i) if sig_i else '无'}")
    return "\n".join(out)


def compose_narrative(
    tables_dir: Path,
    data_dir: Path,
    group_order: Sequence[str],
    horizons: Sequence[str] = ("Organic", "Mineral"),
    control: str = "Control",
    modules: Optional[dict[str, list[str]]] = None,
    title: str = "实验结果自动叙述报告",
) -> str:
    """生成完整的中文 Markdown 描述报告。"""
    parts: list[str] = [f"# {title}\n"]
    parts.append("> 自动从统计输出生成,仅描述显著响应(p<0.05)。"
                 "方向与变化幅度基于各组均值,趋势识别基于 CLD 字母 + 加性预期偏差。\n")

    # 各 Horizon 详写
    for h in horizons:
        comp = tables_dir / f"03_group_comparison_{h}.csv"
        if not comp.exists():
            continue
        parts.append(describe_horizon(comp, data_dir, h, group_order,
                                      control=control, modules=modules))

    # 跨层对比
    if len(horizons) >= 2:
        a, b = horizons[0], horizons[1]
        parts.append(cross_horizon_summary(
            tables_dir / f"03_group_comparison_{a}.csv",
            tables_dir / f"03_group_comparison_{b}.csv",
            horizon_labels=(a, b),
        ))

    # 双因子 ANOVA
    twa = tables_dir / "04_two_way_anova.csv"
    if twa.exists():
        parts.append(describe_two_way_anova(twa))

    return "\n\n".join(p for p in parts if p)
