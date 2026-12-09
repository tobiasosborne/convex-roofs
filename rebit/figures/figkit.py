"""figkit: the small drawing kit shared by the rebit figures (rebit/figures/make_*.py).

Question: how do the rebit figures write clean SVG in the house style, with every colour a
palette token and every word live text in a house face?

Command: imported by the make_*.py scripts (no script of its own).

What it does
- Colours: only the light values of the palette (print/styles/tokens.css, --c-* and --cat-*).
  The renderer (print/render/render.mjs, inlineSvg) turns each into its custom property, so the
  figure follows dark mode; `preview.mjs` renders the light and dark PNGs the same way.
- Sizes are in points at print size: the root has width="<W>pt" and viewBox="0 0 W H".
- Text stays text: League Spartan for labels, TeX Gyre Schola (italic) for mathematics.
- `Roof3D`: the lower convex hull of the curve (cos θ, sin θ, f(θ)) by Qhull (as src/rebit/hull.py
  does), an orthographic camera, painter's order for the faces and a ray test for hidden lines.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "design" / "figures"))

import rebit  # noqa: E402
import roofsfig as rf  # noqa: E402

T = rf.use()
PT = 72.0  # SVG user units are points (1 in = 72 pt)
W_WORKING = rf.width("working") * PT          # the A4 working measure, in points

# palette: light values (the renderer maps them to custom properties)
C = {k: rf.c(k) for k in ("paper", "ink", "ink_2", "ink_3", "rule", "accent")}
TOK = {}
for line in (REPO / "print/styles/tokens.css").read_text().split("@media")[0].splitlines():
    line = line.strip()
    if line.startswith("--c-") or line.startswith("--cat-"):
        k, v = line.rstrip(";").split(":")
        TOK[k.strip()] = v.strip()
C["rule_2"] = TOK["--c-rule-2"]
C["tint"] = TOK["--c-accent-tint"]
C["blue"] = TOK["--cat-1"]

LABEL_PT = T["figure"]["label_pt"]   # 7.5
TICK_PT = T["figure"]["tick_pt"]     # 7.0
HAIR = 0.35                          # hairline, pt
AXIS = T["figure"]["axis_lw"]        # 0.6
DATA = T["figure"]["data_lw"]        # 1.4

PICT = REPO / "runs/rebit/core/pictures"


def picture(key: str) -> dict:
    """The data of one cost from runs/rebit/core/pictures/<key>.json."""
    return json.loads((PICT / f"{key}.json").read_text())


# ------------------------------------------------------------------ SVG writing
def f2(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pts(P) -> str:
    return " ".join(f"{f2(x)},{f2(y)}" for x, y in P)


def path_d(P, close=False) -> str:
    P = list(P)
    d = "M" + f"{f2(P[0][0])},{f2(P[0][1])}" + "".join(f"L{f2(x)},{f2(y)}" for x, y in P[1:])
    return d + ("Z" if close else "")


def line(P, stroke, w=HAIR, close=False, dash=None, extra="", fill="none", op=None):
    a = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' stroke-opacity="{f2(op)}"' if op is not None else ""
    return (f'<path d="{path_d(P, close)}" fill="{fill}" stroke="{stroke}" stroke-width="{f2(w)}"'
            f' stroke-linecap="round" stroke-linejoin="round"{a}{o}{extra}/>')


def poly(P, fill, op=None, stroke=None, w=HAIR):
    o = f' fill-opacity="{op:.3f}"' if op is not None else ""
    s = f' stroke="{stroke}" stroke-width="{f2(w)}" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{path_d(P, True)}" fill="{fill}"{o}{s}/>'


def circle(x, y, r, fill="none", stroke=None, w=HAIR, op=None):
    s = f' stroke="{stroke}" stroke-width="{f2(w)}"' if stroke else ""
    o = f' fill-opacity="{op:.3f}"' if op is not None else ""
    return f'<circle cx="{f2(x)}" cy="{f2(y)}" r="{f2(r)}" fill="{fill}"{o}{s}/>'


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, parts, size=LABEL_PT, fill=None, anchor="start", weight=None, baseline=None):
    """A label. `parts` is a string (sans) or a list of (string, style) with style one of
    'sans', 'math' (Schola italic), 'up' (Schola upright), 'sup' (Schola upright, raised)."""
    fill = fill or C["ink_2"]
    if isinstance(parts, str):
        parts = [(parts, "sans")]
    spans, back = [], 0.0
    for s, st in parts:
        dy = ""
        if st in ("sup", "sub"):
            shift = -0.38 * size if st == "sup" else 0.22 * size
            dy, back = f' dy="{f2(shift)}"', -shift
        elif back:
            dy, back = f' dy="{f2(back)}"', 0.0
        if st == "sans":
            spans.append(f'<tspan font-family="League Spartan"{dy}>{esc(s)}</tspan>')
        elif st == "math":
            spans.append(f'<tspan font-family="TeX Gyre Schola" font-style="italic"{dy}>{esc(s)}</tspan>')
        elif st == "up":
            spans.append(f'<tspan font-family="TeX Gyre Schola"{dy}>{esc(s)}</tspan>')
        else:
            spans.append(f'<tspan font-family="TeX Gyre Schola" font-size="{f2(size * 0.7)}"{dy}>{esc(s)}</tspan>')
    w = f' font-weight="{weight}"' if weight else ""
    b = f' dominant-baseline="{baseline}"' if baseline else ""
    return (f'<text x="{f2(x)}" y="{f2(y)}" font-size="{f2(size)}" fill="{fill}" '
            f'text-anchor="{anchor}"{w}{b}>{"".join(spans)}</text>')


def svg(Wpt, Hpt, body, title, desc):
    """The root element: width in points, viewBox in points, a title and a description."""
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" "
            f'width="{f2(Wpt)}pt" height="{f2(Hpt)}pt" viewBox="0 0 {f2(Wpt)} {f2(Hpt)}">\n'
            f"<title>{esc(title)}</title>\n<desc>{esc(desc)}</desc>\n"
            + "\n".join(body) + "\n</svg>\n")


def write(name: str, content: str) -> Path:
    out = Path(__file__).resolve().parent / f"{name}.svg"
    out.write_text(content)
    import re
    bad = sorted({h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", content)}
                 - {v.lower() for v in TOK.values()})
    if bad:
        raise SystemExit(f"{name}: colours outside the palette: {bad}")
    print(f"wrote {out.relative_to(REPO)} ({len(content) // 1024} kB)")
    return out


# ------------------------------------------------------------------ the roof in space
class Roof3D:
    """The lower hull of the curve (cos θ, sin θ, f(θ)), seen by an orthographic camera.

    az, el: the camera's direction from the scene, in degrees (el < 0: from below);
    zs: vertical scale (heights are multiplied by zs before projection).
    """

    def __init__(self, key, n=1440, az=-60.0, el=-24.0, zs=0.45):
        from scipy.spatial import ConvexHull
        self.key, self.cost = key, rebit.get_cost(key)
        self.th = 2 * np.pi * np.arange(n) / n
        self.f = self.cost.f(self.th)
        P = np.c_[np.cos(self.th), np.sin(self.th), self.f]
        apex = np.array([[0, 0, self.f.max() + 10]])   # closes the hull above: only lower facets
        hull = ConvexHull(np.r_[P, apex])
        tris, planes = [], []
        for simp, eq in zip(hull.simplices, hull.equations):
            if eq[2] < -1e-12 and n not in simp:
                tris.append(simp)
                planes.append(eq)
        self.P, self.tris, self.planes = P, np.array(tris), np.array(planes)
        self.zs = zs
        a, e = np.radians(az), np.radians(el)
        cam = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
        self.d = -cam                                     # looking direction (into the scene)
        up = np.array([0, 0, 1.0]) - self.d[2] * self.d
        self.u = up / np.linalg.norm(up)
        self.r = np.cross(self.d, self.u)
        self.cam = cam

    def roof(self, xy):
        """R(m) at points of the disc: max over lower facets of their planes (ax+by+cz+d=0)."""
        xy = np.atleast_2d(xy)
        pl = self.planes
        z = -(xy @ pl[:, :2].T + pl[:, 3]) / pl[:, 2]
        return z.max(axis=1)

    def world(self, X):
        X = np.atleast_2d(np.asarray(X, float)).copy()
        X[:, 2] = X[:, 2] * self.zs
        return X

    def proj(self, X):
        """World (x, y, height) → screen (sx, sy, depth); sy grows upward."""
        Y = self.world(X)
        return np.c_[Y @ self.r, Y @ self.u, Y @ self.d]

    def hidden(self, X, tol=2e-4, steps=60, reach=3.0):
        """True where the point is hidden by the roof (the ray toward the camera meets the
        solid above the roof inside the cylinder)."""
        X = np.atleast_2d(np.asarray(X, float))
        out = np.zeros(len(X), bool)
        dir_ = -self.d.copy()
        dir_[2] /= self.zs              # back to unscaled heights
        for s in np.linspace(reach / steps, reach, steps):
            Q = X + s * dir_
            inside = (Q[:, 0] ** 2 + Q[:, 1] ** 2) < 1 - 1e-9
            if inside.any():
                R = np.full(len(X), np.inf)
                R[inside] = self.roof(Q[inside, :2])
                out |= inside & (Q[:, 2] > R + tol)
        return out

    def normal_shade(self, light=(-0.35, 0.55, -0.76)):
        """Lambert term in [0, 1] of each lower facet for a light from below."""
        L = np.array(light, float)
        L /= np.linalg.norm(L)
        nrm = self.planes[:, :3] * np.array([1, 1, 1 / self.zs])   # normals in scaled space
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        return np.clip(nrm @ L, 0, 1)


def split_runs(mask):
    """Index runs of equal value in a boolean mask: [(value, start, stop)]."""
    runs, s = [], 0
    for i in range(1, len(mask) + 1):
        if i == len(mask) or mask[i] != mask[s]:
            runs.append((bool(mask[s]), s, i))
            s = i
    return runs


# ------------------------------------------------------------------ shared pieces (critique r1)
def even_chords(chords, gap):
    """A subset of the chords [(θ, θ')] spaced evenly: a chord is kept when one of its ends is at
    least `gap` (radians along the circle) from the matching end of the last kept chord. Chords
    are taken in the order of their first end, so each kept chord can be followed rim to rim."""
    def d(a, b):
        return abs((a - b + np.pi) % (2 * np.pi) - np.pi)
    norm = sorted(((a % (2 * np.pi), b % (2 * np.pi)) for a, b in chords))
    kept = []
    for a, b in norm:
        if not kept or max(d(a, kept[-1][0]), d(b, kept[-1][1])) >= gap:
            kept.append((a, b))
    if len(kept) > 2 and max(d(kept[0][0], kept[-1][0]), d(kept[0][1], kept[-1][1])) < gap:
        kept.pop()                                   # the wrap-around neighbour is too close
    return kept


def compass(cx, cy, r, size=TICK_PT, axes=True, theta_arrow=True, labels=True):
    """The frame of a disc of states m = z + ix: the z axis to the right, the x axis up (hairlines
    in `rule`), a tick at θ = 0 on the circle and a short arrow along the circle for increasing θ."""
    out = []
    ink3 = C["ink_3"]
    if axes:
        out.append(line([(cx - r, cy), (cx + r, cy)], C["rule"], w=HAIR))
        out.append(line([(cx, cy + r), (cx, cy - r)], C["rule"], w=HAIR))
    out.append(line([(cx + r - 2.2, cy), (cx + r + 2.2, cy)], ink3, w=AXIS))
    if theta_arrow:
        a = np.linspace(0.10, 0.42, 24)
        ra = r + 5.0
        P = [(cx + ra * np.cos(t), cy - ra * np.sin(t)) for t in a]
        out.append(line(P, ink3, w=AXIS))
        t = a[-1]
        tip = np.array(P[-1])
        tang = np.array([-np.sin(t), -np.cos(t)])         # direction of increasing θ on screen
        nrm = np.array([np.cos(t), -np.sin(t)])
        h1 = tip - 2.6 * tang + 1.3 * nrm
        h2 = tip - 2.6 * tang - 1.3 * nrm
        out.append(line([tuple(h1), tuple(tip), tuple(h2)], ink3, w=AXIS))
    if labels:
        out.append(text(cx + r + 4.5, cy + 2.4, [("θ", "math"), (" = 0", "up")], size=size, fill=C["ink_2"]))
        if axes:
            out.append(text(cx + r - 1, cy - 2.6, [("z", "math")], size=size, fill=C["ink_3"], anchor="end"))
            out.append(text(cx + 2.4, cy - r + 7.5, [("x", "math")], size=size, fill=C["ink_3"]))
        if theta_arrow:
            t = 0.5
            out.append(text(cx + (r + 9) * np.cos(t), cy - (r + 9) * np.sin(t) + 1, [("θ", "math")],
                            size=size, fill=C["ink_3"]))
    return out


def atom(x, y, r=2.0):
    """A pure state of an ensemble: a small solid ink dot (all atoms the same size)."""
    return circle(x, y, r, fill=C["ink"])


def state(x, y, r=2.3):
    """The mixed state m: an open ring."""
    return circle(x, y, r, fill=C["paper"], stroke=C["ink"], w=0.9)


def wfmt(ps, nd=3):
    """Weights as strings with nd decimals that add up to exactly 1 (largest remainder)."""
    ps = np.asarray(ps, float)
    u = 10 ** nd
    base = np.floor(ps * u).astype(int)
    rem = int(round(u - base.sum()))
    for i in np.argsort(-(ps * u - base))[:rem]:
        base[i] += 1
    return [f"{b / u:.{nd}f}" for b in base]
