"""Width of the certified grid interval against the grid size (node co-grid, run).

Question: how wide is [lower, upper] from grid_bound as the net grows, for r = 2, 3, 4?
Cases (all with exact roofs known):
  q2   qubit, f = Var(X + Z/2), rho with Bloch vector (0.3, -0.2, 0.5); roof F_Q/4 (rf-ratio).
  ef   two qubits, f = entanglement entropy, rho_s = (I + sX)/2 on span{|00>,|11>}, s = 0.6;
       roof F(s) (rf-flat).  Rank 2 inside C^4.
  q3   qutrit, f = Var(diag(1,0,-1)), rho = 0.3 G G^dag/Tr + 0.7 I/3, G complex Gaussian seed 11.
  q4   four levels, f = Var(diag(3,1,-1,-3)/2), rho = 0.3 G G^dag/Tr + 0.7 I/4, seed 12.
For each grid size: n_rays, certified h, U_grid (certified exact value of the repaired grid
ensemble), upper (after refinement: column generation + moving atoms, certified exactly),
lower_W, lower_A8 (plan's form), lower_A8_star (al-grid 2(c) constant b_*) and lower_C2
(second-order bound, polynomial costs only), all certified; `lower` is their maximum, exact roof (float), widths, times, and whether the independent
checker (src/co-grid/check.py, full grid) confirmed everything ("-" when not run: too slow).

Command: bin/light -m 6 -- .venv/bin/python src/co-grid/run_grid.py [cases...]
Output:  runs/co-grid/width_<case>.csv and runs/co-grid/width_<case>.json (parameters, git hash).
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import costs  # noqa: E402
from check import check  # noqa: E402
from grid import grid_bound  # noqa: E402


def mixed_rho(r, seed):
    rng = np.random.default_rng(seed)
    G = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
    rho = G @ G.conj().T
    rho = 0.3 * rho / np.trace(rho).real + 0.7 * np.eye(r) / r
    return (rho + rho.conj().T) / 2


def case(name):
    if name == "q2":
        rho = 0.5 * (np.eye(2) + 0.3 * costs.X - 0.2 * costs.Y + 0.5 * costs.Z)
        A = costs.X + 0.5 * costs.Z
        return rho, costs.variance_cost(A), costs.quantum_fisher(rho, A) / 4, [500, 2000, 8000, 32000, 128000], 32000
    if name == "ef":
        s = 0.6
        rho = np.zeros((4, 4), dtype=complex)
        rho[0, 0] = rho[3, 3] = 0.5
        rho[0, 3] = rho[3, 0] = s / 2
        return rho, costs.qubit_entropy_cost(2), costs.ef_two_qubit_family(s), [500, 2000, 8000, 32000], 8000
    if name == "q3":
        rho = mixed_rho(3, 11)
        A = np.diag([1.0, 0.0, -1.0]).astype(complex)
        return rho, costs.variance_cost(A), costs.quantum_fisher(rho, A) / 4, [4000, 30000, 250000, 1000000], 4000
    if name == "q4":
        rho = mixed_rho(4, 12)
        A = np.diag([1.5, 0.5, -0.5, -1.5]).astype(complex)
        return rho, costs.variance_cost(A), costs.quantum_fisher(rho, A) / 4, [200000, 1000000], 0
    raise ValueError(name)


def main(names):
    git = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    out_dir = ROOT / "runs" / "co-grid"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        rho, cost, exact, sizes, check_upto = case(name)
        rows = []
        for n in sizes:
            t = time.time()
            res = grid_bound(cost, rho, n_rays=n, refine=True, seed=0)
            el = time.time() - t
            i = res["info"]
            ok = "-"
            tc = 0.0
            if i["n_rays"] <= check_upto:
                tc = time.time()
                ok = str(check(res, cost, rho)["all_ok"])
                tc = time.time() - tc
            row = dict(
                case=name,
                n_rays=i["n_rays"],
                M=i["M"],
                h=res["h"],
                lambda_min=i["lambda_min_float"],
                exact=exact,
                upper_grid=i["upper_grid_float"],
                upper=res["upper"],
                lower=res["lower"],
                lower_W=float(i["lower_W"]),
                lower_A8=float(i["lower_A8"]),
                lower_A8_star=float(i["lower_A8_star"]),
                lower_C2=float(i["lower_C2"]) if i["lower_C2"] is not None else "",
                m_f_h=float(i["m_f_h"]),
                b_W=float(i["b_W_upper"]),
                osc_bound=float(i["osc_upper"]),
                width=res["upper"] - res["lower"],
                width_grid=i["upper_grid_float"] - res["lower"],
                certified=res["certified"],
                checker=ok,
                seconds=round(el, 2),
                check_seconds=round(tc, 2),
            )
            rows.append(row)
            print(json.dumps(row), flush=True)
        with open(out_dir / f"width_{name}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        meta = dict(
            case=name,
            command=f"bin/light -m 6 -- .venv/bin/python src/co-grid/run_grid.py {name}",
            git=git,
            code="src/co-grid/grid.py (grid_bound, refine=True, seed=0), src/co-grid/check.py",
            rho=[[str(x) for x in row] for row in np.asarray(rho)],
            exact_roof=exact,
            exact_source="F_Q/4 (rf-ratio, Statement 2)" if name != "ef" else "F(s), s = 0.6 (rf-flat; dictionary two-qubit model)",
            columns="upper/lower/upper_grid certified (exact rationals rounded outward) when certified=True; exact is a float; times on 2 threads",
        )
        (out_dir / f"width_{name}.json").write_text(json.dumps(meta, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:] or ["q2", "ef", "q3", "q4"])
