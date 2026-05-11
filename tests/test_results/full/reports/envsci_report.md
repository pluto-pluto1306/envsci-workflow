# envsci_workflow 分析报告

- 数据目录: `tests/test_data`
- 输出目录: `tests/test_results/full`
- 主分组列: `Treatment`

## 1. 数据表概览
| table              |   n_rows |   n_cols | columns                                                 | file                   |
|:-------------------|---------:|---------:|:--------------------------------------------------------|:-----------------------|
| basic_soil         |        9 |        6 | SampleID, pH, EC, TC, TN, SOC                           | basic_soil.csv         |
| bpca_black_carbon  |        9 |        5 | SampleID, B3CA, B4CA, B5CA, B6CA                        | bpca_black_carbon.csv  |
| dissolved_pool     |        9 |        3 | SampleID, DOC, TDN                                      | dissolved_pool.csv     |
| dom_optics         |        9 |        9 | SampleID, UV254, SUVA254, a350, E2_E3, SR, FI, HIX, BIX | dom_optics.csv         |
| metadata           |        9 |        3 | SampleID, Treatment, replicate_id                       | metadata.csv           |
| parafac_components |        9 |        5 | SampleID, FmaxC1, FmaxC2, FmaxC3, FmaxC4                | parafac_components.csv |

## 2. 质量控制摘要
### sample_id_consistency (6 行)
| table              |   n_samples | missing_in_reference   | extra_to_reference   | duplicate_ids   | status   |
|:-------------------|------------:|:-----------------------|:---------------------|:----------------|:---------|
| basic_soil         |           9 |                        |                      |                 | ok       |
| bpca_black_carbon  |           9 |                        |                      |                 | ok       |
| dissolved_pool     |           9 |                        |                      |                 | ok       |
| dom_optics         |           9 |                        |                      |                 | ok       |
| metadata           |           9 |                        |                      |                 | ok       |
| parafac_components |           9 |                        |                      |                 | ok       |
### replicates (3 行)
| Treatment   |   n_replicate | sufficient   |
|:------------|--------------:|:-------------|
| Control     |             3 | True         |
| High        |             3 | True         |
| Low         |             3 | True         |
### missing (25 行)
| table             | column    |   n_missing |   missing_pct |
|:------------------|:----------|------------:|--------------:|
| basic_soil        | pH        |           0 |             0 |
| basic_soil        | EC        |           0 |             0 |
| basic_soil        | TC        |           0 |             0 |
| basic_soil        | TN        |           0 |             0 |
| basic_soil        | SOC       |           0 |             0 |
| bpca_black_carbon | B3CA      |           0 |             0 |
| bpca_black_carbon | B4CA      |           0 |             0 |
| bpca_black_carbon | B5CA      |           0 |             0 |
| bpca_black_carbon | B6CA      |           0 |             0 |
| dissolved_pool    | DOC       |           0 |             0 |
| dissolved_pool    | TDN       |           0 |             0 |
| dom_optics        | UV254     |           0 |             0 |
| dom_optics        | SUVA254   |           0 |             0 |
| dom_optics        | a350      |           0 |             0 |
| dom_optics        | E2_E3     |           0 |             0 |
| dom_optics        | SR        |           0 |             0 |
| dom_optics        | FI        |           0 |             0 |
| dom_optics        | HIX       |           0 |             0 |
| dom_optics        | BIX       |           0 |             0 |
| metadata          | Treatment |           0 |             0 |
### outliers (0 行)

## 3. 统计分析关键结果
### descriptive
| table             | group   | variable   |   n |   n_missing |      mean |        SD |        SE |     CV(%) |   median |    min |    max |      Q1 |      Q3 |
|:------------------|:--------|:-----------|----:|------------:|----------:|----------:|----------:|----------:|---------:|-------:|-------:|--------:|--------:|
| basic_soil        | Control | pH         |   3 |           0 |   5.61667 | 0.0351188 | 0.0202759 |  0.625261 |     5.62 |   5.58 |   5.65 |   5.6   |   5.635 |
| basic_soil        | Control | EC         |   3 |           0 | 120.3     | 1.90788   | 1.10151   |  1.58593  |   120.5  | 118.3  | 122.1  | 119.4   | 121.3   |
| basic_soil        | Control | TC         |   3 |           0 |  25.2     | 0.360555  | 0.208167  |  1.43077  |    25.3  |  24.8  |  25.5  |  25.05  |  25.4   |
| basic_soil        | Control | TN         |   3 |           0 |   2.1     | 0.1       | 0.057735  |  4.7619   |     2.1  |   2    |   2.2  |   2.05  |   2.15  |
| basic_soil        | Control | SOC        |   3 |           0 |  18.4667  | 0.251661  | 0.145297  |  1.36279  |    18.5  |  18.2  |  18.7  |  18.35  |  18.6   |
| basic_soil        | High    | pH         |   3 |           0 |   6.45    | 0.03      | 0.0173205 |  0.465116 |     6.45 |   6.42 |   6.48 |   6.435 |   6.465 |
| basic_soil        | High    | EC         |   3 |           0 | 148       | 1.37477   | 0.793725  |  0.9289   |   148.3  | 146.5  | 149.2  | 147.4   | 148.75  |
| basic_soil        | High    | TC         |   3 |           0 |  30.1667  | 0.351188  | 0.202759  |  1.16416  |    30.2  |  29.8  |  30.5  |  30     |  30.35  |
| basic_soil        | High    | TN         |   3 |           0 |   2.8     | 0.1       | 0.057735  |  3.57143  |     2.8  |   2.7  |   2.9  |   2.75  |   2.85  |
| basic_soil        | High    | SOC        |   3 |           0 |  23.1     | 0.3       | 0.173205  |  1.2987   |    23.1  |  22.8  |  23.4  |  22.95  |  23.25  |
| basic_soil        | Low     | pH         |   3 |           0 |   6.11667 | 0.0351188 | 0.0202759 |  0.57415  |     6.12 |   6.08 |   6.15 |   6.1   |   6.135 |
| basic_soil        | Low     | EC         |   3 |           0 | 135.167   | 1.65025   | 0.952774  |  1.2209   |   135.2  | 133.5  | 136.8  | 134.35  | 136     |
| basic_soil        | Low     | TC         |   3 |           0 |  28.1333  | 0.351188  | 0.202759  |  1.2483   |    28.1  |  27.8  |  28.5  |  27.95  |  28.3   |
| basic_soil        | Low     | TN         |   3 |           0 |   2.5     | 0.1       | 0.057735  |  4        |     2.5  |   2.4  |   2.6  |   2.45  |   2.55  |
| basic_soil        | Low     | SOC        |   3 |           0 |  21.3     | 0.3       | 0.173205  |  1.40845  |    21.3  |  21    |  21.6  |  21.15  |  21.45  |
| bpca_black_carbon | Control | B3CA       |   3 |           0 |   0.25    | 0.01      | 0.0057735 |  4        |     0.25 |   0.24 |   0.26 |   0.245 |   0.255 |
| bpca_black_carbon | Control | B4CA       |   3 |           0 |   0.18    | 0.01      | 0.0057735 |  5.55556  |     0.18 |   0.17 |   0.19 |   0.175 |   0.185 |
| bpca_black_carbon | Control | B5CA       |   3 |           0 |   0.12    | 0.01      | 0.0057735 |  8.33333  |     0.12 |   0.11 |   0.13 |   0.115 |   0.125 |
| bpca_black_carbon | Control | B6CA       |   3 |           0 |   0.08    | 0.01      | 0.0057735 | 12.5      |     0.08 |   0.07 |   0.09 |   0.075 |   0.085 |
| bpca_black_carbon | High    | B3CA       |   3 |           0 |   0.45    | 0.01      | 0.0057735 |  2.22222  |     0.45 |   0.44 |   0.46 |   0.445 |   0.455 |
| bpca_black_carbon | High    | B4CA       |   3 |           0 |   0.32    | 0.01      | 0.0057735 |  3.125    |     0.32 |   0.31 |   0.33 |   0.315 |   0.325 |
| bpca_black_carbon | High    | B5CA       |   3 |           0 |   0.23    | 0.01      | 0.0057735 |  4.34783  |     0.23 |   0.22 |   0.24 |   0.225 |   0.235 |
| bpca_black_carbon | High    | B6CA       |   3 |           0 |   0.16    | 0.01      | 0.0057735 |  6.25     |     0.16 |   0.15 |   0.17 |   0.155 |   0.165 |
| bpca_black_carbon | Low     | B3CA       |   3 |           0 |   0.35    | 0.01      | 0.0057735 |  2.85714  |     0.35 |   0.34 |   0.36 |   0.345 |   0.355 |
| bpca_black_carbon | Low     | B4CA       |   3 |           0 |   0.25    | 0.01      | 0.0057735 |  4        |     0.25 |   0.24 |   0.26 |   0.245 |   0.255 |
| bpca_black_carbon | Low     | B5CA       |   3 |           0 |   0.18    | 0.01      | 0.0057735 |  5.55556  |     0.18 |   0.17 |   0.19 |   0.175 |   0.185 |
| bpca_black_carbon | Low     | B6CA       |   3 |           0 |   0.12    | 0.01      | 0.0057735 |  8.33333  |     0.12 |   0.11 |   0.13 |   0.115 |   0.125 |
| dissolved_pool    | Control | DOC        |   3 |           0 |  12.4667  | 0.351188  | 0.202759  |  2.81702  |    12.5  |  12.1  |  12.8  |  12.3   |  12.65  |
| dissolved_pool    | Control | TDN        |   3 |           0 |   1.8     | 0.1       | 0.057735  |  5.55556  |     1.8  |   1.7  |   1.9  |   1.75  |   1.85  |
| dissolved_pool    | High    | DOC        |   3 |           0 |  22.1     | 0.4       | 0.23094   |  1.80995  |    22.1  |  21.7  |  22.5  |  21.9   |  22.3   |
### normality
| table              | variable   | all_normal   |   shapiro_min_p |    levene_W |   levene_p | equal_var   |   n_groups |
|:-------------------|:-----------|:-------------|----------------:|------------:|-----------:|:------------|-----------:|
| basic_soil         | pH         | True         |     0.842833    | 0.0285714   |   0.971964 | True        |          3 |
| basic_soil         | EC         | True         |     0.636887    | 0.100664    |   0.905732 | True        |          3 |
| basic_soil         | TC         | True         |     0.536737    | 0           |   1        | True        |          3 |
| basic_soil         | TN         | True         |     1           | 5.80668e-30 |   1        | True        |          3 |
| basic_soil         | SOC        | True         |     0.780441    | 0.04        |   0.961043 | True        |          3 |
| bpca_black_carbon  | B3CA       | True         |     1           | 9.95315e-30 |   1        | True        |          3 |
| bpca_black_carbon  | B4CA       | True         |     1           | 2.26823e-30 |   1        | True        |          3 |
| bpca_black_carbon  | B5CA       | True         |     1           | 6.09376e-31 |   1        | True        |          3 |
| bpca_black_carbon  | B6CA       | True         |     1           | 1.69271e-30 |   1        | True        |          3 |
| dissolved_pool     | DOC        | True         |     0.842833    | 0.0238095   |   0.976563 | True        |          3 |
| dissolved_pool     | TDN        | True         |     1           | 1.56e-30    |   1        | True        |          3 |
| dom_optics         | UV254      | True         |     0.842833    | 0.0222222   |   0.978103 | True        |          3 |
| dom_optics         | SUVA254    | True         |     0.780441    | 0.0666667   |   0.93619  | True        |          3 |
| dom_optics         | a350       | True         |     1           | 1.24415e-29 |   1        | True        |          3 |
| dom_optics         | E2_E3      | True         |     1           | 7.02001e-30 |   1        | True        |          3 |
| dom_optics         | SR         | True         |     1           | 1.47334e-30 |   1        | True        |          3 |
| dom_optics         | FI         | True         |     1           | 0           |   1        | True        |          3 |
| dom_optics         | HIX        | True         |     1           | 3.98126e-29 |   1        | True        |          3 |
| dom_optics         | BIX        | True         |     1           | 0           |   1        | True        |          3 |
| parafac_components | FmaxC1     | True         |     1           | 9.95315e-30 |   1        | True        |          3 |
| parafac_components | FmaxC2     | True         |     1           | 0           |   1        | True        |          3 |
| parafac_components | FmaxC3     | True         |     1           | 6.09376e-31 |   1        | True        |          3 |
| parafac_components | FmaxC4     | False        |     7.77156e-16 | 0.333333    |   0.729    | True        |          3 |
### group_comparison
| variable   | group_col   | method         |   n_groups |   statistic |         p | stars   | all_normal   | equal_var   | letters                 |
|:-----------|:------------|:---------------|-----------:|------------:|----------:|:--------|:-------------|:------------|:------------------------|
| pH         | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| EC         | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| TC         | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| TN         | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| SOC        | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| B3CA       | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| B4CA       | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| B5CA       | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| B6CA       | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| DOC        | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| TDN        | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| UV254      | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| SUVA254    | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| a350       | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| E2_E3      | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| SR         | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| FI         | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| HIX        | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| BIX        | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| FmaxC1     | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| FmaxC2     | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| FmaxC3     | Treatment   | Kruskal-Wallis |          3 |      7.2    | 0.0273237 | *       | True         | True        | Control=a;High=b;Low=ab |
| FmaxC4     | Treatment   | Kruskal-Wallis |          3 |      7.2605 | 0.0265095 | *       | False        | True        | Control=a;High=b;Low=ab |

## 4. 多变量分析
- PCA explained variance: PC1=99.3%, PC2=0.5%, PC3=0.2%, PC4=0.0%, PC5=0.0%
- PERMANOVA: F=103.369, p=0.005
- Random Forest (DOC): R²=0.8394937102292608, RMSE=1.7507017945193433