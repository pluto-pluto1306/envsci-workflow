# 各模块独立调用示例

## 数据读取模块

```python
from envsci_workflow.data_io import DataLoader

loader = DataLoader("path/to/data")
tables = loader.load_all()

# 查看加载了哪些表
print(tables.keys())

# 查看单个表
df = tables["basic_soil"]
print(df.head())
```

## 质控模块

```python
from envsci_workflow.qc import QualityControl

qc = QualityControl(
    tables,
    reference="metadata",
    group_cols=["Treatment"],
    min_replicate=3
)
qc_reports = qc.run()

# 导出 QC 报告
qc.export("results/qc")
```

## 统计模块

```python
from envsci_workflow.stats import (
    descriptive_stats,
    normality_summary,
    auto_compare,
    two_way_anova,
    linear_mixed_model
)

# 描述统计
desc = descriptive_stats(df, columns=["DOC", "TN"], group_col="Treatment")

# 正态性 + 方差齐性
norm = normality_summary(df, value_cols=["DOC"], group_col="Treatment")

# 自动组间比较
result = auto_compare(df, value_col="DOC", group_col="Treatment")
# result 包含: method, statistic, p_value, effect_size, posthoc, letters

# 双因素方差分析
two_way = two_way_anova(df, value_col="DOC", factor_a="Treatment", factor_b="Time")

# 线性混合模型
lmm = linear_mixed_model(
    df, value_col="DOC",
    fixed_effects=["Treatment", "Time"],
    random_effect="SubjectID"
)
```

## DOM 模块

```python
from envsci_workflow.modules import dom

dom_indices = dom.compute_dom_indices(
    dom_optics=tables.get("dom_optics"),
    parafac=tables.get("parafac_components"),
    dissolved=tables.get("dissolved_pool")
)
```

## FT-ICR 模块

```python
from envsci_workflow.modules import fticr

# 计算所有 FT-ICR 指标
fticr_results = fticr.compute_fticr_pipeline(
    formula_df=tables["fticr_formula"],
    intensity_cols=["S001", "S002", "S003"]  # 样本 intensity 列
)

# 绘制 Van Krevelen 图
fticr.van_krevelen_plot(
    fticr_results["formula_indices"],
    color_by="VK_class",
    title="Van Krevelen Diagram",
    save_path="results/figures/van_krevelen.png"
)
```

## BC/DBC 模块

```python
from envsci_workflow.modules import bc_dbc

bc_results = bc_dbc.compute_bc_dbc_pipeline(
    bpca=tables["bpca_black_carbon"],
    basic_soil=tables.get("basic_soil"),
    dissolved_pool=tables.get("dissolved_pool")
)
```

## 多变量模块

```python
from envsci_workflow.multivariate.ordination import run_pca
from envsci_workflow.multivariate.distance import compute_distance_matrix, permanova
from envsci_workflow.multivariate.ml import random_forest_regression, shap_summary

# PCA
pca = run_pca(feature_df, sample_col="SampleID")

# PERMANOVA
D = compute_distance_matrix(feature_df, sample_col="SampleID")
perm = permanova(D, groups)

# Random Forest + SHAP
rf = random_forest_regression(X, y)
shap_summary(rf["model"], rf["X_test"], save_path="shap.png")
```

## 绘图模块

```python
from envsci_workflow.plots import boxplot, barplot, correlation_heatmap, pca_biplot

# 箱线图（带 CLD 字母）
boxplot(df, value_col="DOC", group_col="Treatment",
        letters=result["letters"],
        title="DOC by Treatment",
        save_path="doc_box.png")

# 柱状图
barplot(df, value_col="DOC", group_col="Treatment",
        letters=result["letters"],
        title="DOC by Treatment",
        save_path="doc_bar.png")

# 相关性热图
cor = correlation_heatmap(df_numeric, method="pearson",
                          title="Correlation Matrix",
                          save_path="corr.png")

# PCA biplot
pca_biplot(pca["scores"], pca["loadings"], pca["explained_var"],
           group=group_series,
           title="PCA Biplot",
           save_path="pca.png")
```
