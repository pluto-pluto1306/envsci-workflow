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
from .plots import (
    barplot, boxplot, correlation_heatmap, pca_biplot,
    grouped_violin, split_violin, facet_violin, violin_matrix,
    effect_size_plot, effect_size_matrix,
    qq_plot, residual_vs_fitted_plot, sd_comparison_plot,
    normality_dashboard, assumption_heatmap,
    ChartRecommender, ChartPlan, ChartType, CHART_LABELS,
    classify_indicators,
)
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
        plot: bool = False,
        plot_types: Optional[list[str]] = None,
        group_order: Optional[Iterable[str]] = None,
        fig_subdir: Optional[str] = None,
        table_suffix: Optional[str] = None,
        exclude_cols: Optional[Iterable[str]] = None,
        time_col: Optional[str] = None,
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
                res["table"] = name
                all_results.append(res)
                if res.get("method") is None:
                    continue
                if not res["posthoc"].empty:
                    ph = res["posthoc"].copy()
                    ph.insert(0, "variable", c)
                    ph.insert(0, "table", name)
                    all_posthoc.append(ph)
                if plot:
                    sub = "group_comparison" if fig_subdir is None else fig_subdir
                    fig_dir = Path(self.result_dir) / "figures" / sub
                    fig_dir.mkdir(parents=True, exist_ok=True)

                    # 默认图型(向后兼容)
                    default_plots = ["box", "bar"]
                    plots_to_make = plot_types or default_plots

                    for pt in plots_to_make:
                        pt = pt.lower().strip()
                        try:
                            if pt in ("box", "boxplot"):
                                boxplot(joined, c, gcol, letters=res.get("letters"),
                                        title=f"{name} | {c}",
                                        order=order,
                                        save_path=fig_dir / f"{name}__{c}__box.png")
                            elif pt in ("bar", "barplot"):
                                barplot(joined, c, gcol, letters=res.get("letters"),
                                        title=f"{name} | {c}",
                                        order=order,
                                        save_path=fig_dir / f"{name}__{c}__bar.png")
                            elif pt in ("violin", "split_violin", "grouped_violin"):
                                # grouped violin: 并排完整小提琴
                                gseries = joined[gcol]
                                if isinstance(gseries, pd.DataFrame):
                                    gseries = gseries.iloc[:, 0]
                                groups = gseries.dropna().unique()
                                hue_order = order or sorted(groups.astype(str))
                                if time_col and time_col in joined.columns:
                                    # 有时间维度: x=时间, hue=处理
                                    grouped_violin(
                                        joined, c, time_col, gcol,
                                        hue_order=hue_order,
                                        title=f"{name} | {c}",
                                        save_path=fig_dir / f"{name}__{c}__violin.png",
                                    )
                                else:
                                    grouped_violin(
                                        joined, c, gcol, gcol,
                                        hue_order=hue_order,
                                        title=f"{name} | {c}",
                                        save_path=fig_dir / f"{name}__{c}__violin.png",
                                    )
                            elif pt in ("effect_size", "effect", "cohen_d"):
                                gseries = joined[gcol]
                                if isinstance(gseries, pd.DataFrame):
                                    gseries = gseries.iloc[:, 0]
                                groups = gseries.dropna().unique()
                                if len(groups) == 2:
                                    effect_size_plot(
                                        joined, c, gcol,
                                        time_col=time_col,
                                        title=f"Effect size | {name} | {c}",
                                        save_path=fig_dir / f"{name}__{c}__effect_size.png",
                                    )
                                else:
                                    log.info(f"{c}: effect_size 当前仅支持 2 组,跳过")
                            else:
                                log.warning(f"未知 plot_type: {pt},跳过")
                        except Exception as e:
                            log.warning(f"绘图失败 {c} ({pt}): {e}")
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

        # 导出 BPCA 列分类报告（清洗阶段产物）
        classification = bc_mod.classify_bpca_columns(bpca)
        if not classification.empty:
            classification.to_csv(
                Path(self.result_dir) / "tables" / "12a_bpca_column_classification.csv",
                index=False, encoding="utf-8-sig")
            soil_cols = classification[classification["basis"] == "soil"]["column"].tolist()
            carbon_cols = classification[classification["basis"] == "carbon"]["column"].tolist()
            bc_cols = classification[classification["is_precalc_bc"]]["column"].tolist()
            log.info(
                f"BPCA 列分类: 土壤基 {soil_cols}, 碳基 {carbon_cols}, 预计算BC {bc_cols}")

        out = bc_mod.compute_bc_dbc_pipeline(
            bpca,
            basic_soil=self.tables.get("basic_soil"),
            dissolved_pool=self.tables.get("dissolved_pool"),
        )
        out.to_csv(Path(self.result_dir) / "tables" / "12b_bc_dbc_indices.csv",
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
    # 7. 交互式分析与图表计划 (新增)
    # -----------------------------------------------------------------------
    def generate_analysis_plan(
        self,
        table_name: Optional[str] = None,
        value_cols: Optional[Iterable[str]] = None,
        time_col: Optional[str] = None,
        user_overrides: Optional[dict[str, str]] = None,
    ) -> ChartPlan:
        """生成分析计划:数据结构诊断 + 图表推荐 + 用户覆盖。

        这是"分析讨论"环节的核心方法。它会:
        1. 扫描数据,识别指标类型(含量/比值/组成等)
        2. 推断数据结构(几组? 有时间序列?)
        3. 为每个指标推荐最佳图表
        4. 应用用户覆盖(如有)
        5. 输出可读的推荐计划

        Parameters
        ----------
        table_name : str, optional
            指定分析哪张数据表;为 None 时分析所有非 metadata 表
        value_cols : list[str], optional
            指定分析哪些列;为 None 时分析所有数值列
        time_col : str, optional
            时间列名(如 'Time', 'Month');用于推断时序设计
        user_overrides : dict
            用户逐条指定,格式 {指标名: 图表类型}
            图表类型: 'box', 'bar', 'violin', 'split_violin',
                     'effect_size', 'heatmap', 'scatter'

        Returns
        -------
        ChartPlan
            包含所有指标的推荐结果,可打印查看
        """
        if not self.tables:
            self.load_all()

        meta = self.tables.get("metadata")
        gcol = self.group_col

        all_cols = []
        tables_to_scan = []
        if table_name:
            if table_name not in self.tables:
                raise ValueError(f"表 {table_name} 不存在")
            tables_to_scan = [(table_name, self.tables[table_name])]
        else:
            tables_to_scan = [(n, df) for n, df in self.tables.items() if n != "metadata"]

        for name, df in tables_to_scan:
            if "SampleID" not in df.columns:
                continue
            joined = df
            if meta is not None and gcol in meta.columns:
                joined = df.merge(meta[["SampleID", gcol]], on="SampleID", how="left")
            cols = list(value_cols) if value_cols else numeric_columns(joined, exclude=["SampleID"])
            cols = [c for c in cols if c in joined.columns]
            all_cols.extend(cols)

        if not all_cols:
            log.warning("未找到可分析的数值列")
            return ChartPlan()

        # 推断数据结构:用第一张含数值的表
        sample_df = None
        for name, df in tables_to_scan:
            if "SampleID" in df.columns:
                sample_df = df
                if meta is not None and gcol in meta.columns:
                    sample_df = df.merge(meta[["SampleID", gcol]], on="SampleID", how="left")
                if time_col and time_col in sample_df.columns:
                    break
                if gcol in sample_df.columns:
                    break

        recommender = ChartRecommender(
            df=sample_df if sample_df is not None else pd.DataFrame(),
            group_col=gcol if sample_df is not None and gcol in sample_df.columns else None,
            time_col=time_col,
            hue_col=gcol if sample_df is not None and gcol in sample_df.columns else None,
        )

        # 转换用户覆盖字符串为 ChartType
        override_map = {}
        if user_overrides:
            type_alias = {
                "box": ChartType.BOXPLOT, "boxplot": ChartType.BOXPLOT,
                "bar": ChartType.BARplot, "barplot": ChartType.BARplot,
                "violin": ChartType.VIOLIN,
                "split_violin": ChartType.SPLIT_VIOLIN, "split": ChartType.SPLIT_VIOLIN,
                "facet_violin": ChartType.FACET_VIOLIN, "facet": ChartType.FACET_VIOLIN,
                "violin_matrix": ChartType.VIOLIN_MATRIX, "matrix": ChartType.VIOLIN_MATRIX,
                "effect_size": ChartType.EFFECT_SIZE, "effect": ChartType.EFFECT_SIZE,
                "cohen_d": ChartType.EFFECT_SIZE,
                "effect_size_matrix": ChartType.EFFECT_SIZE_MATRIX,
                "scatter": ChartType.SCATTER,
                "line": ChartType.LINE,
                "heatmap": ChartType.HEATMAP, "corr": ChartType.CORR_HEATMAP,
                "pca": ChartType.PCA_BIPLOT,
                "nmds": ChartType.NMDS,
                "stacked_bar": ChartType.STACKED_BAR,
                "van_krevelen": ChartType.VAN_KREVELEN, "vk": ChartType.VAN_KREVELEN,
            }
            for ind, pt in user_overrides.items():
                ct = type_alias.get(pt.lower().strip())
                if ct:
                    override_map[ind] = ct
                else:
                    log.warning(f"未知的图表类型 '{pt}'  for 指标 '{ind}',忽略")

        plan = recommender.generate_plan(all_cols, user_overrides=override_map)
        self.results["analysis_plan"] = plan

        # 保存计划到文件
        plan_dir = Path(self.result_dir) / "tables" / "plans"
        plan_dir.mkdir(parents=True, exist_ok=True)
        plan.export_plan(plan_dir / "00_chart_plan.csv")
        plan.summary_table().to_markdown(
            plan_dir / "00_chart_plan.md", index=False
        )
        log.info(f"分析计划已生成: {len(plan.recommendations)} 个指标")
        return plan

    # -----------------------------------------------------------------------
    # 7.5 统计假设诊断
    # -----------------------------------------------------------------------
    def run_diagnostics(
        self,
        value_cols: Optional[list[str]] = None,
        group_col: Optional[str] = None,
        fig_subdir: str = "diagnostics",
    ) -> dict:
        """统计假设诊断: Q-Q图、残差、方差对比、综合面板、假设检验热图。

        在 generate_analysis_plan() 之后、用户指定出图之前调用,
        用于支撑统计方法选择的合理性。

        Parameters
        ----------
        value_cols : list[str], optional
            要诊断的指标;为 None 时使用所有数值列
        group_col : str, optional
            分组列;为 None 时使用 self.group_col
        fig_subdir : str

        Returns
        -------
        dict
            {"qq": [paths], "residual": [paths], "sd": [paths],
             "dashboard": [paths], "heatmap": path, "data": DataFrame}
        """
        if not self.tables:
            self.load_all()

        meta = self.tables.get("metadata")
        gcol = group_col or self.group_col
        fig_dir = Path(self.result_dir) / "figures" / fig_subdir
        fig_dir.mkdir(parents=True, exist_ok=True)

        # 收集所有数值列
        if value_cols is None:
            value_cols = []
            for name, df in self.tables.items():
                if name == "metadata" or "SampleID" not in df.columns:
                    continue
                joined = df
                if meta is not None and gcol in meta.columns:
                    joined = df.merge(meta[["SampleID", gcol]], on="SampleID", how="left")
                value_cols.extend(numeric_columns(joined, exclude=["SampleID"]))
            value_cols = list(dict.fromkeys(value_cols))  # 去重保序

        # 为每个指标准备带分组的数据
        def get_joined(df, name):
            if meta is not None and gcol in meta.columns:
                return df.merge(meta[["SampleID", gcol]], on="SampleID", how="left")
            return df

        qq_paths, resid_paths, sd_paths, dash_paths = [], [], [], []

        for vc in value_cols:
            # 找到包含该列的表
            target = None
            for name, df in self.tables.items():
                if name == "metadata":
                    continue
                if vc in df.columns and "SampleID" in df.columns:
                    target = (name, df)
                    break
            if target is None:
                continue
            name, df = target
            joined = get_joined(df, name)

            if gcol not in joined.columns:
                continue

            groups = joined[gcol].dropna().unique()
            if len(groups) < 2:
                continue

            # Q-Q
            try:
                p = fig_dir / f"{name}__{vc}__qq.png"
                qq_plot(joined, vc, gcol, title=f"Q-Q: {vc}", save_path=p)
                qq_paths.append(p)
            except Exception as e:
                log.warning(f"Q-Q {vc} 失败: {e}")

            # 残差诊断
            try:
                p = fig_dir / f"{name}__{vc}__residual.png"
                residual_vs_fitted_plot(joined, vc, gcol, title=f"Residual: {vc}", save_path=p)
                resid_paths.append(p)
            except Exception as e:
                log.warning(f"Residual {vc} 失败: {e}")

            # SD对比
            try:
                p = fig_dir / f"{name}__{vc}__sd.png"
                sd_comparison_plot(joined, vc, gcol, title=f"SD: {vc}", save_path=p)
                sd_paths.append(p)
            except Exception as e:
                log.warning(f"SD {vc} 失败: {e}")

            # 4合1面板
            try:
                p = fig_dir / f"{name}__{vc}__dashboard.png"
                normality_dashboard(joined, vc, gcol, title=f"Dashboard: {vc}", save_path=p)
                dash_paths.append(p)
            except Exception as e:
                log.warning(f"Dashboard {vc} 失败: {e}")

        # 假设检验汇总热图 — 收集所有指标到一张表
        heatmap_path = None
        heatmap_data = None
        try:
            # 从各表中收集指标列,合并到 metadata 上
            merged = meta[["SampleID", gcol]].copy() if meta is not None else pd.DataFrame()
            for vc in value_cols:
                for name, df in self.tables.items():
                    if name == "metadata":
                        continue
                    if vc in df.columns and "SampleID" in df.columns:
                        sub = df[["SampleID", vc]].copy()
                        sub["SampleID"] = sub["SampleID"].astype(str)
                        merged["SampleID"] = merged["SampleID"].astype(str)
                        merged = merged.merge(sub, on="SampleID", how="outer")
                        break
            if not merged.empty and gcol in merged.columns:
                p = fig_dir / "00_assumption_heatmap.png"
                heatmap_data = assumption_heatmap(
                    merged, value_cols, gcol, save_path=p)
                heatmap_path = p
        except Exception as e:
            log.warning(f"Assumption heatmap 失败: {e}")

        if heatmap_data is not None and not heatmap_data.empty:
            heatmap_data.to_csv(
                Path(self.result_dir) / "tables" / "90_assumption_checks.csv",
                index=False, encoding="utf-8-sig")

        result = {
            "qq": qq_paths,
            "residual": resid_paths,
            "sd": sd_paths,
            "dashboard": dash_paths,
            "heatmap": heatmap_path,
            "data": heatmap_data,
        }
        self.results["diagnostics"] = result
        total = len(qq_paths) + len(resid_paths) + len(sd_paths) + len(dash_paths) + (1 if heatmap_path else 0)
        log.info(f"诊断图完成: 共 {total} 张")
        return result

    def run_chart_plan(
        self,
        plan: Optional[ChartPlan] = None,
        time_col: Optional[str] = None,
        fig_subdir: str = "chart_plan",
    ) -> dict[str, list[Path]]:
        """根据分析计划批量出图。

        如果未提供 plan,会自动调用 generate_analysis_plan() 生成。
        支持用户先查看计划、确认后再执行。

        Returns
        -------
        dict
            {指标名: [生成的图文件路径列表]}
        """
        if plan is None:
            plan = self.results.get("analysis_plan")
        if plan is None:
            plan = self.generate_analysis_plan(time_col=time_col)

        meta = self.tables.get("metadata")
        gcol = self.group_col
        fig_dir = Path(self.result_dir) / "figures" / fig_subdir
        fig_dir.mkdir(parents=True, exist_ok=True)

        generated: dict[str, list[Path]] = {}

        for rec in plan.recommendations:
            col = rec.indicator
            chart_type = rec.final_chart()

            # 找到包含该列的表
            target_df = None
            target_name = None
            for name, df in self.tables.items():
                if name == "metadata":
                    continue
                if col in df.columns and "SampleID" in df.columns:
                    target_df = df
                    target_name = name
                    break

            if target_df is None:
                log.warning(f"未找到包含列 {col} 的数据表")
                continue

            joined = target_df
            if meta is not None and gcol in meta.columns:
                joined = target_df.merge(meta[["SampleID", gcol]], on="SampleID", how="left")

            paths = []
            try:
                if chart_type == ChartType.BOXPLOT:
                    p = fig_dir / f"{target_name}__{col}__box.png"
                    boxplot(joined, col, gcol, title=f"{target_name} | {col}", save_path=p)
                    paths.append(p)
                elif chart_type == ChartType.BARplot:
                    p = fig_dir / f"{target_name}__{col}__bar.png"
                    barplot(joined, col, gcol, title=f"{target_name} | {col}", save_path=p)
                    paths.append(p)
                elif chart_type in (ChartType.VIOLIN, ChartType.SPLIT_VIOLIN):
                    groups = joined[gcol].dropna().unique()
                    hue_order = sorted(groups.astype(str))
                    p = fig_dir / f"{target_name}__{col}__violin.png"
                    grouped_violin(joined, col, gcol, gcol,
                                   hue_order=hue_order,
                                   title=f"{target_name} | {col}", save_path=p)
                    paths.append(p)
                elif chart_type == ChartType.EFFECT_SIZE:
                    groups = joined[gcol].dropna().unique()
                    if len(groups) == 2:
                        p = fig_dir / f"{target_name}__{col}__effect_size.png"
                        effect_size_plot(joined, col, gcol, time_col=time_col,
                                         title=f"Effect size | {target_name} | {col}", save_path=p)
                        paths.append(p)
                    else:
                        log.info(f"{col}: effect_size 需要 2 组,跳过")
                elif chart_type == ChartType.EFFECT_SIZE_MATRIX:
                    pass  # 矩阵图在批量处理时单独调用
                elif chart_type == ChartType.VIOLIN_MATRIX:
                    pass  # 矩阵图在批量处理时单独调用
                else:
                    log.info(f"{col}: 图表类型 {chart_type} 的自动渲染尚未实现")
            except Exception as e:
                log.warning(f"{col} 绘图失败: {e}")

            if paths:
                generated[col] = paths

        self.results["chart_plan_generated"] = generated
        log.info(f"图表计划执行完成: 共 {len(generated)} 个指标出图")
        return generated

    def run_custom_plots(
        self,
        plot_specs: list[dict],
        fig_subdir: str = "custom",
    ) -> list[Path]:
        """用户逐条指定绘图 — 最灵活的模式。

        Parameters
        ----------
        plot_specs : list[dict]
            每个 dict 定义一张图:
            {
                "table": "basic_soil",      # 数据表名
                "value_col": "SOC",         # Y 轴指标
                "chart_type": "split_violin",  # 图表类型
                "split_col": "Time",        # X 轴分类(小提琴图)
                "hue_col": "Treatment",     # 分组列
                "time_col": "Time",         # 时间列(效应量图)
                "title": "自定义标题",       # 可选
                "save_name": "my_fig.png",  # 可选自定义文件名
                ... 其他传给具体绘图函数的参数
            }

        Returns
        -------
        list[Path]
            生成的图文件路径列表
        """
        fig_dir = Path(self.result_dir) / "figures" / fig_subdir
        fig_dir.mkdir(parents=True, exist_ok=True)
        generated = []

        for spec in plot_specs:
            table = spec.get("table")
            vc = spec.get("value_col")
            ctype = spec.get("chart_type", "boxplot").lower().strip()

            if table not in self.tables:
                log.warning(f"表 {table} 不存在,跳过")
                continue
            df = self.tables[table]
            if vc not in df.columns:
                log.warning(f"列 {vc} 不在表 {table} 中,跳过")
                continue

            # 自动合并 metadata（如果分组列不在当前表中）
            meta = self.tables.get("metadata")
            if meta is not None and "SampleID" in df.columns:
                for field in ("hue_col", "split_col", "facet_col", "time_col", "group_col"):
                    col_name = spec.get(field)
                    if col_name and col_name not in df.columns and col_name in meta.columns:
                        df = df.merge(meta[["SampleID", col_name]], on="SampleID", how="left")

            save_name = spec.get("save_name") or f"{table}__{vc}__{ctype}.png"
            save_path = fig_dir / save_name
            title = spec.get("title") or f"{table} | {vc}"

            try:
                if ctype in ("box", "boxplot"):
                    gcol = spec.get("hue_col", self.group_col)
                    boxplot(df, vc, gcol, title=title, save_path=save_path)
                elif ctype in ("bar", "barplot"):
                    gcol = spec.get("hue_col", self.group_col)
                    barplot(df, vc, gcol, title=title, save_path=save_path)
                elif ctype in ("violin", "split_violin", "grouped_violin"):
                    sc = spec.get("x_col", spec.get("split_col", spec.get("hue_col", self.group_col)))
                    hc = spec.get("hue_col", self.group_col)
                    grouped_violin(df, vc, sc, hc, title=title, save_path=save_path)
                elif ctype in ("facet_violin",):
                    fc = spec.get("facet_col")
                    hc = spec.get("hue_col", self.group_col)
                    xc = spec.get("split_col")
                    facet_violin(df, vc, fc, hc, x_col=xc, title=title, save_path=save_path)
                elif ctype in ("effect_size", "effect", "cohen_d"):
                    gcol = spec.get("hue_col", self.group_col)
                    tc = spec.get("time_col")
                    effect_size_plot(df, vc, gcol, time_col=tc, title=title, save_path=save_path)
                elif ctype in ("pca", "pca_biplot"):
                    # 需要特征矩阵,这里简化处理
                    log.info("PCA biplot 请使用 run_multivariate()")
                elif ctype in ("heatmap", "corr"):
                    cols = spec.get("cols", [vc])
                    correlation_heatmap(df[cols], title=title, save_path=save_path)
                else:
                    log.warning(f"不支持的 chart_type: {ctype}")
                    continue
                generated.append(save_path)
                log.info(f"自定义图已生成: {save_path}")
            except Exception as e:
                log.warning(f"自定义绘图失败 ({table}.{vc} {ctype}): {e}")

        self.results["custom_plots"] = generated
        return generated

    def execute_plot_specs(
        self,
        specs: dict[str, str],
        time_col: Optional[str] = None,
        fig_subdir: str = "plots",
    ) -> dict[str, list[str]]:
        """按用户指定的 {指标: 图表类型} 逐条出图 —— 最主要的出图入口。

        Parameters
        ----------
        specs : dict[str, str]
            {"SOC_pct": "violin", "BC_soil": "violin", "BC_SOC_pct": "effect_size"}
            支持的图表类型: violin, box, bar, effect_size, heatmap
        time_col : str, optional
            时间列名,用于 grouped_violin 的 x 轴和 effect_size 的 time_col
        fig_subdir : str
            输出子目录

        Returns
        -------
        dict[str, list[str]]
            {指标: [生成的文件路径列表]}
        """
        fig_dir = Path(self.result_dir) / "figures" / fig_subdir
        fig_dir.mkdir(parents=True, exist_ok=True)

        meta = self.tables.get("metadata")
        gcol = self.group_col
        generated: dict[str, list[str]] = {}

        for col, ctype in specs.items():
            ctype = ctype.lower().strip()

            # 自动定位该指标所在的数据表
            target_df, target_name = None, None
            for name, df in self.tables.items():
                if name == "metadata":
                    continue
                if col in df.columns and "SampleID" in df.columns:
                    target_df = df
                    target_name = name
                    break

            if target_df is None:
                log.warning(f"未找到包含列 '{col}' 的数据表,跳过")
                continue

            # 自动合并 metadata（补充 Treatment/Time 等列）
            joined = target_df
            if meta is not None and "SampleID" in target_df.columns:
                need_cols = [gcol]
                if time_col and time_col in meta.columns:
                    need_cols.append(time_col)
                for nc in need_cols:
                    if nc not in target_df.columns and nc in meta.columns:
                        joined = joined.merge(
                            meta[["SampleID", nc]], on="SampleID", how="left")

            paths = []
            try:
                if ctype in ("violin", "grouped_violin"):
                    if time_col and time_col in joined.columns:
                        xc, hc = time_col, gcol
                    else:
                        xc, hc = gcol, gcol

                    hue_order = None
                    gseries = joined[hc]
                    if isinstance(gseries, pd.DataFrame):
                        gseries = gseries.iloc[:, 0]
                    groups = sorted(gseries.dropna().unique().astype(str))
                    if len(groups) >= 1:
                        hue_order = groups

                    p = fig_dir / f"{target_name}__{col}__violin.png"
                    grouped_violin(
                        joined, col, xc, hc,
                        hue_order=hue_order,
                        title=col,
                        ylabel=col,
                        save_path=p,
                    )
                    paths.append(str(p))

                elif ctype in ("box", "boxplot"):
                    p = fig_dir / f"{target_name}__{col}__box.png"
                    boxplot(joined, col, gcol, title=col, save_path=p)
                    paths.append(str(p))

                elif ctype in ("bar", "barplot"):
                    p = fig_dir / f"{target_name}__{col}__bar.png"
                    barplot(joined, col, gcol, title=col, save_path=p)
                    paths.append(str(p))

                elif ctype in ("effect_size", "effect", "cohen_d"):
                    tc = time_col if time_col and time_col in joined.columns else None
                    p = fig_dir / f"{target_name}__{col}__effect_size.png"
                    effect_size_plot(joined, col, gcol, time_col=tc,
                                     title=f"Effect size: {col}", save_path=p)
                    paths.append(str(p))

                elif ctype in ("heatmap", "corr"):
                    p = fig_dir / f"{target_name}__{col}__heatmap.png"
                    correlation_heatmap(joined[[col]], title=col, save_path=p)
                    paths.append(str(p))

                else:
                    log.warning(f"不支持的 chart_type: '{ctype}' (指标: {col})")
                    continue

                log.info(f"已出图: {col} -> {ctype} ({paths[-1]})")

            except Exception as e:
                log.warning(f"{col} ({ctype}) 出图失败: {e}")
                continue

            generated[col] = paths

        self.results["execute_plot_specs"] = generated
        log.info(f"execute_plot_specs 完成: 共 {len(generated)} 个指标出图")
        return generated

    def validate_outputs(self) -> pd.DataFrame:
        """验证结果输出完整性。

        检查:
        1. 结果目录结构是否正确
        2. 关键文件是否存在且非空
        3. 图表文件是否生成成功(PNG 大小 > 0)
        4. 返回验证报告

        Returns
        -------
        DataFrame
            验证结果表
        """
        result_dir = Path(self.result_dir)
        checks = []

        # 目录结构
        for subdir in ["tables", "figures", "reports"]:
            p = result_dir / subdir
            checks.append({
                "check": f"dir_{subdir}",
                "status": "pass" if p.exists() else "fail",
                "detail": str(p) if p.exists() else f"缺失: {p}",
            })

        # 关键表格文件
        key_tables = [
            "01_descriptive_stats.csv",
            "02_normality_levene.csv",
            "03_group_comparison.csv",
        ]
        for fname in key_tables:
            p = result_dir / "tables" / fname
            ok = p.exists() and p.stat().st_size > 0
            checks.append({
                "check": f"table_{fname}",
                "status": "pass" if ok else "warn",
                "detail": f"{p.stat().st_size} bytes" if ok else "不存在或为空",
            })

        # 图表文件检查
        fig_dir = result_dir / "figures"
        if fig_dir.exists():
            fig_files = list(fig_dir.rglob("*.png"))
            for f in fig_files[:50]:  # 最多检查 50 张
                ok = f.stat().st_size > 100  # 至少 100 bytes
                checks.append({
                    "check": f"figure_{f.name}",
                    "status": "pass" if ok else "fail",
                    "detail": f"{f.stat().st_size} bytes" if ok else "文件异常小",
                })
            checks.append({
                "check": "figure_total_count",
                "status": "pass" if len(fig_files) > 0 else "warn",
                "detail": f"共 {len(fig_files)} 张图",
            })
        else:
            checks.append({
                "check": "figure_total_count",
                "status": "warn",
                "detail": "figures 目录不存在",
            })

        # QC 报告
        qc_dir = result_dir / "tables" / "qc"
        checks.append({
            "check": "qc_reports",
            "status": "pass" if qc_dir.exists() and any(qc_dir.iterdir()) else "warn",
            "detail": "QC 报告已生成" if qc_dir.exists() else "QC 报告缺失",
        })

        report = pd.DataFrame(checks)
        report.to_csv(result_dir / "tables" / "99_validation_report.csv",
                      index=False, encoding="utf-8-sig")
        self.results["validation"] = report

        n_pass = (report["status"] == "pass").sum()
        n_warn = (report["status"] == "warn").sum()
        n_fail = (report["status"] == "fail").sum()
        log.info(f"验证完成: pass={n_pass}, warn={n_warn}, fail={n_fail}")
        return report

    # -----------------------------------------------------------------------
    # 8. Markdown 报告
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

        lines.append("\n## 5. 图表分析计划")
        plan = self.results.get("analysis_plan")
        if isinstance(plan, ChartPlan):
            lines.append(f"共 {len(plan.recommendations)} 个指标的图表推荐")
            for rec in plan.recommendations[:20]:
                lines.append(f"- **{rec.indicator}** ({rec.indicator_class})")
                lines.append(f"  - 推荐: {CHART_LABELS[rec.primary]}")
                lines.append(f"  - 采用: {CHART_LABELS[rec.final_chart()]}")
                if rec.user_choice:
                    lines.append(f"  - [用户指定]")
        elif plan is not None:
            lines.append("图表计划已生成")

        lines.append("\n## 6. 输出验证")
        val = self.results.get("validation")
        if isinstance(val, pd.DataFrame) and not val.empty:
            n_pass = (val["status"] == "pass").sum()
            n_warn = (val["status"] == "warn").sum()
            n_fail = (val["status"] == "fail").sum()
            lines.append(f"- pass: {n_pass}, warn: {n_warn}, fail: {n_fail}")
            lines.append(val.head(20).to_markdown(index=False))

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
