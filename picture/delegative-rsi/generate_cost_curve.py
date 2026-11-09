"""Generate the bilingual conceptual figure (requires matplotlib).

Run from any directory. SVG text is outlined so CJK fonts need not be
installed on readers' devices. Coordinates are illustrative, not data.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.path import Path as PlotPath
from matplotlib.patches import PathPatch


OUT = Path(__file__).resolve().parent
PAPER, INK, MUTED, CLAY = "#faf9f5", "#1a1915", "#6b6660", "#b3542f"
plt.rcParams.update({"svg.fonttype": "path", "svg.hashsalt": "delegative-rsi-cost"})


def chinese_font():
    for family in ("Noto Sans CJK SC", "Heiti TC", "Arial Unicode MS", "Microsoft YaHei"):
        try:
            return font_manager.FontProperties(
                fname=font_manager.findfont(family, fallback_to_default=False)
            )
        except ValueError:
            continue
    raise RuntimeError("Install a CJK font to render the Chinese figure.")


def draw(language):
    zh = language == "zh"
    font = chinese_font() if zh else font_manager.FontProperties(family="DejaVu Sans")
    labels = {
        "title": "先投入学习，再降低执行成本" if zh else "Invest in learning. Reduce the cost of execution.",
        "metric": "每批任务成本（含探索与开发投入）" if zh else "Cost per comparable batch, including exploration & development",
        "phases": ["学习与试错", "构建与验证", "委派与优化"] if zh else ["Learn & explore", "Build & validate", "Delegate & refine"],
        "investment": "前期实验投入" if zh else "Upfront investment",
        "decline": "Agent 参与减少" if zh else "Less agent involvement",
        "floor": "低成本常规执行" if zh else "Lower running cost",
        "x": "实验、迭代与持续复用 →" if zh else "Experimentation, iteration & continued reuse →",
        "note": "概念示意 · 非实测数据 · 累计支出仍然增加" if zh else "Conceptual illustration · Not measured data · Cumulative spending still increases",
    }
    fig = plt.figure(figsize=(9, 5.8), facecolor=PAPER)
    ax = fig.add_axes([0.08, 0.21, 0.87, 0.57], facecolor=PAPER)
    ax.set(xlim=(0, 1), ylim=(0, 1.12))
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    def text(x, y, value, size=14, color=INK, **kwargs):
        return ax.text(x, y, value, fontproperties=font, fontsize=size, color=color, **kwargs)

    fig.text(0.08, 0.92, labels["title"], fontproperties=font, fontsize=19, color=INK)
    fig.text(0.08, 0.85, labels["metric"], fontproperties=font, fontsize=13, color=MUTED)

    for start, end, color in [(0, 0.29, "#eee9de"), (0.29, 0.58, "#f2e5db"), (0.58, 1, "#e7eee8")]:
        ax.axvspan(start, end, color=color, zorder=0)
    for x in (0.29, 0.58):
        ax.axvline(x, color="#d6cfbe", linewidth=1, linestyle=(0, (3, 5)), zorder=1)
    for x, label in zip((0.145, 0.435, 0.79), labels["phases"]):
        text(x, 1.035, label, size=14, ha="center")

    vertices = [
        (0.025, 0.38),
        (0.14, 0.44), (0.20, 0.79), (0.37, 0.80),
        (0.46, 0.82), (0.50, 0.73), (0.57, 0.51),
        (0.67, 0.20), (0.77, 0.14), (0.97, 0.14),
    ]
    curve = PlotPath(vertices, [PlotPath.MOVETO] + [PlotPath.CURVE4] * 9)
    ax.add_patch(PathPatch(curve, facecolor="none", edgecolor=CLAY, linewidth=3.5, capstyle="round", zorder=4))
    ax.plot([0.37, 0.97], [0.80, 0.14], "o", color=CLAY, markersize=6, zorder=5)
    text(0.37, 0.88, labels["investment"], size=13, color=CLAY, ha="center")
    ax.annotate(labels["decline"], xy=(0.63, 0.34), xytext=(0.77, 0.63),
                ha="center", fontsize=13, fontproperties=font, color=MUTED,
                arrowprops={"arrowstyle": "->", "color": MUTED, "lw": 1.2,
                            "connectionstyle": "arc3,rad=0.15"})
    text(0.80, 0.25, labels["floor"], size=13, color=CLAY, ha="center")

    for end in ((0, 1.12), (1.015, 0)):
        ax.annotate("", xy=end, xytext=(0, 0), annotation_clip=False,
                    arrowprops={"arrowstyle": "->", "color": MUTED, "lw": 1.3})
    fig.text(0.515, 0.12, labels["x"], ha="center", fontproperties=font, fontsize=14, color=INK)
    fig.text(0.515, 0.045, labels["note"], ha="center", fontproperties=font, fontsize=10.5, color=MUTED)
    fig.savefig(OUT / f"cost-curve-{language}.svg", metadata={"Date": None, "Description": labels["note"]})
    plt.close(fig)


if __name__ == "__main__":
    for language in ("en", "zh"):
        draw(language)
