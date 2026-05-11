---
short_id: mo2022a
batch: 4
citation: "Mo X, Wang M, Wang Y, Chen X, Zhang A, Zeng H, Zheng Y, Kong D, Wang J (2022) Soil Biology and Biochemistry 170, 108682. Molecular-level characteristics of soil organic carbon in rhizosheaths from a semiarid grassland of North China"
type: original
extracted_at: 2026-05-04
---

# literature_card_mo2022a — 根际 × SOC分子 × 半干旱草地 × biomarker + 13C NMR

## 1. Research Question

### 核心问题
根鞘(rhizosheath)土壤SOC在分子水平上与无根鞘根际土壤有何差异？这些分子特征如何随植物生长阶段(早/中/晚)演变？

### 研究假设
1. 根鞘SOC富含更多生物可利用有机化合物(易分解底物)以支撑微生物群落
2. 随着根鞘形成和发展，生物可利用化合物含量随时间积累增加

**Source:**
- `source: {file: "mo2022a.md", page: 1, quote: "such signatures remain unclear, which hinders our understanding of root effects on SOC cycling in grasslands"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| SOC定量 | SOC, STN, SOC/STN | Vario Macro Cube | `source: {file: "mo2022a.md", page: 2, quote: "SOC (measured after HCl washing) and soil total nitrogen (STN) contents were determined using a Vario Macro Cube"}` |
| 13C NMR | 7区: alkyl/N-alkyl/O-alkyl/di-O-alkyl/aromatic/O-aromatic/carbonyl C | Bruker AVANCE III 600, 150.9 MHz; HF预处理 | `source: {file: "mo2022a.md", page: 2, quote: "Solid-state 13C NMR spectra were acquired using a Bruker AVANCE III 600 spectrometer"}` |
| Biomarker (GC-MS) | 游离脂类(烷酸/烷醇/烷烃), 角质/木栓质衍生化合物, 木质素衍生酚类 | 逐步化学降解+衍生化+GC-MS | — |

## 3. Experimental Design

### 研究体系
- **地点**: 多伦恢复生态学研究站(内蒙古, 半干旱大陆性气候)
- **物种**: 4种根鞘植物(RFP: C. squarrosa/L. chinensis/S. krylovii/S. pennata) vs 4种无根鞘植物(NRFP: A. frigida/C. korshinskii/H. altaicus/P. acaulis)
- **时序**: RFP的早(6月)/中(8月)/晚(10月)生长期
- **裸土对照**
- 根鞘土: 剧烈摇晃+揉捏分离(厚度<3mm); 无根鞘土: 轻抖/刷取(距根<3mm)
- 每样≥5株混合为1个复合样, 3个重复

**Source:**
- `source: {file: "mo2022a.md", page: 2, quote: "Four dominant RFP species and four NRFP species were selected... samples were collected in the early, middle, and late growth stages"}`

## 4. Statistical Methods

| 方法 | 用途 | 来源标注 |
|-----|------|---------|
| ANOVA (隐含) | RFP vs NRFP组间差异和时序差异 | — |
| PCA (隐含) | biomarker化合物总体分布模式 | — |

## 5. Figures

| 图号 | 类型 | 核心内容 |
|-----|------|---------|
| Fig. 1 | 13C NMR谱图 | RFP vs NRFP的SOC功能团分布; 时序变化 |
| Fig. 2-3 | 柱形图 | 各类biomarker化合物的绝对含量对比 |
| Fig. 4 | PCA biplot | biomarker化合物的物种和时间分异 |

## 6. Result Phrasing

- "rhizosheath SOC had more root inputs of both labile substrates (carbohydrates and free alkanoic acids) and relatively recalcitrant suberin- and lignin-derived compounds."
  - `source: {file: "mo2022a.md", page: 1, quote: "rhizosheath SOC had more root inputs of both labile substrates (carbohydrates and free alkanoic acids) and relatively recalcitrant suberin- and lignin-derived compounds"}`
- "the labile inputs provided more substrates for microbial degradation of cutin-derived compounds."

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | N/A | 本文用13C NMR+biomarker, 未使用光学法 | — | — |
| fticr_rules.yaml | N/A | 未使用FT-ICR MS | — | — |
| statistical_decision_tree.yaml | ANOVA+PCA | aligned | — | — |
| literature_method_bank.md | 根鞘采样SOP | **新增** | 5株混合+3重复+3生长阶段 | 可作为根际土壤采样标准 |
| literature_method_bank.md | biomarker逐步降解管线 | **新增** | 游离脂→酯键结合脂→CuO氧化木质素酚 | — |
