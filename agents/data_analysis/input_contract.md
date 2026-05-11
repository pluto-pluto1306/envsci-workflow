# Data Analysis Input Contract

## 必备输入

| 字段 | 来源 | 用途 |
|------|------|------|
| `project_config.yaml` | 项目根 | 实验设计、模块开关、统计偏好 |
| `metadata.csv` 或 `metadata.xlsx` | `paths.data_dir/` | SampleID + 分组列 |
| 模块对应原始表 | `paths.data_dir/` | 见下表 |
| `workflow_knowledge/*.yaml` | 项目知识层 | 规则、阈值、决策树(只读) |
| `workflow_knowledge/plot_style.yaml` | 项目知识层 | 图表强制样式(只读) |
| Orchestrator 注入的 brief | `runs/<run_id>/handoff/da/brief.md` | 任务侧重、Lit Agent 决策 |

## 启用模块对应必备表

| modules_enabled | 必备表(在 `paths.data_dir/` 下) |
|-----------------|----------------------------------|
| `soil` | `basic_soil.csv` |
| `dom_optics` | `dom_optics.csv` |
| `parafac` | `parafac_components.csv` |
| `fticr` | `fticr_formula.csv` |
| `bc_dbc` | `bpca_black_carbon.csv` |
| `microbiome` | `otu_table.csv` + `taxonomy.csv` |

字段名必须与 `workflow_knowledge/variable_dictionary.yaml` 一致。不一致 → Agent 自行尝试**别名映射**(也来自 dictionary),仍失败则 block 并写 `analysis_log.md` 中的 `column_mismatch` 段。

## metadata.csv 必备列

```
SampleID  (主键,字符串)
+ project_config.yaml 中 experiment.factors[*].name 全部
+ replicate_id  (区分平行样,字符串/整数)
```

可选:
```
sampling_date | sampling_depth | weight_g | site
```

## Orchestrator brief 内容(由 Orchestrator 维护)

```markdown
# Data Analysis Brief
- run_id: 20260504_142010_full_run
- low_power: true                    # 影响是否启用 mixed model
- lit_proposal_decision:
    - proposal_1_island_of_stability: deferred (rule unchanged this run)
    - proposal_2_pca_ci95: accepted (rule already updated by user before this run)
    - proposal_3_eta2: deferred
- target_for_ml: DOC                  # 提供给 RandomForest+SHAP
- focus_modules: [dom_optics, fticr]
- skip_modules: [microbiome]          # 用户未测
- knowledge_version: v1.3.0
```

## 输入校验(Agent 自查)

开始前**必查**:

- [ ] `metadata.csv` 含 `SampleID` 列,无重复
- [ ] 启用模块的原始表存在
- [ ] 各表 SampleID **完全匹配**(集合相等);不等则在 log 中列出差集,并 block
- [ ] `replicates_per_group` 与实际数据一致;不一致警告(允许继续,在 summary 中标 `replicate_count_mismatch: true`)
- [ ] `project_config.stats_preferences.alpha` ∈ (0, 0.1]
- [ ] `workflow_knowledge/*.yaml` 全部能解析

任一失败 → 写 `runs/<run_id>/blocking_issues_for_da.md`,通知 Orchestrator,**不要尝试"凑活跑"**。

## 不接受的输入

- 用户上传的"已处理表"(看起来已经做过 PCA/统计 的产物表) — 必须从原始测量出发
- 缺单位的数值列(变量字典中要求带单位的)
- 跨项目混合的 metadata(SampleID 命名规则不一致)
- 用户口头提供的"参数"(如 alpha=0.1)未写入 `project_config.yaml` 的
