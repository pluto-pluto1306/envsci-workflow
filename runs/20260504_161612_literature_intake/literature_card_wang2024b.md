---
short_id: wang2024b
batch: 4
citation: "Wang M, Kong D, Mo X, Wang Y, Yang Q, Kardol P, Valverde-Barrantes OJ, Simpson MJ, Zeng H, Reich PB, Bergmann J, Tharayil N, Wang J (2024) Nature Plants 10, 901-909. Molecular-level carbon traits underlie the multidimensional fine root economics space"
type: original
extracted_at: 2026-05-04
---

# literature_card_wang2024b — 细根经济空间 × 13C NMR碳性状 × 66树种 (Nature Plants)

## 1. Research Question

### 核心问题
分子级碳性状(13C NMR碳功能团组成和多样性)是否构成全球公认的细根经济空间(RES)中缺失的生化维度？

### 研究假设
1. 存在一个二维分子碳性状空间: 维度1=防御碳(芳香/O-芳香) vs 活性碳(N-alkyl/羰基); 维度2=O-alkyl碳独立维度
2. 分子碳性状空间与RES的两个经典维度(合作梯度+获取-保守梯度)共变

**Source:**
- `source: {file: "wang2024b.md", page: 1, quote: "root economics space co-varies with a novel molecular-level traits space based on nuclear magnetic resonance"}`

## 2. Data Types

| 数据类型 | 变量/指标 | 备注 | 来源标注 |
|---------|----------|------|---------|
| 13C NMR碳功能团 | 7区: alkyl/N-alkyl-methoxy/O-alkyl/di-O-alkyl/aromatic/O-aromatic/carbonyl+carboxyl C | Bruker AVANCE III 600 | `source: {file: "wang2024b.md", page: 2, quote: "Solid-state 13C nuclear magnetic resonance (NMR) is an advanced technique that can provide structural information on carbon functional groups"}` |
| 碳性状多样性 | H'RSC (碳功能团Shannon多样性指数) | 新指标 | `source: {file: "wang2024b.md", page: 2, quote: "root structural carbon trait diversity (H'RSC) was calculated"}` |
| 经典根功能性状 | 根直径, 比根长(SRL), 根组织密度(RTD), 根N含量 | WinRHIZO | `source: {file: "wang2024b.md", page: 2, quote: "four commonly measured root functional traits (root diameter, specific root length, root tissue density and root nitrogen content)"}` |

## 3. Experimental Design

### 研究体系
- **66种热带树木**(成熟个体), 覆盖三大被子植物分支(木兰类/菊类/蔷薇类)
- **地点**: 西双版纳热带季雨林
- **8个分子碳性状 + 4个经典根性状 + C含量 + 7个碳功能团**

### 分析方法
- 主坐标分析(PCoA): 构建碳性状空间
- 系统发育信号: Blomberg's K + Pagel's λ
- 碳性状空间与RES的关联

## 4. Statistical Methods

| 方法 | 用途 | 来源标注 |
|-----|------|---------|
| PCoA (主坐标分析) | 构建碳性状空间 | 2维碳性状空间 |
| Phylogenetic signal (Blomberg's K, Pagel's λ) | 评估性状的进化保守性 | `source: {file: "wang2024b.md", page: 2, quote: "molecular-level carbon traits showed weaker phylogenetic signals"}` |
| Pearson/Spearman相关 | 碳性状与经典根性状的关联 | — |
| 多元回归 | 碳性状对RES维度的贡献 | — |

## 5. Figures

| 图号 | 类型 | 核心内容 | 关键视觉元素 |
|-----|------|---------|------------|
| Fig. 1 | 系统发育树+热图 | 66树种系统发育+根性状热图 | 碳性状的系统发育信号弱于根直径/SRL |
| Fig. 2 | 散点图(PCoA) | 二维碳性状空间(PCoA1 vs PCoA2) | 维度1: 防御碳(aromatic/O-aromatic) vs 活性碳(N-alkyl/carbonyl); 维度2: O-alkyl碳水化合物 |
| Fig. 3 | 散点图+回归 | 碳性状空间与RES维度的关联 | thinner roots→更多O-alkyl碳(碳水化合物); denser roots→更多芳香碳/木质素 |
| Extended Data | 多面板 | 碳性状-根形态-根分解关联的完整证据链 | — |

## 6. Result Phrasing

- "Thinner fine roots exhibit higher proportions of carbohydrates and lower diversity of molecular carbon than thicker roots. Mass-denser fine roots have more lignin and aromatic carbon compounds but less bioactive carbon compounds than lighter roots."
  - `source: {file: "wang2024b.md", page: 1, quote: "Thinner fine roots exhibit higher proportions of carbohydrates and lower diversity of molecular carbon than thicker roots"}`
- "the transition from thin to thick fine roots implies a shift in the root carbon economy from 'do-it-yourself' soil exploration to collaboration with mycorrhizal fungi"
  - `source: {file: "wang2024b.md", page: 1, quote: "the transition from thin to thick fine roots implies a shift in the root carbon economy from 'do-it-yourself' soil exploration to collaboration with mycorrhizal fungi"}`

## 7. Workflow Knowledge Cross-check

| 知识域 | 对照项 | 现状 | 偏差说明 | Proposal |
|-------|--------|------|---------|----------|
| statistical_decision_tree.yaml | PCoA + phylogenetic signal | **新增** | 首次在课题组文献中使用PCoA构建性状空间 + 进化保守性评估 | **Proposal**: 收录PCoA和系统发育信号分析为"性状空间构建"和"进化约束评估"的标准方法 |
| literature_method_bank.md | H'RSC (碳功能团多样性) | **新增** | 基于13C NMR的Shannon多样性指数 | **Proposal**: 收录为"碳性状多样性"的标准指标 |
| literature_method_bank.md | 66树种碳性状数据库 | **新增** | 热带森林66树种的8个碳性状+4经典性状 | 可作为根性状数据库的基线参考 |
