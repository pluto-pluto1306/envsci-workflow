---
name: envsci-analysis
description: 环境科学数据标准化分析工作流，覆盖土壤、沉积物、DOM、BC/DBC、FT-ICR MS 数据读取、质量控制、描述统计、样本量分层统计检验、效应量、多重校正、专题指标、多变量分析、可视化与报告导出。Use when Codex needs to inspect or analyze environmental-science tabular data, choose or audit statistical tests, calculate DOM/black-carbon/molecular indices, run the bundled Python pipeline, or QA environmental-science results and figures.
---

# EnvSci Analysis

使用 `envsci_workflow` 执行可复现的环境科学分析。本 Skill 的统计知识版本为 v1.5.0，对应 Python 包 0.2.0 和仓库发布版 v1.2.0。

## 开始工作

1. 先列出输入文件、表名、`SampleID`、分组列、重复/区组/时间结构和用户期望的输出。
2. 将原始数据目录视为只读，始终把结果写入新的输出目录。
3. 仅做数据体检时运行 `scripts/quick_qc.py`；需要标准全流程时运行 `scripts/run_full_analysis.py`。
4. 自定义统计前阅读 `references/statistical_decision_tree_summary.md`；变量释义不明确时阅读 `references/variable_dictionary_summary.md`；出图前阅读 `references/plot_style_summary.md`。
5. 完成后检查 CSV、图和报告是否存在，并明确报告被阻断的变量、假设违背、敏感性分析及尚未自动化的限制。

## 运行环境

安装版 Skill 通常包含：

- Python：`.venv/Scripts/python.exe`
- 工作流源码：`assets/envsci-workflow/`
- 快速质控：`scripts/quick_qc.py`
- 全流程入口：`scripts/run_full_analysis.py`

开发仓库中若不存在 `assets/envsci-workflow/`，脚本会自动回退到仓库根目录。优先使用项目或 Skill 的虚拟环境，不修改系统 Python。

快速质控：

```powershell
.\.venv\Scripts\python.exe .\scripts\quick_qc.py `
  --data "C:\path\to\data" `
  --out "C:\path\to\results\qc"
```

标准全流程：

```powershell
.\.venv\Scripts\python.exe .\scripts\run_full_analysis.py `
  --data "C:\path\to\data" `
  --out "C:\path\to\results\run_001" `
  --group "Treatment"
```

若在仓库中运行，将上述 Python 路径替换为仓库虚拟环境或可用解释器，并保留脚本路径。

## 输入约定

所有表使用同一 `SampleID`。常见文件包括：

- `metadata.csv`：至少含 `SampleID` 和主分组列，默认 `Treatment`
- `basic_soil.csv`：pH、EC、TC、TN、SOC 等
- `dissolved_pool.csv`：DOC、TDN 等
- `dom_optics.csv`、`parafac_components.csv`
- `fticr_formula.csv`
- `bpca_black_carbon.csv`

允许 CSV、XLSX 和 XLS。缺失值可以是 `NA`、`ND`、`n.d.`、`-` 或空值，但分析前必须统一为缺失。不要臆测单位、检测限、分组含义或重复测量结构；这些信息不清楚时在结果中标记。

## 标准流程

### 1. 质量控制

- 核对跨表 `SampleID`
- 统计各组平行样和缺失
- 标记重复样 CV 异常，不自动删除
- 标记常数列、零方差组和数据类型错误

### 2. 描述统计

输出 n、均值、标准差、标准误、中位数和 CV。先展示原始点，再解释推断结果。

### 3. 自动组间比较

决策树以最小组样本量分层：

- `min_n < 3`：阻断推断，只保留描述统计
- `3 <= min_n < 5`：Shapiro-Wilk 仅作诊断；两组以置换检验为主，多组以学生化 Welch 置换为主
- `5 <= min_n < 10`：正态性诊断需结合 Q-Q 图；非正态路径追加置换敏感性分析
- `min_n >= 10`：按诊断结果选择 Student/Welch/Mann-Whitney 或 ANOVA/Welch/Kruskal

每个成功比较必须包含效应量和区间：

- 两组均值型比较：Hedges' g
- Mann-Whitney：rank-biserial r
- ANOVA/Welch/多组置换：eta squared
- Kruskal-Wallis：epsilon squared

Dunn 默认使用 Holm 校正；同一来源表内多个变量的 omnibus p 值也使用 Holm 校正。不得把 Welch ANOVA 失败静默改成普通 ANOVA。

### 4. 专题分析

- DOM：SUVA254、a350、E2/E3、SR、FI、HIX、BIX、PARAFAC 组分
- FT-ICR MS：H/C、O/C、DBE、AImod、NOSC、分子式分类和 Van Krevelen 图
- BC/DBC：BPCA 派生 BC/DBC 及 BC/SOC、DBC/DOC、DBC/BC 等比值
- 多变量：PCA、RDA、Mantel、PERMANOVA、Random Forest、SHAP

PERMANOVA 必须同时检查组内离散度（PERMDISP）。当前工作流未自动运行 PERMDISP，因此未补充验证前必须把它写为限制。区组、重复测量和空间分层数据需要受限置换；当前未自动化时不得声称交换性成立。

## 设计边界

`auto_compare` 只用于独立两组或独立单因素多组。以下设计必须走显式模型，不得自动套用独立样本决策树：

- 配对样本
- 重复测量或纵向数据
- 区组/嵌套设计
- 二项、计数、比例或检测限删失数据
- 空间或时间自相关数据

仓库另提供 `two_way_anova` 和 `linear_mixed_model`，但使用前仍需核对设计和诊断。

## 输出与验收

标准输出位于：

- `results/tables/`
- `results/figures/`
- `results/reports/`

验收时至少检查：

- `03_group_comparison*.csv` 是否含 `decision_path`、`p_adj`、效应量及区间
- 被阻断变量是否仍保留在汇总表
- post-hoc p 值和 CLD 是否使用同一校正结果
- 图中是否显示原始点、单位、组样本量和适当误差定义
- 报告是否区分 primary、sensitivity、exploratory 和 limitation

## 约束

- 不覆盖或清洗回写原始数据。
- 不自动删除异常值。
- 不把“不显著”解释为“无效应”。
- 不只凭 Shapiro-Wilk p 值决定小样本路径。
- 不混淆技术重复与生物学重复。
- 不在缺少设计信息时替用户决定转换、协变量、随机效应或置换限制。
