# Reporting Input Contract

## 必备输入(全部 read-only)

| 字段 | 来源 | 用途 |
|------|------|------|
| `runs/<run_id>/analysis_summary.json` | DA | **唯一**结果事实来源 |
| `runs/<run_id>/analysis_log.md` | DA | 上下文(警告、错误)|
| `runs/<run_id>/qa_summary.json` | QA | QA 结论、可发表性、推荐项 |
| `runs/<run_id>/qc_report.md` | QA | 平行样决策、显著性一致性 |
| `runs/<run_id>/replicate_qc_decision.csv` | QA | caption 中是否标 outlier |
| `runs/<run_id>/literature_card_*.md` | Lit (可选) | phrasing 借鉴(**不**做结论 import)|
| `results/<run_id>/figures/polished/*` | QA | figure 引用必须用 polished 版 |
| `results/<run_id>/tables/*` | DA | 报告中引用的表 |
| `workflow_knowledge/manuscript_style.md` | 知识层 | 风格 / 精度 / 句式模板 |
| `workflow_knowledge/variable_dictionary.yaml` | 知识层 | 正式名 / 单位 / 仪器 |
| `workflow_knowledge/literature_method_bank.md` | 知识层 | Methods 段标准 phrasing |
| `runs/<run_id>/run_manifest.yaml` | Orchestrator | 版本、SHA-256 |
| Orchestrator brief | `runs/<run_id>/handoff/rep/brief.md` | 写作侧重(audience、target_journal)|

## Orchestrator brief 内容

```markdown
# Reporting Brief
- run_id: 20260504_142010_full_run
- audience:
    - internal: true        # 出 report_zh.md
    - journal: true         # 出 results_en_draft.md + methods_en.md + figure_captions.md
- target_journal: ES&T
- style_strict: true        # journal 严格模式
- low_power: true
- qa_blocked_for_reporting: false  # Orchestrator 已确认 QA 通过
- include_lit_phrasing_from: [smith2024]
- forbidden_topics:
    - mechanism_inference
    - hypothesis_testing_not_in_summary
```

## 输入校验(Agent 自查)

开始前必查:

- [ ] `qa_summary.json.blocked_for_reporting == false`
- [ ] `analysis_summary.json` 与 `qa_summary.json` 的 `run_id` 相同
- [ ] `qa_summary.json.analysis_summary_sha256` 等于当前 `analysis_summary.json` 的 SHA-256(防止 DA 在 QA 之后被改)
- [ ] `polished/` 子目录存在,每个 `figures[*]` 都有对应的 polished 版本
- [ ] `manuscript_style.md` 与 `literature_method_bank.md` 已加载

任一失败 → `runs/<run_id>/blocking_issues_for_rep.md`。

## 不接受的输入

- `qa_blocked_for_reporting: true`(Orchestrator 应当先解决再调度本 Agent)
- 用户提供"想要的结论"让你"补"分析支持 — 拒绝
- 用户上传"自己写好的 Discussion"让你接续 — 拒绝(Discussion 由人写,不在本 Agent 范畴)
- 用户要求"参照另一篇文献的结论框架来组织 Results" — 拒绝(只能借 phrasing,不能借结论)
