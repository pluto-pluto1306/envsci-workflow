"""stats: 描述统计、正态性检验、组间比较、事后检验、混合模型。"""
from .descriptive import descriptive_stats
from .normality import normality_test, levene_test, normality_summary
from .comparison import auto_compare, two_way_anova, summary_pvalue_table, permutation_two_sample
from .posthoc import tukey_hsd, games_howell, dunn_test, compact_letter_display
from .mixed_model import linear_mixed_model

__all__ = [
    "descriptive_stats",
    "normality_test", "levene_test", "normality_summary",
    "auto_compare", "two_way_anova", "summary_pvalue_table", "permutation_two_sample",
    "tukey_hsd", "games_howell", "dunn_test", "compact_letter_display",
    "linear_mixed_model",
]
