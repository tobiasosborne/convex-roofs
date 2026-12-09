"""make_boson_matrix: why N bosons pay less than any mixture of condensates, and by how much.

Question: for the cost cos²θ (measured on the bosons by Z⊗Z averaged over pairs) at the state
m = 0, what does the bosons' cheapest N-particle state look like next to the cheapest mixture of
condensates, and how does the bosons' least cost (the level) approach the roof as N grows? In the
rescaled circular basis of node rb-bosons, a mixture of condensates is a matrix constant along each
diagonal (Statement 1); the bosons' minimiser at m = 0 is the checkerboard of Statement 4, which is
not; its cost is −1/(N−1) for even N and −1/N for odd N, against the roof 0.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_boson_matrix.py
Reads:  runs/rebit/rb-bosons/exact.json: matrices[N].checkerboard (the bosons' G, exact), .energy
        (the level, exact), .roof_moments (c_0..c_N of the roof mixture; its matrix is c_{l−j});
        runs/rebit/rb-bosons/levels.json: levels with cost "sq", r = 0 (the level at m = 0 for
        N = 2..12, 16, 20, 24, 32, 48, by semidefinite programming) and the roof there.
Checks: every SDP level agrees with −1/(N−1) or −1/N (Statement 4) to the file's tolerance, and
        with exact.json at N = 2, 3, 4; both matrices have trace condition Σ b_{N,j} G_jj = 1;
        the main-diagonal values are printed in cells that are zero; in the enlarged corner of (b)
        the last dot (N = 48, level −1/47) has more than 6 pt of paper between it and the roof line.
Drawn at the journal column width (4.30 in), so every label is at its printed size (≥ 7 pt). Dot
area is proportional to the size of the entry (one scale, largest 6); solid positive, ring negative.
Writes: rebit/figures/boson-matrix.svg. Deterministic.
"""
from __future__ import annotations

import json
import re
from fractions import Fraction
from math import comb

import numpy as np

import figkit as K

EXACT = K.REPO / "runs/rebit/rb-bosons/exact.json"
LEVELS = K.REPO / "runs/rebit/rb-bosons/levels.json"
NS = (2, 3, 4)


def num(s: str) -> float:
    """An exact entry of exact.json: an integer, a/b or \\frac{a}{b}, with an optional sign."""
    s = s.replace(" ", "")
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", s)
    if m:
        v = Fraction(int(m[2]), int(m[3]))
        return float(-v if m[1] else v)
    return float(Fraction(s))


VMAX = 6.0          # the largest entry drawn (N = 4, the corners): its dot nearly fills its cell


def dot_d(v: float, cell: float) -> float:
    """Dot diameter: area proportional to the size of the entry, one scale for every matrix."""
    return 0.9 * cell * np.sqrt(abs(v) / VMAX)


def matrix(x0, y0, cell, M, colour, tint_op, frame=True, diag=None):
    """One matrix as dots: area proportional to the size of the entry, solid if positive, an open
    ring if negative; each diagonal a pale band through its dots as wide as the dots it joins, so a
    matrix constant along its diagonals is a set of straight stripes and any other is beads on a
    string. `diag`: strings printed beside the main diagonal, each one cell to the right of its dot
    (that cell is always empty here: the first diagonals off the main one are zero)."""
    n = len(M) - 1
    out = [K.poly([(x0, y0), (x0 + (n + 1) * cell, y0), (x0 + (n + 1) * cell, y0 + (n + 1) * cell),
                   (x0, y0 + (n + 1) * cell)], "none", stroke=K.C["rule"], w=K.HAIR)] if frame else []
    cx = lambda l: x0 + (l + 0.5) * cell
    cy = lambda j: y0 + (j + 0.5) * cell
    rad = lambda j, l: 0.5 * dot_d(M[j][l], cell)
    k = np.sqrt(0.5)
    for d in range(-n, n + 1):
        for j in range(max(0, -d), min(n, n - d)):
            r1, r2 = rad(j, j + d), rad(j + 1, j + 1 + d)
            if r1 < 0.3 and r2 < 0.3:
                continue
            ax, ay, bx, by = cx(j + d), cy(j), cx(j + 1 + d), cy(j + 1)
            out.append(K.poly([(ax + r1 * k, ay - r1 * k), (bx + r2 * k, by - r2 * k),
                               (bx - r2 * k, by + r2 * k), (ax - r1 * k, ay + r1 * k)], colour, op=tint_op))
    for j in range(n + 1):
        for l in range(n + 1):
            v = M[j][l]
            r = rad(j, l)
            if r < 0.3:
                continue
            if v > 0:
                out.append(K.circle(cx(l), cy(j), r, fill=colour))
            else:
                out.append(K.circle(cx(l), cy(j), r - 0.45, fill=K.C["paper"], stroke=colour, w=0.9))
    if diag:
        for j, s in enumerate(diag):
            assert j == n or abs(M[j][j + 1]) < 1e-12
            out.append(K.text(cx(j + 1), cy(j) + 2.5, s, size=K.TICK_PT, fill=K.C["ink"], anchor="middle"))
    return out


def frac(s: str) -> str:
    """An exact entry as printed: 1/3, 2/3, −2."""
    s = s.replace(" ", "")
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", s)
    if m:
        s = f"{m[1]}{m[2]}/{m[3]}"
    return s.replace("-", "−")


def main():
    ex = json.loads(EXACT.read_text())
    lv = json.loads(LEVELS.read_text())
    tol = lv["tolerance"]
    pts = sorted((x["N"], x["level"], x["roof"]) for x in lv["levels"] if x["cost"] == "sq" and x["r"] == 0.0)
    for N, L, roof in pts:
        exact = -1 / (N - 1) if N % 2 == 0 else -1 / N
        assert abs(L - exact) < tol and abs(roof) < 1e-12, (N, L, exact)
        if str(N) in ex["matrices"]:
            assert abs(L - float(Fraction(ex["matrices"][str(N)]["energy"]))) < tol
    mats = {}
    for N in NS:
        e = ex["matrices"][str(N)]
        G = [[num(s) for s in row] for row in e["checkerboard"]]
        c = [float(v) for v in e["roof_moments"]]
        T = [[c[abs(l - j)] for l in range(N + 1)] for j in range(N + 1)]   # real c: c_{−d} = c_d
        for M in (G, T):
            assert abs(sum(comb(N, j) / 2 ** N * M[j][j] for j in range(N + 1)) - 1) < 1e-12
        mats[N] = (G, T, e["energy"])

    ink, ink2, ink3, acc = K.C["ink"], K.C["ink_2"], K.C["ink_3"], K.C["accent"]
    W = K.rf.width("column") * K.PT   # the journal column, 4.30 in: labels at their printed size
    lab, tick = K.LABEL_PT, K.TICK_PT
    body = []

    # ---- panel a: the matrices
    cell = 16.0
    gap = 26.0
    widths = [(N + 1) * cell for N in NS]
    x = (W - sum(widths) - gap * (len(NS) - 1)) / 2 - 4
    xs = []
    for w_ in widths:
        xs.append(x)
        x += w_ + gap
    hmax = max(widths)
    body.append(K.text(0, 11, [("a", "sans")], size=lab + 0.5, fill=ink, weight="600"))
    body.append(K.text(10, 11, [("the cost cos²", "sans"), ("θ", "math"), ("\u00a0\u00a0at ", "sans"), ("m", "math"),
                                (" = 0, in the basis of the circle", "sans")], size=lab, fill=ink2))
    # the key: solid positive, ring negative, area the size
    kx = W - 70
    body.append(K.circle(kx, 22.5, 0.5 * dot_d(1, cell), fill=ink))
    body.append(K.text(kx + 5, 25, "+", size=tick, fill=ink2))
    body.append(K.circle(kx + 18, 22.5, 0.5 * dot_d(1, cell) - 0.45, fill=K.C["paper"], stroke=ink, w=0.9))
    body.append(K.text(kx + 23, 25, "−", size=tick, fill=ink2))
    body.append(K.text(kx + 33, 25, "area: size", size=tick, fill=ink2))
    y_h1 = 25.0
    body.append(K.text(0, y_h1, "the bosons’ cheapest state:", size=lab, fill=ink))
    body.append(K.text(0, y_h1 + 10, "not constant along its diagonals", size=tick, fill=ink2))
    y_b = y_h1 + 26
    y_h2 = y_b + hmax + 30
    body.append(K.text(0, y_h2, "the cheapest mixture of condensates:", size=lab, fill=ink))
    body.append(K.text(0, y_h2 + 10, "constant along every diagonal; it costs the roof, 0", size=tick, fill=ink2))
    y_t = y_h2 + 18
    for x0, N in zip(xs, NS):
        G, T, en = mats[N]
        Gs = ex["matrices"][str(N)]["checkerboard"]
        w_ = (N + 1) * cell
        yb = y_b + (hmax - w_)
        yt = y_t
        body.append(K.text(x0 + w_ / 2, yb - 5, [("N", "math"), (f" = {N}", "up")], size=lab + 0.5, fill=ink, anchor="middle"))
        body += matrix(x0, yb, cell, G, ink, 0.13, diag=[frac(Gs[j][j]) for j in range(N + 1)])
        body += matrix(x0, yt, cell, T, acc, 0.2, diag=[f"{T[j][j]:g}" for j in range(N + 1)])
        lev = en.replace("-", "−")
        body.append(K.text(x0 + w_ / 2, yb + w_ + 10, f"level {lev}", size=tick, fill=ink, anchor="middle"))
    y_endA = y_t + hmax

    # ---- panel b: the level against 1/N
    yb0 = y_endA + 24
    body.append(K.text(0, yb0, [("b", "sans")], size=lab + 0.5, fill=ink, weight="600"))
    body.append(K.text(10, yb0, [("the level rises to the roof as ", "sans"), ("N", "math"), (" grows", "sans")],
                       size=lab, fill=ink2))
    px0, px1 = 34.0, W - 14
    py0, py1 = yb0 + 30, yb0 + 120          # y of level 0 and of level −1
    X = lambda invN: px0 + (px1 - px0) * invN / 0.5
    Y = lambda L: py0 + (py1 - py0) * (-L)
    # axes: 1/N along the top (ticks named by N), level on the left
    body.append(K.line([(px0, py0 - 12), (px1, py0 - 12)], K.C["rule"], w=K.HAIR))
    for N in (2, 3, 4, 6, 8, 12, 24):
        body.append(K.line([(X(1 / N), py0 - 12), (X(1 / N), py0 - 14.5)], ink3, w=K.HAIR))
        body.append(K.text(X(1 / N), py0 - 17, str(N), size=tick, fill=ink2, anchor="middle"))
    body.append(K.text(X(0), py0 - 17, "∞", size=tick, fill=ink2, anchor="middle"))
    body.append(K.text(px0 - 7, py0 - 17, [("N", "math")], size=tick, fill=ink2, anchor="end"))
    body.append(K.line([(px0 - 3, py0), (px0 - 3, py1)], K.C["rule"], w=K.HAIR))
    for L, s_ in ((0, "0"), (-1 / 3, "−1/3"), (-1, "−1")):
        body.append(K.line([(px0 - 5.5, Y(L)), (px0 - 3, Y(L))], ink3, w=K.HAIR))
        body.append(K.text(px0 - 7, Y(L) + 2.4, s_, size=tick, fill=ink2, anchor="end"))
    # the roof
    body.append(K.line([(X(0), Y(0)), (X(0.5), Y(0))], acc, w=1.1))
    body.append(K.text(X(0.5), Y(0) - 3.5, "roof", size=tick, fill=ink, anchor="end"))

    # the levels: dots; a pair N = 2k − 1, 2k shares one level (a short tie, where both are computed)
    lvl = {N: L for N, L, _ in pts}

    def levels(Xf, Yf, rdot, keep=lambda N: True):
        out = []
        for N in lvl:
            if N % 2 == 0 and (N - 1) in lvl and keep(N):
                out.append(K.line([(Xf(1 / (N - 1)), Yf(lvl[N])), (Xf(1 / N), Yf(lvl[N]))], ink2, w=0.6))
        for N, L in lvl.items():
            if keep(N):
                out.append(K.atom(Xf(1 / N), Yf(L), r=rdot))
        return out

    body += levels(X, Y, 1.7)
    body.append(K.text(X(0.5) - 5, Y(-1) + 2.5, [("level, ", "sans"), ("N", "math"), (" = 2", "up")], size=tick, fill=ink, anchor="end"))
    body.append(K.text(X(1 / 3) + 5, Y(-1 / 3) + 2.5, [("N", "math"), (" = 3 and 4 share a level,", "sans")],
                       size=tick, fill=ink2))
    body.append(K.text(X(1 / 3) + 5, Y(-1 / 3) + 11.5, "as do 5 and 6, …", size=tick, fill=ink2))

    # the enlargement of the corner near N = ∞: every level stays below the roof
    zx1, zy1 = 1 / 10.5, -0.11                   # the corner enlarged: N ≥ 11, level ≥ −0.11
    ix0, ix1, iy0, iy1 = px0 + 8, px0 + 124, py0 + 28, py1 - 2
    Xi = lambda invN: ix0 + (ix1 - ix0) * invN / zx1
    Yi = lambda L: iy0 + 8 + (iy1 - iy0 - 8) * L / zy1
    body.append(K.poly([(X(0), Y(0) - 1.5), (X(zx1), Y(0) - 1.5), (X(zx1), Y(zy1)), (X(0), Y(zy1))], "none",
                       stroke=ink3, w=K.HAIR))
    body.append(K.line([(X(0), Y(zy1)), (ix0, iy0)], ink3, w=K.HAIR))
    body.append(K.line([(X(zx1), Y(zy1)), (ix1, iy0)], ink3, w=K.HAIR))
    body.append(K.poly([(ix0, iy0), (ix1, iy0), (ix1, iy1), (ix0, iy1)], K.C["paper"], stroke=ink3, w=K.HAIR))
    body.append(K.line([(ix0, Yi(0)), (ix1, Yi(0))], acc, w=1.1))
    body += levels(Xi, Yi, 1.7, keep=lambda N: 1 / N < zx1 and lvl[N] > zy1)
    n_last = max(lvl)
    gap_pt = Yi(lvl[n_last]) - Yi(0)
    assert gap_pt - 1.7 - 0.55 > 6.0, gap_pt          # paper between the last dot and the roof line
    lf = Fraction(lvl[n_last]).limit_denominator(1000)
    assert abs(float(lf) - lvl[n_last]) < tol
    lx, ly = ix0 + 6, iy1 - 9                    # its label, in the empty lower left, with a leader
    body.append(K.line([(lx + 8, ly - 8), (Xi(1 / n_last), Yi(lvl[n_last]) + 2.6)], ink3, w=K.HAIR))
    body.append(K.text(lx, ly, [("N", "math"), (f" = {n_last}: level ", "up"), (f"−{-lf.numerator}/{lf.denominator}", "up")],
                       size=tick, fill=ink))
    for N in (12, 24):
        body.append(K.line([(Xi(1 / N), iy1), (Xi(1 / N), iy1 - 2.5)], ink3, w=K.HAIR))
        body.append(K.text(Xi(1 / N), iy1 + 8, str(N), size=tick, fill=ink2, anchor="middle"))
    body.append(K.text(ix0 - 2, iy1 + 8, [("N", "math"), (" = ∞", "up")], size=tick, fill=ink2))
    body.append(K.text(ix1 - 3, iy0 + 18, "enlarged", size=tick, fill=ink3, anchor="end"))
    H = iy1 + 12
    svg = K.svg(W, H, [b for b in body if b], "Bosons against mixtures of condensates",
                "Panel a: for the cost cos squared theta at m = 0 and N = 2, 3, 4, the bosons' cheapest state "
                "(black dots, a checkerboard whose main diagonal is not constant) above the cheapest mixture of "
                "condensates (vermilion, constant along each diagonal); dot area is the size of each entry, solid "
                "positive, open ring negative, and the main diagonal is labelled with its values. Panel b: the "
                "bosons' least cost against 1/N, rising in pairs from −1 at N = 2 toward the roof 0, with the "
                "corner near N = infinity enlarged: N = 48 sits at −1/47, below the roof.")
    K.write("boson-matrix", svg)


if __name__ == "__main__":
    main()
