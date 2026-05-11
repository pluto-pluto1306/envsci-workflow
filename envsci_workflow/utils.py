"""通用工具:路径管理、日志、数值小工具。"""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd


def get_logger(name: str = "envsci_workflow", level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        h = logging.StreamHandler()
        h.setFormatter(logging.Formatter("[%(asctime)s][%(levelname)s] %(name)s: %(message)s",
                                         datefmt="%Y-%m-%d %H:%M:%S"))
        logger.addHandler(h)
    logger.setLevel(level)
    return logger


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def numeric_columns(df: pd.DataFrame, exclude: Iterable[str] | None = None) -> list[str]:
    """返回数据框中所有数值列名,可排除指定列(如 SampleID 数值化误判)。"""
    exclude = set(exclude or [])
    return [c for c in df.select_dtypes(include=[np.number]).columns if c not in exclude]


def safe_div(a, b):
    """安全除法,b==0 或缺失返回 NaN。"""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    out = np.full_like(a, np.nan, dtype=float)
    mask = (b != 0) & np.isfinite(b) & np.isfinite(a)
    out[mask] = a[mask] / b[mask]
    return out


def pretty_pvalue(p: float) -> str:
    """把 p 值格式化成易读字符串。"""
    if pd.isna(p):
        return "NA"
    if p < 0.001:
        return "<0.001"
    return f"{p:.3f}"


def stars(p: float) -> str:
    """显著性星号 (*** ** * ns)。"""
    if pd.isna(p):
        return ""
    if p < 0.001:
        return "***"
    if p < 0.01:
        return "**"
    if p < 0.05:
        return "*"
    return "ns"
