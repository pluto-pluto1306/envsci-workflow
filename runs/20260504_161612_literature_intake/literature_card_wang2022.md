---
short_id: wang2022
batch: 7
citation: "Wang Y, Liu Y, Chu RK, Bowden RD, Lajtha K, Simpson MJ, Wang J (2022) ACS Earth Space Chem. 6, 2142-2148. Characterization of Sequentially Extracted SOM by ESI/APPI FT-ICR MS"
type: original
extracted_at: 2026-05-04
---

# literature_card_wang2022 — 序列提取 × ESI/APPI双源 × FT-ICR × N添加

## 1. Research Question
序贯提取(有机溶剂→碱水解→CuO氧化) + ESI/APPI双电离源FT-ICR MS能否揭示SOM中"小分子→生物聚合物"的完整化学多样性？长期N添加如何改变SOM的各组分？

## 2. Data Types
- DcMe-SOM(二氯甲烷/甲醇提取) → KOHHy-SOM(碱水解) → CuOOx-SOM(CuO氧化)
- FT-ICR MS: ESI(-) + APPI(+)双电离源
- 长期N添加实验林地

## 3. Key Finding
"From DcMe-SOM to CuOOx-SOM, the total number of assigned formulas, average O/C ratio, aromaticity, and unsaturation degree of SOM continuously increased... With long-term nitrogen addition, the average m/z, unsaturation degree, aromaticity, and oxidation state of SOM increased"
- `source: {file: "wang2022.md", page: 1, quote: "From DcMe-SOM to CuOOx-SOM, the total number of assigned formulas, average O/C ratio, aromaticity, and unsaturation degree of SOM continuously increased"}`

## 4. Workflow Knowledge Cross-check
| 知识域 | 现状 | Proposal |
|-------|------|---------|
| fticr_rules.yaml | 新增 | ESI+APPI双源FT-ICR MS在SOM分析中的应用(APPI有效检测低极性化合物) |
| literature_method_bank.md | 新增 | 序贯提取+双电离源联用管线 |
