"""How far below the sphere roof does the level of N bosons in two modes lie, for three costs?

Question: for f = n_z^2 (K = Z(x)Z, bo-gap), f = n_x^2 + n_y^2 (K = X(x)X + Y(x)Y) and
f = n_z^3 (K = Z(x)Z(x)Z), at several targets r in the ball and 2 <= N <= 48, what is the level
L_N^pol(f; r) over all states on Sym^N C^2 against the roof R_f(r)?
Each level is bracketed: lower = dual value of a field (a least eigenvalue), upper = energy of an
exactly feasible state (clipped SDP optimiser, mean restored by admixing a two-condensate
mixture). On the z-axis the levels are also computed exactly in rationals (axis_level_exact).
The 279 brackets do not depend on each other, so the run is split into 12 parts, each writing its
own file scratch/qb-bosons/parts/part-I.json; the last command merges them and refuses to write if a
bracket is missing or double.
Command from the repository root (at most two parts at once):
    seq 0 11 | xargs -P 2 -I{} nice -n 10 bin/light -- .venv/bin/python -B src/qubit/bosons/levels.py --part {}
    nice -n 10 bin/light -- .venv/bin/python -B src/qubit/bosons/levels.py --merge
Output: runs/qubit/qb-bosons/levels.json
"""
import argparse
import json
import platform
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

import cvxpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from twomode import COSTS, axis_level_exact, cost_operator, hamiltonian, level_bracket, roof


ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/qubit/qb-bosons"
PARTS = ROOT / "scratch/qb-bosons/parts"
NPARTS = 12
NS = [2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 24, 32, 40, 48]
TARGETS = {
    "sq": [[0, 0, 0], [0, 0, 0.5], [0.3, 0, 0], [0.6, 0, 0], [0.3, 0.4, 0.2], [0.5, 0, 0.2]],
    "perp": [[0, 0, 0], [0, 0, 0.5], [0.3, 0, 0], [0.6, 0, 0], [0.9, 0, 0], [0.3, 0, 0.4],
             [0.18, 0.24, 0.4]],
    "cube": [[0, 0, 0], [0, 0, 0.3], [0, 0, -0.5], [0, 0, 0.5], [0.4, 0, 0], [0.3, 0.3, -0.2]],
}


def tasks():
    """Every bracket of the run, in the order in which levels.json lists them."""
    return [(name, r, n) for name, targets in TARGETS.items() for r in targets for n in NS
            if n >= COSTS[name]["k"]]


def bracket_row(name, r, n):
    R = roof(name, r)
    b = level_bracket(hamiltonian(cost_operator(name), n), r)
    row = dict(target=r, N=n, roof=R, lower=b["lower"], upper=b["upper"],
               gap_upper=R - b["lower"], gap_lower=R - b["upper"],
               sdp_status=b["status"], admixed=b["admix"], field=b["field"])
    if r[0] == 0 and r[1] == 0:
        exact = axis_level_exact(name, n, Fraction(r[2]).limit_denominator(1000))
        row["exact"] = str(exact)
        row["exact_float"] = float(exact)
        # Recorded, not asserted: one bad row must not lose a part. The merge refuses it.
        row["exact_inside"] = bool(b["lower"] - 1e-9 <= float(exact) <= b["upper"] + 1e-9)
    return row


def run_part(part):
    done = []
    for index, (name, r, n) in enumerate(tasks()):
        if index % NPARTS != part:
            continue
        start = time.time()
        row = bracket_row(name, r, n)
        done.append(dict(index=index, cost=name, row=row))
        print(name, r, n, f"{row['gap_upper']:.8f}", f"{row['upper'] - row['lower']:.1e}",
              f"{time.time() - start:.1f}s", flush=True)
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / f"part-{part}.json").write_text(json.dumps(done))


def merge():
    found = {}
    for part in range(NPARTS):
        for item in json.loads((PARTS / f"part-{part}.json").read_text()):
            if item["index"] in found:
                raise RuntimeError(f"bracket {item['index']} appears twice")
            found[item["index"]] = item
    todo = tasks()
    if sorted(found) != list(range(len(todo))):
        raise RuntimeError("brackets are missing")
    costs = {name: dict(text=COSTS[name]["text"], degree=COSTS[name]["k"], rows=[]) for name in TARGETS}
    for index, (name, r, n) in enumerate(todo):
        item = found[index]
        if (item["cost"], item["row"]["target"], item["row"]["N"]) != (name, r, n):
            raise RuntimeError(f"bracket {index} is not the one expected")
        if not item["row"].get("exact_inside", True):
            raise RuntimeError(f"{name} {r} {n}: the exact axis level lies outside its bracket")
        costs[name]["rows"].append(item["row"])
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                            text=True).stdout.strip()
    widest = max(row["upper"] - row["lower"] for c in costs.values() for row in c["rows"])
    out = dict(question=" ".join(__doc__.split("The 279 brackets")[0].split()),
               command="see the header of src/qubit/bosons/levels.py (12 parts, then --merge)",
               commit=commit, versions=dict(python=platform.python_version(), numpy=np.__version__,
                                            cvxpy=cvxpy.__version__),
               N=NS, brackets=len(todo), costs=costs, widest_bracket=widest)
    RUN.mkdir(parents=True, exist_ok=True)
    (RUN / "levels.json").write_text(json.dumps(out, indent=1))
    print("brackets", len(todo), "widest", widest)


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--part", type=int, choices=range(NPARTS))
    group.add_argument("--merge", action="store_true")
    args = parser.parse_args()
    merge() if args.merge else run_part(args.part)


if __name__ == "__main__":
    main()
