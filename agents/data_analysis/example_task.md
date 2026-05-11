# Data Analysis Example Task

## Orchestrator 给出的 brief

`runs/20260504_142010_full_run/handoff/da/brief.md`:

```markdown
# Data Analysis Brief
- run_id: 20260504_142010_full_run
- low_power: true                  # n=2,Lit 提的 ANOVA 仍跑,但效应解读保留
- knowledge_version: v1.3.0
- focus_modules: [dom_optics, fticr]
- skip_modules: [microbiome, bc_dbc]   # 用户未测
- target_for_ml: DOC
- lit_proposal_decision:
    - proposal_2_pca_ci95: accepted (规则已合并到 plot_style.yaml v1.3.0)
    - proposal_1_island_of_stability: deferred
- seed: 42
```

## Agent 编排脚本(Python,大致结构)

```python
import json, hashlib, os, time
from pathlib import Path
import numpy as np, pandas as pd
import yaml

from envsci_workflow.pipeline import EnvSciPipeline

RUN_ID = "20260504_142010_full_run"
CFG = yaml.safe_load(open("project_config.yaml", encoding="utf-8"))
RESULT_DIR = Path("results") / RUN_ID
np.random.seed(42)

pipe = EnvSciPipeline(
    data_dir=CFG["paths"]["data_dir"],
    result_dir=str(RESULT_DIR),
    group_col=CFG["experiment"]["factors"][0]["name"],
    secondary_group_col=(
        CFG["experiment"]["factors"][1]["name"]
        if len(CFG["experiment"]["factors"]) > 1 else None
    ),
    min_replicate=CFG["experiment"]["replicates_per_group"],
)

t0 = time.time()
pipe.load_all()
pipe.run_qc()
pipe.run_descriptive()
pipe.run_group_comparison()                 # 自动 Student/Welch/Mann-Whitney/ANOVA/Welch ANOVA/Kruskal-Wallis
if pipe.secondary_group_col:
    pipe.run_two_way_anova(value_cols=[c for c in pipe.tables["dom_optics"].columns if c != "SampleID"])
if CFG["modules_enabled"]["dom_optics"]:
    pipe.run_dom_indices()
if CFG["modules_enabled"]["fticr"]:
    pipe.run_fticr_indices()
if CFG["modules_enabled"]["bc_dbc"]:
    pipe.run_bc_dbc_indices()
pipe.run_multivariate(target="DOC")
pipe.export_report(name="envsci_report.md")  # pipeline 内置摘要(辅助)
```

## Agent 在 pipeline 之外**额外**做的事

### A. 把每次调用的方法/参数登记到 `analysis_summary.json`

`run_group_comparison` 内部已经在 `auto_compare` 返回 `dict` 中记录了 `method`、`stat`、`p`、`rationale`、`posthoc`、`letters`。Agent 必须把这些**逐项展开**到 summary 的 `tests[]` 数组,并补:

- `decision_path`:把 `rationale` 字符串映射到 `statistical_decision_tree.yaml` 的具体 path
- `effect_size`:对参数检验额外算 η²p / Cohen's d(pingouin)
- `assumption_violations`:从 `02_normality_levene.csv` 中读取并附加

### B. 写 `replicate_qc.csv`

读 `descriptive_stats.csv`,逐变量按组算 CV;CV > `variable_dictionary.yaml.cv_threshold[var]` 的样本-变量对追加到 `replicate_qc.csv`,**不**自动剔除。

### C. 为每张图补 `<fig_id>.metadata.json`

```json
{
  "fig_id": "boxplot__dom_optics__DOC",
  "function": "envsci_workflow.plots.basic.boxplot",
  "params": {
    "value_col": "DOC",
    "group_col": "Treatment",
    "letters": {"CK": "a", "BC400": "a", "BC700": "ab", "BC1000": "b"}
  },
  "style": {
    "palette": "DEFAULT_PALETTE_4 (envsci_workflow.plots.theme)",
    "font": "Microsoft YaHei (中文) / fallback",
    "figsize_inch": [4.0, 3.2],
    "dpi": 300
  },
  "polish_state": "draft"
}
```

### D. 输出 PDF 矢量版

pipeline 默认只出 PNG。Agent 在每张图生成后追加 `plt.savefig(<fig>.pdf)`,以便 Reporting Agent / 论文使用矢量版。

## Agent 完成态汇报(给 Orchestrator)

```
DA 完成。run_id=20260504_142010_full_run。

模块: dom_optics, fticr, multivariate, ML(target=DOC)
统计: 27 个变量,one-way ANOVA 18,Kruskal-Wallis 6,Welch ANOVA 3
显著(p<0.05): 14 个变量
PERMANOVA: F=12.4, p=0.001
RF (DOC): R²_cv=0.78±0.06

警告:
- low_power(n=2)
- BC700_R2 / DBC: CV=38.4% > 25%(已标 replicate_outlier,待 QA 决定)

产物路径:results/20260504_142010_full_run/{tables,figures,reports/envsci_report.md}
摘要文件:runs/20260504_142010_full_run/analysis_summary.json
```

## 反例 — DA Agent **不应**做的事

- ❌ 看到 BC700_R2 / DBC 的 CV 超阈,自行决定剔除并重跑 ANOVA — 应当只标记。
- ❌ 看到 SUVA254 非正态,跳过决策树自行选 robust ANOVA — 必须走 `auto_compare` → Kruskal-Wallis。
- ❌ 把 PCA biplot 的 ellipse 改成 SD 因为"看起来更紧凑" — 必须服从 `plot_style.yaml`。
- ❌ 在 `analysis_log.md` 中写 "BC1000 的 DOC 显著高于 CK,可能因为高温炭释放更多溶解性物质" — **解读**属于 Reporting Agent。
- ❌ 检测到部分变量 Shapiro p<0.05 后,自行 log 变换重跑参数检验 — 决策树未授权变换。如有需要,生成 proposal 让 Lit Agent / 用户决定。
- ❌ 因为 `bpca_black_carbon.csv` 不存在就报 success,不写 block — 必须 block。

## 反例 — DA Agent **应**做的事(被混淆时)

- ✅ 用户在 brief 中说"也跑一下 RDA":若 `EnvSciPipeline` 暴露了 `multivariate.ordination.run_rda`,直接调用并把结果加到 summary;若没暴露,**不要**自己写 RDA 代码 — 在 `blocking_issues_for_da.md` 中说明 "需要先在 envsci_workflow 中实装 run_rda"。
- ✅ 某变量在两组中样本全相同(零方差),`auto_compare` 抛异常:在 summary 中该变量标 `result: skipped_zero_variance`,不阻塞其他分析。
- ✅ 平行样数实际为 2,但 brief 声明 3:在 `data_quality.replicate_count_mismatch: true`,并继续(不阻塞,只警告)。
