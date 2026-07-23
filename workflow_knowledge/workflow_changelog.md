# workflow_changelog.md — envsci_workflow 多 Agent 体系变更日志
# ============================================================
# 每次修改 workflow_knowledge/*.yaml 或 agent 契约文件,
# 必须在本文件顶部追加一条记录,并升级 knowledge_version。
# Orchestrator Agent 在每次运行开始时读取本文件第一行的版本号,
# 写入 run_manifest.yaml 的 knowledge_version 字段。
# ============================================================

knowledge_version: v1.5.0
date: 2026-07-24

---

## v1.5.0 (2026-07-24)

### 决策树与实现对齐

- 修复 `statistical_decision_tree.yaml` 中无效的嵌套映射语法。
- 小样本两组改为置换检验 primary、Mann-Whitney sensitivity。
- 小样本多组改为学生化 Welch F 置换 primary、Kruskal-Wallis sensitivity。
- Welch ANOVA 改为仓库内实现，禁止失败后静默降级为普通 ANOVA。
- 零方差组和任一组 n<3 统一阻断推断并保留审计记录。

### 报告与多重校正

- 所有成功比较新增效应量、置信区间、自由度、决策路径和假设违背字段。
- Dunn 默认由 Bonferroni 改为 Holm，并保留未校正 p 值。
- 同一来源表内的 omnibus p 值新增 Holm 校正列 `p_adj`。
- 增加 PERMDISP、受限置换和超出自动决策范围设计的显式限制。

### Skill 与版本

- Python 包升级至 0.2.0，仓库发布版升级至 v1.2.0。
- Codex Skill 升级为有效的 frontmatter 结构，并增加 `agents/openai.yaml`。
- Skill 脚本同时支持安装版 `assets/envsci-workflow` 和仓库开发布局。

---

## v1.4.0 (2026-05-09)

### 新增
- **statistical_decision_tree.yaml** 样本量分层处理规则:
  - `defaults.sample_size_tiers`: 定义 4 层样本量阈值(adequate/moderate/small/insufficient)
  - `sample_size_stratification`: 按平行数量分层处理的核心章节
    - tier_1_adequate (n≥10): 标准流程,Shapiro/Bootstrap 均可信赖
    - tier_2_moderate (5≤n<10): Shapiro 效力不足,禁止仅凭 p 值切换路径;Bootstrap 限 BCa
    - tier_3_small (3≤n<5): Shapiro 完全不可靠,禁用为路径切换依据;优先置换检验/贝叶斯方法;
      必须报告效应量及 CI;建议稳健标准误或空间随机效应
    - tier_4_insufficient (n<3): 阻断分析,标记 insufficient_replicates
    - unequal_n_across_groups: 组间 n 差异>2 倍时的额外约束
  - `assumption_violation_behavior`: 新增 small_n_shapiro_fail / moderate_n_shapiro_fail,
    规定 n<5 与 5≤n<10 时正态性检验失败后的强制附加验证(Q-Q图+先验知识)
  - 新增决策路径:
    - `one_way__two_groups__small_n__permutation_test`: 两组小样本置换检验(精确或蒙特卡洛)
    - `one_way__multi_groups__small_n__welch_anova_with_permutation`: 多组小样本 Welch ANOVA + 置换 p 值
  - 版本号升级: decision_tree_version v1.3.0 → v1.4.0

### 约束与规则
- DA Agent 在 n<5 时禁止因 Shapiro-Wilk p 值自动切换非参数路径
- QA Agent 回放时必须核查 sample_size_tier 与 decision_path 的一致性
- Reporting Agent 在 Methods 段需明确报告每组 n、所属 tier、以及是否使用置换验证

---

## v1.3.0 (2026-05-04)

### 新增
- **workflow_knowledge/** 知识层完整初始化:
  - `variable_dictionary.yaml` — 跨表变量字典(63 个变量),含别名、精度、单位、CV 阈值
  - `statistical_decision_tree.yaml` — 统计方法自动选择决策树,对齐 auto_compare / two_way_anova / lmm
  - `dom_optics_rules.yaml` — DOM 光学/荧光/PARAFAC 计算规则,含 SUVA254–BIX 全公式
  - `fticr_rules.yaml` — FT-ICR MS 分子指标与 Van Krevelen 分类,含候选 island_of_stability 区域
  - `bpca_black_carbon_rules.yaml` — BPCA→BC/DBC 转换与派生比值,含 Glaser1998 / Wagner2017 双常数集
  - `plot_style.yaml` — 全局绘图样式(4 色浅色调色板、字体、figsize、显著性标注规范)
  - `manuscript_style.md` — 中文报告与英文 Results/Methods/Figure Caption 撰写规范
  - `literature_method_bank.md` — 20 条方法学文献卡片,与所有 rules.yaml 的 literature_basis 互链
  - `workflow_changelog.md` — 本文件

- **agents/** 多 Agent 协作体系初始化(5 Agent × 5 文件 = 25 个契约文件):
  - Orchestrator Agent: 任务调度、版本管理、run_manifest.yaml 生成
  - Literature-to-Workflow Agent: 文献提取(literature_card + workflow_update_proposal)
  - Data Analysis Agent: 数据清洗、统计检验、多变量分析,强制复用 EnvSciPipeline 既有方法
  - Results QA & Figure Polish Agent: 统计-数据结构一致性、显著性一致性、plot_style 合规、Figure 打磨
  - Reporting Agent: 中文报告、英文 Results/Methods、Figure Caption,禁止编造未分析结论

### 与既有代码的整合
- Data Analysis Agent 的 `agent_prompt.md` 中新增"与既有代码的关系(强制)"章节,
  明确映射每个任务到 `EnvSciPipeline.run_*()` 方法,禁止重写 auto_compare/posthoc/plots。
- 所有 rules.yaml 中新增 `align_with` / `align_with_function` 字段,指向具体实现函数路径,
  确保知识层与代码层双向可追溯。
- plot_style.yaml 的 `default_palette` 与 `envsci_workflow.plots.theme.DEFAULT_PALETTE` 完全一致。

### 约束与规则
- Agent 间通过文件交接(handoff/<agent>/),禁止互相覆盖输出。
- 每次运行生成 `run_manifest.yaml`,记录所有 knowledge 文件 SHA-256。
- 文献提取保留 `source: {file, page, quote}` 三级来源。
- 数据分析结果保留 `function` 与 `parameters` 字段。
- Reporting Agent 必须基于 `evidence_map.json` 撰写,未验证句标注 `[UNVERIFIED]`。

---

## v0.9.0 → v1.2.x (既往版本,单模块时代)

### 背景
在 v1.3.0 引入多 Agent 体系之前,envsci_workflow 为单一 Python 包,
由用户直接调用 `EnvSciPipeline` 完成分析。此阶段的主要变更包括:

- **pipeline.py**: 建立 `EnvSciPipeline` 类,固化输出文件命名(00_loaded_tables.csv 至 24_shap__<c>.png)
- **stats.comparison**: 实现 `auto_compare` 自动检验选择逻辑(t/Welch/MWU/ANOVA/Welch ANOVA/Kruskal)
- **stats.posthoc**: 实现 Tukey HSD、Games-Howell、Dunn test 及 CLD 字母标记
- **modules.dom**: 实现 SUVA254、a350、E2/E3、SR、FI、HIX、BIX、SumFmax 计算
- **modules.fticr**: 实现 H/C、O/C、DBE、AImod、NOSC、VK class、sample summary
- **modules.bc_dbc**: 实现 BPCA→BC/DBC 转换(Glaser1998 常数集)、Wagner2017 DBC 回归
- **plots.theme**: 引入 4 色浅色调色板与中文字体回退
- **multivariate**: PCA、RDA、PERMANOVA、Mantel、Random Forest + SHAP 封装

### 升级到多 Agent 体系的原因
1. 单一 pipeline 的统计报告需要人工撰写,易遗漏方法参数。
2. 文献阅读与 workflow 更新之间缺乏结构化桥梁。
3. figure 打磨与统计核查由用户手动完成,一致性难以保证。
4. 需要可复现的审计链(run_manifest + analysis_summary + evidence_map)。

---

## 版本号规则

- **major**: 知识层架构变更(如新增 Agent 类型、修改 handoff 协议)
- **minor**: 规则内容变更(如新增 VK 类别、修改 CV 阈值)
- **patch**: 文本修正、示例更新、无关实现的拼写修复

升级时必须同时:
1. 修改本文件顶部的 `knowledge_version`
2. 在顶部追加变更记录
3. 确保所有引用本版本的 YAML 文件中的 `*_version` 字段同步
