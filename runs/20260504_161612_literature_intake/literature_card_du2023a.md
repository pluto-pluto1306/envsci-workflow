---
short_id: du2023a
batch: 1
citation: "Du P, Chen G, Zhang P, Yang B, Wang J (2023) Ecotoxicology and Environmental Safety 265, 115515. Photo-transformation of wastewater effluent organic matter reduces the formation potential and toxicity of chlorinated disinfection byproducts"
type: original
agents_invoked: []
extracted_at: 2026-05-04
---

# literature_card_du2023a — 阳光转化 × EfOM × 3 WWTP × sunlight

## 1. Research Question

### 核心问题
自然阳光照射如何改变废水出水有机质（EfOM）的光学特性、分子组成及其氯化生成DBP的潜能与毒性？

### 子问题
1. 阳光光解对EfOM光学参数（UV-vis、EEM-PARAFAC、SUVA254、E2/E3、SR、BIX、HIX、FI）的影响
2. 光解前后EfOM分子组成的变化（FT-ICR MS: CHO/CHON/CHOS/CHONS、生化分类、芳香性/不饱和度/氧化度）
3. 光解对EfOM氯化生成四类DBP（THMs、HANs、CHD、HKTs）的特异性生成潜能的影响
4. 光解后DBP混合物的微毒性和遗传毒性变化
5. EfOM光学/分子特性与DBP生成及毒性之间的关联（PCA + Pearson相关）

**Source:**
- `source: {file: "du2023a.md", page: 1, quote: "there remains a lack of comprehensive understanding regarding the sunlight-induced changes in the molecular-level composition, characteristics, and chlorine reactivity of EfOM"}`
- `source: {file: "du2023a.md", page: 2, quote: "the primary objective of this study was to investigate how natural sunlight affects the molecular characteristics and chlorine reactivity of EfOM"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 光学参数 | SUVA254, E2/E3, SR, BIX, HIX, FI | Aqualog; EEM经背景和内滤校正转Raman单位(R.U.) | `source: {file: "du2023a.md", page: 2, quote: "SUVA254... was determined by dividing the UV absorbance at 254 nm by the dissolved organic carbon (DOC) concentration"}` |
| EEM-PARAFAC | 4组分(C1-C4): 陆源腐殖质/蛋白质类(色氨酸)/微生物腐殖质/蛋白质类 | 与du2023b、li2022组分命名略有差异 | `source: {file: "du2023a.md", page: 3, quote: "C1 exhibited peaks at < 250(320)/410 nm and was assigned to a terrestrially derived humic-like substance"}` |
| FT-ICR MS分子参数 | MWw, DBEw, H/Cw, O/Cw, AImod,w, NOSCw | 9.4 T Apex-ultra, ESI-, S/N>4; 51化合物内标(<0.1 ppm) | `source: {file: "du2023a.md", page: 2, quote: "9.4 T Apex-ultra FT-ICR MS (Bruker Daltonics) with negative mode electrospray ionization"}` |
| FT-ICR MS分类 | CHO, CHON, CHOS, CHONS; 7类生化组分(lipid/protein/amino sugar/carbohydrate/condensed aromatic/lignin/tannin) | 边界定义与Wu et al. 2018基本一致, 略有修订 | `source: {file: "du2023a.md", page: 2, quote: "condensed aromatic-like compounds (0.5 ≤H/C < 1.25 and 0 ≤O/C < 0.25)"}` |
| 分子转化追踪 | precursor(光解前独有), resistant(共有), product(光解后独有) | 基于van Krevelen图和Venn图分析 | `source: {file: "du2023a.md", page: 4, quote: "Formulas that are present in both unirradiated and irradiated samples were denoted as resistants"}` |
| DBP生成潜能 | STHM-FP, SHAN-FP, SCHD-FP, SHKT-FP (μg/mgC) | 氯化条件: 3.0 mgC/L, pH 8.0, [Cl2]=(3.0×DOC)+(7.6×NH4+-N), 25°C, 24h | `source: {file: "du2023a.md", page: 3, quote: "NaOCl (mg L–1 as Cl2) = 3.0 × DOC (mgC L–1) + 7.6 × NH4+-N (mgN L–1)"}` |
| 毒性 | 微毒性(Microtox, mg/L Zn(II)等价), 遗传毒性(SOS/umu, RGA) | 浓缩12.5倍; RGA>1.5为阳性 | `source: {file: "du2023a.md", page: 3, quote: "Microtoxicity and genotoxicity of the DBP mixtures were measured from the chlorination of EfOMs with a dissolved organic carbon (DOC) level of 3.0 mg L–1 and an enrichment of 12.5 times"}` |

## 3. Experimental Design

### 阳光照射实验
- **样品来源**: 3个典型污水处理厂二级出水(WE1, WE2, WE3), 消毒前采集, 0.22 µm过滤除菌, 4°C保存
- **照射条件**: 2021年3月5日-4月3日, 自然阳光, 9:00-18:00照射, 其余时间暗处; 100 mL石英锥形瓶, 透气膜封口; 3重复
- **暗对照**: 同期全程暗处放置
- **气象数据**: 深圳气象局, 平均光强623.4 W/m², 平均气温24.4°C
- **DOC损失**: 光解后DOC降低21.4-29.5%(光矿化)

### 氯化实验
- 与li2022基本一致, 但氯化剂量公式中NH4+-N的系数为7.6(与li2022一致)

**Source:**
- `source: {file: "du2023a.md", page: 2, quote: "The samples were exposed to natural sunlight irradiation from March 5th to April 3rd, 2021"}`
- `source: {file: "du2023a.md", page: 2, quote: "the average light intensity during this period was 623.4 W m–2, and the average air temperature was 24.4 °C"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| One-way ANOVA + Tukey's post-hoc | 检验光解前后各参数差异 | SPSS 20.0, P<0.05 | `source: {file: "du2023a.md", page: 3, quote: "Differences in various parameters were analyzed using a one-way analysis of variance (ANOVA) and further subjected to Tukey's post-hoc test"}` |
| Kruskal-Wallis test | ANOVA假设不满足时的替代 | SPSS 20.0, P<0.05 | `source: {file: "du2023a.md", page: 3, quote: "The non-parametric Kruskal-Wallis test was employed as an alternative"}` |
| PCA | 关联EfOM特性与DBP生成及毒性 | PC1 47.9%, PC2 21.0%, 累计68.9% | `source: {file: "du2023a.md", page: 6, quote: "The first two components accounted for 68.9% of the total variation in all the parameters (PC1, 47.9%; PC2, 21.0%)"}` |
| Pearson correlation | 验证PCA中的变量关系 | r>0.5或r<-0.5, P<0.05视为显著 | `source: {file: "du2023a.md", page: 6, quote: "STHM-FP was negatively and significantly (r < –0.5; p < 0.05) correlated with E2/E3"}` |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 成对柱形图, 6子图(a-f) | 3个EfOM样品光解前后光学参数对比 | SUVA254下降, E2/E3和SR上升, HIX和BIX下降; *和**标记显著性(P<0.05, P<0.01) |
| Fig. 2 | EEM等高线+柱形图, 3子图 | (a) PARAFAC 4组分EEM等高线; (b) SFmax; (c)相对丰度 | C1-C3显著降解(85-94%), C4相对增加(抗性较强) |
| Fig. 3 | van Krevelen图, 9子图(a-i) | (a-c)光解前后分子分布; (d-f)resistant公式强度变化%; (g-i) DBE-O分布 | precursor聚集于低H/C低O/C区; product分布于高H/C高O/C区; DBE-O向低值转移(开环反应) |
| Fig. 4 | Venn图+饼图, 4子图 | (a) precursor/resistant/product数量; (b-d) 3样品中7类组分在3类分子中的比例 | 饼厚度与公式数量成比例; precursor中condensed aromatic比例最高(8-11.5%), product中tannin-like最高(16.8-28.7%) |
| Fig. 5 | 柱形图, 6子图(a-f) | (a-d) SDBP-FP; (e)微毒性; (f)遗传毒性 | STHM-FP和SHAN-FP下降; SHKT-FP上升; 微毒性显著下降; 无遗传毒性 |
| Fig. 6 | PCA双面板 | (a) Loadings; (b) Scores | 光解后样品PC1分数显著降低(低MW、低芳香性、低荧光) |

## 6. Result Phrasing

### 关键结论句式
- **总体效应**: "sunlight irradiation effectively breaks down the aromatic rings of EfOM components, resulting in the reductions of EfOM MW, aromaticity, humification extent, and fluorescent intensity."
  - `source: {file: "du2023a.md", page: 7, quote: "sunlight irradiation effectively breaks down the aromatic rings of EfOM components"}`
- **分子转化方向**: "a shift from condensed aromatic-like compounds to tannin-like components"
  - `source: {file: "du2023a.md", page: 5, quote: "A shift from condensed aromatic-like compounds to tannin-like components in the EfOM is likely to occur"}`
- **DBP响应差异**: "sunlight exposure reduces the specific formation potential of THMs and HANs, while increasing that of HKTs."
  - `source: {file: "du2023a.md", page: 7, quote: "sunlight exposure reduces the specific formation potential of THMs and HANs, while increasing that of HKTs"}`
- **风险评估**: "newly produced low-MW fluorescent constituents under sunlight exposure may pose less health risks upon chlorination than their precursors."
  - `source: {file: "du2023a.md", page: 6, quote: "newly produced low-MW fluorescent constituents under sunlight exposure may pose less health risks upon chlorination than their precursors"}`

### 机制推断表达
- 用"This can be attributed to...""This is supported by...""This is consistent with..."建立因果链
- 用"suggesting that...""indicating that...""implying that..."进行推断

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | 全套光学参数 | aligned | SUVA254, E2/E3, SR, BIX, HIX, FI计算公式均标准 | — |
| dom_optics_rules.yaml | BIX定义 | aligned | Wilson and Xenopoulos 2009, Ex310nm, Em380nm/Em420-435max | — |
| fticr_rules.yaml | 生化7类分类 | aligned | 与du2023b和cai0000基本一致, 边界相同 | — |
| fticr_rules.yaml | 分子转化分析框架 | aligned | precursor/resistant/product三分法 + van Krevelen + DBE-O | 可作为光解/氧化DOM分子转化的标准分析框架 |
| statistical_decision_tree.yaml | ANOVA+Tukey+Kruskal+PCA+Pearson | aligned | 与li2022一致, 但增加了Pearson相关 | — |
| plot_style.yaml | 显著性标记 | aligned | * (P<0.05) 和 ** (P<0.01) 用于图内标记 | — |
| plot_style.yaml | 误差棒 | divergent | SE | 同前 |
| literature_method_bank.md | 阳光照射实验设计 | 新增 | 自然阳光, 30天, 石英容器, 暗对照, 气象数据记录 | **Proposal**: 收录"自然阳光光解实验SOP"——包括光照时间、容器材质、暗对照、气象记录要求 |
| literature_method_bank.md | 毒性测试浓缩倍数 | divergent | du2023a用12.5倍浓缩, cai0000用11倍 | 需统一或记录不同浓缩倍数的适用条件 |

### 本卡独有/值得收录的方法
1. **光解DOM分子转化三分法**: precursor/resistant/product分类结合van Krevelen图和DBE-O分布, 系统揭示光解从"芳香/低氧"向"饱和/高氧"转化的分子机制
2. **组分-光活性关联**: 通过比较7类生化组分在precursor/resistant/product中的比例变化, 识别condensed aromatic为光解关键驱动组分, tannin-like为主要产物
3. **毒性-分子组成关联**: SHAN-FP与微毒性显著相关(r=0.58), 且HANs贡献45-83%的总毒性, 建立了"分子组成→DBP类型→毒性"的因果链