# Brief — Literature Intake for envsci_workflow

## 用户请求

用户提供课题组(王俊坚/SUSTech 环境学院)近 5 年发表的 **41 篇 PDF 论文**(去重后 37 篇),要求将课题组成果系统性地拆解为 envsci_workflow 可消化的结构化知识:研究思路、数据类型、实验设计、统计方法、图表形式、结果表达方式。目标是反哺 `workflow_knowledge/*`(dom_optics_rules.yaml、fticr_rules.yaml、statistical_decision_tree.yaml、plot_style.yaml、literature_method_bank.md 等),让后续数据分析与报告撰写更贴近课题组已有范式。

## 处理范围

- **文献数**: 37 篇唯一文献(去重 4 篇,详见 `catalog.md`)
- **批次**: 8 批,每批 5 篇(除 Batch 8 为 2 篇),共 8 轮 Lit-to-Workflow 提取
- **批次主题**:
  - B1: DOM 反应活性 / 光化学 / DBP
  - B2: 火灾/热解 PDOM 与 SMX 降解(含 1 篇博论)
  - B3: PAH / 黑碳分布 / 农田 BC
  - B4: 根际 / 细根分子性状
  - B5: 元分析 / 全球综合
  - B6: DOM 多源 / 流域 / 沉积物 / 湖泊
  - B7: SOM 来源 / 生物标志物 / 微生物 / 根综述
  - B8: 工程系统应用

## 提取要求

- **6 维度均衡提取**: research_question / data_types / experimental_design / statistical_methods / figures / result_phrasing
- **来源标注**: 每条含 `source: {file, page, quote}`(quote ≤30 词,原文逐字)
- **工作流对照**: §7 逐项比对 `workflow_knowledge/*` 现状,标记 aligned / divergent,有优势方法才生成 proposal
- **引文语言**: 保留原文语种,描述字段用中文
- **标准模板**: 严格按照 `output_contract.md` 的 `literature_card_<short_id>.md` 骨架填写

## 特殊标注

### treat_as_thesis = true

- **biwei0000**: Yang Biwei (2023) PhD thesis, HKBU/SUSTech, 228 页。内容为"pyrogenic soil-derived DOM × SMX 三大降解途径(MnO2/photodegradation/microbial)",涉及多章节(相当于 3-4 篇研究论文合集)。
  - 卡片头部标记 `incomplete: true`
  - 提取聚焦**主实验章节**(摘要、Introduction 末段、Chapter 3/4/5 方法描述),不逐章展开
  - 提取的 statistical_methods 和 data_types 来自不同章节时,在 source 中用 `quote_combined` + `synthesized: true`,并在 notes 注明"方法散见多章节"
  - 若发现博论内容与课题组成已发表期刊论文(yang2023 等)重复,在 §7 偏差表中标注"与 yang2023 高度重叠,仅保留博论独有补充"

### treat_as_review = true

- **mo2023**: Geoderma 综述 + 元分析。重点提取"系统综述的数据合并与统计方法(meta-analysis)"以及"图表设计(sankey / forest plot / PRISMA / network meta-analysis 等)",弱化具体实验设计。
- **zhang2024c**: Trends Plant Sci. 综述。重点提取"图示逻辑",弱化统计方法。

### meta-analysis emphasis = true

以下 6 篇非严格 review 但核心方法为数据合并与效应量:

- **yang2022**: PAH 跨场地汇总(143 set)
- **niu2022**: 热带森林氮输入对 DOM 的影响
- **xu2024a**: 降水变化 × 森林 SOC(全球 meta)
- **xu2024b**: 森林修复 × SOC(全球 meta)
- **xu2024c**: 实验增温 × 森林 SOC(全球 meta)
- **xu2024d**: 森林 MNC(全球 synthesis)

- 提取时重点标注:
  - 数据来源与纳入排除标准
  - 效应量计算方式( Hedge's g / lnRR / 标准化均值差)
  - 发表偏倚检验(Egger / Begg / funnel plot)
  - 异质性分析(Q / I² / subgroup analysis)
  - 模型选择(fixed / random / mixed effects)
  - 可视化形式(forest plot / bubble plot / Egger's test)
  - 软件(R metafor / Comprehensive Meta-Analysis / Stata)
- 上述方法若与 `statistical_decision_tree.yaml` 中已有的 meta-analysis 模块冲突,按"越高精度/越严谨"的标准列入 proposal

## 与 workflow_knowledge 的对照规则

- **dom_optics_rules.yaml**: 涉及 EEM-PARAFAC / UV254 / a350 / SUVA254 / SR / FI / HIX / BIX / FmaxCi / ΣFmax 时,对照已有公式与仪器标定,偏差列入 proposal
- **fticr_rules.yaml**: 涉及 H/C、O/C、DBE、AImod、NOSC、CHO/CHON/CHOS/CHONS 分类、Van Krevelen 图时,对照规则偏差
- **bpca_black_carbon_rules.yaml**: 涉及 BPCA → BC/DBC、B6CA/B5CA、BC/SOC 时,对照偏差
- **statistical_decision_tree.yaml**: 涉及 ANOVA / Tukey / Dunn / Games-Howell / PERMANOVA / PCA / RDA / Mantel / RF + SHAP / meta-analysis 时,对照偏差
- **plot_style.yaml**: 涉及配色(4 色浅色调色板)、误差棒(SE vs SD)、ellipse 类型、显著性字母标记时,对照偏差
- **literature_method_bank.md**: 若文献方法已被记录,标记 `aligned_with_existing: true`;若未记录或冲突,列为候选 proposal

## 不提取/不关注的内容

- 纯模型方法推导(如 3DOM* 全局动力学的数学推导),仅提取"如何用"而非"为何推导"
- 课题组外部引用的文献综述(仅关注本文自己的实验与统计)
- 未实际测量的变量(不推测)

## 输出路径

- `runs/20260504_161612_literature_intake/literature_card_<short_id>.md`(每篇一份)
- `runs/20260504_161612_literature_intake/workflow_update_proposal.md`(8 批共用一份,按 batch 分组)
- `runs/20260504_161612_literature_intake/lit_extract_log.md`(每批完成后追加)
- `runs/20260504_161612_literature_intake/blocking_issues_for_lit.md`(仅阻塞时)
