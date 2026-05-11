---
short_id: mo2022b
batch: 4
citation: "Mo X, Wang M, Wang Y, Zhang P, Zhang A, Kong D, Zeng H, Wang J (2022) Rhizosphere 23, 100553. High content and distinct spectroscopic characteristics of water-extractable organic matter in rhizosheath soils in a semiarid grassland"
type: original
extracted_at: 2026-05-04
---

# literature_card_mo2022b — 根际WEOM × EEM-PARAFAC × 半干旱草地

## 1. Research Question

### 核心问题
根鞘土壤水提取有机质(WEOM)的数量和质量与无根鞘土壤有何差异？根鞘WEOM如何随植物生长阶段(早/中/晚)变化？

### 研究假设
1. 根鞘WEOM含量更高，芳香性和分子量更低(因根系分泌物贡献)
2. 随着根鞘发育，WEOM含量逐渐增加，芳香性和分子量降低

**Source:**
- `source: {file: "mo2022b.md", page: 1, quote: "the quantity and quality of water-extractable organic matter (WEOM) and its temporal dynamics in rhizosheath soils, however, remain unclear"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 光学参数 | DOC, DTN, WEOC, SUVA254, E2/E3, SR, FI, HIX, BIX | Aqualog; 1:20土水比提取 | `source: {file: "mo2022b.md", page: 2, quote: "WEOM in rhizosheath and non-rhizosheath soils was extracted with Milli-Q water at a soil-to-water ratio of 1:20"}` |
| EEM-PARAFAC | 荧光组分(腐殖质类和蛋白质类) | PARAFAC建模 | `source: {file: "mo2022b.md", page: 1, quote: "using ultraviolet–visible and excitation-emission matrix fluorescence spectroscopy"}` |

## 3. Experimental Design

- 与mo2022a同地点(多伦, 内蒙古)同物种
- 根鞘土(4 RFP) vs 无根鞘土(4 NRFP); 时序(早/中/晚)
- 1.5g土+30mL Milli-Q(1:20), 200rpm, 2h, 20°C
- 0.45µm PES过滤

**Source:**
- `source: {file: "mo2022b.md", page: 2, quote: "A total of 1.5 g of soil was added to 30 mL of Milli-Q water and shaken at 200 rpm for 2 h at 20 °C"}`

## 4. Statistical Methods

| 方法 | 用途 | 来源标注 |
|-----|------|---------|
| ANOVA + Tukey/Tukey-Kramer | RFP vs NRFP组间差异 | — |
| Paired t-test | 时序差异 | — |

## 5. Figures

| 图号 | 类型 | 核心内容 |
|-----|------|---------|
| Fig. 1-2 | 柱形图 | WEOC/CDOM/FDOM的组间和时序差异; RFP土壤WEOC高88% |
| Fig. 3 | EEM等高线 | PARAFAC组分分布 |
| Fig. 4 | 光学指数对比 | SUVA254/E2E3/SR/FI/HIX/BIX的组间和时序变化 |

## 6. Result Phrasing

- "rhizosheath soils had 88% more bulk WEOM... 44% more chromophoric WEOM, 55% more humus-like... and 152% more protein-like fluorescent WEOM compared with non-rhizosheath soils."
  - `source: {file: "mo2022b.md", page: 1, quote: "rhizosheath soils had 88% more bulk WEOM... 44% more chromophoric WEOM, 55% more humus-like... and 152% more protein-like fluorescent WEOM"}`
- "rhizosheath WEOM exhibited lower aromaticity and molecular size and higher fresh microbial contributions."

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | WEOM全套光学分析 | aligned | SUVA254/E2E3/SR/FI/HIX/BIX+PARAFAC | 与Batch 1标准一致 |
| literature_method_bank.md | 根鞘WEOM研究 | 新增 | mo2022a+SOC + mo2022b+WEOM 互补设计 | — |
