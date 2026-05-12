"""plots: boxplot / barplot / violin / effect_size / PCA biplot / 相关性热图 / Van Krevelen 等。"""
from . import theme  # noqa: F401  导入即应用全局字体 + 4 色调色板
from .theme import DEFAULT_PALETTE, TREATMENT_COLORS, get_palette, configure_matplotlib, configure_seaborn
from .basic import boxplot, barplot
from .multivariate import pca_biplot
from .heatmap import correlation_heatmap
from .violin import grouped_violin, split_violin, facet_violin, violin_matrix
from .effect_size import effect_size_plot, effect_size_matrix
from .diagnostics import (
    qq_plot, residual_vs_fitted_plot, sd_comparison_plot,
    normality_dashboard, assumption_heatmap,
)
from .chart_selector import (
    ChartRecommender, ChartPlan, ChartRecommendation, ChartType, CHART_LABELS,
    classify_indicator, classify_indicators, INDICATOR_CLASS_DEFAULTS,
)

__all__ = [
    # 基础图
    "boxplot", "barplot",
    # 小提琴图
    "grouped_violin", "split_violin", "facet_violin", "violin_matrix",
    # 效应量图
    "effect_size_plot", "effect_size_matrix",
    # 多变量图
    "pca_biplot", "correlation_heatmap",
    # 图表推荐系统
    "ChartRecommender", "ChartPlan", "ChartRecommendation", "ChartType", "CHART_LABELS",
    "classify_indicator", "classify_indicators", "INDICATOR_CLASS_DEFAULTS",
    # 统计诊断图
    "qq_plot", "residual_vs_fitted_plot", "sd_comparison_plot",
    "normality_dashboard", "assumption_heatmap",
    # 主题
    "DEFAULT_PALETTE", "get_palette",
    "configure_matplotlib", "configure_seaborn",
]
