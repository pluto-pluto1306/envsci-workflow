---
short_id: du2023b
batch: 1
citation: "Du P, Liu W, Zhang Q, Zhang P, He C, Shi Q, Huang C-H, Wang J (2023) Water Research 232, 119676. Transformation of dissolved organic matter during UV/peracetic acid treatment"
type: original
agents_invoked: []
extracted_at: 2026-05-04
---

# literature_card_du2023b — UV/PAA AOP × SAHA × FT-ICR机理

## 1. Research Question

### 核心问题
UV/过氧乙酸（UV/PAA）高级氧化过程中，溶解有机质（DOM）的特性和分子组成如何变化？不同活性物种（·OH vs CH3C(O)O·/CH3C(O)OO·）对DOM转化的选择性和反应机制有何差异？

### 子问题
1. UV/PAA处理对DOM整体特性（芳香性、表观分子量、荧光丰度）的影响
2. ·OH和乙酰基(过)氧自由基在DOM转化中的不同作用（通过TBA淬灭和UV/H2O2对比）
3. DOM分子层面的转化：消失/新生/共有分子公式及其van Krevelen分布
4. 两种自由基介导的氧化途径差异：氧加成(+O) vs 脱羧(-CO2)

**Source:**
- `source: {file: "du2023b.md", page: 1, quote: "the corresponding transformation of ubiquitous dissolved organic matter (DOM) under this AOP remains unknown"}`
- `source: {file: "du2023b.md", page: 2, quote: "the detailed transformation of DOM under UV/PAA, as well as the selectivity of involved reactive radicals and mechanisms of reactivity with DOM moieties, remain unclear"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| DOC去除率 | DOC浓度变化 | TOC-L CSH/CSN; UV/PAA 17.5%, UV/H2O2 12.4%, UV/PAA+TBA 8.7% | `source: {file: "du2023b.md", page: 4, quote: "a DOC removal of 17.5% in UV/PAA treatment was observed"}` |
| 光学参数 | SUVA254, SR, E2:E3, BIX, HIX, FI | Aqualog; EEM经背景和内滤校正转Raman单位(R.U.) | `source: {file: "du2023b.md", page: 3, quote: "The specific ultraviolet absorbance at 254 nm (SUVA254) indicates the DOM aromaticity"}` |
| EEM-PARAFAC | 2组分: C1(陆源腐殖质类, Ex/Em<260/440nm), C2(沉积物/土壤富里酸类, Ex/Em<260/530nm) | 与du2023a/li2022的4组分模型不同, 仅识别2组分 | `source: {file: "du2023b.md", page: 4, quote: "C1 (Ex/Em maxima < 260/440 nm) is traditionally considered a terrestrial humic-like component"}` |
| FT-ICR MS分子参数 | MWw, H/Cw, O/Cw, DBEw, AImod,w, NOSCw; CHO/CHON/CHOS/CHONS | 9.4 T Apex-ultra, ESI-; SPE-DOM回收率45.5-63.6% | `source: {file: "du2023b.md", page: 3, quote: "a 9.4 T Apex-ultra FT-ICR MS (Bruker Daltonics)"}` |
| 分子转化追踪 | abated(处理前独有), formed(处理后独有), common(共有) | van Krevelen图; 强度变化百分比 | `source: {file: "du2023b.md", page: 5, quote: "Formulas that are present in both untreated and treated samples are denoted as common"}` |
| 反应路径鉴定 | 氧加成(+1O/+2O/+3O)和脱羧(-CO2)产物; +O-2H产物 | 基于precursor-product质量差匹配 | `source: {file: "du2023b.md", page: 6, quote: "two typical oxidation pathways were tested: oxygen addition (+1O/2O/3O) and decarboxylation (−CO2)"}` |

## 3. Experimental Design

### 处理体系设计
- **模型DOM**: 上海阿拉丁腐殖酸(SAHA), 10 mg-C/L, pH 7.1, 10 mM磷酸盐缓冲
- **处理组**: 
  - PAA alone (0.15-0.60 mmol-PAA/mmol-DOC)
  - UV alone (254 nm低压汞灯, 6W)
  - UV/PAA (联合处理, 3h, >89% PAA降解)
  - UV/PAA+TBA (10倍PAA浓度的TBA, ·OH淬灭)
  - UV/H2O2 (H2O2剂量为PAA的一半)
- **光化学参数**: UV强度6.78 mW/cm²(铁草酸钾法), 溶液中4.13 mW/cm², 有效光程4.40 cm
- **采样**: 3h后收集, 过量亚硫酸钠(10倍氧化剂浓度)淬灭

### FT-ICR MS样品制备
- SPE: Varian Bond Elute PPL, 0.6 mL甲醇复溶
- 分析: m/z 200-850, 自动化分子式赋值

**Source:**
- `source: {file: "du2023b.md", page: 3, quote: "The UV irradiation experiments were conducted within a 150-mL cylindrical quartz reactor... equipped with a 6-W low-pressure UV lamp (254 nm, G6T5 Hg lamp, Philips TUV6W)"}`
- `source: {file: "du2023b.md", page: 3, quote: "TBA is a well-known ·OH scavenger (kTBA,·OH = 6 × 108 M−1 s−1)"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| 描述性比较 | 各处理组间DOM参数和分子组成的差异 | 主要基于平均值比较, 无正式显著性检验 | — |
| Venn分析 | 比较不同处理间abated/formed公式的重叠 | 比例计算: 共享/独有公式百分比 | `source: {file: "du2023b.md", page: 5, quote: "UV/PAA+TBA and UV/H2O2 treatments shared more than 87.1% of abated formulas"}` |
| 反应路径匹配 | 基于质量差识别氧化产物 | +15.9949 Da (+1O), +31.9898 Da (+2O), +47.9847 Da (+3O), −43.9898 Da (−CO2) | `source: {file: "du2023b.md", page: 6, quote: "C7H6O3 is a verified formula... while C6H6O will be denoted as a −CO2 product"}` |

### 统计特点
- 本文以**机理揭示**为导向, 未使用ANOVA等传统统计检验
- 主要依赖: (1) 处理间参数变化的定性比较; (2) 分子公式集合的Venn比较; (3) 产物-前体质量差匹配

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 折线图/散点图, 6子图(a-f) | 随PAA剂量增加的SAHA整体参数变化 | SUVA254/SR/E2:E3/BIX/HIX/FI; UV/PAA变化最大; UV alone和PAA alone变化很小 |
| Fig. 2 | 折线图/柱形图, 4子图(a-d) | 荧光组分C1和C2在不同处理下的降解 | UV/H2O2对C1/C2去除最强(65.8%/79.8%); UV/PAA+TBA选择性去除C2 |
| Fig. 3 | van Krevelen图, 3子图(a-c) | UV/PAA处理前后的分子分布 | (a) abated(blue, n=707) vs formed(red, n=1053); (b) common中强度下降的; (c) common中强度上升的 |
| Fig. 4 | Venn图+van Krevelen图, 4子图(a-d) | UV/PAA+TBA vs UV/H2O2的分子差异 | (a-b) abated/formed的Venn; (c-d) 独有abated/formed的van Krevelen分布; ·OH和CH3C(O)O·/CH3C(O)OO·共享87.1% abated但仅49.8% formed |
| Fig. 5 | van Krevelen图, 3子图(a-c) | 不同处理下的脱羧产物(blue)和氧加成产物(red) | UV/PAA+TBA中−CO2产物占36.5%, UV/H2O2中<16%; ·OH以氧加成为主 |
| Fig. 6 | 反应机理示意图 | 芳香底物(S)与·OH和CH3C(O)O·/CH3C(O)OO·的反应路径 | ·OH: 自由基加成→羟基化产物; CH3C(O)O·: 电子转移→自由基阳离子→氧加成或脱羧 |

## 6. Result Phrasing

### 关键结论句式
- **整体效应**: "UV/PAA treatment dramatically decreased aromaticity, apparent molecular weight, and fluorescent abundance of DOM with the production of more oxidized and saturated compounds."
  - `source: {file: "du2023b.md", page: 1, quote: "UV/PAA treatment dramatically decreased aromaticity, apparent molecular weight, and fluorescent abundance of DOM"}`
- **自由基差异**: "·OH reacts with DOM components and mainly yields oxygenation products via a radical addition pathway. Comparatively, the electron transfer route is more likely to occur in CH3C(O)O·/CH3C(O)OO·-induced DOM transformation."
  - `source: {file: "du2023b.md", page: 1, quote: "·OH reacts with DOM components and mainly yields oxygenation products via a radical addition pathway"}`
- **机制区分**: "decarboxylation was more common in CH3C(O)O·/CH3C(O)OO·-dominated treatment."
  - `source: {file: "du2023b.md", page: 6, quote: "decarboxylation was more common in CH3C(O)O·/CH3C(O)OO·-dominated treatment"}`
- **区分性结论**: "CH3C(O)O·/CH3C(O)OO·-based AOPs and ·OH-based AOPs can be well distinguished by identifying the decarboxylation products from aromatic carboxylic acids."
  - `source: {file: "du2023b.md", page: 7, quote: "CH3C(O)O·/CH3C(O)OO·-based AOPs and ·OH-based AOPs can be well distinguished by identifying the decarboxylation products"}`

### 机制推断表达
- 使用"can be attributed to""is supported by""explains why"建立因果
- 使用"suggesting that""indicating that""which implies that"进行推断

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | 光学参数计算 | aligned | SUVA254, SR, E2:E3, BIX, HIX, FI均标准 | — |
| fticr_rules.yaml | 分子式赋值参数 | aligned | H/C<2.5, O/C<1.2, m/z 200-850 | — |
| fticr_rules.yaml | 氧化产物识别方法 | 新增 | 基于精确质量差匹配: +15.9949(+1O), −43.9898(−CO2)等 | **Proposal**: 在fticr_rules.yaml中新增"氧化转化产物识别"模块, 收录常见质量差及其对应反应类型 |
| fticr_rules.yaml | 生化分类 | aligned | 7类, 边界与du2023a一致 | — |
| statistical_decision_tree.yaml | 无传统统计检验 | divergent | 本文未使用ANOVA/PCA等, 以集合比较(Venn)和质量差匹配为主 | **Proposal**: 统计决策树中应增加"机理驱动型FT-ICR研究"分支——当目标是揭示反应路径而非组间差异时, Venn分析+质量差匹配可替代传统统计 |
| plot_style.yaml | 配色/误差棒 | 不适用 | 本文以机理图和van Krevelen图为主, 无传统柱形图误差棒 | — |
| literature_method_bank.md | UV/PAA实验设计 | 新增 | TBA淬灭法区分·OH和CH3C(O)O·/CH3C(O)OO·; 剂量依赖性实验(0.15-0.60 mmol/mmol-DOC) | **Proposal**: 收录"AOP自由基贡献区分SOP"——TBA淬灭、醇类淬灭等探针策略 |
| literature_method_bank.md | PAA剂量计算 | 新增 | 以mmol-PAA/mmol-DOC为标准化剂量单位 | 可作为AOP标准化剂量计算的参考 |

### 本卡独有/值得收录的方法
1. **自由基特异性DOM转化区分框架**: 通过TBA淬灭+UV/H2O2对比, 系统区分·OH(自由基加成→氧加成)和CH3C(O)O·(电子转移→氧加成+脱羧)的DOM转化机制
2. **FT-ICR质量差反应路径匹配**: 将+O/−CO2/+O-2H等质量差与具体反应路径关联, 从分子层面验证氧化机制
3. **"电子转移vs自由基加成"判别标准**: 脱羧产物比例可作为区分电子转移型AOP(SO4·−, CH3C(O)O·)和自由基加成型AOP(·OH, O3)的分子标志物