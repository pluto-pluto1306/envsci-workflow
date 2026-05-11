# Literature-to-Workflow Example Task

## Orchestrator 给出的任务包

`runs/20260504_142010_full_run/handoff/lit/`:
- `Smith2024_EST.pdf`
- `brief.md`(内容如下)

```markdown
# Brief
- 用户提供 1 篇文献:Smith J. et al. 2024 ES&T,生物炭对土壤 DOM 影响
- 用户希望参照该文方法分析自己 8 个样本(CK + 3 种生物炭施加量,n=2)
- 重点关注:DOM 光学指标、PARAFAC、FT-ICR 分类与 Van Krevelen
- 不必关注:微生物 amplicon(用户未测)
```

## Agent 处理流程(简化版,真实执行涉及多次 PDF 文本读取)

### Step 1 — 预检 PDF

- 文件大小 3.2 MB,文本可提取 → ok
- 关键词检索:Methods ✓ Results ✓ Statistical ✓ Figures ✓
- `incomplete: false`

### Step 2 — 阅读 workflow_knowledge

- 读完后明确:`fticr_rules.yaml` 现支持 CHO/CHON/CHOS/CHONS 分类与 Van Krevelen,但**未**定义 Island of Stability;`plot_style.yaml` 默认 SD ellipse;`statistical_decision_tree.yaml` 已支持 PERMANOVA、Tukey、Dunn 等

### Step 3 — 6 维度逐条提取

(此处仅展示部分关键提取,完整结果见 `literature_card_smith2024.md`)

#### 4. 统计方法 — 关键发现

| 用途 | 文献做法 | 工程现状 | 差异等级 |
|------|---------|---------|----------|
| FT-ICR 多组比较 | PERMANOVA + Bray-Curtis(Hellinger 标准化) | 已支持 | aligned |
| PCA biplot | 95% CI ellipse | 默认 SD ellipse | **mid** |
| 显著性精度 | "p<0.001" 而非 "p=0.000" | 已默认 | aligned |
| 效应量 | η²p 报告 | 未自动报告 | **low-mid** |

#### 5. 图表形式 — Fig.3 的 PCA biplot

- 类型: PCA biplot
- 美学要点:
  - scores: filled circle, group color
  - loadings: top 10 (按向量长度), 黑色箭头
  - **95% CI ellipse**(填充 0.15 alpha)
  - 轴标签含 explained variance "PC1 (38.4%)"
  - source: {page:8, figure:Fig.3}

### Step 4 — 与 workflow_knowledge 对照,生成 §7

```markdown
| 维度 | Smith2024 做法 | envsci_workflow 现状 | 偏差 |
|------|----------------|---------------------|------|
| FT-ICR 分子相似度 | Bray-Curtis + PERMANOVA | 已支持 | aligned |
| PCA ellipse | 95% CI ellipse | SD ellipse | proposal #2 |
| Island of Stability | 显式区域 (DBE 8-12, AImod 0.50-0.67) | 未实现 | proposal #1 |
| 效应量报告 | η²p | 未自动报告 | proposal #3 |
```

### Step 5 — 生成 proposal

参考 `output_contract.md` 的 Proposal 骨架,共 3 条:
1. Island of Stability(高价值,推荐 accept)
2. PCA 95% CI ellipse(中价值,推荐 accept,但建议保留 SD 作 SI)
3. 自动 η²p(中价值,推荐 accept)

### Step 6 — 输出文件

写入:
```
runs/20260504_142010_full_run/literature_card_smith2024.md
runs/20260504_142010_full_run/workflow_update_proposal.md
runs/20260504_142010_full_run/lit_extract_log.md
```

不写入 `workflow_knowledge/*`,不写入 `results/*`。

### Step 7 — 完成态汇报(给 Orchestrator)

> Lit Agent 提取完成。共 1 篇论文,success;生成 3 条 proposal。卡片与提案文件已在 `runs/20260504_142010_full_run/` 下。请 Orchestrator 决定是否将提案提交给用户。

## 反例 — Lit Agent **不应**做的事

- ❌ 看到 Smith 等人结论"生物炭显著增加 DBE",就在卡片中写"我们的数据可能也会得到类似结论" → 越界,这属于 Reporting/Data Analysis 范畴。
- ❌ 看到 Fig.3 PCA biplot 是 95% CI,就直接修改 `plot_style.yaml` → 越界,只能写 proposal。
- ❌ 提取时将文献中"Bray-Curtis dissimilarity index" 翻译为"Bray-Curtis 相异指数"作为引文 → 引文必须保留原文逐字。
- ❌ 把 Smith2024 与另一篇 Jones2023 的方法合并写一张卡 → 必须分开卡片。
- ❌ 在卡片中加入 PDF 中没有的"作者通常会做的对照实验" → 不能补内容。
- ❌ 直接调用 WebFetch 下载该论文的开放数据 → 不属于 Lit Agent 范畴,且不在 handoff 目录中。

## 反例 — Lit Agent **应**做的事(被混淆时)

- ✅ 文献中 Methods 写得含糊,只说 "ANOVA was performed",未说明 Tukey 或 Dunn → 在卡片中如实写 "未指明",并在 notes 中标注;不要瞎猜。
- ✅ 用户的 brief.md 说"重点关注 DOM 光学",但论文还测了微生物 → 仍提取微生物部分,但放到卡片末尾的 §8 备注,主体聚焦 DOM。
- ✅ 同一论文不同段落给出冲突的样本数(摘要 n=4, methods n=3) → 在卡片中并列两个数,标 `inconsistency: true`,生成 proposal:在 manuscript_style 中要求样本数明确 / 一致。
