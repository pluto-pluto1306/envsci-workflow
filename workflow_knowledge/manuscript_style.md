# manuscript_style.md — 中文报告与英文 Results 撰写规范
# ============================================================
# Reporting Agent 在生成 report_zh.md、results_en_draft.md、
# methods_en.md、figure_captions.md 时必须遵守本规范。
# QA Agent 在审校 Reporting Agent 输出时按本文件逐条核对。
# ============================================================

manuscript_style_version: v1.3.0

## 1. 数值与精度规范

### 1.1 p 值格式
必须遵循 statistical_decision_tree.yaml 的 reporting_precision 字段：

| 区间 | 写法 | 示例 |
|---|---|---|
| <0.001 | "p<0.001" | — |
| 0.001–0.049 | "p=0.0xx" | p=0.032 |
| ≥0.05 | "p=0.xxx" | p=0.127 |

禁止写法：
- ~~p=0.000~~
- ~~p>0.05~~（必须给出具体值）
- ~~p<0.05~~（除非精确到三位小数仍不足 0.05，如 p=0.049，则写 p=0.049 而非 p<0.05）

### 1.2 统计量格式
- **t 检验**：t(df)=值，如 t(10)=2.45
- **单因素方差分析**：F(df_num, df_den)=值，如 F(2,12)=5.67
- **Kruskal-Wallis**：χ²=值，如 χ²=8.34
- **Mann-Whitney U**：U=值（整数），如 U=12
- **效应量**：η²p=0.42，d=0.85，ε²=0.12，r=0.56

### 1.3 变量数值精度
以 variable_dictionary.yaml 中 `precision` 字段为准；若同变量在不同规则文件中有冲突，以变量所在模块的规则文件为准（例如 DOM 变量以 dom_optics_rules.yaml 的 reporting 为准）。

### 1.4 单位书写
- 使用 Unicode 上标：mg L⁻¹、μmol g⁻¹、nm⁻¹
- 千分比用 ‰（U+2030），不使用 "per mil" 或 "‰ or g kg⁻¹ SOC" 等冗长注释
- 无量纲比值单位栏留空，不写 "-" 或 "unitless"

## 2. Results 章节结构（results_en_draft.md）

按以下顺序组织段落，不可跳跃或合并：

1. **Soil basic properties**（若涉及土壤基础理化）
2. **DOM optical properties**（SUVA254、E2/E3、SR、FI、HIX、BIX）
3. **PARAFAC components**（FmaxC1..n、SumFmax、相对贡献）
4. **FT-ICR MS molecular composition**（H/C、O/C、DBE、AImod、NOSC、VK class 分布）
5. **Black carbon & DBC**（BC、DBC、BC/SOC、DBC/DOC、DBC/BC、B6CA/B5CA）
6. **Multivariate overview**（PCA、PERMANOVA，概述即可，详细 loadings 放 Supplement）
7. **Machine learning insights**（如 RF + SHAP，仅在用户明确要求时保留）
8. **Correlation patterns**（关键变量间 Pearson / Spearman 关系）

每段内部顺序：
- 先描述性统计（均值±标准差或 median [IQR]）
- 再组间比较（检验统计量 + p 值 + 效应量）
- 最后解释方向（哪组高/低）

## 3. Methods 段落结构（methods_en.md）

使用被动语态或第三人称，禁止 "we" 重复。

### 3.1 必备小节

| 小节标题 | 内容要点 |
|---|---|
| Chemical analyses | 仪器型号、检测限、质控标样 |
| DOM optical characterization | SUVA254、a350、E2/E3、SR、FI、HIX、BIX 的公式与参考文献 |
| PARAFAC modeling | 组件数确定方法（如 split-half validation）、模型验证指标 |
| FT-ICR MS analysis | 质量精度、DBE/AImod/NOSC 公式、VK 分类边界 |
| BC and DBC quantification | BPCA 提取方法、BC/DBC 换算公式与常数来源（Glaser1998 / Wagner2017）|
| Statistical analysis | 正态性检验（Shapiro-Wilk）、方差齐性（Levene）、检验选择逻辑（引用 statistical_decision_tree.yaml 路径）、多重比较校正方法、显著性水平 α=0.05、效应量指标 |
| Data visualization | 绘图软件/包（Python matplotlib + seaborn）、配色方案引用（4 色浅色调色板，见 plot_style.yaml）|

### 3.2 文献引用格式
- 正文中首次出现公式/指标时给出 `(Author Year)` 引用
- Methods 末尾不重复列举参考文献全文（这是 Results QA Agent 的核查点之一）

## 4. 中文报告规范（report_zh.md）

### 4.1 语言
- 全文使用现代书面汉语，禁止中英夹杂（除专业术语首次出现时附英文）
- 示例："溶解性有机碳（dissolved organic carbon, DOC）"

### 4.2 术语对照
必须固定使用 variable_dictionary.yaml 中的 `formal_name_zh`：
- "黑碳" 而非 "生物炭"（除非特指 biochar 处理）
- "腐殖化指数" 而非 "腐殖质指数"
- "修正芳香性指数" 而非 "改性 AI"

### 4.3 显著性陈述
- 正确："生物炭处理组的 SUVA254 显著高于对照组（p=0.032，Cohen's d=0.85）"
- 错误："生物炭处理组显著升高"（缺少统计量与 p 值）
- 错误："SUVA254 因芳香性增强而升高"（这是 Discussion 级机制断言，report_zh.md 的 §模块专项 只能引用 interpretation_hints，不能独立做机制断言）

### 4.4 未验证结论标记
若某句找不到 analysis_summary.json 或 evidence_map.json 中的 test_id/fig_id 支撑，必须：
1. 优先删除；或
2. 在句末标注 `[UNVERIFIED]`，并在 §未验证陈述附录 中列出。

## 5. Figure Caption 规范（figure_captions.md）

每个 caption 必须包含：
1. **标题句**：Figure X. [变量/分析类型] under [实验条件]。
2. **描述句**：子图说明、颜色映射、误差棒定义（SD / SE / 95% CI）。
3. **统计句**：显著性标注方法（如 "Different lowercase letters indicate significant differences at p<0.05 (Tukey HSD)"）。
4. **样本句**：样本量说明（n=… per group）。

Caption 中禁止出现：
- 正文级别的解释或讨论（如 "suggesting microbial alteration"）
- 未在图中展示的额外数据

## 6. 受众模式（audience modes）

Reporting Agent 根据 project_config.reporting.audience 切换措辞深度：

| 模式 | 特点 |
|---|---|
| `technical` | 保留全部统计细节、公式编号、方法参数 |
| `general` | 减少公式细节，突出方向性结论，效应量保留 |
| `executive` | 仅保留关键发现、管理建议，p 值简化为 "显著/不显著"，必须同时给出效应量方向 |

默认模式：`technical`。
