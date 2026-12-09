"""export_data: every shape and every numeral of the film "The roof on a circle", as one JSON file.

Question: what does each scene of rebit/film/SCRIPT.md draw, computed from src/rebit and runs/rebit
(never sketched), so that the film page (rebit/film/film.html) only has to place it in time?

Command (repo root; a light job, under a minute):
    bin/light -- .venv/bin/python rebit/film/export_data.py
Reads:  runs/rebit/core/pictures/{c3,q4,ent}.json (tilings, states, ensembles, witnesses),
        runs/rebit/rb-bosons/{exact,levels}.json (Toeplitz and checkerboard matrices, levels),
        src/rebit (the costs, rebit.solve along the slide of scene 3 and scene 6, closed.F),
        rebit/figures/figkit.py and make_roof_hull.py (the camera and hidden-line test of the
        static figure roof-hull, so that film frame and print figure are one object),
        rebit/figures/make_ensembles.py (the two- and three-atom ensembles of figure ensembles).
Writes: rebit/film/data/film.json. Deterministic (no random numbers). Every claim the film makes
        with a number is asserted here (means, weights, positivity, constancy along a chord).
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "rebit" / "figures"))
sys.path.insert(0, str(REPO / "src"))

import figkit as K  # noqa: E402
import make_ensembles as ME  # noqa: E402
import make_roof_hull as MH  # noqa: E402
import rebit  # noqa: E402
from rebit.closed import F as F_ent  # noqa: E402

RUNS = REPO / "runs" / "rebit"
OUT = REPO / "rebit" / "film" / "data" / "film.json"
TWO_PI = 2 * np.pi


def pic(key):
    return json.loads((RUNS / "core" / "pictures" / f"{key}.json").read_text())


def r6(x):
    return np.round(np.asarray(x, float), 6).tolist()


def runs_of(mask):
    """A boolean mask as alternating run lengths, starting with a run of False."""
    out, cur, n = [], False, 0
    for v in mask:
        if bool(v) == cur:
            n += 1
        else:
            out.append(n)
            cur, n = bool(v), 1
    out.append(n)
    return out


def scene1(m):
    """Two atoms, three atoms, the Poisson spread: all with mean m (figure `ensembles`)."""
    b, (pa, pb) = ME.chord_through(m, ME.THETA_2)
    E2 = (np.array([ME.THETA_2, b]), np.array([pa, pb]))
    th3 = np.array(ME.THETA_3)
    E3 = (th3, ME.three_weights(m, th3))
    for th, p in (E2, E3):
        assert (p > 0).all() and abs(p.sum() - 1) < 1e-12 and abs((p * np.exp(1j * th)).sum() - m) < 1e-12
    n = 240
    thc = TWO_PI * (np.arange(n) + 0.5) / n
    dens = (1 - abs(m) ** 2) / (2 * np.pi * abs(np.exp(1j * thc) - m) ** 2)
    assert abs(dens.sum() * TWO_PI / n - 1) < 1e-9 and abs((dens * np.exp(1j * thc)).sum() * TWO_PI / n - m) < 1e-9
    return {
        "two": {"theta": r6(E2[0]), "w": r6(E2[1]), "label": K.wfmt(E2[1])},
        "three": {"theta": r6(E3[0]), "w": r6(E3[1]), "label": K.wfmt(E3[1])},
        "spread": {"theta": r6(thc), "density": r6(dens),
                   "about": "Poisson density (1-|m|^2)/(2π|e^{iθ}-m|^2): mean exactly m"},
    }


def scene2(m):
    """The c3 curve, its lower hull seen from below with the camera of figure roof-hull."""
    KEY = "c3"
    R = K.Roof3D(KEY, n=720, az=-45.0, el=-20.0, zs=0.62)
    f = lambda t: R.cost.f(np.atleast_1d(np.asarray(t, float)))  # noqa: E731
    th = np.linspace(0, TWO_PI, 721)
    curve = np.c_[np.cos(th), np.sin(th), f(th)]
    # camera: screen = (X·r, X·u) with heights scaled by zs
    cam = {"r": r6(R.r * [1, 1, R.zs]), "u": r6(R.u * [1, 1, R.zs])}
    # the membrane: lower facets in painter's order, with the figure's three tones
    nrm = R.planes[:, :3] * np.array([1, 1, 1 / R.zs])
    nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    under = (nrm @ R.cam) > 0
    n = len(R.th)

    def adjacent(t):
        d = np.abs(np.subtract.outer(t, t)) % n
        return ((d == 1) | (d == n - 1)).any()
    items = []
    for tri, u in zip(R.tris, under):
        dep = R.proj(R.P[tri])[:, 2].mean()
        flat = not adjacent(tri)
        op = 0.30 if flat else (0.17 if u else 0.07)
        items.append((dep, [int(i) for i in tri], op))
    items.sort(key=lambda x: -x[0])
    # rulings: the figure's evenly spaced exact chords, visible pieces only (invariant under a
    # vertical translation of the whole membrane, since they lie on it)
    P = pic(KEY)
    chords = K.even_chords([(a, b) for a, b, ok in P["tiling"]["chords"]], MH.GAP)
    rul = []
    for c0, c1 in chords:
        u = np.linspace(0, 1, 40)[:, None]
        p0 = np.array([np.cos(c0), np.sin(c0), f(c0)[0]])
        p1 = np.array([np.cos(c1), np.sin(c1), f(c1)[0]])
        X = p0 + u * (p1 - p0)
        hid = MH.hidden_mask(R, X)
        for v, i0, i1 in K.split_runs(hid):
            if not v and i1 - i0 > 1:
                rul.append(r6(X[i0:i1][[0, -1]]))
    # hidden parts of the curve while the membrane rises (membrane lowered by d = curve raised by d)
    drops = [0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.3, 1.6]
    masks = {}
    for d in drops:
        Xs = curve + np.array([0, 0, d])
        masks[f"{d:.2f}"] = runs_of(MH.hidden_mask(R, Xs))
    face = P["tiling"]["faces"][0]["corners"]
    st = P["states"][0]
    assert complex(*st["m"]) == m and abs(st["roof"] - (-1.0)) < 1e-9
    assert abs(R.roof(np.array([[m.real, m.imag]]))[0] - st["roof"]) < 1e-6
    return {
        "camera": cam, "theta": r6(th), "f": r6(curve[:, 2]),
        "hull_points": r6(R.P), "tris": [t for _, t, _ in items], "tone": [o for _, _, o in items],
        "rulings": rul, "face": r6(face), "face_height": -1.0,
        "hidden_runs": masks, "drops": drops,
        "roof_at_m": st["roof"], "roof_label": f"{st['roof']:.0f}".replace("-", "−"),
    }


def scene3():
    """From above: the c3 tiling, and the state sliding along x = 0.2 from z = 0.35 to 0.7."""
    P = pic("c3")
    chords = K.even_chords([(a, b) for a, b, ok in P["tiling"]["chords"]], 2 * np.pi / 44)
    zs = np.linspace(0.35, 0.70, 141)
    path = []
    for z in zs:
        s = rebit.solve("c3", complex(z, 0.2), methods=["sdp", "lp"])
        assert s["err_est"] < 1e-7, (z, s["err_est"])
        order = np.argsort(s["angles"])
        path.append({"z": round(float(z), 6), "theta": r6(np.asarray(s["angles"])[order]),
                     "w": r6(np.asarray(s["weights"])[order]), "label": K.wfmt(np.asarray(s["weights"])[order]),
                     "roof": round(float(s["value"]), 6)})
    counts = [len(p["w"]) for p in path]
    first2 = next(p["z"] for p in path if len(p["w"]) == 2)
    return {"chords": [r6(c) for c in chords], "face": r6(P["tiling"]["faces"][0]["corners"]),
            "x": 0.2, "path": path, "atom_counts": counts, "first_two_atom_z": first2}


def scene4_5(m):
    """The quartic: the flat triangle round m, the witness plane, the gap |q|², the moments c_ℓ."""
    P = pic("q4")
    st = P["states"][0]
    assert complex(*st["m"]) == m
    th = np.array(P["curve"]["theta"])
    f = np.array(P["curve"]["f"])
    a, b, e = st["witness"]["a"], complex(*st["witness"]["b"]), st["witness"]["e"]
    y = a + b.real * np.cos(th) + b.imag * np.sin(th)
    t = np.array(st["t_on_circle"])
    assert np.abs(f - y - e - t).max() < 1e-9 and t.min() > -1e-9
    atoms = np.array(st["atoms"])
    ang, w = atoms[:, 0], atoms[:, 1]
    assert abs(w.sum() - 1) < 1e-12 and abs((w * np.exp(1j * ang)).sum() - m) < 1e-10
    # the face containing m
    faces = P["tiling"]["faces"]
    face = min(faces, key=lambda fc: np.abs(np.subtract.outer(np.array(fc["corners"]) % TWO_PI, ang % TWO_PI)).min(axis=0).max())
    # moments of the optimal measure, the Toeplitz matrix, the cost as Σ f̂ c
    fh = np.array([complex(*z) for z in P["cost"]["fourier"]])
    c = np.array([(w * np.exp(1j * l * ang)).sum() for l in range(5)])
    assert abs(c[1] - m) < 1e-10
    T = np.array([[c[l - j] if l >= j else np.conj(c[j - l]) for l in range(5)] for j in range(5)])
    ev = np.linalg.eigvalsh(T)
    assert ev.min() > -1e-10
    cost = (fh[0] + 2 * np.real((fh[1:] * c[1:]).sum())).real
    assert abs(cost - st["roof"]) < 1e-9
    rank = int((ev > 1e-8).sum())

    def cfmt(z):
        re, im = round(z.real, 2) + 0.0, round(z.imag, 2) + 0.0
        if abs(im) < 0.005:
            return f"{re:.2f}".replace("-", "−")
        s = "−" if im < 0 else "+"
        return f"{re:.2f}".replace("-", "−") + f" {s} {abs(im):.2f}i"
    return {
        "theta": r6(th), "f": r6(f), "plane": r6(y + e), "gap": r6(t),
        "atoms": {"theta": r6(ang), "w": r6(w), "label": K.wfmt(w)},
        "face": r6(face["corners"]), "roof": round(st["roof"], 6),
        "moments": [cfmt(z) for z in c], "toeplitz_eigen_min": float(ev.min()), "toeplitz_rank": rank,
        "about": "plane = y + e with y = a + Re(conj(b) e^{iθ}); gap = f − y − e = |q|²; c_ℓ = Σ p e^{iℓθ}",
    }


def scene6():
    """The entropy cost: level chords, the profile F(|x|), two states on the chord x = 0.6 sliding inward."""
    P = pic("ent")
    chords = K.even_chords([(a, b) for a, b, ok in P["tiling"]["chords"]], 2 * np.pi / 40)
    xs = np.linspace(-1, 1, 201)
    Fx = F_ent(np.abs(xs))
    pick = [s for s in P["states"] if abs(s["m"][0]) < 1e-12 and abs(s["m"][1] - 0.6) < 1e-12][0]
    X = 0.6                                   # the heavy chord, the bar, and the two rings: one height
    zA, zB, zA1, zB1 = -0.65, 0.7, -0.3, 0.25  # the two rings, start and end of their slide (|z| < 0.8)
    assert max(abs(zA), abs(zB)) ** 2 + X ** 2 < 1
    checks = []
    for z in np.r_[np.linspace(zA, zA1, 4), np.linspace(zB, zB1, 4)]:
        v = rebit.roof("ent", complex(z, X))
        checks.append(round(float(v), 9))
        assert abs(v - F_ent(X)) < 1e-7, (z, v)
    assert abs(pick["roof"] - F_ent(X)) < 1e-7
    return {"chords": [r6(c) for c in chords], "x": r6(xs), "F": r6(Fx),
            "pair_x": X, "pair_z": [zA, zB], "pair_z_end": [zA1, zB1], "pair_roof": round(float(F_ent(X)), 3),
            "roof_along_slide": checks, "pick": {"x": X, "theta": r6(np.arcsin(X)), "F": round(pick["roof"], 3)}}


def frac(s):
    v = Fraction(s)
    if v.denominator == 1:
        return str(v.numerator).replace("-", "−")
    return f"{'−' if v < 0 else ''}{abs(v.numerator)}/{v.denominator}"


def scene7():
    """Bosons: the checkerboard G_N at m = 0 against the Toeplitz matrix of the roof; the levels."""
    E = json.loads((RUNS / "rb-bosons" / "exact.json").read_text())
    L = json.loads((RUNS / "rb-bosons" / "levels.json").read_text())
    mats = {}
    for N in ("2", "3", "4"):
        Mx = E["matrices"][N]
        cb = [[frac(x) for x in row] for row in Mx["checkerboard"]]
        rm = Mx["roof_moments"]
        n = int(N)
        top = [[str(rm[abs(l - j)]).replace("-", "−") for l in range(n + 1)] for j in range(n + 1)]
        # the checkerboard has trace 2^N in the weighted sense Σ C(N,j) G_jj = 2^N
        from math import comb
        assert sum(comb(n, j) * Fraction(Mx["checkerboard"][j][j]) for j in range(n + 1)) == 2 ** n
        mats[N] = {"checkerboard": cb, "toeplitz_roof": top, "energy": frac(Mx["energy"]),
                   "energy_value": float(Fraction(Mx["energy"]))}
    rows = sorted((r for r in L["levels"] if r["cost"] == "sq" and r["r"] == 0.0), key=lambda r: r["N"])
    steps = [{"N": r["N"], "level": round(r["level"], 9), "low": r["low"], "high": r["high"]} for r in rows]
    for s in steps:   # the levels at the centre are −1/(N−1) for even N and −1/N for odd N
        n = s["N"]
        ex = -1 / (n - 1) if n % 2 == 0 else -1 / n
        assert s["low"] - 1e-9 <= ex <= s["high"] + 1e-9, s
        s["exact"] = f"−1/{n - 1 if n % 2 == 0 else n}" if n > 2 else "−1"
    assert all(r["roof"] == 0.0 for r in rows)
    # every N from 2 to 48 by the formula of rb-bosons Statement 4, checked against every solved level
    solved = {s["N"]: s for s in steps}
    stairs = []
    for n in range(2, 49):
        q = n - 1 if n % 2 == 0 else n
        lev = Fraction(-1, q)
        if n in solved:
            assert solved[n]["low"] - 1e-9 <= float(lev) <= solved[n]["high"] + 1e-9
        stairs.append({"N": n, "level": float(lev), "exact": "−1" if q == 1 else f"−1/{q}", "solved": n in solved})
    assert all(a["level"] < b["level"] or a["level"] == b["level"] for a, b in zip(stairs, stairs[1:]))
    assert all(s["level"] < 0 for s in stairs)
    from math import comb
    w4 = [comb(4, j) for j in range(5)]
    for key in ("checkerboard", "toeplitz_roof"):
        M4 = mats["4"][key]
        tr = sum(w * Fraction(M4[j][j].replace("−", "-")) for j, w in enumerate(w4))
        assert tr == 16, (key, tr)
    return {"matrices": mats, "steps": steps, "stairs": stairs, "weights4": [str(w) for w in w4], "weighted_trace4": 16,
            "roof": 0.0, "operator": "Z ⊗ Z on pairs, cost cos²θ, m = 0",
            "about": "checkerboard: G_N of rb-bosons Statement 4 (Γ = 2^-N D G D in occupations); "
                     "toeplitz_roof: the matrix of the optimal mixture, constant along diagonals"}


def main():
    m = complex(0.35, 0.2)
    out = {
        "about": {
            "question": "every shape and numeral of the film The roof on a circle",
            "command": "bin/light -- .venv/bin/python rebit/film/export_data.py",
            "conventions": "explore/rebit/rebit.md §1: m = z + ix; P(θ) at m = e^{iθ}; θ = 0 east, z right, x up",
        },
        "m": [m.real, m.imag],
        "s1": scene1(m), "s2": scene2(m), "s3": scene3(), "s45": scene4_5(m),
        "s6": scene6(), "s7": scene7(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    s3 = out["s3"]
    print(f"wrote {OUT.relative_to(REPO)} ({OUT.stat().st_size // 1024} kB); scene 3: three atoms until "
          f"z < {s3['first_two_atom_z']}, counts {sorted(set(s3['atom_counts']))}")


if __name__ == "__main__":
    main()
