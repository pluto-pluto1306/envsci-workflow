"""plots: boxplot / barplot / PCA biplot / 相关性热图 / Van Krevelen 等。"""
from . import theme  # noqa: F401  导入即应用全局字体 + 4 色调色板
from .theme import DEFAULT_PALETTE, get_palette, configure_matplotlib, configure_seaborn
from .basic import boxplot, barplot
from .multivariate import pca_biplot
from .heatmap import correlation_heatmap

__all__ = [
    "boxplot", "barplot", "pca_biplot", "correlation_heatmap",
    "DEFAULT_PALETTE", "get_palette",
    "configure_matplotlib", "configure_seaborn",
]
