---
short_id: yang2022
batch: 3
citation: "Yang B, Shi Y, Xu S, Wang Y, Kong S, Cai Z, Wang J (2022) Environ. Sci.: Processes & Impacts 24, 32-41. Polycyclic aromatic hydrocarbon occurrence in forest soils in response to fires: a summary across sites"
type: meta-analysis
extracted_at: 2026-05-04
---

# literature_card_yang2022 — PAH × 森林土壤 × 跨场地 meta-analysis (143 set)

## 1. Research Question

### 核心问题
森林火灾后土壤PAH浓度和组成如何受土壤深度、火强度、火后时间和植被类型的影响？通过meta-analysis量化这些因素的效应。

### 研究假设
1. 火烧后土壤总PAH浓度和毒性当量(TEQ)在土壤层、火强度、火后时长和植被类型间有差异
2. 火烧后PAH环境健康风险显著

**Source:**
- `source: {file: "yang2022.md", page: 2, quote: "factors controlling PAH production in soils subjected to fires in different sites are poorly understood"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 文献数据 | 16 EPA优控PAH浓度(ng/g dw); 总PAH; TEQ | 2000-2020, Web of Science + Google Scholar | `source: {file: "yang2022.md", page: 3, quote: "articles and dissertations on PAHs associated with forest fires for the period from 2000 to 2020 were retrieved from the Web of Science... and Google Scholar"}` |
| 效应量 | lnRR = ln(Xt/Xc) | 对数响应比 | `source: {file: "yang2022.md", page: 3, quote: "ln RR(X) = ln(Xt / Xc)"}` |
| 分类变量 | 土壤深度(ash/0-5cm/>5cm), 火强度(mild/moderate/high), 火后时长(<1m/1-6m/6-12m/12-24m/>24m), 植被(阔叶/针叶/灌木) | — | `source: {file: "yang2022.md", page: 3, quote: "data were sorted into the following categories: soil depth... fire intensity... post-fire duration... vegetation type"}` |
| 风险评估 | TEQ = Σ(PAHi × TEFi); HQ, HI (非致癌); ILCR (致癌) | TEF基于BaP等价因子 | — |

## 3. Experimental Design (数据整合流程)

### 纳入/排除标准
- 关键词: wildfire/forest fire/grassland fire + PAHs + soil
- 需同时报告fire-affected和reference(unburned)土壤的PAH浓度
- 14篇已发表实验研究, 143组数据, 51个区域

### 效应量计算
- **lnRR** (自然对数响应比)
- 结果反转换: 百分比变化 = (elnRR − 1) × 100%
- 95%置信区间

### 亚组分析
按4个分类变量分别计算各亚组的pooled lnRR

**Source:**
- `source: {file: "yang2022.md", page: 3, quote: "we analyzed 143 sets of previously published data to evaluate the concentrations and composition profiles of PAHs"}`

## 4. Statistical Methods

| 方法 | 用途 | 参数 | 来源标注 |
|-----|------|------|---------|
| lnRR (log response ratio) | 效应量 | ln(Xt/Xc); 权重基于样本量 | `source: {file: "yang2022.md", page: 3, quote: "The logarithmic response ratio was used to describe the effect size in data analysis"}` |
| 层次分组比较 | 亚组差异 | 按4个分类变量分别pool | — |
| TEQ计算 | 毒性加权 | Σ(PAHi × TEFi) | — |
| 不确定性分析 | 文献质量评估 | 未使用Egger/Begg/funnel plot | 与xu2024系列相比统计严谨度较低 |

### 软件
- 文中未明确报告软件(可能为Excel或R)

### 统计局限性
- 未报告I²异质性统计量
- 未进行发表偏倚检验
- 未区分fixed vs random effects模型

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 森林图变体 | 各亚组的pooled %increase(均值+95%CI) | 4面板(深度/强度/时间/植被); 红色虚线=0%基线 |
| Fig. 2 | 堆叠条形图 | 16 EPA PAH相对组成(环数分布) | 按土壤深度分类: ash以2-3环为主, 深层以4-6环为主 |
| Fig. 3 | 散点图 | TEQ增加% vs 总PAH增加% | 按深度分类标记 |
| Fig. S1 | 地图 | 研究点位置+火强度+效应量 | 全球分布 |

## 6. Result Phrasing

### 关键结论句式
- **总体效应**: "the total PAH concentrations increased by 205% (95% confidential interval of 152–269%; n = 136) in soils associated with fires."
  - `source: {file: "yang2022.md", page: 1, quote: "the total PAH concentrations increased by 205% (95% confidential interval of 152–269%; n = 136) in soils associated with fires"}`
- **深度梯度**: "PAH concentrations in fire-impacted sites increased by 684%, 258%, and 155% in the ash, 0–5 cm soil depth interval, and >5 cm soil depth interval, respectively."
  - `source: {file: "yang2022.md", page: 1, quote: "PAH concentrations... increased by 684%, 258%, and 155% in the ash, 0–5 cm soil depth interval, and >5 cm soil depth interval, respectively"}`
- **火强度悖论**: "increases in PAH concentrations associated with mild-intensity fires (412%) exceeded those associated with moderate-intensity (163%) and high-intensity (168%) fires, which is possibly due to pyromineralization or volatilization"
  - `source: {file: "yang2022.md", page: 1, quote: "increases in PAH concentrations associated with mild-intensity fires (412%) exceeded those associated with moderate-intensity (163%) and high-intensity (168%) fires"}`
- **时间衰减**: "These increases were highest within a month after the fire (280%), gradually decreasing over time, and showed no significant difference compared to the reference sites after 24 months."

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| statistical_decision_tree.yaml | meta-analysis方法标准 | **divergent** | 本文使用简单lnRR分组pool, 未进行I²异质性检验、发表偏倚检验或model选择; 后续xu2024系列使用了更严谨的方法 | **Proposal**: 在meta-analysis模块中标注"课题组内部方法成熟度梯度": yang2022(早期)—xu2024a-d(后期, 更全面); 建议workflow优先遵循xu2024系列的完整流程 |
| bpca_black_carbon_rules.yaml | PAH与BC的关系 | aligned | PAH和BC同为不完全燃烧产物但命运不同 | — |
| statistical_decision_tree.yaml | lnRR效应量计算 | aligned | 与xu2024系列一致 | — |
| literature_method_bank.md | PAH meta-analysis流程 | 新增 | 首次课题组文献系统综合分析PAH | — |
