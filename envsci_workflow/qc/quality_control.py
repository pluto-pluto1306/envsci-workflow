"""质量控制:SampleID 一致性、平行样数量、缺失值、异常值。"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import numpy as np
import pandas as pd

from ..utils import ensure_dir, get_logger, numeric_columns

log = get_logger(__name__)


# ---------------------------------------------------------------------------
# 单项检查函数
# ---------------------------------------------------------------------------
def check_sample_id_consistency(
    tables: Dict[str, pd.DataFrame],
    reference: str = "metadata",
) -> pd.DataFrame:
    """检查所有表的 SampleID 是否与 reference 表一致。

    返回每张表的:n_samples、未在 reference 中的、reference 中缺失的。"""
    if reference not in tables:
        log.warning(f"参考表 {reference} 不存在,改用全集并集")
        ref_ids = set()
        for df in tables.values():
            if "SampleID" in df.columns:
                ref_ids |= set(df["SampleID"].dropna().astype(str))
    else:
        ref_ids = set(tables[reference]["SampleID"].dropna().astype(str))

    rows = []
    for name, df in tables.items():
        if "SampleID" not in df.columns:
            rows.append({"table": name, "n_samples": np.nan,
                         "missing_in_reference": "", "extra_to_reference": "",
                         "duplicate_ids": "", "status": "no_SampleID"})
            continue
        ids = df["SampleID"].dropna().astype(str)
        dup = ids[ids.duplicated()].unique().tolist()
        ids_set = set(ids)
        extra = sorted(ids_set - ref_ids)
        missing = sorted(ref_ids - ids_set) if name != reference else []
        rows.append({
            "table": name,
            "n_samples": len(ids_set),
            "missing_in_reference": ";".join(missing[:20]) + ("..." if len(missing) > 20 else ""),
            "extra_to_reference": ";".join(extra[:20]) + ("..." if len(extra) > 20 else ""),
            "duplicate_ids": ";".join(dup[:20]) + ("..." if len(dup) > 20 else ""),
            "status": "ok" if (not extra and not missing and not dup) else "warning",
        })
    return pd.DataFrame(rows)


def check_replicates(
    metadata: pd.DataFrame,
    group_cols: Iterable[str],
    min_n: int = 3,
) -> pd.DataFrame:
    """检查每个 (group) 组合下的平行样数量是否 >= min_n。"""
    group_cols = list(group_cols)
    if not all(c in metadata.columns for c in group_cols):
        miss = [c for c in group_cols if c not in metadata.columns]
        raise KeyError(f"metadata 缺少分组列: {miss}")
    g = metadata.groupby(group_cols, dropna=False).size().reset_index(name="n_replicate")
    g["sufficient"] = g["n_replicate"] >= min_n
    return g


def check_missing(df: pd.DataFrame, exclude: Optional[Iterable[str]] = None) -> pd.DataFrame:
    """每列缺失数量 / 比例。"""
    cols = [c for c in df.columns if c not in (exclude or [])]
    out = pd.DataFrame({
        "column": cols,
        "n_missing": [df[c].isna().sum() for c in cols],
    })
    out["missing_pct"] = out["n_missing"] / len(df) * 100
    return out.sort_values("n_missing", ascending=False).reset_index(drop=True)


def detect_outliers(
    df: pd.DataFrame,
    columns: Optional[Iterable[str]] = None,
    method: str = "iqr",
    iqr_k: float = 1.5,
    z_thresh: float = 3.0,
    group_col: Optional[str] = None,
) -> pd.DataFrame:
    """异常值检测,返回每个 (列, 样品) 的标记。

    method: 'iqr' (Q1-1.5IQR ~ Q3+1.5IQR) 或 'zscore' (|z|>3)。
    group_col 指定后按组内分别计算。"""
    cols = list(columns) if columns else numeric_columns(df, exclude=["SampleID"])
    out = []

    def _flag(series, mid_label):
        s = pd.to_numeric(series, errors="coerce")
        if method == "iqr":
            q1, q3 = s.quantile([0.25, 0.75])
            iqr = q3 - q1
            lo, hi = q1 - iqr_k * iqr, q3 + iqr_k * iqr
            mask = (s < lo) | (s > hi)
        elif method == "zscore":
            mu, sd = s.mean(), s.std(ddof=1)
            mask = (s - mu).abs() > z_thresh * sd if sd and not np.isnan(sd) else pd.Series(False, index=s.index)
        else:
            raise ValueError(f"未知 method: {method}")
        for idx in s.index[mask & s.notna()]:
            out.append({
                "SampleID": df.at[idx, "SampleID"] if "SampleID" in df.columns else idx,
                "group": mid_label,
                "column": series.name,
                "value": s.at[idx],
                "method": method,
            })

    if group_col and group_col in df.columns:
        for grp, sub in df.groupby(group_col, dropna=False):
            for c in cols:
                if c in sub.columns:
                    _flag(sub[c], f"{group_col}={grp}")
    else:
        for c in cols:
            _flag(df[c], "_all")

    return pd.DataFrame(out, columns=["SampleID", "group", "column", "value", "method"])


# ---------------------------------------------------------------------------
# 集成 QC 类
# ---------------------------------------------------------------------------
@dataclass
class QualityControl:
    tables: Dict[str, pd.DataFrame]
    reference: str = "metadata"
    group_cols: List[str] = field(default_factory=list)
    min_replicate: int = 3
    outlier_method: str = "iqr"
    reports: Dict[str, pd.DataFrame] = field(default_factory=dict)

    def run(self) -> Dict[str, pd.DataFrame]:
        log.info("运行 SampleID 一致性检查")
        self.reports["sample_id_consistency"] = check_sample_id_consistency(self.tables, self.reference)

        meta = self.tables.get(self.reference)
        if meta is not None and self.group_cols:
            log.info(f"检查平行样数量 (>= {self.min_replicate}),分组: {self.group_cols}")
            self.reports["replicates"] = check_replicates(meta, self.group_cols, self.min_replicate)

        miss_all = []
        outlier_all = []
        for name, df in self.tables.items():
            miss = check_missing(df, exclude=["SampleID"])
            miss.insert(0, "table", name)
            miss_all.append(miss)
            outlier = detect_outliers(df, method=self.outlier_method,
                                      group_col=self.group_cols[0] if self.group_cols and self.group_cols[0] in df.columns else None)
            if not outlier.empty:
                outlier.insert(0, "table", name)
                outlier_all.append(outlier)
        self.reports["missing"] = pd.concat(miss_all, ignore_index=True) if miss_all else pd.DataFrame()
        self.reports["outliers"] = pd.concat(outlier_all, ignore_index=True) if outlier_all else pd.DataFrame()

        return self.reports

    def export(self, out_dir: str | Path) -> None:
        d = ensure_dir(out_dir)
        for k, df in self.reports.items():
            df.to_csv(d / f"qc_{k}.csv", index=False, encoding="utf-8-sig")
        log.info(f"QC 报表导出至 {d}")
