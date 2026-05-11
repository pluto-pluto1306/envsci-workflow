# Data Analysis Output Contract

Agent **只能**写入以下路径,**严禁**写到其他位置。
所有产物路径都以 `<run_id>` 隔离,与历次运行互不覆盖。

### Agent 私有日志(只在 `runs/<run_id>/`)

```
runs/<run_id>/analysis_log.md
runs/<run_id>/analysis_summary.json
runs/<run_id>/blocking_issues_for_da.md     # 阻塞时
runs/<run_id>/replicate_qc.csv              # QC Agent 二次决策的输入
```

### pipeline 产物(沿用 `EnvSciPipeline` 命名,前缀数字保持)

实例化时必须设置 `result_dir = results/<run_id>`,使产物落到 run 级目录:

```
results/<run_id>/tables/00_loaded_tables.csv
results/<run_id>/tables/qc/*.csv                       # QualityControl.export 默认产物
results/<run_id>/tables/01_descriptive_stats.csv
results/<run_id>/tables/02_normality_levene.csv
results/<run_id>/tables/03_group_comparison[__<suffix>].csv
results/<run_id>/tables/03b_posthoc[__<suffix>].csv
results/<run_id>/tables/04_two_way_anova.csv           # 启用 secondary_group_col 时
results/<run_id>/tables/05_lmm__<value>.csv            # 启用 LMM 时
results/<run_id>/tables/10_dom_indices.csv             # modules_enabled.dom_optics
results/<run_id>/tables/11_fticr_formula_indices.csv   # modules_enabled.fticr
results/<run_id>/tables/11b_fticr_sample_summary.csv
results/<run_id>/tables/12_bc_dbc_indices.csv          # modules_enabled.bc_dbc
results/<run_id>/tables/20_pca_scores.csv
results/<run_id>/tables/20_pca_loadings.csv
results/<run_id>/tables/21_correlation_r.csv
results/<run_id>/tables/21_correlation_p.csv
results/<run_id>/tables/22_permanova.csv
results/<run_id>/tables/23_rf_importance__<target>.csv
results/<run_id>/tables/23_rf_performance__<target>.csv
results/<run_id>/tables/24_shap_importance__<target>.csv

results/<run_id>/figures/group_comparison/<table>__<var>__box.png
results/<run_id>/figures/group_comparison/<table>__<var>__bar.png
results/<run_id>/figures/11_van_krevelen.png
results/<run_id>/figures/20_pca_biplot.png
results/<run_id>/figures/21_corr_heatmap.png
results/<run_id>/figures/24_shap__<target>.png
results/<run_id>/figures/<fig_id>.pdf                  # 同名矢量版,Agent 在 pipeline 调用后补出
results/<run_id>/figures/<fig_id>.metadata.json        # 每张图的渲染参数,见下文
```

> 注:`EnvSciPipeline.export_report()` 默认会生成 `<result_dir>/reports/envsci_report.md`。Data Analysis Agent **必须把它当作 pipeline 自带的"机器视角摘要"**保留,但不要把它当作中文/英文汇报 — 那是 Reporting Agent 的输出。可以保留为 `results/<run_id>/reports/envsci_report.md`,作为 Reporting Agent 的辅助参考。

### `<fig_id>` 命名解释

`pipeline.run_group_comparison()` 已经按 `<table>__<var>__box.png` / `__bar.png` 模式命名;Agent 在写 `analysis_summary.json` 时把它们登记为:

```
fig_id = "boxplot__<table>__<var>"      # 路径:figures/group_comparison/<table>__<var>__box.png
fig_id = "barplot__<table>__<var>"      # 路径:figures/group_comparison/<table>__<var>__bar.png
fig_id = "vankrevelen"                   # 路径:figures/11_van_krevelen.png
fig_id = "pca_biplot"                    # 路径:figures/20_pca_biplot.png
fig_id = "correlation_heatmap"           # 路径:figures/21_corr_heatmap.png
fig_id = "shap_summary__<target>"        # 路径:figures/24_shap__<target>.png
```

**禁止**新增前缀编号或重命名 pipeline 默认产物 — 后续 QA Agent 通过这些固定名定位文件。新图需要自行生成时,放到 `figures/extra/<fig_id>.png` 子目录,**不**与 pipeline 编号冲突。

## `analysis_summary.json` — 完整骨架

这是**最重要**的输出,Reporting Agent 必须只引用这里登记的内容。任何未登记的"分析结果"在汇报中视为虚构。

```json
{
  "run_id": "20260504_142010_full_run",
  "agent": "data_analysis",
  "agent_version": "0.4.1",
  "pipeline_version": "envsci_workflow==0.4.1",
  "started_at": "2026-05-04T10:35:00+08:00",
  "finished_at": "2026-05-04T10:42:13+08:00",
  "seed": 42,
  "knowledge_version": "v1.3.0",
  "project_config_sha256": "<hex>",

  "datasets_loaded": [
    {"name": "metadata", "path": "examples/example_data/metadata.csv", "rows": 8, "cols": 5, "sha256": "<hex>"},
    {"name": "dom_optics", "path": "...", "rows": 8, "cols": 12, "sha256": "<hex>"}
  ],

  "data_quality": {
    "sampleid_match": true,
    "missing_value_summary": {"DOC": 0, "SUVA254": 0, "DBC": 1},
    "replicate_outliers": [
      {"sample_id": "BC700_R2", "variable": "DBC", "cv_pct": 38.4, "threshold": 25}
    ]
  },

  "descriptive": [
    {
      "variable": "DOC",
      "group_var": "Treatment",
      "groups": ["CK","BC400","BC700","BC1000"],
      "n": [2,2,2,2],
      "mean": [12.4,15.7,21.1,28.9],
      "sd": [0.6,1.1,2.0,3.4],
      "se": [0.4,0.8,1.4,2.4],
      "median": [12.4,15.7,21.1,28.9]
    }
  ],

  "assumption_tests": [
    {"variable": "DOC", "group_var": "Treatment", "shapiro_p_min": 0.21, "levene_p": 0.45,
     "decision_path": "normal_homoscedastic_anova"}
  ],

  "tests": [
    {
      "id": "test_001",
      "scope": "main",
      "variable": "DOC",
      "group_var": "Treatment",
      "design": "one_way",
      "method": "one_way_ANOVA",
      "params": {"type_ss": "II", "alpha": 0.05},
      "decision_path": "stats_decision_tree.normal_homoscedastic.k_groups_gt_2.one_way_anova",
      "statistic": {"name": "F", "value": 24.13, "df_num": 3, "df_den": 4},
      "p_value": 0.0052,
      "effect_size": {"name": "eta_squared_partial", "value": 0.948},
      "result": "significant_at_alpha_0.05",
      "posthoc": {
        "method": "Tukey_HSD",
        "alpha": 0.05,
        "table_path": "results/<run_id>/tables/03b_posthoc.csv",
        "compact_letter_display": {"CK": "a", "BC400": "a", "BC700": "ab", "BC1000": "b"}
      },
      "assumption_violations": [],
      "software": "scipy==1.13.0; statsmodels==0.14.1; pingouin==0.5.x",
      "table_path": "results/<run_id>/tables/03_group_comparison.csv",
      "figure_id": "boxplot__dom_optics__DOC"
    }
  ],

  "module_indices": {
    "dom_optics": {
      "table_path": "results/<run_id>/tables/10_dom_indices.csv",
      "indices_computed": ["SUVA254","a350","E2_E3","SR","FI","HIX","BIX","FmaxC1..Cn","SumFmax"],
      "rules_version": "dom_optics_rules.yaml@v1.3.0",
      "function": "envsci_workflow.modules.dom.compute_dom_indices"
    },
    "fticr": {
      "table_path_indices": "results/<run_id>/tables/11_fticr_formula_indices.csv",
      "table_path_classification": "results/<run_id>/tables/11b_fticr_sample_summary.csv",
      "indices_computed": ["H_C","O_C","DBE","AImod","NOSC"],
      "classes": ["CHO","CHON","CHOS","CHONS"],
      "rules_version": "fticr_rules.yaml@v1.3.0",
      "function": "envsci_workflow.modules.fticr.compute_fticr_pipeline"
    },
    "bc_dbc": {
      "table_path": "results/<run_id>/tables/12_bc_dbc_indices.csv",
      "indices_computed": ["BC","DBC","BC_SOC","DBC_DOC","DBC_BC","DBC_SOC","B6CA_B5CA"],
      "rules_version": "bpca_black_carbon_rules.yaml@v1.3.0",
      "function": "envsci_workflow.modules.bc_dbc.compute_bc_dbc_pipeline"
    }
  },

  "multivariate": [
    {
      "id": "mv_001",
      "method": "PCA",
      "matrix_source": "feature_matrix(dom_optics+fticr+bc_dbc)",
      "transformation": "Hellinger",
      "n_axes_kept": 2,
      "explained_variance": [0.384, 0.263],
      "scores_path": "results/<run_id>/tables/20_pca_scores.csv",
      "loadings_path": "results/<run_id>/tables/20_pca_loadings.csv",
      "figure_id": "pca_biplot",
      "ellipse_type": "ci95",
      "function": "envsci_workflow.multivariate.ordination.run_pca + plots.pca_biplot",
      "software": "scikit-learn==1.5.0; statsmodels==0.14.1"
    },
    {
      "id": "mv_002",
      "method": "PERMANOVA",
      "distance": "bray_curtis",
      "permutations": 999,
      "factor": "Treatment",
      "F": 12.4,
      "R2": 0.71,
      "p_value": 0.001,
      "table_path": "results/<run_id>/tables/22_permanova.csv",
      "function": "envsci_workflow.multivariate.distance.permanova"
    },
    {
      "id": "mv_003",
      "method": "Correlation_Heatmap",
      "metric": "pearson",
      "r_path": "results/<run_id>/tables/21_correlation_r.csv",
      "p_path": "results/<run_id>/tables/21_correlation_p.csv",
      "figure_id": "correlation_heatmap",
      "function": "envsci_workflow.plots.heatmap.correlation_heatmap"
    }
  ],

  "machine_learning": {
    "target": "DOC",
    "model": "RandomForestRegressor",
    "n_estimators": 500,
    "cv_folds": 5,
    "metrics": {"R2_cv_mean": 0.78, "R2_cv_sd": 0.06, "RMSE_cv_mean": 1.94},
    "feature_importance_path": "results/<run_id>/tables/23_rf_importance__DOC.csv",
    "performance_path": "results/<run_id>/tables/23_rf_performance__DOC.csv",
    "shap_importance_path": "results/<run_id>/tables/24_shap_importance__DOC.csv",
    "figure_ids": ["shap_summary__DOC"],
    "function": "envsci_workflow.multivariate.ml.random_forest_regression + shap_summary"
  },

  "figures": [
    {
      "id": "boxplot__dom_optics__DOC",
      "type": "boxplot",
      "value_var": "DOC",
      "group_var": "Treatment",
      "n_groups": 4,
      "annotations": ["Tukey CLD"],
      "style_source": "plot_style.yaml@v1.3.0 + envsci_workflow.plots.theme",
      "polish_state": "draft",
      "png_path": "results/<run_id>/figures/group_comparison/dom_optics__DOC__box.png",
      "pdf_path": "results/<run_id>/figures/group_comparison/dom_optics__DOC__box.pdf",
      "metadata_path": "results/<run_id>/figures/group_comparison/dom_optics__DOC__box.metadata.json"
    },
    {
      "id": "vankrevelen",
      "type": "scatter_van_krevelen",
      "color_by": "VK_class",
      "polish_state": "draft",
      "png_path": "results/<run_id>/figures/11_van_krevelen.png"
    },
    {
      "id": "pca_biplot",
      "type": "pca_biplot",
      "ellipse_type": "ci95",
      "polish_state": "draft",
      "png_path": "results/<run_id>/figures/20_pca_biplot.png"
    }
  ],

  "warnings": [
    "Replicate count = 2 (< recommended 3); statistical power may be limited."
  ],
  "errors": []
}
```

### 字段约束

- 所有 p 值四舍五入到 4 位小数,但记录 raw value 在 `p_value_raw` (可选)
- 显著性标记 `result` 严格用 `significant_at_alpha_0.05` / `not_significant_at_alpha_0.05` / `assumption_violated_no_test`
- 每个 `test` 必含 `decision_path`(指明走的决策树分支)
- 每张图必有 `polish_state`,Data Analysis 阶段为 `draft`,QA Agent 才能改 `polished`

## `analysis_log.md` — 人类可读日志骨架

```markdown
# Analysis Log: <run_id>

## 输入
- project_config: <path>, sha256=<hex>
- knowledge: v1.3.0
- modules_enabled: dom_optics, fticr
- low_power: true

## 数据加载
- metadata.csv (8 行 5 列), SampleID 全匹配
- dom_optics.csv (8 行 12 列)
- fticr_formula.csv (12384 行 8 列)

## 平行样质控
- 总变量数: 27;CV>25% 的样本-变量对: 1
  - BC700_R2 / DBC: CV=38.4%(已标记,未剔除)
- 输出:replicate_qc.csv

## 描述统计
- 27 个变量 × 4 组 → 108 行,见 descriptive_stats.csv

## 正态性 / 方差齐性
- 27 项 Shapiro: 24 通过,3 不通过(SUVA254, HIX, AImod)
- 27 项 Levene: 26 通过,1 不通过(DBC)

## 自动统计选择
- 决策路径见 analysis_summary.json.tests[*].decision_path
- 关键决策:
  - DOC × Treatment: 正态+齐性 → one-way ANOVA + Tukey
  - SUVA254 × Treatment: 非正态 → Kruskal-Wallis + Dunn (Holm)
  - DBC × Treatment: 异方差 → Welch ANOVA + Games-Howell

## 模块专项
- dom_optics: 7 个指标计算完毕
- fticr: 5 个指标 + 4 类分类完毕,Van Krevelen 已生成

## 多变量
- PCA on FT-ICR (Hellinger): PC1 38.4%, PC2 26.3%
- PERMANOVA: F=12.4, R²=0.71, p=0.001

## ML
- RF (target=DOC): R²_cv = 0.78 ± 0.06
- SHAP summary: 已生成

## 图表
- 共 14 张图(boxplot ×7, heatmap ×1, PCA biplot ×1, Van Krevelen ×1, RF importance ×1, SHAP ×1, …)
- 全部 polish_state=draft,等 QA Agent

## 警告
- low_power: replicate_per_group=2,小样本下方差估计不稳

## 错误
- 无
```

## `replicate_qc.csv` — 列约定

```
sample_id,group,variable,replicate_id,value,group_mean,group_sd,group_cv_pct,threshold_pct,is_outlier,decision
BC700_R2,BC700,DBC,2,18.3,12.0,4.6,38.4,25,true,flagged_no_action
```

## 严禁事项

- ❌ 写入 `workflow_knowledge/*`
- ❌ 写入 `runs/<run_id>/literature_card_*.md` 或 lit/qa/reporting Agent 的产物
- ❌ 修改原始数据(`paths.data_dir/*`)
- ❌ 默默用一个未在 config 或 knowledge 中定义的统计参数
- ❌ 自动剔除"看起来异常"的样本(只标记)
- ❌ 在 figure metadata 之外的地方调整任何样式参数
