"""Statistical summaries, diagnostics, comparisons, and mixed models."""

from .comparison import (
    auto_compare,
    permutation_two_sample,
    permutation_welch_anova,
    summary_pvalue_table,
    two_way_anova,
    welch_anova,
)
from .descriptive import descriptive_stats
from .effect_size import (
    effect_size_for_test,
    epsilon_squared,
    eta_squared,
    hedges_g,
    rank_biserial_from_u,
)
from .mixed_model import linear_mixed_model
from .normality import levene_test, normality_summary, normality_test
from .posthoc import (
    adjust_pvalues,
    compact_letter_display,
    dunn_test,
    games_howell,
    tukey_hsd,
)

__all__ = [
    "descriptive_stats",
    "normality_test",
    "levene_test",
    "normality_summary",
    "auto_compare",
    "two_way_anova",
    "summary_pvalue_table",
    "permutation_two_sample",
    "permutation_welch_anova",
    "welch_anova",
    "hedges_g",
    "rank_biserial_from_u",
    "eta_squared",
    "epsilon_squared",
    "effect_size_for_test",
    "tukey_hsd",
    "games_howell",
    "dunn_test",
    "compact_letter_display",
    "adjust_pvalues",
    "linear_mixed_model",
]
