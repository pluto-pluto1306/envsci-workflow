"""线性混合效应模型 (LMM):用于时序 / 区组 / 重复测量设计。"""
from __future__ import annotations

from typing import Iterable, Optional

import numpy as np
import pandas as pd

from ..utils import get_logger

log = get_logger(__name__)


def linear_mixed_model(
    df: pd.DataFrame,
    value_col: str,
    fixed_effects: Iterable[str],
    random_effect: str,
    re_formula: Optional[str] = None,
    method: str = "lbfgs",
) -> dict:
    """拟合 LMM。

    Parameters
    ----------
    value_col : 因变量
    fixed_effects : 固定效应自变量(逗号串成 formula)
    random_effect : 分组变量(如 SiteID 或 Block)
    re_formula : 随机效应的公式,默认 "1" (随机截距)。例如 "1+Time" 表示随机截距+随机斜率。
    """
    import statsmodels.formula.api as smf
    fixed_effects = list(fixed_effects)
    sub = df[[value_col, *fixed_effects, random_effect]].dropna().copy()
    sub[value_col] = pd.to_numeric(sub[value_col], errors="coerce")
    sub = sub.dropna()
    fe = " + ".join(f"C(Q('{c}'))" if sub[c].dtype == object or pd.api.types.is_categorical_dtype(sub[c])
                    else f"Q('{c}')" for c in fixed_effects)
    formula = f"Q('{value_col}') ~ {fe}" if fe else f"Q('{value_col}') ~ 1"
    md = smf.mixedlm(formula, sub, groups=sub[random_effect],
                     re_formula=re_formula)
    result = md.fit(method=method, reml=True)
    coef = result.summary().tables[1]
    coef_df = pd.DataFrame(coef.data[1:], columns=coef.data[0]).rename(columns={"": "term"})
    coef_df["term"] = coef_df["term"].astype(str)

    # 转换 p 列(可能是字符串)
    if "P>|z|" in coef_df.columns:
        coef_df["p"] = pd.to_numeric(coef_df["P>|z|"], errors="coerce")
    else:
        coef_df["p"] = np.nan

    return {
        "value_col": value_col,
        "fixed_effects": fixed_effects,
        "random_effect": random_effect,
        "formula": formula,
        "loglik": float(result.llf),
        "aic": float(result.aic),
        "bic": float(result.bic),
        "converged": bool(result.converged),
        "coef": coef_df,
        "model": result,
    }
