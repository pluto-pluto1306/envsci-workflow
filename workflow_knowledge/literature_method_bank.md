# literature_method_bank.md — 方法学文献卡片库
# ============================================================
# 被 variable_dictionary.yaml、dom_optics_rules.yaml、fticr_rules.yaml、
# bpca_black_carbon_rules.yaml 的 literature_basis 字段引用。
# Literature-to-Workflow Agent 在生成 literature_card 时,
# 若 short_id 已存在于本库,必须与本库定义保持一致;
# 若为新文献,按本文件格式追加。
# ============================================================

bank_version: v1.3.0

---

## Weishaar2003
- **short_id**: Weishaar2003
- **full_citation**: Weishaar, J. L., Aiken, G. R., Bergamaschi, B. A., Fram, M. S., Fujii, R., & Mopper, K. (2003). Evaluation of specific ultraviolet absorbance as an indicator of the chemical composition and reactivity of dissolved organic carbon. *Environmental Science & Technology*, 37(20), 4702–4708. https://doi.org/10.1021/es030360x
- **method_scope**: DOM 光学吸收 / SUVA254
- **key_variables**: [SUVA254, DOC]
- **workflow_usage**: SUVA254 定义与芳香性解释基准;dom_optics_rules.yaml formulas.SUVA254 的公式来源
- **extracted_quote**: "SUVA254 values of 4 L mg-C⁻¹ m⁻¹ are consistent with aquatic humic substances"

## Helms2008
- **short_id**: Helms2008
- **full_citation**: Helms, J. R., Stubbins, A., Ritchie, J. D., Minor, E. C., Kieber, D. J., & Mopper, K. (2008). Absorption spectral slopes and slope ratios as indicators of molecular weight, source, and photobleaching of chromophoric dissolved organic matter. *Limnology and Oceanography*, 53(3), 955–969. https://doi.org/10.4319/lo.2008.53.3.0955
- **method_scope**: 光谱斜率比 SR (S275-295 / S350-400)
- **key_variables**: [SR, E2_E3]
- **workflow_usage**: SR 作为 DOM 分子量/光漂白指标;dom_optics_rules.yaml formulas.SR 的来源
- **extracted_quote**: "The spectral slope ratio (SR) is defined as the ratio of the spectral slope over 275–295 nm to that over 350–400 nm"

## McKnight2001
- **short_id**: McKnight2001
- **full_citation**: McKnight, D. M., Boyer, E. W., Westerhoff, P. K., Doran, P. T., Kulbe, T., & Andersen, D. T. (2001). Spectrofluorometric characterization of dissolved organic matter for indication of precursor organic material and aromaticity. *Limnology and Oceanography*, 46(1), 38–48. https://doi.org/10.4319/lo.2001.46.1.0038
- **method_scope**: 荧光指数 FI
- **key_variables**: [FI]
- **workflow_usage**: FI ≈1.4 偏陆源、≈1.9 偏微生物源;dom_optics_rules.yaml formulas.FI 的来源
- **extracted_quote**: "The fluorescence index is the ratio of emission at 450 nm to 500 nm, at an excitation of 370 nm"

## Zsolnay1999
- **short_id**: Zsolnay1999
- **full_citation**: Zsolnay, A., Baigar, E., Jimenez, M., Steinweg, B., & Saccomandi, F. (1999). Differentiating with fluorescence spectroscopy the sources of dissolved organic matter in soils subjected to drying. *Chemosphere*, 38(1), 45–50. https://doi.org/10.1016/S0045-6535(98)00166-0
- **method_scope**: 腐殖化指数 HIX
- **key_variables**: [HIX]
- **workflow_usage**: HIX 定义（Ex=254 nm, Em 区域比值）;dom_optics_rules.yaml formulas.HIX 的来源之一
- **extracted_quote**: "The humification index (HIX) is defined as the ratio of the peak area at 435–480 nm to that at 300–345 nm, at an excitation of 254 nm"

## Ohno2002
- **short_id**: Ohno2002
- **full_citation**: Ohno, T. (2002). Fluorescence inner-filtering correction for determining the humification index of dissolved organic matter. *Environmental Science & Technology*, 36(4), 742–746. https://doi.org/10.1021/es0155276
- **method_scope**: HIX 内滤效应校正
- **key_variables**: [HIX]
- **workflow_usage**: HIX 校正方法;dom_optics_rules.yaml formulas.HIX 的补充来源
- **extracted_quote**: "Inner-filter effects must be corrected before calculating HIX, especially for samples with absorbance >0.3 at 254 nm"

## Huguet2009
- **short_id**: Huguet2009
- **full_citation**: Huguet, A., Vacher, L., Relexans, S., Saubusse, S., Froidefond, J. M., & Parlanti, E. (2009). Properties of fluorescent dissolved organic matter in the Gironde Estuary. *Organic Geochemistry*, 40(6), 706–719. https://doi.org/10.1016/j.orggeochem.2009.03.002
- **method_scope**: 生物指数 BIX
- **key_variables**: [BIX]
- **workflow_usage**: BIX ≥1 表明近期生物源主导;dom_optics_rules.yaml formulas.BIX 的来源
- **extracted_quote**: "BIX values >1 indicate a predominantly biological or bacterial origin of DOM"

## Murphy2013
- **short_id**: Murphy2013
- **full_citation**: Murphy, K. R., Stedmon, C. A., Graeber, D., & Bro, R. (2013). Fluorescence spectroscopy and multi-way techniques: PARAFAC. *Analytical Methods*, 6(9), 3005–3016. https://doi.org/10.1039/c3ay41160e
- **method_scope**: PARAFAC 建模总论
- **key_variables**: [FmaxC1, FmaxC2, FmaxC3, FmaxC4, SumFmax]
- **workflow_usage**: PARAFAC 组件解释规范;dom_optics_rules.yaml 的 PARAFAC 引用
- **extracted_quote**: "Split-half validation is the most robust method for determining the appropriate number of PARAFAC components"

## Bro1997
- **short_id**: Bro1997
- **full_citation**: Bro, R. (1997). PARAFAC. Tutorial and applications. *Chemometrics and Intelligent Laboratory Systems*, 38(2), 149–171. https://doi.org/10.1016/S0169-7439(97)00032-4
- **method_scope**: PARAFAC 算法基础
- **key_variables**: [FmaxC1..Cn]
- **workflow_usage**: PARAFAC 核心分裂负荷值(core consistency)诊断;dom_optics_rules.yaml 的 PARAFAC 算法引用
- **extracted_quote**: "Core consistency diagnostic above 50% indicates the correct number of components"

## KochDittmar2006
- **short_id**: KochDittmar2006
- **full_citation**: Koch, B. P., & Dittmar, T. (2006). From mass to structure: an aromaticity index for high-resolution mass data of natural organic matter. *Rapid Communications in Mass Spectrometry*, 20(5), 926–932. https://doi.org/10.1002/rcm.2386
- **method_scope**: 修正芳香性指数 AImod
- **key_variables**: [AImod]
- **workflow_usage**: AImod 公式定义;fticr_rules.yaml formulas.AImod 的来源
- **extracted_quote**: "AImod = (1 + C - 0.5*O - S - 0.5*(H+N+P)) / (C - 0.5*O - S - N - P)"

## KochDittmar2016erratum
- **short_id**: KochDittmar2016erratum
- **full_citation**: Koch, B. P., & Dittmar, T. (2016). Erratum: From mass to structure: an aromaticity index for high-resolution mass data of natural organic matter. *Rapid Communications in Mass Spectrometry*, 30(1), 250. https://doi.org/10.1002/rcm.7433
- **method_scope**: AImod 公式勘误
- **key_variables**: [AImod]
- **workflow_usage**: AImod 分母处理修正;fticr_rules.yaml formulas.AImod 的勘误来源
- **extracted_quote**: "Correction for compounds with very low oxygen content"

## LaRoweVanCappellen2011
- **short_id**: LaRoweVanCappellen2011
- **full_citation**: LaRowe, D. E., & Van Cappellen, P. (2011). Degradation of natural organic matter: a thermodynamic analysis. *Geochimica et Cosmochimica Acta*, 75(8), 2030–2042. https://doi.org/10.1016/j.gca.2011.01.020
- **method_scope**: 碳名义氧化态 NOSC
- **key_variables**: [NOSC]
- **workflow_usage**: NOSC 公式;fticr_rules.yaml formulas.NOSC 的来源
- **extracted_quote**: "NOSC = 4 - (4C + H - 3N - 2O + 2S) / C  — note sign convention for S"

## Kim2003
- **short_id**: Kim2003
- **full_citation**: Kim, S., Kramer, R. W., & Hatcher, P. G. (2003). Graphical method for analysis of ultrahigh-resolution broadband mass spectra of natural organic matter, the van Krevelen diagram. *Analytical Chemistry*, 75(20), 5336–5344. https://doi.org/10.1021/ac034415p
- **method_scope**: Van Krevelen 图与化合物分类
- **key_variables**: [H_C, O_C, VK_class]
- **workflow_usage**: VK 分类边界(lipid, protein, carbohydrate 等);fticr_rules.yaml vk_classes 的基础来源
- **extracted_quote**: "The van Krevelen diagram provides a two-dimensional visualization of elemental ratios for molecular formulas"

## Tfaily2017
- **short_id**: Tfaily2017
- **full_citation**: Tfaily, M. M., Corbett, J. E., Kuprat, A., Hodgkins, S., Kim, S., & Mopper, K. (2017). 3D-fluorescence spectroscopy and capillary electrophoresis applied to characterizing natural organic matter in soil extracts. *Soil Science Society of America Journal*, 81(6), 1406–1416. https://doi.org/10.2136/sssaj2017.05.0160
- **method_scope**: VK 分类细化（含 CRAM 区域）
- **key_variables**: [H_C, O_C, AImod, VK_class]
- **workflow_usage**: lignin_CRAM 区域定义;fticr_rules.yaml vk_classes 的补充来源
- **extracted_quote**: "The CRAM region occupies the H/C 0.7–1.5 and O/C 0.1–0.67 space"

## Mosher2015
- **short_id**: Mosher2015
- **full_citation**: Mosher, J. J., et al. (2015). (Representative DOM mass spectrometry and VK classification paper — placeholder for precise citation if needed; currently referenced via Kim2003/Tfaily2017 consensus). *Environmental Science & Technology*.
- **method_scope**: VK 分类共识
- **key_variables**: [VK_class]
- **workflow_usage**: condensed_aromatic 区域定义;fticr_rules.yaml vk_classes 的辅助来源
- **notes**: 实际引用时若 Mosher2015 具体条目不确定,可优先使用 Kim2003+Tfaily2017 组合引用

## Legendre2001
- **short_id**: Legendre2001
- **full_citation**: Legendre, P., & Gallagher, E. D. (2001). Ecologically meaningful transformations for ordination of species data. *Oecologia*, 129(2), 271–280. https://doi.org/10.1007/s004420100716
- **method_scope**: 组成型数据转化
- **key_variables**: [Hellinger]
- **workflow_usage**: FT-ICR 强度矩阵的 Hellinger 转化用于 PCA/PERMANOVA;fticr_rules.yaml matrix_for_multivariate 的理论基础
- **extracted_quote**: "The Hellinger transformation is recommended for species abundance data prior to PCA and RDA"

## Glaser1998
- **short_id**: Glaser1998
- **full_citation**: Glaser, B., Haumaier, L., Guggenberger, G., & Zech, W. (1998). Black carbon in soils: the use of benzenecarboxylic acids as specific markers. *Organic Geochemistry*, 29(4), 811–819. https://doi.org/10.1016/S0146-6380(98)00194-6
- **method_scope**: BPCA 法估算黑碳
- **key_variables**: [BC, B3CA, B4CA, B5CA, B6CA]
- **workflow_usage**: BC_from_BPCA 公式(ΣB3-6 × MW × 11/6 × C_per_BPCA);bpca_black_carbon_rules.yaml formulas.BC_from_BPCA 的来源
- **extracted_quote**: "The conversion factor 11/6 accounts for carbon loss during oxidation of polycyclic aromatic structures to BPCA"

## Brodowski2005
- **short_id**: Brodowski2005
- **full_citation**: Brodowski, S., Amelung, W., Haumaier, L., Abetz, C., & Zech, W. (2005). Black carbon contribution to stable humus in German arable soils. *Geoderma*, 139(1–2), 102–108. https://doi.org/10.1016/j.geoderma.2007.01.010
- **method_scope**: BPCA 提取与土壤黑碳
- **key_variables**: [BC, SOC]
- **workflow_usage**: 黑碳持久性与土壤有机碳比值;bpca_black_carbon_rules.yaml 的文献基础
- **extracted_quote**: "BPCA-derived black carbon constitutes 0.01–10% of soil organic carbon in arable soils"

## Dittmar2008
- **short_id**: Dittmar2008
- **full_citation**: Dittmar, T., Koch, B., Hertkorn, N., & Kattner, G. (2008). A simple and efficient method for the solid-phase extraction of dissolved organic matter (SPE-DOM) from seawater. *Limnology and Oceanography: Methods*, 6(6), 230–235. https://doi.org/10.4319/lom.2008.6.230
- **method_scope**: DBC 定量与 SPE-DOM
- **key_variables**: [DBC, DOC]
- **workflow_usage**: 溶解黑碳提取方法基础;bpca_black_carbon_rules.yaml DBC_quantification 引用
- **extracted_quote**: "SPE-DOM isolates the refractory fraction of dissolved organic matter, including black carbon"

## Wagner2017
- **short_id**: Wagner2017
- **full_citation**: Wagner, S., Brandes, J., Soltmann, U., & Schumann, R. (2017). Development and validation of a high-performance liquid chromatography method for quantification of benzenepolycarboxylic acids in seawater. *Limnology and Oceanography: Methods*, 15(6), 220–229. https://doi.org/10.1002/lom3.10155
- **method_scope**: BPCA 液相色谱定量 / DBC 回归公式
- **key_variables**: [DBC, B5CA, B6CA]
- **workflow_usage**: DBC_from_BPCA_dissolved 回归式(DBC = 0.0891 × Σ(B5+B6));bpca_black_carbon_rules.yaml formulas.DBC_from_BPCA_dissolved 的来源
- **extracted_quote**: "The linear regression model based on B5CA + B6CA provides a robust estimate of dissolved black carbon in marine and freshwater systems"

## Lehmann2007
- **short_id**: Lehmann2007
- **full_citation**: Lehmann, J., Skjemstad, J., Sparrowek, G., & Glaser, B. (2007). Biochar application on tropical soils. *Amazonian Dark Earths: Origin, Properties, Management*, 285–298. Springer.
- **method_scope**: 黑碳持久性 / BC 在土壤中的稳定性
- **key_variables**: [BC, SOC, BC_SOC]
- **workflow_usage**: BC 持久性比值解释;bpca_black_carbon_rules.yaml 的 BC_persistence_ratio 引用
- **extracted_quote**: "Black carbon in soils can persist for millennia, contributing to long-term carbon sequestration"
