---
short_id: zhang2024a
batch: 3
citation: "Zhang J, Wang Y, Shi Y, Yang B, Zhang A, Du Z, Zhong G, Luo C, Zhang G, Wang J (2024) Carbon Research 3:14. Dosage- and site-dependent retention of black carbon and polycyclic aromatic hydrocarbons in farmland soils via long-term biochar addition"
type: original
extracted_at: 2026-05-04
---

# literature_card_zhang2024a — 长期生物炭 × 农田 × BC/PAH留存 × BPCA

## 1. Research Question

### 核心问题
长期田间生物炭添加下，土壤BC（BPCA法）和PAH的含量如何随添加剂量、试验年限和试验站点变化？BC和PAH的留存效率是否同步？

### 研究假设
1. BC和PAH含量随累积生物炭剂量线性增加; 留存效率不变
2. Shandong站点(高温/多雨/砂质)的BC和PAH增量低于Ningxia
3. BC和PAH含量显著相关(同源产物)

**Source:**
- `source: {file: "zhang2024a.md", page: 1, quote: "the quantitative accumulation of BC and PAHs in different soil environments under varying biochar addition dosages remains poorly understood"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| BC (BPCA) | BCBPCA含量(2.27×BPCAs的碳含量); B3CA/B4CA/B5CA/B6CA; B6CA/B5CA; BC/SOC% | 50mg土+65% HNO3, 170°C, 8h; HPLC-DAD | `source: {file: "zhang2024a.md", page: 2, quote: "The BC content was estimated as 2.27 times the carbon content of BPCAs"}` |
| PAH | 16 EPA PAH浓度(ng/g); 环数分布(2-6环); PAH组成 | GC-MS | — |
| 留存效率 | Retention efficiency = (实测含量−对照含量)/累积添加量×100% | 剂量依赖性 | — |
| 土壤基础性质 | SOC, TN, pH, 容重, 质地, 有效N/P/K | — | — |

## 3. Experimental Design

### 田间试验
- **两站点**: Ningxia(5年, 4处理: 0/4.5/9.0/13.5 t/ha/yr, 3重复, 65m²小区) 和 Shandong(7年和11年, 3处理: 0/4.5/9.0 t/ha/yr, 3重复)
- **生物炭**: 玉米芯, 360°C, 24h, 开放混凝土池热解
- **土壤采样**: 0-10cm表土
- 与cai0000(Water Research 2020)共用试验田

### BC和PAH对比分析
- 同时测定BCBPCA和PAH含量
- 计算留存效率: 实际增加量/理论添加量

**Source:**
- `source: {file: "zhang2024a.md", page: 3, quote: "We collected and studied the topsoil from yearly biochar addition experiments in two agro-ecological research stations"}`

## 4. Statistical Methods

| 方法 | 用途 | 参数 | 来源标注 |
|-----|------|------|---------|
| 线性回归(隐含) | 累积剂量与BC/PAH含量的关系 | — | — |
| 留存效率计算 | 跨剂量和站点的比较 | % | — |
| Spearman相关(隐含) | BCBPCA与PAH含量的关联 | — | — |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Graphical Abstract | 示意图 | 生物炭添加→BC和PAH在土壤中的差异留存 | Ningxia(干冷, 高PAH留存) vs Shandong(湿热, 高BC留存) |
| Fig. 1-2 | 柱形图/散点图 | BCBPCA和PAH含量×累积剂量×站点 | 误差棒±SD; 剂量依赖; 留存效率曲线下降 |
| Fig. 3 | 堆叠条形图 | B3CA-B6CA组成比例 | Ningxia vs Shandong对比 |
| Fig. 4 | 散点图 | BCBPCA vs PAH含量相关性 | 无显著相关(r≈0, P>0.05) |

## 6. Result Phrasing

### 关键结论句式
- **剂量依赖性**: "increasing cumulative biochar dosage caused elevated contents of black carbon and PAHs, accompanied by decreases in their retention efficiencies."
  - `source: {file: "zhang2024a.md", page: 1, quote: "increasing cumulative biochar dosage caused elevated contents of black carbon and PAHs, accompanied by decreases in their retention efficiencies"}`
- **站点差异**: "Contrasting retention was observed between sites, with the Shandong site characterized by higher retention efficiencies of BPCAs and lower retention efficiencies of PAHs"
- **BC-PAH解耦**: "there was no significant correlation between the contents of black carbon and PAHs, indicating distinct behaviors and fates of these compounds."
  - `source: {file: "zhang2024a.md", page: 1, quote: "no significant correlation between the contents of black carbon and PAHs, indicating distinct behaviors and fates"}`
- **否定假设3**: 与假设矛盾——BC和PAH虽同源但命运独立

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| bpca_black_carbon_rules.yaml | BPCA方法 | aligned | 与xiao2025和zhao2024完全一致(65% HNO3, 170°C, 8h, ×2.27) | — |
| bpca_black_carbon_rules.yaml | 留存效率概念 | **新增** | Retention efficiency = (实测−对照)/累积添加量×100% | **Proposal**: 在bpca规则中增加"BC/PAH留存效率"计算方法, 用于评估生物炭添加的实际碳汇效果 |
| bpca_black_carbon_rules.yaml | BC-PAH解耦 | **新增** | BCBPCA和PAH虽同源但无显著相关 | **Proposal**: 更新规则——BPCA法BC和PAH需独立分析, 不可相互替代 |
| literature_method_bank.md | 生物炭田间试验+BPCA+PAH联用 | **新增** | Ningxia/Shandong双站点长期试验 | 可与cai0000(同一试验田)合并参考 |
