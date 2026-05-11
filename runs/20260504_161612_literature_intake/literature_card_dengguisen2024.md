---
short_id: dengguisen2024
batch: 9
citation: "邓桂森 (2024) 硕士学位论文, 南方科技大学. 热带树木细根残体降解过程及其对微生物群落结构的调控"
type: thesis
treat_as_thesis: true
extracted_at: 2026-05-04
---

# literature_card_dengguisen2024 — 热带40树种 × 细根降解 × 13C NMR + 酚类 × 微生物残体碳

## 1. Research Question
热带森林不同树种(40种)细根残体中不同官能团碳组分和酚类物质的降解动力学有何差异？细根性状如何调控微生物群落和微生物残体碳积累？

## 2. Data Types
| 数据类型 | 变量/指标 | 备注 |
|---------|----------|------|
| 细根性状 | 形态(直径/SRL/RTD)、化学(13C NMR碳官能团: alkyl/O-alkyl/aromatic/carboxyl) | 40树种 |
| 野外降解 | 867天; 总有机碳残留%; 4官能团碳组分残留%; 可CuO氧化酚(木质素标志物); 碱水解酚(酯键结合) | 野外埋袋法 |
| 室内微宇宙 | 33树种; 细菌+真菌16S/ITS; 微生物残体碳(氨基糖); 共现网络 | 1年培养 |

## 3. Key Findings
- 867天后总有机碳残留24.6±9.7%; 热带细根降解速率高于其他气候带
- 降解残留顺序: O-alkyl-C(21.5%) < aromatic-C(21.6%) < carboxyl-C(27.1%) < alkyl-C(38.9%)
- 木质素(CuO氧化酚)残留19.4% < TOC残留24.6% → 热带细根中木质素高度可降解
- 细根形态性状比化学性状更能预测碳组分降解
- 烷基碳组分的顽抗性高于芳香碳组分（碱水解酚残留43.6%）
- 真菌群落受结构性碳组分影响; 细菌群落受水溶性组分影响

## 4. Workflow Knowledge Cross-check
| 知识域 | 现状 | Proposal |
|-------|------|---------|
| literature_method_bank.md | 新增 | 热带40树种细根降解管线(野外867天+室内1年微宇宙) |
| statistical_decision_tree.yaml | aligned | 碳组分残留率计算; 细根性状-降解率关联分析 |
| fticr_rules.yaml | N/A | 本研究未使用FT-ICR(仅13C NMR+湿化学) |
