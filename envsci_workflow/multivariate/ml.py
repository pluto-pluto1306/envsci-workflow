"""机器学习:随机森林回归 / 分类 + SHAP 解释。"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_val_score, train_test_split

from ..plots.basic import _save_or_show
from ..utils import get_logger

log = get_logger(__name__)


def random_forest_regression(
    X: pd.DataFrame,
    y: pd.Series,
    n_estimators: int = 500,
    test_size: float = 0.25,
    cv: int = 5,
    random_state: int = 0,
    importance: str = "permutation",
) -> dict:
    """随机森林回归:返回拟合模型、performance、feature importance。"""
    Xc = X.select_dtypes(include=[np.number]).copy()
    yc = pd.to_numeric(y, errors="coerce")
    mask = Xc.notna().all(axis=1) & yc.notna()
    Xc, yc = Xc[mask], yc[mask]

    rf = RandomForestRegressor(n_estimators=n_estimators, random_state=random_state, n_jobs=-1)
    Xtr, Xte, ytr, yte = train_test_split(Xc, yc, test_size=test_size, random_state=random_state)
    rf.fit(Xtr, ytr)
    pred_te = rf.predict(Xte)
    perf = {
        "r2_test": float(r2_score(yte, pred_te)),
        "rmse_test": float(np.sqrt(mean_squared_error(yte, pred_te))),
        "n_train": int(len(Xtr)),
        "n_test": int(len(Xte)),
    }
    if cv and cv > 1 and len(Xc) >= cv:
        kf = KFold(n_splits=cv, shuffle=True, random_state=random_state)
        cv_scores = cross_val_score(rf, Xc, yc, cv=kf, scoring="r2", n_jobs=-1)
        perf["cv_r2_mean"] = float(np.mean(cv_scores))
        perf["cv_r2_std"] = float(np.std(cv_scores))

    if importance == "permutation":
        from sklearn.inspection import permutation_importance
        pi = permutation_importance(rf, Xte, yte, n_repeats=10,
                                    random_state=random_state, n_jobs=-1)
        imp = pd.DataFrame({
            "feature": Xc.columns,
            "importance_mean": pi.importances_mean,
            "importance_std": pi.importances_std,
        }).sort_values("importance_mean", ascending=False).reset_index(drop=True)
    else:
        imp = pd.DataFrame({
            "feature": Xc.columns,
            "importance": rf.feature_importances_,
        }).sort_values("importance", ascending=False).reset_index(drop=True)
    return {
        "model": rf, "X": Xc, "y": yc,
        "X_train": Xtr, "X_test": Xte, "y_train": ytr, "y_test": yte,
        "performance": perf, "importance": imp,
    }


def random_forest_classification(
    X: pd.DataFrame,
    y: pd.Series,
    n_estimators: int = 500,
    test_size: float = 0.25,
    random_state: int = 0,
) -> dict:
    """随机森林分类。"""
    Xc = X.select_dtypes(include=[np.number]).copy()
    yc = y.astype(str)
    mask = Xc.notna().all(axis=1) & yc.notna()
    Xc, yc = Xc[mask], yc[mask]
    rf = RandomForestClassifier(n_estimators=n_estimators, random_state=random_state, n_jobs=-1)
    Xtr, Xte, ytr, yte = train_test_split(Xc, yc, test_size=test_size, random_state=random_state, stratify=yc)
    rf.fit(Xtr, ytr)
    pred = rf.predict(Xte)
    perf = {"accuracy_test": float(accuracy_score(yte, pred)),
            "n_train": int(len(Xtr)), "n_test": int(len(Xte))}
    imp = pd.DataFrame({"feature": Xc.columns, "importance": rf.feature_importances_}).sort_values(
        "importance", ascending=False).reset_index(drop=True)
    return {"model": rf, "X": Xc, "y": yc, "performance": perf, "importance": imp,
            "X_test": Xte, "y_test": yte}


def shap_summary(
    model,
    X: pd.DataFrame,
    max_display: int = 20,
    save_path: Optional[str | Path] = None,
    plot_type: str = "bar",
) -> Optional[pd.DataFrame]:
    """计算 SHAP 值,绘制 summary plot,返回每个 feature 的 |SHAP| 均值排名。

    需要 shap 包。失败时返回 None。"""
    try:
        import shap
    except ImportError:
        log.warning("未安装 shap,跳过 SHAP 解释")
        return None
    try:
        explainer = shap.TreeExplainer(model)
        sv = explainer.shap_values(X)
        if isinstance(sv, list):
            sv_arr = np.mean([np.abs(v) for v in sv], axis=0)
        else:
            sv_arr = sv
        # summary 图
        plt.figure(figsize=(8, 6))
        shap.summary_plot(sv, X, plot_type=plot_type,
                          max_display=max_display, show=False)
        if save_path:
            Path(save_path).parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            plt.close()
        else:
            plt.show()
        # 全局重要性
        mean_abs = pd.DataFrame({
            "feature": X.columns,
            "mean_abs_shap": np.abs(sv_arr).mean(axis=0) if sv_arr.ndim == 2 else np.abs(sv_arr),
        }).sort_values("mean_abs_shap", ascending=False).reset_index(drop=True)
        return mean_abs
    except Exception as e:
        log.warning(f"SHAP 计算失败: {e}")
        return None
