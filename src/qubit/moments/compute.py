"""How far do the all-cuts levels miss the centre roof for the Tura quartic?
Command from the repository root: bin/light -- .venv/bin/python -B src/qubit/moments/compute.py
"""
import hashlib
import json
import subprocess
from math import comb, sqrt
from pathlib import Path

import clarabel
import cvxpy
import mpmath as mp
import numpy as np

from sphere import PAULI, lift_operator, monomial_operator, ppt_minimum


ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/qubit/qb-moments"


def quartic_operator():
    """Multiply the two kernel overlaps by their conjugates in the spinor chart."""
    c = sqrt(5 / 21)
    # A key (i,j) denotes conjugate(t)^i t^j in the numerator.
    overlaps = [{(1, 1): 1, (0, 0): -3/7, (0, 3): c},
                {(0, 0): 1, (1, 1): -3, (2, 2): 1}]
    symbol = np.zeros((5, 5))
    for poly in overlaps:
        for (i, j), a in poly.items():
            for (p, q), b in poly.items():
                row, col = i + q, j + p
                symbol[row, col] += a*b / sqrt(comb(4, row) * comb(4, col))
    return symbol


def roof_witness():
    """Locate a common tangent; exact verification is in certificate.py."""
    with mp.workdps(55):
        def z(s):
            u = 21*s**2/5
            return (1-u)/(1+u)

        def f(s):
            u = 21*s**2/5
            return ((u*(1+s) - mp.mpf(3)/7)**2 + (1-3*u+u**2)**2)/(1+u)**4

        def equations(s, t, b):
            return (mp.diff(f, s) - b*mp.diff(z, s),
                    mp.diff(f, t) - b*mp.diff(z, t),
                    f(s) - f(t) - b*(z(s)-z(t)))

        s, t, b = mp.findroot(equations, (0.30, -0.79, 0.001))
        a = f(s) - b*z(s)
        # Exact checker interprets all numerators over this common denominator.
        scale = 10**15
        return dict(denominator=scale,
                    intercept=int(mp.floor(scale*a)) - 2,
                    slope=int(mp.nint(scale*b)),
                    latitudes=[int(mp.nint(scale*x)) for x in (s, t)])


def quadratic_check(mean):
    q = np.array([[0.7, -0.4, 0.2], [-0.4, 0.1, 0.15], [0.2, 0.15, -0.6]])
    linear = np.array([0.3, -0.2, 0.6])
    operator = np.eye(3, dtype=complex)*0.25
    for i, a in enumerate("xyz"):
        operator += linear[i] * lift_operator(PAULI[a], 2)
        for j, b in enumerate("xyz"):
            operator += q[i, j] * monomial_operator(a+b)
    expected = 0.25 + linear @ mean + mean @ q @ mean + (1 - mean @ mean)*np.linalg.eigvalsh(q)[0]
    solved = ppt_minimum(operator, mean, 2)
    return dict(mean=mean.tolist(), exact_formula_value=float(expected), **solved)


def five_particle_witness(dual, target):
    """Round the real dual on each cut in unnormalised word coordinates."""
    n = 5
    scale = 10**12
    blocks = []
    for k, cut in enumerate(dual["cuts"], 1):
        i, j = np.indices((k + 1, n - k + 1)).reshape(2, -1)
        weights = np.sqrt([comb(k, a)*comb(n-k, b) for a, b in zip(i, j)])
        gram = weights[:, None] * cut * weights[None, :]
        # Averaging the three rotations keeps only equal residues of j-i.
        sectors = []
        for residue in range(3):
            ids = np.flatnonzero((j-i) % 3 == residue)
            part = gram[np.ix_(ids, ids)]
            rounded = np.rint(scale*(part + part.T)/2).astype(np.int64)
            rounded += np.eye(len(part), dtype=np.int64) * (len(part) + 1)
            sectors.append(rounded.tolist())
        blocks.append(sectors)
    return dict(denominator=scale, slope=int(np.rint(scale*dual["slopes"][2])),
                intercept=int(np.floor(scale*(target - 1e-8))), cut_blocks=blocks)


def main():
    directory = Path(__file__).resolve().parent
    report = dict(question=__doc__.splitlines()[0], command=__doc__.splitlines()[1],
                  revision=subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                                   text=True).strip(),
                  code_sha256={p: hashlib.sha256((directory / p).read_bytes()).hexdigest()
                               for p in ("compute.py", "sphere.py")},
                  packages=dict(cvxpy=cvxpy.__version__, clarabel=clarabel.__version__,
                                numpy=np.__version__, mpmath=mp.__version__),
                  solver_tolerance=1e-10, threads=2, seed=None)
    pure = np.array([2, -2, 1])/3
    report["quadratic_checks"] = [quadratic_check(r) for r in
                                  (np.zeros(3), np.array([0.2, -0.4, 0.1]), pure)]
    report["roof_witness"] = roof_witness()
    report["quartic_levels"] = []
    for n in (4, 5, 6, 7):
        level = ppt_minimum(quartic_operator(), np.zeros(3), n, return_dual=n == 5)
        if n == 5:
            witness = report["roof_witness"]
            target = witness["intercept"] / witness["denominator"]
            report["five_particle_witness"] = five_particle_witness(level.pop("dual"), target)
        report["quartic_levels"].append(level)
    (RUN / "levels.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    for row in report["quartic_levels"]:
        print(row["n"], row["objective"], row["status"])


if __name__ == "__main__":
    main()
