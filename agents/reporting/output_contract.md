# Reporting Output Contract

Agent **只能**写入以下路径:

```
results/<run_id>/reports/report_zh.md             # 中文汇报(internal)
results/<run_id>/reports/results_en_draft.md      # 英文 Results(journal)
results/<run_id>/reports/methods_en.md            # 英文 Methods(journal)
results/<run_id>/reports/figure_captions.md       # 图注双语
results/<run_id>/reports/evidence_map.json        # 每段→evidence 的索引
runs/<run_id>/reporting_log.md                    # 调用日志
runs/<run_id>/blocking_issues_for_rep.md          # 阻塞时
```

**严禁**:
- 写入 `analysis_summary.json` / `qa_summary.json` / `qc_report.md`
- 写入 `results/<run_id>/tables/`、`results/<run_id>/figures/`(包括 polished/)
- 写入 `workflow_knowledge/*`
- 写入其他 Agent 的目录或历次 run

## `report_zh.md` — 骨架

```markdown
---
run_id: 20260504_142010_full_run
audience: internal
generated_at: 2026-05-04T11:08:00+08:00
generated_by: reporting_agent
analysis_summary_sha256: <hex>
qa_summary_sha256: <hex>
manuscript_style_version: v1.3.0
---

# 1. 任务背景
本次分析针对 <project.name> 项目的 <n_samples> 个样品,采用 envsci_workflow v0.4.1
端到端流程,在 <run_id> 中完成数据加载、质控、统计与多变量分析。文献参考为
<lit_short_ids>,phrasing 借鉴见正文标注。

# 2. 数据与样品
- 设计:<experiment.design>
- 因子:<factors>
- 平行样:<replicates_per_group>(本次 low_power=true,n=2)
- 表:metadata, basic_soil, dom_optics, fticr_formula
- 模块启用:dom_optics, fticr, multivariate, ML(target=DOC)

# 3. 质量控制要点
- 平行样异常 1 处:BC700_R2 / DBC,CV=38.4%,QA 决策 = flag_in_caption
- 缺失值:DBC 缺 1 个(已在描述统计中标 n=7)
- Shapiro/Levene:6 项假设违反,5 项已切非参,1 项(HIX)已在 critical 修复

# 4. 描述统计与组间差异
对 27 个变量做了组间比较。**显著(p<0.05)**的有 14 个,代表性如下:

- DOC:CK 12.4±0.6 mg/L < BC1000 28.9±3.4 mg/L,one-way ANOVA F(3,4)=24.13, p=0.0052,
  Tukey HSD 字母 a/a/ab/b(test_001)
- SUVA254:Kruskal-Wallis,p=0.041(test_007)
- ……

(完整组间比较见 `tables/03_group_comparison.csv`)

# 5. 模块专项
## 5.1 DOM 光学
- SUVA254 在 BC1000 显著提升,提示 DOM 芳香性增加(test_007, fig boxplot__dom_optics__SUVA254)
- HIX 在 BC1000 较 CK 高(test_011, K-W p=0.038)

## 5.2 FT-ICR
- 4 类化合物(CHO/CHON/CHOS/CHONS)相对丰度:
  CHO 在 BC1000 占 62%(CK 48%),CHON 减少
- Van Krevelen 分布(fig vankrevelen):highly aromatic 区域(AImod≥0.5)样品比例提升
  (注:island_of_stability 区域未启用,见 lit_proposal_1 deferred)

# 6. 多变量与机器学习
- PCA(Hellinger 标准化):PC1 38.4% + PC2 26.3%,生物炭样品按温度沿 PC1 分散
- PERMANOVA:F=12.4, R²=0.71, p=0.001(mv_002)
- RF (target=DOC):R²_cv = 0.78 ± 0.06;SHAP top 5 features:SUVA254, AImod, HIX, CHO%, BC

# 7. 可发表性评估(QA)
- data_quality_score: 3/5(主要扣分:n=2)
- statistical_rigor_score: 4/5
- figure_publication_readiness: 4/5
- 推荐:
  - 必须修正:已修(HIX 重跑 K-W,Holm 已应用)
  - 建议:补做平行样到 n=3
  - future_work:启用 island_of_stability 区域

# 8. 后续建议
- 投稿目标 ES&T 时,figure 已生成 SVG;Methods/Results 草稿见同目录
- 数据补做后建议重跑(直接复用 project_config.yaml + 同 run_id 标尾缀 _v2)

# 9. ⚠ 待验证或需复盘项
- (无 [UNVERIFIED] 句子) 或:
- 第 5.2 节 "highly aromatic 区域比例提升" 的具体百分比来自 fticr_sample_summary.csv 的
  rel_abun_aromatic 列,值为 …(已 trace 到 module_indices.fticr)

<!-- evidence_map: report_zh
- §4_DOC: tests=[test_001], figures=[boxplot__dom_optics__DOC]
- §4_SUVA254: tests=[test_007], figures=[boxplot__dom_optics__SUVA254]
- §5.1_HIX: tests=[test_011], figures=[boxplot__dom_optics__HIX]
- §5.2_CHO_pct: module_indices=[fticr.classes_relabun]
- §6_PCA: multivariate=[mv_001], figures=[pca_biplot]
- §6_PERMANOVA: multivariate=[mv_002], tables=[22_permanova.csv]
- §6_RF: machine_learning=[DOC], figures=[shap_summary__DOC]
-->
```

## `results_en_draft.md` — 骨架

```markdown
---
run_id: ...
audience: journal
target_journal: ES&T
language: en
section: Results
---

## 3.1 Soil and DOM responses to biochar amendment
DOC concentrations differed significantly across treatments (one-way ANOVA, F(3,4)=24.13,
p=0.005, η²p=0.95), increasing from 12.4 ± 0.6 mg L⁻¹ in CK to 28.9 ± 3.4 mg L⁻¹ in BC1000
(Tukey HSD, p<0.05; Fig. 1A). SUVA254, an indicator of DOM aromaticity, followed a
non-parametric trend (Kruskal–Wallis χ²=8.9, p=0.04; Dunn with Holm correction)…

## 3.2 Molecular composition (FT-ICR MS)
…

## 3.3 Multivariate patterns and predictive modelling
The first two principal components (Hellinger-transformed FT-ICR matrix) explained 64.7%
of total variance and separated treatments along PC1 (PERMANOVA on Bray–Curtis distances,
F=12.4, R²=0.71, p=0.001; Fig. 3). A random forest regression for DOC achieved 5-fold
cross-validated R² = 0.78 ± 0.06, with SUVA254, AImod and HIX identified as top predictors
(SHAP summary, Fig. 4)…

<!-- evidence_map: results_en
- 3.1.DOC_increase: tests=[test_001]
- 3.1.SUVA254: tests=[test_007]
- 3.2.*: module_indices=[fticr]
- 3.3.PCA: multivariate=[mv_001]
- 3.3.PERMANOVA: multivariate=[mv_002]
- 3.3.RF_SHAP: machine_learning=[DOC]
-->
```

## `methods_en.md` — 骨架

```markdown
## 2.X Statistical analyses
All statistical analyses were performed in Python 3.13 using envsci_workflow v0.4.1
(SciPy 1.13, statsmodels 0.14.1, pingouin 0.5.x, scikit-learn 1.5.0). Prior to inference,
each variable was tested for normality (Shapiro–Wilk) within groups and for homoscedasticity
(Levene's test) across groups (α = 0.05). Group differences were assessed via:
(i) Student's or Welch's t-test for two normally distributed groups; (ii) Mann–Whitney U
for non-normal pairs; (iii) one-way ANOVA followed by Tukey HSD for normal homoscedastic
multi-group comparisons; (iv) Welch ANOVA with Games–Howell post-hoc when variances
differed; (v) Kruskal–Wallis with Dunn post-hoc for non-normal multi-group data.
P-values from post-hoc pairwise comparisons were adjusted using Holm's method.
…

For multivariate ordination, FT-ICR molecular intensities were Hellinger-transformed
prior to principal component analysis (PCA). Community-level differences were tested
via PERMANOVA on Bray–Curtis distances with 999 permutations…

A random forest regression with 500 trees and 5-fold cross-validation was trained to
predict DOC from the joint feature matrix (basic_soil ∪ dom_optics ∪ fticr_indices).
Feature importance was further interpreted via SHAP values…

…
```

## `figure_captions.md` — 骨架

```markdown
## Figure 1. Treatment effects on dissolved organic carbon (DOC) and SUVA254.

- EN: Boxplots of (A) DOC (mg L⁻¹) and (B) SUVA254 (L mg⁻¹ m⁻¹) across CK and three
  biochar treatments (BC400, BC700, BC1000; n = 2 per group). Boxes denote interquartile
  ranges, horizontal lines medians, whiskers 1.5×IQR, and points individual replicates.
  Different letters above boxes indicate significant differences (Tukey HSD for (A);
  Dunn with Holm for (B); α = 0.05). The replicate BC700_R2 of DBC is flagged
  (replicate_qc_decision.csv: flag_in_caption).
- ZH: 不同生物炭处理的 DOC(A)与 SUVA254(B)。CK 与 BC400/700/1000 共 4 组,每组 n=2;
  字母不同表示组间显著差异(α=0.05)。
- source_fig_id: boxplot__dom_optics__DOC, boxplot__dom_optics__SUVA254
- source_polished_path: results/<run_id>/figures/polished/...png
- data_origin: tests=[test_001, test_007], replicate_qc=[BC700_R2/DBC]

## Figure 2. ...
```

## `evidence_map.json` — 机器索引

每段(§/sub-section)对应一组 evidence。Reporting Agent 完成后写出。

```json
{
  "run_id": "...",
  "documents": {
    "report_zh.md": {
      "§4_DOC": {"tests": ["test_001"], "figures": ["boxplot__dom_optics__DOC"]},
      "§6_PCA": {"multivariate": ["mv_001"], "figures": ["pca_biplot"]}
    },
    "results_en_draft.md": {
      "3.1_DOC_increase": {"tests": ["test_001"]},
      "3.3_PERMANOVA": {"multivariate": ["mv_002"]}
    },
    "methods_en.md": {
      "2.X.statistical": {"derived_from": ["statistical_decision_tree.yaml@v1.3.0",
        "tests[*].method", "tests[*].posthoc.method", "stats_preferences.multiple_comparison"]}
    },
    "figure_captions.md": {
      "Figure_1": {"figures": ["boxplot__dom_optics__DOC", "boxplot__dom_optics__SUVA254"],
                   "tests": ["test_001", "test_007"]}
    }
  },
  "unverified_statements": []
}
```

`unverified_statements` 非空时,Reporting Agent 必须在 `reporting_log.md` 中**显著**汇报。

## 严禁事项

- ❌ 写入 `tables/`、`figures/`(含 polished/)、`workflow_knowledge/*`
- ❌ 修改 `analysis_summary.json` / `qa_summary.json`
- ❌ 不带 evidence 的句子(必须 `[UNVERIFIED]` 或删掉)
- ❌ 在 Methods 中写 "approximately"、"about"、"around" 等模糊词替代具体参数
- ❌ 在 figure caption 中写解释性 / 评论性语言
- ❌ 在 results_en_draft.md 中讨论机制("This may be due to …")
- ❌ 引用 polished 之外的 figure 路径
- ❌ 使用 `analysis_summary.json` 之外的数据(包括 Lit Agent 的文献结论)作为本次结果
