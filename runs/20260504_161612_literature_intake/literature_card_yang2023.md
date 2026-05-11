---
short_id: yang2023
batch: 3
citation: "Yang B, Du P, Chen G, Zhang P, Zhang Q, Wang Z, Zhang G, Cai Z, Wang J (2023) Water Research 235, 119901. Dual role of soil-derived dissolved organic matter in the sulfamethoxazole oxidation by manganese dioxide"
type: original
extracted_at: 2026-05-04
---

# literature_card_yang2023 — DOM × MnO2 × SMX × FT-ICR × 双角色机制

## 1. Research Question

### 核心问题
为什么不同研究对DOM在MnO2氧化有机污染物中的角色得出矛盾结论（抑制vs促进）？DOM类型、浓度和pH如何调控这种双重效应？

### 子问题
1. 三种热解土壤DOM(DOM_50/DOM_250/DOM_400)对SMX-MnO2降解的影响差异
2. DOM浓度效应: "先抑制后促进"的曲线形态及pH依赖性
3. 多酚类(polyphenolics) vs 稠环芳烃(condensed aromatics)在MnO2介导氧化中的差异化角色

**Source:**
- `source: {file: "yang2023.md", page: 1, quote: "It remains unresolved why conflicting results have been observed and whether such results depend on the type and concentration of DOM"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 反应动力学 | SMX降解速率kobs, 4h降解效率 | HPLC-UV 270nm; 0-4h采样 | `source: {file: "yang2023.md", page: 2, quote: "SMX (5 µM) and DOM extracts (0, 5, 10, and 20 mg-C·L−1) were added"}` |
| MnO2表征 | BET比表面(116 m²/g), XRD, SEM, Zeta电位, pHpzc(<2.4) | Murray法合成δ-MnO2 | `source: {file: "yang2023.md", page: 2, quote: "X-ray diffraction analysis shows that the synthesized MnO2 was amorphous with low crystallinity"}` |
| DOM表征 | DOC, pH, EC, EEM, 13C NMR(功能团), FT-ICR MS(MW, DBE, AImod, NOSC; 5类分子组) | 9.4T Apex-ultra, ESI-; SPE-PPL; 45µg-C/mL | `source: {file: "yang2023.md", page: 2, quote: "Five molecular groups were defined: saturated compounds... unsaturated aliphatics..."}` |

## 3. Experimental Design

### 实验体系
- **MnO2**: Murray法合成δ-MnO2(低结晶度, 高比表面116 m²/g)
- **DOM来源**: 棋盘山森林土壤; 3种热解处理: 50°C干燥(DOM_50)/250°C(DOM_250)/400°C(DOM_400), 2h, 空气
- **反应条件**: SMX 5µM, DOM 0/5/10/20 mg-C/L, pH 4.0-8.0(10mM磷酸盐缓冲), 10mM NaCl, 0.5mM MnO2, 25°C, 200rpm, 暗处
- **取样**: 0/0.5/1/2/4h, 1M抗坏血酸淬灭(溶解MnO2释放吸附物)或0.22µm过滤

**Source:**
- `source: {file: "yang2023.md", page: 2, quote: "MnO2 was synthesized based on the established Murray's method"}`

## 4. Statistical Methods

| 方法 | 用途 | 参数 | 来源标注 |
|-----|------|------|---------|
| 伪一级动力学拟合 | SMX降解速率 | ln(Ct/C0) vs t | — |
| FT-ICR MS分子分类 | 5组: saturated(脂类/糖), unsaturated aliphatics(含N/不含N), aromatics(polyphenolics AImod 0.5-0.67, condensed aromatics AImod≥0.67) | Koch & Dittmar 2016 | `source: {file: "yang2023.md", page: 2, quote: "The AImod was calculated as (1 + C – 0.5O – S – 0.5 N – 0.5P – 0.5H)/(C – 0.5O – N – S – P)"}` |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 动力学曲线 | SMX降解动力学: DOM类型×浓度×pH | 多面板; pH 4/6/8 × 3 DOM类型; 显示双相行为 |
| Fig. 2 | 柱形图 | 降解速率kobs vs DOM浓度和pH | DOM_250在pH 6-8促进; DOM_50和DOM_400总体抑制 |
| Fig. 3-4 | van Krevelen+条形 | FT-ICR MS分子组成: 5组相对丰度 | DOM_250富集polyphenolics; DOM_400富集condensed aromatics |
| Fig. 5 | 13C NMR谱 | DOM结构功能团 | 堆叠谱图, 4位移区 |
| Fig. S_x | 机理示意图 | MnO2表面DOM竞争/促进机制 | 预氧化DOM对照实验验证 |

## 6. Result Phrasing

### 关键结论句式
- **类型依赖性**: "the degradation rate of sulfamethoxazole was possibly promoted by DOM_250 (pH 6−8), while it was generally inhibited by DOM_50 and DOM_400."
  - `source: {file: "yang2023.md", page: 1, quote: "the degradation rate of sulfamethoxazole was possibly promoted by DOM_250 (pH 6−8), while it was generally inhibited by DOM_50 and DOM_400"}`
- **浓度双相**: "it was initially inhibited and then promoted with increasing DOM concentrations and was consistently less inhibited at a higher pH."
  - `source: {file: "yang2023.md", page: 1, quote: "it was initially inhibited and then promoted with increasing DOM concentrations"}`
- **多酚 vs 稠环**: "the more enriched polyphenolics in DOM_250 than in DOM_50 and DOM_400... the weak promoting effect of DOM_400 indicates that high DOM aromaticity may not necessarily promote pollutant degradation."
  - `source: {file: "yang2023.md", page: 1, quote: "high DOM aromaticity may not necessarily promote pollutant degradation"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| fticr_rules.yaml | 5分子组分类 | aligned | 与zhang2023b的5分类一致 | — |
| fticr_rules.yaml | AImod计算 | aligned | Koch & Dittmar 2016 | — |
| literature_method_bank.md | MnO2氧化实验SOP | **新增** | Murray法合成δ-MnO2 + DOM预氧化对照 + pH 4-8梯度 | **Proposal**: 收录为"MnO2介导氧化实验标准方案" |
| literature_method_bank.md | polyphenolics≠condensed aromatics的区分 | **新增** | 关键发现: 不同芳香性DOM组分对氧化反应的效应截然不同 | 可作为fticr_rules.yaml中生化分类"功能意义"的注释 |
