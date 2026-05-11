# envsci_workflow

环境科学数据标准化分析工作流,面向**土壤 / 沉积物 / DOM / BC-DBC / 微生物** 数据的统一处理、统计建模与可视化。

## 主要功能

1. **统一数据读取**:metadata、basic_soil、dissolved_pool、dom_optics、parafac_components、fticr_formula、bpca_black_carbon 等 CSV/Excel 表格。
2. **质量控制**:SampleID 一致性、平行样数量、缺失值、异常值。
3. **描述统计**:mean、SD、SE、CV。
4. **正态性 / 方差齐性**:Shapiro-Wilk、Levene。
5. **自动统计选择**
   - 两组:Student t / Welch t / Mann-Whitney U
   - 多组:one-way ANOVA + Tukey / Welch ANOVA + Games-Howell / Kruskal-Wallis + Dunn
   - 双因素:two-way ANOVA
   - 时序 / 区组:linear mixed model
6. **显著性字母分组**(compact letter display) 与 p 值表。
7. **可视化**:boxplot、barplot、PCA biplot、相关性热图。
8. **DOM 模块**:SUVA254、a350、E2/E3、SR、FI、HIX、BIX、FmaxCi、ΣFmax。
9. **FT-ICR MS 模块**:H/C、O/C、DBE、AImod、NOSC、CHO/CHON/CHOS/CHONS 分类、Van Krevelen 图。
10. **BC/DBC 模块**:BC、DBC、BC/SOC、DBC/DOC、DBC/BC、DBC/SOC、B6CA/B5CA。
11. **多变量分析**:PCA、RDA、Mantel、PERMANOVA、Random Forest、SHAP。
12. 所有结果输出到 `results/tables`、`results/figures`、`results/reports`。

## 安装

```bash
pip install -e .
# 或
pip install -r requirements.txt
```

## 目录结构

```
envsci_workflow/
├── envsci_workflow/        # 包源码
│   ├── data_io/            # 数据读取
│   ├── qc/                 # 质量控制
│   ├── stats/              # 统计检验
│   ├── plots/              # 通用绘图
│   ├── modules/            # 专题模块 (soil, dom, fticr, bc_dbc)
│   ├── multivariate/       # 多变量与机器学习
│   ├── pipeline.py         # 端到端工作流
│   └── utils.py
├── examples/               # 示例脚本与示例数据
├── results/                # 输出 (tables/figures/reports)
└── tests/                  # 单元测试
```

## 快速上手

```python
from envsci_workflow.pipeline import EnvSciPipeline

pipe = EnvSciPipeline(data_dir="examples/example_data",
                      result_dir="results")
pipe.load_all()                # 自动读取所有支持的表格
pipe.run_qc()                  # 质量控制
pipe.run_descriptive()         # 描述统计 + 正态性 + 方差齐性
pipe.run_group_comparison(value_col="DOC", group_col="Treatment")
pipe.run_dom_indices()         # DOM 光学/PARAFAC 指标
pipe.run_fticr_indices()       # FT-ICR 分子指标
pipe.run_bc_dbc_indices()      # BC/DBC 比值
pipe.run_multivariate(target="DOC")  # PCA + RF + SHAP
pipe.export_report()
```

## 设计原则

- **模块化**:每个学科子模块都可以独立调用,方便后续拓展新项目。
- **可重现**:结果文件结构固定,统一输出 CSV 表 + PNG/PDF 图 + Markdown 报告。
- **稳健**:统计自动选择基于正态性 + 方差齐性,失败时降级到非参方法。

## License

MIT
