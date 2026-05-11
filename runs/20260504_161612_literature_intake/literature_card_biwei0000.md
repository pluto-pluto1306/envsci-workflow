---
short_id: biwei0000
batch: 2
citation: "Yang Biwei (2023) PhD thesis, Hong Kong Baptist University / Southern University of Science and Technology. Environmental Impacts of Pyrogenic Soil-derived Dissolved Organic Matter on Sulfamethoxazole Degradation. 228 pp."
type: original
treat_as_thesis: true
incomplete: true
extracted_at: 2026-05-04
---

# literature_card_biwei0000 — 博士论文 × 热解土壤DOM × SMX三大降解途径

**⚠ incomplete: true** — 提取聚焦主实验章节(Abstract + Ch1末段 + Ch3/4/5方法)。与yang2023(WR 2023)内容可能部分重叠(Ch3与MnO2-SMX部分)。

## 1. Research Question

### 核心问题
热解土壤衍生DOM如何影响磺胺甲恶唑(SMX)的三大环境降解途径：MnO2氧化降解(Ch3)、光降解(Ch4)、微生物降解(Ch5)？DOM特性和组成如何调控这些影响？

### 子问题
1. MnO2介导SMX氧化: DOM浓度和pH如何产生"先抑制后促进"的双重效应? 提出了哪两个新指标(临界竞争浓度、临界平衡浓度)?
2. 光降解: 光屏蔽/光敏化/反向还原三种效应各自的贡献比例? 哪种PPRI(3DOM*/1O2/·OH)主导促进效应?
3. 微生物降解: 不同DOM类型如何改变微生物群落结构和氮代谢路径? 抗生素抗性基因(sul1/sul2)如何响应?

### 章节结构
- Ch2: 方法论(DOM制备/表征/PPRI定量)
- Ch3: DOM对MnO2氧化SMX的影响
- Ch4: DOM对SMX光降解的影响
- Ch5: DOM对SMX微生物降解的影响

**Source:**
- `source: {file: "biwei0000.md", page: 3, quote: "this study investigated the impacts of pyrogenic soil-derived DOM on the three main degradation pathways of SMX"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| DOM表征 | DOC, TDN, SUVA254, EEM-PARAFAC, 13C NMR, FT-ICR MS (MW, H/C, O/C, DBE, AImod, NOSC) | Ch2方法 | `source: {file: "biwei0000.md", page: 8, quote: "Characterization of pyrogenic soil-derived DOM"}` |
| MnO2氧化(Ch3) | SMX降解速率kobs, 降解效率; MnO2表征(BET, XRD, SEM); DOM的EAC/EDC(电化学) | pH 4.0-8.0, 0-20 mg-C/L DOM | `source: {file: "biwei0000.md", page: 4, quote: "the SMX degradation rate was initially inhibited and then promoted with the increase of DOM concentrations"}` |
| 光降解(Ch4) | kobs, 光屏蔽因子(Sλ), PPRIs([3DOM*]ss/[1O2]ss/[·OH]ss, R3DOM*/R1O2/R·OH, Φ3DOM*/Φ1O2/Φ·OH), IP (influence percentage) | 模拟太阳光; TMP/FFA/TPA探针 | `source: {file: "biwei0000.md", page: 9, quote: "Determination of the steady-state concentration and formation rate of the PPRIs"}` |
| 微生物降解(Ch5) | SMX降解动力学, DOC/TN变化, FDOM PARAFAC时序, 16S rRNA(菌群组成/多样性), 宏基因组(KEGG氮代谢/抗生素抗性基因sul1/sul2) | pH 7.0, 20 mg-C/L DOM, 活性污泥混合菌, 14天 | `source: {file: "biwei0000.md", page: 10, quote: "DNA extraction and 16S rRNA analysis... Metagenomics analysis"}` |

## 3. Experimental Design

### DOM制备
- 5种热解土壤DOM: 不同加热温度(250/400°C) × 不同氧气条件(aerobic/hypoxic) + 非加热对照
- 土壤来源: 温带森林表土

### Ch3 MnO2氧化实验
- 合成MnO2(§3.2.1); SMX 5µM; DOM 0-20 mg-C/L; pH 4.0-8.0
- 动力学模型; 预氧化DOM对照(排除DOM与MnO2预反应)
- 提出: 临界竞争浓度和临界平衡浓度

### Ch4 光降解实验
- 模拟太阳光(氙灯+滤光片); SMX + DOM(0-20 mg-C/L); pH 4.0-8.0
- PPRI定量: TMP(3DOM*), FFA(1O2), TPA(·OH)
- IP计算: 光屏蔽% + 光敏化% + 反向还原%

### Ch5 微生物降解实验
- 活性污泥混合菌; SMX(1/5µM); DOM 20 mg-C/L; pH 7.0; 14天
- DNA提取→16S rRNA(V3-V4)→宏基因组(Illumina NovaSeq)
- 抗生素抗性基因定量

**Source:**
- `source: {file: "biwei0000.md", page: 4, quote: "we proposed two new indicators, critical competed and critical balanced concentration values of DOM"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| 动力学建模(Ch3) | SMX降解速率与DOM浓度的非线性关系 | 伪一级动力学 | `source: {file: "biwei0000.md", page: 16, quote: "Kinetic model of MnO2-induced oxidation of SMX"}` |
| PPRI定量(Ch4) | 稳态浓度和形成速率 | TMP/FFA/TPA探针法 | `source: {file: "biwei0000.md", page: 10, quote: "Determination of the apparent quantum yield of the PPRIs"}` |
| IP分解(Ch4) | 光屏蔽/光敏化/反向还原贡献分离 | 三步计算法 | `source: {file: "biwei0000.md", page: 10, quote: "Quantification of the contribution of each potential mechanism"}` |
| 分子-机制关联(Ch4) | DOM特性(光化学/结构)与IP值的分子级相关 | FT-ICR MS数据+IP; 识别光化学功能组分 | `source: {file: "biwei0000.md", page: 4, quote: "condensed aromatics and oxygen-rich aromatics were found to be positively correlated with the light screening, photosensitizing, and reverse-back reducing effects"}` |
| 宏基因组分析(Ch5) | 菌群组成/α多样性/功能基因/KEGG通路 | 16S rRNA V3-V4; LEfSe差异分析 | `source: {file: "biwei0000.md", page: 11, quote: "Statistical analyses showed that highly oxidized, aromatic, and condensed components... increased SMX biodegradation by changing the nitrogen metabolism pathway"}` |
| 环境因子分析(Ch5) | RDA/CCA: 环境因子(包括DOM特性)与菌群结构关联 | — | — |

## 5. Figures

| 章节 | 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|------|---------|------------|
| Ch3 | Fig 3.2 | 动力学曲线 | SMX在不同DOM浓度/pH下的MnO2氧化曲线 | 显示"先抑制后促进"双相行为 |
| Ch3 | Fig 3.4 | 理论框架图 | DOM浓度-SMX转化率关系的理论曲线 | 蓝色抑制+红色促进; 标记临界竞争浓度和临界平衡浓度 |
| Ch3 | Fig 3.6 | 分子表面静电势 | SMX各形态的ESP分布 | pH调控SMX质子化状态 |
| Ch4 | Fig 4.2-4.5 | 条形图+动力学 | IP分解: 光屏蔽/3DOM*/1O2/·OH各自贡献% | 堆叠条形显示DOM类型和浓度效应 |
| Ch5 | Fig 5.x | 堆叠条形+折线 | 14天菌群门/属级组成变化; 抗性基因丰度变化 | Chloroflexi/Actinobacteriota/Proteobacteria/Bacteroidetes主导 |

## 6. Result Phrasing

### 关键结论句式
- **MnO2双相效应**: "the SMX degradation rate was initially inhibited and then promoted with the increase of DOM concentrations from 0 to 20 mg-C·L−1"
  - `source: {file: "biwei0000.md", page: 3, quote: "the SMX degradation rate was initially inhibited and then promoted with the increase of DOM concentrations from 0 to 20 mg-C·L−1"}`
- **光降解: 总体抑制**: "the photodegradation rate of SMX were inhibited in the presence of DOMs at concentration of 0−20 mg-C·L−1"
  - `source: {file: "biwei0000.md", page: 4, quote: "the photodegradation rate of SMX were inhibited in the presence of DOMs"}`

### 论文特有的理论贡献(quote_combined + synthesized)
- **临界浓度指标**: 提出"critical competed concentration"和"critical balanced concentration"两个新指标, 表征DOM对矿物氧化有机污染物的双重角色。*[合成的, 散见Ch3多节]*
  - `source: {file: "biwei0000.md", page: 4, quote: "we proposed two new indicators, critical competed and critical balanced concentration values of DOM", quote_combined: true, synthesized: true}`
- **光化学功能组分**: 通过IP与FT-ICR MS分子级的关联, 识别出condensed aromatics和oxygen-rich aromatics两个DOM光化学功能组分, 分别负责光屏蔽/光敏化/反向还原效应。*[合成自Ch4多节]*
  - `source: {file: "biwei0000.md", page: 4, quote: "two photochemical functional components (i.e., condensed aromatics and oxygen-rich aromatics)", quote_combined: true, synthesized: true}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | 光学表征 | aligned | SUVA254, EEM-PARAFAC等与课题组一致 | — |
| fticr_rules.yaml | FT-ICR MS分子表征 | aligned | 与课题标准一致 | — |
| statistical_decision_tree.yaml | IP (Influence Percentage) | **新增** | 用于分解光降解中各机制的贡献比例 | **Proposal**: 收录IP分解法——将总抑制/促进分解为光屏蔽+PPRI光敏化+反向还原三个分量的方法 |
| statistical_decision_tree.yaml | 临界浓度概念 | **新增** | 论文提出的两个新指标 | **Proposal**: 收录为DOM-氧化剂-污染物三元体系的通用分析框架 |
| literature_method_bank.md | PPRI定量探针法 | aligned | TMP/FFA/TPA与du2024一致 | — |
| literature_method_bank.md | 宏基因组+16S rRNA管线 | **新增** | Ch5的微生物分析管线 | **Proposal**: 收录为DOM-微生物联合分析的标准流程 |

### Notes
- 部分Ch3内容与yang2023 (WR 2023, 同一作者的期刊论文) 高度重叠。建议在§7偏差表中标注"与yang2023高度重叠, 仅保留博论独有补充"。
- 博论独有内容: (1)IP分解法的完整推导; (2)临界浓度指标的理论框架; (3)Ch5微生物降解(可能未完全作为单独论文发表); (4)PPRI反算的完整计算流程。
- 论文的3DOM*定量使用传统方法(Model-1/2), 后续du2024的全局动力学模型(Model-3)提供了更优替代。
