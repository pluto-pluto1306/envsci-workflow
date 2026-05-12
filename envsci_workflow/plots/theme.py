"""全局绘图主题:中文字体 + 4 色浅色调色板。

模块加载即生效,被任何 plots/* 子模块 import 后即设置 matplotlib / seaborn 全局参数。
"""
from __future__ import annotations

import os
import warnings
from itertools import cycle, islice

import matplotlib

if os.environ.get("ENVSCI_BACKEND", "Agg") == "Agg":
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

# 用户指定的 4 色调色板(浅蓝 / 浅绿 / 浅橙 / 浅紫),按 hue 顺序使用
DEFAULT_PALETTE = ["#C0D4E0", "#C9E0B8", "#F3D3A5", "#D8CBDD"]

# 处理组语义配色: Unburned=蓝, Burned=红
TREATMENT_COLORS = {
    "Unburned": "#5B8DB8",
    "Burned":   "#C5504B",
}

# 中文字体候选 — Windows 上 Microsoft YaHei / SimHei 一般都有
CHINESE_FONTS = [
    "Microsoft YaHei", "SimHei", "SimSun", "FangSong", "KaiTi",
    "Noto Sans CJK SC", "Source Han Sans SC", "WenQuanYi Zen Hei",
    "Arial Unicode MS", "DejaVu Sans",
]


def _pick_chinese_font() -> str | None:
    """挑选系统上第一个可用的中文字体。"""
    from matplotlib import font_manager as fm
    available = {f.name for f in fm.fontManager.ttflist}
    for name in CHINESE_FONTS:
        if name in available:
            return name
    return None


def configure_matplotlib(font: str | None = None) -> None:
    """配置 matplotlib 全局字体 + 负号显示 + 默认风格。"""
    f = font or _pick_chinese_font() or "DejaVu Sans"
    plt.rcParams["font.sans-serif"] = [f] + CHINESE_FONTS
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["figure.dpi"] = 100
    plt.rcParams["savefig.dpi"] = 300
    plt.rcParams["savefig.bbox"] = "tight"
    # 抑制 findfont 缺字警告噪音
    warnings.filterwarnings("ignore", category=UserWarning, module="matplotlib")


def configure_seaborn() -> None:
    """配置 seaborn 默认主题与调色板。"""
    sns.set_theme(context="notebook", style="ticks", font_scale=1.0,
                  rc={"font.sans-serif": plt.rcParams["font.sans-serif"],
                      "axes.unicode_minus": False})
    sns.set_palette(DEFAULT_PALETTE)


def get_palette(n: int | None = None) -> list[str]:
    """返回长度为 n 的颜色列表,>4 时循环 4 色调色板,<=4 时取前 n 个。"""
    if n is None:
        return list(DEFAULT_PALETTE)
    if n <= len(DEFAULT_PALETTE):
        return list(DEFAULT_PALETTE[:n])
    return list(islice(cycle(DEFAULT_PALETTE), n))


# 模块导入即应用
configure_matplotlib()
configure_seaborn()
