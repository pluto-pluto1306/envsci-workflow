---
short_id: raozuomin2024
batch: 9
citation: "饶佐民 (2024) 硕士学位论文, 南方科技大学. 镉胁迫下农作物根系分泌物的化学特征及其对土壤细菌的调控作用"
type: thesis
treat_as_thesis: true
extracted_at: 2026-05-04
---

# literature_card_raozuomin2024 — Cd胁迫 × 3种作物根系分泌物 × 细菌群落+转录组

## 1. Research Question
Cd胁迫下三种作物(蒺藜苜蓿/番茄/玉米)的根系分泌物分子特征如何变化？分泌物如何定量调控土壤细菌群落的组成、功能和转录活性？

## 2. Data Types
| 数据类型 | 变量/指标 | 备注 |
|---------|----------|------|
| 根系分泌物 | DOC, SUVA254, EEM-PARAFAC(腐殖质类/蛋白质类), XPS(C-C/C=C/C-O/C=O), FT-ICR MS(MW/DBE/AImod/NOSC) | 水培收集; 低镉10µM vs 高镉100µM |
| KEGG代谢物 | 524种特异性代谢物, 69条代谢通路(黄酮/萜类/生物碱) | 非靶向代谢组学 |
| 细菌群落 | 16S rRNA; α/β多样性; 标志物种(LEfSe); 共现网络 | — |
| 转录组 | 宏转录组: 功能基因表达 | — |

## 3. Key Findings
- 低/高Cd: DOC ↓40%/90%, SUVA254 ↑50%/200%, 腐殖质类荧光↑90%/330%, C=C键↑18%/22%
- 多种维度证明Cd胁迫提高了根系分泌物的芳香化程度
- 不同植物分泌物对细菌影响种间差异显著
- 萜类/黄酮/生物碱等次生代谢物在Cd胁迫下特异性上调
- 变形菌门↑、放线菌门↑、酸酐菌门↓、芽孢杆菌门↓

## 4. Workflow Knowledge Cross-check
| 知识域 | 现状 | Proposal |
|-------|------|---------|
| dom_optics_rules.yaml | aligned | 首次将EEM+FT-ICR应用于根系分泌物表征 |
| fticr_rules.yaml | aligned | 与课题组标准一致 |
| literature_method_bank.md | 新增 | 水培根分泌物收集+分子表征+宏转录组的完整管线; Cd胁迫作为模式胁迫 |
