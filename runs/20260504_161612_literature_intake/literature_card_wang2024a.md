---
short_id: wang2024a
batch: 4
citation: "Wang M, Zhang P, Li H, Deng G, Kong D, Kong S, Wang J (2024) Biogeosciences 21, 2691-2704. Molecular-level carbon traits of fine roots: unveiling adaptation and decomposition under flooded conditions"
type: original
extracted_at: 2026-05-04
---

# literature_card_wang2024a — 细根分子碳性状 × 淹水适应 × 序贯提取 + FT-ICR

## 1. Research Question

### 核心问题
淹水环境如何改变细根的分子级碳化合物组成（碳性状）？这种化学适应性如何间接影响细根分解速率——增强还是抵消缺氧的直接效应？

### 研究假设
1. 水生根比土生根含更多芳香物(尤其束缚态化合物)以应对淹水胁迫
2. 水生根分解速率低于土生根(因芳香物富集)

**Source:**
- `source: {file: "wang2024a.md", page: 1, quote: "its impact on molecular-level characteristics of carbon compounds (carbon traits) in fine roots remains largely unexplored"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 序贯提取+GC-MS | FDcMe(二氯甲烷/甲醇提取), FKOHhy(碱水解), FCuOox(CuO氧化) | 从非极性到极性逐步提取; GC-MS靶向分析 | `source: {file: "wang2024a.md", page: 1, quote: "a sequential extraction method, starting from nonpolar to polar solvents"}` |
| FT-ICR MS | 分子式组成 | 非靶向分析 | `source: {file: "wang2024a.md", page: 1, quote: "nontargeted Fourier transform ion cyclotron resonance mass spectrometry"}` |
| 13C NMR+元素分析 | 各提取步骤后残留物的碳功能团和C含量 | Bruker | — |
| 分解实验 | 质量损失曲线; C/N变化 | 有氧/无氧条件下培养 | — |

## 3. Experimental Design

### 研究体系
- **物种**: Dysoxylum binectariferum (常绿药用植物)
- **地点**: 西双版纳热带季雨林
- **处理**: 土生根(SGR) vs 水生根(WGR); 3棵成熟树的根样
- **分解实验**: SGR和WGR分别在好氧和厌氧条件下分解; 质量损失+C/N动态

### 序贯提取管线
1. DCM/MeOH → 游离脂类/萜类 (FDcMe)
2. KOH水解 → 酯键结合脂类 (FKOHhy)
3. CuO氧化 → 木质素/束缚酚类 (FCuOox)

**Source:**
- `source: {file: "wang2024a.md", page: 2, quote: "soil-grown fine roots (SGR) and water-grown fine roots (WGR) of Dysoxylum binectariferum"}`

## 4. Statistical Methods

| 方法 | 用途 |
|-----|------|
| RM ANOVA (隐含) | SGR vs WGR × 提取步骤 |
| 分解动力学曲线拟合 | 质量残留率与时间 |
| WinRHIZO | 根形态参数 |

## 5. Figures

| 图号 | 类型 | 核心内容 |
|-----|------|---------|
| Fig. 1 | 流程图 | 序贯提取+分析管线示意 |
| Fig. 2 | FT-ICR van Krevelen | 3种提取物的分子分布; FDcMe→FCuOox不饱和度/芳香性递增 |
| Fig. 3 | 13C NMR堆叠谱 | 各步骤残留物的功能团变化 |
| Fig. 4 | 分解曲线 | SGR vs WGR在好氧/厌氧下的质量损失; WGR的易分解组分加速了分解 |

## 6. Result Phrasing

- "a consistent increase in the unsaturation degree and aromaticity of the analytes from FDcMe to FCuOox fractions"
- "the adaptive strategy of developing more nonstructural labile components in water-grown roots accelerated root decomposition, thereby counteracting the effects of anoxia."
  - `source: {file: "wang2024a.md", page: 1, quote: "the adaptive strategy of developing more nonstructural labile components in water-grown roots accelerated root decomposition, thereby counteracting the effects of anoxia"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| fticr_rules.yaml | FT-ICR MS分析 | aligned | ESI-; 与课题组标准一致 | — |
| literature_method_bank.md | 序贯提取管线 | **新增** | DCM→KOH→CuO三步序贯提取是课题组首次应用于根组织 | **Proposal**: 收录"细根碳性状序贯提取SOP" |
| literature_method_bank.md | 分解实验(好氧/厌氧) | **新增** | 双对照设计: 基质差异(SGR/WGR) × 氧化条件(好氧/厌氧) | — |
