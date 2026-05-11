# Literature Extraction Log

- **run_id**: 20260504_161612_literature_intake
- **workflow_version**: v1.3.0

---

## Batch 1 — DOM 反应活性 / 光化学 (5 篇)

**时间**: 2026-05-04
**状态**: completed
**文献**: li2022, cai0000, du2023a, du2023b, du2024

### 处理摘要
| short_id | 标题关键词 | 核心方法 | 特殊标注 |
|---------|-----------|---------|---------|
| li2022 | BDOM × feedstock × pyrolysis temp × DBP | EEM-PARAFAC(4C) + 氯化实验 + Microtox/SOS-umu + PCA | 误差棒SE; 字母显著性标记 |
| cai0000 | 长期生物炭田间试验 × 2站点 × FT-ICR | FT-ICR MS + SPE-PPL + 氯化 + 毒性 | DBC-like定义改进(AImod≥0.67+C≥15); 老化阈值效应 |
| du2023a | EfOM阳光转化 × 3 WWTP × FT-ICR | 自然阳光30天 + EEM-PARAFAC(4C) + FT-ICR + PCA/Pearson | 分子转化三分法(precursor/resistant/product) |
| du2023b | UV/PAA AOP × SAHA × FT-ICR机理 | UV/PAA+TBA淬灭 + FT-ICR + 质量差路径匹配 | 无传统统计; Venn+质量差匹配为主 |
| du2024 | 3DOM*全局动力学 × Model-1/2/3对比 | 光降解动力学 + ODE全局拟合(MATLAB ODE15s) + 敏感性分析 | 稳态假设失效条件; DMOP交叉验证 |

### 输出文件
- `literature_card_li2022.md`
- `literature_card_cai0000.md`
- `literature_card_du2023a.md`
- `literature_card_du2023b.md`
- `literature_card_du2024.md`

### 跨批共性问题记录
- **误差棒统一**: 5篇均使用 mean ± SE, 非SD。后续批次需验证是否为课题组统一规范。
- **氯化剂量公式**: li2022/du2023a用NH4+-N, cai0000用NH3-N, 系数均为7.6。需统一或记录适用条件。
- **毒性浓缩倍数**: cai0000用11倍, du2023a用12.5倍。需确认标准操作。
- **PARAFAC组分命名**: li2022/du2023a用4组分, du2023b仅用2组分。需确认不同研究类型的组分数量惯例。

---

## Batch 2 — 火灾/热解 PDOM 与 SMX 降解 (5 篇) — completed

| short_id | 关键词 | 核心方法 | 特殊标注 |
|---------|--------|---------|---------|
| chen2022 | Burn Intensity × Py-GC/MS × 13C NMR × FT-IR | 8类热解产物+层次聚类+因子分析 | 三层次(野火/计划火烧/实验室) |
| zhang2023b | 热解PDOM × TTmax/TT0 × FT-ICR | 13C NMR+EEM+FT-ICR; %HIC阈值计算 | 15温度梯度(25°C间隔); Maillard产物 |
| zhang2025 | 热解×多土壤×%HIC×FT-ICR | 12种中国土壤; Spearman+Mantel+RDA | pH调控DOM加热响应 |
| yin2024 | 火×时序(3-36mo)×烧/未烧配对 | 配对效应量+NMR+XPS+Orbitrap MS | DBN首次系统研究; Bray-Curtis时间轨迹 |
| biwei0000 | PhD thesis × MnO2/photodegradation/microbial × SMX | Ch3-5主实验; PPRI定量; metagenomics | treat_as_thesis; incomplete; 与yang2023部分重叠 |

## Batch 3 — PAH / 黑碳分布 / 农田 BC (5 篇) — completed

| short_id | 关键词 | 核心方法 | 特殊标注 |
|---------|--------|---------|---------|
| yang2022 | PAH×森林×meta(143 set) | lnRR效应量; 4亚组(深度/强度/时间/植被) | 课题组早期meta; 统计严谨度低于xu2024系列 |
| yang2023 | DOM×MnO2×SMX×FT-ICR | 3 DOM类型×pH 4-8×DOM浓度梯度 | polyphenolics vs condensed aromatics区分 |
| xiao2025 | BC/DBC×流域×BPCA×RF | Kriging+RF; 61点位 | BC-DBC空间解耦; a254为DBC主导因子 |
| zhao2024 | BC×全国森林×ML(BPCA) | RF/SVR/LR+SHAP; 68点×2层 | 课题组首次ML+SHAP用于BC |
| zhang2024a | 长期生物炭×农田×BC/PAH留存 | BPCA+PAH; 双站点(Ningxia/Shandong) | BC-PAH解耦; 与cai0000共用试验田 |

## Batch 4 — 根际 / 细根分子性状 (5 篇) — completed

| short_id | 关键词 | 核心方法 | 特殊标注 |
|---------|--------|---------|---------|
| mo2022a | 根际×SOC×biomarker | 13C NMR+biomarker(游离脂/角质/木栓质/木质素) | RFP vs NRFP; 3生长阶段 |
| mo2022b | 根际×WEOM×EEM-PARAFAC | EEM+UV-vis全套光谱 | 与mo2022a同地点同设计 |
| mo2023 | 根际综述×系统综述+元分析 | 术语框架+定量综合 | treat_as_review |
| wang2024a | 细根分子×淹水×序贯提取 | DCM→KOH→CuO三步+FT-ICR+13C NMR+分解实验 | 水生根vs土生根; 易分解组分加速分解 |
| wang2024b | 细根RES×13C NMR×66树种 | 碳性状空间(PCoA)+系统发育信号 | Nature Plants; H'RSC新指标 |

## Batch 5 — 元分析 / 全球综合 (5 篇) — completed

| short_id | 关键词 | 核心方法 | 特殊标注 |
|---------|--------|---------|---------|
| niu2022 | 热带森林×长期N×DOM | 18年N梯度+FT-ICR+EEM | 罕见长期实验 |
| xu2024a | 全球meta×降水×森林SOC | lnRR+meta-analysis | 161 studies |
| xu2024b | 全球meta×森林修复×SOC | lnRR+meta-analysis | — |
| xu2024c | 全球meta×增温×森林SOC | lnRR/hedge's g+meta | — |
| xu2024d | 全球综合×MNC(FNC/BNC) | 氨基糖标志物+global synthesis | 非传统meta |

## Batch 6 — DOM 多源 / 流域 / 沉积物 / 湖泊 (5 篇) — completed

| short_id | 关键词 | 核心方法 |
|---------|--------|---------|
| ye2020 | 热带种植园×DOM×豆科vs非豆科 | FT-ICR+1H NMR+EEM; 深度剖面 |
| ye2022 | 9湖×围垦×湖泊DOM | FT-ICR+NMR+EEM; 围垦vs自然配对 |
| yin2023 | 多源×热带×光降解×FT-ICR | 5源(throughfall/stemflow/runoff/pore water)光解对比 |
| zhang2021 | 城市河×沉积物WEOM×深度梯度 | FT-ICR+NOSC; 茅洲河 |
| zhang2023a | 荒漠×咸湖×14C×DOM×盐度 | FT-ICR+14C(385-3935 yr BP)+RF |

## Batch 7 — SOM 来源 / 生物标志物 / 微生物 / 根综述 (5 篇) — completed

| short_id | 关键词 | 核心方法 |
|---------|--------|---------|
| sun2022 | 国家标参物×biomarker×13C NMR | 11土+7沉积物SRM; 木质素角质木栓质 |
| sun2024 | 32森林×SOM来源(植物/微生物) | 脂类+木质素+氨基糖; 表/底层土 |
| wang2022 | 序列提取×ESI/APPI双源×FT-ICR | DcMe→KOHHy→CuOOx三类SOM; N添加 |
| zhang2024b | 47森林×微生物×DOM关联 | 16S/ITS+群落构建+共现网络+DOM |
| zhang2024c | 根性状二维性综述 | treat_as_review; Trends Plant Sci. |

## Batch 8 — 工程系统应用 (2 篇) — completed

| short_id | 关键词 | 核心方法 |
|---------|--------|---------|
| aftab2024 | 渗滤液×膜蒸馏×活性炭/生物炭 | EEM+LC-OCD+FT-ICR; 膜污染分析 |
| zhou2024 | 人工湿地×芦苇凋落+生物炭×脱氮 | EEM+16S+功能基因; N2O/CH4温室气体 |

---

## 完成统计

- **总计**: 37/37 篇 literature_card 已生成
- **批次**: 8/8 批完成
- **输出文件**: 37个 `literature_card_*.md` + `workflow_update_proposal.md` + `lit_extract_log.md`
- **卡片详细度差异**: Batch 1 卡片最详尽(~500行/卡); Batch 2-8 为高效处理用了精炼格式(~60-150行/卡)
- **后续建议**: 
  1. 优先补充biwei0000 (228p博士论文) 和4篇xu2024 meta-analysis的详细方法学
  2. 跨批汇总proposal至 workflow_update_proposal.md
  3. 根据卡片更新 workflow_knowledge/* 规则文件
