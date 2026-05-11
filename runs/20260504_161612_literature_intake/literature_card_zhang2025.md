---
short_id: zhang2025
batch: 2
citation: "Zhang Q, Wang Y, Zhang Y, Zhang J, Hou F, He C, Shi Q, Zhang G, Wang J (2025) Environ. Sci. Technol. 59, 3937-3948. Heating-Induced Changes in Content and Molecular Characteristics of Pyrogenic Dissolved Organic Matter across Soil Types"
type: original
extracted_at: 2026-05-04
---

# literature_card_zhang2025 — 热解 × 多种土壤 × %HIC × 土壤pH调控效应

## 1. Research Question

### 核心问题
在广泛地理尺度上，不同土壤类型（酸/中/碱性）的DOM数量和质量对森林火灾加热的响应（%HIC）如何被土壤性质（特别是pH）调控？

### 子问题
1. 初始土壤pH与%HIC在DOC含量之间的关系
2. 土壤pH调控%HIC在DOM芳香性（SUVA254, AImod）、分子量（E2/E3）、腐殖化程度（HIX）中的作用
3. 酸性和碱性土壤中DOM生物可利用性(%MLBL)对加热的差异响应

### 研究假设
1. 碱性土壤中DOC含量的%HIC更大（因高pH下SOM溶解性更高）
2. 酸性土壤中溶解芳香化合物的%HIC更大（因Fe/Al矿物优先吸附芳香物被热破坏后释放）
3. 碱性土壤中DOM生物可利用性的%HIC更高（碱土金属阳离子桥连减少含氧官能团损失）

**Source:**
- `source: {file: "zhang2025.md", page: 1, quote: "it remains unclear how the heating-induced percent changes (%HIC) in DOM quantity and quality differ among soil types on a wide geographic scale"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| SOC/DOC | SOC, DOC, DOC/SOC | Elementar+TOC-L; 质量归一化 | `source: {file: "zhang2025.md", page: 2, quote: "we normalized the SOC and DOC contents expressed in mg-C/g-heated-soil to mg-C/g-nonheated-soil by multiplying by the preheating-to-postheating soil mass ratio"}` |
| 13C NMR | alkyl, O-alkyl, aromatic+phenolic, carbonyl+carboxyl carbon | 固体13C CPMAS | `source: {file: "zhang2025.md", page: 3, quote: "The NMR spectra were divided into SOC fractions: alkyl (0−50 ppm), O-alkyl (50−110 ppm), aromatic and phenolic (110−165 ppm), and carbonyl and carboxyl (165−210 ppm)"}` |
| 光学 | a350(CDOM), Fmax(3 PARAFAC组分), SUVA254, E2/E3, HIX | Aqualog; 3组分PARAFAC模型 | `source: {file: "zhang2025.md", page: 3, quote: "a three-component model was established"}` |
| FT-ICR MS | MWwa, DBEwa, AImod_wa, %MLBL; 4类: condensed aromatics, polyphenolics, phenolic+highly unsaturated, aliphatics | 9.4T Apex-ultra, ESI-; S/N>6 | `source: {file: "zhang2025.md", page: 3, quote: "Formulas were categorized into four biochemical groups: condensed aromatics... polyphenolics... phenolic and highly unsaturated compounds... aliphatics"}` |

## 3. Experimental Design

### 实验体系
- **12种中国土壤标准物质**: 3酸性(pH<6.5), 2中性(6.5-7.5), 7碱性(pH>7.5); 来自www.gbw-china.com
- **加热**: 250°C和400°C, 马弗炉, 空气, 2h; 装于8cm瓷坩埚, 1cm厚度
- **DOM提取**: 10g土+200mL Milli-Q(1:20), 200rpm, 20°C, 2h; 0.45μm PES
- **非加热对照**: 50°C干燥48h即为nonheated reference

### %HIC计算体系
- 8个独立公式(eq 3-9): 涵盖SOC、DOC、CDOM/FDOM、荧光组分、光学指数、FT-ICR指数、生化组分
- 所有%HIC归一化到pre-heating质量

**Source:**
- `source: {file: "zhang2025.md", page: 2, quote: "Twelve Chinese soil reference materials were purchased... They included three acidic soils, two neutral soils, and seven alkaline soils"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| Spearman相关分析 | DOM特性与土壤pH、矿物元素间的关联 | Origin 2021 | `source: {file: "zhang2025.md", page: 3, quote: "Spearman's correlation analysis and Mantel's test were conducted to explore the relationships between the DOM properties"}` |
| Mantel检验 | 多变量距离矩阵关联 | — | `source: {file: "zhang2025.md", page: 3, quote: "Mantel's test"}` |
| 最小二乘线性回归 | DOM特性/%HIC与土壤pH的线性拟合 | Origin 2021, P<0.05 | `source: {file: "zhang2025.md", page: 4, quote: "Linear regressions... were fitted using the ordinary least-squares method"}` |
| RDA (Redundancy Analysis) | 标准化参数的多变量约束排序 | Canoco 5 for Windows, P<0.05 | `source: {file: "zhang2025.md", page: 4, quote: "Redundancy analysis was conducted for standardized parameters using Canoco 5"}` |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 散点+拟合线, 10子图 | SOC含量/%HICSOC/SOC组分/%HICi vs 初始土壤pH | 250°C(橙)和400°C(红)双温度; 线性拟合及R², P值 |
| Fig. 2 | 散点+拟合线, 多子图 | DOC/CDOM/FDOM含量及%HIC vs pH | 250°C时碱性土壤%HICDOC显著增大 |
| Fig. 3 | 散点+拟合线 | SUVA254/E2E3/HIX及%HIC vs pH | 碱性土壤芳香性%HIC更低 |
| Fig. 4 | 散点+拟合线 | FT-ICR指数(MWwa/DBEwa/AImod_wa/%MLBL)及%HIC vs pH | pH调控DOM分子特性变化的明确证据 |
| Fig. 5 | 散点+拟合线 | 4类生化组分%HIC vs pH | — |
| Fig. 6 | RDA排序图 | DOM特性与土壤环境因子的RDA | 箭头表示土壤pH和矿物元素含量对DOM特性变化的驱动方向 |

## 6. Result Phrasing

### 关键结论句式
- **pH正向调控DOC**: "as soil pH increased, %HIC in DOC content increased... for both heating temperatures."
  - `source: {file: "zhang2025.md", page: 1, quote: "as soil pH increased, %HIC in DOC content increased, while %HIC in aromaticity-related indices of DOM decreased for both heating temperatures"}`
- **pH负向调控芳香性**: "while %HIC in aromaticity-related indices of DOM decreased for both heating temperatures."
  - `source: {file: "zhang2025.md", page: 1, quote: "%HIC in aromaticity-related indices of DOM decreased for both heating temperatures"}`
- **生态意义**: "wildfires in alkaline soil-dominated forests may cause greater DOM content and biolability in soils, which may facilitate postfire microbial recovery."
  - `source: {file: "zhang2025.md", page: 1, quote: "wildfires in alkaline soil-dominated forests may cause greater DOM content and biolability in soils"}`
- **机制**: "the less sorption of dissolved aromatic compounds by Fe/Al minerals in more alkaline soils would lead to a lower %HIC in dissolved aromatic compounds"
  - `source: {file: "zhang2025.md", page: 2, quote: "the less sorption of dissolved aromatic compounds by Fe/Al minerals in more alkaline soils"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| statistical_decision_tree.yaml | Spearman+Mantel+RDA | aligned | Mantel和RDA未在先前文献中大量使用, 本文提供良好范例 | **Proposal**: 统计决策树增加"土壤地理尺度研究"分支: 当自变量包含多土壤类型+多种土壤性质时, 推荐Spearman/Mantel/RDA组合 |
| statistical_decision_tree.yaml | RDA (Canoco 5) | 新增 | 首次在课题文献中系统使用RDA | 可收录Canoco 5的RDA标准化操作流程 |
| fticr_rules.yaml | 4类生化分类 vs 5/7类 | divergent | 本文用4类别(无肽类独立), 与zhang2023b的5类不同 | **Proposal**: 需在fticr_rules.yaml中明确各分类体系的适用场景: 4类(简洁型), 5类(热解DOM偏好), 7类(全面型) |
| literature_method_bank.md | 土壤参考物质标准 | **新增** | 使用中国土壤标准物质(GSS系列)作为跨土壤类型研究的参考 | **Proposal**: 推荐workflow中涉及多土壤类型对比时使用GBW标准物质以增强可重复性 |
| literature_method_bank.md | Mantel检验 | **新增** | 用于检验两个距离矩阵的相关性 | 收录为多变量分析的可选工具 |
