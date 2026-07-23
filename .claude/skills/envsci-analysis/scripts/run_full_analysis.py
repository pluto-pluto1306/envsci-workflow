#!/usr/bin/env python3
"""envsci-analysis Skill — 端到端分析便捷脚本

用法:
    python run_full_analysis.py --data path/to/data --out results/run_id
    python run_full_analysis.py --data path/to/data --out results/run_id --group Treatment --target DOC
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Installed Skill uses assets/envsci-workflow; repository development falls
# back to the repository root.
skill_dir = Path(__file__).resolve().parents[1]
bundled_root = skill_dir / "assets" / "envsci-workflow"
project_root = bundled_root if bundled_root.exists() else Path(__file__).resolve().parents[4]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from envsci_workflow.pipeline import EnvSciPipeline


def main():
    parser = argparse.ArgumentParser(
        description="envsci_workflow 端到端分析脚本",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s --data ./data --out ./results/run_20260511
  %(prog)s --data ./data --out ./results/run_20260511 --group Treatment --secondary Time --target DOC
        """
    )
    parser.add_argument("--data", required=True, help="原始数据目录")
    parser.add_argument("--out", required=True, help="结果输出目录")
    parser.add_argument("--group", default="Treatment", help="主分组列名")
    parser.add_argument("--secondary", default=None, help="次分组列名（用于 two-way ANOVA）")
    parser.add_argument("--target", default=None, help="RF/SHAP 的目标变量")
    parser.add_argument("--min-rep", type=int, default=3, help="最小平行样数量")
    parser.add_argument("--skip-dom", action="store_true", help="跳过 DOM 模块")
    parser.add_argument("--skip-fticr", action="store_true", help="跳过 FT-ICR 模块")
    parser.add_argument("--skip-bcdbc", action="store_true", help="跳过 BC/DBC 模块")
    parser.add_argument("--skip-multivariate", action="store_true", help="跳过多变量分析")
    args = parser.parse_args()

    print(f"=" * 60)
    print(f"envsci_workflow 端到端分析")
    print(f"=" * 60)
    print(f"数据目录: {args.data}")
    print(f"输出目录: {args.out}")
    print(f"主分组列: {args.group}")
    print(f"次分组列: {args.secondary or 'None'}")
    print(f"目标变量: {args.target or 'None'}")
    print(f"=" * 60)

    pipe = EnvSciPipeline(
        data_dir=args.data,
        result_dir=args.out,
        group_col=args.group,
        secondary_group_col=args.secondary,
        min_replicate=args.min_rep
    )

    # 1. 数据读取
    print("\n[1/7] 读取数据...")
    pipe.load_all()
    print(f"  已加载 {len(pipe.tables)} 张表")

    # 2. 质控
    print("\n[2/7] 质控检查...")
    pipe.run_qc()
    print("  QC 完成")

    # 3. 描述统计
    print("\n[3/7] 描述统计 + 正态性 + 方差齐性...")
    pipe.run_descriptive()
    print("  描述统计完成")

    # 4. 组间比较
    print("\n[4/7] 自动组间比较...")
    pipe.run_group_comparison()
    print("  组间比较完成")

    # 5. 双因素方差分析（若配置了次分组）
    if args.secondary:
        print("\n[4.5/7] 双因素方差分析...")
        # 自动获取所有数值列
        import pandas as pd
        meta = pipe.tables.get("metadata")
        numeric_cols = []
        for name, df in pipe.tables.items():
            if name == "metadata":
                continue
            numeric_cols.extend([
                c for c in df.select_dtypes(include=["number"]).columns
                if c != "SampleID" and c not in numeric_cols
            ])
        if numeric_cols:
            pipe.run_two_way_anova(
                value_cols=numeric_cols[:10],  # 限制前 10 个避免过多
                factor_a=args.group,
                factor_b=args.secondary
            )
            print("  Two-way ANOVA 完成")

    # 6. 专题模块
    if not args.skip_dom:
        print("\n[5/7] DOM 指标计算...")
        pipe.run_dom_indices()
        print("  DOM 完成")

    if not args.skip_fticr:
        print("\n[6/7] FT-ICR MS 指标计算...")
        pipe.run_fticr_indices()
        print("  FT-ICR 完成")

    if not args.skip_bcdbc:
        print("\n[7/7] BC/DBC 指标计算...")
        pipe.run_bc_dbc_indices()
        print("  BC/DBC 完成")

    # 7. 多变量
    if not args.skip_multivariate:
        print("\n[8/7] 多变量分析...")
        pipe.run_multivariate(target=args.target)
        print("  多变量分析完成")

    # 8. 报告
    print("\n[9/7] 导出报告...")
    report_path = pipe.export_report(name="envsci_report.md")
    print(f"  报告已保存: {report_path}")

    print("\n" + "=" * 60)
    print("分析完成!")
    print(f"结果目录: {args.out}")
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
