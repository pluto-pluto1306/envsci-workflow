#!/usr/bin/env python3
"""envsci-analysis Skill — 快速质控脚本

用法:
    python quick_qc.py --data path/to/data --out results/qc_check
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

skill_dir = Path(__file__).resolve().parents[1]
bundled_root = skill_dir / "assets" / "envsci-workflow"
project_root = bundled_root if bundled_root.exists() else Path(__file__).resolve().parents[4]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from envsci_workflow.pipeline import EnvSciPipeline


def main():
    parser = argparse.ArgumentParser(description="快速质控检查")
    parser.add_argument("--data", required=True, help="原始数据目录")
    parser.add_argument("--out", default="results/qc_check", help="QC 输出目录")
    parser.add_argument("--group", default="Treatment", help="分组列名")
    parser.add_argument("--min-rep", type=int, default=3, help="最小平行样")
    args = parser.parse_args()

    print(f"快速质控: {args.data}")
    print("-" * 50)

    pipe = EnvSciPipeline(
        data_dir=args.data,
        result_dir=args.out,
        group_col=args.group,
        min_replicate=args.min_rep
    )

    # 读取数据
    tables = pipe.load_all()
    print(f"加载 {len(tables)} 张表: {list(tables.keys())}")

    # 检查每张表的 SampleID
    meta = tables.get("metadata")
    if meta is not None:
        meta_ids = set(meta["SampleID"].astype(str))
        print(f"\nmetadata 中的 SampleID 数量: {len(meta_ids)}")

        for name, df in tables.items():
            if name == "metadata" or "SampleID" not in df.columns:
                continue
            df_ids = set(df["SampleID"].astype(str))
            missing_in_df = meta_ids - df_ids
            missing_in_meta = df_ids - meta_ids
            print(f"\n  [{name}]")
            print(f"    行数: {len(df)}, 列数: {len(df.columns)}")
            print(f"    SampleID 匹配: {len(meta_ids & df_ids)}/{len(meta_ids)}")
            if missing_in_df:
                print(f"    ⚠ metadata 有但 {name} 缺失: {missing_in_df}")
            if missing_in_meta:
                print(f"    ⚠ {name} 有但 metadata 缺失: {missing_in_meta}")

    # 运行 QC
    print("\n" + "-" * 50)
    print("运行质控...")
    qc = pipe.run_qc()

    # 输出 QC 摘要
    for name, df in qc.items():
        print(f"\n  [{name}] {len(df)} 行")
        if not df.empty:
            outliers = df[df.get("is_outlier", False)] if "is_outlier" in df.columns else pd.DataFrame()
            if not outliers.empty:
                print(f"    ⚠ 标记异常: {len(outliers)} 个")

    print(f"\nQC 报告已保存至: {args.out}/tables/qc/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
