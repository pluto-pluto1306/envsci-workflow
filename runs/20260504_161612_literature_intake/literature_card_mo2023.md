---
short_id: mo2023
batch: 4
citation: "Mo X, Wang M, Zeng H, Wang J (2023) Geoderma 435, 116500. Rhizosheath: Distinct features and environmental functions (Systematic review and meta-analysis)"
type: review
treat_as_review: true
extracted_at: 2026-05-04
---

# literature_card_mo2023 — 根鞘综述 × 系统综述+元分析

## 1. Research Question

### 核心问题
根鞘(rhizosheath)的术语、形成机制、理化/微生物特征和环境功能是什么？通过系统综述+定量元分析综合当前研究共识与分歧。

### 子问题
1. 根鞘vs根际土壤的术语界定和方法标准化
2. 根鞘形成的多因素机制(根毛/粘液/微生物)
3. 根鞘土壤的物化生特征的定量综合(%水分/SOC/WEOC/微生物量差异)
4. 根鞘的环境功能(固沙/团聚/水养分吸收/碳动态/微生物定殖)

**Source:**
- `source: {file: "mo2023.md", page: 1, quote: "we summarize the terminology, methodology, formation mechanisms, and findings of the features and functions of rhizosheaths via an integrated and quantitative approach"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 文献调查 | 近5年根鞘相关出版物; 术语定义; 采样方法 | Table 1汇总了不同研究的根鞘采集方法 | `source: {file: "mo2023.md", page: 2, quote: "Upon a comprehensive literature survey of relevant publications during the last 5 years"}` |
| 定量综合 | 根鞘vs非根鞘土壤的物化生差异(水分/SOC/WEOC/微生物量等) | %增加量 | `source: {file: "mo2023.md", page: 1, quote: "66% higher water content, 34% higher soil organic carbon, 56% higher water-extractable organic carbon, and 71% higher microbial biomass nitrogen"}` |

## 3. Experimental Design (综述框架)

### 术语框架
- **Rhizosheath**: 紧密附着于根表的鞘状土壤(< 0.3-4.2 mm)
- **Rhizosphere soil**: 松散附着于根表的受根影响的土壤
- **Bulk soil**: 远离根的非根际土壤
- 按根鞘存在与否区分物种: RFP (rhizosheath-forming plants) vs NRFP (non-rhizosheath-forming plants)

### 采集方法分类
- 人工分离法: 摇晃/揉捏/刷取(Kong et al., Rabbi et al.)
- 水洗回收法: 纯水冲洗后烘箱干燥回收(Rabbi et al., Ndour et al., Burak et al.)

**Source:**
- `source: {file: "mo2023.md", page: 2, quote: "Some studies used vigorous shaking, brushing, and hand-kneading to collect rhizosheath soils"}`

## 4. Statistical Methods

| 方法 | 用途 | 备注 |
|-----|------|------|
| 定量综合(meta-analysis) | 汇集多研究的效应量(%差异) | 基础统计水平 |
| 文献内容的系统分类 | 术语/方法/机制/功能 | — |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 照片集 | 不同物种的根鞘形态 | 根表面鞘状土壤结构的视觉对比 |
| Fig. 2 | 概念框架图 | 根际不同区室的术语定义框架 | 从根表面向外: rhizosheath→rhizosphere→bulk soil |
| Fig. 3 | 机制示意图 | 根鞘形成的多因素调控机制 | 根毛+粘液+微生物互作 |
| Fig. 4 | 柱形图/森林图变体 | 根鞘vs非根鞘土壤的物化生特征定量对比 | %水分/SOC/WEOC/微生物量N |

## 6. Result Phrasing

- "we propose a comprehensive framework for the terminology of different rhizosphere compartments, which allows for consistent definitions and improved comparability across studies."
- "rhizosheath soils, such as 66% higher water content, 34% higher soil organic carbon, 56% higher water-extractable organic carbon, and 71% higher microbial biomass nitrogen"

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| literature_method_bank.md | 根鞘术语框架 | **新增** | RFP/NRFP分类; rhizosheath vs rhizosphere vs bulk soil的术语框架 | **Proposal**: 收录为标准术语规范 |
| literature_method_bank.md | 根鞘采集方法综述 | **新增** | 两种主流方法的比较: 人工分离 vs 水洗回收 | 可作为采样SOP选择参考 |
| statistical_decision_tree.yaml | 系统综述方法 | 新增 | 需考虑增加"文献综述SOP"分支 | — |
