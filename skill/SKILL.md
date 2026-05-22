# envsci-analysis

## 元信息

- **name**: envsci-analysis
- **version**: 1.0.0
- **description**: 环境科学土壤/沉积物/DOM/BC-DBC/FT-ICR 数据的标准化分析工作流 Skill。覆盖数据读取、质控、描述统计、自动统计检验、专题指标计算、多变量分析与可视化。
- **language**: zh-CN, en
- **domain**: environmental-science, soil-chemistry, dissolved-organic-matter, black-carbon, fticr-ms

## 适用场景

1. **土壤/沉积物理化性质分析** — pH、EC、TC、TN、SOC
2. **溶解性有机质 (DOM) 光学分析** — SUVA254、FI、HIX、BIX、E2/E3、PARAFAC
3. **FT-ICR MS 高分辨质谱分析** — 分子式分类、Van Krevelen 图、H/C、O/C、DBE、AImod、NOSC
4. **黑碳/溶解黑碳 (BC/DBC) 分析** — BPCA 衍生指标、BC/SOC、DBC/DOC、DBC/BC
5. **多变量统计** — PCA、PERMANOVA、Random Forest、SHAP

## 输入数据规范

### 必备文件

| 表名 | 文件名 | 必备列 |
|------|--------|--------|
| metadata | `metadata.csv` | `SampleID`, 分组列 |
| basic_soil | `basic_soil.csv` | `SampleID`, `pH`, `EC`, `TC`, `TN`, `SOC` |
| dissolved_pool | `dissolved_pool.csv` | `SampleID`, `DOC`, `TDN` |
| dom_optics | `dom_optics.csv` | `SampleID`, `UV254`, `E2_E3`, `SR`, `FI`, `HIX`, `BIX` |
| parafac_components | `parafac_components.csv` | `SampleID`, `FmaxC1`~`FmaxC4` |
| fticr_formula | `fticr_formula.csv` | `SampleID`, `C`, `H`, `O`, `N`, `S`, `P` |
| bpca_black_carbon | `bpca_black_carbon.csv` | `SampleID`, `B3CA`~`B6CA` |

## 分析流程

### 阶段 1: 数据读取与质控
`EnvSciPipeline.load_all()` → `run_qc()`

### 阶段 2: 描述统计 + 正态性 + 方差齐性
`EnvSciPipeline.run_descriptive()`

### 阶段 3: 自动统计检验
`EnvSciPipeline.run_group_comparison()` — 基于正态性/方差齐性/样本量自动选择检验方法

### 阶段 4: 专题指标
- DOM: `run_dom_indices()` — SUVA254, a350, E2_E3, SR, FI, HIX, BIX, FmaxC1~C4, SumFmax
- FT-ICR: `run_fticr_indices()` — H_C, O_C, DBE, AImod, NOSC, VK_class, Van Krevelen
- BC/DBC: `run_bc_dbc_indices()` — BC, DBC, BC/SOC, DBC/DOC, DBC/BC, B6CA/B5CA

### 阶段 5: 多变量分析
`EnvSciPipeline.run_multivariate()` — PCA → 相关性热图 → PERMANOVA → RF → SHAP

## 关键约束

1. 不假设默认参数 — 未定义的参数需确认
2. 不修改原始数据 — 清洗结果写入独立目录
3. 平行样异常不自动剔除 — 只标记
4. 统计假设失败不静默降级
5. 小样本 (n<5) 禁止仅凭 Shapiro-Wilk 切换路径

## 快速调用

```python
from envsci_workflow.pipeline import EnvSciPipeline

pipe = EnvSciPipeline(data_dir="path/to/data", result_dir="results")
pipe.load_all()
pipe.run_qc()
pipe.run_descriptive()
pipe.run_group_comparison()
pipe.run_dom_indices()
pipe.run_fticr_indices()
pipe.run_bc_dbc_indices()
pipe.run_multivariate(target="DOC")
pipe.export_report()
```

## 参考文档

- `references/plot_style_summary.md` — 绘图样式
- `references/statistical_decision_tree_summary.md` — 统计决策树
- `references/variable_dictionary_summary.md` — 变量字典
- `references/data_pipelines.md` — 37篇论文→12领域数据处理流水线
- `references/paper_index.md` — 论文引文索引
- `examples/basic_pipeline.md` — Pipeline 调用示例
- `examples/module_examples.md` — 模块独立调用示例
