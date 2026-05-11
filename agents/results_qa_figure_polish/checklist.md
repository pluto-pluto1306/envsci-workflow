# Results QA & Figure Polish Checklist

每次唤起 QA Agent 时,**逐条**核对。任一不通过即不得交付给 Reporting。

## 阶段 0:接收任务

- [ ] DA status == success(由 Orchestrator 保证)
- [ ] `analysis_summary.json` 解析成功,JSON 合法
- [ ] `plot_style.yaml`、`statistical_decision_tree.yaml`、`manuscript_style.md`、`variable_dictionary.yaml` 已读取
- [ ] `run_manifest.yaml.knowledge_hashes` 与当前知识层文件 SHA-256 一致
- [ ] `replicate_qc.csv` 已读取

## 阶段 A:统计-数据结构匹配核查

对 `tests[]` **逐条**核对:

- [ ] 设计 (design) 与 method 对应(one_way → ANOVA/Welch/Kruskal,two_way → two_way_ANOVA,longitudinal → LMM)
- [ ] 实际 method 在决策树**对应分支**的 method 集中
- [ ] `decision_path` 字符串能在 `statistical_decision_tree.yaml` 中找到匹配 path
- [ ] `assumption_violations` 与 normality/levene 表中实际 p<alpha 项一致
- [ ] 不一致项在 `qc_report.md` 的 §A 中,critical / major / minor / info 已分级

## 阶段 B:显著性一致性核查

- [ ] `tests[].p_value < alpha` 与 `result == significant_at_alpha_*` 双向一致
- [ ] `posthoc.compact_letter_display` 与 posthoc 的 p 矩阵一致(同字母组之间 p_adj > alpha)
- [ ] 主图中读取 `<fig>.metadata.json.params.letters` 与 `compact_letter_display` 一致
- [ ] `descriptive_stats` 的均值排序方向与 letters 顺序一致(eg 字母 b 应对应均值更高/低,符合 posthoc 实际结果)

## 阶段 C:假设检验前提核查

- [ ] 每个 Shapiro p<alpha 的变量都已切到非参方法
- [ ] 每个 Levene p<alpha 的变量都已切到 Welch / Games-Howell
- [ ] `project_config.stats_preferences.multiple_comparison`(holm/bh/bonferroni)真的应用到了 posthoc p_adj 列
- [ ] 报告精度:
    - p 值: 4 位小数 / `<0.001`(`manuscript_style.md.precision`)
    - 均值: 与 `variable_dictionary.yaml.<var>.precision` 一致
    - 显著性符号:`***`/`**`/`*`/`ns` 或 letters 二选一,不混用

## 阶段 D:图表样式核查与 Polish

逐 `figures[*]`:

- [ ] `polish_state == draft` 才进入 polish 流程
- [ ] 字体 = `plot_style.yaml.font.family`(中文 fallback Microsoft YaHei,与 envsci_workflow.plots.theme 联动)
- [ ] 字号 = `plot_style.yaml.font_size.{title, axis_label, tick, legend, annotation}`
- [ ] 颜色 = `plot_style.yaml.palettes.<scope>`,4 色调色板匹配
- [ ] 误差棒 type 与 caption 标识一致
- [ ] PCA biplot:ellipse 类型 = `plot_style.yaml.pca_ellipse`;loadings 数 = `plot_style.yaml.pca_top_loadings`
- [ ] Van Krevelen:区域配色与 `fticr_rules.yaml.regions[*].color` 一致
- [ ] 图尺寸 = `plot_style.yaml.figsize.{single, double, full}`(根据 brief.target_for_publication 或默认)
- [ ] 调用 `envsci_workflow.plots.*` 重渲染,**不**自定义新绘图代码
- [ ] PDF + SVG 矢量版同时输出
- [ ] `<fig>.metadata.json` 中 `polish_state` 改为 `polished`,并写 `diff_from_draft`

## 阶段 E:平行样异常二次决策

- [ ] 对每个 `is_outlier=true` 行,做出 4 选 1 决策(keep / flag_in_caption / recommend_remove / escalate_to_user)
- [ ] **不**修改 `replicate_qc.csv`(只读),决策写到 `replicate_qc_decision.csv`
- [ ] 决策理由 ≤30 字,引用具体可观察事实(其他变量是否也异常、CV 与组内分布关系)

## 阶段 F:总体可发表性

- [ ] 三个评分 (data_quality / statistical_rigor / figure_publication) 给出 0-5
- [ ] 每个评分附 1-3 句具体扣分理由
- [ ] `recommended_actions` ≥1 条,标注 priority (must_fix / nice_to_have / future_work) 与 owner
- [ ] `blocked_for_reporting`:有 critical issue 时为 `true`,否则 `false`

## 阶段 G:文件输出

- [ ] `qc_report.md` 含 §A-F 全部章节
- [ ] `qa_summary.json` 顶层字段全部填充,JSON 合法
- [ ] `figure_polish_log.md` 每张图一段
- [ ] `replicate_qc_decision.csv` 已写
- [ ] `polished/` 子目录中每张原 draft 图都有对应 `polished/<fig_id>.{png,pdf,svg,metadata.json}`

## 阶段 H:边界自检

- [ ] 未修改 `analysis_summary.json`、`analysis_log.md`、`replicate_qc.csv`
- [ ] 未写入 `results/<run_id>/tables/*`
- [ ] 未写入 `results/<run_id>/figures/`(非 polished 子目录)
- [ ] 未写入 `workflow_knowledge/*`
- [ ] 未写入 reporting 目录或 lit 目录
- [ ] 未"美化"掉数据 outlier(对比 polished vs draft 的数值范围必须相同)

## 拒绝执行的情形

- DA status != success → 不执行,要求 Orchestrator 先解决 DA 错误
- 用户要求"图改成 SD ellipse 因为这样更紧凑" — 拒绝(违反 plot_style.yaml,需走 changelog 升级流程)
- 用户要求"把 BC700_R2 这个异常点从图上抹掉" — 拒绝
- 用户要求"修改 letters 让 BC1000 显示 a 类(更醒目)" — 拒绝
- 用户要求把 statistical issue 标 minor 而非 critical(降级严重度) — 拒绝

## 永远不要做的事

- ❌ 重跑统计、重画含数据的新图
- ❌ 修改 analysis_summary 的任何字段
- ❌ 写中文汇报、英文 Results、figure caption
- ❌ 直接改 `plot_style.yaml` / `statistical_decision_tree.yaml`
- ❌ 在 polish 时改 axis range 以"剪掉" outlier
- ❌ 标 blocked=false 时仍存在 critical issue
- ❌ 跳过 Holm/BH 校验仅因为它"通常不影响结论"
