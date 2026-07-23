# envsci-workflow

面向土壤、沉积物、DOM、BC/DBC 和 FT-ICR MS 数据的可复现环境科学分析工作流。

当前发布版：**v1.2.0**

Python 包版本：**0.2.0**

统计知识版本：**v1.5.0**

## v1.2.0 重点

- 修复原统计决策树 YAML 无法解析的问题。
- 统一决策树、Python 实现、Skill 文档和结果字段。
- 小样本两组以精确/蒙特卡洛置换检验为主。
- 小样本多组使用学生化 Welch F 置换检验。
- 内置 Welch ANOVA，不再失败后静默降级为普通 ANOVA。
- 每个成功的组间比较输出效应量和置信区间。
- Dunn 默认使用 Holm 校正；来源表内多变量 omnibus p 值也做 Holm 校正。
- 汇总表记录决策路径、样本量层级、假设违背、警告和敏感性分析。
- 仓库 Skill 已转换为 Codex 可识别格式。

## 功能

- CSV/XLSX/XLS 数据读取和跨表 `SampleID` 对齐
- 平行样、缺失值、CV 和异常标记质量控制
- 描述统计、Shapiro-Wilk 和 Brown-Forsythe 诊断
- 自动组间比较、post-hoc、CLD 和多重校正
- two-way ANOVA 和线性混合模型
- DOM 光学/荧光指标
- FT-ICR MS 分子指标、分类和 Van Krevelen 图
- BPCA 派生 BC/DBC 指标
- PCA、RDA、Mantel、PERMANOVA、Random Forest 和 SHAP
- 表格、图片和 Markdown 报告导出

## 安装

建议使用虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev,ml]"
```

最低 Python 版本为 3.9。Windows 上 `scikit-bio` 不是必需依赖，Mantel/PERMANOVA 有仓库内实现。

## 快速使用

```python
from envsci_workflow.pipeline import EnvSciPipeline

pipe = EnvSciPipeline(
    data_dir="data",
    result_dir="results/run_001",
    group_col="Treatment",
)
pipe.load_all()
pipe.run_qc()
pipe.run_descriptive()
pipe.run_group_comparison()
pipe.run_dom_indices()
pipe.run_fticr_indices()
pipe.run_bc_dbc_indices()
pipe.export_report()
```

也可以使用命令行：

```powershell
envsci-run --data data --out results/run_001
```

## 统计决策摘要

`auto_compare` 只用于独立两组或独立单因素多组：

| 最小组样本量 | 两组 | 多组 |
|---:|---|---|
| < 3 | 阻断推断 | 阻断推断 |
| 3–4 | 置换检验；Mann-Whitney 敏感性分析 | Welch F 置换；Kruskal 敏感性分析；Dunn-Holm |
| 5–9 | 标准诊断路径；非正态时追加置换敏感性分析 | 标准诊断路径；非正态时追加 Welch 置换敏感性分析 |
| >= 10 | Student/Welch/Mann-Whitney | ANOVA/Welch/Kruskal + 对应 post-hoc |

完整机器可读规则见
[`workflow_knowledge/statistical_decision_tree.yaml`](workflow_knowledge/statistical_decision_tree.yaml)。

每个成功比较包含：

- 原始 p 值和表内 Holm 校正 p 值
- Hedges' g、rank-biserial r、eta squared 或 epsilon squared
- 效应量置信区间
- 决策路径、样本量层级、假设违背和敏感性分析

## 输入

所有数据表应包含一致的 `SampleID`。常见文件：

- `metadata.csv`：至少含 `SampleID` 和 `Treatment`
- `basic_soil.csv`
- `dissolved_pool.csv`
- `dom_optics.csv`
- `parafac_components.csv`
- `fticr_formula.csv`
- `bpca_black_carbon.csv`

具体变量、单位和精度见
[`workflow_knowledge/variable_dictionary.yaml`](workflow_knowledge/variable_dictionary.yaml)。

## 输出

默认写入指定结果目录：

```text
results/
├── tables/
├── figures/
└── reports/
```

组间比较汇总表为 `tables/03_group_comparison*.csv`，post-hoc 明细为 `tables/03b_posthoc*.csv`。

## Codex Skill

Skill 源文件位于 [`.claude/skills/envsci-analysis`](.claude/skills/envsci-analysis)。安装版可将工作流源码捆绑在 Skill 的 `assets/envsci-workflow/` 中；开发仓库脚本会自动回退到仓库根目录。

## 方法限制

- 配对、重复测量、区组、空间/时间相关和 GLM 设计需要显式模型。
- PERMANOVA 应同时检查 PERMDISP；当前未自动化。
- 受限设计需要受限置换；当前未自动化。
- 小样本置信区间不稳定，应同时展示原始数据点。

## 测试

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## License

MIT
