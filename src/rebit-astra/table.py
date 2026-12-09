"""What roofs and ensembles does the circle-wide dual check give on the common polar grid?
Run from the repository root: bin/light -- .venv/bin/python -B src/rebit-astra/table.py
"""

import csv
import hashlib
import platform
import subprocess
from pathlib import Path
from time import perf_counter

import numpy as np
import scipy

from astra_dual import COSTS, CHECK_TOL, DROP_WEIGHT, GRID, LP_TOL, TAU, solve
from findings import write_findings

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runs/rebit/astra"
SCRATCH = ROOT / "scratch/rebit-astra"
COMMAND = "bin/light -- .venv/bin/python -B src/rebit-astra/table.py"
HEADER = ["cost", "r", "j", "re_m", "im_m", "roof", "err_est", "atoms"]
RADII = [r / 10 for r in range(10)] + [0.95, 0.99, 1.0]
N_ANGLES = 48


def write_table():
    start = perf_counter()
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    SCRATCH.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    temporary = SCRATCH / "roof.csv.tmp"
    with temporary.open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        for key, cost in COSTS.items():
            for r in RADII:
                for j in range(N_ANGLES if r else 1):
                    m = r * np.exp(1j * (TAU * j / N_ANGLES))
                    result = solve(cost, m)
                    atoms = ";".join(f"{t:.17g}:{p:.17g}" for t, p in zip(result.angles, result.weights))
                    writer.writerow([key, f"{r:g}", j, f"{m.real:.17g}", f"{m.imag:.17g}",
                                     f"{result.value:.17g}", f"{result.error:.17g}", atoms])
            print(f"{key} complete", flush=True)
    temporary.replace(OUT / "roof.csv")
    elapsed = perf_counter() - start
    hashes = []
    for name in ("astra_dual.py", "table.py", "findings.py"):
        body = Path(__file__).with_name(name).read_bytes()
        hashes.append(f"- `{name}` SHA-256 `{hashlib.sha256(body).hexdigest()}`")
    code_hashes = "\n".join(hashes)
    (OUT / "README.md").write_text(f"""# Rebit roofs from affine lower bounds

Run `{COMMAND}` from the repository root. The command writes the CSV, reads it back to check the ensembles and the hand formulas, and writes the findings. Its base commit at launch was `{revision}`. The worker sources were present as local files in the shared checkout. Generating the CSV took {elapsed:.3f} seconds with Python {platform.python_version()}, NumPy {np.__version__} and SciPy {scipy.__version__} under `bin/light`.

{code_hashes}

## From a plane to an ensemble

The programme maximises `a + b z + c x` under the sampled inequalities `a + b cos θ + c sin θ ≤ f(θ)`. It begins with {GRID} equally spaced angles for the five costs and the radial direction of the query. The finite linear programme uses HiGHS dual simplex with primal and dual feasibility tolerances of {LP_TOL:g}. Its positive multipliers identify a first set of possible contacts. The solver tries the unmodified plane, polishes a three-contact plane by enforcing equality of value and slope, or rotates a two-contact chord through the requested mean until the plane agrees with both endpoint slopes. It solves a small linear programme for the probabilities at these angles. A failed trial supplies further cuts from the circle check or the local minima of the residual. Each row is solved independently. At a pure state the circle point alone realizes the mean.

## How the error is estimated

Write `g = f − a − b cos θ − c sin θ`. An interval of half-width `h` and midpoint `t` has the lower bound

```
g(θ) ≥ g(t) − |g'(t)| h − K h²/2
```

whenever `g'' ≥ −K`. For the polynomial costs, summing the amplitude of each residual harmonic times the square of its frequency gives such a `K`. For entropy, `f' = sin θ atanh(cos θ) / ln 2` and `f'' = (cos θ atanh(cos θ) − 1) / ln 2` away from the poles. The first derivative extends continuously across them, so the lower curvature bound `−1/ln 2` integrates across them too. Adding the length of the affine slope bounds the negative curvature of the residual. All initial intervals cover the full circle. Bisection continues on every unresolved interval until its entire residual meets the requested lower threshold or a violating sample is located. The minimum accepted interval bound shifts the plane's constant to give the lower roof endpoint `L`. The basic stopping scale is {CHECK_TOL:g} times one plus the cost bound, with an additional scale-dependent floating-point pad.

The full weight solution is normalised and has cost `V₀`. If its actual mean differs from the requested interior mean by `δ`, mixing in a fraction `s = δ / (δ + 1 − |m|)` of a correcting ensemble brings the mean to `m`. Its required mean is at most `1 − |m|` away from `m`, hence inside the disc. Bounding its cost by the circle cost bound gives one upper endpoint. The bound on `δ` includes roundoff. At the rim a tangent in the angular direction and a sufficiently large outward radial slope give a global supporting plane, using `1 − cos u ≥ 2u²/π²` for `|u| ≤ π`. An antipodal pair supplies the upper bound when the input lies within 64 machine epsilons of the rim. It also provides a fallback if exchange stalls and the opposite weight is below the output threshold.

A second upper endpoint uses a uniform slope bound to avoid division by a small distance to the rim. Let `M ≥ |f|`, `D ≥ |f'|`, `f'' ≥ −K₀` and `B = (K₀ + D)π²/4`. At any contact θ of an optimal interior plane, its tangential slope is `f'(θ)`. Write its radial slope as `v`. The antipodal constraint gives `v ≥ −M`. There is a second distinct contact since the mean is interior. At that contact, compare the optimal plane with the global supporting plane at θ of radial slope B and the same tangent. Their difference is `(B − v)(1 − cos u) ≥ 0`, so `v ≤ B`. Thus the optimal gradients have length at most `H = hypot(max(M,B), D)`. Applying the optimal plane at the requested interior mean to the ensemble gives `R(m) ≤ V₀ + Hδ`. For entropy, `atanh(t) ≤ t/√(1 − t²)` gives `D = 1/ln 2`. We take the smaller upper endpoint, then add a floating-point pad.

The reported value `V` is the weighted cost of the listed atoms after discarding weights below {DROP_WEIGHT:g} and renormalising. Its numerical error estimate is `max(|V − L|, |U − V|)`, so any change in price due to dropping atoms is included. The circle enclosure and the mean correction are inequalities in exact arithmetic. The implementation uses double precision with explicit roundoff allowances, so these are numerical error estimates under the repository's standard. No cross-implementation data enters the solve or the checks.
""")
    write_findings(OUT)
    print(f"CSV and checks complete in {perf_counter() - start:.3f} seconds", flush=True)


if __name__ == "__main__":
    write_table()
