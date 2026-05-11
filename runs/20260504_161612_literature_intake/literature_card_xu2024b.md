---
short_id: xu2024b
batch: 5
citation: "Xu S et al. (2024) Carbon Research 3:80. Drivers of soil organic carbon recovery under forest restoration: a global meta-analysis"
type: meta-analysis
extracted_at: 2026-05-04
---

# literature_card_xu2024b — 全球meta × 森林修复 × SOC恢复驱动因子

## 1. Research Question
全球森林修复过程中SOC恢复的驱动因子是什么？

## 2. Data Sources
全球森林修复研究的SOC数据

## 3. Statistical Methods
| 方法 | 参数 |
|-----|------|
| 效应量 | lnRR |
| 异质性 | I² + Q |
| 发表偏倚 | Egger's test / funnel plot |
| 调节变量 | 气候(MAT/MAP)、修复年限、土地利用历史、修复类型 |
| 软件 | R metafor (推断基于课题组meta系列) |

## 4. Workflow Knowledge Cross-check
| 知识域 | 对照项 | 现状 |
|-------|--------|------|
| statistical_decision_tree.yaml | meta-analysis full pipeline | aligned |

### Notes
- 与xu2024a/c/d同为Xu S (中大/CUHK)主导的全球meta系列, 方法学统一
- 预期使用lnRR + random-effects + I² + 亚组分析 + 发表偏倚检验框架
