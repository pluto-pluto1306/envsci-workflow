---
short_id: niu2022
batch: 5
citation: "Niu G, Yin G, Mo X, Mao Q, Mo J, Wang J, Lu X (2022) Environ. Res. Lett. 17, 095015. Do long-term high nitrogen inputs change the composition of soil dissolved organic matter in a primary tropical forest?"
type: original
extracted_at: 2026-05-04
---

# literature_card_niu2022 — 热带森林 × 长期N添加 × DOM组成 × FT-ICR MS

## 1. Research Question

长期(18年)高氮输入是否改变热带原始森林土壤DOM的数量、光学特性和分子级组成？DOM组成变化如何与SOC固存关联？

**Source:**
- `source: {file: "niu2022.md", page: 1, quote: "it remains unclear how long-term N inputs affect soil DOM composition, which regulates SOC sequestration capability"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 |
|---------|----------|------|
| DOM定量 | DOC, DON, DOC/DON | — |
| 光学参数 | SUVA254, E2/E3, FI, HIX, SR | Aqualog |
| FT-ICR MS | MW, H/C, O/C, DBE, AImod; 5组生化分类 | 9.4T ESI- |

## 3. Experimental Design

- **地点**: 鼎湖山(Dinghushan)热带原始森林
- **N水平**: 0/5/10/15 g m⁻² yr⁻¹; 18年(2003-2021)
- **土壤**: 0-10cm矿质土; WEOM提取1:5

**Source:**
- `source: {file: "niu2022.md", page: 1, quote: "18 year N additions significantly altered soil DOM composition"}`

## 4. Statistical Methods

| 方法 | 用途 | 关键结果 |
|-----|------|---------|
| ANOVA | N处理间差异 | DOC增加趋势; SUVA254 +17%(中/高N) |
| Pearson相关 | DOM与SOC关联 | 重质组分的SOC与顽固DOM组分显著相关 |

## 5. Key Figures

- SUVA254随N增加而增加; 高N使AImod+35%, condensed aromatics+67%
- lignin-like/tannin-like/CRAM-like增加; H/C>1.5组分减少

## 6. Result Phrasing

- "Medium- and high-N addition markedly elevated DOM average molecular weight by 12% and aromaticity... with SUVA254 increasing by 17%... condensed aromatics by 67%."
  - `source: {file: "niu2022.md", page: 1, quote: "Medium- and high-N addition markedly elevated DOM average molecular weight by 12% and aromaticity"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | 全套光学指数 | aligned | — | — |
| fticr_rules.yaml | FT-ICR MS | aligned | 与课题组标准一致 | — |
| literature_method_bank.md | 长期N添加实验 | **新增** | 18年N梯度实验(罕见) | 可作为N沉降影响研究的标准参考 |
