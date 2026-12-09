"""Do sphere ensembles have the stated quadratic roof, moment matrix and PPT gap?

From the repository root:
bin/light -- .venv/bin/python -I test/rebit/rb-beyond/check_rb_beyond.py
Append --json to print the full per-case report.
"""
import argparse
from itertools import product
from math import comb, sqrt
import json
import subprocess

import numpy as np
from scipy.optimize import linprog, minimize
import sympy as sp


SEED = 494206
COMMAND = "bin/light -- .venv/bin/python -I test/rebit/rb-beyond/check_rb_beyond.py"
ROOF_TOL = 3e-8
MATRIX_TOL = 2e-13


def direct_roof(a, b, q, r, grid):
    """Solve for four free sphere atoms and their weights. A grid LP seeds the search."""
    def costs(n):
        return a + n @ b + np.sum((n @ q) * n, axis=1)

    if abs(np.linalg.norm(r) - 1) < 1e-14:
        points = np.vstack([grid, r])
    else:
        points = grid
    lp = linprog(costs(points), A_eq=np.vstack([np.ones(len(points)), points.T]),
                 b_eq=np.r_[1, r], bounds=(0, None), method="highs")
    assert lp.success, lp.message
    active = np.flatnonzero(lp.x > 0)
    assert 1 <= len(active) <= 4
    if len(active) == 1:
        return lp.fun, np.linalg.norm(points[active[0]] - r), 0
    # In a degenerate LP fill unused slots with other points and zero weight.
    indices = np.r_[active, np.setdiff1d(np.arange(len(points)), active)[:4 - len(active)]]
    x0 = np.c_[lp.x[indices], points[indices]].ravel()

    def parts(x):
        rows = x.reshape(4, 4)
        return rows[:, 0], rows[:, 1:]

    def objective(x):
        weights, n = parts(x)
        return weights @ costs(n)

    def gradient(x):
        weights, n = parts(x)
        return np.c_[costs(n), weights[:, None] * (b + 2 * n @ q)].ravel()

    def constraints(x):
        weights, n = parts(x)
        return np.r_[sum(weights) - 1, weights @ n - r, np.sum(n*n, axis=1) - 1]

    def jac(x):
        weights, n = parts(x)
        result = np.zeros((8, 4, 4))
        result[0, :, 0] = 1
        result[1:4, :, 0] = n.T
        for i in range(4):
            result[1:4, i, 1:] = weights[i] * np.eye(3)
            result[4+i, i, 1:] = 2*n[i]
        return result.reshape(8, 16)

    sol = minimize(objective, x0, jac=gradient, method="SLSQP",
                   bounds=[(0, 1), (None, None), (None, None), (None, None)]*4,
                   constraints=[dict(type="eq", fun=constraints, jac=jac)],
                   options=dict(ftol=5e-14, maxiter=500))
    residual = float(max(abs(constraints(sol.x))))
    assert sol.success and residual < 1e-10, (sol.message, residual)
    return float(sol.fun), residual, sol.nit


def chord(r, v):
    t = r @ v
    delta = sqrt(t*t + 1 - r @ r)
    lo, hi = -t - delta, -t + delta
    return np.array([hi, -lo])/(hi-lo), np.stack([r+lo*v, r+hi*v])


def roof_checks(rng):
    grid = rng.normal(size=(500, 3))
    grid /= np.linalg.norm(grid, axis=1)[:, None]
    grid = np.vstack([grid, np.eye(3), -np.eye(3)])
    rows = []
    for case in range(19):
        q = rng.normal(size=(3, 3))
        q = (q + q.T)/2
        if case in (1, 2):
            axis = rng.normal(size=3)
            axis /= np.linalg.norm(axis)
            q = -np.eye(3) + (case == 1)*np.outer(axis, axis)
        a, b = rng.normal(), rng.normal(size=3)
        r = rng.normal(size=3)
        radius = [0, 0.6, 0.4, 1, 0.99][case] if case < 5 else rng.uniform(0.1, 0.97)
        r *= radius / np.linalg.norm(r)
        # Keep the nearly pure test inside the grid's convex hull, without a cost-dependent atom.
        feasible_grid = np.vstack([grid, r / radius]) if radius else grid
        direct, residual, iterations = direct_roof(a, b, q, r, feasible_grid)
        eigvals, axes = np.linalg.eigh(q)
        expected = a + b @ r + r @ q @ r + (1 - r @ r)*eigvals[0]
        if radius == 1:
            chord_err = 0.0
            cov_err = 0.0
        else:
            p, n = chord(r, axes[:, 0])
            chord_err = abs(p @ (a + n @ b + np.sum((n @ q)*n, axis=1)) - expected)
            d = rng.normal(size=(3, 3))
            d = d @ d.T
            d /= np.trace(d)
            mass, vectors = np.linalg.eigh(d)
            second = np.zeros((3, 3))
            for w, v in zip(mass, vectors.T):
                p, n = chord(r, v)
                second += w * (n.T * p) @ n
            cov_err = np.max(abs(second - np.outer(r, r) - (1 - r @ r)*d))
        rows.append(dict(case=case, radius=radius, direct=direct, formula=expected,
                         error=abs(direct-expected), feasibility=residual, iterations=iterations,
                         chord_error=chord_err, covariance_error=cov_err))
    assert max(x["error"] for x in rows) < ROOF_TOL
    assert max(max(x["covariance_error"], x["chord_error"]) for x in rows) < MATRIX_TOL
    return rows


def occupations(j):
    iso = np.zeros((2**j, j+1))
    for k in range(2**j):
        ones = k.bit_count()
        iso[k, ones] = 1/sqrt(comb(j, ones))
    return iso


def tensor(factors):
    out = np.array([1.0])
    for factor in factors:
        out = np.kron(out, factor)
    return out


def partial_transpose(state, dim_left):
    dim_right = len(state)//dim_left
    return state.reshape(dim_left, dim_right, dim_left, dim_right).transpose(2, 1, 0, 3).reshape(state.shape)


def moment_checks(rng):
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    rows = []
    for j in (1, 2):
        iso = occupations(j)
        pair_iso = np.kron(iso, iso)
        powers = [(x, y, z) for x, y, z in product(range(j+1), range(j+1), range(2)) if x+y+z <= j]
        transform = []
        for exps in powers:
            factors = [mat for mat, exp in zip(pauli, exps) for _ in range(exp)]
            factors.extend([np.eye(2)]*(j-len(factors)))
            transform.append((iso.T @ tensor(factors) @ iso).ravel())
        transform = np.array(transform)
        assert np.linalg.matrix_rank(transform) == (j+1)**2
        for count in (1, 2, 11, 24):
            states = rng.normal(size=(count, 2)) + 1j*rng.normal(size=(count, 2))
            states /= np.linalg.norm(states, axis=1)[:, None]
            weights = rng.dirichlet(np.ones(count))
            gram = np.zeros(((j+1)**2, (j+1)**2))
            gamma = np.zeros((2**(2*j), 2**(2*j)), complex)
            for w, psi in zip(weights, states):
                a, b = psi
                n = np.array([2*(a.conjugate()*b).real, 2*(a.conjugate()*b).imag, abs(a)**2-abs(b)**2])
                values = np.prod(n**powers, axis=1)
                gram += w*np.outer(values, values)
                gamma += w*tensor([np.outer(psi, psi.conj())]*(2*j))
            pt = pair_iso.T @ partial_transpose(gamma, 2**j) @ pair_iso
            observed = transform @ pt @ transform.conj().T
            rows.append(dict(j=j, atoms=count, error=float(np.max(abs(observed-gram)))))
    assert max(x["error"] for x in rows) < MATRIX_TOL
    return rows


def counterexample():
    # Normalized Dicke matrix in Eq. (105), then undo the binomial factors of each occupation.
    rho = sp.diag(7, 12, 12, 12, 7)/50
    rho[1, 4] = rho[4, 1] = -sp.sqrt(sp.Rational(15, 7))/25
    scale = sp.diag(*(1/sp.sqrt(comb(4, i)) for i in range(5)))
    h = (50*scale*rho*scale).applyfunc(sp.simplify)
    assert sp.trace(rho) == 1
    assert sum((4-2*i)*rho[i, i] for i in range(5)) == 0
    assert all(rho[i, i+1] == 0 for i in range(4))
    t, tc, u = sp.symbols("t tc u")
    cuts = []
    kernels = []
    for k in range(3):
        pairs = list(product(range(k+1), range(5-k)))
        block = sp.Matrix([[h[s+j, i+v] for s, v in pairs] for i, j in pairs])
        # Every matrix is real symmetric. Positive nonzero coefficients of det(xI+B)
        # exclude a negative eigenvalue, and the lowest nonzero power gives the nullity.
        detpoly = (-block).charpoly().as_poly()
        assert all(c >= 0 for c in detpoly.all_coeffs())
        rank = len(pairs) - min(i for (i,), c in detpoly.terms() if c)
        assert rank == (5, 7, 8)[k]
        orders = (
            [[0], [1, 4], [2], [3]],
            [[0, 5, 3], [1, 6], [2, 7, 4]],
            [[0, 4, 8], [1, 5, 6], [2, 7, 3]],
        )[k]
        leading_minors = []
        for indices in orders:
            assert all(block[i, j] == 0 for i in indices for j in range(len(pairs)) if j not in indices)
            piece = block[indices, indices]
            minors = [piece[:size, :size].det() for size in range(1, len(indices)+1)]
            assert all(x > 0 for x in minors[:-1]) and minors[-1] >= 0
            leading_minors.append([str(x) for x in minors])
        cuts.append(dict(transposed=k, rank=rank, blocks=orders, leading_minors=leading_minors,
                         plus_characteristic=[str(c) for c in detpoly.all_coeffs()]))
        if k:
            ker, = block.nullspace()
            expr = sp.expand(sum(c*tc**i*t**j for c, (i, j) in zip(ker, pairs)))
            kernels.append(expr)
    assert sp.simplify(kernels[0] - (t*tc - sp.Rational(3, 7) + sp.sqrt(105)*t**3/21)) == 0
    assert kernels[1] == (1 - 3*t*tc + t**2*tc**2)
    polar = u**2 - 3*u + 1
    modulus = 3*(7*u - 3)**2 - 35*u**3
    resultant = sp.resultant(polar, modulus, u)
    assert resultant == -125
    assert sp.rem(modulus, polar, u) == 35*u-15
    return dict(cuts=cuts, kernels=[str(x) for x in kernels], resultant=int(resultant),
                chart_infinity_q2=1, mean=[0, 0, 0])


def motzkin_check():
    x, y, z = sp.symbols("x y z")
    positives = [x**4*y**2, x**2*y**4, z**6]
    target = x**2*y**2*z**2
    assert sp.prod(positives) == target**3
    form = sum(positives) - 3*target
    assert form.subs(x, 0) == form.subs(y, 0) == z**6
    cubics = [x**i*y**j*z**(3-i-j) for i in range(4) for j in range(4-i)
              if (i > 0 and j > 0) or (i == j == 0)]
    pairs = [(m, n) for m in cubics for n in cubics if m*n == target]
    assert pairs == [(x*y*z, x*y*z)]
    coefficient = sp.Poly(form, x, y, z).coeff_monomial(target)
    assert coefficient == -3
    return dict(allowed_cubics=[str(m) for m in cubics], target_coefficient=int(coefficient),
                only_producing_pair=[str(v) for v in pairs[0]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print the full report")
    args = parser.parse_args()
    rng = np.random.default_rng(SEED)
    roof, moment = roof_checks(rng), moment_checks(rng)
    # First two moments of a non-measure on [-1,1], with a positive Gram matrix.
    assert sp.diag(1, 2).is_positive_definite and 1-2 < 0
    report = dict(command=COMMAND, seed=SEED, head=subprocess.check_output(
        ["git", "rev-parse", "--short", "HEAD"], text=True).strip(),
        tolerances=dict(roof=ROOF_TOL, matrix=MATRIX_TOL), roof=roof, moment=moment,
        exact_quartic=counterexample(), exact_motzkin=motzkin_check(), exact_interval=dict(gram_diagonal=[1, 2], average_one_minus_x2=-1),
        maxima=dict(roof=max(x["error"] for x in roof), feasibility=max(x["feasibility"] for x in roof),
                    covariance=max(x["covariance_error"] for x in roof), chord=max(x["chord_error"] for x in roof),
                    moment_j1=max(x["error"] for x in moment if x["j"] == 1),
                    moment_j2=max(x["error"] for x in moment if x["j"] == 2)))
    print(json.dumps(report if args.json else report["maxima"], indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
