"""The layout fixture of the typesetting pipeline: print/test/fixtures/layout/layout.md and its figure.

Question: none; this is a test document. It exercises the page-layout rules of print/paginate.js:
a display never opens a page alone after its lead-in line; a figure that would leave a hole floats
past the text after it; a figure {width=60%} is set at 60 % of the measure; a figure {width=wide}
extends into the outer margin on a verso and on a recto; `toc: false` sets no contents list. The
filler paragraphs grow by one sentence each, so lead-ins land at every height of the page.
Command:  .venv/bin/python print/test/fixtures/layout/make_layout.py
Writes:   print/test/fixtures/layout/layout.md, print/test/fixtures/layout/figures/wide.svg
Colours are house tokens only (the renderer maps them to CSS custom properties).
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "design" / "figures"))
import roofsfig as rf  # noqa: E402

rf.use("series")
ink, ink2, ink3, acc = rf.c("ink"), rf.c("ink_2"), rf.c("ink_3"), rf.c("accent")

# the wide figure: the journal measure and its outer margin (roofsfig "wide")
fig, ax = rf.figure("wide", height=1.5)
th = np.linspace(0, 2 * np.pi, 721)
for k, c in ((2, ink2), (3, ink), (4, acc)):
    ax.plot(th, np.cos(k * th), color=c, lw=1.0 if c != ink else 1.4)
    rf.label(ax, th[-1], np.cos(k * th[-1]), rf"$\cos {k}\theta$", color=c)
ax.set_xlim(0, 2 * np.pi)
ax.set_xticks([0, np.pi, 2 * np.pi], ["0", r"$\pi$", r"$2\pi$"])
ax.set_yticks([-1, 0, 1])
ax.set_xlabel(r"$\theta$", color=ink2)
(HERE / "figures").mkdir(exist_ok=True)
rf.save(fig, HERE / "figures" / "wide", formats=("svg",))

SENT = [
    "A rebit state is one point of the unit disc, its Bloch number $m = z + ix$.",
    "Its pure states lie on the rim, at $m = e^{i\\theta}$.",
    "An ensemble is a probability measure on the circle whose average point is $m$.",
    "The cost of an ensemble is the average of $f$ over it.",
    "The roof is the least cost over all ensembles of the state.",
    "It is convex, and it agrees with $f$ on the rim.",
    "Its graph is the lower convex hull of the lifted curve $(\\cos\\theta, \\sin\\theta, f(\\theta))$.",
]


import re  # noqa: E402

WORDS = re.sub(r"\$[^$]*\$", "it", " ".join(SENT)).split()   # the filler has no maths


STEP = int(sys.argv[1]) if len(sys.argv) > 1 else 7   # words added per section (7: every rule fires)


def filler(n: int) -> str:
    """n * STEP words of the sentences above, cut at a word, ended with a full stop"""
    w = [WORDS[i % len(WORDS)] for i in range(STEP * n)]
    return " ".join(w).rstrip(".,") + "."


parts = ["""---
title: "Layout fixture"
subtitle: "Lead-ins and their displays, floating figures, figure widths"
pagetitle: "Layout test document"
date: "2026-12-09"
toc: false
---

This test document is written by `print/test/fixtures/layout/make_layout.py`. Each section below
ends a paragraph with a colon and goes on with a display; the paragraphs before grow by one
sentence each, so some lead-in falls on the last line of a page. It has three numbered sections
and `toc: false`, so it has no contents list.
"""]
fig_at = {3: "wide-a", 6: "narrow", 13: "wide-b", 22: "wide-c"}
for k in range(1, 31):
    if k in (1, 10, 20):
        parts.append(f"## Section {k} {{#sec-s{k}}}\n")
    # odd k: the lead-in is a paragraph of its own; even k: the last line of the filler paragraph
    parts.append(filler(k + 1) + ("\n" if k % 2 else ""))
    parts.append(f"The case $k = {k}$ is closed by the identity:\n$$\n\\int_0^{{2\\pi}} \\cos^2({k}\\theta)\\,\\frac{{d\\theta}}{{2\\pi}} = \\frac12 .\n$$\n"
                 "It holds for every $k \\ge 1$.\n")
    if k in fig_at:
        name = fig_at[k]
        if name == "narrow":
            parts.append("![The disc of the fixture, set at 60 % of the measure "
                         "(`{width=60%}`).](../native/figures/chord.svg){#fig-narrow width=60%}\n")
        else:
            parts.append(f"![Three cosines over one turn, drawn at the measure and its outer margin "
                         f"(`{{width=wide}}`).](figures/wide.svg){{#fig-{name} width=wide}}\n")
# a program output longer than a page, with lines wider than the measure
rows = [("  " if k % 3 else "") + f"cost c{k}: a grid {0.5 - k / 997:.10f}, pair LP/2 {0.5 - k / 997:.10f}, a upper (1e6 rays) {0.5:.10f}, exact {0.5:.10f}"
        for k in range(40)]
parts.append("A program output, wider than the measure and longer than a page:\n\n"
             "```{.output src=\"runs/none/summary.txt\"}\n" + "\n".join(rows) + "\n```\n")
# the same inside a check paragraph (the node collection has three such)
parts.append("::: check\n**Check.** The same output inside a check paragraph:\n\n"
             "```{.output src=\"runs/none/summary.txt\"}\n" + "\n".join(rows[:30]) + "\n```\n:::\n")
parts.append("The figures are @fig-wide-a, @fig-narrow, @fig-wide-b and @fig-wide-c.\n")
(HERE / "layout.md").write_text("\n".join(parts))
