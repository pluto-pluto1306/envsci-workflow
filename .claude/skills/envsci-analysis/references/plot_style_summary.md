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

## 输出格式

- 默认: PNG
- 投稿: PDF (矢量)
- 后期编辑: SVG
- 文件名: `{table}__{variable}__{plot_type}.{ext}`
