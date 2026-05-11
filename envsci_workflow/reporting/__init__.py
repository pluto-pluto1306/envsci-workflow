"""结果叙述与变化总览模块。

主要 API:
- narrative.compose_narrative(...)  生成中文 Markdown 报告
- overview.overview_heatmap(...)    生成变化总览热图(log2FC)
"""
from .narrative import (
    compose_narrative,
    describe_horizon,
    describe_two_way_anova,
    cross_horizon_summary,
)
from .overview import overview_heatmap

__all__ = [
    "compose_narrative",
    "describe_horizon",
    "describe_two_way_anova",
    "cross_horizon_summary",
    "overview_heatmap",
]
