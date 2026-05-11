# Literature-to-Workflow Checklist

每篇论文提取**完毕后**逐条核对。任一不通过即不得交付给 Orchestrator。

## 准入检查(开始前)

- [ ] 论文文件存在且能通过文本提取(PDF 非扫描件)
- [ ] 含 Methods、Results、Statistical analysis 段(任一缺失则标 `incomplete: true`,继续提取但卡片头标明)
- [ ] 已读取全部 `workflow_knowledge/*` 用于对照

## 6 维度提取核对

### 1. 研究思路
- [ ] 主问题(1 条)
- [ ] 假设(0-3 条;无则填 `null`,不要瞎编)
- [ ] 每条带 `source: {file, page, quote}`

### 2. 数据类型
- [ ] 列出全部测量量(对照 `variable_dictionary.yaml` 的术语,使用统一名称)
- [ ] 单位与本项目一致;不一致时在 `notes` 字段标明换算
- [ ] 仪器型号(若文献只写厂商则记厂商)
- [ ] 采样时间/地点/频率

### 3. 实验设计
- [ ] 因子与水平
- [ ] 平行样数(若 <3 在 notes 标注)
- [ ] 区组、随机化策略
- [ ] 微宇宙/田间/野外 → 记录环境条件 (T、湿度、土层深度等)

### 4. 统计方法
- [ ] 检验名(英文术语 + 软件)
- [ ] 前提检验(Shapiro/Levene 是否做)
- [ ] 多重比较(Tukey/Dunn/Games-Howell/Holm 等)
- [ ] 效应量(η², ω², Cohen's d 等)
- [ ] 报告精度(p 值多少位、均值多少位)
- [ ] 与 `statistical_decision_tree.yaml` 对照,标识 aligned / divergent

### 5. 图表形式
- [ ] 每张主图(Fig.1, Fig.2, …)单独一节
- [ ] 类型 + 主题 + 美学(配色、误差棒、ellipse、显著性字母)
- [ ] 与 `plot_style.yaml` 对照,标识差异
- [ ] SI 图视情况(高价值时记录,否则跳过并在 notes 中说明)

### 6. 结果表达方式
- [ ] 至少 3 个典型句式(差异、关联、动态)
- [ ] 句式中保留统计参数报告格式(F、df、p、效应量)

## 来源校验(强制)

- [ ] **每个**填了内容的字段都有 `source`
- [ ] 引文 ≤30 词
- [ ] 引文为原文**逐字**,未翻译、未改写
- [ ] page 是 PDF 页码,不是期刊页码
- [ ] 多源时使用 `quote_combined` + `synthesized: true`

## 工作流对照(§7)

- [ ] 已遍历 6 维度,逐项对照 `workflow_knowledge/*`
- [ ] 偏差列入"候选 proposal"
- [ ] 已根据偏差严重度排序(高:可能改变结论;中:风格差异;低:可忽略)

## Proposal 生成核对

- [ ] **不为了凑数**生成提案
- [ ] 每条提案含: 触发文献+引文 / 影响文件 / 现状 / 提议 / 风险 / 回退 / 推荐决策
- [ ] 不直接修改 `workflow_knowledge/*`
- [ ] 多论文冲突时,提案中**并列**两种方案

## 文件输出核对

- [ ] `literature_card_<short_id>.md` 每篇一份
- [ ] `workflow_update_proposal.md` 全部论文共一份
- [ ] `lit_extract_log.md` 已更新本批状态
- [ ] 阻塞情形已写 `blocking_issues_for_lit.md`
- [ ] 卡片 frontmatter 含 `workflow_version`(取自当前 workflow_changelog.md)

## 拒绝执行的情形

- 用户要求"总结这篇论文" → 拒绝,告诉用户这是综述任务,不属于本 Agent。
- 用户让你"翻译全文" → 拒绝。
- 用户让你"评价这篇论文质量" → 拒绝。
- 用户让你"基于这篇论文给我们的数据写一段结论" → 拒绝,转交 Reporting Agent(且只能在 Data Analysis 完成后)。

## 永远不要做的事

- ❌ 直接修改 `workflow_knowledge/*.yaml`
- ❌ 提取出文献中没有的"行业惯例"
- ❌ 把多篇论文的方法合并写在同一卡片
- ❌ 修改 Orchestrator 写好的 `run_manifest.yaml`
- ❌ 从外网下载论文(只处理 Orchestrator 打包到 handoff/lit/ 的文件)
