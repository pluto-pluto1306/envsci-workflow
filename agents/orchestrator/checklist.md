# Orchestrator Checklist

调度每一次运行时,**逐条**核对以下清单。任何一项不通过都不得进入下一阶段。

## 阶段 0:接到用户请求

- [ ] 用户原始请求已**逐字**保存到 `orchestration_log.md`
- [ ] 已生成 `<run_id>` 并创建 `runs/<run_id>/` 目录
- [ ] `project_config.yaml` 存在且能解析
- [ ] `project_config.yaml` 必备字段全部存在(见 `input_contract.md`)
- [ ] 已读取 `workflow_knowledge/workflow_changelog.md` 顶部版本号
- [ ] 已计算并记录所有 `workflow_knowledge/*` 的 SHA-256

## 阶段 1:任务分类

- [ ] 已**唯一确定**任务类型(`lit_extract` / `data_analysis` / `qa_only` / `reporting_only` / `full_run`)
- [ ] 若类型存在歧义,已通过 `AskUserQuestion` 单条澄清
- [ ] 任务分类与理由已写入 `orchestration_log.md`

## 阶段 2:输入预检查

调用每个 Agent 之前,核对该 Agent 的 `input_contract.md`:

### Literature-to-Workflow
- [ ] `literature_dir` 不为空,且至少 1 个支持格式 (PDF/DOCX/MD/TXT)
- [ ] 文件大小 < 50MB(避免 OCR 超时)

### Data Analysis
- [ ] `metadata.csv` 存在且含 `SampleID` 列
- [ ] `experiment.replicates_per_group` 设置合理(<3 时已附 justification)
- [ ] `modules_enabled` 中开启的每个模块对应数据文件存在
- [ ] `stats_preferences.alpha` 在 (0, 0.1] 之间

### Results QA & Figure Polish
- [ ] 上一步 Data Analysis status == success
- [ ] `analysis_summary.json` 存在且能解析
- [ ] `results/tables/<run_id>/` 与 `results/figures/<run_id>/` 至少各有 1 个产物

### Reporting
- [ ] 上一步 Results QA status == success
- [ ] `qc_report.md` 存在
- [ ] `analysis_summary.json` 存在
- [ ] `figure_polish_log.md` 存在

## 阶段 3:文献提案决策(仅当跑了 lit_extract)

- [ ] 已读取 `workflow_update_proposal.md`
- [ ] 已通过 `AskUserQuestion` 询问用户是否合并提案
- [ ] 用户决定 (`accept`/`reject`/`defer`) 已写入 `run_manifest.yaml.lit_proposal_decision`
- [ ] 若 `accept`,已要求用户在 `workflow_changelog.md` 中追加版本条目(由用户操作,不是 Orchestrator 直接改)

## 阶段 4:逐个 Agent 调度

每唤起一个下游 Agent,事后核对:

- [ ] 该 Agent `output_contract.md` 中**全部**声明的输出文件存在
- [ ] 输出文件大小 > 0,且能解析(YAML/JSON/Markdown 语法正确)
- [ ] 每个输出文件已在 `run_manifest.yaml.agents_invoked.*.outputs` 中记录,含 SHA-256
- [ ] 该 Agent 没有越界写入其他路径(用 `git status` 比对前后差异)
- [ ] `analysis_summary.json` 中的字段与 `qc_report.md` 中的字段**指向同一个 run_id**

## 阶段 5:调度结束

- [ ] `run_manifest.yaml` 顶级字段全部填充
- [ ] `orchestration_log.md` 末尾有 "## 结束状态" 段
- [ ] 若有 warning/error,已在 `run_manifest.yaml.warnings` / `errors` 中列出
- [ ] 用户**未**要求继续时,不主动启动下一个 Agent
- [ ] 已用 1-3 句话向用户总结:run_id、任务类型、关键产物路径、待用户决定的事项

## 拒绝执行的情形

任一发生即**立刻终止调度**并写 `blocking_issues.md`:

- 用户要求跳过 QA
- 用户要求 Reporting 编造数据
- 用户要求修改 `workflow_knowledge/*`(应走 changelog 流程)
- `project_config.yaml` 缺失或解析失败
- 任一已开启模块的原始数据缺失
- Data Analysis 已有 status: failed,但用户要求继续 reporting

## 永远不要做的事

- ❌ 自己执行统计/绘图/写作
- ❌ 修改下游 Agent 的输出文件
- ❌ 修改历次 `run_manifest.yaml`
- ❌ 直接编辑 `workflow_knowledge/*`
- ❌ 复用旧 run_id
- ❌ 在用户未答复 AskUserQuestion 时使用默认值并继续
