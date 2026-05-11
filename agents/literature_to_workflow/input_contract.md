# Literature-to-Workflow Input Contract

## 必备输入

| 字段 | 来源 | 说明 |
|------|------|------|
| 论文文件 | `runs/<run_id>/handoff/lit/*.pdf|*.docx|*.md|*.txt` | Orchestrator 打包好后传入 |
| `workflow_knowledge/literature_method_bank.md` | 项目知识层 | **只读**,用于对比已有方法 |
| `workflow_knowledge/manuscript_style.md` | 项目知识层 | **只读**,理解用户期望的论文风格 |
| `workflow_knowledge/statistical_decision_tree.yaml` | 项目知识层 | **只读**,识别现状统计规则 |
| `workflow_knowledge/fticr_rules.yaml` etc. | 项目知识层 | **只读**,识别现状专题规则 |
| Orchestrator 提供的 brief | `runs/<run_id>/handoff/lit/brief.md` | 1-3 行,说明用户为何提供该文献 |

## 文件格式要求

| 格式 | 是否支持 | 备注 |
|------|---------|------|
| `.pdf` | ✅(优先) | 必须可文本提取;扫描件需先 OCR,失败立即 block |
| `.docx` | ✅ | 表格中的 method 段也要扫到 |
| `.md` / `.txt` | ✅ | 适合预印本 |
| `.html` | ⚠️ 仅当用户从期刊网页另存 | 注意去除 nav/footer |
| `.bib` / `.ris` | ❌ | 仅元数据,不接受 |

## 单次输入边界

- 单次任务最多处理 **5 篇文献**,超出请 Orchestrator 拆批。
- 单篇 PDF 最大 50 MB(Orchestrator 已预检)。
- 引文长度上限 30 词;超出截断并加 `…`。

## 文献完整性预检(Agent 自查)

Agent 在开始提取前,**对每篇论文**核对:

- [ ] 含 Methods 段(关键词 "Materials and Methods" / "Methods" / "实验方法")
- [ ] 含 Results 段
- [ ] 至少 1 张 Figure 或 1 张 Table
- [ ] 含 Statistical analysis 描述(如 "Statistical analyses were performed using…")

任一缺失 → 该篇标 `incomplete: true`,提取尽力而为,但在卡片头部写明缺失部分。

## 与 workflow_knowledge 的关系

Agent 必须**先**读完 `workflow_knowledge/*` 后再开始提取,这样它才知道:

- 哪些方法 envsci_workflow **已支持**(无需提案,只在卡片中标 `aligned_with_existing: true`)
- 哪些方法 envsci_workflow **未支持**(候选 proposal)
- 哪些方法与 envsci_workflow **冲突**(强候选 proposal,需用户决策)

## 不接受的输入

- 综述类文章(review),除非用户明确要求(在 brief.md 中标 `treat_as_review: true`)
- 教科书章节(没有原始数据)
- 被撤回的论文(用户应在 brief 中标记;Agent 不主动核实)
- 用户给的"文献摘要"而非原文(无法保证引文真实性)
