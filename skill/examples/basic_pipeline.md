# 基础 Pipeline 调用示例

## 示例 1: 完整端到端分析

```python
from envsci_workflow.pipeline import EnvSciPipeline

pipe = EnvSciPipeline(
    data_dir="path/to/your/data",
    result_dir="results/run_20260511",
    group_col="Treatment",
    secondary_group_col="Time",  # 可选，用于 two-way ANOVA
    min_replicate=3
)

# 1. 读取数据
pipe.load_all()

# 2. 质控
pipe.run_qc()

# 3. 描述统计 + 正态性 + 方差齐性
pipe.run_descriptive()

# 4. 自动组间比较（所有数值变量）
pipe.run_group_comparison()

# 5. 双因素方差分析（若设置了 secondary_group_col）
pipe.run_two_way_anova(
    value_cols=["DOC", "SUVA254", "TN"],
    factor_a="Treatment",
    factor_b="Time"
)

# 6. DOM 指标
pipe.run_dom_indices()

# 7. FT-ICR MS 指标 + Van Krevelen 图
pipe.run_fticr_indices()

# 8. BC/DBC 指标
pipe.run_bc_dbc_indices()

# 9. 多变量分析（以 DOC 为 RF target）
pipe.run_multivariate(target="DOC")

# 10. 导出报告
pipe.export_report(name="analysis_report.md")
```

## 示例 2: 仅做质控和描述统计

```python
pipe = EnvSciPipeline(data_dir="data", result_dir="results/qc_only")
pipe.load_all()
pipe.run_qc()
pipe.run_descriptive()
```

## 示例 3: 仅做 DOM 分析

```python
pipe = EnvSciPipeline(data_dir="data", result_dir="results/dom_only")
pipe.load_all()
pipe.run_dom_indices()
pipe.export_report()
```

## 示例 4: 仅做 FT-ICR 分析

```python
pipe = EnvSciPipeline(data_dir="data", result_dir="results/fticr_only")
pipe.load_all()
pipe.run_fticr_indices()
```

## 示例 5: 指定特定变量做组间比较

```python
pipe = EnvSciPipeline(data_dir="data", result_dir="results")
pipe.load_all()
pipe.run_group_comparison(
    value_cols=["DOC", "SUVA254", "FI", "HIX"],
    group_col="Treatment",
    group_order=["Control", "Low", "High"],  # 固定顺序
    plot=True
)
```

## 示例 6: 线性混合模型

```python
pipe = EnvSciPipeline(data_dir="data", result_dir="results")
pipe.load_all()
pipe.run_lmm(
    value_col="DOC",
    fixed_effects=["Treatment", "Time"],
    random_effect="SubjectID"
)
```

## CLI 运行

```bash
# 完整分析
python -m envsci_workflow.pipeline \
    --data path/to/data \
    --out results/run_20260511 \
    --group Treatment \
    --target DOC
```
