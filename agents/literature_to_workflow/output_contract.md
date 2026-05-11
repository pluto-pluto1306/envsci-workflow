# Literature-to-Workflow Output Contract

Agent **只能**写入以下路径:

```
runs/<run_id>/literature_card_<short_id>.md          # 每篇一份
runs/<run_id>/workflow_update_proposal.md            # 全部论文共一份
runs/<run_id>/lit_extract_log.md                     # 调用日志
runs/<run_id>/blocking_issues_for_lit.md             # 仅当某篇阻塞
```

**严禁**写入 `workflow_knowledge/*`、`results/*`、其他 Agent 的目录。

## `literature_card_<short_id>.md` — 卡片骨架

字段名固定,不允许改写或省略;无内容时填 `null` 而非删除。

```markdown
---
short_id: smith2024
citation: Smith J. et al. (2024) ES&T 58(7): 3120-3133. DOI:10.1021/acs.est.3c08123
language: en
extracted_at: 2026-05-04T10:28:00+08:00
extracted_by: literature_to_workflow
workflow_version: v1.3.0
incomplete: false
---

# 1. 研究思路 (research_question)

## 1.1 主问题
- 描述: 不同热解温度的生物炭对土壤 DOM 分子组成的影响。
- source: {file: Smith2024.pdf, page: 1, quote: "...how pyrolysis temperature shapes the molecular composition of soil DOM..."}

## 1.2 关键假设
- H1: 高温生物炭(>700°C)主要释放高芳香性、富 BC 衍生分子。
  - source: {file: Smith2024.pdf, page: 2, quote: "We hypothesize that high-pyrolysis biochars preferentially export aromatic, BC-derived molecules"}

# 2. 数据类型 (data_types)

| 类别 | 测量量 | 仪器 | 单位 | 频率 | source |
|------|--------|------|------|------|--------|
| DOM 光学 | UV254, a350, SUVA254, SR | Shimadzu UV-2700 | a.u., L mg⁻¹ m⁻¹ | T0/T7/T28 | {page:3, quote:"..."} |
| DOM 荧光 | EEM → PARAFAC C1-C4 | Aqualog | R.U. | T0/T28 | {page:3, quote:"..."} |
| FT-ICR MS | molecular formula CHO/CHON/CHOS | 12 T solariX | n.d. | T0/T28 | {page:3-4, quote:"..."} |
| BC | B6CA + B5CA | GC-MS after BPCA | μmol g⁻¹ | T28 | {page:4, quote:"..."} |

# 3. 实验设计 (experimental_design)

```yaml
factors:
  - name: pyrolysis_temperature
    levels: [CK, BC400, BC700, BC1000]
  - name: sampling_time
    levels: [T0, T7, T28]
replicates_per_group: 4
blocking: null
randomization: complete random block
microcosm_volume_g: 50
incubation_temp_C: 25
moisture_pct_WHC: 60
```

source:
- {page: 2, quote: "Microcosms (n=4) were arranged in complete randomized blocks…"}

# 4. 统计方法 (statistical_methods)

| 用途 | 方法 | 前提检验 | 多重比较 | software | source |
|------|------|---------|---------|----------|--------|
| 单因子 4 组比较 | one-way ANOVA | Shapiro-Wilk + Levene | Tukey HSD | R 4.3.1 (`agricolae`) | {page:5} |
| 双因子 4×3 | two-way ANOVA + Type III SS | 同上 | Tukey HSD | R `car::Anova` | {page:5} |
| FT-ICR 分子组成相似度 | Bray-Curtis + PERMANOVA (999 perm) | n/a | n/a | R `vegan::adonis2` | {page:5} |
| PCA on FT-ICR | Hellinger 标准化 + PCA | n/a | n/a | R `vegan::rda` | {page:5} |

效应量: 报告 η²p
精度: 中位数 → 1 位小数,p < 0.001 报作 "p<0.001"

# 5. 图表形式 (figures)

## Fig.1
- 类型: stacked barplot
- 主题: PARAFAC 4 组分相对贡献
- 美学: 单色梯度 (灰→深红),误差棒 = SE
- source: {page:6, figure:Fig.1}

## Fig.3
- 类型: PCA biplot
- 主题: FT-ICR 分子组成
- 美学: 95% confidence ellipse,scores by group color,loadings as arrows (top 10 by length)
- source: {page:8, figure:Fig.3}

# 6. 结果表达方式 (result_phrasing)

典型句式 (按场景):

- 描述差异: "DBE was significantly higher in BC1000 than in CK (mean ± SD: 8.2 ± 0.4 vs 6.1 ± 0.5; one-way ANOVA, F(3,12)=24.1, p<0.001; Tukey HSD)."
- PCA 解读: "The first two PCs explained 64.7% of the total variance, separating BC700/BC1000 from CK/BC400 along PC1 (PERMANOVA F=12.4, p=0.001)."
- 时间动态: "From T0 to T28, the relative abundance of CHO compounds decreased by 15% in CK whereas it increased by 9% in BC1000 (two-way ANOVA, time × treatment: p=0.003)."

来源摘录与位置见 §4。

# 7. 与本项目工作流的对照

| 维度 | Smith2024 做法 | envsci_workflow 现状 | 偏差 |
|------|----------------|---------------------|------|
| FT-ICR 分子相似度 | Bray-Curtis + PERMANOVA | 已支持 | aligned |
| PCA ellipse | 95% CI ellipse | SD ellipse | 候选 proposal #2 |
| Island of Stability 区域 | 显式标记 (DBE 8-12, AImod 0.5-0.67) | 未实现 | 候选 proposal #1 |
| 效应量报告 | η²p | 未自动报告 | 候选 proposal #3 |

# 8. 备注 (free-text)

- 该论文 SI 中提供了 PARAFAC 模型 split-half 验证,可作为我们模型质控参考。
- 引文页码以 PDF 页为准,期刊编号为 3120-3133。
```

## `workflow_update_proposal.md` — 提案骨架

```markdown
# Workflow Update Proposals — generated <run_id>

> 由 literature_to_workflow 在 <run_id> 中生成,等待 Orchestrator 调度用户决策。
> 用户决策结果应由用户(或 Orchestrator 协助)写入 `workflow_knowledge/workflow_changelog.md` 并升级版本号。

## Proposal #1: 在 fticr_rules.yaml 增加 "Island of Stability" 区域

- 触发文献: smith2024 §3.2, page 7
  - quote: "We delineate an 'island of stability' in the Van Krevelen space defined by DBE 8-12 and AImod 0.50-0.67…"
- 影响文件: workflow_knowledge/fticr_rules.yaml
- 现状: 未定义此区域,Van Krevelen 着色按 CHO/CHON/CHOS/CHONS 分类
- 提议: 新增 region "island_of_stability",规则:
  ```yaml
  regions:
    island_of_stability:
      DBE: [8, 12]
      AImod: [0.50, 0.67]
      color: "#A03A2C"   # 与 plot_style.yaml hue3 对应
  ```
- 风险: 与现有 region 不冲突,但需更新 plot 函数渲染逻辑
- 回退: region 仅在 `--regions=island` 显式开启时生效,不影响现有行为
- 推荐用户决策: accept

## Proposal #2: PCA biplot 改用 95% confidence ellipse

- 触发文献: smith2024 §3.3, page 8 (Fig.3 caption)
- 影响文件: workflow_knowledge/plot_style.yaml(可能)+ envsci_workflow/plots/multivariate.py
- 现状: 默认 SD ellipse(1×SD)
- 提议: 默认改为 95% CI ellipse,保留 SD 作为可选
- 风险: 视觉上 ellipse 变大,可能改变 reviewer 对 cluster 重叠的解读
- 回退: 在 plot_style.yaml 增 `pca_ellipse: ci95 | sd1 | none`,默认 ci95
- 推荐用户决策: accept(但建议同时显示 SD,作 SI)

## Proposal #3: 自动报告效应量 η²p

- ...

(无提议时:本次提取未发现需更新规则)
```

## `lit_extract_log.md` — 日志骨架

```markdown
# Lit Extract Log — <run_id>

| 论文 | 状态 | 提取时间 | 卡片文件 | 提案数 |
|------|------|---------|----------|--------|
| smith2024 | success | 2026-05-04T10:28:00 | literature_card_smith2024.md | 3 |
| jones2023 | partial (Methods 段缺失) | … | literature_card_jones2023.md | 0 |

异常详情见 blocking_issues_for_lit.md。
```

## `blocking_issues_for_lit.md` — 仅在阻塞时

```markdown
# Lit Extract — Blocking Issues

## smith2024
- 无阻塞

## jones2023
- 阻塞类型: pdf_text_extraction_failed
- 详情: 该 PDF 是扫描件,未 OCR
- 建议: 用户预先 OCR 或提供 docx 版本
```

## 严禁事项

- ❌ 提案中**不能**直接写"已合并",必须等用户决策。
- ❌ 卡片中不能加入文献中没有的内容(包括"自由发挥的解读")。
- ❌ 引文不允许改写、翻译、合并。
- ❌ 不接受跨论文混合引文(每条 source 必须指向单一文件)。
