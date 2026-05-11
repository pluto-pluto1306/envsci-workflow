# Results QA & Figure Polish Input Contract

## 必备输入(全部 read-only)

| 字段 | 来源 | 用途 |
|------|------|------|
| `runs/<run_id>/analysis_summary.json` | Data Analysis | 检查统计/图表登记一致性 |
| `runs/<run_id>/analysis_log.md` | Data Analysis | 上下文(警告、错误) |
| `runs/<run_id>/replicate_qc.csv` | Data Analysis | 平行样异常列表 |
| `results/<run_id>/tables/*` | Data Analysis | 检验表、posthoc 表、模块指标表 |
| `results/<run_id>/figures/*` | Data Analysis | 待 polish 的 draft 图 |
| `results/<run_id>/figures/<fig_id>.metadata.json` | Data Analysis | 每张图的渲染参数 |
| `workflow_knowledge/plot_style.yaml` | 知识层 | polish 强制规则 |
| `workflow_knowledge/statistical_decision_tree.yaml` | 知识层 | 统计-数据结构匹配判定 |
| `workflow_knowledge/manuscript_style.md` | 知识层 | 报告精度、显著性符号风格 |
| `workflow_knowledge/variable_dictionary.yaml` | 知识层 | 变量正式名、单位、CV 阈值 |
| `workflow_knowledge/<专题>_rules.yaml` | 知识层 | DOM/FT-ICR/BC-DBC 模块的图表特殊规则 |
| `runs/<run_id>/run_manifest.yaml` | Orchestrator | knowledge_version 校对 |
| Orchestrator brief | `runs/<run_id>/handoff/qa/brief.md` | 任务侧重(若有) |

## Orchestrator brief 内容

```markdown
# QA Brief
- run_id: ...
- previous_da_status: success
- low_power: true
- focus:
    - 重点核查 PCA biplot ellipse 是否 ci95
    - 重点核查显著性标记一致性(letters vs annotations)
- skip_polish: false
- target_for_publication: ES&T              # 影响 figure 尺寸 / 字体
```

## 输入校验(Agent 自查)

开始前必查:

- [ ] `analysis_summary.json` 顶层字段全(see DA output_contract)
- [ ] `analysis_summary.json.tests[]` 与 `figures[]` 数量与 `analysis_log.md` 描述一致
- [ ] 启用模块的对应表与图存在(对照 DA output_contract)
- [ ] `plot_style.yaml` 与 `analysis_summary.json.figures[*].style_source` 中记录的 version 一致
- [ ] `run_manifest.yaml.knowledge_hashes.plot_style.yaml` 等于当前文件 SHA-256(否则知识层在 DA 之后被改过 → block)

任一失败 → 写 `runs/<run_id>/blocking_issues_for_qa.md` 并停止。

## 不接受的输入

- DA status != success(应让 Orchestrator 先解决 DA 错误)
- 缺 `analysis_summary.json`(Reporting Agent 也无法工作)
- 用户指示"忽略统计-数据结构匹配核查" — 拒绝
- 用户提供"额外的 figure"要求一并 polish(应当是 DA 产物 + metadata.json,否则不接收)
