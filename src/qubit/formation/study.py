"""How close are sphere-moment lower estimates and certified grid brackets for three named supports?
Command from the repository root: bin/light -- .venv/bin/python -B src/qubit/formation/study.py
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import subprocess
import sys

import cvxpy
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog
from scipy.special import entr

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/qubit/qb-formation"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "test/qubit/formation"))
from src.qubit.moments.sphere import lift_operator, monomial_operator, ppt_minimum
from src.qubit.formation.certificate import verified
from test_ball import random_checks


def axial_grid(case, mean_z, size):
    z = np.linspace(-1, 1, size+1)
    # Direct singular values of the physical coefficient matrix at each latitude.
    alpha, beta = np.sqrt((1+z)/2), np.sqrt((1-z)/2)
    matrices = np.zeros((size+1, 2, 3))
    if case == "ladder":
        matrices[:, 0, 0] = matrices[:, 1, 1] = alpha/np.sqrt(2)
        matrices[:, 0, 1] = matrices[:, 1, 2] = beta/np.sqrt(2)
    else:
        matrices[:, 0, 0] = alpha
        matrices[:, 0, 1] = matrices[:, 1, 2] = beta/np.sqrt(2)
    probs = np.linalg.svd(matrices, compute_uv=False)**2
    costs = entr(probs).sum(axis=1)/np.log(2)
    result = linprog(costs, A_eq=np.vstack((np.ones_like(z), z)),
                     b_eq=[1., float(mean_z)], method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    return dict(mean_z=str(mean_z), size=size, numerical=float(result.fun),
                slope=str(Q(round(result.eqlin.marginals[1]*10**7), 10**7)),
                latitude_indices=np.flatnonzero(result.x > 1e-9).tolist())


def axial_levels(case, mean_z):
    z = Polynomial([0, 1])
    t = (1-z*z)/4 if case == "ladder" else (1+z)**2/4
    levels = []
    for m in (1, 2, 3):
        coefficients = [1/(2*k*(2*k-1)*np.log(2)) for k in range(1, m)]
        coefficients.append(1-sum(coefficients))
        poly = Polynomial([1.]) - sum(a*t**k for k, a in enumerate(coefficients, 1))
        n = 2*m
        operator = sum(a*lift_operator(monomial_operator("z"*k), n)
                       for k, a in enumerate(poly.coef))
        levels.append(ppt_minimum(operator, [0., 0., float(mean_z)], n, tolerance=1e-8))
    return levels


def trine_run(size):
    # A pure ray with real spinor (cos(theta/2), sin(theta/2)).
    theta = 2*np.pi*np.arange(size)/size
    alpha, beta = np.cos(theta/2), np.sin(theta/2)
    amplitudes = np.array([alpha/np.sqrt(2)+beta/np.sqrt(6),
                           -alpha/np.sqrt(2)+beta/np.sqrt(6), -2*beta/np.sqrt(6)])
    costs = entr(amplitudes**2).sum(axis=0)/np.log(2)
    orbit = [0, size//3, 2*size//3]
    assert np.max(abs(costs[orbit]-min(costs))) < 1e-12
    grid = dict(size=size, orbit_indices=orbit, numerical=float(min(costs)))
    # Tangent to -log2(purity) at purity 1/2, using purity=(2+x²+z²)/6.
    y2 = monomial_operator("yy")
    lower = np.eye(3) + y2/(3*np.log(2))
    levels = [ppt_minimum(lower, [0., 0., 0.], n, tolerance=1e-8) for n in (2, 3)]
    return grid, levels, dict(pole_purities=(amplitudes[:, [0, size//2]]**4).sum(axis=0).tolist(),
                              pole_entropies=costs[[0, size//2]].tolist())


def main():
    seed, count, size = 9709029, 180, 960
    rows = []
    for case, mean_z in (("ladder", Q(1, 3)), ("flag", Q(1, 5)), ("trine", Q(0))):
        extra = {}
        if case == "trine":
            grid, levels, extra = trine_run(size)
        else:
            grid, levels = axial_grid(case, mean_z, size), axial_levels(case, mean_z)
        pair = verified(case, grid)
        rows.append(dict(case=case, grid=grid, moment_levels=levels,
                         certified_bits=list(map(str, pair)), **extra))
    hashes = {}
    for file in ("src/qubit/formation/ball.py", "src/qubit/formation/certificate.py",
                 "src/qubit/formation/study.py", "test/qubit/formation/test_ball.py",
                 "src/qubit/moments/sphere.py"):
        hashes[file] = hashlib.sha256((ROOT/file).read_bytes()).hexdigest()
    report = dict(question=__doc__.splitlines()[0], command=__doc__.splitlines()[1],
                  revision=subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                                   text=True).strip(),
                  code_sha256=hashes, numpy=np.__version__, cvxpy=cvxpy.__version__,
                  seed=seed, random_rank_two_states=count, maximum_errors=random_checks(seed, count),
                  grid_subdivisions=size, solver="CLARABEL", tolerance=1e-8, examples=rows)
    (RUN/"formation.json").write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    lines = ["| Support | Mean $r_z$ | Moment estimates in bits (copies) | Certified grid bracket in bits |",
             "|---|---:|---|---|"]
    for row in rows:
        lo, hi = map(Q, row["certified_bits"])
        # Decimal presentation rounds outwards; fractions in the JSON are exact.
        unit = 10**6
        low, high = (lo*unit).__floor__()/unit, (hi*unit).__ceil__()/unit
        estimates = ", ".join(f"{e['objective']:.6f} ({e['n']})" for e in row["moment_levels"])
        mean = row["grid"].get("mean_z", "0")
        lines.append(f"| {row['case'].capitalize()} | {mean} | {estimates} | [{low:.6f}, {high:.6f}] |")
    table = "\n".join(lines)+"\n"
    (RUN/"table.txt").write_text(table)
    print(table, report["maximum_errors"])


if __name__ == "__main__":
    main()
