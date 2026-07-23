# 统计决策树速查（v1.5.0）

完整规则以 `workflow_knowledge/statistical_decision_tree.yaml` 为准；实现入口为 `envsci_workflow.stats.auto_compare`。

## 前置阻断

| 情形 | 行为 |
|---|---|
| 少于 2 组 | 阻断 |
| 任一组 n < 3 | 阻断推断，保留描述统计 |
| 任一组零方差 | 阻断该变量的推断 |

## 样本量分层

| 层级 | 最小组 n | 主规则 |
|---|---:|---|
| adequate | >= 10 | 使用标准诊断路径 |
| moderate | 5–9 | 正态性为低效能诊断；非正态路径追加置换敏感性分析 |
| small | 3–4 | Shapiro 不作为自动开关；置换检验为主 |
| insufficient | < 3 | 阻断 |

## 两组

| 情形 | Primary | Sensitivity | 效应量 |
|---|---|---|---|
| small | 两侧均值差置换检验 | Mann-Whitney U | Hedges' g |
| normal + equal variance | Student t | — | Hedges' g |
| normal + unequal variance | Welch t | — | Hedges' g |
| non-normal | Mann-Whitney U | moderate 时追加置换 | rank-biserial r |

## 多组

| 情形 | Primary | Post-hoc | 效应量 |
|---|---|---|---|
| small | 学生化 Welch F 置换 | Dunn + Holm（探索性） | eta squared |
| normal + equal variance | one-way ANOVA | Tukey HSD | eta squared |
| normal + unequal variance | Welch ANOVA | Games-Howell | eta squared |
| non-normal | Kruskal-Wallis | Dunn + Holm | epsilon squared |

Welch ANOVA 使用仓库内实现；失败时不得静默降级为普通 ANOVA。

## 多重比较

- Dunn 配对比较默认 Holm。
- 同一来源表内多个变量的 omnibus p 值默认 Holm。
- 汇总表同时保留 `p` 和 `p_adj`。

## 必须输出

`decision_tree_version`、`decision_path`、样本量层级、统计量、自由度、原始/校正 p 值、效应量、区间、假设违背、警告及敏感性分析。

## 设计限制

配对、重复测量、区组、空间/时间相关、GLM 和删失数据不由 `auto_compare` 自动选择。PERMANOVA 需 PERMDISP；受限设计需受限置换。
