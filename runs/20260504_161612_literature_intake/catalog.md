# Literature Intake Catalog — 课题组 PDF 文献清单

- **run_id**: 20260504_161612_literature_intake
- **生成时间**: 2026-05-04
- **来源目录**: `C:\Users\pluto\Desktop\新建文件夹\`
- **总 PDF 数**: 41 篇 → 去重后 **37 篇唯一文献**(4 对物理重复)
- **转换工具**: PyMuPDF 1.27,逐页文本提取,标记 `## [page N]`
- **已转换文本**: `runs/20260504_161612_literature_intake/handoff/lit/<short_id>.md`

PI/通讯作者主体均为 Junjian Wang(SUSTech 环境学院 / 王俊坚课题组)。

---

## 物理重复(同一文件被命名两次,内容 SHA-256 相同)

| 重复文件名 | 指向 short_id | 备注 |
|---|---|---|
| `2022 Mo et al. SBB.pdf` ↔ `Mo 等 - 2022 - Molecular-level characteristics ...pdf` | `mo2022a` | 4,705,825 B |
| `2022 Niu et al. ERL.pdf` ↔ `Niu 等 - 2022 - Do long-term high nitrogen inputs ...pdf` | `niu2022` | 1,314,975 B |
| `2022 Yang et al. ESPI.pdf` ↔ `Yang 等 - 2022 - Polycyclic aromatic hydrocarbon ...pdf` | `yang2022` | 1,325,030 B |
| `2023 Yang et al. WR.pdf` ↔ `Yang 等 - 2023 - Dual role of soil-derived ...pdf` | `yang2023` | 1,568,905 B |

详细映射见 `handoff/lit/_filename_to_shortid.csv`。

---

## 8 批分组(Lit-to-Workflow Agent 单批 ≤5 篇)

> 分批原则:同一批内主题相近,便于 Lit Agent 在统一上下文下提取并跨文献比对方法/图表/句式。

### Batch 1 — DOM 反应活性 / 光化学(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `li2022` | Li L-P et al. (2022) Water Research 211, 118044. *Characteristics and chlorine reactivity of biochar-derived dissolved organic matter*. | 生物炭 DOM × 氯反应活性 × DBP × FT-ICR | original |
| `cai0000` | Cai W et al. (2020) Water Research 185, 116260. *Long-term biochar addition alters the characteristics but not the chlorine reactivity of soil-derived DOM*. | 长期生物炭 × WEOM × DBP | original |
| `du2023a` | Du P et al. (2023) Ecotoxicology and Environmental Safety 265, 115515. *Photo-transformation of wastewater EfOM reduces formation potential of chlorinated DBPs*. | 阳光转化 × EfOM × DBP × 毒性 | original |
| `du2023b` | Du P et al. (2023) Water Research 232, 119676. *Transformation of DOM during UV/peracetic acid treatment*. | UV/PAA AOP × DOM × FT-ICR | original |
| `du2024` | Du P et al. (2024) Environ. Sci. Technol. 58, 5856-5865. *Reassessing the Quantum Yield and Reactivity of Triplet-State DOM via Global Kinetic Modeling*. | 3DOM* × 全局动力学 × 光化学方法学 | original |

### Batch 2 — 火灾/热解 PDOM 与 SMX 降解(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `chen2022` | Chen H et al. (2022) Environ. Sci. Technol. 56, 12678-12687. *Burn Intensity Drives the Alteration of Phenolic Lignin to (Poly)Aromatic Hydrocarbons (Py-GC/MS)*. | 火强度 × Py-GC/MS × 13C NMR × FT-IR × 灰 | original |
| `zhang2023b` | Zhang Q et al. (2023) Environ. Sci. Technol. 57, 17291-17301. *Temperature Thresholds of Pyrogenic DOM in Heating Experiments Simulating Forest Fires*. | 热解 PDOM × TTmax/TT0 × FT-ICR | original |
| `zhang2025` | Zhang Q et al. (2025) Environ. Sci. Technol. 59, 3937-3948. *Heating-Induced Changes in PDOM across Soil Types*. | 热解 × 多种土壤 × %HIC × FT-ICR | original |
| `yin2024` | Yin G et al. (2024) Environ. Sci. Technol. 58, 13772-13782. *Temporal Variations in Fire Impacts on Soil-Derived DOM at Qipan Mountain*. | 火 × 时序(3-36 mo)× 烧/未烧配对 | original |
| `biwei0000` | Yang Biwei (2023) PhD thesis, HKBU/SUSTech. *Environmental Impacts of Pyrogenic Soil-derived DOM on Sulfamethoxazole Degradation*. | 博士论文 × MnO2/photodegradation/microbial × SMX | **thesis(228 p)** |

### Batch 3 — PAH / 黑碳分布 / 农田 BC(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `yang2022` | Yang B et al. (2022) Environ. Sci.: Processes & Impacts 24, 1-164. *PAH occurrence in forest soils in response to fires: a summary across sites*. | PAH × 森林土壤 × 跨场地综合(143 set) | meta-analysis |
| `yang2023` | Yang B et al. (2023) Water Research 235, 119901. *Dual role of soil-derived DOM in SMX oxidation by MnO2*. | DOM × MnO2 × SMX × FT-ICR | original |
| `xiao2025` | Xiao X et al. (2025) ACS Earth Space Chem. *Distinct Spatial Distributions and Drivers of Soil BC and DBC in the Xinfengjiang Watershed*. | BC/DBC × 流域空间 × BPCA × 土地利用 | original |
| `zhao2024` | Zhao C et al. (2024) JGR Biogeo. *Unraveling the Distribution of BC in Chinese Forest Soils Using ML*. | BC × 全国森林 × 机器学习 × BPCA | original |
| `zhang2024a` | Zhang J et al. (2024) Carbon Research 3:14. *Dosage- and site-dependent retention of BC and PAH in farmland soils via long-term biochar addition*. | 长期生物炭 × 农田 × BC/PAH 留存 | original |

### Batch 4 — 根际 / 细根分子性状(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `mo2022a` | Mo X et al. (2022) Soil Biology and Biochemistry 170, 108682. *Molecular-level characteristics of SOC in rhizosheaths from a semiarid grassland*. | 根际 × SOC 分子 × 半干旱草地 × biomarker | original |
| `mo2022b` | Mo X et al. (2022) Rhizosphere 23, 100553. *High content and distinct spectroscopic characteristics of WEOM in rhizosheath soils*. | 根际 × WEOM × EEM-PARAFAC | original |
| `mo2023` | Mo X et al. (2023) Geoderma 435, 116500. *Rhizosheath: Distinct features and environmental functions*. | 根际综述 × 系统综述 + 元分析 | review + meta |
| `wang2024a` | Wang M et al. (2024) Biogeosciences 21, 2691-2704. *Molecular-level carbon traits of fine roots: adaptation and decomposition under flooded conditions*. | 细根分子 × 淹水 × 13C NMR × FT-ICR | original |
| `wang2024b` | Wang M et al. (2024) Nature Plants 10, 901-909. *Molecular-level carbon traits underlie the multidimensional fine root economics space*. | 细根 × RES × 13C NMR × 66 树种 × Nature Plants | original |

### Batch 5 — 元分析 / 全球综合(Xu/Niu 系列)(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `niu2022` | Niu G et al. (2022) Environ. Res. Lett. 17, 095015. *Do long-term high nitrogen inputs change the composition of soil DOM in a primary tropical forest?*. | 热带森林 × 长期 N × DOM 组成 | original |
| `xu2024a` | Xu S et al. (2024) Sci. Total Environ. 908, 168171. *Precipitation change affects forest soil C inputs and pools: A global meta-analysis*. | 全球元分析 × 降水 × 森林 SOC | meta-analysis |
| `xu2024b` | Xu S et al. (2024) Carbon Research 3:80. *Drivers of soil organic carbon recovery under forest restoration: a global meta-analysis*. | 全球元分析 × 森林修复 × SOC | meta-analysis |
| `xu2024c` | Xu S et al. (2024) Environ. Res. Lett. 19, 103002. *Experimental warming affects soil C dynamics in boreal and temperate forests: a meta-analysis*. | 元分析 × 增温 × 北方/温带森林 | meta-analysis |
| `xu2024d` | Xu S et al. (2024) Front. Agric. Sci. Eng. *Soil microbial necromass C in forests: A global synthesis of patterns and controlling factors*. | 全球综合 × MNC × FNC/BNC | meta-analysis |

### Batch 6 — DOM 多源 / 流域 / 沉积物 / 湖泊(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `ye2020` | Ye Q-H et al. (2020) Soil Biology and Biochemistry 148, 107880. *DOM characteristics in soils of tropical legume and non-legume tree plantations*. | 热带种植园 × DOM × 豆科 vs 非豆科 × FT-ICR + 1H NMR + EEM | original |
| `ye2022` | Ye Q-H et al. (2022) Water Research 222, 118884. *Lake reclamation alters molecular-level characteristics of lacustrine DOM (9 lakes Yangtze Plain)*. | 9 湖 × 围垦 × 分子 DOM × FT-ICR | original |
| `yin2023` | Yin G et al. (2023) Geochim. Cosmochim. Acta 358, 162-173. *Photochemical transformation of terrestrial DOM derived from multiple sources in tropical plantations*. | 多源 × 热带种植园 × 光降解 × FT-ICR | original |
| `zhang2021` | Zhang P et al. (2021) Sci. Total Environ. *Chemodiversity of WEOM in sediment columns of a polluted urban river in South China*. | 城市河 × 沉积物 WEOM × FT-ICR × 深度梯度 | original |
| `zhang2023a` | Zhang Q et al. (2023) ACS Earth Space Chem. 7, 2239-2251. *DOM Characteristics and Composition of Saline Lakes in the Badain Jaran Desert*. | 荒漠 × 咸湖 × 14C × DOM × 盐度梯度 | original |

### Batch 7 — SOM 来源 / 生物标志物 / 微生物 / 根综述(5 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `sun2022` | Sun G et al. (2022) Sci. Total Environ. *Organic matter biomarker and 13C NMR characteristics of soil and sediment standard reference materials from China*. | 国家标参物 × biomarker × 13C NMR × 木质素 × 角质 | original |
| `sun2024` | Sun G et al. (2024) Carbon Research 3:64. *Variations in source-specific SOM components across 32 forest sites in China*. | 32 森林点 × SOM 来源(植物/微生物)× 表/底层土 | original |
| `wang2022` | Wang Y et al. (2022) ACS Earth Space Chem. 6, 2142-2148. *Characterization of Sequentially Extracted SOM by ESI/APPI FT-ICR MS*. | 序列提取 × ESI/APPI 双源 × FT-ICR × N 添加 | original |
| `zhang2024b` | Zhang Z et al. (2024) JGR Biogeo. *Soil Microbial Community in 47 Chinese Forest Sites: Biogeographic Patterns and Links With Soil DOM*. | 47 森林 × 微生物 × DOM 关联 | original |
| `zhang2024c` | Zhang Y et al. (2024) Trends Plant Sci. *The origin of bi-dimensionality in plant root traits*. | 根性状二维性 × 综述 × 解剖+几何 | review |

### Batch 8 — 工程系统应用(2 篇)

| short_id | 引文 | 主题词 | 类型 |
|---|---|---|---|
| `aftab2024` | Aftab B et al. (2024) Water Research 250, 121036. *Enhanced landfill leachate treatment performance by adsorption-assisted membrane distillation*. | 渗滤液 × 膜蒸馏 × 活性炭/生物炭 × FT-ICR | original |
| `zhou2024` | Zhou T et al. (2024) Water Research 254, 121387. *Interaction of reed litter and biochar presences on performances of constructed wetlands*. | 人工湿地 × 芦苇凋落 + 生物炭 × 脱氮 × DOM × 微生物 | original |

---

## 全部 37 篇 short_id 索引(按字母序)

```
aftab2024  biwei0000  cai0000   chen2022   du2023a    du2023b    du2024
li2022     mo2022a    mo2022b   mo2023     niu2022    sun2022    sun2024
wang2022   wang2024a  wang2024b xiao2025   xu2024a    xu2024b    xu2024c
xu2024d    yang2022   yang2023  ye2020     ye2022     yin2023    yin2024
zhang2021  zhang2023a zhang2023b zhang2024a zhang2024b zhang2024c zhang2025
zhao2024   zhou2024
```

---

## 主题覆盖矩阵(粗略)

| 主题 | 篇数 | 主要 short_id |
|---|---|---|
| FT-ICR MS | 22+ | li2022, du2023a/b, du2024, ye2020, ye2022, yin2023, yin2024, zhang2021, zhang2023a/b, zhang2025, mo2022a/b, sun2022, sun2024, wang2022, wang2024a/b, yang2023, zhou2024, aftab2024, biwei0000 |
| EEM-PARAFAC | 12+ | mo2022b, ye2020, ye2022, yin2023, yin2024, zhang2021, zhang2023a/b, zhang2025, biwei0000, du2023a, zhou2024 |
| 13C NMR | 8 | chen2022, sun2022, sun2024, wang2022, wang2024a/b, mo2022a, zhang2023b |
| BC / DBC / BPCA | 6 | xiao2025, zhao2024, zhang2024a, biwei0000, chen2022, yang2022 |
| 元分析 / 综述 | 6 | mo2023, xu2024a/b/c/d, yang2022, zhang2024c |
| 火灾 / 热解 | 7 | chen2022, zhang2023b, zhang2025, yin2024, biwei0000, yang2022, yin2023 |
| 根际 / 根性状 | 5 | mo2022a/b, mo2023, wang2024a/b, zhang2024c |
| 生物炭 | 5 | li2022, cai0000, zhang2024a, zhou2024, biwei0000 |
| AOP / DBP / 水处理 | 6 | li2022, cai0000, du2023a/b, du2024, aftab2024 |
| SMX / 抗生素降解 | 3 | yang2023, biwei0000, du2024 |
| 机器学习(RF/SHAP/ML) | 1 | zhao2024 |

---

## 处理与执行计划

1. **Lit-to-Workflow Agent** 按上述 8 批顺序工作,每批生成 5(或 2)张 `literature_card_<short_id>.md`。
2. 全部 8 批共生成 **37 张卡片** + **1 份 `workflow_update_proposal.md`**(汇总,跨批分组)+ **1 份 `lit_extract_log.md`**。
3. 提取重点:**全 6 维度均衡**(research_question / data_types / experimental_design / statistical_methods / figures / result_phrasing),详见 `handoff/lit/brief.md`。
4. 特殊标注:
   - `biwei0000` 为博士论文,228 页,内容跨多个章节,卡片头部标 `treat_as_thesis: true` 与 `incomplete: true`(部分章节为 yang2023/yin2024/biwei 自有的合集)。
   - `mo2023` 与 `zhang2024c` 为综述/系统综述,在 brief.md 中标 `treat_as_review: true`。
   - `xu2024a/b/c/d`、`niu2022`、`yang2022` 为元分析,提取重点偏向数据合并方法、效应量、异质性。
