# envsci-analysis

## 元信息

- **name**: envsci-analysis
- **version**: 1.3.0
- **description**: 环境科学土壤/沉积物/DOM/BC-DBC/FT-ICR 数据的标准化分析工作流 Skill。覆盖数据读取、质控、描述统计、自动统计检验、专题指标计算、多变量分析与可视化。
- **language**: zh-CN
- **domain**: environmental-science, soil-chemistry, dissolved-organic-matter, black-carbon, fticr-ms

## 适用场景

本 Skill 适用于以下研究场景的数据分析：

1. **土壤/沉积物理化性质分析** — pH、EC、TC、TN、SOC 等基础指标
2. **溶解性有机质（DOM）光学分析** — SUVA254、FI、HIX、BIX、E2/E3、PARAFAC 组分
3. **FT-ICR MS 高分辨质谱分析** — 分子式分类、Van Krevelen 图、H/C、O/C、DBE、AImod、NOSC
4. **黑碳/溶解黑碳（BC/DBC）分析** — BPCA 衍生指标、BC/SOC、DBC/DOC、DBC/BC
5. **多变量统计** — PCA、PERMANOVA、Random Forest、SHAP

## 输入数据规范

### 必备文件

数据目录 (`data_dir`) 中必须包含以下 CSV/Excel 文件（文件名不区分大小写，支持 `.csv`、`.xlsx`、`.xls`）：

| 表名 | 文件名 | 必备列 | 说明 |
|------|--------|--------|------|
| metadata | `metadata.csv` | `SampleID`, `Treatment` | 样本元数据与分组信息 |
| basic_soil | `basic_soil.csv` | `SampleID`, `pH`, `EC`, `TC`, `TN`, `SOC` | 土壤基础理化性质 |
| dissolved_pool | `dissolved_pool.csv` | `SampleID`, `DOC`, `TDN` | 溶解性碳氮 |
| dom_optics | `dom_optics.csv` | `SampleID`, `UV254`, `SUVA254`, `a350`, `E2_E3`, `SR`, `FI`, `HIX`, `BIX` | DOM 光学指标 |
| parafac_components | `parafac_components.csv` | `SampleID`, `FmaxC1`~`FmaxC4` | PARAFAC 荧光组分 |
| fticr_formula | `fticr_formula.csv` | `SampleID`, `C`, `H`, `O`, `N`, `S`, `P`, `H_C`, `O_C`, `DBE`, `AImod`, `NOSC` | FT-ICR 分子式 |
| bpca_black_carbon | `bpca_black_carbon.csv` | `SampleID`, `B3CA`~`B6CA` | BPCA 黑碳 marker |

### 数据格式要求

1. `SampleID` 为字符串类型，大小写敏感，所有表必须包含同一组 `SampleID`
2. 缺失值标记统一归一化为 `NaN`：支持 `NA`, `n.d.`, `ND`, `—`, `-`, `null` 等
3. 分组列 `Treatment` 去空格、统一大小写
4. 数值精度遵循 `workflow_knowledge/variable_dictionary.yaml` 中的 `precision` 定义

### 可选配置

可通过 `project_config.yaml` 或 `EnvSciPipeline` 参数自定义：

- `group_col`: 主分组列名（默认 `Treatment`）
- `secondary_group_col`: 次分组列名（用于 two-way ANOVA）
- `min_replicate`: 最小平行样数量（默认 3）
- `result_dir`: 结果输出目录（默认 `results`）

## 分析流程

### 阶段 1: 数据读取与质控 (QC)

**步骤**: 调用 `EnvSciPipeline.load_all()` 读取所有支持的表格，然后 `run_qc()`

**质控内容**:
- `SampleID` 一致性校验（所有表必须含同一组 SampleID）
- 平行样数量检查（每组 ≥ `min_replicate`）
- 缺失值统计
- 异常值标记：按 group × replicate 计算 CV%，超过阈值标为 `replicate_outlier`

**CV 阈值**:
- 默认: 25%
- `SUVA254`, `HIX`: 15%
- `FmaxC1`~`FmaxC4`: 20%
- `BC`, `DBC`: 25%

**输出**: `results/tables/qc/replicate_qc.csv`

### 阶段 2: 描述统计 + 正态性 + 方差齐性

**步骤**: `EnvSciPipeline.run_descriptive()`

**内容**:
- 分组描述统计: mean, SD, SE, CV, median, n
- Shapiro-Wilk 正态性检验（每组 n ≥ 3 才执行）
- Levene 方差齐性检验（组数 ≥ 2 才执行）

**输出**:
- `results/tables/01_descriptive_stats.csv`
- `results/tables/02_normality_levene.csv`

### 阶段 3: 自动统计检验

**步骤**: `EnvSciPipeline.run_group_comparison()`

**自动选择规则**（严格遵循统计决策树）:

| 条件 | 选择的方法 | 事后检验 |
|------|-----------|---------|
| 2 组, 正态, 方差齐 | Student t-test | 无 |
| 2 组, 正态, 方差不齐 | Welch t-test | 无 |
| 2 组, 非正态 | Mann-Whitney U | 无 |
| >2 组, 正态, 方差齐 | one-way ANOVA | Tukey HSD |
| >2 组, 正态, 方差不齐 | Welch ANOVA | Games-Howell |
| >2 组, 非正态 | Kruskal-Wallis | Dunn |

**小样本特殊处理**（n < 5）:
- Shapiro-Wilk 结果不可靠，**禁止**仅据此切换参数/非参数路径
- 优先使用置换检验（Permutation Test）作为稳健性验证
- 必须报告效应量及其置信区间

**输出**:
- `results/tables/03_group_comparison.csv`（p 值汇总表）
- `results/tables/03b_posthoc.csv`（事后检验详细结果）
- `results/figures/group_comparison/*.png`（箱线图 + 柱状图，带 CLD 字母标注）

### 阶段 4: 双因素方差分析（可选）

**步骤**: `EnvSciPipeline.run_two_way_anova(value_cols, factor_a, factor_b)`

**条件**: metadata 中同时存在主分组和次分组列

**输出**: `results/tables/04_two_way_anova.csv`

### 阶段 5: 线性混合模型（可选）

**步骤**: `EnvSciPipeline.run_lmm(value_col, fixed_effects, random_effect)`

**适用场景**: 重复测量、区组设计、纵向采样

**输出**: `results/tables/05_lmm__{value_col}.csv`

### 阶段 6: 专题指标计算

#### DOM 模块: `run_dom_indices()`

输入: `dom_optics.csv`, `parafac_components.csv`, `dissolved_pool.csv`

输出指标:
- `SUVA254`, `a350`, `E2_E3`, `SR`, `FI`, `HIX`, `BIX`
- `FmaxC1`~`FmaxC4`, `SumFmax`

输出: `results/tables/10_dom_indices.csv`

#### FT-ICR MS 模块: `run_fticr_indices()`

输入: `fticr_formula.csv`

计算内容:
- 分子指标: `H_C`, `O_C`, `DBE`, `AImod`, `NOSC`
- 化合物分类: lipid, protein, carbohydrate, lignin_CRAM, tannin, condensed_aromatic, unsaturated_HC, other
- 样本级汇总: CHO/CHON/CHOS/CHONS 各类分子数、相对丰度

可视化: Van Krevelen 图（按 VK_class 着色）

输出:
- `results/tables/11_fticr_formula_indices.csv`
- `results/tables/11b_fticr_sample_summary.csv`
- `results/figures/11_van_krevelen.png`

#### BC/DBC 模块: `run_bc_dbc_indices()`

输入: `bpca_black_carbon.csv`, `basic_soil.csv`, `dissolved_pool.csv`

计算指标:
- `BC`, `DBC`
- 比值: `BC_SOC`, `DBC_DOC`, `DBC_BC`, `DBC_SOC`, `B6CA_B5CA`

输出: `results/tables/12_bc_dbc_indices.csv`

### 阶段 7: 多变量分析

**步骤**: `EnvSciPipeline.run_multivariate(target=...)`

**内容**:
1. **PCA**: 特征矩阵横向合并后做主成分分析，输出 scores、loadings、explained variance
2. **相关性热图**: Pearson 相关系数矩阵 + p 值矩阵
3. **PERMANOVA**: Bray-Curtis 或 Euclidean 距离矩阵上的置换多元方差分析
4. **Random Forest**: 以 `target` 为因变量的回归，输出特征重要性
5. **SHAP**: 解释 RF 模型的特征贡献

**输出**:
- `results/tables/20_pca_scores.csv`, `20_pca_loadings.csv`
- `results/figures/20_pca_biplot.png`
- `results/tables/21_correlation_r.csv`, `21_correlation_p.csv`
- `results/figures/21_corr_heatmap.png`
- `results/tables/22_permanova.csv`
- `results/tables/23_rf_importance__{target}.csv`, `23_rf_performance__{target}.csv`
- `results/figures/24_shap__{target}.png`

### 阶段 8: 报告导出

**步骤**: `EnvSciPipeline.export_report()`

输出: `results/reports/envsci_report.md`

包含: 数据表概览、QC 摘要、统计关键结果、多变量分析摘要

## 绘图规范

所有图表严格遵循 `workflow_knowledge/plot_style.yaml`。详细规则见 `references/plot_style_summary.md`。

### 通用

- **配色**: 4 色浅色调色板（浅蓝 `#C0D4E0` → 浅绿 `#C9E0B8` → 浅橙 `#F3D3A5` → 浅紫 `#D8CBDD`）
- **字体**: 优先 Microsoft YaHei，备选 SimHei/SimSun/Noto Sans CJK SC
- **字号**: title=14, axis_label=12, tick=10, legend=10

### 堆叠柱状图（v1.5 新增）

出图后 QA 必须逐项核查：

- [ ] **多处理分图**: ≥2 处理且 X 轴≥6 分类时，每处理独立成图（不并排）
- [ ] **堆叠顺序**: 从底到顶按数值降序（最大单体在底部）
- [ ] **图例顺序**: 倒序 `handles[::-1]`，从上到下与堆叠视觉一致
- [ ] **图例位置**: 柱体右侧外部 `bbox_to_anchor=(1.02, 0.5)`，无边框
- [ ] **Y 轴独立**: 每张图独立 `ymax = data_max × 1.15`，不统一
- [ ] **Y 轴留白**: `tight_layout(rect=[0, 0, 0.88, 1])` 为图例留空间
- [ ] **单位**: SOC/SON/TN 柱状图使用 mg/g（% × 10）
- [ ] **0 基线**: SOC, BC, DOC 等变量 Y 轴必须从 0 起算
- **尺寸**: 单栏 3.5×3.0 in, 双栏 7.2×4.5 in, PCA/VK 5.0×5.0 in
- **DPI**: 保存 300
- **显著性标注**: 优先 compact letter display (CLD)，备选星号法
- **坐标轴**: 无 top/right spine, y 轴网格线虚线, BC/DBC/DOC 等变量 y 轴必须从 0 起算

## 关键约束

1. **绝不假设默认参数**: 任何未在配置中显式定义的参数，必须询问用户确认
2. **绝不修改原始数据**: 清洗结果写入 `results/tables/<run_id>/cleaned/`，原始路径只读
3. **平行样异常不自动剔除**: 只标记为 outlier，由用户/QAgent 决定
4. **统计假设失败时**: 不静默降级，记录 assumption_violations 并按决策树降级到非参方法
5. **小样本 (n<5) 禁止仅凭 Shapiro-Wilk 切换路径**: 需结合 Q-Q 图目视 + 领域知识

## 快速调用示例

```python
from envsci_workflow.pipeline import EnvSciPipeline

# 基础用法
pipe = EnvSciPipeline(data_dir="examples/example_data", result_dir="results")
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

## 项目路径

- 源码: `envsci_workflow/`
- 工作流知识: `workflow_knowledge/`
- 变量字典: `workflow_knowledge/variable_dictionary.yaml`
- 统计决策树: `workflow_knowledge/statistical_decision_tree.yaml`
- 绘图样式: `workflow_knowledge/plot_style.yaml`
- 历史运行: `runs/`
