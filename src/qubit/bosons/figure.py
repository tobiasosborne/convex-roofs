"""Where do the cheapest preparations of n_z^3 sit, and how fast do three levels approach their roofs?
Left: the ball seen from the front (z to the right, x up). The roof of n_z^3 is flat on the solid
cone spanned by the south pole and the circle at height 1/2 (seen edge-on as a vertical chord);
the level of n_x^2 + n_y^2 equals its roof on the z-axis at every N. Drawn from the formulas of
qb-bosons, Statement 4. Right: N times (roof - level) against N, from runs/qubit/qb-bosons/levels.json
(upper end of each numerical gap bracket).
Command from the repository root:
    bin/light -- .venv/bin/python -B src/qubit/bosons/figure.py
Output: runs/qubit/qb-bosons/gaps.svg
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf

RUN = ROOT / "runs/qubit/qb-bosons"
SERIES = [  # cost, target, label, hue index, dashed, label offset in points
    ("sq", [0, 0, 0], "$n_z^2$, centre", 0, False, 3),
    ("sq", [0, 0, 0.5], "$n_z^2$, $r_z=0.5$", 0, True, -5),
    ("cube", [0, 0, 0], "$n_z^3$, centre", 2, False, 5),
    ("perp", [0.6, 0, 0], "$n_x^2+n_y^2$, $r_x=0.6$", 1, False, 6),
    ("perp", [0.3, 0, 0], "$n_x^2+n_y^2$, $r_x=0.3$", 1, True, -3),
]


def main():
    data = json.loads((RUN / "levels.json").read_text())
    rf.use()
    rf.plt.rcParams["svg.hashsalt"] = "qb-bosons-gaps"
    fig, (ball, gaps) = rf.plt.subplots(1, 2, figsize=(rf.width("column"), 2.35),
                                         gridspec_kw=dict(width_ratios=[1, 1.45]))
    fig.subplots_adjust(left=0.02, right=0.97, bottom=0.17, top=0.88, wspace=0.28)

    angle = np.linspace(0, 2 * np.pi, 361)
    ball.set_aspect("equal")
    ball.axis("off")
    ball.set_xlim(-1.62, 1.25)
    ball.set_ylim(-1.3, 1.2)
    ball.plot(np.cos(angle), np.sin(angle), color=rf.c("ink_2"), lw=0.9)
    h = np.sqrt(3) / 2
    ball.fill([-1, 0.5, 0.5], [0, h, -h], color=rf.cat(2), alpha=0.18, lw=0)
    ball.plot([-1, 0.5, 0.5, -1], [0, h, -h, 0], color=rf.cat(2), lw=0.6)
    ball.plot([0.5, 0.5], [-h, h], color=rf.cat(2), lw=2.2)
    ball.plot([-1], [0], marker="o", ms=4.5, color=rf.cat(2))
    ball.plot([-1, 1], [0, 0], color=rf.cat(1), lw=2.0)
    ball.text(1.06, 0, "z", va="center")
    ball.text(0, 1.06, "x", ha="center")
    rf.label(ball, 0.5, -h, "circle at height 1/2", color=rf.cat(2), dx=0, dy=-6, va="top", ha="center")
    rf.label(ball, -1, 0, "south\npole", color=rf.cat(2), dx=-5, dy=0, va="center", ha="right")
    rf.label(ball, 0.0, 0, "z-axis", color=rf.cat(1), dx=-6, dy=-7, va="top", ha="center")
    ball.set_title("Flat roof of $n_z^3$; exact axis", loc="center")

    rows = {}
    for name, cost in data["costs"].items():
        for row in cost["rows"]:
            rows.setdefault((name, tuple(row["target"])), []).append(row)
    for name, target, text, hue, dashed, dy in SERIES:
        pts = sorted(rows[(name, tuple(target))], key=lambda r: r["N"])
        n = np.array([r["N"] for r in pts], dtype=float)
        g = np.array([r["gap_upper"] for r in pts])
        gaps.plot(n, n * g, color=rf.cat(hue), lw=1.2, ls="--" if dashed else "-",
                  marker="o", ms=2.2)
        rf.label(gaps, n[-1], n[-1] * g[-1], text, color=rf.cat(hue), dx=3, dy=dy, size=6.5)
    gaps.set_xscale("log")
    gaps.set_xticks([2, 4, 8, 16, 32, 48])
    gaps.set_xticklabels(["2", "4", "8", "16", "32", "48"])
    gaps.set_xlim(1.8, 48 * 4.2)
    gaps.set_ylim(-0.12, 2.35)
    gaps.minorticks_off()
    gaps.set_xlabel("bosons $N$")
    gaps.set_ylabel("$N\\,(R_f-L_N)$")
    gaps.set_title("Gap times $N$", loc="center")
    for side in ("top", "right"):
        gaps.spines[side].set_visible(False)
    fig.savefig(RUN / "gaps.svg", metadata={
        "Date": None, "Title": "The flat roof of a cubic and three level gaps"})
    rf.plt.close(fig)


if __name__ == "__main__":
    main()
