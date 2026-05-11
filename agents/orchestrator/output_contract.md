# Orchestrator Output Contract

Orchestrator **只能**写入以下两个路径中的文件,**不得**触碰下游 Agent 的产物路径:

```
runs/<run_id>/run_manifest.yaml
runs/<run_id>/orchestration_log.md
runs/<run_id>/blocking_issues.md     # 仅在调度被阻塞时生成
runs/<run_id>/handoff/                # 给下游 Agent 的输入打包目录
```

`<run_id>` 形如 `20260504_102530_full_run`,即 `时间戳_任务类型`,生成后整个调度生命周期内不可变。

## run_manifest.yaml — 完整骨架

```yaml
run_id: 20260504_102530_full_run
created_at: 2026-05-04T10:25:30+08:00      # ISO-8601 + 时区
created_by: orchestrator
workflow_version: v1.3.0                    # 取自 workflow_changelog.md 顶部
task_type: full_run                          # lit_extract | data_analysis | qa_only | reporting_only | full_run
project_config_path: project_config.yaml
project_config_sha256: <hex>

knowledge_hashes:                            # 用于结果可重现
  variable_dictionary.yaml: <hex>
  statistical_decision_tree.yaml: <hex>
  dom_optics_rules.yaml: <hex>
  fticr_rules.yaml: <hex>
  bpca_black_carbon_rules.yaml: <hex>
  plot_style.yaml: <hex>
  manuscript_style.md: <hex>
  literature_method_bank.md: <hex>

agents_invoked:                              # 按时间顺序
  - name: literature_to_workflow
    started_at: 2026-05-04T10:26:01+08:00
    finished_at: 2026-05-04T10:31:42+08:00
    status: success                         # success | failed | skipped
    inputs:
      - path: literature/Smith2024.pdf
        sha256: <hex>
    outputs:
      - path: runs/<run_id>/literature_card.md
        sha256: <hex>
      - path: runs/<run_id>/workflow_update_proposal.md
        sha256: <hex>
    notes: "提出 2 项规则升级建议,等待用户决定"

  - name: data_analysis
    started_at: ...
    finished_at: ...
    status: success
    inputs:
      - path: examples/example_data/metadata.csv
        sha256: <hex>
      - path: project_config.yaml
        sha256: <hex>
    outputs:
      - path: runs/<run_id>/analysis_log.md
      - path: results/tables/<run_id>/descriptive_stats.csv
      - path: results/figures/<run_id>/boxplot_DOC_by_Treatment.png
      - path: runs/<run_id>/analysis_summary.json
    pipeline_version: envsci_workflow==0.4.1
    seed: 42

  - name: results_qa_figure_polish
    ...

  - name: reporting
    ...

lit_proposal_decision: accept                 # 当 lit_extract 提了 proposal:accept|reject|defer
low_power: false
warnings: []
errors: []
```

### 字段约束

- 时间戳一律 ISO-8601 + 时区。
- SHA-256 必须是 64 位 hex。
- `agents_invoked` 必须**按时间顺序追加**,不允许重排。
- 同一 Agent 多次调用时,在 `name` 后追加 `_run2`、`_run3` 等。
- `outputs` 列表必须**与该 Agent 的 `output_contract.md` 一一对应**,缺一即视为 `status: failed`。

## orchestration_log.md — 结构

```markdown
# Orchestration Log: <run_id>

## 用户原始请求
> ……(逐字保留,不要总结)……

## 任务分类
- 任务类型: full_run
- 理由: 用户提供了一篇 PDF + 一批数据 + 要求"出汇报"

## 调度计划
1. literature_to_workflow → 解析 Smith2024.pdf
2. (用户决定) lit_proposal_decision = accept
3. data_analysis → 走 DOM + FT-ICR 模块
4. results_qa_figure_polish
5. reporting

## 调度执行
### Step 1: literature_to_workflow
- 起始: 2026-05-04T10:26:01+08:00
- 结束: 2026-05-04T10:31:42+08:00
- 状态: success
- 备注: …

### Step 2: …

## 结束状态
- 整体: success
- 警告: 0
- 错误: 0
```

## blocking_issues.md — 仅在阻塞时

```markdown
# Blocking Issues for <run_id>

| Agent | 缺失输入 | 用户应提供 | 严重度 |
|-------|----------|-----------|--------|
| data_analysis | examples/example_data/metadata.csv 缺 SampleID 列 | 检查 metadata 表头 | block |
| literature_to_workflow | literature/ 目录为空 | 上传 PDF | block |
```

阻塞时 Orchestrator 必须**结束本次调度,不写 success**。

## 严禁事项

- ❌ 写入 `results/tables/`、`results/figures/`、`results/reports/` —— 那是下游 Agent 的领地。
- ❌ 修改 `workflow_knowledge/*` —— 那要走 Literature-to-Workflow 的 proposal 流程。
- ❌ 删改已有 `run_manifest.yaml` —— 历次运行的 manifest 是不可变审计记录。
