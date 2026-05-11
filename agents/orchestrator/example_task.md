# Orchestrator Example Task

## 用户请求(原文)

> 我有一篇 Smith 等 2024 在 ES&T 上发的文章,讲生物炭对土壤 DOM 分子组成影响的。我们最近做了类似的实验,样本里有 metadata、basic_soil、dom_optics、fticr_formula 四张表,8 个样本(对照 vs 三种生物炭施加量,n=2)。能不能参考这篇文献的分析思路,把我们的数据从头跑一遍,最后给我中文汇报和英文 Results 段?

## Orchestrator 应当如何响应

### Step 1 — 接收与归档(0 工具调用)

向用户用 1 句话确认接到任务,并给出 run_id。**不开始调度**,先做预检查。

> 已接收任务,本次 run_id = `20260504_142010_full_run`。先检查输入完整性,2 分钟内反馈。

### Step 2 — 预检查(并行)

并行执行:
- 读取 `project_config.yaml`
- 列出 `literature_dir/` 内容
- 列出 `paths.data_dir/` 内容
- 读取 `workflow_knowledge/workflow_changelog.md` 顶部 5 行

**发现的问题**:
1. `experiment.replicates_per_group = 2`,且 `experiment.design = one_way`,**已超出推荐**(≥3)。需要 `low_replicate_justification.md`,但未提供。
2. `modules_enabled` 中 `dom_optics: true`、`fticr: true`,数据存在,通过。
3. 文献文件 `Smith2024_EST.pdf` 存在,3.2 MB,通过。

### Step 3 — 用 `AskUserQuestion` 一次性问清两个关键决策

```
Q1: 平行样数 n=2 < 推荐值 3。如何继续?
   A: 提供 low_replicate_justification.md 后继续(推荐)
   B: 直接继续,在 manifest 中标记 low_power=true
   C: 暂停,我去补做平行样

Q2: 文献提案若产出,如何处理?
   A: 提案内容先给我看,我决定(推荐)
   B: 自动 defer,本次运行不合并
   C: 自动 accept(高风险,不推荐)
```

### Step 4 — 制定调度计划(写入 orchestration_log.md)

```
1. literature_to_workflow ← Smith2024_EST.pdf
2. (用户决策) 提案处理
3. data_analysis ← metadata.csv + basic_soil.csv + dom_optics.csv + fticr_formula.csv
4. results_qa_figure_polish ← Step 3 全部输出
5. reporting ← Step 1 + Step 3 + Step 4 输出
```

### Step 5 — 逐个唤起下游 Agent

#### 唤起 Literature-to-Workflow

把以下打包到 `runs/20260504_142010_full_run/handoff/lit/`:
- `Smith2024_EST.pdf`(只读链接,不复制)
- `workflow_knowledge/literature_method_bank.md`(供对比参照)
- `workflow_knowledge/manuscript_style.md`(目标风格)
- 一段 brief:"用户希望复刻该文 DOM + FT-ICR 分析思路;n=2,low_power"

执行 → 等待 → 核对 `output_contract.md` → 通过 → 在 `run_manifest.yaml.agents_invoked` 追加记录。

#### 用户决策

读取 `workflow_update_proposal.md`,用一次 `AskUserQuestion` 提交给用户:

> Smith2024 提议:
> 1. 在 `fticr_rules.yaml` 中新增 `Island of Stability` 区域 (DBE 8-12, AImod 0.5-0.67)
> 2. PCA biplot 改用 95% confidence ellipse 而非 SD ellipse
> 是否合并?

把决定写入 manifest 的 `lit_proposal_decision`。

#### 唤起 Data Analysis

```
inputs:
  project_config.yaml
  metadata.csv, basic_soil.csv, dom_optics.csv, fticr_formula.csv
  workflow_knowledge/* (按 manifest 中记录的 hash)
  literature_card.md(参考用,只读)
context:
  low_power: true  # 影响是否启用 mixed model
```

#### 唤起 Results QA & Figure Polish

```
inputs:
  analysis_log.md, analysis_summary.json
  results/tables/<run_id>/*, results/figures/<run_id>/*
  plot_style.yaml
expected_outputs:
  qc_report.md, figure_polish_log.md, results/figures/polished/*
```

#### 唤起 Reporting

```
inputs:
  literature_card.md
  analysis_summary.json, analysis_log.md
  qc_report.md, figure_polish_log.md
  manuscript_style.md
audience: internal + journal-style draft
```

### Step 6 — 收尾

向用户输出最终 1 段总结(中文),3-5 行:

> 本次 run_id = 20260504_142010_full_run 已完成。文献提案 1 项已合并,1 项 defer。
> 主要产物:
> - 中文汇报:results/reports/20260504_142010_full_run/report_zh.md
> - 英文 Results 草稿:results/reports/.../results_en_draft.md
> - 已优化图 4 张:results/figures/polished/.../*.png
> 注意:n=2 已在 QC 中标记 low_power,效应解释请保留余地。

## 反例 — Orchestrator **不应**做的事

- ❌ 看到用户提到"算 SUVA254"就自己写代码计算 → 应当让 Data Analysis 干。
- ❌ 看到用户提到 PDF 文件名后立即调用 `WebFetch` 去找该论文 → 文献提取是 Lit Agent 的职责。
- ❌ 用户没回答 AskUserQuestion 就用默认值继续 → 必须等。
- ❌ Data Analysis 失败时直接告诉用户"我帮你写一段大致结论" → 严重越界,拒绝。
