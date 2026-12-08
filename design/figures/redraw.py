#!/usr/bin/env python3
"""Redraw two figures of the session package in each design direction, plus one block diagram.

Question: do the figure rules (design/DESIGN.md §7) hold up on the project's own data?

Command (from the repo root):
    bin/light -- .venv/bin/python design/figures/redraw.py [--direction journal]
Outputs: design/specimens/<direction>/figures/{annealing,fluctuations,diagram}.{pdf,svg,png}

The data are read from session/package/ and never changed. The two calculations the originals
import (`schur_diagonal`, `local_parameters` in formation_fluctuations.py; the series logic in
analyze.py) are re-implemented here line for line, so this script does not import the originals.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom, norm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import roofsfig as rf  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
PKG = REPO / "session" / "package"
DIRECTIONS = ["journal", "series", "layers"]


# --------------------------------------------- from formation_fluctuations.py (re-implemented)
def schur_diagonal(N):
    half = N // 2
    j = np.arange(1, half + 1, dtype=float)
    ratio = j / (N - j + 1)
    log_binomial = np.cumsum(-np.log2(ratio))
    log_multiplicity = log_binomial + np.log1p(-ratio) / np.log(2.0)
    cost = np.zeros(half + 1)
    for k, (r, log_f) in enumerate(zip(ratio, log_multiplicity), start=1):
        cost[k] = r * cost[k - 1] + (1 - r) * log_f
    n = np.arange(N + 1)
    return cost[np.minimum(n, N - n)]


def local_parameters(t):
    u = np.sqrt(t * (1 - t))
    log_odds = np.log2((1 - t) / t)
    b = u * log_odds / (1 - 2 * t)
    a = -1 / (np.log(2.0) * u**2) + b / (2 * u**3)
    d = 2 * b * u
    return b, np.sqrt(a * d), np.sqrt(d / a) / 2


def fluctuations(stem):
    t = 0.1
    b, freq, width = local_parameters(t)
    N = 4096
    n = np.arange(N + 1)
    off = -b * np.sqrt((n[:-1] + 1) * (N - n[:-1]))
    _, vec = eigh_tridiagonal(schur_diagonal(N), off, select="i", select_range=(0, 1))
    prob = np.mean(abs(vec) ** 2, axis=1)
    prob[n >= N // 2] = 0
    prob /= prob.sum()
    x = (n - N * t) / np.sqrt(N)
    k = abs(x) < 1.65
    data = np.genfromtxt(PKG / "Bosonic_Shannon_Dictionary" / "spectrum.csv", delimiter=",", names=True)

    fig, (ax, bx) = rf.figure("wide", height=2.05, ncols=2)
    A, B, ink = rf.cat(0), rf.cat(1), rf.c("ink_2")
    ax.plot(x[k], np.sqrt(N) * prob[k], color=A, lw=rf.T["figure"]["data_lw"] * 1.5)
    ax.plot(x[k], norm.pdf(x[k], scale=np.sqrt(width)), color=ink, ls=(0, (3, 2)))
    ax.plot(x[k], np.sqrt(N) * binom.pmf(n[k], N, t), color=B)
    ax.set(xlabel=r"$(n - N t_*)/\sqrt{N}$", ylabel="Conditional density", ylim=(0, None))
    ax.set_title("Inside one formation well")
    i = np.argmax(np.sqrt(N) * prob[k])
    j = np.searchsorted(x[k], 0.42)
    rf.label(ax, x[k][j], np.sqrt(N) * prob[k][j], "Schur ground\ndoublet", color=A, dx=6, dy=4, va="bottom")
    j = np.searchsorted(x[k], 0.95)
    rf.label(ax, x[k][j], norm.pdf(x[k][j], scale=np.sqrt(width)), "oscillator\nlimit", dx=4, dy=6, va="bottom")
    j = np.searchsorted(x[k], 0.0)
    rf.label(ax, x[k][j], np.sqrt(N) * binom.pmf(n[k][j], N, t), "i.i.d. source", color=B, dx=5, dy=-2)

    ms = rf.T["figure"]["marker_size"]
    bx.plot(data["N"], data["schur_gap"], color=A, marker="o", ms=ms)
    bx.plot(data["N"], data["type_gap"], color=B, marker="s", ms=ms * 0.9)
    bx.axhline(freq, color=ink, ls=(0, (3, 2)), lw=rf.T["figure"]["data_lw"] * 0.8)
    bx.set(xscale="log", xlabel="Boson number $N$", ylabel="Doublet spacing", ylim=(0.87, 2.15))
    bx.set_title("Approach to the same frequency")
    rf.label(bx, data["N"][1], data["schur_gap"][1], "Schur yield", color=A, dx=6, dy=-3, va="top")
    rf.label(bx, data["N"][0], freq, "empirical entropy", color=B, dx=0, dy=5, va="bottom")
    rf.label(bx, data["N"][-1], freq, "oscillator limit", dx=0, dy=4, ha="right", va="bottom")
    bx.set_ylim(0.87, 2.3)
    rf.logticks(bx.xaxis)
    rf.save(fig, stem)


# --------------------------------------------------- from analyze.py (re-implemented, drawing only)
def height_weight(row, index):
    logh = np.log(row["laplace_weights"]) + np.array([0.5 * sum(np.log(h)) for h in row["curvatures"]])
    h = np.exp(logh - logh.max())
    return float(h[index] / h.sum())


def annealing(stem):
    ret = PKG / "Roof_Annealing_Tests" / "results" / "retained"
    groups = {c: [json.loads(p.read_text()) for p in sorted(ret.glob(c + "_*_*.json"))] for c in ("six3", "flat6")}

    def series(ax, group, fun, color, text, dy=0, at=-1, marker="o"):
        rows = [[s for s in d["levels"] if s["tau"] <= 0.018] for d in group]
        t = np.array([s["tau"] for s in rows[0]])
        y = np.array([[fun(s) for s in row] for row in rows])
        med = np.median(y, axis=0)
        ax.fill_between(t, y.min(axis=0), y.max(axis=0), color=color, alpha=0.16, lw=0)
        ax.plot(t, med, color=color, marker=marker, ms=rf.T["figure"]["marker_size"] * 0.9)
        rf.label(ax, t[at], med[at], text, color=color, dx=5, dy=dy)
        ax.set_xscale("log")
        ax.set_xlim(0.023, 1.9e-6)
        ax.set_xticks([1e-2, 1e-3, 1e-4, 1e-5])
        ax.set_xlabel(r"Temperature $\tau$ (cooling to the right)")
        rf.logticks(ax.xaxis)

    fig, (a, b) = rf.figure("wide", height=2.25, ncols=2)
    series(a, groups["six3"], lambda s: s["first_rms_radius"], rf.cat(0), "quadratic\nminimum")
    series(a, groups["flat6"], lambda s: s["first_rms_radius"], rf.cat(1), "quartic\nminimum", marker="s")
    a.set_yscale("log")
    rf.logticks(a.yaxis)
    a.set_ylabel("RMS trace distance from peak")
    a.set_title("How quickly does the peak narrow?")
    series(b, groups["flat6"], lambda s: s["basin_weights"][0], rf.cat(2), "basin mass", dy=5)
    series(b, groups["flat6"], lambda s: s["laplace_weights"][0], rf.cat(1), "Gaussian\nestimate", marker="s")
    series(b, groups["flat6"], lambda s: height_weight(s, 0), rf.cat(3), "peak\nheight", marker="^")
    b.axhline(0.28, color=rf.c("ink_2"), ls=(0, (3, 2)), lw=rf.T["figure"]["data_lw"] * 0.8)
    rf.label(b, 0.02, 0.28, "exact weight 0.28", dx=0, dy=-4, va="top")
    b.set_ylim(-0.035, 1.04)
    b.set_ylabel("Weight given to the flat ray")
    b.set_title("Which estimate recovers its weight?")
    rf.save(fig, stem)


# ------------------------------------------------------------------- block diagram (Fig. 1 habit)
def diagram(stem):
    fig, ax = rf.figure("column", height=1.05)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 22)
    ax.set_axis_off()
    boxes = [(2, "ensemble"), (29, "convex roof"), (56, "measure on $\\mathbb{C}P^d$"), (83, "Fock state")]
    w, h, y = 15, 8, 6
    for x, name in boxes:
        rf.block(ax, x, y, w, h, name)
    for (x0, _), (x1, _) in zip(boxes, boxes[1:]):
        rf.arrow(ax, (x0 + w, y + h / 2), (x1, y + h / 2))
    rf.save(fig, stem)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--direction", action="append")
    a = ap.parse_args()
    for d in a.direction or DIRECTIONS:
        rf.use(d)
        out = REPO / "design" / "specimens" / d / "figures"
        fluctuations(out / "fluctuations")
        annealing(out / "annealing")
        diagram(out / "diagram")
        print("ok", d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
