# 统计决策树精简参考

## 全局默认参数

- alpha: 0.05
- 多重比较: holm (备选: bh, bonferroni)
- 效应量: 必须报告 (η²p / Cohen's d / r / ε²)

## 样本量分层

| 层级 | 每组 n | Shapiro-Wilk | 推荐策略 |
|------|--------|--------------|---------|
| 充足 | ≥ 10 | 可靠 | 标准流程 |
| 中等 | 5~9 | 效力偏低 | + Q-Q 图目视 + 先验知识 |
| 小样本 | 3~4 | 不可靠 | 禁止仅凭 Shapiro 切换；优先置换检验 |
| 不足 | < 3 | 阻断 | 无法进行组间比较 |

## 路径速查

### 单因子, 2 组

| 正态性 | 方差齐性 | 方法 | 效应量 |
|--------|---------|------|--------|
| 通过 | 通过 | Student t-test | Cohen's d |
| 通过 | 不通过 | Welch t-test | Cohen's d |
| 不通过 | — | Mann-Whitney U | rank-biserial r |
| 小样本不确定 | — | Permutation Test | Cohen's d |

### 单因子, >2 组

| 正态性 | 方差齐性 | 方法 | 事后检验 | 效应量 |
|--------|---------|------|---------|--------|
| 通过 | 通过 | one-way ANOVA | Tukey HSD | η²p |
| 通过 | 不通过 | Welch ANOVA | Games-Howell | η²p |
| 不通过 | — | Kruskal-Wallis | Dunn | ε² |
| 小样本+方差不齐 | — | Welch ANOVA + 置换 p | Games-Howell | η²p |

### 双因子

- 正态+方差齐: two-way ANOVA (Type II SS) + Tukey per factor
- 假设违反: 警告 + 备选方案（aligned rank transform 或 log transform，需用户授权）

### 重复测量 / 区组

- Linear mixed-effects model (LMM)
- 每个 subject 至少 2 个时间点
- 随机效应: subject / block

### 多变量

| 方法 | 变换 | 距离 |
|------|------|------|
| PCA | Hellinger (组成型/FT-ICR) 或 z-score | — |
| PERMANOVA | — | Bray-Curtis (组成型) 或 Euclidean |
| Mantel | — | Euclidean × Bray-Curtis |
| Random Forest | — | — |

## 假设检验失败行为

| 情形 | 行为 |
|------|------|
| Shapiro 仅一组失败 | 切换至非参数路径 |
| Levene 失败 | 切换至方差不齐路径 |
| 两者都失败 | 切换至非参数路径 |
| 小样本 Shapiro 失败 | **禁止**仅凭此切换；需额外证据 |
| 某组零方差 | 跳过该变量 |
| 组 n < 3 | 跳过 Shapiro，警告 low power |

## p 值报告格式

- < 0.001: "p < 0.001"
- < 0.05: "p = {:.3f}"
- ≥ 0.05: "p = {:.3f}"
- 禁止: "p = 0.000", "p > 0.05"

## 统计量格式

- F: "F({df_num},{df_den}) = {value:.2f}"
- t: "t({df}) = {value:.2f}"
- χ²: "χ² = {value:.2f}" (Kruskal-Wallis)
- U: "U = {value:.0f}"
