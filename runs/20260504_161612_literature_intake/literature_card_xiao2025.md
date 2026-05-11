---
short_id: xiao2025
batch: 3
citation: "Xiao X, Cao Y, Zhao C, Hu W, Yang B, Lu H, Zhong G, Luo C, Zhang G, Cao C, Wang J (2025) ACS Earth Space Chem. Distinct Spatial Distributions and Drivers of Soil Black Carbon and Dissolved Black Carbon in the Xinfengjiang Watershed, South China"
type: original
extracted_at: 2026-05-04
---

# literature_card_xiao2025 — BC/DBC × 流域空间 × BPCA × 随机森林

## 1. Research Question

### 核心问题
在流域尺度上，土壤BC和DBC的空间分布模式是否耦合？它们的环境驱动因子有何异同？土地利用类型如何影响BC和DBC的芳香缩合度？

### 研究假设
1. DBC作为BC的降解产物，其空间分布与BC相似
2. 不同土地利用类型间BC/DBC含量和芳香缩合度有显著差异

**Source:**
- `source: {file: "xiao2025.md", page: 2, quote: "the spatial distributions of BC and DBC in soils and their driving factors at the watershed scale remain poorly understood"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 土壤理化 | SOC, TN, C/N, TP, AP, CEC, pH, EC, 容重, 质地(砂/粉/粘) | Vario Micro Cube; Malvern Mastersizer 3000 | `source: {file: "xiao2025.md", page: 3, quote: "Soil samples were acidified with hydrochloric acid, after which soil total organic carbon (SOC) and total nitrogen contents were determined"}` |
| BC/DBC (BPCA) | BC含量, DBC含量, DBC/DOC, DBC/BC, DBC/SOC; B6CA, B5CA, B4CA, B3CA; B6CA/B5CA | HPLC; 65% HNO3, 170°C, 8h密封安瓿管; 转换因子×2.27 | `source: {file: "xiao2025.md", page: 3, quote: "Both the BC and DBC contents in soils were quantified using BPCA molecular markers"}` |
| CDOM/DOM光学 | a254, SUVA254, FI, HIX, BIX; DOC, DTN | Aqualog; TOC-L | `source: {file: "xiao2025.md", page: 3, quote: "The absorbance coefficient a254 (m−1) was used to indicate the abundance of chromophoric dissolved organic matter"}` |

## 3. Experimental Design

### 流域采样
- **地点**: 新丰江流域(东源县, 广东), 珠江流域, 5813 km², 亚热带季风
- **网格化法**: 61个网格(10×10km); 每网格1个30×30m样点; 最终: 25森林/24灌丛/6草地/6农田
- **采样**: 2023年5月; 0-20cm, 6芯混合(5芯理化+1芯容重)
- **火历史**: FIRMS数据, 2001-2011零星火灾, 2012年后<1%

### BPCA分析
- 50mg土壤+2mL 65% HNO3, 密封安瓿管, 170°C, 8h
- N2吹干→1mL超纯水复溶→0.22µm PTFE→HPLC-DAD(U3000, Poroshell 120 SB-C18柱)

### 随机森林模型
- 因变量: BC和DBC含量
- 自变量: SOC, TN, DOC, DTN, pH, EC, 容重, 土壤质地, a254, SUVA254, FI, HIX, BIX等

**Source:**
- `source: {file: "xiao2025.md", page: 3, quote: "a total of 61 grids (10 × 10 km each) were deployed across the watershed"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| Kriging插值 | BC和DBC空间分布图 | — | `source: {file: "xiao2025.md", page: 2, quote: "Kriging interpolation to assess their spatial distributions"}` |
| Random Forest回归 | 识别BC/DBC含量的环境驱动因子 | 多变量预测模型 | `source: {file: "xiao2025.md", page: 2, quote: "random forest regression to identify environmental drivers"}` |
| ANOVA (隐含) | 土地利用类型间BC/DBC差异检验 | — | — |
| Spearman相关 | 变量间关联分析 | 隐含 | — |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 地图+饼图 | 新丰江流域高程+土地利用+61采样点 | 4种颜色=4种土地利用 |
| Fig. 2 | Kriging插值图 | BC和DBC含量的空间分布 | 热图叠加流域边界 |
| Fig. 3 | 箱线图 | 不同土地利用类型的BC/DBC含量/比值/B6CA/B5CA | 4组箱线 |
| Fig. 4 | 随机森林变量重要性柱形图+SHAP | BC和DBC的主要驱动因子 | TN和DTN为BC最强正因子; a254为DBC最强预测因子 |

## 6. Result Phrasing

### 关键结论句式
- **解耦模式**: "Results revealed decoupling of BC and DBC spatial patterns within the watershed."
  - `source: {file: "xiao2025.md", page: 1, quote: "decoupling of BC and DBC spatial patterns within the watershed"}`
- **农田效应**: "Cropland soils had the highest average DBC-to-dissolved organic carbon, DBC-to-BC, and DBC-to-soil organic carbon ratios and the lowest B6CA/B5CA ratios."
  - `source: {file: "xiao2025.md", page: 1, quote: "Cropland soils had the highest average DBC-to-dissolved organic carbon, DBC-to-BC, and DBC-to-soil organic carbon ratios"}`
- **驱动因子**: "Total nitrogen and dissolved total nitrogen were the strongest positive factors influencing the BC content, while bulk density was a major negative factor. For DBC content, a254 was the primary predictor."

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| bpca_black_carbon_rules.yaml | BPCA方法 | aligned | 65% HNO3, 170°C, 8h; ×2.27转换因子; HPLC-DAD分离; B3CA/B4CA/B5CA/B6CA | — |
| bpca_black_carbon_rules.yaml | B6CA/B5CA缩合度指标 | aligned | 与zhao2024和zhang2024a一致 | — |
| statistical_decision_tree.yaml | Random Forest + Kriging | aligned | RF变量重要性 + SHAP; 地理空间插值 | — |
| statistical_decision_tree.yaml | BC-DBC驱动因子解耦分析 | **新增** | 首次在课题组文献中同时建模BC和DBC的独立驱动因子 | **Proposal**: 收录"双变量空间驱动因子解耦分析"框架 |
| literature_method_bank.md | 流域网格化采样设计 | **新增** | 61网格(10×10km)均匀覆盖 | 可作为流域尺度土壤采样标准设计参考 |
