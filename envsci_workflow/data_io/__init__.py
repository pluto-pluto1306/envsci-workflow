"""data_io: 标准化数据读取。"""
from .readers import (
    DataLoader,
    read_table,
    SUPPORTED_TABLES,
)

__all__ = ["DataLoader", "read_table", "SUPPORTED_TABLES"]
