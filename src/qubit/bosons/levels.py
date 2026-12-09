"""How far below the sphere roof does the level of N bosons in two modes lie, for three costs?

Question: for f = n_z^2 (K = Z(x)Z, bo-gap), f = n_x^2 + n_y^2 (K = X(x)X + Y(x)Y) and
f = n_z^3 (K = Z(x)Z(x)Z), at several targets r in the ball and 2 <= N <= 48, what is the level
L_N^pol(f; r) over all states on Sym^N C^2 against the roof R_f(r)?
Each level is bracketed: lower = dual value of a field (a least eigenvalue), upper = energy of an
exactly feasible state (clipped SDP optimiser, mean restored by admixing a two-condensate
mixture). On the z-axis the levels are also computed exactly in rationals (axis_level_exact).
Command from the repository root:
    bin/light -- .venv/bin/python -B src/qubit/bosons/levels.py
Output: runs/qubit/qb-bosons/levels.json
"""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from twomode import COSTS, axis_level_exact, cost_operator, hamiltonian, level_bracket, roof


ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/qubit/qb-bosons"
NS = [2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 24, 32, 40, 48]
TARGETS = {
    "sq": [[0, 0, 0], [0, 0, 0.5], [0.3, 0, 0], [0.6, 0, 0], [0.3, 0.4, 0.2], [0.5, 0, 0.2]],
    "perp": [[0, 0, 0], [0, 0, 0.5], [0.3, 0, 0], [0.6, 0, 0], [0.9, 0, 0], [0.3, 0, 0.4],
             [0.18, 0.24, 0.4]],
    "cube": [[0, 0, 0], [0, 0, 0.3], [0, 0, -0.5], [0, 0, 0.5], [0.4, 0, 0], [0.3, 0.3, -0.2]],
}


def main():
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                            text=True).stdout.strip()
    out = dict(question=__doc__.split("Command")[0].strip(),
               command="bin/light -- .venv/bin/python -B src/qubit/bosons/levels.py",
               commit=commit, N=NS, costs={})
    widest = 0.0
    for name, targets in TARGETS.items():
        k = COSTS[name]["k"]
        kk = cost_operator(name)
        rows = []
        for r in targets:
            on_axis = r[0] == 0 and r[1] == 0
            R = roof(name, r)
            for n in NS:
                if n < k:
                    continue
                b = level_bracket(hamiltonian(kk, n), r)
                widest = max(widest, b["upper"] - b["lower"])
                row = dict(target=r, N=n, roof=R, lower=b["lower"], upper=b["upper"],
                           gap_upper=R - b["lower"], gap_lower=R - b["upper"],
                           sdp_status=b["status"], admixed=b["admix"], field=b["field"])
                if on_axis:
                    exact = axis_level_exact(name, n, Fraction(r[2]).limit_denominator(1000))
                    row["exact"] = str(exact)
                    row["exact_float"] = float(exact)
                    assert b["lower"] - 1e-9 <= float(exact) <= b["upper"] + 1e-9, (name, r, n)
                rows.append(row)
                print(name, r, n, f"{R - b['lower']:.8f}", f"{b['upper'] - b['lower']:.1e}", flush=True)
        out["costs"][name] = dict(text=COSTS[name]["text"], degree=k, rows=rows)
    out["widest_bracket"] = widest
    RUN.mkdir(parents=True, exist_ok=True)
    (RUN / "levels.json").write_text(json.dumps(out, indent=1))
    print("widest bracket", widest)


if __name__ == "__main__":
    main()
