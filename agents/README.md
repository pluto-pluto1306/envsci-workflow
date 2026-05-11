# envsci_workflow 多 Agent 协作体系

本目录定义了 envsci_workflow 项目的 5 个协作 Agent。每个 Agent 都是一个**独立、可单独唤起、职责互不重叠**的角色,通过文件交接 (file handoff) 协作,从不互相覆盖输出。

## Agent 一览

| 顺序 | Agent | 角色定位 | 主要输入 | 主要输出 |
|------|-------|----------|----------|----------|
| 0 | **Orchestrator** | 任务总调度 | 用户请求 + `project_config.yaml` | `run_manifest.yaml` + `orchestration_log.md` |
| 1 | **Literature-to-Workflow** | 文献逆向工程 | 用户上传的论文 (PDF/DOCX/MD) | `literature_card.md` + `workflow_update_proposal.md` |
| 2 | **Data Analysis** | 数据分析执行 | 原始数据 + `project_config.yaml` + `workflow_knowledge/*` | `analysis_log.md` + `results/tables/*.csv` + `results/figures/*.png` + `analysis_summary.json` |
| 3 | **Results QA & Figure Polish** | 结果与图表质控 | Data Analysis 的全部输出 + `plot_style.yaml` + `statistical_decision_tree.yaml` | `qc_report.md` + `figure_polish_log.md` + `results/figures/polished/*` |
| 4 | **Reporting** | 中英文撰写 | 上述所有上游 Agent 的输出 | `report_zh.md` + `results_en_draft.md` + `methods_en.md` + `figure_captions.md` |

## 核心原则

1. **职责边界清晰**:每个 Agent 只做自己 `agent_prompt.md` 中列出的事情;遇到越界请求必须回退给 Orchestrator。
2. **文件交接,不互相覆盖**:每个 Agent **只能写入自己 `output_contract.md` 中声明的路径**。读取上游产物只读不改。
3. **每次运行必须生成 `run_manifest.yaml`**:由 Orchestrator 创建,记录本次运行涉及的 Agent、版本号、输入输出文件 SHA-256、时间戳。
4. **文献提取必须保留来源**:每条提取条目带 `source: {file, page, quote}`。
5. **数据分析必须保留方法+参数**:每个统计/图表结果带 `method`、`params`、`software`、`seed`、`pipeline_version`。
6. **图表优化必须遵循 `plot_style.yaml`**:任何与之冲突的偏好都不得直接写死,需提交到 `workflow_changelog.md` 走升级流程。
7. **汇报 Agent 不得编造结论**:Reporting Agent 必须为每条声称的结果回链到 `analysis_summary.json` 中具体记录;无对应记录的句子必须删除或标注 `[UNVERIFIED]`。

## 目录约定

```
envsci_workflow/
├── agents/                     # ← 本目录,5 个 Agent 的契约
│   ├── orchestrator/
│   ├── literature_to_workflow/
│   ├── data_analysis/
│   ├── results_qa_figure_polish/
│   └── reporting/
├── workflow_knowledge/         # 跨 Agent 共享的"规则与字典"层
│   ├── variable_dictionary.yaml
│   ├── statistical_decision_tree.yaml
│   ├── dom_optics_rules.yaml
│   ├── fticr_rules.yaml
│   ├── bpca_black_carbon_rules.yaml
│   ├── plot_style.yaml
│   ├── manuscript_style.md
│   ├── literature_method_bank.md
│   └── workflow_changelog.md
├── runs/                       # 每次运行的 manifest 与日志(运行时生成)
│   └── YYYYMMDD_HHMMSS_<task>/
│       ├── run_manifest.yaml
│       ├── orchestration_log.md
│       └── ...
└── results/                    # 真实分析产物(运行时生成)
    ├── tables/
    ├── figures/
    └── reports/
```

## 唤起约定

- 用户向系统输入自然语言请求时,**默认首先进入 Orchestrator**。
- Orchestrator 解析任务类型后,通过文件 + 显式指令 (`call: data_analysis`、`call: reporting` 等) 唤起下游 Agent。
- 每个下游 Agent 只在其 `input_contract.md` 中声明的输入完备时才开始工作,缺项时回写 `blocking_issues.md` 给 Orchestrator。
