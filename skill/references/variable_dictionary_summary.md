# 变量字典精简参考

## SampleID 规范
- 列名: `SampleID`
- 类型: string
- 大小写敏感
- 所有表必须包含同一组 SampleID
- 去空格处理

## 土壤基础 (basic_soil)

| 变量 | 正式名 | 单位 | 精度 | 仪器 |
|------|--------|------|------|------|
| pH | pH | — | 2 | pH meter |
| EC | 电导率 | μS cm⁻¹ | 1 | — |
| TC | 总碳 | g kg⁻¹ | 2 | Vario MAX CN |
| TN | 总氮 | g kg⁻¹ | 2 | Vario MAX CN |
| SOC | 土壤有机碳 | g kg⁻¹ | 2 | — |

## 溶解性组分 (dissolved_pool)

| 变量 | 正式名 | 单位 | 精度 | 仪器 |
|------|--------|------|------|------|
| DOC | 溶解性有机碳 | mg L⁻¹ | 1 | Shimadzu TOC-L |
| TDN | 溶解性总氮 | mg L⁻¹ | 2 | Shimadzu TOC-L (TN module) |

## DOM 光学 (dom_optics)

| 变量 | 正式名 | 单位 | 精度 | 备注 |
|------|--------|------|------|------|
| UV254 | 254 nm 吸光度 | a.u. | 4 | Shimadzu UV-2700 |
| SUVA254 | SUVA254 | L mg-C⁻¹ m⁻¹ | 2 | 衍生指标 |
| a350 | 350 nm Napierian 吸收系数 | m⁻¹ | 2 | 衍生指标 |
| E2_E3 | E2/E3 比值 (250/365 nm) | — | 2 | 衍生指标 |
| SR | 光谱斜率比 | — | 2 | 衍生指标 |
| FI | 荧光指数 | — | 2 | 衍生指标 |
| HIX | 腐殖化指数 | — | 2 | 衍生指标 |
| BIX | 生物指数 | — | 2 | 衍生指标 |

## PARAFAC (parafac_components)

| 变量 | 正式名 | 单位 | 精度 |
|------|--------|------|------|
| FmaxC1~C4 | PARAFAC 组分 1~4 最大荧光强度 | R.U. | 2 |
| SumFmax | PARAFAC 组分总和 | R.U. | 2 |

## FT-ICR MS (fticr_formula)

| 变量 | 正式名 | 精度 |
|------|--------|------|
| C,H,O,N,S,P | 原子数 | 0 |
| H_C | 氢碳比 | 3 |
| O_C | 氧碳比 | 3 |
| DBE | 双键当量 | 1 |
| AImod | 修正芳香性指数 | 3 |
| NOSC | 名义碳氧化态 | 3 |
| VK_class | Van Krevelen 化合物类别 | categorical |

VK_class 允许值: lipid, protein, carbohydrate, lignin_CRAM, tannin, condensed_aromatic, unsaturated_HC, other

## 黑碳 (bpca_black_carbon)

| 变量 | 正式名 | 单位 | 精度 |
|------|--------|------|------|
| B3CA~B6CA | 苯三~六羧酸 | μmol L⁻¹ | 2 |
| BC | 黑碳 | mg-C g⁻¹ | 2 |
| DBC | 溶解黑碳 | mg-C L⁻¹ | 2 |
| BC_SOC | BC/SOC | — | 3 |
| DBC_DOC | DBC/DOC | — | 3 |
| DBC_BC | DBC/BC | — | 3 |
| DBC_SOC | DBC/SOC | — | 3 |
| B6CA_B5CA | B6CA/B5CA | — | 3 |

## CV 阈值

- 默认: 25%
- SUVA254, HIX: 15%
- FmaxC1~C4: 20%
- BC, DBC: 25%
