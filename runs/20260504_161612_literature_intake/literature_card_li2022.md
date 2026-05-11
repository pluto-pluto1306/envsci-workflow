---
short_id: li2022
batch: 1
citation: "Li L-P, Liu Y-H, Ren D, Wang J-J (2022) Water Research 211, 118044. Characteristics and chlorine reactivity of biochar-derived dissolved organic matter: Effects of feedstock type and pyrolysis temperature"
type: original
agents_invoked: []
extracted_at: 2026-05-04
---

# literature_card_li2022 — BDOM × feedstock × pyrolysis temperature × DBP

## 1. Research Question

### 核心问题
不同原料类型（C-rich vs N-rich）和热解温度（300/500/700 °C）如何影响生物炭衍生溶解有机质（BDOM）的光谱特性、分子特征及其氯化生成消毒副产物（DBPs）的潜能与毒性？

### 子问题
1. 原料类型和热解温度对生物炭元素组成（C/H/N含量、H/C、N/C）的影响规律
2. BDOM的光学特性（SUVA254、FI、HIX、SR）和荧光组分（PARAFAC）如何响应原料和温度
3. BDOM对四类DBPs（THMs、HANs、CHD、HKTs）的特异性生成潜能（SDBP-FP）
4. DBP混合物的微毒性和遗传毒性水平
5. BDOM特性与DBP生成/毒性之间的关联（PCA分析）

**Source:**
- `source: {file: "li2022.md", page: 1, quote: "how feedstock types and pyrolysis temperatures for biochar production would affect the characteristics and chlorine reactivity of BDOM"}`
- `source: {file: "li2022.md", page: 2, quote: "the effects of different feedstock types and pyrolysis temperatures on the BDOM characteristics, as well as the formation and toxicity proxies of the induced DBPs"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 元素组成 | C(%), H(%), N(%), H/C, N/C | 干燃烧元素分析仪 | `source: {file: "li2022.md", page: 2, quote: "Analysis of the elemental composition, including carbon (C), hydrogen (H), and nitrogen (N), was determined in triplicates by dry combustion"}` |
| 水提取基本性质 | pH, EC, WEOC, WEON, DOC, TDN, NH4+-N, NOx--N, DON | 土水比1:50, 0.45 µm过滤 | `source: {file: "li2022.md", page: 2, quote: "The BDOM was extracted in the flasks containing the biochar and Milli-Q water at a biochar-to-water ratio of 1:50"}` |
| 光学参数 | SUVA254 (L/mg-C/m), FI, HIX, SR | Aqualog光谱仪; EEM经背景和内滤校正转Raman单位 | `source: {file: "li2022.md", page: 2, quote: "Specific ultraviolet absorbance at 254 nm (SUVA254 in L/mg-C/m)"}` |
| EEM-PARAFAC | 4组分(C1-C4): 多环芳烃类/陆源腐殖质类/微生物腐殖质类/蛋白质类 | 分半分析验证; OpenFluor比对 | `source: {file: "li2022.md", page: 2, quote: "A four-component model was finally established, and the relative abundance of each component was determined as Fmax/∑Fmax"}` |
| DBP生成潜能 | STHM-FP, SHAN-FP, SCHD-FP, SHKT-FP (μg-DBP/mg-DOC); DBP-FPbiochar (μg-DBP/g-biochar) | GC-ECD, EPA 551.1改进法; 氯化条件: 3 mg-DOC/L, pH 8.0, [Cl2]=(3×[DOC])+(7.6×[NH4+-N]), 25°C, 24h | `source: {file: "li2022.md", page: 3, quote: "The chlorine dose was calculated as [Cl2] = (3 × [DOC]) + (7.6 × [NH4+–N])"}` |
| 毒性 | 微毒性(Microtox, Zn(II)等价), 遗传毒性(SOS/umu, RGA) | MtBE萃取,N2干燥; 遗传毒性阈值:RGA>1.5倍对照 | `source: {file: "li2022.md", page: 3, quote: "the microtoxicity of DBP mixture was highest for the BDOM derived from sludge produced at 300 °C"}` |

## 3. Experimental Design

### 实验体系
- **因子设计**: 6种原料 × 3个热解温度 = 18个处理组, 每组3个重复
- **原料分类**: C-rich (松针pine、小麦秸秆wheat、核桃壳walnut) vs N-rich (苜蓿alfalfa、猪粪manure、污泥sludge)
- **热解条件**: 300/500/700 °C, 升温速率7 °C/min, 停留2h, 限氧; 过2mm和0.18mm筛
- **BDOM提取**: 土水比1:50, 往复振荡150 rpm, 2h, 室温; 0.45 µm PES膜过滤

### 氯化实验设计
- 稀释至3 mg-DOC/L, pH 8.0 ± 0.2
- NaOCl剂量: [Cl2] = (3 × [DOC]) + (7.6 × [NH4+–N])
- 60 mL棕色瓶, 无顶空, 暗处25 ± 0.5 °C, 24 h
- 残氯用过量抗坏血酸(1 M)淬灭
- MtBE萃取(4.5 mL), 取3份1 mL: 第1份GC-ECD分析, 另2份N2干燥后复溶用于毒性测试

### 关键质量控制
- 所有生物炭样品室温风干; 萃取实验每组3个重复
- 毒性预处理(液液萃取+N2干燥)可能造成部分DBP损失, 但可用于相对比较

**Source:**
- `source: {file: "li2022.md", page: 2, quote: "Biochar was prepared by pyrolyzing the powered biomass samples under oxygen-limited conditions with a heating rate of 7 °C/min"}`
- `source: {file: "li2022.md", page: 3, quote: "The headspace-free chlorinated samples in 60-mL brown amber bottles were incubated in dark at 25±0.5 °C for 24 h"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| One-way ANOVA + Tukey's post hoc | 检验不同热解条件和原料类型间各参数差异 | SPSS 20.0, P<0.05 | `source: {file: "li2022.md", page: 3, quote: "One-way analysis of variance (ANOVA) and Tukey's post hoc test was performed"}` |
| Kruskal-Wallis test | ANOVA假设不满足时的非参数替代 | SPSS 20.0, P<0.05 | `source: {file: "li2022.md", page: 3, quote: "the nonparametric Kruskal-Wallis test instead"}` |
| PCA (Principal Component Analysis) | 关联BDOM特性与DBP生成及毒性 | 前两个主成分(PC1 36.7%, PC2 21.7%, 累计58.4%) | `source: {file: "li2022.md", page: 7, quote: "The first two principal components explained 58.4% of the total variation in all parameters (PC1: 36.7%, PC2: 21.7%)"}` |
| Pearson/Spearman相关 | PCA中各变量的loading解读(文中隐含) | — | `source: {file: "li2022.md", page: 8, quote: "DBPs microtoxicity was only weakly and positively linked to SHKT-FP (r2=0.47, P<0.05, Table S3)"}` |

### 统计呈现方式
- 数据以 mean ± standard error (SE) 呈现
- 显著性用字母标记法(a/b/c)标注于表格中

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 堆叠柱形图(stacked bar) | 4个PARAFAC组分(C1-C4)在不同原料和温度下的相对丰度(Fmax/∑Fmax) | 按原料分组(x轴), 温度作为子分组(300/500/700), 4色堆叠; C1(多环芳烃类)随温度升高而增加, C4(蛋白质类)减少 |
| Fig. 2 | 柱形图(bar chart), 8子图 | (a-d) SDBP-FP: STHM/SHAN/SCHD/SHKT-FP; (e-h) DBP-FPbiochar | 误差棒±SE; 显著差异通过柱高差异呈现; N-rich原料普遍高于C-rich; 300°C时DBP-FPbiochar最高 |
| Fig. 3 | 柱形图, 2子图 | (a)微毒性(mg/L Zn(II)等价); (b)遗传毒性(RGA) | 污泥300°C微毒性最高(1.71 mg/L Zn(II)); 无遗传毒性阳性结果 |
| Fig. 4 | 双面板PCA biplot | (a) Loadings: 变量在主成分上的投影; (b) Scores: 样品在PC1-PC2空间的分布 | PC1解释"蛋白质类/腐殖质类"vs"芳香性"; PC2解释"分子量"; 700°C样品聚类于负PC1区域 |

### 表格
- Table 1: 元素组成( mean ± SE, n=3), 含字母显著性标记
- Table 2: 水提取化学和光学性质
- Table S2 (SI): SDBP-FP和DBP-FPbiochar具体数值
- Table S3 (SI): Pearson相关系数矩阵
- Table 3: 与先前研究文献的SDBP-FP对比

## 6. Result Phrasing

### 关键结论句式
- **温度效应(非一致性)**: "Increasing pyrolysis temperature caused consistently decreased BDOM reactivity toward haloketone formation but did not show consistent impacts on the other DBPs."
  - `source: {file: "li2022.md", page: 1, quote: "Increasing pyrolysis temperature caused consistently decreased BDOM reactivity toward haloketone formation"}`
- **原料效应(N-rich优势)**: "Among feedstocks, the N-rich sludge showed the highest specific haloacetonitrile formation potential of BDOM at any given pyrolysis temperature."
  - `source: {file: "li2022.md", page: 1, quote: "the N-rich sludge showed the highest specific haloacetonitrile formation potential of BDOM"}`
- **总体趋势**: "The DBP formation potential from biochar was consistently highest at 300 °C and was higher for N-rich than C-rich feedstocks."
  - `source: {file: "li2022.md", page: 1, quote: "The DBP formation potential from biochar was consistently highest at 300 °C"}`
- **毒性结论**: "the microtoxicity of DBP mixture was highest for the BDOM derived from sludge produced at 300 °C"
  - `source: {file: "li2022.md", page: 1, quote: "The microtoxicity of DBP mixture was highest for the BDOM derived from sludge produced at 300 °C"}`

### 差异表达与比较
- 用"significantly higher/lower than"描述组间差异(配合Tukey检验)
- 用"consistently"强调跨原料/跨温度的一致趋势
- 用"varied greatly among feedstocks"指出交互效应或不一致性
- PCA结果解读: "PC1 was associated with more protein-like... because... had relatively high positive loadings on PC1, while... were highly correlated and had negative loadings on PC1"

### 风险评估句式
- "Taking this into account, the microtoxicity of the DBPs produced from the chlorination of sludge-derived BDOM could not be neglected."
- "its potential risks should not be diminished or negligible from the perspective of water safety and human health."

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | SUVA254计算公式 | aligned | L/mg-C/m, 除以DOC浓度 | — |
| dom_optics_rules.yaml | FI计算(Ex370, Em470/520) | aligned | Cory et al. 2010标准 | — |
| dom_optics_rules.yaml | HIX计算(Ex254, Em面积比) | aligned | Ohno 2002标准 | — |
| dom_optics_rules.yaml | SR计算(S275-295/S350-400) | aligned | Helms et al. 2008标准 | — |
| dom_optics_rules.yaml | PARAFAC验证(split-half) | aligned | Stedmon and Bro 2008 | — |
| dom_optics_rules.yaml | PARAFAC组分命名惯例 | aligned | C1=多环芳烃类, C2=陆源腐殖质, C3=微生物腐殖质, C4=蛋白质类/色氨酸类 | — |
| fticr_rules.yaml | 本文未使用FT-ICR | N/A | 本研究仅使用EEM-PARAFAC和元素分析,未做分子式赋值 | — |
| statistical_decision_tree.yaml | One-way ANOVA + Tukey | aligned | 标准参数检验流程 | — |
| statistical_decision_tree.yaml | Kruskal-Wallis作为ANOVA替代 | aligned | 非正态/方差不齐时的标准替代 | — |
| statistical_decision_tree.yaml | PCA用于多变量关联 | aligned | 将BDOM特性与DBP生成/毒性联合分析 | 可作为"光学参数-DBP潜能关联"的标准分析模板 |
| plot_style.yaml | 误差棒类型 | divergent | 文中使用 mean ± SE (standard error), 非SD | **Proposal**: workflow中需明确区分SE和SD的使用场景; 本课题组DBP类实验统一使用SE |
| plot_style.yaml | 显著性标记 | aligned | 字母标记法(a/b/c) | — |
| plot_style.yaml | 配色 | 待确认 | 未明确是否使用4色浅色调色板 | 需后续批次交叉验证 |
| literature_method_bank.md | DBP氯化实验协议 | aligned | [Cl2]=(3×[DOC])+(7.6×[NH4+-N]), pH 8.0, 25°C, 24h | 可作为标准氯化实验条件收录; 但需注意不同文献中NH4+-N系数可能不同(如cai0000中NH3-N) |
| literature_method_bank.md | Microtox/SOS-umu毒性测试 | aligned | Zn(II)等价, RGA阈值1.5 | — |

### 本卡独有/值得收录的方法
1. **DBP-FPbiochar估算方法**: 将SDBP-FP(μg/mg-DOC) × WEOC(mg/g-biochar), 用于评估1g生物炭的DBP产率 — 提供了一种从"单位DOC"到"单位生物炭"的尺度转换方法
2. **PARAFAC组分-DBP前体关联**: 文中系统关联了C1/C3/C4与不同DBP类型的前体关系, 可作为EEM-PARAFAC快速预测DBP潜能的知识基础