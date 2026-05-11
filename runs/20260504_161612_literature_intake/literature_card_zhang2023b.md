---
short_id: zhang2023b
batch: 2
citation: "Zhang Q, Wang Y, Guan P, Zhang P, Mo X, Yin G, Qu B, Xu S, He C, Shi Q, Zhang G, Dittmar T, Wang J (2023) Environ. Sci. Technol. 57, 17291-17301. Temperature Thresholds of Pyrogenic Dissolved Organic Matter in Heating Experiments Simulating Forest Fires"
type: original
extracted_at: 2026-05-04
---

# literature_card_zhang2023b — 热解PDOM × TTmax/TT0 × FT-ICR × 温度阈值

## 1. Research Question

### 核心问题
在模拟森林火灾的加热实验中，热解DOM各组分的温度阈值（TTmax: DOM产量最大时的温度; TT0: DOC净增益转为净损失的温度）分别是多少？这些阈值在O层凋落物和A层矿质土壤之间、在不同的DOM组分（结构、荧光、分子式层面）之间有何差异？

### 子问题
1. 加热温度（150-500°C，25°C间隔）对DOC含量和DOM光学/荧光/分子特性的影响
2. 各DOM组分的TTmax和TT0在O层 vs A层的差异（矿物保护效应）
3. 不同DOM组分（碳水化合物/脂肪族→蛋白质/多肽→多酚→稠环芳烃）的热降解顺序

**Source:**
- `source: {file: "zhang2023b.md", page: 1, quote: "the temperature thresholds at which maximum amounts of DOM are produced (TTmax) and at which the DOC gain turns into net DOC loss (TT0) remain unidentified on a component-specific basis"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 基本参数 | TOC, DOC, DTN, %Massremain, DOC/TOC | Vario MACRO Cube+TOC-L | `source: {file: "zhang2023b.md", page: 2, quote: "The DOC and dissolved total nitrogen (DTN) concentrations in the water extracts were determined with a TOC-L CSH/CSN analyzer"}` |
| 13C NMR | 4结构碳: alkyl-C, O-alkyl-C, aromatic+phenolic-C, carboxyl+carbonyl-C | 固体13C CPMAS; 评估TOC和DOC结构 | `source: {file: "zhang2023b.md", page: 2, quote: "The solid-state 13C NMR spectra were split into four shift regions"}` |
| 光学参数 | SUVA254, E2/E3, HIX; EEM-PARAFAC 4C (C1微生物腐殖质/C2陆源腐殖质I/C3陆源腐殖质II/C4芳香蛋白类) | Aqualog; split-half验证; OpenFluor比对 | `source: {file: "zhang2023b.md", page: 3, quote: "A four-component (C1−C4) model was finally established"}` |
| FT-ICR MS | MW, DBE, AImod; 5类生化组分: condensed aromatics(AImod≥0.67), polyphenolics(0.5≤AImod<0.67), highly unsaturated(AImod<0.5,H/C<1.5), aliphatics(1.5≤H/C≤2,N=0), peptides(1.5≤H/C≤2,N>0) | 9.4T Apex-ultra; S/N>6; Kellerman+Rossel分类法 | `source: {file: "zhang2023b.md", page: 3, quote: "Five biochemical groups were assigned following the classification method in Kellerman et al. and Rossel et al."}` |
| Maillard产物 | 与Hemmler et al. 2021报道的Maillard产物公式比对 | 250-350°C间鉴定 | `source: {file: "zhang2023b.md", page: 3, quote: "the calculation of Maillard reaction products is based on Hemmler et al."}` |

## 3. Experimental Design

### 实验体系
- **样品**: 棋盘山(Qipan Mountain)温带森林O层凋落物(detritus) + A层矿质土壤(0-3cm, Alfisol)
- **加热方案**: 马弗炉, 空气气氛, 2h; 15个温度梯度: 150→500°C, 25°C间隔
- **DOM提取**: 8g材料+320mL超纯水(1:40), 200rpm, 2h; 离心+0.45μm PES过滤
- **重复**: 每个温度3个重复
- **FT-ICR MS**: 3重复等体积混合成复合样品(确保45μg-C/mL)

### 关键创新: 温度阈值定义
- **TTmax**: %HIC达到最大时的加热温度
- **TT0**: %HIC从正转负且不再回升到正值的温度
- **%HIC计算**: 将质量损失归一化到pre-heating质量

**Source:**
- `source: {file: "zhang2023b.md", page: 2, quote: "we heated the dried detritus and soil materials in a muffle furnace with air for 2 h... ranging from 150 to 500, with a 25 °C increment"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| %HIC公式体系 | 加热诱导变化的标准化计算 | 3组公式(eq 3-5): 分别用于溶解度、DOC含量、DOM组分含量; 均考虑质量损失 | `source: {file: "zhang2023b.md", page: 3, quote: "The heating-induced changes in the contents of DOC (%HICDOC) and the DOM components (%HICx) were estimated"}` |
| 温度阈值判定 | TTmax和TT0的操作性识别 | 从%HIC曲线趋势中判断; n=3 | 无传统统计检验 |
| 误差表达 | mean ± standard error (n=3) | "to enhance the clarity of variations" | `source: {file: "zhang2023b.md", page: 4, quote: "The error bars represent standard errors (n = 3) rather than standard deviations to enhance the clarity of variations"}` |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 折线图, 4子图 | TOC/DOC含量和DOC/TOC随温度变化; TT0标记(绿/红箭头) | 误差棒SE(n=3); 绿箭头=TT0 of detritus(325°C), 红箭头=TT0 of soil(375°C) |
| Fig. 2 | 多子图(a-h) | TOC/DOC的13C NMR结构组分随温度变化; %HICi | 4结构碳×2(绝对含量+%HIC); >400°C未分析(信号不足) |
| Fig. 3 | 多子图(a-h) | 结构组分溶解度及%HICsolu_ct随温度变化 | TTmax和TT0标记 |
| Fig. 4-6 | EEM等高线+折线+van Krevelen | 4荧光组分C1-C4分布及%HICj/FT-ICR分子变化 | 5类生化组分标记; 250°C处Maillard产物出现 |

## 6. Result Phrasing

### 关键结论句式
- **TTmax一致性**: "TTmax was similar for detritus and soil and ranged between 225 and 250 °C for bulk dissolved organic carbon (DOC) and most DOM components."
  - `source: {file: "zhang2023b.md", page: 1, quote: "TTmax was similar for detritus and soil and ranged between 225 and 250 °C for bulk dissolved organic carbon (DOC)"}`
- **TT0差异**: "TT0 was consistently lower in detritus than in soil... the detritus materials are more likely to experience a net DOC loss (at ≥325 °C) than soil materials (at ≥375 °C)"
  - `source: {file: "zhang2023b.md", page: 1, quote: "TT0 was consistently lower in detritus than in soil"}`
- **组分热降解顺序**: "net loss was observed initially in molecular formulas tentatively associated with carbohydrates and aliphatics, then proteins, peptides, and polyphenolics, and ultimately condensed aromatics."
  - `source: {file: "zhang2023b.md", page: 1, quote: "net loss was observed initially in molecular formulas tentatively associated with carbohydrates and aliphatics, then proteins, peptides, and polyphenolics, and ultimately condensed aromatics"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| fticr_rules.yaml | 5类生化分类 vs 7类 | **divergent** | 本文采用Kellerman+Rossel 5分类法(无lipid/amino sugar/tannin), 与cai0000/du2023a的7分类法不同 | **Proposal**: fticr_rules.yaml应同时收录两种分类体系; 5分类法适合热解DOM(以AImod为核心), 7分类法适合非热解DOM |
| fticr_rules.yaml | Maillard反应产物鉴定 | **新增** | 通过分子式比对识别Maillard产物 | 可将Maillard产物公式列表收录为参考数据库 |
| dom_optics_rules.yaml | EEM-PARAFAC 4C | aligned | C1-C4命名与li2022类似 | — |
| statistical_decision_tree.yaml | %HIC公式体系 | **新增** | 创新的加热效应标准化计算方法, 考虑了质量损失 | 可作为对比实验(处理vs对照)效应量计算的通用框架 |
| statistical_decision_tree.yaml | 温度阈值操作性定义 | **新增** | TTmax/TT0的操作性定义方法 | **Proposal**: 统计决策树可增加"阈值识别"模块——当响应变量随连续变量呈非单调变化时 |
| literature_method_bank.md | Maillard产物鉴定法 | **新增** | 分子式比对法识别热反应产物 | — |
