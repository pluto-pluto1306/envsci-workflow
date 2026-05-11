# Orchestrator Input Contract

## 必备输入

| 字段 | 类型 | 来源 | 说明 |
|------|------|------|------|
| `user_request` | string (自然语言) | 用户当前对话 | 原始请求,需保留全文写入 `orchestration_log.md` |
| `project_config.yaml` | YAML 文件 | 项目根目录 | 见下文必备字段 |
| `workflow_knowledge/workflow_changelog.md` | Markdown | 项目 | 用于读取版本号 |

## `project_config.yaml` 必备字段

```yaml
project:
  name: <str>                  # 项目代号,例如 "biochar_2026"
  contact: <str>               # 通讯人邮箱
  language: zh-CN              # 默认输出语言

paths:
  data_dir: <str>              # 原始数据所在目录(相对项目根)
  literature_dir: <str>        # 文献 PDF/MD 存放目录
  result_dir: <str>            # 输出根目录(默认 results/)
  runs_dir: <str>              # manifest/日志根目录(默认 runs/)

experiment:
  design: <one_way | two_way | repeated_measures | longitudinal | observational>
  factors:                     # 实验因子,顺序与 metadata 列名一致
    - name: <str>
      levels: [<str>, ...]
  replicates_per_group: <int>  # 平行样数;<3 必须显式声明 reason
  blocking_var: <str|null>     # 区组变量,无填 null
  random_var: <str|null>       # 重复测量主体,无填 null

modules_enabled:               # 启用哪些专题
  soil: <bool>
  dom_optics: <bool>
  parafac: <bool>
  fticr: <bool>
  bc_dbc: <bool>
  microbiome: <bool>

stats_preferences:
  alpha: 0.05
  multiple_comparison: <holm | bh | bonferroni>
  parametric_default: auto      # auto = 跟随正态/方差齐性判定

reporting:
  audience: <internal | journal>
  target_journal: <str|null>    # 影响 Methods/Results 风格
```

任一字段缺失 → 拒绝调度,在 `blocking_issues.md` 写明缺哪个键。

## 可选输入

| 字段 | 何时使用 |
|------|----------|
| `user_attached_pdfs[]` | 用户在请求中附带文献(触发 lit_extract) |
| `previous_run_id` | 用户希望复用上一次结果(增量分析) |
| `target_figures[]` | 用户指定需要哪几张图(只跑 plot 部分) |
| `target_tests[]` | 用户指定要做的特定统计 |

## 输入校验细则

1. `project_config.yaml` 必须能用 `pyyaml` 解析,失败 → blocking。
2. `paths.data_dir` 必须存在,且至少存在 `metadata.csv` 或 `metadata.xlsx`。
3. `experiment.replicates_per_group < 3` 且 `experiment.design ≠ observational` 时,必须在 `project_config.yaml` 同级提供 `low_replicate_justification.md`,否则警告(允许继续,但 manifest 会标 `low_power: true`)。
4. `modules_enabled` 中开启的每个模块,对应数据文件必须存在(具体名见 `workflow_knowledge/variable_dictionary.yaml.required_files`)。
5. 若用户 `target_journal` 是常见高水平期刊(Nature 系列、ES&T、GCB、SBB 等),Orchestrator 在调度 Reporting 时附带 `style_strict: true` 标志。

## 不接受的输入

- 直接的代码片段、SQL 查询、未声明用途的二进制文件。
- 多个互相冲突的 `project_config.yaml`(只允许一个生效配置)。
- 用户直接传入的"假设性结果"用于汇报(必须由 Data Analysis 真正算出)。
