# Reporting Checklist

每次唤起 Reporting Agent 时,**逐条**核对。任一不通过即不得交付给 Orchestrator。

## 阶段 0:接收任务

- [ ] `qa_summary.json.blocked_for_reporting == false`
- [ ] `analysis_summary.json` 与 `qa_summary.json` 的 `run_id` 相同
- [ ] `qa_summary.json.analysis_summary_sha256` 校对通过(防止 DA 在 QA 之后被改)
- [ ] `manuscript_style.md`、`literature_method_bank.md`、`variable_dictionary.yaml` 已读取
- [ ] Lit 卡片(若有)已读取,只用作 phrasing 参考
- [ ] Orchestrator brief 中的 audience(internal/journal)与 target_journal 已明确

## 阶段 1:evidence map 预构建

- [ ] 遍历 `analysis_summary.json.tests[]`,把每个 test_id 对应的 (variable, group_var, method, p, posthoc, fig_id) 索引到内存
- [ ] 遍历 `module_indices`、`multivariate`、`machine_learning`,索引到内存
- [ ] 遍历 `qa_summary.json.polished_figures[]`,确认 polished 路径
- [ ] 任何 evidence map 中**未登记**的"事实"在写作时一律不允许出现

## 阶段 2:`report_zh.md`

- [ ] 9 节齐全,§9 列出 [UNVERIFIED] 或注明无
- [ ] 每节末尾(或文档末尾)的 `<!-- evidence_map -->` 注释完整,覆盖该节所有数值/显著性
- [ ] 数值单位与 `variable_dictionary.yaml.<var>.unit` 一致
- [ ] 数值精度与 `manuscript_style.md.precision` 一致
- [ ] §3 引用 `qc_report.md` 关键 issue,§7 引用 `qa_summary.json.publishability`
- [ ] 引用文献 phrasing 时,加 "参见 literature_card_*.md §X"
- [ ] 中文,无 emoji,无评价性形容词("非常显著"、"完美"等)

## 阶段 3:`results_en_draft.md`

- [ ] 章节顺序遵循 `manuscript_style.md.results_section_ordering`
- [ ] 每段引用具体 test_id / mv_id / module
- [ ] 数值精度与显著性表达符合规范(p<0.001 / p=0.012)
- [ ] **不**含讨论性 / 机制性语言
- [ ] **不**引用文献(只汇报本次数据)
- [ ] figure 引用使用 polished 版,Fig. 编号与 `figure_captions.md` 一致
- [ ] 末尾 evidence_map 注释完整

## 阶段 4:`methods_en.md`

- [ ] 软件 + 版本(scipy / statsmodels / pingouin / scikit-learn / envsci_workflow)
- [ ] α、Shapiro/Levene、t / Welch / MWU / ANOVA / Welch ANOVA / KW + 对应 posthoc 全部 covered
- [ ] 多重比较方法 = `project_config.stats_preferences.multiple_comparison`,文中明确
- [ ] 多变量:Hellinger 变换、PCA、距离 (Bray-Curtis)、PERMANOVA permutations、PERMDISP(若有)
- [ ] ML:n_trees、cv_folds、SHAP 用法
- [ ] 仪器型号(由 Lit Agent 卡片 / `variable_dictionary.yaml.<var>.instrument`)
- [ ] 平行样、随机化、blocking 描述完整
- [ ] **不**写 "auto_compare" 等代码词
- [ ] **不**省略实际选择的 path(eg "non-parametric tests when assumption violated" 必须**列举具体**)

## 阶段 5:`figure_captions.md`

- [ ] 每张 polished 图一段,顺序按论文结构
- [ ] 中英双语
- [ ] 含 n、误差棒类型、显著性符号或字母、α、检验名
- [ ] 含 panel 含义(若多 panel)
- [ ] 含 outlier flag 的 caption(从 `replicate_qc_decision.csv`)
- [ ] **不**含"This figure illustrates..."、"showing that..."等评论
- [ ] `source_fig_id` / `source_polished_path` / `data_origin` 三个机器字段齐全

## 阶段 6:evidence_map.json

- [ ] 4 个文档全部覆盖
- [ ] 每个声明性句子能映射到具体 test_id / mv_id / module / fig_id
- [ ] `unverified_statements` 列表(可空)
- [ ] 顶层 sha256 校对(`analysis_summary_sha256`、`qa_summary_sha256`)

## 阶段 7:[UNVERIFIED] 处理

- [ ] 任何无 evidence 支持的句子要么删除,要么标 `[UNVERIFIED]` 并在文末 `## ⚠ Unverified statements` 列出
- [ ] `reporting_log.md` 顶部明显汇报 [UNVERIFIED] 数量
- [ ] `evidence_map.json.unverified_statements` 与文中标注一一对应

## 阶段 8:边界自检

- [ ] 未写入 `tables/`、`figures/`(含 polished/)、`workflow_knowledge/*`
- [ ] 未修改 `analysis_summary.json` / `qa_summary.json` / `qc_report.md`
- [ ] 未引用未登记的 figure / table 路径
- [ ] 未在 Methods 段使用代码词(auto_compare、run_pca 等)
- [ ] 未在 caption / Results 中使用机制语言
- [ ] 未把 Lit 卡片中的文献结论当作本次结果

## 拒绝执行的情形

- `qa_blocked_for_reporting: true`(必须先解决 QA must_fix)
- 用户给"想要的结论"让你"补支持" — 拒绝
- 用户要求把 [UNVERIFIED] 一律改成肯定句 — 拒绝
- 用户要求"参考文献的故事框架"重构 Results — 拒绝(只能借 phrasing,不能借结论)
- 用户要求"在 Methods 里写得简单点,把决策树细节去掉" — 拒绝(Methods 必须可重现)

## 永远不要做的事

- ❌ 编造未分析的结论
- ❌ 在 Results 段写 Discussion 内容
- ❌ 修改上游 Agent 的产物
- ❌ 在没有 polished 图的情况下引用 figure
- ❌ 把 [UNVERIFIED] 的句子默认输出为可发表文本
- ❌ 用模糊词替代精确数值("about"、"approximately"、"roughly")
- ❌ 在 figure_captions 中评论数据"显示了重要趋势"等
