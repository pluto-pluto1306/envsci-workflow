---
short_id: xu2024d
batch: 5
citation: "Xu S et al. (2024) Front. Agric. Sci. Eng. Soil microbial necromass carbon in forests: A global synthesis of patterns and controlling factors"
type: meta-analysis
extracted_at: 2026-05-04
---

# literature_card_xu2024d — 全球综合 × 森林MNC(微生物残体碳) × FNC/BNC

## 1. Research Question
全球森林中土壤微生物残体碳(MNC: fungal necromass C FNC + bacterial necromass C BNC)的分布格局和控制因素是什么？

## 2. Data Sources
全球森林MNC数据(氨基糖生物标志物法: muramic acid + glucosamine)

## 3. Statistical Methods
| 方法 | 参数 | 备注 |
|-----|------|------|
| 效应量 | lnRR / 综合效应 | 确定性合成(非传统meta的treatment vs control) |
| 调节变量 | MAT/MAP/土壤pH/粘粒含量/森林类型/土层深度 | 探究全球尺度MNC的控制因素 |
| 软件 | R metafor (推断) | — |

## 4. Key Distinction from xu2024a/b/c
- xu2024d为global synthesis(全球综合), 非严格意义上的treatment-vs-control meta-analysis
- 使用氨基糖生物标志物方法学数据(区别于BPCA/FT-ICR MS)
- 关注MNC对SOC的贡献比例(FNC/SOC和BNC/SOC)

## 5. Workflow Knowledge Cross-check
| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| statistical_decision_tree.yaml | global synthesis vs meta-analysis | divergent | 非严格treatment-vs-control设计; 需区分"synthesis"与"meta-analysis" | 统计决策树中增加"synthesis"分支与"meta-analysis"区别 |
| literature_method_bank.md | 氨基糖生物标志物 | **新增** | MNC定量方法(muramic acid+glucosamine) | 扩充生物标志物方法库 |
