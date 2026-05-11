# Results QA & Figure Polish Output Contract

Agent **只能**写入以下路径:

```
runs/<run_id>/qc_report.md
runs/<run_id>/figure_polish_log.md
runs/<run_id>/qa_summary.json                   # 机器可读结论
runs/<run_id>/replicate_qc_decision.csv
runs/<run_id>/blocking_issues_for_qa.md         # 阻塞时

results/<run_id>/figures/polished/<fig_id>.png
results/<run_id>/figures/polished/<fig_id>.pdf
results/<run_id>/figures/polished/<fig_id>.svg
results/<run_id>/figures/polished/<fig_id>.metadata.json   # 含 polish_state="polished" 与 diff
```

**严禁**:
- 写入或编辑 `analysis_summary.json`
- 写入或编辑 `results/<run_id>/figures/*` 下非 `polished/` 子目录的文件
- 写入或编辑 `results/<run_id>/tables/*`
- 写入 `workflow_knowledge/*`、reporting 目录、literature 目录

## `qc_report.md` — 完整骨架

```markdown
# QC Report — <run_id>

- 生成时间: 2026-05-04T10:50:33+08:00
- 数据分析 run_id: 20260504_142010_full_run
- knowledge_version: v1.3.0
- DA pipeline_version: envsci_workflow==0.4.1

## A. 统计-数据结构匹配核查
| test_id | variable | design | DA 选用方法 | 决策树期望 | 一致 | severity | 备注 |
|---------|----------|--------|-------------|-----------|------|----------|------|
| test_001 | DOC | one_way | one-way ANOVA + Tukey | one-way ANOVA + Tukey | ✓ | info | — |
| test_007 | SUVA254 | one_way | Kruskal-Wallis + Dunn | Kruskal-Wallis + Dunn | ✓ | info | — |
| test_011 | DBC | one_way | Welch ANOVA + Games-Howell | Welch ANOVA + Games-Howell | ✓ | info | — |
| test_014 | HIX | one_way | one-way ANOVA + Tukey | Kruskal-Wallis + Dunn | ✗ | critical | Shapiro p=0.022 但走了参数检验,违反决策树 |

合计: critical=1 / major=0 / minor=2 / info=24

## B. 显著性一致性核查
| variable | tests.p | letters | figure annot | descriptive 方向 | 一致 | severity |
|----------|---------|---------|--------------|------------------|------|----------|
| DOC | 0.0052 | a/a/ab/b | a/a/ab/b | CK<BC400<BC700<BC1000 ✓ | ✓ | info |
| HIX | 0.045  | a/a/b/b  | a/a/b/b   | … ✗ (BC700<CK 但 letters 显示反向) | ✗ | major |

## C. 假设检验前提核查
- Shapiro/Levene 失败 + 已降级: 6 / 6 ✓
- 多重比较方法 = `holm`(project_config 设置) — 但 DA 在 Tukey 后未应用 Holm,`stats_preferences.multiple_comparison` 未生效 → severity: major
- p 值精度: 全部 4 位小数 ✓
- 均值小数位: descriptive_stats 中 DBC 为 4 位 — 应为 1 位 (manuscript_style §3.2) → severity: minor

## D. 图表样式核查
| fig_id | 违反项 | severity | polish 后状态 |
|--------|--------|----------|---------------|
| boxplot__dom_optics__DOC | 字体非 Microsoft YaHei (默认 fallback to DejaVu Sans) | minor | 已修正 |
| pca_biplot | ellipse 类型为 SD(plot_style.yaml 要求 ci95) | major | 已修正,改用 95% CI ellipse |
| 11_van_krevelen | 区域无 island_of_stability(因 deferred,符合本次) | info | 未改 |
| correlation_heatmap | 数值标注字号 6pt(plot_style.yaml=8) | minor | 已修正 |

## E. 平行样异常二次决策
| sample_id | variable | CV% | DA 标记 | 本次决策 | 理由 |
|-----------|----------|-----|---------|----------|------|
| BC700_R2 | DBC | 38.4 | flagged | flag_in_caption | 该样本其他变量正常,可能是 DBC 测定不确定度高;保留并在 caption 提及 |

## F. 总体可发表性
- data_quality_score: 3 / 5 (n=2 是主要扣分项)
- statistical_rigor_score: 4 / 5 (HIX 违反决策树需修正)
- figure_publication_readiness: 4 / 5 (polish 后达到 4,字体修复后再 +1)

### 推荐下一步
1. **必须修正**:HIX 重跑 Kruskal-Wallis(把 test_014 的 critical issue 解决)
2. **必须修正**:Holm 多重比较未应用(影响所有 ANOVA + Tukey 的 p_adj)
3. 建议:补做一次平行样,把 n 从 2 提升到 3
4. 建议:补充 PERMDISP 排除 dispersion 影响 PERMANOVA 显著
```

## `qa_summary.json` — 机器可读

```json
{
  "run_id": "20260504_142010_full_run",
  "agent": "results_qa_figure_polish",
  "analysis_summary_sha256": "<hex>",
  "knowledge_version": "v1.3.0",
  "checks": {
    "stat_decision_match": {"total": 27, "consistent": 26, "critical": 1, "details": [...]},
    "significance_consistency": {"total": 27, "consistent": 26, "major": 1, "details": [...]},
    "assumption_handling": {"violations_handled": 6, "violations_unhandled": 0, "issues": ["multiple_comparison_method_not_applied"]},
    "figure_style": {"draft": 14, "polished": 14, "issues_fixed": 4, "issues_remaining": 0}
  },
  "polished_figures": [
    {
      "fig_id": "boxplot__dom_optics__DOC",
      "png_path": "results/<run_id>/figures/polished/boxplot__dom_optics__DOC.png",
      "pdf_path": "results/<run_id>/figures/polished/boxplot__dom_optics__DOC.pdf",
      "svg_path": "results/<run_id>/figures/polished/boxplot__dom_optics__DOC.svg",
      "diff_from_draft": ["font: DejaVu→Microsoft YaHei", "tick_labelsize: 8→9"],
      "polish_state": "polished"
    }
  ],
  "publishability": {
    "data_quality_score": 3,
    "statistical_rigor_score": 4,
    "figure_publication_readiness": 4,
    "recommended_actions": [
      {"priority": "must_fix", "action": "rerun_HIX_with_KruskalWallis", "owner": "data_analysis"},
      {"priority": "must_fix", "action": "apply_Holm_to_posthoc_p_adj", "owner": "data_analysis"},
      {"priority": "nice_to_have", "action": "increase_replicates_to_3", "owner": "experimentalist"}
    ]
  },
  "blocked_for_reporting": false
}
```

`blocked_for_reporting: true` 时 Reporting Agent **必须等**修复后才能开始(Orchestrator 拦截)。

## `figure_polish_log.md` — 每张图一段

```markdown
## boxplot__dom_optics__DOC
- 来源 draft: results/<run_id>/figures/group_comparison/dom_optics__DOC__box.png
- 检测项:
  - font: DejaVu Sans → Microsoft YaHei (zh required)
  - tick_labelsize: 8 → 9 (plot_style.yaml.font_size.tick=9)
  - palette: ✓
  - error_bar: SE ✓
  - significance_letters: a/a/ab/b ✓
- 重渲染调用: envsci_workflow.plots.basic.boxplot(letters=...,palette="DEFAULT_PALETTE_4",...)
- 输出:
  - results/<run_id>/figures/polished/boxplot__dom_optics__DOC.png
  - results/<run_id>/figures/polished/boxplot__dom_optics__DOC.pdf
  - results/<run_id>/figures/polished/boxplot__dom_optics__DOC.svg
- polish_state: polished

## pca_biplot
- 来源 draft: results/<run_id>/figures/20_pca_biplot.png
- 检测项:
  - ellipse: SD → ci95 (plot_style.yaml.pca_ellipse=ci95 since v1.3.0)
  - loadings: top 10 (plot_style.yaml.pca_top_loadings=10) ✓
  - axis labels: include explained variance ✓
- 重渲染:envsci_workflow.plots.multivariate.pca_biplot(ellipse="ci95", ...)
- ...
```

## `replicate_qc_decision.csv` 列约定

```
sample_id,group,variable,replicate_id,group_cv_pct,da_flag,qa_decision,reason
BC700_R2,BC700,DBC,2,38.4,flagged_no_action,flag_in_caption,"该样本其他变量正常..."
```

允许的 `qa_decision` 值: `keep` / `flag_in_caption` / `recommend_remove` / `escalate_to_user`。
**不允许**:`auto_remove`(QA 不执行剔除,只建议)。

## 严禁事项

- ❌ 修改 `analysis_summary.json`、`analysis_log.md`、`replicate_qc.csv`(原文件)
- ❌ 在 polish 时改图所反映的数据(包括坐标范围裁切以"美化")
- ❌ 写中文/英文论文段落
- ❌ 直接改 `plot_style.yaml`,即使发现样式规则有 bug — 写 proposal 给 Orchestrator
- ❌ 把 `polished` 图覆盖回 draft 路径 — 必须在 `polished/` 子目录
- ❌ 标 `blocked_for_reporting: false` 同时存在未解决的 critical issue
