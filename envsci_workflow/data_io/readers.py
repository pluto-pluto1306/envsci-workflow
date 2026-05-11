"""统一的数据读取层:支持 CSV / Excel,自动识别表类型。"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

import pandas as pd

from ..utils import get_logger

log = get_logger(__name__)

# 标准表类型:文件名(去后缀,小写)关键字 -> 表类型
SUPPORTED_TABLES: Dict[str, List[str]] = {
    "metadata":          ["metadata", "meta", "sample_info"],
    "basic_soil":        ["basic_soil", "soil_basic", "soil_physico", "physicochem"],
    "dissolved_pool":    ["dissolved_pool", "dissolved", "doc_tdn", "dom_pool"],
    "dom_optics":        ["dom_optics", "absorbance", "fluorescence", "uv"],
    "parafac_components":["parafac", "fmax"],
    "fticr_formula":     ["fticr", "formula"],
    "bpca_black_carbon": ["bpca", "black_carbon", "bc_dbc", "dbc"],
}


def _classify(file_stem: str) -> Optional[str]:
    name = file_stem.lower()
    for table_key, kws in SUPPORTED_TABLES.items():
        if any(kw in name for kw in kws):
            return table_key
    return None


def read_table(path: str | Path, sheet: Optional[str] = None) -> pd.DataFrame:
    """读取单个 CSV / Excel 表,Excel 默认读第一张表。"""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)
    suf = path.suffix.lower()
    if suf in (".csv", ".tsv", ".txt"):
        sep = "\t" if suf == ".tsv" else None
        df = pd.read_csv(path, sep=sep, engine="python", encoding="utf-8-sig")
    elif suf in (".xlsx", ".xls"):
        df = pd.read_excel(path, sheet_name=sheet or 0)
    else:
        raise ValueError(f"不支持的文件类型: {suf}")
    df.columns = [str(c).lstrip("﻿").strip() for c in df.columns]
    if "SampleID" not in df.columns:
        # 兼容常见别名
        for alias in ["Sample_ID", "Sample.ID", "sample_id", "SampleId", "ID", "id"]:
            if alias in df.columns:
                df = df.rename(columns={alias: "SampleID"})
                break
    if "SampleID" in df.columns:
        df["SampleID"] = df["SampleID"].astype(str).str.strip()
    return df


@dataclass
class DataLoader:
    """从一个目录中扫描所有支持的数据表并加载。

    Parameters
    ----------
    data_dir : str | Path
        数据目录。
    extensions : tuple[str, ...]
        允许的扩展名。
    """
    data_dir: str | Path
    extensions: tuple = (".csv", ".tsv", ".xlsx", ".xls")
    tables: Dict[str, pd.DataFrame] = field(default_factory=dict)
    files: Dict[str, Path] = field(default_factory=dict)

    def scan(self) -> Dict[str, Path]:
        """扫描目录,匹配支持的表类型。"""
        ddir = Path(self.data_dir)
        if not ddir.exists():
            raise FileNotFoundError(f"数据目录不存在: {ddir}")
        for f in sorted(ddir.iterdir()):
            if f.is_file() and f.suffix.lower() in self.extensions:
                key = _classify(f.stem)
                if key is None:
                    log.info(f"忽略未识别文件: {f.name}")
                    continue
                if key in self.files:
                    log.warning(f"重复的表类型 {key}: 已存在 {self.files[key].name},新文件 {f.name} 被忽略")
                    continue
                self.files[key] = f
        return self.files

    def load_all(self) -> Dict[str, pd.DataFrame]:
        """加载所有匹配到的表格。"""
        if not self.files:
            self.scan()
        for key, f in self.files.items():
            log.info(f"读取 {key} <- {f.name}")
            self.tables[key] = read_table(f)
        return self.tables

    def get(self, key: str) -> Optional[pd.DataFrame]:
        return self.tables.get(key)

    def __contains__(self, key: str) -> bool:
        return key in self.tables

    def summary(self) -> pd.DataFrame:
        """返回每张表的形状和列名概览。"""
        rows = []
        for key, df in self.tables.items():
            rows.append({
                "table": key,
                "n_rows": len(df),
                "n_cols": df.shape[1],
                "columns": ", ".join(df.columns.astype(str)[:15]) + ("..." if df.shape[1] > 15 else ""),
                "file": self.files.get(key, "").name if key in self.files else "",
            })
        return pd.DataFrame(rows)
