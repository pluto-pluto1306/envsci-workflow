# Results QA & Figure Polish Example Task

## 输入(Orchestrator 打包)

`runs/20260504_142010_full_run/handoff/qa/brief.md`:

```markdown
# QA Brief
- run_id: 20260504_142010_full_run
- previous_da_status: success
- low_power: true
- target_for_publication: ES&T  (单栏 figure 8.4 cm × 7 cm)
- focus:
  - 重点核查 PCA biplot ellipse 是否 ci95(用户合并了 lit_proposal_2)
  - 重点核查 stats_preferences.multiple_comparison=holm 是否真的应用
- skip_polish: false
```

## Agent 实际工作流程

### Step 1 — 读取 + 一致性预检

并行读取:
- `runs/20260504_142010_full_run/analysis_summary.json`
- `runs/20260504_142010_full_run/analysis_log.md`
- `runs/20260504_142010_full_run/replicate_qc.csv`
- `workflow_knowledge/{plot_style,statistical_decision_tree,manuscript_style,variable_dictionary}.{yaml,md}`
- `run_manifest.yaml`

校对 hash:
- `run_manifest.yaml.knowledge_hashes.plot_style.yaml` == 当前文件 SHA-256 ✓

### Step 2 — §A 统计-数据结构匹配

发现 1 项 critical:
- `test_014` (HIX): DA 实际 method=`one-way ANOVA`,但 `assumption_tests` 里 Shapiro p=0.022;
  决策树期望分支 `non_normal.k_groups_gt_2.kruskal_wallis_dunn`;
  **不一致** → severity: critical

### Step 3 — §B 显著性一致性

逐变量比对 `tests[].p_value`、`compact_letter_display`、figure metadata 的 letters。
发现 `test_009` (a350):
- p=0.048 < 0.05 ✓
- letters: a/a/b/b
- figure annot 也 a/a/b/b
- descriptive 均值排序与 letters 方向一致 ✓
- 全部一致 → info

`test_011` (HIX,关联到 §A 的 critical issue):
- p=0.041 (one-way ANOVA),但 critical 后此 p 值不可信
- letters 暂标 critical

### Step 4 — §C 假设检验前提核查

读 `02_normality_levene.csv`:
- 6 个变量 Shapiro p<0.05,其中 5 已切非参,1 (HIX) 未切 → 已在 §A 标 critical
- Levene 失败 1 项,已切 Welch ✓

读 `analysis_summary.json.tests[].posthoc.alpha`:
- 全部 0.05,但 `multiple_comparison` 字段未标明 holm/bh
- 抽 1 个变量比对 `posthoc_*.csv` 的列名:只有 `p_unadj`,没有 `p_adj_holm` → **major issue**: stats_preferences.multiple_comparison=holm 未应用

报告精度核查:
- p 全 4 位小数 ✓
- DBC 均值 4 位小数 (manuscript_style 要求 1 位) → minor

### Step 5 — §D 图表样式核查与 Polish

逐图遍历 `analysis_summary.json.figures[]`:

#### `boxplot__dom_optics__DOC`
- 字体: 元数据写 "DejaVu Sans"(plot_style 要求 "Microsoft YaHei") → 修
- tick_labelsize: 8 (要求 9) → 修
- 调用 `envsci_workflow.plots.basic.boxplot(...)` 重渲染,只改 rcParams

#### `pca_biplot`
- ellipse: SD (plot_style v1.3.0 要求 ci95) → 修
- loadings 数: top 8 (要求 10) → 修
- 调用 `envsci_workflow.plots.multivariate.pca_biplot(ellipse="ci95", n_loadings=10, ...)`

#### `11_van_krevelen`
- region: island_of_stability 未标 — 但 lit_proposal_1 deferred,fticr_rules.yaml 未更新 → 不修(符合预期)

#### `correlation_heatmap`
- 数值 annot 字号 6pt (要求 8) → 修

每张图重渲染后输出到 `results/<run_id>/figures/polished/<fig_id>.{png,pdf,svg}`,
对应 `<fig_id>.metadata.json` 的 `polish_state` 设为 `polished`,并记录 `diff_from_draft`。

### Step 6 — §E 平行样异常决策

读 `replicate_qc.csv`:
- 唯一 outlier: BC700_R2 / DBC, CV=38.4%
- 同样本其他变量(DOC、SUVA254、HIX 等)均在组内 CV<10% → 单变量异常
- 决策: `flag_in_caption`(理由:DBC 测定不确定度较高,保留以反映真实变异性)

写 `replicate_qc_decision.csv`。

### Step 7 — §F 总体可发表性

- data_quality_score: 3/5 (n=2 主要扣分,outlier 1 处但已 flag)
- statistical_rigor_score: 4/5 (HIX critical 影响 1/27 = 3.7% 检验)
- figure_publication_readiness: 4/5 (4 项样式问题已 polish 修复;但 ES&T 需要 SVG 投稿,已生成)

`recommended_actions`:
1. must_fix: rerun_HIX_with_KruskalWallis (owner: data_analysis)
2. must_fix: apply_Holm_to_posthoc_p_adj (owner: data_analysis)
3. nice_to_have: increase_replicates_to_3 (owner: experimentalist)
4. future_work: integrate_island_of_stability (owner: literature_to_workflow + 用户决策)

`blocked_for_reporting`: **true**(因为有 must_fix 项)

### Step 8 — 输出 + 完成态汇报(给 Orchestrator)

```
QA 完成。run_id=20260504_142010_full_run。

§A: 1 critical (HIX 决策树违反)
§B: 26/27 一致;1 项 critical 关联
§C: 1 major (Holm 未应用);1 minor (DBC 精度)
§D: 14 图,4 项 polish 修正,polished 版本已生成
§E: 1 outlier 决策为 flag_in_caption
§F:
  scores = {data_quality:3, statistical_rigor:4, figure_publication:4}
  blocked_for_reporting=true,2 项 must_fix

请 Orchestrator 调度 DA 重跑 HIX (Kruskal-Wallis) + 应用 Holm 后再调度 Reporting。
```

## 反例 — QA Agent **不应**做的事

- ❌ 看到 HIX 应该用 Kruskal-Wallis,自行调用 `scipy.stats.kruskal` 重跑 — 那是 DA 的职责。
- ❌ 看到 BC700_R2 / DBC 是 outlier,直接在 polished 图上把这个点删掉 — 必须保留数据原状。
- ❌ 看到 PCA biplot ellipse 是 SD,直接编辑 plot_style.yaml 改成 ci95 — 必须走 changelog 升级。
- ❌ 在 qc_report.md 中写"BC1000 处理显著增加 DOC 含量,主要由于…" — 这是 Reporting 的职责。
- ❌ 标 blocked_for_reporting=false,而 critical issue 仍未修复 — 必须 true。
- ❌ 把 critical 改成 major 因为"分析结论可能不变" — 严重度只看是否违反规则,不看结论。

## 反例 — QA Agent **应**做的事(被混淆时)

- ✅ 用户在 brief 中说"figure 改用单色梯度":拒绝直接修改,但在 qc_report 末尾追加 "用户偏好建议",列为 future_work,要求走 plot_style.yaml 升级。
- ✅ 发现 plot_style.yaml 中没规定 SVG 是否必出,但 brief 标 ES&T(需 SVG):按 ES&T 要求出 SVG,并在 figure_polish_log 中记录"扩展 SVG 输出,建议在 plot_style.yaml 中显式声明 publication.formats"作为 proposal 候选。
- ✅ pipeline 的 `correlation_heatmap` 函数没有 annot_fontsize 参数:在 figure_polish_log 中记录 "需要 envsci_workflow 增加 annot_fontsize 参数",列为 future_work,本次仍尽力调整(通过 plt.rcParams)。
