---
short_id: yin2024
batch: 2
citation: "Yin G, Guan P, Wang Y-H, Zhang P, Qu B, Xu S, Zhang G, He C, Shi Q, Wang J (2024) Environ. Sci. Technol. 58, 13772-13782. Temporal Variations in Fire Impacts on Characteristics and Composition of Soil-Derived Dissolved Organic Matter at Qipan Mountain, China"
type: original
extracted_at: 2026-05-04
---

# literature_card_yin2024 — 火后时序(3-36月) × 烧/未烧配对 × DOM 时间动态

## 1. Research Question

### 核心问题
森林火灾后土壤DOM的数量和质量如何随时间变化（3-36个月）？火烧效应与季节变化如何区分？哪些DOM组分是火灾影响的最敏感指标？

### 研究假设
1. 火后DOM含量的时间变化与SOM含量一致（因土壤侵蚀共同作用）
2. 火后DOM特性随时间逐渐恢复到未烧水平

**Source:**
- `source: {file: "yin2024.md", page: 1, quote: "few studies have quantified the temporal changes in soil DOM quantity and quality after fire"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| SOC/DOM定量 | SOC, DOC, DON, DTN, NH4+-N, NO3--N, DOC/SOC | 元素分析+TOC-L | `source: {file: "yin2024.md", page: 2, quote: "SOC contents were determined using an elemental analyzer (Vario MACRO Cube)"}` |
| CDOM/FDOM | a350(CDOM), ΣFmax(FDOM), FmaxC1-C4; SUVA254, E2/E3, BIX, FI, HIX | Aqualog + PARAFAC 4C: C1陆源腐殖质I/C2微生物腐殖质/C3陆源腐殖质II/C4色氨酸蛋白类 | `source: {file: "yin2024.md", page: 2, quote: "PARAFAC identified four fluorescent components"}` |
| 1H NMR | VA(0.6-1.85), CRAM-like(1.85-3.2), carb(3.2-4.4), arom(6.5-8.3 ppm) | Bruker 500M | `source: {file: "yin2024.md", page: 3, quote: "Relative abundances of four 1H NMR components... were quantified"}` |
| XPS | C-C/C=C(~284.7), C-O(~286.2), C=O(~288.1 eV) | PHI 5000 Versaprobe III | `source: {file: "yin2024.md", page: 3, quote: "XPS was performed on a spectrometer (PHI 5000 Versaprobe III)"}` |
| Orbitrap MS | MWwa, H/Cwa, O/Cwa, N/Cwa, DBEwa, AImodwa, NOSCwa, %MLBL; 5+1生化组分: DBC, DBN(AImod>0.67,N>0), Pol, Uns, Ali, Pep | Thermo Orbitrap Fusion; SPE-PPL | `source: {file: "yin2024.md", page: 3, quote: "Dissolved black nitrogen (DBN; AImod > 0.67 and N > 0), a subgroup of DBC, was also categorized"}` |

## 3. Experimental Design

### 配对采样设计
- **地点**: 棋盘山(Qipan Mountain, 沈阳), 2019年4月17日火灾(约12km²)
- **配对**: 4个烧后点位(B1-B4) + 4个相邻未烧点位(U1-U4); 地形/植被/可达性匹配
- **采样时间**: 火后3/6/12/24/36个月(M3/M6/M12/M24/M36), 共40个复合土样
- **采样方法**: A层矿质土壤(0-3cm), 五点采样法, 去除O层/灰层
- **累积降水**: M3: 307mm, M6: 727mm, M12: 878mm, M24: 1754mm, M36: 2643mm

### 关键设计: effect size
- **效应量**: Xburned/Xunburned − 100%(即%变化)
- 正值=烧后高于未烧; 负值=烧后低于未烧
- 通过配对比较消除季节变化干扰

**Source:**
- `source: {file: "yin2024.md", page: 2, quote: "we adopted a multitime paired sampling strategy (3, 6, 12, 24, and 36 months after fire)"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| Paired t-test / Wilcoxon signed-rank | 检验各时间点烧/未烧配对间DOM参数差异 | SPSS 25.0; 假设不满足时用Wilcoxon | `source: {file: "yin2024.md", page: 3, quote: "Paired t-tests or Wilcoxon signed-rank tests (when assumptions of the paired t-test were not satisfied) were used"}` |
| PCA | DOM参数与环境因子的关系 | — | `source: {file: "yin2024.md", page: 3, quote: "Principal component analysis was performed to examine the relationships between the DOM and environmental parameters"}` |
| Bray-Curtis相似度 | 不同时间点间DOM分子组成的差异 | R vegan包 | `source: {file: "yin2024.md", page: 3, quote: "The Bray−Curtis similarity analysis was conducted using the R-package vegan"}` |
| Effect size计算 | %change = Xburned/Xunburned − 100% | — | `source: {file: "yin2024.md", page: 3, quote: "The percent change was calculated as Xburned/Xunburned −100%"}` |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 时间序列, 6子图 | SOC/DOC含量及DOC/SOC随时间变化(烧/未烧配对) | 折线+误差; asterisk标记显著性; effect size子图(f)显示下降趋势 |
| Fig. 2 | 多面板(a-f) | CDOM/FDOM/荧光组分含量及effect size时序 | ΣFmax在M3时烧后+150%(C2); 所有effect size从M3递减 |
| Fig. 3 | 时间序列+effect size, 10子图 | 光学指数(SUVA254/E2E3/BIX/FI/HIX) 时序 | SUVA254的effect size从M3增至M12; E2/E3在M24-M36显著下降 |
| Fig. 4 | 堆叠+时序 | 1H NMR和XPS组分相对丰度时序 | M3→M6: CRAM-like从16%降至11%, C=O从18%降至5% |
| Fig. 5 | van Krevelen+堆叠, 5子图 | Orbitrap MS分子分布: 独特公式(a)/元素组(b)/生化组(c)/DBC(d)/DBN(e) | DBC从M3(8%)增至M6(12%); O-poor DBC差异>O-rich DBC |
| Fig. S5 | PCA | bulk+光学参数PCA scores时序 | 烧/未烧PC得分差异从M3→M36递减 |

## 6. Result Phrasing

### 关键结论句式
- **短增长减模式**: "burned sites showed higher contents of bulk DOM and most DOM components 3 months after the fire but lower contents of them 6−36 months after the fire"
  - `source: {file: "yin2024.md", page: 1, quote: "burned sites showed higher contents of bulk DOM and most DOM components 3 months after the fire but lower contents of them 6−36 months after the fire"}`
- **致密芳香物持续升高**: "the burned sites had consistently higher abundances of oxygen-poor dissolved black nitrogen and fluorescent DOM 3−36 months after the fire"
  - `source: {file: "yin2024.md", page: 1, quote: "the burned sites had consistently higher abundances of oxygen-poor dissolved black nitrogen and fluorescent DOM 3−36 months after the fire"}`
- **CRAM-like/不饱和化合物快速损失**: "carboxyl-rich alicyclic molecule-like and highly unsaturated compounds had greater losses than condensed aromatics"
  - `source: {file: "yin2024.md", page: 1, quote: "carboxyl-rich alicyclic molecule-like and highly unsaturated compounds had greater losses than condensed aromatics"}`
- **SOM与DOM去耦合**: "DOM, the most reactive and mobile fraction in SOM, had a different response to the fire from that of SOM"
  - `source: {file: "yin2024.md", page: 7, quote: "DOM, the most reactive and mobile fraction in SOM, had a different response to the fire from that of SOM"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | EEM-PARAFAC + 全光学指数 | aligned | C1-C4命名/SUVA254/BIX/FI/HIX/E2E3与先前文献一致 | — |
| fticr_rules.yaml | Orbitrap MS 5类分类 | divergent | 使用Orbitrap MS(非FT-ICR MS); 但分类框架与FT-ICR一致 | — |
| fticr_rules.yaml | DBN (dissolved black nitrogen) | **新增** | 课题组首次系统研究DBN; AImod>0.67+N>0的新亚组 | **Proposal**: 在fticr_rules.yaml中增加DBN定义——稠环芳烃且含氮的分子式子集, 作为火源特征指标 |
| statistical_decision_tree.yaml | Paired t-test + Wilcoxon | aligned | 配对设计的标准检验 | — |
| statistical_decision_tree.yaml | Effect size (%change) | **新增** | 配对设计中的"效应量"计算方法 | **Proposal**: 收录effect size(Xburned/Xunburned−100%)为标准配对效应量, 适用于野火/处理vs对照设计 |
| statistical_decision_tree.yaml | Bray-Curtis相似度 | **新增** | 用于量化分子组成的时间变化幅度 | 可作为时间序列分析的标准工具 |
| literature_method_bank.md | 配对采样消除季节干扰 | **新增** | 多时间点配对(burned-unburned)设计 | **Proposal**: 收录"火后时序配对采样SOP"——4配对点+5时间点+五点采样法+去除O/灰层 |
| literature_method_bank.md | 综合分析管线(NMR+XPS+Orbitrap MS) | **新增** | 多技术互补: NMR提供结构/XPS提供元素态/Orbitrap MS提供分子式 | — |
