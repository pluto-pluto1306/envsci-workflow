---
short_id: zhao2024
batch: 3
citation: "Zhao C, Tian Z, Zhang Q, Wang Y, Zhang P, Sun G, Yang Y, He D, Tu S, Wang J (2024) Geophysical Research Letters 51, e2024GL110618. Unraveling the Distribution of Black Carbon in Chinese Forest Soils Using Machine Learning Approaches"
type: original
extracted_at: 2026-05-04
---

# literature_card_zhao2024 — BC × 全国森林 × 机器学习 × BPCA × SHAP

## 1. Research Question

### 核心问题
在全国地理尺度上，中国森林土壤BC的含量、分布和关键驱动因子是什么？机器学习模型能否基于易获取的土壤和环境变量预测BC？

### 研究假设
1. BC质量和数量在不同土壤深度/森林类型间有差异
2. ML模型可以捕捉BC含量与土壤性质/环境因子的关联

**Source:**
- `source: {file: "zhao2024.md", page: 2, quote: "BC is a highly persistent yet poorly understood component of forest soil carbon reservoirs... its inventory, distribution, and determining factors in forest soils on a large geographic scale remain unclear"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| BC (BPCA) | BC含量, BC/SOC, B6CA/B5CA, B3CA-B6CA | 50mg土+2mL 65% HNO3, 170°C, 8h; HPLC-DAD | `source: {file: "zhao2024.md", page: 3, quote: "BPCAs in soils were analyzed following the method described by previous research (Vaezzadeh et al., 2021)"}` |
| SOM特性 | SOC含量; 13C NMR 7区(alkyl/N-alkyl/O-alkyl/di-O-alkyl/aromatic/O-aromatic/carbonyl C) | Vario MACRO Cube; Bruker AVANCE III 600; HF预处理 | `source: {file: "zhao2024.md", page: 2, quote: "solid-state 13C nuclear magnetic resonance (13C NMR) analysis was conducted"}` |
| 土壤理化 | pH, 容重, 质地(砂/粉/粘), 矿物元素(SiO2/Al2O3/CaO/Na2O/K2O/Fe2O3/MgO), Si/Al, CIA | — | `source: {file: "zhao2024.md", page: 2, quote: "The soil physiochemical properties included soil pH, bulk density, soil texture... and mineral elemental contents"}` |
| 气象/火/微生物 | MAT, MAP; Fire5km/10km/20km(10年); 细菌和真菌丰富度/Simpson/Shannon/Chao | 气象: 国家青藏高原数据中心; 火: NASA FIRMS | `source: {file: "zhao2024.md", page: 3, quote: "Meteorological conditions... wildfire history... and microbial diversity"}` |

## 3. Experimental Design

### 全国采样
- **68个中国森林点**, 2019-2020, 覆盖不同气候/纬度带
- 表层(0-5cm SL)和亚表层(5-10cm SSL)
- 森林类型: 针叶/阔叶/混交

### ML建模管线
- **算法**: LR(多元线性回归), RF(随机森林), SVR(支持向量回归)
- **特征**: 35个初始特征→排除Chao指数(共线性)→33个特征
- **预处理**: SVR用StandardScaler; 训练/测试=80%/20%
- **调参**: 网格搜索+10折交叉验证
- **评估**: R², MAE, RMSE
- **可解释性**: SHAP (SHapley Additive exPlanations); 敏感性分析(逐类别排除)

**Source:**
- `source: {file: "zhao2024.md", page: 3, quote: "Multiple linear regression (LR), random forest regression (RF), and support vector machine regression (SVR) were the three classic algorithms"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| RF/LR/SVR | BC含量预测 | Python 3.9.12; scikit-learn + shap包; 网格搜索10折CV | `source: {file: "zhao2024.md", page: 3, quote: "We used the grid-search technique to perform the hyperparameter optimization (including K-fold cross-validation, K = 10)"}` |
| SHAP | 特征重要性+方向性 | mean absolute Shapley value | `source: {file: "zhao2024.md", page: 3, quote: "we employed the SHapley Additive exPlanations (SHAP) approach to evaluate the feature importance"}` |
| 敏感性分析 | 验证关键特征类别 | 逐类别排除后模型性能下降幅度 | `source: {file: "zhao2024.md", page: 3, quote: "models were reconstructed by sequentially excluding each category of features"}` |
| Paired t-test | 表层vs亚表层差异 | P<0.05 | `source: {file: "zhao2024.md", page: 4, quote: "paired t-test, p < 0.05"}` |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 箱线图+地图 | BC含量/BC/SOC/B6CA/B5CA的空间分布和深度对比 | 全国地图标记68点; SL vs SSL配对箱线 |
| Fig. 2 | Spearman热图 | BC参数与所有环境因子的相关性矩阵 | 颜色渐变(r值); 星号标记显著性 |
| Fig. 3 | 柱形图+SHAP summary | 三模型R²比较; SHAP特征重要性排序+方向 | RF最优; SOM性质>50%贡献; MAT为负因子 |
| Fig. 4 | 散点图+敏感性 | 简化模型(仅SOM+气象)预测性能; 逐类排除的ΔR² | 模块化模型比较 |

## 6. Result Phrasing

### 关键结论句式
- **SOM主导**: "SOM properties were the most critical in predicting BC, complemented by the negative impact of mean annual temperature and alkaline mineral composition."
  - `source: {file: "zhao2024.md", page: 1, quote: "SOM properties were the most critical in predicting BC, complemented by the negative impact of mean annual temperature"}`
- **高缩合度BC更可预测**: "The superior prediction accuracy for BC with higher condensed aromaticity (more B6CA and B5CA) likely results from its simpler sources and greater resistance to transformation."
- **ML前景**: "This study introduces an effective ML model for predicting and interpreting soil BC inventory to better understand BC cycling."

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| bpca_black_carbon_rules.yaml | BPCA定量 | aligned | 65% HNO3, 170°C, 8h; HPLC-DAD; ×2.27; B6CA/B5CA缩合度 | — |
| statistical_decision_tree.yaml | 机器学习(RF+SVR+LR) | **新增** | 课题组首次使用ML预测BC; 包含完整管线: 特征选择→网格搜索10折CV→SHAP→敏感性分析 | **Proposal**: 将RF+SHAP+敏感性分析作为workflow中"多变量预测建模"的推荐标准管线 |
| statistical_decision_tree.yaml | SHAP可解释性 | **新增** | 课题组首次使用SHAP进行特征重要性解释 | **Proposal**: 统计决策树增加"ML模型可解释性"模块——SHAP提供特征贡献方向和大小, 优于传统RF变量重要性 |
| literature_method_bank.md | 全国森林土壤BC数据库 | **新增** | 68点×2层, 35个环境变量 | 可作为中国森林BC基线数据 |
