---
short_id: du2024
batch: 1
citation: "Du P, Tang K, Yang B, Mo X, Wang J (2024) Environ. Sci. Technol. 58, 5856-5865. Reassessing the Quantum Yield and Reactivity of Triplet-State Dissolved Organic Matter via Global Kinetic Modeling"
type: original
agents_invoked: []
extracted_at: 2026-05-04
---

# literature_card_du2024 — 3DOM* 全局动力学 × Model-1/2/3对比

## 1. Research Question

### 核心问题
传统局部拟合方法（Model-1/2）在量化三重态溶解有机质（3DOM*）的量子产率（Φ3DOM*）和反应活性（k3DOM*,TMP）时存在哪些系统误差？全局动力学模型（Model-3）能否提供更准确的参数估计？

### 子问题
1. 局部拟合（忽略/考虑1O2贡献）与全局拟合在R3DOM*和k3DOM*,TMP估计上的差异
2. 稳态假设的适用范围和失效条件（高[TMP]0、长反应时间、高活性DOM）
3. 不同DOM类型（土壤DOM: DOM50/DOM250/DOM400 vs 水体DOM: SRFA）的3DOM*光化学反应性差异
4. PPRI（3DOM*、1O2、·OH）的实时浓度变化和相对贡献

**Source:**
- `source: {file: "du2024.md", page: 1, quote: "current 3DOM* quantification methods require multiple fitting steps and rely on steady-state approximations under stringent application criteria, which may introduce certain inaccuracies"}`
- `source: {file: "du2024.md", page: 1, quote: "we developed a global kinetic model to simulate the reaction kinetics of the hv/DOM system"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| DOM光学参数 | UV-vis吸收光谱(290-400 nm) | 用于计算Rabs和光吸收分数a | `source: {file: "du2024.md", page: 2, quote: "The ultraviolet−visible absorption spectra of four DOM samples are shown in Figure S4"}` |
| 探针浓度 | TMP, FFA, TPA, hTPA | TMP(50-800 µM)用于3DOM*; FFA用于1O2; TPA/hTPA用于·OH | `source: {file: "du2024.md", page: 2, quote: "The initial concentration of TMP was set as 50, 100, 200, 500, and 800 μM"}` |
| 光化学参数 | 光子通量率(2.13×10−8 mol-photons cm−2 s−1), 有效光程l(2.36 cm) | USB-2000+光谱辐射计; 290 nm截止滤光片模拟太阳光 | `source: {file: "du2024.md", page: 2, quote: "The photon fluence rate at the tube surface was measured to be 2.13 × 10−8 mol-photons cm−2 s−1"}` |
| 3DOM*参数 | R3DOM*(M s−1), k3DOM*,TMP(M−1 s−1), Φ3DOM*(%) | 三种模型分别估计 | `source: {file: "du2024.md", page: 3, quote: "The outputs comprised the shared parameters R3DOM* and k3DOM*,TMP across different conditions"}` |
| PPRI贡献 | 3DOM*(~76%), 1O2(~24%), ·OH(<0.2%) | 基于k[PPRI][TMP]计算 | `source: {file: "du2024.md", page: 5, quote: "3DOM* and 1O2 are the predominant PPRIs, contributing approximately 76% and 24% to TMP degradation"}` |
| 模型精度 | R2, RMSE, SD, log likelihood, sensitivity S | 10%偏差范围确定参数不确定性 | `source: {file: "du2024.md", page: 3, quote: "Model accuracy and sensitivity were analyzed in terms of the correlation coefficient (R2), root-mean-square error (RMSE)"}` |

## 3. Experimental Design

### 光降解实验
- **DOM样品**: 3个土壤DOM(DOM50, DOM250, DOM400——分别对应50/250/400°C加热森林土壤) + SRFA(2S101F)
- **反应体系**: 30 mL, 10 mM PB pH 6.0, 10 mg-C/L DOM, TMP 50-800 µM
- **光源**: 800 W氙灯, 290 nm截止滤光片, 室温, 循环冷却
- **采样**: 定时取样分析TMP残余浓度

### 三种动力学模型
- **Model-1**: 局部拟合, 仅考虑3DOM*贡献, 忽略1O2和·OH; 1/kTMP vs [TMP]0线性拟合
- **Model-2**: 局部拟合, 考虑3DOM*+1O2贡献, 忽略·OH; 需额外11步计算[1O2]ss
- **Model-3**: 全局动力学模型, 同时考虑3DOM*+1O2+·OH+直接光解; ODE15s求解微分方程组; 单步拟合全部数据

### 关键假设与参数
- kO2(3DOM*与O2的二级反应速率常数): (0.8-2.0)×10^9 M−1 s−1
- kd,3DOM*(O2无关弛豫速率): (0.5-1.4)×10^5 s−1
- 总猝灭速率常数(kO2[O2]+kd,3DOM*): 均值4.0×10^5 s−1
- k1O2,TMP: 5.1×10^7 M−1 s−1; k·OH,TMP: 2.8×10^9 M−1 s−1
- k·OH,DOM: 3.3×10^4 L mg-C−1 s−1

**Source:**
- `source: {file: "du2024.md", page: 2, quote: "Three DOM samples were extracted from forest soils heated to 50, 250, and 400 °C (denoted as DOM50, DOM250, and DOM400, respectively)"}`
- `source: {file: "du2024.md", page: 3, quote: "the kinetic equations for each participating species can be derived in Model-3. These equations were then solved via least-squares nonlinear regression with a constant error model, using the stiff differential-equations solver ODE15s implemented in MATLAB R2023a"}`

## 4. Statistical Methods

| 方法 | 用途 | 软件/参数 | 来源标注 |
|-----|------|----------|---------|
| 最小二乘非线性回归 | 全局拟合TMP降解动力学数据 | MATLAB R2023a, ODE15s求解器, 常数误差模型 | `source: {file: "du2024.md", page: 3, quote: "solved via least-squares nonlinear regression with a constant error model, using the stiff differential-equations solver ODE15s"}` |
| 线性回归(局部拟合) | Model-1/2: 1/kTMP vs [TMP]0的斜率和截距 | R2>0.95, p<0.01 | `source: {file: "du2024.md", page: 4, quote: "R3DOM* and k3DOM*,TMP can be calculated based on the slope and intercept of the linear plots of 1/kTMP vs [TMP]0 (Figure 1b, R2 > 0.95, p < 0.01)"}` |
| 模型精度评估 | 比较三种模型的拟合质量 | R2, RMSE, SD, log likelihood | `source: {file: "du2024.md", page: 3, quote: "Model accuracy and sensitivity were analyzed in terms of the correlation coefficient (R2), root-mean-square error (RMSE)"}` |
| 敏感性分析 | 评估各基元反应对主要物种演化的重要性 | 总体S值排序 | `source: {file: "du2024.md", page: 5, quote: "a sensitivity analysis was conducted based on the available elementary reaction pathways and parameters"}` |
| 残差分析 | 验证模型系统偏差 | 残差=模型预测−实验数据 | `source: {file: "du2024.md", page: 6, quote: "The positive bias of residuals for Model-1 and Model-2 is attributed to their overestimation of TMP degradation rate"}` |
| 交叉验证 | DMOP作为第二探针验证结论 | 结论与TMP一致 | `source: {file: "du2024.md", page: 6, quote: "Another probe chemical, DMOP, was also used for cross-system validation"}` |

### 统计呈现方式
- 参数以"均值 ± 标准偏差"呈现
- 最优参数范围: 最小RMSE值的±10%偏差
- 每个数据集70个数据点(n=70)

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 散点+拟合线, 2子图(a-b) | DOM50中TMP光降解动力学及Model-1线性拟合 | (a) ln(Ct/C0) vs time, 不同[TMP]0; (b) 1/kTMP vs [TMP]0线性关系 |
| Fig. 2 | 柱形图+散点, 2子图(a-b) | Model-2中1O2对TMP降解的贡献 | (a) kobs及各[TMP]0下1O2贡献比例f1O2(16.2-22.4%); (b) 1/(kTMP−k1O2,TMP[1O2]ss) vs [TMP]0 |
| Fig. 3 | 散点+拟合线, 2子图(a-b) | Model-3预测与实验数据对比 | (a) 不同[TMP]0下TMP降解曲线; (b) [TMP]0=800 µM时3DOM*/1O2/·OH的相对贡献(76%/24%/<0.2%) |
| Fig. 4 | 多子图(a-d) | 三种模型性能对比(DOM50) | (a-c) 实验vs预测; (d) RMSE等值线图, 白点标记三模型参数位置; Model-3 RMSE最低(0.52×10−5) |
| Fig. 5 | 折线图, 3子图(a-c) | DOM400/[TMP]0=800 µM下PPRI暴露量∫[PPRI]dt随时间演化 | Model-1/2预测线性增长(稳态假设); Model-3预测非线性增长(PPRI浓度实时变化) |

### 表格
- Table 1: 基元反应路径和速率常数(DOM50/TMP体系)
- Table 2: 三种模型对4种DOM的拟合结果汇总(R3DOM*, k3DOM*,TMP, Φ3DOM*, R2, RMSE, SD, log likelihood, n=70)
- Table S6 (SI): PPRI实时浓度预测(反应前后相对变化: 3DOM* +17.3%, 1O2 +3.8%, ·OH +27.8%)
- Table S7 (SI): 敏感性分析S值排序
- Table S8 (SI): 不同kO2[O2]+kd,3DOM*值对参数的影响
- Table S9 (SI): DMOP交叉验证结果

## 6. Result Phrasing

### 关键结论句式
- **全局模型优势**: "Model-3 consistently displayed a lower quantum yield and higher reactivity than those in local regression models, indicating that the generation and reactivity of 3DOM* have often been overestimated and underestimated, respectively."
  - `source: {file: "du2024.md", page: 1, quote: "3DOM* in the global kinetic model consistently displayed a lower quantum yield and higher reactivity than those in local regression models"}`
- **具体偏差**: "The calculated Φ3DOM* for DOM50 in Model-1 (2.23%) is approximately twice that in Model-3 (1.14%)... the obtained k3DOM*,TMP is about half of that in Model-3 (3.35 × 108 vs 5.78 × 108 M−1 s−1)."
  - `source: {file: "du2024.md", page: 6, quote: "the calculated Φ3DOM* for DOM50 in Model-1 (2.23%) is approximately twice that in Model-3 (1.14%)"}`
- **稳态假设失效**: "the concentrations of PPRIs in the hv/DOM/TMP system may increase significantly rather than remain unchanged."
  - `source: {file: "du2024.md", page: 5, quote: "the concentrations of PPRIs in the hv/DOM/TMP system may increase significantly rather than remain unchanged"}`
- **DOM类型差异**: "SRFA shows lower Φ3DOM* than other three soil-sourced DOM samples... Φ3DOM* and k3DOM*,TMP increase with the sample preparation temperature among soil-sourced DOM samples."
  - `source: {file: "du2024.md", page: 6, quote: "SRFA shows lower Φ3DOM* than other three soil-sourced DOM samples"}`
- **环境影响**: "using either Model-1 or Model-2 might lead to underestimating the half-lives of aquatic contaminants and exaggerating the role of 3DOM* in photochemical transformation."
  - `source: {file: "du2024.md", page: 7, quote: "using either Model-1 or Model-2 might lead to underestimating the half-lives of aquatic contaminants and exaggerating the role of 3DOM*"}`

### 模型比较表达
- 使用"significantly different from""approximately twice/half""0.7 times"等量化比较
- 使用"overestimated by about 2 and 1.4 folds"表达倍数偏差
- 使用"is expected to outperform""can remain effective under"限定模型适用范围

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| dom_optics_rules.yaml | UV-vis吸收用于光化学计算 | 新增 | 本文展示了从UV-vis吸收光谱计算Rabs和a分数的方法 | **Proposal**: 在dom_optics_rules.yaml中增加光化学计算模块——从吸收光谱到光子吸收率Rabs和量子产率Φ的计算流程 |
| statistical_decision_tree.yaml | 全局vs局部动力学拟合 | 新增 | 传统统计决策树未涵盖动力学模型选择 | **Proposal**: 新增"光化学动力学建模"分支——当研究PPRIs时, 全局拟合(Model-3)优于多步局部拟合(Model-1/2), 尤其在宽探针浓度范围、长反应时间、高DOM光活性条件下 |
| statistical_decision_tree.yaml | 敏感性分析 | 新增 | 基于S值排序识别关键反应路径 | **Proposal**: 将"敏感性分析(Sensitivity Analysis)"纳入统计工具箱, 用于复杂动力学模型的关键参数识别 |
| statistical_decision_tree.yaml | 模型诊断指标 | 新增 | R2+RMSE+SD+log likelihood多指标联合评估 | **Proposal**: 统计决策树增加"模型选择"子模块, 强调单一R2的局限性, 推荐使用RMSE+残差分析+log likelihood联合评估 |
| fticr_rules.yaml | 本文未使用FT-ICR | N/A | 纯光化学动力学方法学研究 | — |
| literature_method_bank.md | 3DOM*定量方法 | 新增 | TMP探针法+全局动力学模型; Φ3DOM*范围0.83-1.97%(Model-3) | **Proposal**: 收录三种3DOM*定量模型的适用条件和系统偏差——Model-1(最简单但高估Φ低估k)、Model-2(中等复杂度)、Model-3(最准确但需ODE求解) |
| literature_method_bank.md | 探针浓度设计 | 新增 | 50-800 µM TMP, 覆盖5个数量级 | 但需注意稳态假设在高[TMP]0时失效; 建议workflow中设置探针浓度上限提醒 |
| plot_style.yaml | 模型预测vs实验数据图 | 新增 | 散点+1:1线+残差图的三联呈现 | **Proposal**: 收录"模型验证图"模板——(a)时间序列预测, (b)预测vs观测, (c)残差分布 |

### 本卡独有/值得收录的方法
1. **全局动力学建模框架**: 通过ODE系统同时拟合多条件下全部数据, 避免多步局部拟合的误差传播; 可推广至其他多参数光化学体系
2. **PPRI实时浓度追踪**: 挑战了传统稳态假设, 证明PPRI浓度在反应过程中可增加3-28%(取决于物种和条件)
3. **多模型比较诊断体系**: R2+RMSE+SD+log likelihood+残差分析+敏感性分析+交叉验证(DMOP)的七维模型评估框架
4. **"稳态失效条件"判定**: [TMP]0>200 µM、长反应时间、高DOM光活性时, 传统Model-1/2的系统偏差显著增大