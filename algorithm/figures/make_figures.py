"""make_figures: the five pictures of algorithm/summary.md (document `algorithm-summary`, CR 9).

Question: what does a certified interval for a convex roof look like, why does a polynomial under
the entropy turn the hard half into one eigenvalue problem, and where do the intervals stand at
local dimension 20?

Command (repo root): bin/light -- .venv/bin/python algorithm/figures/make_figures.py
Reads:  runs/al-copies/frontier.json (random ranks 5 to 64), runs/al-noise/portfolio.json (noise
        ladders, thermal states, the generic full-rank draw), runs/al-fast/coder20_u_curve.json
        (upper end against the number of atoms). The rows of nodes/al-lower.md (rotated symmetric
        states, random ranks 2 to 4) and of nodes/al-race.md (bound-entangled blocks) are copied
        below with their source; figure 1 is computed here from the closed rebit roof
        (rb-closed), figure 2 from the definition.
Writes: algorithm/figures/{certificate,polynomial,board,frontier,open-gap}.svg. Deterministic.

Colours, the same in every figure: ink = the cost and the atoms; blue = the field (the lower
side); vermilion = the width of the interval; ochre = gold grade, grey = silver, open = wide.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "rebit" / "figures"))
import figkit as K  # noqa: E402

INK, INK2, INK3, RULE, RULE2, ACC, TINT, BLUE = (K.C[k] for k in
                                                 ("ink", "ink_2", "ink_3", "rule", "rule_2", "accent", "tint", "blue"))
GOLD = K.TOK["--cat-4"]
W = K.W_WORKING
T, L_ = K.TICK_PT, K.LABEL_PT


def write(name: str, content: str) -> None:
    out = HERE / f"{name}.svg"
    bad = sorted({h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", content)} - {v.lower() for v in K.TOK.values()})
    if bad:
        raise SystemExit(f"{name}: colours outside the palette: {bad}")
    out.write_text(content)
    print(f"wrote {out.relative_to(REPO)} ({len(content) // 1024} kB)")


def sans(x, y, s, size=T, fill=INK2, anchor="start", weight=None):
    return K.text(x, y, [(s, "sans")], size=size, fill=fill, anchor=anchor, weight=weight)


def num(x, y, s, size=T, fill=INK2, anchor="start"):
    return K.text(x, y, [(s.replace("-", "−"), "up")], size=size, fill=fill, anchor=anchor)


def down(v, nd=4):
    return math.floor(v * 10 ** nd) / 10 ** nd


def up(v, nd=4):
    return math.ceil(v * 10 ** nd) / 10 ** nd


def grade(Lo, Up):
    w = Up - Lo
    if w <= 0.05 or w <= 0.02 * Up:
        return "gold"
    if w <= 0.2 or w <= 0.10 * Up:
        return "silver"
    return "wide"


def mark(x, y, g, r=2.3):
    if g == "gold":
        return K.circle(x, y, r, fill=GOLD)
    if g == "silver":
        return K.circle(x, y, r, fill=INK3)
    return K.circle(x, y, r - 0.3, fill="none", stroke=INK3, w=0.7)


# ------------------------------------------------------------------ 1. the certificate
def h2(p):
    p = np.clip(p, 1e-300, 1)
    q = np.clip(1 - p, 1e-300, 1)
    return -(p * np.log2(p) + q * np.log2(q))


def cost(t):
    return h2((1 + np.cos(t)) / 2)


def Froof(s):
    return h2((1 + np.sqrt(np.clip(1 - np.asarray(s, float) ** 2, 0, 1))) / 2)


def fig_certificate():
    z, x = 0.2, 0.6                                    # the state m = z + ix
    th = np.linspace(0, 2 * np.pi, 2001)
    # the best: atoms where sin θ = x, the field tangent to the profile F at x
    t0 = math.asin(x)
    slope = float((Froof(x + 1e-6) - Froof(x - 1e-6)) / 2e-6)
    best_atoms = [(t0, (1 + z / math.cos(t0)) / 2), (math.pi - t0, (1 - z / math.cos(t0)) / 2)]
    best_field = lambda t: float(Froof(x)) + slope * (np.sin(t) - x)
    assert np.all(cost(th) - best_field(th) > -1e-9)
    # a poor one: a chord through m that is not level, and a field of half the slope
    a = 0.2
    ea, m = complex(math.cos(a), math.sin(a)), complex(z, x)
    d = (m - ea) / abs(m - ea)
    s = -2 * (ea.real * d.real + ea.imag * d.imag)      # second meeting of the line with the circle
    eb = ea + s * d
    b = math.atan2(eb.imag, eb.real) % (2 * math.pi)
    pa = abs(eb - m) / abs(eb - ea)
    poor_atoms = [(a, pa), (b, 1 - pa)]
    c = 0.5 * slope
    e = float(np.min(cost(th) - c * np.sin(th)))
    poor_field = lambda t: c * np.sin(t) + e
    out = {}
    for name, atoms, field in (("poor", poor_atoms, poor_field), ("best", best_atoms, best_field)):
        mz = sum(p * complex(math.cos(t), math.sin(t)) for t, p in atoms)
        assert abs(mz - m) < 1e-12, (name, mz)
        U = sum(p * float(cost(t)) for t, p in atoms)
        Lo = sum(p * float(field(t)) for t, p in atoms)
        assert abs(Lo - float(field(0) - 0 + (field(math.pi / 2) - field(0)) * x)) < 1e-12  # affine in the state
        out[name] = (atoms, field, Lo, U)
    assert abs(out["best"][2] - out["best"][3]) < 1e-9 and abs(out["best"][3] - float(Froof(x))) < 1e-12

    pw, ph, gapx = 140.0, 96.0, 36.0
    x0s = [24.0, 24.0 + pw + gapx]
    ytop, ylo, yhi = 24.0, -0.45, 1.08
    H = ytop + ph + 46
    X = lambda t, x0: x0 + pw * t / (2 * np.pi)
    Y = lambda v: ytop + ph * (yhi - v) / (yhi - ylo)
    body = []
    titles = {"poor": "a poor certificate", "best": "the best certificate"}
    for x0, name in zip(x0s, ("poor", "best")):
        atoms, field, Lo, U = out[name]
        body.append(sans(x0, 12, titles[name], size=L_, fill=INK, weight=600))
        # axes
        body.append(K.line([(x0, Y(0)), (x0 + pw, Y(0))], RULE, w=K.HAIR))
        body.append(K.line([(x0, Y(ylo)), (x0, Y(yhi))], INK3, w=K.AXIS))
        for v in (0, 1):
            body.append(K.line([(x0 - 2.5, Y(v)), (x0, Y(v))], INK3, w=K.AXIS))
            body.append(num(x0 - 4.5, Y(v) + 2.5, f"{v}", anchor="end"))
        for k, lab in enumerate(("0", "π/2", "π", "3π/2", "2π")):
            xx = X(k * np.pi / 2, x0)
            body.append(K.line([(xx, Y(ylo)), (xx, Y(ylo) + 2.5)], INK3, w=K.AXIS))
            body.append(num(xx, Y(ylo) + 11, lab, anchor="middle"))
        body.append(K.line([(x0, Y(ylo)), (x0 + pw, Y(ylo))], INK3, w=K.AXIS))
        body.append(K.text(x0 + pw + 9, Y(ylo) + 11, [("θ", "math")], size=T + 0.5))
        # the field, clipped to the frame; the cost
        fv = field(th)
        for ok, i0, i1 in K.split_runs(fv >= ylo):
            if ok and i1 - i0 > 1:
                body.append(K.line([(X(t, x0), Y(v)) for t, v in zip(th[i0:i1:5], fv[i0:i1:5])], BLUE, w=1.1))
        body.append(K.line([(X(t, x0), Y(v)) for t, v in zip(th[::5], cost(th[::5]))], INK, w=K.DATA))
        # the atoms and the gaps under them
        for t, p in atoms:
            xa, yc, yf = X(t, x0), Y(float(cost(t))), Y(float(field(t)))
            if yf - yc > 1.5:
                body.append(K.line([(xa, yc + 2.2), (xa, yf)], ACC, w=1.6))
                body.append(sans(xa - 4, (yc + yf) / 2 + 2.5, "gap", fill=ACC, anchor="end"))
            body.append(K.atom(xa, yc, r=2.2))
        yb = Y(ylo) + 27
        body.append(K.text(x0, yb, [("L", "math"), (f" = {Lo:.3f}", "up")], size=L_, fill=BLUE, weight=600))
        body.append(K.text(x0 + 50, yb, [("U", "math"), (f" = {U:.3f}", "up")], size=L_, fill=INK, weight=600))
        body.append(K.text(x0 + 100, yb, [("U", "math"), (" − ", "up"), ("L", "math"), (f" = {max(U - Lo, 0):.3f}", "up")],
                           size=L_, fill=ACC, weight=600) if U - Lo > 1e-6 else
                    sans(x0 + 100, yb, "width 0", size=L_, fill=ACC, weight=600))
    # labels on the first panel
    x0 = x0s[0]
    body.append(sans(X(3.55, x0), Y(1.0) + 2, "cost", fill=INK))
    body.append(sans(X(1.05, x0), Y(0.05) + 9, "field", fill=BLUE))
    desc = ("Two panels over one turn of the angle θ. In each: the cost of the pure states (black), a field that "
            "stays under it (blue), and the two pure states of a preparation of one mixed state (dots). Left: the field does not touch the cost at the atoms; the weighted gaps (vermilion) add up to "
            f"the width {out['poor'][3] - out['poor'][2]:.3f}. Right: the field touches the cost at both atoms; the "
            "width is zero.")
    write("certificate", K.svg(W, H, body, "A certificate is a preparation above and a field below", desc))
    return {k: (v[2], v[3]) for k, v in out.items()}


# ------------------------------------------------------------------ 2. a polynomial under the entropy
def g(x):
    x = np.asarray(x, float)
    return np.where(x > 0, -x * np.log2(np.clip(x, 1e-300, 1)), 0.0)


def under(nodes):
    """Coefficients c_1..c_2k of the polynomial with p(0) = 0 that touches −x log₂ x at each node."""
    k = len(nodes)
    A, rhs = [], []
    for a in nodes:
        A.append([a ** i for i in range(1, 2 * k + 1)])
        rhs.append(float(g(a)))
        A.append([i * a ** (i - 1) for i in range(1, 2 * k + 1)])
        rhs.append(-(1 + math.log(a)) / math.log(2))
    c = np.linalg.solve(np.array(A), np.array(rhs))
    return lambda x: sum(ci * np.asarray(x, float) ** i for i, ci in enumerate(c, start=1))


def fig_polynomial():
    sets = {2: [0.66], 4: [0.23, 0.87], 8: [0.07, 0.35, 0.70, 0.96]}   # by a small search: least worst loss on [0, 1]
    xs = np.linspace(0, 1, 4001)
    ps = {k: under(v) for k, v in sets.items()}
    for k, p in ps.items():
        assert np.all(g(xs) - p(xs) > -1e-10), k        # the polynomial stays under the entropy term
    pw, ph = 150.0, 100.0
    xa, xb, ytop = 22.0, 22.0 + 150 + 40, 22.0
    H = ytop + ph + 28
    body = []
    # left: the entropy term and the quartic under it
    X = lambda x: xa + pw * x
    Y = lambda v: ytop + ph * (0.58 - v) / 0.66
    body.append(sans(xa, 12, "under the entropy, touching at chosen points", size=L_, fill=INK, weight=600))
    body.append(K.line([(X(0), Y(0)), (X(1), Y(0))], INK3, w=K.AXIS))
    body.append(K.line([(X(0), Y(-0.08)), (X(0), Y(0.58))], INK3, w=K.AXIS))
    for v in (0, 0.5, 1):
        body.append(K.line([(X(v), Y(0)), (X(v), Y(0) + 2.5)], INK3, w=K.AXIS))
        body.append(num(X(v), Y(0) + 11, f"{v:g}", anchor="middle"))
    for v in (0, 0.5):
        body.append(K.line([(X(0) - 2.5, Y(v)), (X(0), Y(v))], INK3, w=K.AXIS))
        body.append(num(X(0) - 4.5, Y(v) + 2.5, f"{v:g}", anchor="end"))
    body.append(K.text(X(1) + 4, Y(0) + 11, [("x", "math")], size=T + 0.5))
    for k, dash in ((2, "1 2.4"), (4, None)):
        pv = ps[k](xs)
        for ok, i0, i1 in K.split_runs(pv >= -0.08):
            if ok and i1 - i0 > 1:
                body.append(K.line([(X(x), Y(v)) for x, v in zip(xs[i0:i1:10], pv[i0:i1:10])], BLUE, w=1.0, dash=dash))
    body.append(K.line([(X(x), Y(v)) for x, v in zip(xs[::10], g(xs[::10]))], INK, w=K.DATA))
    for a in sets[4]:
        body.append(K.circle(X(a), Y(float(g(a))), 2.0, fill=BLUE))
    body.append(K.circle(X(sets[2][0]), Y(float(g(sets[2][0]))), 1.9, fill=K.C["paper"], stroke=BLUE, w=0.8))
    body.append(K.text(X(0.60), Y(0.50), [("−", "up"), ("x", "math"), (" log", "up"), ("2", "sub"), (" ", "up"), ("x", "math")],
                       size=T + 0.5, fill=INK))
    for row, (dash, lab) in enumerate((("1 2.4", "degree 2, touching once"), (None, "degree 4, touching twice"))):
        yk = Y(0.15) + 10 * row
        body.append(K.line([(X(0.14), yk - 2.5), (X(0.14) + 13, yk - 2.5)], BLUE, w=1.0, dash=dash))
        body.append(sans(X(0.14) + 17, yk, lab, fill=BLUE))
    # right: what is lost, on a logarithmic scale
    X2 = lambda x: xb + (W - 36 - xb) * x
    lo, hi = -6.0, 0.0
    Y2 = lambda v: ytop + ph * (hi - np.log10(np.clip(v, 10 ** lo, None))) / (hi - lo)
    body.append(sans(xb, 12, "what the polynomial gives away (bits)", size=L_, fill=INK, weight=600))
    body.append(K.line([(X2(0), Y2(10 ** lo)), (X2(1), Y2(10 ** lo))], INK3, w=K.AXIS))
    body.append(K.line([(X2(0), Y2(10 ** lo)), (X2(0), Y2(10 ** hi))], INK3, w=K.AXIS))
    for v in (0, 0.5, 1):
        body.append(K.line([(X2(v), Y2(10 ** lo)), (X2(v), Y2(10 ** lo) + 2.5)], INK3, w=K.AXIS))
        body.append(num(X2(v), Y2(10 ** lo) + 11, f"{v:g}", anchor="middle"))
    body.append(K.text(X2(1) + 4, Y2(10 ** lo) + 11, [("x", "math")], size=T + 0.5))
    for ex in (0, -2, -4, -6):
        body.append(K.line([(X2(0) - 2.5, Y2(10.0 ** ex)), (X2(0), Y2(10.0 ** ex))], INK3, w=K.AXIS))
        body.append(K.text(X2(0) - 4.5, Y2(10.0 ** ex) + 2.5, [("10", "up"), (f"{ex}".replace("-", "−"), "sup")] if ex else [("1", "up")],
                           size=T, anchor="end"))
        if ex != -6:
            body.append(K.line([(X2(0), Y2(10.0 ** ex)), (X2(1), Y2(10.0 ** ex))], RULE2, w=K.HAIR))
    for k, wd, op in ((2, 0.8, 0.55), (4, 1.0, 0.8), (8, 1.4, 1.0)):
        loss = g(xs) - ps[k](xs)
        assert loss.max() <= 10 ** hi, (k, loss.max())
        body.append(K.line([(X2(x), Y2(v)) for x, v in zip(xs[::5], loss[::5])], ACC, w=wd, op=op))
        body.append(num(X2(1) + 5, float(Y2(loss[-1])) + 2.5, f"{k}", fill=ACC))
    body.append(sans(X2(1) + 5, float(Y2(g(1.0) - ps[2](1.0))) - 8, "degree", fill=ACC))
    desc = ("Left: the entropy term −x log₂ x on [0, 1] (black) and two polynomials under it (blue): degree 2 "
            "touching it at one point, degree 4 at two. Right: the difference between the entropy term and the "
            "polynomials of degree 2, 4 and 8, on a logarithmic scale; it falls to zero at each touching point and "
            "shrinks by orders of magnitude as the degree grows.")
    write("polynomial", K.svg(W, H, body, "A polynomial under the entropy", desc))


# ------------------------------------------------------------------ data
def load():
    fr = json.loads((REPO / "runs/al-copies/frontier.json").read_text())
    po = json.loads((REPO / "runs/al-noise/portfolio.json").read_text())
    uc = json.loads((REPO / "runs/al-fast/coder20_u_curve.json").read_text())["result"]
    return fr, po, uc


# nodes/al-lower.md (accepted): "Nine matched draws" (d = 20, degree eight, 14 copies) and the
# rotated fixtures replayed from finite preparations.
LOWER_D20 = {2: (3.57936, 3.59419), 3: (3.54969, 3.56902), 4: (3.51936, 3.54228)}
ISOTROPIC = (2.74862160, 2.74862162)
WERNER = (0.46899559, 0.46899560)
# nodes/al-race.md (not yet reviewed): the bound-entangled input at d = 20, a direct sum of blocks.
TILES = (0.2068, 0.2138)


def fig_board(fr, po):
    noise = {(r["rank"], r["channel"], r["noise"]): (r["L"], r["U"]) for r in po["noise"]}
    therm = {r["target"]: (r["L"], r["U"]) for r in po["thermal"] if isinstance(r["target"], float)}
    A, R = True, False                                  # from an accepted node / still under review
    groups = [
        ("symmetric and structured", [
            ("isotropic, locally rotated", ISOTROPIC, A),
            ("Werner, locally rotated", WERNER, A),
            ("bound entangled, in blocks", TILES, R)]),
        ("random, of low rank", [(f"rank {r}", LOWER_D20[r], A) for r in (2, 3, 4)]
         + [(f"rank {r['rank']}", (r["L"], r["U"]), R) for r in fr]),
        ("one pure state plus noise", [
            ("1 % white", noise[(1, "white", 0.01)], R),
            ("5 % white", noise[(1, "white", 0.05)], R),
            ("20 % white", noise[(1, "white", 0.2)], R),
            ("20 % local depolarising", noise[(1, "local", 0.2)], R)]),
        ("two pure states plus white noise", [
            ("1 %", noise[(2, "white", 0.01)], R),
            ("5 %", noise[(2, "white", 0.05)], R),
            ("20 %", noise[(2, "white", 0.2)], R)]),
        ("thermal, by ground-state weight", [
            ("0.99", therm[0.99], R), ("0.90", therm[0.9], R), ("0.50", therm[0.5], R), ("0.10", therm[0.1], R)]),
        ("generic, of full rank", [("one draw, rank 400", (po["generic"]["L"], po["generic"]["U"]), R)]),
    ]
    xl, xa, xb = 8.0, 124.0, 268.0                       # labels; the axis from 0 to log₂ 20
    top = math.log2(20)
    X = lambda v: xa + (xb - xa) * v / top
    rh, gh, y = 10.6, 14.0, 24.0
    body, rows = [], []
    counts = {"gold": 0, "silver": 0, "wide": 0}
    for gname, items in groups:
        y += gh
        body.append(sans(xl, y, gname, size=T, fill=INK, weight=600))
        y += 1.5
        for lab, (Lo, Up), acc in items:
            y += rh
            gr = grade(Lo, Up)
            counts[gr] += 1
            rows.append((lab, Lo, Up, gr))
            body.append(sans(xl + 7, y, lab, fill=INK2))
            body.append(K.line([(xa, y - 2.5), (xb, y - 2.5)], RULE2, w=K.HAIR))
            x0, x1 = X(Lo), max(X(Up), X(Lo) + 1.4)
            col = {"gold": GOLD, "silver": INK3, "wide": RULE}[gr]
            body.append(f'<rect x="{K.f2(x0)}" y="{K.f2(y - 5.6)}" width="{K.f2(x1 - x0)}" height="6.2" fill="{col}"'
                        + (f' stroke="{INK3}" stroke-width="0.5"' if gr == "wide" else "") + "/>")
            w = Up - Lo
            # the two rotated fixtures: stored widths below 6e-9 (nodes/al-lower.md); their endpoints
            # above are the node's outward display
            if w < 1e-4:
                body.append(K.text(xb + 40, y, [("< 10", "up"), ("−8", "sup")], size=T, fill=INK, anchor="end"))
            else:
                body.append(num(xb + 40, y, f"{up(w, 3):.3f}", anchor="end", fill=INK))
            body.append(mark(xb + 51, y - 2.5, gr))
            if not acc:
                body.append(num(xb + 58, y, "†", fill=INK3))
    ybase = y + 9
    body.append(K.line([(xa, ybase), (xb, ybase)], INK3, w=K.AXIS))
    for v in (0, 1, 2, 3, 4):
        body.append(K.line([(X(v), ybase), (X(v), ybase + 2.5)], INK3, w=K.AXIS))
        body.append(num(X(v), ybase + 11, f"{v}", anchor="middle"))
        body.insert(0, K.line([(X(v), 34), (X(v), ybase)], RULE2, w=K.HAIR))
    body.append(K.line([(X(top), 34), (X(top), ybase)], RULE, w=K.HAIR, dash="0.8 2"))
    body.append(K.text(X(top), 29, [("log", "up"), ("2", "sub"), (" 20", "up")], size=T, anchor="middle"))
    body.append(sans((xa + xb) / 2, ybase + 22, "entanglement of formation (bits)", anchor="middle"))
    body.append(sans(xb + 40, 29, "width", anchor="end"))
    # key
    kx, ky = xl, 12.0
    for g_, lab, adv in (("gold", "gold: width ≤ 0.05 bit or 2 %", 106), ("silver", "silver: ≤ 0.2 bit or 10 %", 86), ("wide", "wide", 38)):
        body.append(mark(kx + 3, ky - 2.5, g_))
        body.append(sans(kx + 9, ky, lab))
        kx += adv
    body.append(num(kx, ky, "†", fill=INK3))
    body.append(sans(kx + 6, ky, "under review"))
    H = ybase + 30
    desc = ("Twenty-five intervals at local dimension 20, one row each, on an axis from 0 to log₂ 20 = 4.32 bits, with "
            "the width printed and a grade mark. " + "; ".join(f"{lab}: [{down(a):.4f}, {up(b):.4f}], {gr}"
                                                              for lab, a, b, gr in rows) + ".")
    write("board", K.svg(W, H, body, "Certified intervals at local dimension 20", desc))
    return counts, rows


def logaxis(v, lo, hi, a, b):
    return a + (b - a) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))


def fig_frontier(fr, po):
    pw, ph, ytop = 138.0, 104.0, 24.0
    xa, xb = 30.0, 30.0 + 138 + 46
    H = ytop + ph + 30
    ylo, yhi = 0.1, 100.0
    Y = lambda pct: logaxis(pct, yhi, ylo, ytop, ytop + ph)
    body = []

    def frame(x0, title, xt, xlab, labels=True):
        body.append(sans(x0, 12, title, size=L_, fill=INK, weight=600))
        body.append(K.line([(x0, Y(ylo)), (x0 + pw, Y(ylo))], INK3, w=K.AXIS))
        body.append(K.line([(x0, Y(ylo)), (x0, Y(yhi))], INK3, w=K.AXIS))
        for v in (0.1, 1, 10, 100):
            body.append(K.line([(x0 - 2.5, Y(v)), (x0, Y(v))], INK3, w=K.AXIS))
            body.append(num(x0 - 4.5, Y(v) + 2.5, f"{v:g} %", anchor="end"))
        for v, lab, col in ((2, "gold", GOLD), (10, "silver", INK3)):
            body.append(K.line([(x0, Y(v)), (x0 + pw, Y(v))], col, w=0.7, dash="2.5 2"))
            if labels:
                body.append(sans(x0 + pw - 1, Y(v) - 3, f"{lab}: {v} %", anchor="end", fill=col))
        for v, px in xt:
            body.append(K.line([(px, Y(ylo)), (px, Y(ylo) + 2.5)], INK3, w=K.AXIS))
            body.append(num(px, Y(ylo) + 11, v, anchor="middle"))
        body.append(sans(x0 + pw / 2, Y(ylo) + 23, xlab, anchor="middle"))

    # left: width against rank
    XR = lambda r: logaxis(r, 1.6, 80, xa, xa + pw)
    frame(xa, "width, as a share of the upper end", [(str(r), XR(r)) for r in (2, 4, 8, 16, 32, 64)], "rank of a random state")
    pts = [(r, 100 * (b - a) / b, True) for r, (a, b) in LOWER_D20.items()] + \
          [(r["rank"], 100 * (r["U"] - r["L"]) / r["U"], False) for r in fr]
    body.append(K.line([(XR(r), Y(p)) for r, p, _ in pts], ACC, w=1.0, op=0.55))
    for r, p, acc in pts:
        body.append(K.circle(XR(r), Y(p), 2.3, fill=ACC) if acc else K.circle(XR(r), Y(p), 2.1, fill=K.C["paper"], stroke=ACC, w=1.0))
    # right: width against noise, one line per number of pure states in the signal
    XN = lambda t: logaxis(t, 0.007, 0.3, xb, xb + pw)
    frame(xb, "the same, for pure states plus white noise", [(f"{int(100 * t)} %", XN(t)) for t in (0.01, 0.05, 0.2)], "share of noise", labels=False)
    for k in (1, 2, 3, 4, 8):
        rows = sorted((r["noise"], 100 * (r["U"] - r["L"]) / r["U"]) for r in po["noise"] if r["rank"] == k and r["channel"] == "white")
        body.append(K.line([(XN(t), Y(p)) for t, p in rows], ACC, w=1.0, op=0.55))
        for t, p in rows:
            body.append(K.circle(XN(t), Y(p), 2.1, fill=K.C["paper"], stroke=ACC, w=1.0))
        t, p = rows[0]
        body.append(num(XN(t) - 5, Y(p) + 2.5, f"{k}", anchor="end", fill=ACC))
    body.append(sans(xb + 3, Y(60) + 2, "pure states in the signal:", fill=ACC))
    desc = ("Two panels at local dimension 20; the vertical axis is the width of the interval as a percentage of "
            "its upper end, logarithmic, with the gold line at 2 % and the silver line at 10 %. Left: random states "
            "of rank 2 to 64; the width passes gold between ranks 8 and 12 and silver between 16 and 32. Right: "
            "1, 2, 3, 4 and 8 pure states with 1, 5 and 20 % white noise; only one pure state stays gold to 20 %.")
    write("frontier", K.svg(W, H, body, "How far the intervals reach", desc))


def fig_open(po, uc):
    pw, ph, ytop, x0 = W - 30.0 - 96.0, 112.0, 14.0, 30.0
    H = ytop + ph + 30
    X = lambda m: logaxis(m, 300, 17000, x0, x0 + pw)
    Y = lambda v: ytop + ph * (1.2 - v) / 1.2
    cap = 0.2166                                         # nodes/al-lower.md, Statement 3: the family's ceiling on this draw
    Lo, Up = po["generic"]["L"], po["generic"]["U"]
    body = []
    body.append(f'<rect x="{K.f2(x0)}" y="{K.f2(Y(cap))}" width="{K.f2(pw)}" height="{K.f2(Y(Lo) - Y(cap))}" fill="{K.TOK["--c-paper-2"]}"/>')
    body.append(K.line([(x0, Y(0)), (x0 + pw, Y(0))], INK3, w=K.AXIS))
    body.append(K.line([(x0, Y(0)), (x0, Y(1.2))], INK3, w=K.AXIS))
    for v in (0, 0.5, 1):
        body.append(K.line([(x0 - 2.5, Y(v)), (x0, Y(v))], INK3, w=K.AXIS))
        body.append(num(x0 - 4.5, Y(v) + 2.5, f"{v:g}", anchor="end"))
    for m in (400, 800, 1600, 3200, 6400, 12800):
        body.append(K.line([(X(m), Y(0)), (X(m), Y(0) + 2.5)], INK3, w=K.AXIS))
        body.append(num(X(m), Y(0) + 11, f"{m:,}".replace(",", " "), anchor="middle"))
    body.append(sans(x0 + pw / 2, Y(0) + 23, "pure states in the preparation", anchor="middle"))
    body.append(sans(x0 - 22, ytop - 4, "bits"))
    curve = [(s["m"], s["U"]) for s in uc["m_curve"]]
    body.append(K.line([(X(m), Y(u)) for m, u in curve], INK, w=K.DATA))
    for m, u in curve:
        body.append(K.atom(X(m), Y(u), r=2.1))
    body.append(K.circle(X(9600), Y(Up), 2.6, fill=K.C["paper"], stroke=INK, w=1.0))
    body.append(K.line([(x0, Y(cap)), (x0 + pw, Y(cap))], BLUE, w=0.7, dash="2.5 2"))
    body.append(K.line([(x0, Y(Lo)), (x0 + pw, Y(Lo))], BLUE, w=1.2))
    xr = x0 + pw + 6
    body.append(sans(X(560), Y(1.02), "upper end: the cost of the best preparation found", fill=INK))
    body.append(K.text(xr, Y(Up) + 2.5, [("U", "math"), (f" = {up(Up, 5):.5f}", "up")], size=T, fill=INK, weight=600))
    body.append(sans(xr, Y(Up) + 11.5, "9 600 pure states", fill=INK2))
    body.append(K.text(xr, Y(cap) + 2.5, [(f"{cap:.3f}", "up")], size=T, fill=BLUE))
    body.append(sans(xr + 22, Y(cap) + 2.5, "ceiling of this", fill=BLUE))
    body.append(sans(xr + 22, Y(cap) + 11, "family of fields", fill=BLUE))
    body.append(K.text(xr, Y(Lo) + 2.5, [("L", "math"), (f" = {down(Lo, 5):.5f}", "up")], size=T, fill=BLUE, weight=600))
    xm = X(2300)
    body.append(K.line([(xm, Y(Up) + 4), (xm, Y(cap) - 3)], ACC, w=1.6))
    body.append(sans(xm + 5, (Y(Up) + Y(cap)) / 2 + 2.5, "open: no field we know reaches here", fill=ACC))
    desc = ("The generic full-rank state at local dimension 20. Black: the cost of the best preparation found falls "
            "from 1.10 bits with 400 pure states to 0.557 with 12 800 and levels off; the ring is a preparation of "
            f"9 600 pure states at {Up:.4f}. Blue: the proved lower end {Lo:.4f}, and dashed the ceiling 0.217 that no "
            "field of the present family can pass on this state. The stretch between 0.217 and 0.552 is open.")
    write("open-gap", K.svg(W, H, body, "The open problem: a generic state of full rank", desc))


def main():
    fr, po, uc = load()
    cert = fig_certificate()
    fig_polynomial()
    counts, rows = fig_board(fr, po)
    fig_frontier(fr, po)
    fig_open(po, uc)
    print("certificate:", {k: (round(a, 4), round(b, 4)) for k, (a, b) in cert.items()})
    print("board:", counts, len(rows), "rows")
    for lab, a, b, gr in rows:
        print(f"  {lab:28s} [{down(a, 5):.5f}, {up(b, 5):.5f}] {b - a:.2e} {gr}")


if __name__ == "__main__":
    main()
