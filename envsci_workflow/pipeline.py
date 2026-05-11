"""端到端工作流:数据读取 -> QC -> 描述/检验 -> 专题指标 -> 多变量 -> 报告。"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import numpy as np
import pandas as pd

from .data_io import DataLoader
from .modules import bc_dbc as bc_mod
from .modules import dom as dom_mod
from .modules import fticr as fticr_mod
from .modules import soil as soil_mod
from .multivariate.distance import compute_distance_matrix, mantel_test, permanova
from .multivariate.ml import random_forest_regression, shap_summary
from .multivariate.ordination import run_pca, run_rda
from .plots import barplot, boxplot, correlation_heatmap, pca_biplot
from .qc import QualityControl
from .stats import (
    auto_compare,
    descriptive_stats,
    levene_test,
    linear_mixed_model,
    normality_summary,
    summary_pvalue_table,
    two_way_anova,
)
from .utils import ensure_dir, get_logger, numeric_columns

log = get_logger(__name__)


@dataclass
class EnvSciPipeline:
    data_dir: str | Path
    result_dir: str | Path = "results"
    group_col: str = "Treatment"
    secondary_group_col: Optional[str] = None
    min_replicate: int = 3

    loader: Optional[DataLoader] = None
    tables: Dict[str, pd.DataFrame] = field(default_factory=dict)
    qc_reports: Dict[str, pd.DataFrame] = field(default_factory=dict)
    results: Dict[str, object] = field(default_factory=dict)

    def __post_init__(self):
        ensure_dir(Path(self.result_dir) / "tables")
        ensure_dir(Path(self.result_dir) / "figures")
        ensure_dir(Path(self.result_dir) / "reports")

    # -----------------------------------------------------------------------
    # 1. 数据读取
    # -----------------------------------------------------------------------
    def load_all(self) -> Dict[str, pd.DataFrame]:
        self.loader = DataLoader(self.data_dir)
        self.tables = self.loader.load_all()
        summary = self.loader.summary()
        summary.to_csv(Path(self.result_dir) / "tables" / "00_loaded_tables.csv",
                       index=False, encoding="utf-8-sig")
        log.info(f"已加载 {len(self.tables)} 张表: {list(self.tables.keys())}")
        return self.tables

    # -----------------------------------------------------------------------
    # 2. 质量控制
    # -----------------------------------------------------------------------
    def run_qc(self) -> Dict[str, pd.DataFrame]:
        if not self.tables:
            self.load_all()
        meta = self.tables.get("metadata")
        group_cols = []
        if meta is not None:
            if self.group_col in meta.columns:
                group_cols.append(self.group_col)
            if self.secondary_group_col and self.secondary_group_col in meta.columns:
                group_cols.append(self.secondary_group_col)
        qc = QualityControl(self.tables, reference="metadata",
                            group_cols=group_cols, min_replicate=self.min_replicate)
        self.qc_reports = qc.run()
        qc.export(Path(self.result_dir) / "tables" / "qc")
        return self.qc_reports

    # -----------------------------------------------------------------------
    # 3. 描述统计 + 正态性 + 方差齐性
    # -----------------------------------------------------------------------
    def run_descriptive(self) -> pd.DataFrame:
        if not self.tables:
            self.load_all()
        meta = self.tables.get("metadata")
        all_desc = []
        all_norm = []
        for name, df in self.tables.items():
            if name == "metadata" or "SampleID" not in df.columns:
                continue
            joined = df
            if meta is not None and self.group_col in meta.columns:
                joined = df.merge(meta[["SampleID", self.group_col]], on="SampleID", how="left")
            cols = numeric_columns(joined, exclude=["SampleID"])
            if not cols:
                continue
            desc = descriptive_stats(joined, columns=cols, group_col=self.group_col if self.group_col in joined.columns else None)
            desc.insert(0, "table", name)
            all_desc.append(desc)
            if self.group_col in joined.columns:
                norm = normality_summary(joined, value_cols=cols, group_col=self.group_col)
                norm.insert(0, "table", name)
                all_norm.append(norm)
        desc_df = pd.concat(all_desc, ignore_index=True) if all_desc else pd.DataFrame()
        norm_df = pd.concat(all_norm, ignore_index=True) if all_norm else pd.DataFrame()
        desc_df.to_csv(Path(self.result_dir) / "tables" / "01_descriptive_stats.csv",
                       index=False, encoding="utf-8-sig")
        if not norm_df.empty:
            norm_df.to_csv(Path(self.result_dir) / "tables" / "02_normality_levene.csv",
                           index=False, encoding="utf-8-sig")
        self.results["descriptive"] = desc_df
        self.results["normality"] = norm_df
        return desc_df

    # -----------------------------------------------------------------------
    # 4. 自动组间比较
    # -----------------------------------------------------------------------
    def run_group_comparison(
        self,
        value_cols: Optional[Iterable[str]] = None,
        group_col: Optional[str] = None,
        plot: bool = True,
        group_order: Optional[Iterable[str]] = None,
        fig_subdir: Optional[str] = None,
        table_suffix: Optional[str] = None,
        exclude_cols: Optional[Iterable[str]] = None,
    ) -> pd.DataFrame:
        if not self.tables:
            self.load_all()
        meta = self.tables.get("metadata")
        gcol = group_col or self.group_col
        if meta is None or gcol not in meta.columns:
            log.warning(f"metadata 中无分组列 {gcol},跳过组间比较")
            return pd.DataFrame()

        order = list(group_order) if group_order else None
        excl = set(exclude_cols or [])
        all_results = []
        all_posthoc = []
        for name, df in self.tables.items():
            if name == "metadata" or "SampleID" not in df.columns:
                continue
            joined = df.merge(meta[["SampleID", gcol]], on="SampleID", how="left")
            cols = list(value_cols) if value_cols else numeric_columns(joined, exclude=["SampleID"])
            cols = [c for c in cols if c not in excl]
            for c in cols:
                if c not in joined.columns:
                    continue
                try:
                    res = auto_compare(joined, value_col=c, group_col=gcol)
                except Exception as e:
                    log.warning(f"{c} 分析失败: {e}")
                    continue
                if res.get("method") is None:
                    continue
                res["table"] = name
                all_results.append(res)
                if not res["posthoc"].empty:
                    ph = res["posthoc"].copy()
                    ph.insert(0, "variable", c)
                    ph.insert(0, "table", name)
                    all_posthoc.append(ph)
                if plot:
                    sub = "group_comparison" if fig_subdir is None else fig_subdir
                    fig_dir = Path(self.result_dir) / "figures" / sub
                    fig_dir.mkdir(parents=True, exist_ok=True)
                    try:
                        boxplot(joined, c, gcol, letters=res.get("letters"),
                                title=f"{name} | {c}",
                                order=order,
                                save_path=fig_dir / f"{name}__{c}__box.png")
                        barplot(joined, c, gcol, letters=res.get("letters"),
                                title=f"{name} | {c}",
                                order=order,
                                save_path=fig_dir / f"{name}__{c}__bar.png")
                    except Exception as e:
                        log.warning(f"绘图失败 {c}: {e}")
        summary = summary_pvalue_table(all_results)
        suffix = f"_{table_suffix}" if table_suffix else ""
        if not summary.empty:
            summary.to_csv(Path(self.result_dir) / "tables" / f"03_group_comparison{suffix}.csv",
                           index=False, encoding="utf-8-sig")
        if all_posthoc:
            pd.concat(all_posthoc, ignore_index=True).to_csv(
                Path(self.result_dir) / "tables" / f"03b_posthoc{suffix}.csv",
                index=False, encoding="utf-8-sig")
        self.results[f"group_comparison{suffix}"] = summary
        return summary

    def run_two_way_anova(self, value_cols: Iterable[str],
                          factor_a: Optional[str] = None,
                          factor_b: Optional[str] = None) -> pd.DataFrame:
        meta = self.tables.get("metadata")
        if meta is None:
            return pd.DataFrame()
        fa = factor_a or self.group_col
        fb = factor_b or self.secondary_group_col
        if not fa or not fb or fa not in meta.columns or fb not in meta.columns:
            log.warning("缺少双因素列,跳过 two-way ANOVA")
            return pd.DataFrame()
        rows = []
        for name, df in self.tables.items():
            if "SampleID" not in df.columns:
                continue
            joined = df.merge(meta[["SampleID", fa, fb]], on="SampleID", how="left")
            for c in value_cols:
                if c not in joined.columns:
                    continue
                try:
                    tbl = two_way_anova(joined, c, fa, fb)
                    tbl.insert(0, "table", name)
                    rows.append(tbl)
                except Exception as e:
                    log.warning(f"two-way ANOVA {c} 失败: {e}")
        if rows:
            out = pd.concat(rows, ignore_index=True)
            out.to_csv(Path(self.result_dir) / "tables" / "04_two_way_anova.csv",
                       index=False, encoding="utf-8-sig")
            self.results["two_way_anova"] = out
            return out
        return pd.DataFrame()

    def run_lmm(self, value_col: str, fixed_effects: Iterable[str], random_effect: str,
                re_formula: Optional[str] = None) -> dict:
        meta = self.tables.get("metadata")
        if meta is None:
            log.warning("无 metadata,跳过 LMM")
            return {}
        # 把 metadata 与所有数据合并 (取所有表中含 value_col 的)
        df_v = None
        for _, df in self.tables.items():
            if value_col in df.columns and "SampleID" in df.columns:
                df_v = df[["SampleID", value_col]]
                break
        if df_v is None:
            log.warning(f"未找到列 {value_col}")
            return {}
        joined = df_v.merge(meta, on="SampleID", how="left")
        res = linear_mixed_model(joined, value_col, fixed_effects, random_effect, re_formula)
        if "coef" in res:
            res["coef"].to_csv(Path(self.result_dir) / "tables" / f"05_lmm__{value_col}.csv",
                               index=False, encoding="utf-8-sig")
        self.results[f"lmm_{value_col}"] = res
        return res

    # -----------------------------------------------------------------------
    # 5. 专题指标
    # -----------------------------------------------------------------------
    def run_dom_indices(self) -> pd.DataFrame:
        out = dom_mod.compute_dom_indices(
            self.tables.get("dom_optics"),
            self.tables.get("parafac_components"),
            self.tables.get("dissolved_pool"),
        )
        if not out.empty:
            out.to_csv(Path(self.result_dir) / "tables" / "10_dom_indices.csv",
                       index=False, encoding="utf-8-sig")
        self.results["dom_indices"] = out
        return out

    def run_fticr_indices(self, intensity_cols: Optional[Iterable[str]] = None) -> dict:
        formula_df = self.tables.get("fticr_formula")
        if formula_df is None:
            log.warning("无 fticr_formula 表,跳过 FT-ICR 分析")
            return {}
        # intensity 列 = SampleID 在 metadata 中,formula 表中也作为列出现
        if intensity_cols is None:
            meta = self.tables.get("metadata")
            ids = meta["SampleID"].astype(str).tolist() if meta is not None else []
            intensity_cols = [c for c in formula_df.columns if c in ids]
        out = fticr_mod.compute_fticr_pipeline(formula_df, intensity_cols=intensity_cols)
        if not out.get("formula_indices", pd.DataFrame()).empty:
            out["formula_indices"].to_csv(
                Path(self.result_dir) / "tables" / "11_fticr_formula_indices.csv",
                index=False, encoding="utf-8-sig")
        if not out.get("sample_summary", pd.DataFrame()).empty:
            out["sample_summary"].to_csv(
                Path(self.result_dir) / "tables" / "11b_fticr_sample_summary.csv",
                index=False, encoding="utf-8-sig")
        # Van Krevelen 图
        fig_dir = Path(self.result_dir) / "figures"
        try:
            fticr_mod.van_krevelen_plot(
                out["formula_indices"], color_by="VK_class",
                title="Van Krevelen plot",
                save_path=fig_dir / "11_van_krevelen.png")
        except Exception as e:
            log.warning(f"Van Krevelen 绘图失败: {e}")
        self.results["fticr"] = out
        return out

    def run_bc_dbc_indices(self) -> pd.DataFrame:
        bpca = self.tables.get("bpca_black_carbon")
        if bpca is None:
            log.warning("无 bpca_black_carbon 表,跳过 BC/DBC 分析")
            return pd.DataFrame()
        out = bc_mod.compute_bc_dbc_pipeline(
            bpca,
            basic_soil=self.tables.get("basic_soil"),
            dissolved_pool=self.tables.get("dissolved_pool"),
        )
        out.to_csv(Path(self.result_dir) / "tables" / "12_bc_dbc_indices.csv",
                   index=False, encoding="utf-8-sig")
        self.results["bc_dbc"] = out
        return out

    # -----------------------------------------------------------------------
    # 6. 多变量
    # -----------------------------------------------------------------------
    def assemble_feature_matrix(
        self, tables: Optional[Iterable[str]] = None,
        exclude_cols: Optional[Iterable[str]] = None,
    ) -> pd.DataFrame:
        """把多张表横向合并成一个 SampleID × features 矩阵。"""
        keep_tables = list(tables) if tables else [t for t in self.tables.keys() if t != "metadata"]
        excl = set(exclude_cols or [])
        out = None
        for t in keep_tables:
            df = self.tables.get(t)
            if df is None or "SampleID" not in df.columns:
                continue
            num = df.select_dtypes(include=[np.number]).copy()
            num.insert(0, "SampleID", df["SampleID"].astype(str))
            num = num.drop(columns=[c for c in num.columns if c in excl], errors="ignore")
            num = num.add_prefix("")  # 占位
            num.columns = ["SampleID"] + [f"{t}__{c}" for c in num.columns if c != "SampleID"]
            out = num if out is None else out.merge(num, on="SampleID", how="outer")
        return out if out is not None else pd.DataFrame()

    def run_multivariate(
        self,
        target: Optional[str] = None,
        feature_tables: Optional[Iterable[str]] = None,
        do_rf: bool = True,
        do_shap: bool = True,
    ) -> dict:
        feat = self.assemble_feature_matrix(tables=feature_tables)
        if feat.empty:
            log.warning("特征矩阵为空,跳过多变量分析")
            return {}
        feat_sids = feat["SampleID"].tolist()
        meta = self.tables.get("metadata")
        group_series = None
        if meta is not None and self.group_col in meta.columns:
            m = meta.set_index("SampleID")[self.group_col]
            group_series = m.reindex(feat_sids)
            group_series.name = self.group_col

        # PCA + biplot
        try:
            pca = run_pca(feat, sample_col="SampleID")
            pca["scores"].to_csv(Path(self.result_dir) / "tables" / "20_pca_scores.csv",
                                 encoding="utf-8-sig")
            pca["loadings"].to_csv(Path(self.result_dir) / "tables" / "20_pca_loadings.csv",
                                   encoding="utf-8-sig")
            pca_biplot(pca["scores"], pca["loadings"], pca["explained_var"],
                       group=group_series.loc[pca["scores"].index] if group_series is not None else None,
                       title="PCA biplot",
                       save_path=Path(self.result_dir) / "figures" / "20_pca_biplot.png")
            self.results["pca"] = pca
        except Exception as e:
            log.warning(f"PCA 失败: {e}")

        # 相关性热图
        try:
            X = feat.drop(columns=["SampleID"]).select_dtypes(include=[np.number])
            cor = correlation_heatmap(X.dropna(axis=1, thresh=int(len(X) * 0.7)),
                                      method="pearson",
                                      title="Correlation heatmap",
                                      save_path=Path(self.result_dir) / "figures" / "21_corr_heatmap.png")
            cor["r"].to_csv(Path(self.result_dir) / "tables" / "21_correlation_r.csv",
                            encoding="utf-8-sig")
            cor["p"].to_csv(Path(self.result_dir) / "tables" / "21_correlation_p.csv",
                            encoding="utf-8-sig")
        except Exception as e:
            log.warning(f"相关性热图失败: {e}")

        # PERMANOVA
        if group_series is not None and group_series.notna().sum() >= 4:
            try:
                D = compute_distance_matrix(feat.dropna(), sample_col="SampleID")
                # 对齐
                ids = D.index.tolist()
                g = group_series.reindex(ids).values
                mask = pd.notna(g)
                D2 = D.iloc[mask, mask] if mask.any() else D
                pna = permanova(D2, g[mask] if mask.any() else g)
                pd.DataFrame([pna]).to_csv(
                    Path(self.result_dir) / "tables" / "22_permanova.csv",
                    index=False, encoding="utf-8-sig")
                self.results["permanova"] = pna
            except Exception as e:
                log.warning(f"PERMANOVA 失败: {e}")

        # Random Forest + SHAP
        if target and do_rf:
            target_col = None
            for t, df in self.tables.items():
                if target in df.columns and "SampleID" in df.columns:
                    target_col = (t, target)
                    break
            if target_col:
                t, c = target_col
                ydf = self.tables[t][["SampleID", c]].copy()
                ydf["SampleID"] = ydf["SampleID"].astype(str)
                merged = feat.merge(ydf, on="SampleID", how="inner")
                X = merged.drop(columns=["SampleID", c])
                y = merged[c]
                # 过滤目标列出现在特征里(防止泄漏)
                X = X.loc[:, ~X.columns.str.endswith(f"__{c}")]
                try:
                    rf_res = random_forest_regression(X, y)
                    rf_res["importance"].to_csv(
                        Path(self.result_dir) / "tables" / f"23_rf_importance__{c}.csv",
                        index=False, encoding="utf-8-sig")
                    pd.DataFrame([rf_res["performance"]]).to_csv(
                        Path(self.result_dir) / "tables" / f"23_rf_performance__{c}.csv",
                        index=False, encoding="utf-8-sig")
                    self.results[f"rf_{c}"] = rf_res
                    if do_shap:
                        ms = shap_summary(rf_res["model"], rf_res["X_test"],
                                          save_path=Path(self.result_dir) / "figures" / f"24_shap__{c}.png")
                        if ms is not None:
                            ms.to_csv(Path(self.result_dir) / "tables" / f"24_shap_importance__{c}.csv",
                                      index=False, encoding="utf-8-sig")
                except Exception as e:
                    log.warning(f"RF/SHAP 失败 ({c}): {e}")

        return self.results

    # -----------------------------------------------------------------------
    # 7. Markdown 报告
    # -----------------------------------------------------------------------
    def export_report(self, name: str = "envsci_report.md") -> Path:
        rep_path = Path(self.result_dir) / "reports" / name
        ensure_dir(rep_path.parent)
        lines = ["# envsci_workflow 分析报告", ""]
        lines.append(f"- 数据目录: `{self.data_dir}`")
        lines.append(f"- 输出目录: `{self.result_dir}`")
        lines.append(f"- 主分组列: `{self.group_col}`")
        lines.append("")
        lines.append("## 1. 数据表概览")
        if self.loader is not None:
            for line in self.loader.summary().to_markdown(index=False).splitlines():
                lines.append(line)
        lines.append("\n## 2. 质量控制摘要")
        for k, df in self.qc_reports.items():
            lines.append(f"### {k} ({len(df)} 行)")
            if not df.empty:
                lines.append(df.head(20).to_markdown(index=False))
        lines.append("\n## 3. 统计分析关键结果")
        for k in ["descriptive", "normality", "group_comparison", "two_way_anova"]:
            r = self.results.get(k)
            if isinstance(r, pd.DataFrame) and not r.empty:
                lines.append(f"### {k}")
                lines.append(r.head(30).to_markdown(index=False))
        lines.append("\n## 4. 多变量分析")
        if "pca" in self.results:
            ev = self.results["pca"]["explained_var"][:5]
            lines.append("- PCA explained variance: " +
                         ", ".join(f"PC{i+1}={v*100:.1f}%" for i, v in enumerate(ev)))
        if "permanova" in self.results:
            lines.append(f"- PERMANOVA: F={self.results['permanova']['F']:.3f}, "
                         f"p={self.results['permanova']['p']:.3f}")
        for k, v in self.results.items():
            if k.startswith("rf_") and isinstance(v, dict):
                p = v.get("performance", {})
                lines.append(f"- Random Forest ({k.split('_', 1)[1]}): "
                             f"R²={p.get('r2_test', 'NA')}, RMSE={p.get('rmse_test', 'NA')}")
        rep_path.write_text("\n".join(lines), encoding="utf-8")
        log.info(f"报告写入: {rep_path}")
        return rep_path


# ---------------------------------------------------------------------------
# CLI 入口
# ---------------------------------------------------------------------------
def cli():
    parser = argparse.ArgumentParser(description="envsci_workflow 端到端运行")
    parser.add_argument("--data", required=True, help="数据目录")
    parser.add_argument("--out", default="results", help="输出目录")
    parser.add_argument("--group", default="Treatment", help="主分组列")
    parser.add_argument("--secondary", default=None, help="次分组列")
    parser.add_argument("--target", default=None, help="RF/SHAP 的目标变量")
    args = parser.parse_args()

    pipe = EnvSciPipeline(data_dir=args.data, result_dir=args.out,
                          group_col=args.group, secondary_group_col=args.secondary)
    pipe.load_all()
    pipe.run_qc()
    pipe.run_descriptive()
    pipe.run_group_comparison()
    pipe.run_dom_indices()
    pipe.run_fticr_indices()
    pipe.run_bc_dbc_indices()
    pipe.run_multivariate(target=args.target)
    pipe.export_report()


if __name__ == "__main__":
    cli()
