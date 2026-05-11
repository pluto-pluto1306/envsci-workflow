---
short_id: zhang2023a
batch: 6
citation: "Zhang Q, Wang Y, Zhang X, Mo X, Zhang P, Li H, Jiao JJ, He C, Shi Q, Fu Q, Chen B, Wang J (2023) ACS Earth Space Chem. 7, 2239-2251. DOM Characteristics and Composition of Saline Lakes in the Badain Jaran Desert, China"
type: original
extracted_at: 2026-05-04
---

# literature_card_zhang2023a — 荒漠 × 咸湖 × 14C × DOM × 盐度梯度 × RF

## 1. Research Question
巴丹吉林沙漠10个小型咸水湖中，DOM特性、组成和14C年龄如何随盐度梯度变化？卤素有机质(Cl/Br-DOM)的卤化差异？

## 2. Data Types
- DOC, CDOM/FDOM; FT-ICR MS (9.4T ESI-); 14C同位素(385-3935 yr BP)
- 随机森林(RF)用于关联DOM特性与环境因子

## 3. Key Finding
"DOC significantly increased with salinity... 14C age of SPE-DOM ranging 385−3935 years before present did not correlate with salinity... the brine lakes showed higher relative abundances of chlorine-containing lignin- and lipid-like components... supporting preferential chlorination over bromination"
- `source: {file: "zhang2023a.md", page: 1, quote: "DOC significantly increased with salinity... 14C age of solid-phase extracted DOM ranging 385−3935 years before present"}`

## 4. Workflow Knowledge Cross-check
| 知识域 | 现状 | Proposal |
|-------|------|---------|
| fticr_rules.yaml | 新增 | Cl-含和Br-含有机质的分子鉴定; 卤化选择机制 |
| statistical_decision_tree.yaml | RF | aligned with zhao2024 |
| literature_method_bank.md | 新增 | 14C + FT-ICR MS联用; 盐湖DOM研究 |
