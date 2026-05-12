# 绘图样式精简参考

## 配色

### 默认 4 色浅色调色板（按 hue 顺序，不绑定变量）

1. `#C0D4E0` — 浅蓝 (hue1)
2. `#C9E0B8` — 浅绿 (hue2)
3. `#F3D3A5` — 浅橙 (hue3)
4. `#D8CBDD` — 浅紫 (hue4)

>4 组时循环使用。

### FT-ICR Van Krevelen 固定色

| 类别 | 色值 |
|------|------|
| lipid | `#C9E0B8` |
| protein | `#F3D3A5` |
| carbohydrate | `#D8CBDD` |
| unsaturated_HC | `#C0D4E0` |
| lignin_CRAM | `#A6B89F` |
| tannin | `#7E8E84` |
| condensed_aromatic | `#5A6E5C` |
| other | `#BFBFBF` |

### 语义色

- 警示红: `#D9534F`
- 对照组深灰: `#4A4A4A`
- 中性灰: `#8C8C8C`
- 深靛(文字): `#2C3E50`

## 字体

- 优先: Microsoft YaHei
- 备选: SimHei, SimSun, Noto Sans CJK SC, Source Han Sans SC, Arial Unicode MS
- 负号用 ASCII 减号（unicode_minus = false）

## 字号

| 元素 | 字号 |
|------|------|
| title | 14 |
| subtitle | 12 |
| axis_label | 12 |
| tick | 10 |
| legend | 10 |
| annotation | 9 |
| figure_note | 8 |

## 图尺寸 (inches)

| 类型 | 尺寸 |
|------|------|
| 单栏 | 3.5 × 3.0 |
| 双栏 | 7.2 × 4.5 |
| 整页横排 | 9.0 × 5.5 |
| 方形(PCA/VK) | 5.0 × 5.0 |
| 长条形 | 3.5 × 6.0 |

## DPI

- 显示: 100
- 保存: 300

## 坐标轴

- 无 top/right spine
- y 轴网格线: 虚线, alpha=0.3
- x 轴无网格
- 必须从 0 起算的变量: BC, DBC, DOC, TDN, TC, TN, SOC, SumFmax

## 显著性标注

- 优先: compact letter display (CLD)
- 备选: 星号 (* p<0.05, ** p<0.01, *** p<0.001)
- 字母字号: 9
- 括号线宽: 0.8, 颜色: `#4A4A4A`

## 元素样式

| 元素 | 样式 |
|------|------|
| 线宽 | 1.0 |
| marker 大小 | 6, alpha=0.8 |
| boxplot whisker | 1.5 × IQR, 显示异常值 |
| bar 宽度 | 0.7, 边框 `#4A4A4A`, 边框宽 0.5 |
| heatmap diverging | RdBu_r |
| heatmap sequential | YlGnBu |
| VK 点大小 | 12, alpha=0.6, 无边框 |
| PCA 箭头 | `#4A4A4A`, alpha=0.6 |
| PCA 置信椭圆 | 95% CI, alpha=0.15 |

## 堆叠柱状图规范（v1.5 新增）

### 多处理分图

- 当 X 轴分类较多（如 12 个时间点）且有 2 个处理组时，**每个处理独立成图**，不使用左右并排
- 图尺寸: 10 × 6 inches（单处理单图）

### 堆叠顺序

- 从底到顶按**数值大小降序**排列（最大单体在底部，最小在顶部）
- 对于 BPCA: B6CA(底) → B5CA → B4CA → B3CA(顶)
- 图例顺序与堆叠视觉一致：从上到下 = B3CA → B4CA → B5CA → B6CA
- 实现方式: `handles[::-1], labels[::-1]` 传递给 `ax.legend()`

### BPCA 单体配色（绑定到变量）

| 单体 | 色值 | 位置 |
|------|------|------|
| B6CA | `#D8CBDD` (浅紫, hue4) | 底部 |
| B5CA | `#F3D3A5` (浅橙, hue3) | 中下 |
| B4CA | `#C9E0B8` (浅绿, hue2) | 中上 |
| B3CA | `#C0D4E0` (浅蓝, hue1) | 顶部 |

### Y 轴

- **不统一**：每个处理独立计算 `ymax = data_sum_max × 1.15`
- 绝对含量和相对组成图也各自独立缩放
- 必须从 0 起算: SOC, SOC_mg_g, TN_mg_g, BC, DBC, DOC, TDN, SumFmax

### 图例

- 位置: 柱体右侧外部 `loc="center left", bbox_to_anchor=(1.02, 0.5)`
- 顺序: 倒序（匹配堆叠视觉，从顶到底）
- 无边框，字号 9
- 调整 `tight_layout(rect=[0, 0, 0.88, 1])` 为图例留空间

### 单位转换

- SOC/SON/TN: 百分比 → mg/g 需 ×10（1% = 10 mg/g）
- 柱状图 Y 轴优先使用 mg/g 单位

### 柱体样式

- 并排柱: width=0.35, gap=0.35, capsize=3
- 堆叠柱: width=0.65, edgecolor="white", edgewidth=0.5

## 输出格式

- 默认: PNG
- 投稿: PDF (矢量)
- 后期编辑: SVG
- 文件名: `{table}__{variable}__{plot_type}.{ext}`
