# Workflow Update Proposal — Literature Intake Run 20260504_161612

**生成时间**: 2026-05-04
**来源批次**: Batch 1 (li2022, cai0000, du2023a, du2023b, du2024)
**待后续批次补充**: Batch 2-8 完成后将追加分组

---

## 按知识域分类的 Proposal

### 1. dom_optics_rules.yaml

| # | Proposal | 优先级 | 来源文献 | 说明 |
|---|---------|--------|---------|------|
| 1.1 | **新增"光化学计算模块"** | high | du2024 | 从UV-vis吸收光谱计算光子吸收率Rabs、光吸收分数a、量子产率Φ的完整流程 |
| 1.2 | **确认SE为DBP/毒性类实验的标准误差呈现** | medium | li2022, cai0000, du2023a | 5篇文献均使用mean ± SE, 建议纳入规范; 但需后续批次交叉验证 |

### 2. fticr_rules.yaml

| # | Proposal | 优先级 | 来源文献 | 说明 |
|---|---------|--------|---------|------|
| 2.1 | **更新DBC-like分类标准** | high | cai0000 | 收录两种定义: (a)传统van Krevelen区域法(0≤O/C≤0.25, 0.5≤H/C≤1.25); (b)改进AImod+C数联合法(AImod≥0.67且C≥15)。后者更准确排除非芳香化合物 |
| 2.2 | **新增"氧化转化产物识别"模块** | high | du2023b | 收录常见质量差及其对应反应: +15.9949 Da(+1O), +31.9898 Da(+2O), +47.9847 Da(+3O), −43.9898 Da(−CO2), −2.0157 Da(−2H, dehydrogenation) |
| 2.3 | **新增"分子转化分析框架"** | medium | du2023a, du2023b | 标准化precursor/resistant/common(或abated/formed/common)三分法 + van Krevelen图 + DBE-O分布的组合分析流程 |
| 2.4 | **同步更新生化分类树** | medium | cai0000, du2023a, du2023b | 7类生化组分边界已一致, 但需将DBC-like的新定义同步到分类树中 |

### 3. statistical_decision_tree.yaml

| # | Proposal | 优先级 | 来源文献 | 说明 |
|---|---------|--------|---------|------|
| 3.1 | **新增"光化学动力学建模"分支** | high | du2024 | 当研究PPRIs时, 全局拟合(ODE求解, 单步)优于多步局部拟合; 适用条件: 宽探针浓度范围、长反应时间、高DOM光活性 |
| 3.2 | **新增"稳态假设失效条件"判定** | high | du2024 | 当[TMP]0>200 µM、反应时间长、DOM光活性高时, 传统稳态假设(Model-1/2)的系统偏差显著; 应切换至全局动力学模型 |
| 3.3 | **新增"机理驱动型FT-ICR研究"分支** | medium | du2023b | 当目标是揭示反应路径而非组间差异时, Venn分析+质量差匹配可替代传统ANOVA/PCA |
| 3.4 | **扩展"模型选择"子模块** | medium | du2024 | 强调单一R2的局限性, 推荐RMSE+残差分析+log likelihood+敏感性分析+交叉验证的多维评估 |
| 3.5 | **新增"敏感性分析"工具** | low | du2024 | 基于S值排序识别复杂动力学模型中的关键反应路径 |

### 4. plot_style.yaml

| # | Proposal | 优先级 | 来源文献 | 说明 |
|---|---------|--------|---------|------|
| 4.1 | **确认显著性标记规范** | medium | du2023a | * (P<0.05) 和 ** (P<0.01) 用于图内标记; 字母法(a/b/c)用于表格 |
| 4.2 | **新增"模型验证图"模板** | medium | du2024 | (a)时间序列预测, (b)预测vs观测散点+1:1线, (c)残差分布图 |
| 4.3 | **配色方案验证待完成** | low | — | Batch 1未明确涉及4色浅色调色板的使用; 需后续批次交叉验证 |

### 5. literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 | 说明 |
|---|---------|--------|---------|------|
| 5.1 | **新增"DBP标准氯化实验SOP"** | high | li2022, cai0000, du2023a | 统一条件: 3 mg-DOC/L, pH 8.0, [Cl2]=(3×[DOC])+(7.6×[N]), 25°C, 24h暗培养。但需备注N形态(NH4+-N vs NH3-N)的差异 |
| 5.2 | **新增"自然阳光光解实验SOP"** | medium | du2023a | 石英容器, 30天照射, 暗对照, 气象数据记录(光强、温度), 0.22 µm预过滤 |
| 5.3 | **新增"3DOM*定量方法比较"** | high | du2024 | 收录三种模型: Model-1(最简单, 高估Φ低估k), Model-2(中等, 考虑1O2), Model-3(最准确, ODE全局拟合) |
| 5.4 | **新增"AOP自由基贡献区分SOP"** | medium | du2023b | TBA淬灭法(kTBA,·OH = 6×10^8 M−1 s−1, 10倍氧化剂浓度)区分·OH和CH3C(O)O·/CH3C(O)OO· |
| 5.5 | **新增"Microtox/SOS-umu毒性测试SOP"** | medium | li2022, cai0000, du2023a | 统一: Microtox(Zn(II)等价, 15min暴露), SOS-umu(RGA阈值1.5, 菌存活率>50%); 但浓缩倍数需统一(11x vs 12.5x) |
| 5.6 | **新增"田间生物炭长期试验设计模板"** | low | cai0000 | 双站点(不同气候/土壤)+多剂量梯度+随机区组/重复区块+隔离措施 |
| 5.7 | **新增"老化阈值概念"** | medium | cai0000 | 生物炭DBC释放存在时间阈值: 短期(≤5年)不显著, 长期(≥10年)显著增加; 非线性累积响应 |

### 6. 跨文献知识整合

| # | 整合主题 | 涉及文献 | 整合内容 |
|---|---------|---------|---------|
| 6.1 | **DBP前体-光学参数关联** | li2022, cai0000, du2023a | PCA一致显示: 高SUVA254/低E2/E3/低SR与高THM/HAN生成潜能正相关; 可作为workflow中"光学参数快速预测DBP潜能"的知识基础 |
| 6.2 | **PARAFAC组分-DBP类型对应** | li2022, du2023a | C1(多环芳烃类)+C3(微生物腐殖质)→THM/HAN前体; C4(蛋白质类)→HKT前体; 可在workflow中建立映射表 |
| 6.3 | **EfOM光解的分子机制** | du2023a | 芳香/低氧化合物(precursor)→光解→饱和/高氧化产物(product); condensed aromatic驱动光解, tannin-like为主要产物 |
| 6.4 | **自由基反应路径区分标志物** | du2023b | 脱羧产物比例: 电子转移型AOP(CH3C(O)O·, SO4·−) > 自由基加成型AOP(·OH, O3); 可作为AOP机制诊断的分子标志 |

---

## Batch 2 — 火灾/热解 PDOM 与 SMX 降解 (5 篇)

### dom_optics_rules.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B2.1 | **收录a350作为CDOM丰度指标** | medium | yin2024, zhang2025 | a350已多次使用; 与SUVA254互补 |

### fticr_rules.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B2.2 | **收录生化分类体系的多版本** | high | zhang2023b(5类), zhang2025(4类), yin2024(5类+DBN) | 课题组文献中存在4/5/7类三种生化分类体系; 需在规则中明确各体系的适用场景和选择标准 |
| B2.3 | **新增DBN (dissolved black nitrogen)定义** | high | yin2024 | AImod>0.67 + N>0的分子式子集; 火后持续升高(3-36月), 作为火源特征指标优于DBC |
| B2.4 | **新增Maillard反应产物鉴定** | medium | zhang2023b | 热解250-350°C间通过分子式比对识别Maillard产物 |
| B2.5 | **新增O-poor vs O-rich DBC区分** | medium | yin2024 | 以O/C=0.5为界区分; O-poor DBC的火后效应量更大 |

### statistical_decision_tree.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B2.6 | **新增"温度阈值识别"框架** | high | zhang2023b | TTmax(最大产量温度)和TT0(净增益转净损失温度)的操作性定义; 适用于非单调响应变量 |
| B2.7 | **新增%HIC计算体系** | high | zhang2023b, zhang2025 | 加热效应标准化公式(eq 3-9), 考虑质量损失归一化; 可推广至任意处理vs对照的比较 |
| B2.8 | **新增"配对效应量+时序分析"设计** | high | yin2024 | %change = Xburned/Xunburned − 100%; 配对采样消除季节干扰; Bray-Curtis时间变化轨迹 |
| B2.9 | **新增"因子分析(FA)"替代PCA场景** | low | chen2022 | Py-GC/MS多维数据的降维; FA比PCA更适合协方差结构明确的场景 |

### bpca_black_carbon_rules.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B2.10 | **新增PBN (pyrogenic black nitrogen)概念** | medium | chen2022 | benzonitrile (Nt16)作为黑氮标志物; 与BPCA法BC互补 |

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B2.11 | **收录Py-GC/MS自动化分析管线** | medium | chen2022 | CDS 5000+8类产物自动分类+半定量; S/N≥3 |
| B2.12 | **收录MnO2氧化实验标准方案** | high | biwei0000 Ch3, yang2023 | 合成δ-MnO2(Murray法) + DOM预氧化对照 + pH 4-8梯度 |
| B2.13 | **收录IP (Influence Percentage)分解法** | high | biwei0000 Ch4 | 光降解三机制分解: 光屏蔽% + PPRI光敏化% + 反向还原% |
| B2.14 | **收录临界浓度指标** | medium | biwei0000 | critical competed concentration和critical balanced concentration |
| B2.15 | **收录宏基因组+16S rRNA联合管线** | medium | biwei0000 Ch5 | DOM-微生物-抗性基因联合分析 |

### 跨文献整合

| # | 整合主题 | 涉及文献 |
|---|---------|---------|
| B2.X1 | **热解DOM温度梯度系列** | zhang2023b→zhang2025→yin2024: 实验室热解(15梯度) → 多土壤类型(12种) → 田间时序验证(36月) |
| B2.X2 | **DBN作为火源灵敏指标** | yin2024首次系统报告; 比DBC更灵敏(火后持续升高3-36月) |
| B2.X3 | **DOM对SMX降解的双相调控** | biwei0000 Ch3/Ch4 = yang2023 + du2024方法学交叉 |

---

## Batch 3 — PAH / 黑碳分布 / 农田 BC (5 篇)

### bpca_black_carbon_rules.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B3.1 | **确认BPCA方法标准统一** | high | xiao2025, zhao2024, zhang2024a | 三篇方法一致: 65% HNO3, 170°C, 8h, HPLC-DAD, ×2.27因子 |
| B3.2 | **收录B6CA/B5CA芳香缩合度指标** | high | xiao2025, zhao2024, zhang2024a | 三篇均使用B6CA/B5CA作为BC缩合度指标 |
| B3.3 | **新增"BC/PAH留存效率"计算** | medium | zhang2024a | Retention efficiency = (实测−对照)/累积添加量×100% |
| B3.4 | **BC-PAH解耦原则** | high | zhang2024a | BC(BPCA法)和PAH虽同源但无显著相关; 需独立分析不可替代 |

### statistical_decision_tree.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B3.5 | **新增ML+SHAP标准管线** | high | zhao2024 | RF/SVR/LR → 网格搜索10折CV → SHAP → 敏感性分析(逐类排除) |
| B3.6 | **新增Random Forest + Kriging空间分析** | medium | xiao2025 | 适用于流域/区域尺度的多变量空间预测 |
| B3.7 | **meta-analysis方法论成熟度梯度** | medium | yang2022 → xu2024系列 | yang2022(早期, 简单lnRR pooling) vs xu2024系列(完整: I²+Egger+forest plot); workflow优先遵循xu2024标准 |

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B3.8 | **收录流域网格化采样设计** | medium | xiao2025 | 61网格(10×10km); 土地利用分层 |
| B3.9 | **收录全国土壤BC数据库** | medium | zhao2024 | 68森林点×2层×35环境变量; 可作为中国森林BC基线 |

### 跨文献整合

| # | 整合主题 | 涉及文献 |
|---|---------|---------|
| B3.X1 | **BC-DBC空间解耦** | xiao2025: BC和DBC驱动因子不同(TN vs a254); 首次报告流域尺度的BC-DBC空间解耦 |
| B3.X2 | **BPCA方法从点→面→全国** | zhang2024a(两点)→xiao2025(流域)→zhao2024(全国)形成空间尺度梯度 |

---

## Batch 4 — 根际 / 细根分子性状 (5 篇)

### statistical_decision_tree.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B4.1 | **新增PCoA (主坐标分析) + 系统发育信号** | high | wang2024b | 构建碳性状空间; Blomberg's K + Pagel's λ评估进化保守性 |

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B4.2 | **收录根鞘(rhizosheath)术语框架** | high | mo2023 | RFP/NRFP分类; rhizosheath vs rhizosphere vs bulk soil定义 |
| B4.3 | **收录根鞘采集方法SOP** | medium | mo2022a, mo2022b, mo2023 | 人工分离(摇晃/揉捏)vs水洗回收; 5株混合+3重复 |
| B4.4 | **收录细根序贯提取管线** | high | wang2024a | DCM→KOH→CuO三步提取; GC-MS靶向+FT-ICR非靶向 |
| B4.5 | **收录H'RSC碳性状多样性指标** | medium | wang2024b | 基于13C NMR Shannon指数的碳功能团多样性 |
| B4.6 | **收录根分解双对照实验设计** | medium | wang2024a | 基质差异(SGR/WGR) × 氧化条件(好氧/厌氧) |

### 跨文献整合

| # | 整合主题 | 涉及文献 |
|---|---------|---------|
| B4.X1 | **根鞘研究三件套** | mo2022a(SOC分子) + mo2022b(WEOM光学) + mo2023(术语+综述) → 完整方法论链 |
| B4.X2 | **细根碳性状从单种到多种** | wang2024a(1种×淹水) → wang2024b(66种×RES); 从机制到格局 |
| B4.X3 | **根经济空间(RES)的课题组贡献** | wang2024b (Nature Plants): 首次在RES中引入分子碳性状维度 |

---

## Batch 5 — 元分析 / 全球综合 (5 篇)

### statistical_decision_tree.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B5.1 | **确认meta-analysis标准流程** | high | xu2024a/b/c/d | lnRR效应量 + I²异质性 + random-effects模型 + 发表偏倚(Egger/Begg/funnel plot) + 亚组分析 + R metafor |
| B5.2 | **区分meta-analysis vs global synthesis** | high | yang2022, xu2024a/b/c vs xu2024d | treatment-vs-control的meta分析 vs 确定性全球综合; 统计方法选择不同 |
| B5.3 | **收录18年N添加案例** | medium | niu2022 | 罕见野外长期实验; 0/5/10/15 g N m⁻² yr⁻¹四水平 |

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B5.4 | **收录氨基糖生物标志物MNC定量** | high | xu2024d | muramic acid(细菌)+glucosamine(真菌)→FNC/BNC→MNC |
| B5.5 | **收录全球meta数据收集SOP** | medium | xu2024a | Web of Science + 纳入/排除标准 + PRISMA流程 |

---

## Batch 6 — DOM 多源 / 流域 / 沉积物 / 湖泊 (5 篇)

### dom_optics_rules.yaml
无重大新增。

### fticr_rules.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B6.1 | **新增Cl-含和Br-含DOM分子鉴定** | medium | zhang2023a | 咸湖DOM的有机卤素化合物(organochlorine/organobromine); 优先氯化 |
| B6.2 | **收录NOSC氧化态指标** | medium | zhang2021 | 名义碳氧化态用于城市沉积物DOM的氧化程度评估 |

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B6.3 | **收录5源DOM光降解对比设计** | high | yin2023 | throughfall/stemflow/runoff/pore water(20cm)/pore water(40cm); stemflow为光抗性DOM |
| B6.4 | **收录14C + FT-ICR MS联用** | medium | zhang2023a | DOM年龄(385-3935 yr BP)与FT-ICR分子组成联合分析 |
| B6.5 | **收录城市河流沉积柱WEOM分析** | medium | zhang2021 | 0-100cm + 上/中/下游; 表面活性剂(CHOS)的人为溯源 |

---

## Batch 7 — SOM 来源 / 生物标志物 / 微生物 (5 篇)

### fticr_rules.yaml

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B7.1 | **新增ESI+APPI双电离源方案** | high | wang2022 | APPI有效检测低极性SOM组分(ESI盲区); 两者互补获得完整SOM化学多样性 |

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B7.2 | **收录中国土壤/沉积物SRM基线** | high | sun2022 | 11土+7沉积物的biomarker+13C NMR数据; 为后续方法验证提供参考 |
| B7.3 | **收录森林SOM来源三标志物法** | high | sun2024 | 角质/木栓质(碱水解脂)→木质素(CuO氧化酚)→氨基糖(酸水解); 植物源+微生物源全解析 |
| B7.4 | **收录DOM-微生物联合分析框架** | high | zhang2024b | DOM(含量+芳香性+分子量) × 微生物(多样性+群落构建+共现网络); 47站点 |
| B7.5 | **收录序贯提取+双电离源联用法** | medium | wang2022 | DcMe→KOHHy→CuOOx + ESI/APPI FT-ICR MS; SOM从小分子到生物聚合物全谱 |

---

## Batch 8 — 工程系统应用 (2 篇)

### literature_method_bank.md

| # | Proposal | 优先级 | 来源文献 |
|---|---------|--------|---------|
| B8.1 | **收录膜污垢分子鉴定管线** | medium | aftab2024 | EEM+LC-OCD+FT-ICR联合鉴定可逆/不可逆膜污垢 |
| B8.2 | **收录CW+凋落物+生物炭组合工艺** | medium | zhou2024 | 脱氮+温室气体减排(N2O/CH4)协同设计 |

---

## 跨批次主题整合 (Batch 1-8 综合)

| # | 整合主题 | 涉及批/文献 | 整合要点 |
|---|---------|-----------|---------|
| X.1 | **热解/火效应DOM从实验到田间** | B2(zhang2023b, yin2024, zhang2025) + B3(yang2022) | 实验室热解(15温度梯度) → 多土壤类型(12种) → 田间时序(36月) → meta整合(143 set) |
| X.2 | **BC分析从BPCA到ML** | B3(xiao2025, zhao2024, zhang2024a) + B2(chen2022 Py-GC/MS) | BPCA分子标志物法 → RF/SHAP预测建模 → 留存效率评估 |
| X.3 | **DOM分子分析方法的多元扩展** | B7(wang2022 ESI+APPI) + B6(zhang2023a 14C) + B1(du2023b 质量差) | 电离源扩展(ESI+APPI) → 同位素联用(14C) → 反应路径追踪(质量差匹配) |
| X.4 | **从DOM组分到微生物/根性状的系统关联** | B7(zhang2024b DOM-微生物) + B4(wang2024b 碳性状-RES) | DOM→微生物群落→根碳性状→生态策略; 分子到生态的多尺度整合 |
| X.5 | **统计方法演进** | B1(ANOVA+PCA) → B3(RF+SHAP) → B4(PCoA+系统发育) → B5(meta-analysis) → B2(配对效应量) | 课题组从传统统计到ML到meta的完整方法学演进 |
| X.6 | **实验设计模式总结** | 全8批 | 配对设计(yin2024)、梯度设计(zhang2023b)、网格设计(xiao2025)、时序设计(yin2024)、meta集成(yang2022/xu2024系列) |

---

*本文件收录了全部 8 批 37 篇文献中已识别的工作流知识库更新提案。后续需根据 `lit_proposal_decision` 决定哪些提案实际执行。*
