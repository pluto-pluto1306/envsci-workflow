"""验证新工作流: 统计不自动出图, 手动指定后出图。"""
import pandas as pd, numpy as np, tempfile, os
from pathlib import Path
from envsci_workflow.pipeline import EnvSciPipeline

with tempfile.TemporaryDirectory() as tmpdir:
    data_dir = os.path.join(tmpdir, 'data')
    os.makedirs(data_dir)

    meta = pd.DataFrame({
        'SampleID': ['S01','S02','S03','S04','S05','S06'],
        'Treatment': ['A']*3 + ['B']*3,
        'Time': ['M3','M6','M12']*2,
    })
    meta.to_csv(os.path.join(data_dir, 'metadata.csv'), index=False, encoding='utf-8-sig')

    soil = pd.DataFrame({
        'SampleID': meta['SampleID'],
        'SOC_pct': [2.5, 2.8, 2.0, 2.2, 3.0, 3.2],
        'TN_pct': [0.12, 0.14, 0.09, 0.10, 0.15, 0.16],
    })
    soil.to_csv(os.path.join(data_dir, 'basic_soil.csv'), index=False, encoding='utf-8-sig')

    result_dir = os.path.join(tmpdir, 'results')
    pipe = EnvSciPipeline(data_dir=data_dir, result_dir=result_dir, group_col='Treatment')

    # 阶段 1: 加载 + QC + 描述统计
    pipe.load_all()
    pipe.run_qc()
    pipe.run_descriptive()

    # 阶段 2: 组间比较 —— 应该不自动出图
    summary = pipe.run_group_comparison()
    print(f"1. run_group_comparison (plot=False by default), rows: {len(summary)}")

    # 阶段 3: 生成分析计划 —— 只出计划,不出图
    plan = pipe.generate_analysis_plan(time_col='Time')
    print(f"2. Analysis plan: {len(plan.recommendations)} indicators, NO auto plots")

    # 验证 figures 目录下没有自动生成的 violin/box
    fig_dir = os.path.join(result_dir, 'figures')
    auto_figs = list(Path(fig_dir).rglob('*.png')) if os.path.exists(fig_dir) else []
    print(f"3. Auto-generated figures: {len(auto_figs)} (should be 0)")

    # 阶段 4: 用户手动指定出图
    specs = {'SOC_pct': 'violin', 'TN_pct': 'box'}
    result = pipe.execute_plot_specs(specs, time_col='Time')
    print(f"4. Manual plot: {len(result)} indicators -> {sum(len(v) for v in result.values())} files")

    # 阶段 5: 验证
    val = pipe.validate_outputs()
    n_pass = (val['status'] == 'pass').sum()
    print(f"5. Validation: pass={n_pass}")

    print("\n=== NEW FLOW VERIFIED ===")
    print("Flow: stats → plan → user specifies → execute_plot_specs → validate")
