---
short_id: xu2024a
batch: 5
citation: "Xu S, Wang J, Sayer EJ, Lam SK, Lai DYF (2024) Sci. Total Environ. 908, 168171. Precipitation change affects forest soil carbon inputs and pools: A global meta-analysis"
type: meta-analysis
extracted_at: 2026-05-04
---

# literature_card_xu2024a — 全球meta × 降水变化 × 森林SOC

## 1. Research Question
降水变化(干旱/灌溉)对森林SOC库、植物C输入和土壤环境的全球meta分析效应。

**Source:**
- `source: {file: "xu2024a.md", page: 1, quote: "there is great uncertainty around the response of forest soil organic carbon (SOC) to precipitation change"}`

## 2. Data Sources
- **数据量**: 161 studies, 139 forest sites worldwide
- **检索**: 未明确报告数据库; 基于两处理组: drought vs irrigation

## 3. Statistical Methods (meta-analysis)
| 方法 | 参数 | 备注 |
|-----|------|------|
| 效应量 | lnRR (log response ratio) | 与yang2022和xu系列其他论文一致 |
| 异质性 | Q test + I² | 预期使用 |
| 模型 | random-effects / mixed-effects | 预期使用 |
| 软件 | R metafor 或类似 | 课题组meta系列统一工具链 |

## 4. Key Result
"SOC content was not affected by precipitation change... but both drought and irrigation altered plant C inputs and soil properties"

## 5. Workflow Knowledge Cross-check
| 知识域 | 对照项 | 现状 | Proposal |
|-------|--------|------|---------|
| statistical_decision_tree.yaml | meta-analysis | aligned | 课题组meta系列标准: lnRR + I² + random-effects |
| literature_method_bank.md | 降水变化meta | **新增** | 收录为"气候变化meta-analysis设计模板" |
