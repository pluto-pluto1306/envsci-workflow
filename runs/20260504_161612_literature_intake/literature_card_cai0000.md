---
short_id: cai0000
batch: 1
citation: "Cai W, Du Z-L, Zhang A-P, He C, Shi Q, Tian L-Q, Zhang P, Li L-P, Wang J-J (2020) Water Research 185, 116260. Long-term biochar addition alters the characteristics but not the chlorine reactivity of soil-derived dissolved organic matter"
type: original
agents_invoked: []
extracted_at: 2026-05-04
---

# literature_card_cai0000 — 长期生物炭田间试验 × 2站点 × FT-ICR

## 1. Research Question

### 核心问题
长期（5年和11年）田间生物炭添加是否会改变土壤DOM的特性和氯反应性（DBP生成潜能及毒性）？

### 子问题
1. 长期生物炭添加对土壤水提取DOM（WEOM）数量（DOC、TDN、DON）和质量（光学特性、分子组成）的影响
2. 生物炭老化时间（5年 vs 11年）对DOM芳香性和溶解黑碳（DBC）含量的影响是否呈线性累积剂量响应
3. 长期生物炭添加是否增加土壤DOM作为陆地DBP前体的反应活性及DBP混合物的毒性

### 研究假设
1. 长期添加芳香性富集的生物炭会增加土壤DOM中的芳香性组分（如DBC）
2. 更高芳香性的DOM会增加DBP（THMs、HANs）的生成潜能和毒性

**Source:**
- `source: {file: "cai0000.md", page: 2, quote: "how long-term biochar addition alters the characteristics and chlorine reactivity of soil-derived dissolved organic matter"}`
- `source: {file: "cai0000.md", page: 3, quote: "We hypothesized that 1) the long-term addition of aromatic-rich biochar would increase the aromatic DOM composition, such as DBC"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 水提取基本性质 | pH, EC, DOC, TDN, NH4+-N, NOx--N, DON | 土水比1:5, 0.45 µm PES过滤 | `source: {file: "cai0000.md", page: 3, quote: "The water-soluble organic matter in the soils... was extracted with Milli-Q water at a soil-to-water ratio of 1:5"}` |
| 光学参数 | SUVA254, E2/E3, FI, HIX, β/α (freshness index) | Aqualog; EEM经背景和内滤校正转Raman单位(R.U.) | `source: {file: "cai0000.md", page: 3, quote: "The specific ultraviolet absorbance at 254 nm (SUVA254 in L/mg-C/m)"}` |
| FT-ICR MS分子参数 | 平均分子量、平均分子式、H/C、O/C、DBE、AImod、%MLBL | 9.4 T Apex-ultra, ESI-, m/z 200-850; 51化合物内标(<0.1 ppm); S/N≥4 | `source: {file: "cai0000.md", page: 3, quote: "solid-phase extraction (SPE) was performed with Varian Bond Elute PPL cartridges, which recovered 54–59% of the DOC"}` |
| FT-ICR MS分类 | CHO, CHON, CHOS, CHONS; 7类生化组分(lipid/protein/amino sugar/carbohydrate/DBC-like/lignin-like/tannin-like) | DBC-like定义为AImod≥0.67且C≥15(改进自Dittmar and Koch 2006) | `source: {file: "cai0000.md", page: 3, quote: "DBC-like (AImod ≥0.67 and C ≥15)... because the condensed aromatics characterized by 0 ≤O/C ≤0.25 and 0.5 ≤H/C ≤1.25 contained considerable amounts of nonaromatics"}` |
| DBP生成潜能 | STHM-FP, SHAN-FP, SCHD-FP, SHKT-FP (μg/mg-DOC) | 氯化条件: 3 mg-DOC/L, pH 8.0, [Cl2]=(3×[DOC])+(7.6×[NH3–N]), 25°C, 24h | `source: {file: "cai0000.md", page: 4, quote: "[Cl2] = (3 × [DOC]) + (7.6 × [NH3–N]) (Wang et al., 2015a)"}` |
| 毒性 | 微毒性(Microtox, Zn(II)等价), 遗传毒性(SOS/umu, RGA) | 浓缩11倍后测试; RGA>1.5为阳性 | `source: {file: "cai0000.md", page: 4, quote: "The microtoxicity and genotoxicity levels of the DBP mixtures were evaluated by Microtox® tests and SOS/umu bioassays"}` |

## 3. Experimental Design

### 田间试验设计
- **S-Ningxia站点**: 5年生物炭添加(始于2013), 4处理(C0:0, C1:4.5, C2:9.0, C3:13.5 t/ha/yr), 3重复, 30m×20m小区, 塑料薄膜隔离至130cm深
- **S-Shandong站点**: 11年生物炭添加(始于2007), 3处理(C0:0, C1:4.5, C2:9.0 t/ha/yr), 3重复, 6m×6m小区, 随机区组设计
- **生物炭类型**: 玉米芯, 开放混凝土池360°C热解24h, 密度0.297 g/cm³
- **土壤采样**: 2018年8月(Ningxia)和9月(Shandong), 0-10cm表土, 2钻混合, 冻干, 过2mm筛

### DOM提取与SPE
- 土水比1:5, 振荡200 rpm, 2h, 室温; 0.45 µm PES过滤
- SPE: Varian Bond Elute PPL, DOC回收率54-59%

### 氯化实验
- 与li2022基本一致, 但NH3-N(而非NH4+-N)用于剂量计算

**Source:**
- `source: {file: "cai0000.md", page: 3, quote: "The first site (38 °07′ N, 106 °11′ E) is located in Yesheng Town in Ningxia, China"}`
- `source: {file: "cai0000.md", page: 4, quote: "All plots were separated with plastic film up to 130 cm deep to prevent water interchange between adjacent plots"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| One-way ANOVA + Tukey's post hoc | 检验站点间和处理间差异 | SPSS 20.0, P<0.05 | `source: {file: "cai0000.md", page: 4, quote: "One-way analysis of variance (ANOVA) and Tukey's post hoc test were performed"}` |
| Kruskal-Wallis test | ANOVA假设不满足时的替代 | SPSS 20.0, P<0.05 | `source: {file: "cai0000.md", page: 4, quote: "the non-parametric Kruskal-Wallis test instead"}` |

### 统计呈现方式
- mean ± standard error (SE)
- 表格内字母标记显著性组(a/b)

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 累积频率曲线 | 不同AImod值的DOM分子公式累积频率分布 | 双面板或叠加曲线; S-Shandong高AImod分子比例显著高于S-Ningxia; 生物炭添加后DBC-like增加 |
| Fig. 2 | 柱形图/堆叠图, 2子图 | (a) S-Ningxia和(b) S-Shandong的7类生化组分相对丰度 | DBC-like在S-Shandong C2达20.5% (vs C0 13.2%); 微生物类(protein/amino sugar)减少 |
| Fig. 3 | 柱形图, 8子图(a-h) | 两个站点各4类SDBP-FP随生物炭剂量的变化 | 误差棒±SE; 大多数变化在±10%以内, 无统计学显著性 |
| Fig. S3 (SI) | 柱形图 | 微毒性和遗传毒性(11倍浓缩后) | 站点间和处理间均无显著差异; 无基因毒性阳性 |

### 表格
- Table 1: 水提取基本性质(2站点×多处理, mean±SE, n=3, 字母标记)
- Table 2: FT-ICR MS分子表征(平均分子量/公式/元素比/DBE/AImod/分类百分比)

## 6. Result Phrasing

### 关键结论句式
- **否定假设1(非线性响应)**: "the aromatic and condensed DOM components, such as DBC, were not linearly correlated with the cumulative biochar dose but appeared to be linked to the treatment duration."
  - `source: {file: "cai0000.md", page: 6, quote: "the aromatic and condensed DOM components, such as DBC, were not linearly correlated with the cumulative biochar dose"}`
- **时间效应大于剂量效应**: "treatment time (5 vs. 11 years) seems to exert a greater impact on the response of the DOM aromaticity."
  - `source: {file: "cai0000.md", page: 6, quote: "treatment time (5 vs. 11 years) seems to exert a greater impact on the response of the DOM aromaticity"}`
- **否定假设2(DBP不增加)**: "biochar addition neither increased the reactivity of DOM in forming trihalomethanes, haloacetonitriles, chloral hydrates, or haloketones nor significantly increased the microtoxicity or genotoxicity"
  - `source: {file: "cai0000.md", page: 5, quote: "biochar addition neither increased the reactivity of DOM in forming trihalomethanes, haloacetonitriles, chloral hydrates, or haloketones"}`
- **机制解释**: "This clearly explains why the nitrogenous DBP precursor in soil was increased by wildfires but not by long-term biochar addition"
  - `source: {file: "cai0000.md", page: 8, quote: "the nitrogenous DBP precursor in soil was increased by wildfires but not by long-term biochar addition"}`

### 否定性结果的表达方式
- 使用"did not significantly alter/change/increase"表达无显著效应
- 使用"slight decrease trends""within ±10%""none of the intertreatment differences... were statistically significant"来弱化无意义的变化
- 用"contradicts our first/second hypothesis"明确否定原假设

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | SUVA254, FI, HIX, E2/E3, β/α | aligned | 计算公式与标准文献一致 | — |
| fticr_rules.yaml | AImod计算(Koch & Dittmar) | aligned | 用于芳香性分类 | — |
| fticr_rules.yaml | DBC-like分类标准 | **divergent** | 本文将DBC-like定义为AImod≥0.67且C≥15, 而非传统的0≤O/C≤0.25且0.5≤H/C≤1.25 | **Proposal**: 更新fticr_rules.yaml, 收录两种DBC-like定义——传统van Krevelen区域法 vs AImod+C数联合法; 后者更准确排除非芳香化合物 |
| fticr_rules.yaml | 生化7类分类边界 | aligned | lipid/protein/amino sugar/carbohydrate/condensed aromatic/lignin/tannin, 边界与Wu et al. 2018基本一致 | 但DBC-like定义有修改, 需同步更新分类树 |
| fticr_rules.yaml | SPE-DOM回收率 | aligned | 54-59% DOC回收率, PPL柱 | — |
| statistical_decision_tree.yaml | ANOVA+Tukey/Kruskal-Wallis | aligned | 与li2022一致 | — |
| plot_style.yaml | 误差棒 | divergent | mean ± SE | 同li2022, 需确认课题组SE/SD使用规范 |
| bpca_black_carbon_rules.yaml | DBC与生物炭老化 | divergent | 5年不增加DBC, 11年显著增加; 非线性累积 | **Proposal**: 黑碳规则中应增加"生物炭老化时间阈值"概念——短期(≤5年)vs长期(≥10年)DBC释放动力学差异 |
| literature_method_bank.md | 田间长期试验设计 | 新增 | 双站点(不同气候/土壤)+多剂量+重复区块 | 可作为田间生物炭试验的标准设计模板收录 |
| literature_method_bank.md | 氯化剂量公式差异 | divergent | li2022用NH4+-N, cai0000用NH3-N | **Proposal**: 需统一氯化剂量公式中的氮形态; 建议workflow中同时记录两种公式并标注适用条件 |

### 本卡独有/值得收录的方法
1. **双站点长期田间试验对比设计**: 通过5年(Ningxia, 半干旱)和11年(Shandong, 湿润)的对比, 揭示气候-土壤-时间交互效应对DOM响应的调控作用
2. **DBC-like分类的改进**: 用AImod≥0.67 + C≥15替代纯van Krevelen区域法, 减少非芳香化合物的误判
3. **"老化阈值"概念**: 长期生物炭添加的DOM响应不能从短期实验外推, 存在时间阈值效应