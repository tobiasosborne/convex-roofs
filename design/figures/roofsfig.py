"""Figures for the convex-roofs design package: a matplotlib style and helpers driven by the tokens.

Usage (in any script; the repo root on sys.path, or copy the two lines):
    import sys; sys.path.insert(0, "design/figures")
    import roofsfig as rf
    T = rf.use()                      # active direction; rf.use("series") for another
    fig, ax = rf.figure("column", height=2.4)   # widths: column | wide | working | half
    ax.plot(x, y, color=rf.cat(0)); rf.label(ax, x[-1], y[-1], "Schur yield", color=rf.cat(0))
    rf.save(fig, "out/name")          # writes name.pdf, name.svg and name.png

Rules (design/DESIGN.md §7): label lines directly, no legend boxes when four or fewer series;
one hue per meaning, in the fixed categorical order; grid off; axis and tick lines hairline;
sizes in points at print size, so a figure is drawn at the width it will be printed.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import font_manager as fm  # noqa: E402
from matplotlib import pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle  # noqa: E402

DESIGN = Path(__file__).resolve().parents[1]
OUT = DESIGN / "tokens" / "out"
T: dict = {}


def _pt_in(v: str) -> float:
    """A TeX length string ("0.62in", "26mm", "12pt") in inches."""
    v = v.strip()
    for unit, f in (("in", 1.0), ("mm", 1 / 25.4), ("cm", 1 / 2.54), ("pt", 1 / 72.27), ("pc", 12 / 72.27)):
        if v.endswith(unit):
            return float(v[: -len(unit)]) * f
    raise ValueError(v)


def use(direction: str | None = None) -> dict:
    """Load a direction's tokens, register the package's fonts, apply the generated style."""
    global T
    src = OUT / (f"{direction}/tokens.json" if direction else "tokens.json")
    T = json.loads(src.read_text())
    for p in sorted((DESIGN / "fonts").glob("*/*.[ot]tf")):
        try:
            fm.fontManager.addfont(str(p))
        except Exception:  # a face matplotlib cannot parse is simply not offered
            pass
    plt.rcdefaults()
    plt.style.use(str(OUT / (f"{direction}/roofs.mplstyle" if direction else "roofs.mplstyle")))
    plt.rcParams["mathtext.sf"] = plt.rcParams["font.sans-serif"][0]  # \mathsf = the label face
    return T


def width(kind: str = "column") -> float:
    """Figure widths in inches, from the page tokens: the measure of the journal page (column),
    the measure plus the outer margin (wide), the A4 working measure (working), half a column."""
    pj, pw = T["page"]["journal"], T["page"]["working"]
    col = _pt_in(pj["paper_w"]) - _pt_in(pj["inner"]) - _pt_in(pj["outer"])
    work = _pt_in(pw["paper_w"]) - _pt_in(pw["inner"]) - _pt_in(pw["outer"])
    return {"column": col, "half": (col - 0.2) / 2, "wide": col + _pt_in(pj["outer"]) - 0.25,
            "working": work, "working-wide": work + _pt_in(pw["margin_note"]) + _pt_in(pw["margin_sep"])}[kind]


def figure(kind: str = "column", height: float | None = None, ncols: int = 1, nrows: int = 1, **kw):
    w = width(kind)
    h = height if height is not None else w * 0.56
    fig, ax = plt.subplots(nrows, ncols, figsize=(w, h), layout="constrained", **kw)
    return fig, ax


def c(role: str, mode: str = "light") -> str:
    return T["color"][mode][role]


def cat(i: int, mode: str = "light") -> str:
    """Categorical hue i, in the fixed order (never cycled: a fifth series is a design error)."""
    pal = T["data"]["categorical"][mode]
    if i >= len(pal):
        raise IndexError("more series than categorical hues: fold into 'other' or use small multiples")
    return pal[i]


def seq(n: int | None = None) -> list[str]:
    s = T["data"]["sequential"]
    if n is None or n == len(s):
        return s
    import numpy as np
    idx = np.linspace(1, len(s) - 1, n).round().astype(int)
    return [s[i] for i in idx]


def _contrast(a: str, b: str) -> float:
    def lum(h):
        v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def text_color(color: str, mode: str = "light") -> str:
    """The series hue, darkened toward ink until it reads as text (4.5:1 on paper, WCAG AA): a label
    keeps its line's hue but never drops below text contrast."""
    from matplotlib.colors import to_hex, to_rgb
    paper, ink = c("paper", mode), c("ink", mode)
    col, k = color, 0.0
    while _contrast(col, paper) < 4.5 and k < 1:
        k += 0.05
        col = to_hex([(1 - k) * a + k * b for a, b in zip(to_rgb(color), to_rgb(ink))])
    return col


def label(ax, x, y, text, color=None, dx=4, dy=0, ha="left", va="center", size=None, **kw):
    """A direct label at a data point, offset in points, in the label face. In its series' hue,
    darkened where needed so the words reach text contrast (`text_color`)."""
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                fontsize=size or T["figure"]["label_pt"], color=text_color(color or c("ink_2")), **kw)


def caps(s: str) -> str:
    """Diagram labels in capitals where the direction draws them so (the BSTJ Fig. 1 habit).
    Mathematics between $...$ keeps its case."""
    if not T["figure"].get("caps_labels"):
        return s
    parts = s.split("$")
    return "$".join(p if i % 2 else p.upper() for i, p in enumerate(parts))


def logticks(axis) -> None:
    """Powers of ten in the label face, not in the maths face, so that log and linear
    axes read alike."""
    from matplotlib.ticker import FuncFormatter
    import math

    def f(v, _):
        if v <= 0:
            return ""
        e = math.log10(v)
        return r"$\mathsf{10^{%d}}$" % round(e) if abs(e - round(e)) < 1e-9 else ""
    axis.set_major_formatter(FuncFormatter(f))


def save(fig, stem: str | Path, formats=("pdf", "svg", "png")) -> None:
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    for f in formats:
        fig.savefig(stem.with_suffix("." + f), dpi=T["figure"]["dpi"])
    plt.close(fig)


# ----------------------------------------------------------------- block diagrams
# The vocabulary of Shannon's Fig. 1 (research/shannon.md §2.4): empty rectangles, one uniform
# rule, small solid arrowheads, orthogonal arrows, labels in small sans capitals outside the boxes.

def block(ax, x, y, w, h, label_text=None, where="above", lw=None):
    lw = lw or T["figure"]["axis_lw"] * 1.6
    ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=lw, ec=c("ink"), joinstyle="miter"))
    if label_text:
        pos = {"above": (x, y + h, "left", "bottom", 0, 2), "below": (x + w / 2, y, "center", "top", 0, -2)}[where]
        ax.annotate(caps(label_text), (pos[0], pos[1]), xytext=(pos[4], pos[5]), textcoords="offset points",
                    ha=pos[2], va=pos[3], fontsize=T["figure"]["tick_pt"], color=c("ink"))


def arrow(ax, p, q, label_text=None, lw=None, color=None):
    lw = lw or T["figure"]["axis_lw"] * 1.6
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>,head_length=4,head_width=1.6", lw=lw,
                                 color=color or c("ink"), shrinkA=0, shrinkB=0, mutation_scale=1))
    if label_text:
        ax.annotate(caps(label_text), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), xytext=(0, 3),
                    textcoords="offset points", ha="center", va="bottom",
                    fontsize=T["figure"]["tick_pt"], color=c("ink"))
