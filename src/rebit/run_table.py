"""The rebit roof table of the first showing (waves/wave-04-tasks/_numerics-spec.md).

Question: R_f(m) for the five costs (sq, c3, c4, q4, ent) at the 577 points m = r e^{2πij/48}
(r ∈ {0, 0.1, …, 0.9, 0.95, 0.99, 1}), by three methods (SDP for polynomial costs, LP on a refined
grid, lower hull of the sampled curve), the best value, an honest error bracket, an optimal
ensemble; plus the checks of FINDINGS.md (closed formulas, two-atom ensembles, non-uniqueness).

Command (from the repo root):
    bin/light -- .venv/bin/python src/rebit/run_table.py
Writes runs/rebit/core/{roof.csv, methods.csv, checks.json, README.md}.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
import rebit                       # noqa: E402
from rebit import closed, twoatom  # noqa: E402

OUT = ROOT / "runs" / "rebit" / "core"
RADII = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 1]


def points():
    for r in RADII:
        for j in (range(1) if r == 0 else range(48)):
            m = r * np.exp(2j * np.pi * j / 48)
            if r == 1:
                m = complex(np.cos(2 * np.pi * j / 48), np.sin(2 * np.pi * j / 48))
            yield r, j, complex(m)


def commit():
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                          capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "src/rebit"], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    return head + (" (src/rebit uncommitted)" if dirty else "")


def atoms_str(th, p):
    keep = p >= 1e-9
    th, p = th[keep], p[keep] / p[keep].sum()
    return ";".join(f"{t % (2 * np.pi):.15f}:{w:.15f}" for t, w in zip(th, p))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    rows, mrows = [], []
    worst = {}
    for key in rebit.KEYS:
        for r, j, m in points():
            s = rebit.solve(key, m)
            bm = s["by_method"]
            rows.append(f"{key},{r},{j},{m.real:.17g},{m.imag:.17g},{s['value']:.17g},"
                        f"{s['err_est']:.3e},{atoms_str(s['angles'], s['weights'])}")
            vals = {k: bm[k].upper if k in bm else np.nan for k in ("sdp", "lp", "hull")}
            mrows.append(f"{key},{r},{j},{vals['sdp']:.17g},{vals['lp']:.17g},{vals['hull']:.17g},"
                         f"{s['lower']:.17g},{s['best_method']},{s['lower_method']}")
            w = worst.setdefault(key, {"max_err_est": 0.0, "max_spread": 0.0, "max_spread_at": None,
                                       "methods_missing": 0})
            w["max_err_est"] = max(w["max_err_est"], s["err_est"])
            if s["spread"] > w["max_spread"]:
                w["max_spread"], w["max_spread_at"] = s["spread"], [r, j]
            w["methods_missing"] += sum(not np.isfinite(v) for k, v in vals.items() if k in bm)
        print(key, worst[key], f"{time.time() - t0:.0f}s", flush=True)
    (OUT / "roof.csv").write_text("cost,r,j,re_m,im_m,roof,err_est,atoms\n" + "\n".join(rows) + "\n")
    (OUT / "methods.csv").write_text(
        "cost,r,j,sdp_upper,lp_upper,hull_upper,best_lower,best_method,lower_method\n"
        + "\n".join(mrows) + "\n")
    runtime = time.time() - t0
    checks = run_checks()
    checks["table"] = worst
    checks["commit"] = commit()
    (OUT / "checks.json").write_text(json.dumps(checks, indent=1, default=float))
    write_readme(runtime, worst)
    print(f"done in {runtime:.0f}s")


def run_checks():
    """Closed formulas against the table; the two-atom claim; the non-uniqueness for cos 4θ."""
    out = {}
    import csv
    rows = list(csv.DictReader(open(OUT / "roof.csv")))
    for key, fn in (("sq", lambda m: closed.quadratic("sq", m)), ("ent", closed.entropy)):
        d = [abs(float(rw["roof"]) - fn(complex(float(rw["re_m"]), float(rw["im_m"]))))
             for rw in rows if rw["cost"] == key]
        out[f"closed_{key}_max_abs_diff"] = max(d)
    for key in ("c3", "c4"):
        d, n = [], 0
        for rw in rows:
            if rw["cost"] != key:
                continue
            m = complex(float(rw["re_m"]), float(rw["im_m"]))
            v = closed.flat_face(key, m)
            if v is not None:
                n += 1
                d.append(abs(float(rw["roof"]) - v))
        out[f"closed_{key}_flat_points"] = n
        out[f"closed_{key}_flat_max_abs_diff"] = max(d)
    # atom counts of the reported ensembles, per cost
    cnt = {}
    for rw in rows:
        k = len(rw["atoms"].split(";")) if rw["atoms"] else 0
        cnt.setdefault(rw["cost"], {}).setdefault(str(k), 0)
        cnt[rw["cost"]][str(k)] += 1
    out["atom_counts"] = cnt
    # two atoms against the roof inside the flat faces
    two = {}
    for key, ms in (("c3", [0, 0.35 + 0.2j, 0.1, 0.2j, -0.3]), ("c4", [0, 0.35 + 0.2j, 0.3 + 0.3j])):
        for m in ms:
            v2, t1, t2, p = twoatom.best_two_atoms(key, m)
            two[f"{key} m={m}"] = {"V2": v2, "roof": rebit.roof(key, m), "theta1": t1,
                                   "theta2": t2, "p": p}
    out["two_atoms"] = two
    # cos 4θ at m = 0: the family (p, 1/2-p, p, 1/2-p) on the square
    c4 = rebit.get_cost("c4")
    corners = np.pi / 4 * np.array([1, 3, 5, 7])
    fam = {}
    for p in (0.0, 0.1, 0.25, 0.4, 0.5):
        w = np.array([p, 0.5 - p, p, 0.5 - p])
        fam[str(p)] = {"cost": float(w @ c4.f(corners)),
                       "mean_abs": abs(complex(w @ np.exp(1j * corners)))}
    s = rebit.solve_method("c4", 0, "sdp", polish=False)
    fam["sdp_raw_rank"] = s.info["rank"]
    fam["sdp_raw_eigs"] = s.info["eigs"]
    fam["sdp_raw_atoms"] = list(map(float, s.angles))
    fam["roof_m0"] = rebit.roof("c4", 0)
    out["c4_m0_family"] = fam
    # quadratic: all chords parallel; entropy: all chords vertical (θ + θ' ≡ 0, π mod 2π)
    for key, target in (("sq", 0.0), ("ent", np.pi)):
        T = rebit.tiling(key)
        d = [abs(np.angle(np.exp(1j * (a + b - target)))) for a, b, ok in T["chords"]]
        out[f"tiling_{key}_chord_direction_max_dev"] = max(d)
        out[f"tiling_{key}_faces"] = len(T["faces"])
    return out


def write_readme(runtime, worst):
    lines = [
        "# runs/rebit/core: the rebit roof table, core implementation (Opus)",
        "",
        "Question: R_f(m) for the five costs of `waves/wave-04-tasks/_numerics-spec.md` at its 577",
        "points per cost, three methods, best value with an error bracket.",
        "",
        "Command (repo root): `bin/light -- .venv/bin/python src/rebit/run_table.py`",
        f"Commit: `{commit()}`; run time {runtime:.0f} s (2 threads); written by `src/rebit/run_table.py`.",
        "",
        "## Files",
        "- `roof.csv`: the spec's table (header `cost,r,j,re_m,im_m,roof,err_est,atoms`).",
        "- `methods.csv`: per point the value of each method (an upper bound: the cost of a real",
        "  ensemble whose mean is m to 1e-11), the best lower bound, which method gave each.",
        "- `checks.json`: closed formulas against the table, atom counts, two-atom ensembles,",
        "  the cos 4θ family at m = 0, chord directions (read by FINDINGS.md).",
        "- `pictures/`: data for the figures (from `src/rebit/run_pictures.py`).",
        "",
        "## Methods (code in `src/rebit/`)",
        "- **sdp** (`sdp.py`, polynomial costs only): the Toeplitz programme of size k+1 and its dual",
        "  (cvxpy 1.9.4 + Clarabel, tolerances 1e-10); atoms = roots of a kernel vector of the",
        "  leading singular block of 𝕋_k(c*); weights by least squares from the moments; then",
        "  Newton on the optimality equations (atoms, weights, witness) to machine precision.",
        "- **lp** (`lp.py`): linear programme over atoms on 2000 equally spaced angles (HiGHS dual",
        "  simplex, feasibility tolerances 1e-10), then 6 rounds replacing each support cluster by a",
        "  local grid 10 times finer (final spacing ≈ 3e-9); its dual variables are a witness.",
        "- **hull** (`hull.py`): Qhull of 4800 samples of (cos θ, sin θ, f(θ)); the lower facet whose",
        "  projection contains m; then 5 rounds of the hull of 121 samples around each corner of the",
        "  facets near m, each 20 times finer (final spacing ≈ 4e-10). The facet's plane is a witness.",
        "- At |m| = 1 the value is f(arg m) for lp and hull (m is an extreme point: the only",
        "  ensemble is the atom at arg m); the sdp solves its programme there too.",
        "",
        "## How `roof` and `err_est` are obtained",
        "`roof` = the smallest of the methods' upper bounds; each is Σ p_i f(θ_i) for a real",
        "ensemble whose mean is m to within 1e-11 (checked; otherwise the method is not used).",
        "Lower bound = the largest of a + Re(conj(b) m) + min_θ(f - a - Re(conj(b) e^{iθ})) over the",
        "witnesses (a, b) the methods return (weak duality; the minimum over θ is found on 4096",
        "points then by Brent's method, not in interval arithmetic: numerical, not certified).",
        "`err_est` = roof - lower bound + 1e-14·(1+|roof|) + 10·(1+|roof|)·|mean error|.",
        "At |m| = 1 `err_est` is rounding only.",
        "`atoms`: the ensemble of the best method, reduced to ≤ 3 atoms (Carathéodory). LP and hull",
        "atoms a hair apart (two samples at one contact point) are merged and put back on the",
        "optimality equations by Newton, kept only if the mean is m to 1e-12 and the cost is `roof`",
        "to 1e-12 (`rebit._clean`); otherwise atoms closer than 1e-7 are merged.",
        "The sdp's own ensemble at |m| = 1 is not used (its mean misses m by more than 1e-11 at 4",
        "of the 192 boundary points of the polynomial costs); the value there is f(arg m).",
        "",
        "## Largest values per cost",
        "| cost | max err_est | max spread between methods' upper bounds | at (r, j) |",
        "|---|---|---|---|",
    ]
    for k, w in worst.items():
        lines.append(f"| {k} | {w['max_err_est']:.2e} | {w['max_spread']:.2e} | {w['max_spread_at']} |")
    lines += ["", "The entropy cost is not a polynomial: sdp is not run for it (lp and hull only)."]
    (OUT / "README.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
