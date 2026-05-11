# Data Analysis Checklist

每次唤起 Data Analysis Agent 时,**逐条**核对。任一不通过即不得交付给 Orchestrator。

## 阶段 0:接收任务

- [ ] 收到 Orchestrator 提供的 `runs/<run_id>/handoff/da/brief.md`
- [ ] 已读取 `project_config.yaml` 并理解 `experiment.factors`、`modules_enabled`、`stats_preferences`
- [ ] 已读取 `workflow_knowledge/*` 全部文件(规则与决策树)
- [ ] 实例化 `EnvSciPipeline` 时:
    - [ ] `data_dir = project_config.paths.data_dir`
    - [ ] `result_dir = results/<run_id>`(**必含 run_id 隔离**)
    - [ ] `group_col = experiment.factors[0].name`
    - [ ] `secondary_group_col = experiment.factors[1].name`(若 design==two_way)
    - [ ] `min_replicate = project_config.experiment.replicates_per_group`
- [ ] 设置随机种子 `numpy.random.seed(seed)` 与 `random.seed(seed)`,seed 取自 `project_config` 或默认 42

## 阶段 1:数据加载与一致性

- [ ] `EnvSciPipeline.load_all()` 返回非空 dict
- [ ] `metadata` 含 `SampleID` 列,无重复
- [ ] 启用模块的对应表存在(对照 `input_contract.md`)
- [ ] 各表 SampleID 集合**完全相等**;否则 block
- [ ] `00_loaded_tables.csv` 已写入

## 阶段 2:质控

- [ ] `EnvSciPipeline.run_qc()` 正常返回
- [ ] `tables/qc/` 子目录至少含 `replicate_count.csv` 与 `missing_summary.csv`
- [ ] 逐变量 CV 比 `variable_dictionary.yaml.cv_threshold` 大的样本-变量对已写入 `replicate_qc.csv`
- [ ] **未自动剔除**任何样本(即使 CV 极高也只标记)

## 阶段 3:描述 + 正态 + Levene

- [ ] `EnvSciPipeline.run_descriptive()` 返回非空表
- [ ] `01_descriptive_stats.csv` 与 `02_normality_levene.csv` 存在
- [ ] `analysis_summary.json.descriptive` 与 `assumption_tests` 已填充
- [ ] 每组 n<3 时跳过 Shapiro 并在日志说明

## 阶段 4:自动统计选择

- [ ] 调用 `EnvSciPipeline.run_group_comparison()`,**未**绕过 `auto_compare`
- [ ] 每个变量的检验记录:
    - [ ] `method`(具体到 Student/Welch/Mann-Whitney/ANOVA/Welch ANOVA/Kruskal-Wallis)
    - [ ] `decision_path`(走的 statistical_decision_tree 分支)
    - [ ] `params`(alpha、posthoc 名)
    - [ ] `assumption_violations`
    - [ ] `effect_size`(`stats_preferences.report_effect_size = true` 时)
    - [ ] `compact_letter_display`(多组场景必备)
- [ ] `03_group_comparison.csv` 与 `03b_posthoc.csv` 存在
- [ ] 双因素设计:`run_two_way_anova()` 调用,`04_two_way_anova.csv` 存在
- [ ] 重复测量/区组:`run_lmm()` 调用,`05_lmm__<value>.csv` 存在

## 阶段 5:模块专项

| 模块 | 已实现接口 | 必出文件 |
|------|-----------|---------|
| dom_optics | `EnvSciPipeline.run_dom_indices()` | `10_dom_indices.csv` |
| fticr | `EnvSciPipeline.run_fticr_indices()` | `11_fticr_formula_indices.csv`、`11b_fticr_sample_summary.csv`、`11_van_krevelen.png` |
| bc_dbc | `EnvSciPipeline.run_bc_dbc_indices()` | `12_bc_dbc_indices.csv` |

- [ ] 每个启用模块的产物文件存在且大小 > 0
- [ ] `module_indices.<m>.rules_version` 已记录(对应 `workflow_knowledge/<m>_rules.yaml` 的 SHA-256)
- [ ] 模块未启用时,`analysis_summary.json.module_indices` 中**不出现该键**(而不是写空值)

## 阶段 6:多变量 / ML

- [ ] `EnvSciPipeline.run_multivariate(target=brief.target_for_ml)` 调用
- [ ] PCA: `20_pca_scores.csv`、`20_pca_loadings.csv`、`20_pca_biplot.png` 存在
- [ ] PCA biplot ellipse 类型 = 当前 `plot_style.yaml.pca_ellipse`(Lit Agent 提案合并后可能为 ci95)
- [ ] 相关性:`21_correlation_r.csv`、`21_correlation_p.csv`、`21_corr_heatmap.png`
- [ ] PERMANOVA(若 group n≥2 且每组 ≥2):`22_permanova.csv`
- [ ] RF + SHAP(若 brief.target_for_ml 不为空):`23_*` 与 `24_*` 表/图

## 阶段 7:summary 与日志

- [ ] `analysis_summary.json` 顶层字段全部填写,语法合法 JSON
- [ ] 每个 `tests[*]` 含 `id`、`method`、`decision_path`、`p_value`、`result`、`software`
- [ ] `analysis_log.md` 含: 输入、加载、QC、描述、统计、模块、多变量、ML、警告、错误 共 10 段
- [ ] `analysis_summary.json.warnings` 列出小样本、缺失、降级
- [ ] 已生成 `results/<run_id>/reports/envsci_report.md`(pipeline 自带,作为 Reporting 参考)

## 阶段 8:边界自检

- [ ] 未写入 `workflow_knowledge/*`
- [ ] 未写入其他 Agent 的目录(literature_card_*、qc_report.md、figure_polish_log.md、report_zh.md 等)
- [ ] 未修改原始数据(`paths.data_dir/*` 时间戳与大小未变)
- [ ] 未自动决定剔除任何样本
- [ ] 未对 figure 作"美化"(只用 pipeline + theme 默认设置)

## 拒绝执行的情形

- 用户要求"做某种特殊检验"但该检验不在 `statistical_decision_tree.yaml` 中 → 转回 Orchestrator,要求走文献提案流程
- 用户要求 alpha 设置为 0.2 等极端值 → 在 `blocking_issues_for_da.md` 中说明,并要求确认
- `metadata.csv` 缺关键列(SampleID 或主分组列) → block
- 启用了 `microbiome` 但 `otu_table.csv` 缺失 → block
- 用户附加了一段"假设结果"要求按此画图 → 拒绝
- 用户要求跳过 QC 直接出统计 → 拒绝(QC 必跑)

## 永远不要做的事

- ❌ 重写 `auto_compare` / `tukey_hsd` 等已封装函数
- ❌ 把图当 final 图导出 — 始终保持 `polish_state = draft`
- ❌ 在分析过程中下载新数据或调用外部 API
- ❌ 复用旧 run_id 的产物覆盖本次 run_id
- ❌ 在 `analysis_summary.json` 中省略 `decision_path`
- ❌ 默默把 NA 替换为 0
