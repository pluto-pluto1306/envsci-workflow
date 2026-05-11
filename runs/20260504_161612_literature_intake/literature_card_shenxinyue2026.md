---
short_id: shenxinyue2026
batch: 9
citation: "沈心悦 (2026) 硕士学位论文, 南方科技大学. 长期凋落物输入改变对森林土壤中溶解性有机质和黑碳赋存的影响"
type: thesis
treat_as_thesis: true
extracted_at: 2026-05-04
---

# literature_card_shenxinyue2026 — DIRT实验 × DOM × DBC × 4森林站点 × FT-ICR + BPCA

## 1. Research Question
长期(≥20年)凋落物添加与去除(DIRT实验)对森林土壤中活性DOM和惰性BC赋存特征有何影响？局域环境因子如何调控这种响应？

## 2. Data Types
| 数据类型 | 变量/指标 | 备注 |
|---------|----------|------|
| DOM定量/光学 | DOC, SUVA254, E2/E3, FI, HIX, BIX; EEM-PARAFAC | — |
| DOM分子 | FT-ICR MS (MW, H/C, O/C, DBE, AImod, NOSC; CHO/CHON/CHOS/CHONS; 生化分类) | 9.4T ESI- |
| BC/DBC (BPCA) | BC含量, DBC含量, DBC/BC, B6CA/B5CA | 65% HNO3, 170°C, 8h; HPLC-DAD |
| SOC | SOC含量, C/N | 元素分析 |

## 3. Experimental Design
- **4个森林站点**: Bousson, Harvard, 等(长期DIRT实验点); ≥20年处理
- **处理**: Control / Litter addition / Litter removal / No input (去除凋落物+根系)
- **剖面**: 表层+深层

## 4. Key Findings
- 凋落物添加→DOC未显著增加, 但DOM向高芳香性/高腐殖化方向转化
- 凋落物去除→DOC显著下降, DOM向低分子量/低芳香性转变, 微生物源贡献提升
- BC含量对凋落物改变响应较弱但周转敏感: 添加→DBC/BC ↑(微生物激发BC氧化); 去除→BC储量↓
- 站点间差异显著: Bousson去除下DOM芳香性反而增强; Harvard DOM较稳定
- 温度/降水量/年凋落物量调控DOM转化路径

## 5. Workflow Knowledge Cross-check
| 知识域 | 现状 | Proposal |
|-------|------|---------|
| dom_optics_rules.yaml | aligned | — |
| fticr_rules.yaml | aligned | — |
| bpca_black_carbon_rules.yaml | aligned | BPCA方法一致 |
| literature_method_bank.md | 新增 | DIRT实验(detrital input removal & transfer)的DOM-BC联合分析; 4站点多处理对比设计; BC老化研究框架 |
