"""图表类型推荐系统:根据指标特征自动匹配最佳图表,
同时支持用户逐条指定。

设计原则:
- 默认模式:输入指标 → 自动推断数据结构 → 推荐图表
- 指定模式:用户显式选择图表类型
- 所有推荐附带简短理由,便于用户决策
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional, Sequence

import pandas as pd


class ChartType(Enum):
    """支持的图表类型枚举。"""
    BOXPLOT = auto()
    BARplot = auto()
    VIOLIN = auto()
    SPLIT_VIOLIN = auto()
    FACET_VIOLIN = auto()
    VIOLIN_MATRIX = auto()
    EFFECT_SIZE = auto()
    EFFECT_SIZE_MATRIX = auto()
    SCATTER = auto()
    LINE = auto()
    HEATMAP = auto()
    PCA_BIPLOT = auto()
    NMDS = auto()
    CORR_HEATMAP = auto()
    STACKED_BAR = auto()
    VAN_KREVELEN = auto()


# 图表类型 → 人类可读名称
CHART_LABELS = {
    ChartType.BOXPLOT: "箱线图 (Boxplot)",
    ChartType.BARplot: "柱状图 (Barplot)",
    ChartType.VIOLIN: "小提琴图 (Violin)",
    ChartType.VIOLIN: "左右分色小提琴图 (Split Violin)",
    ChartType.FACET_VIOLIN: "分面小提琴图 (Facet Violin)",
    ChartType.VIOLIN_MATRIX: "小提琴图矩阵 (Violin Matrix)",
    ChartType.EFFECT_SIZE: "效应量图 (Effect Size)",
    ChartType.EFFECT_SIZE_MATRIX: "效应量矩阵 (Effect Size Matrix)",
    ChartType.SCATTER: "散点图 (Scatter)",
    ChartType.LINE: "折线图 (Line)",
    ChartType.HEATMAP: "热图 (Heatmap)",
    ChartType.PCA_BIPLOT: "PCA 双标图",
    ChartType.NMDS: "NMDS 排序图",
    ChartType.CORR_HEATMAP: "相关性热图",
    ChartType.STACKED_BAR: "堆叠柱状图",
    ChartType.VAN_KREVELEN: "Van Krevelen 图",
}


# 指标语义分类 → 默认图表推荐
# 每个分类对应:首选图,备选图列表
INDICATOR_CLASS_DEFAULTS = {
    "content": {           # 含量/浓度类: SOC, TN, DOC, MBC, BC...
        "primary": ChartType.VIOLIN,
        "alternatives": [ChartType.BOXPLOT, ChartType.BARplot, ChartType.EFFECT_SIZE],
        "reason": "含量数据通常需要展示分布形态+组间对比;分组并排小提琴图最直观",
    },
    "ratio": {             # 比值类: C/N, BC/SOC, qCO2...
        "primary": ChartType.VIOLIN,
        "alternatives": [ChartType.EFFECT_SIZE, ChartType.BOXPLOT, ChartType.BARplot],
        "reason": "比值数据分布可能偏态,小提琴图能更好展示;效应量图可补充展示处理效应大小",
    },
    "composition": {       # 组成/百分比: NMR 官能团, BPCA, 群落组成...
        "primary": ChartType.STACKED_BAR,
        "alternatives": [ChartType.VIOLIN, ChartType.BARplot],
        "reason": "组成数据各部分之和为 100%,堆叠柱状图最直观展示相对比例变化",
    },
    "spectral": {          # 光谱/谱图: NMR, FTIR, XPS...
        "primary": ChartType.LINE,
        "alternatives": [ChartType.SCATTER],
        "reason": "光谱数据是连续序列,折线图最适合展示峰形和位移",
    },
    "optical": {           # 光学指数: SUVA254, FI, HIX, BIX...
        "primary": ChartType.VIOLIN,
        "alternatives": [ChartType.BOXPLOT, ChartType.BARplot],
        "reason": "DOM 光学指标通常范围有限,小提琴图+箱线图组合展示分布",
    },
    "molecular": {         # 分子指标: H/C, O/C, DBE, NOSC...
        "primary": ChartType.VAN_KREVELEN,
        "alternatives": [ChartType.SCATTER, ChartType.HEATMAP],
        "reason": "分子组成数据适合 van Krevelen 图;单指标可用散点图展示分布",
    },
    "diversity": {         # 多样性指数: Shannon, Chao1, PD...
        "primary": ChartType.VIOLIN,
        "alternatives": [ChartType.BOXPLOT, ChartType.BARplot],
        "reason": "多样性指数通常为单值,组间比较用小提琴图或箱线图",
    },
    "abundance": {         # 丰度/计数类
        "primary": ChartType.BARplot,
        "alternatives": [ChartType.BOXPLOT, ChartType.VIOLIN],
        "reason": "丰度数据零值较多时,柱状图比小提琴图更清晰",
    },
    "generic": {           # 通用/未分类
        "primary": ChartType.BOXPLOT,
        "alternatives": [ChartType.BARplot, ChartType.VIOLIN],
        "reason": "默认使用最通用的箱线图,同时提供柱状图和小提琴图备选",
    },
}


# 指标名关键字 → 语义分类映射
# 用于自动推断指标类型
INDICATOR_KEYWORDS = {
    "content": [
        "soc", "tn", "tc", "doc", "tdn", "don", "dt", "bc", "dbc",
        "mbc", "br", "respiration", "co2", "ch4", "nh4", "no3",
        "p", "k", "ca", "mg", "fe", "mn", "cu", "zn", "pb", "cd",
        "moisture", "water", "clay", "silt", "sand",
    ],
    "ratio": [
        "ratio", "/", "cn", "cp", "np", "bc_soc", "dbc_doc", "dbc_bc",
        "qco2", " metabolic", "quotient", "e2_e3", "sr", "fi", "hix", "bix",
    ],
    "composition": [
        "alkyl", "oalkyl", "aromatic", "phenolic", "carboxyl", "carbonyl",
        "aliphatic", "hydrophobic", "hydrophilic",
        "b3ca", "b4ca", "b5ca", "b6ca",
        "cho", "chon", "chos", "chons",
        "relative", "abundance", "proportion", "percent",
    ],
    "spectral": [
        "nmr", "ftir", "xps", "uv", "fluorescence", "emission", "excitation",
        "spectrum", "peak", "chemical_shift", "binding_energy",
    ],
    "optical": [
        "suva", "a350", "e2_e3", "sr", "fi", "hix", "bix", "fmax",
        "s275_295", "s350_400", "slope",
    ],
    "molecular": [
        "h_c", "o_c", "dbe", "aimod", "nosc", "mw", "mass",
        "vk_class", "formula", "compound",
    ],
    "diversity": [
        "shannon", "chao", "simpson", "richness", "evenness", "pielou",
        "faith", "pd", "alpha_div", "diversity",
    ],
    "abundance": [
        "count", "reads", "otu", "asv", "gene", "copy", "cell",
    ],
}


def classify_indicator(col_name: str) -> str:
    """根据列名关键字推断指标语义分类。

    优先匹配最长关键字(最具体),避免短关键字误匹配
    (如 'uv' 误匹配 'suva254')。
    """
    name_lower = col_name.lower().replace("-", "_").replace(".", "_")
    best_match = None
    best_len = 0
    for category, keywords in INDICATOR_KEYWORDS.items():
        for kw in keywords:
            if kw in name_lower and len(kw) > best_len:
                best_match = category
                best_len = len(kw)
    return best_match or "generic"


def classify_indicators(col_names: Sequence[str]) -> dict[str, str]:
    """批量分类多个指标。"""
    return {c: classify_indicator(c) for c in col_names}


@dataclass
class ChartRecommendation:
    """单指标的图表推荐结果。"""
    indicator: str
    indicator_class: str
    primary: ChartType
    alternatives: list[ChartType]
    reason: str
    # 数据结构推断
    n_groups: int = 0
    is_time_series: bool = False
    has_two_treatments: bool = False
    # 用户覆盖
    user_choice: Optional[ChartType] = None

    def final_chart(self) -> ChartType:
        """返回最终采用的图表类型(用户覆盖 > 默认推荐)。"""
        return self.user_choice or self.primary

    def summary(self) -> str:
        """人类可读的推荐摘要。"""
        choice = self.final_chart()
        lines = [
            f"指标: {self.indicator} (分类: {self.indicator_class})",
            f"  推荐图表: {CHART_LABELS[choice]}",
            f"  理由: {self.reason}",
        ]
        if self.user_choice:
            lines.append(f"  [用户指定: {CHART_LABELS[self.user_choice]}]")
        else:
            alts = ", ".join(CHART_LABELS[a] for a in self.alternatives[:3])
            lines.append(f"  备选: {alts}")
        return "\n".join(lines)


class ChartRecommender:
    """图表推荐器:分析数据特征,为每个指标生成推荐。"""

    def __init__(self, df: pd.DataFrame, group_col: Optional[str] = None,
                 time_col: Optional[str] = None, hue_col: Optional[str] = None):
        self.df = df
        self.group_col = group_col
        self.time_col = time_col
        self.hue_col = hue_col

    def recommend_for_indicator(self, col: str) -> ChartRecommendation:
        """为单个指标生成推荐。"""
        ind_class = classify_indicator(col)
        defaults = INDICATOR_CLASS_DEFAULTS.get(ind_class, INDICATOR_CLASS_DEFAULTS["generic"])

        # 推断数据结构特征
        n_groups = 0
        has_two_treatments = False
        is_time_series = False

        if self.group_col and self.group_col in self.df.columns:
            groups = self.df[self.group_col].dropna().unique()
            n_groups = len(groups)
            has_two_treatments = n_groups == 2

        if self.time_col and self.time_col in self.df.columns:
            times = self.df[self.time_col].dropna().unique()
            is_time_series = len(times) >= 2

        # 根据数据结构微调推荐
        primary = defaults["primary"]
        alternatives = list(defaults["alternatives"])
        reason = defaults["reason"]

        # 如果恰好 2 组且有时间序列,优先 split_violin + effect_size
        if has_two_treatments and is_time_series:
            if ind_class in ("content", "ratio", "optical", "diversity"):
                primary = ChartType.VIOLIN
                if ChartType.EFFECT_SIZE not in alternatives:
                    alternatives.insert(0, ChartType.EFFECT_SIZE)
                reason += ";检测到 2 组×多时间点设计,左右分色小提琴图可最直观展示组间差异随时间的演变"

        # 如果多指标且同类别,推荐矩阵图
        # (在批量推荐时处理)

        return ChartRecommendation(
            indicator=col,
            indicator_class=ind_class,
            primary=primary,
            alternatives=alternatives,
            reason=reason,
            n_groups=n_groups,
            is_time_series=is_time_series,
            has_two_treatments=has_two_treatments,
        )

    def recommend_batch(self, cols: Sequence[str]) -> list[ChartRecommendation]:
        """批量推荐多个指标。"""
        recs = [self.recommend_for_indicator(c) for c in cols]

        # 如果多个同类指标,建议矩阵图
        from collections import Counter
        classes = [r.indicator_class for r in recs]
        class_counts = Counter(classes)

        for rec in recs:
            if class_counts[rec.indicator_class] >= 3:
                if rec.indicator_class in ("content", "ratio", "optical", "diversity"):
                    if ChartType.VIOLIN_MATRIX not in rec.alternatives:
                        rec.alternatives.append(ChartType.VIOLIN_MATRIX)
                elif rec.indicator_class == "composition":
                    if ChartType.STACKED_BAR not in rec.alternatives:
                        rec.alternatives.append(ChartType.STACKED_BAR)

        return recs

    def generate_plan(self, cols: Sequence[str],
                      user_overrides: Optional[dict[str, ChartType]] = None) -> "ChartPlan":
        """生成完整的绘图计划,支持用户覆盖。"""
        recs = self.recommend_batch(cols)
        if user_overrides:
            for rec in recs:
                if rec.indicator in user_overrides:
                    rec.user_choice = user_overrides[rec.indicator]
        return ChartPlan(recommendations=recs)


@dataclass
class ChartPlan:
    """完整的绘图计划。"""
    recommendations: list[ChartRecommendation] = field(default_factory=list)

    def summary_table(self) -> pd.DataFrame:
        """输出计划摘要表。"""
        rows = []
        for r in self.recommendations:
            rows.append({
                "指标": r.indicator,
                "分类": r.indicator_class,
                "推荐图表": CHART_LABELS[r.primary],
                "最终采用": CHART_LABELS[r.final_chart()],
                "是否用户指定": r.user_choice is not None,
                "理由": r.reason.split(";")[0],
            })
        return pd.DataFrame(rows)

    def export_plan(self, path: str) -> None:
        """导出计划为 CSV。"""
        self.summary_table().to_csv(path, index=False, encoding="utf-8-sig")

    def __str__(self) -> str:
        lines = ["=" * 60, "图表绘制计划", "=" * 60]
        for r in self.recommendations:
            lines.append("")
            lines.append(r.summary())
        lines.append("")
        lines.append("=" * 60)
        return "\n".join(lines)
