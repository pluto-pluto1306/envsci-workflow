# Reporting Example Task

## 输入(Orchestrator 打包)

`runs/20260504_142010_full_run/handoff/rep/brief.md`:

```markdown
# Reporting Brief
- run_id: 20260504_142010_full_run
- audience: {internal: true, journal: true}
- target_journal: ES&T
- style_strict: true
- low_power: true
- qa_blocked_for_reporting: false
- include_lit_phrasing_from: [smith2024]
- forbidden_topics: [mechanism_inference, hypothesis_testing_not_in_summary]
```

## Agent 实际工作流程

### Step 1 — 校对 + evidence map 预构建

读取 4 个核心文件并校对 sha256:

```python
import json, hashlib, yaml
from pathlib import Path

run = Path("runs/20260504_142010_full_run")
ana = json.load(open(run/"analysis_summary.json", encoding="utf-8"))
qa = json.load(open(run/"qa_summary.json", encoding="utf-8"))

assert qa["blocked_for_reporting"] is False
assert ana["run_id"] == qa["run_id"]
ana_hash = hashlib.sha256(open(run/"analysis_summary.json","rb").read()).hexdigest()
assert qa["analysis_summary_sha256"] == ana_hash
```

构建 evidence index:

```python
evidence = {
    "tests_by_var": {t["variable"]: t for t in ana["tests"]},
    "module_indices": ana["module_indices"],
    "mv": {m["id"]: m for m in ana["multivariate"]},
    "ml": ana.get("machine_learning"),
    "polished_figs": {f["fig_id"]: f for f in qa["polished_figures"]},
}
```

### Step 2 — 写 `report_zh.md`

打开模板,逐节填写。每节末尾追加 `<!-- evidence_map -->` 注释:

```markdown
# 4. 描述统计与组间差异
对 27 个变量做了组间比较;**显著(p<0.05)** 的有 14 个。

- DOC: CK 12.4 ± 0.6 mg/L → BC1000 28.9 ± 3.4 mg/L,one-way ANOVA F(3,4)=24.13,
  p=0.005,Tukey HSD 字母 a/a/ab/b(test_001;Fig. 1A)。
- SUVA254: Kruskal-Wallis χ²=8.9, p=0.041,Dunn(Holm)BC1000 vs CK p=0.038(test_007)。
- ……

<!-- evidence_map: §4
- DOC: tests=[test_001], figures=[boxplot__dom_optics__DOC]
- SUVA254: tests=[test_007], figures=[boxplot__dom_optics__SUVA254]
-->
```

### Step 3 — 写 `results_en_draft.md`

引用 Lit 卡片中的 phrasing 模板(只**句式**,不结论):

> Lit 卡 `literature_card_smith2024.md §6`:
> "DBE was significantly higher in BC1000 than in CK (mean ± SD: 8.2 ± 0.4 vs 6.1 ± 0.5;
>  one-way ANOVA, F(3,12)=24.1, p<0.001; Tukey HSD)."

照该结构写本次数据(数值替换为 `analysis_summary.json` 中的真实值):

```markdown
DOC was significantly higher in BC1000 than in CK (mean ± SD: 28.9 ± 3.4 vs 12.4 ± 0.6
mg L⁻¹; one-way ANOVA, F(3,4)=24.13, p=0.005, η²p=0.95; Tukey HSD; Fig. 1A).
```

注意:
- df 用本次的 (3, 4),不抄 Smith 的 (3, 12)
- p 用本次的 0.005,不抄 <0.001
- 不能写 "consistent with Smith et al. 2024"

### Step 4 — 写 `methods_en.md`

逐项展开决策树:

```markdown
Group differences for two-group comparisons employed Student's t-test when both groups
satisfied normality (Shapiro–Wilk p > 0.05) and equal variances (Levene p > 0.05),
Welch's t-test under unequal variances, and Mann–Whitney U otherwise. For ≥3-group
comparisons, normally distributed homoscedastic data were analysed with one-way ANOVA
followed by Tukey HSD; heteroscedastic but normal data with Welch ANOVA followed by
Games–Howell; non-normal data with Kruskal–Wallis followed by Dunn's test. All
post-hoc family-wise p-values were adjusted using Holm's method.
```

软件版本块直接从 `analysis_summary.json.tests[*].software` 抓:

```markdown
Statistical analyses were carried out in Python 3.13 using envsci_workflow v0.4.1
(SciPy 1.13.0, statsmodels 0.14.1, pingouin 0.5.x, scikit-learn 1.5.0).
```

### Step 5 — 写 `figure_captions.md`

逐 polished 图:

```markdown
## Figure 1. Treatment effects on DOC and SUVA254.

- EN: Boxplots of (A) DOC (mg L⁻¹) and (B) SUVA254 (L mg⁻¹ m⁻¹) across CK and three
  biochar treatments (n = 2 per group). Boxes denote interquartile ranges, horizontal
  lines medians, whiskers 1.5×IQR, and points individual replicates. Different letters
  above boxes indicate significant pairwise differences (Tukey HSD with Holm correction
  for (A); Dunn with Holm for (B); α = 0.05). Replicate BC700_R2 of DBC is flagged in
  panel B caption (group-level CV = 38.4%).
- ZH: 处理对 DOC(A)与 SUVA254(B)的影响。CK + BC400/700/1000 共 4 组,每组 n=2;
  字母不同表示组间显著差异(α=0.05)。
- source_fig_id: boxplot__dom_optics__DOC, boxplot__dom_optics__SUVA254
- source_polished_path:
  - results/<run_id>/figures/polished/boxplot__dom_optics__DOC.png
  - results/<run_id>/figures/polished/boxplot__dom_optics__SUVA254.png
- data_origin: tests=[test_001, test_007], replicate_qc=[BC700_R2/DBC]
```

### Step 6 — 写 `evidence_map.json`

合并 4 个文档的 evidence_map 注释 + figure caption 数据,写入 JSON。

### Step 7 — [UNVERIFIED] 自检

回扫 4 个文档:
- `report_zh.md` §5.2 提到 "highly aromatic 区域比例提升" → 检索 `module_indices.fticr`
  是否真有 `rel_abun_aromatic` 字段
- 若有 → ok;若无 → 该句必须改写或标 `[UNVERIFIED]`

### Step 8 — 完成态汇报

```
Reporting 完成。run_id=20260504_142010_full_run。

输出:
- results/<run_id>/reports/report_zh.md           ✓ 9 节
- results/<run_id>/reports/results_en_draft.md    ✓ 3 节(target=ES&T)
- results/<run_id>/reports/methods_en.md          ✓ 软件版本完整
- results/<run_id>/reports/figure_captions.md     ✓ 6 张 polished 图
- results/<run_id>/reports/evidence_map.json      ✓ 全覆盖

[UNVERIFIED] 数: 0
未引用 figure 的 polished 文件: 0
低样本量警告已在 §3 与 caption 中明确提示。

Lit phrasing 借鉴: smith2024 (PCA + PERMANOVA 句式)。
未引用 Lit 卡片中的文献结论。
```

## 反例 — Reporting Agent **不应**做的事

- ❌ 看到 SUVA254 显著上升,在 Discussion 风格的句子里写 "这表明高温炭释放更多
  芳香性物质" — 越界,Reporting 只汇报"是否",不解释"为什么"。
- ❌ 看到 Smith2024 卡片中说"高温生物炭显著增加 BC 衍生分子",在 Results 中写
  "consistent with the well-established increase in BC-derived molecules" — 严禁。
- ❌ 因为 n=2 让 p=0.05 边界结果不稳,自行写 "approximately significant" 替代 p=0.048。
- ❌ 把未跑过的 PERMDISP 在 Methods 中提一句"PERMDISP was performed to confirm…" —
  必须严格只描述 `analysis_summary.json` 中的项。
- ❌ 引用 draft 路径而非 polished 路径的 figure。
- ❌ 在 Methods 中写 "auto_compare was used to select tests" — 必须用学术术语展开。

## 反例 — Reporting Agent **应**做的事(被混淆时)

- ✅ DA 在 `analysis_summary.json` 中没记录某个变量的均值排序方向,但 caption 需要写
  "increased from CK to BC1000":Reporting 自己读 descriptive_stats.csv,确认方向,
  然后写。这不是编造,是对已登记数据的查询。
- ✅ Lit 卡片提供了一句 "DOC ranged from X to Y mg L⁻¹ across treatments",本次数据
  的 X、Y 不同:把句式借走,用本次数值。这是 phrasing 借鉴,合规。
- ✅ Methods 中 ML 部分的 `n_estimators=500` 与 cv_folds=5 必须从 `analysis_summary.json`
  里抓,不要默认或想当然写 100。
- ✅ 用户在 brief 中说 "也写一段 Discussion":拒绝(超职责),建议交给人写。
