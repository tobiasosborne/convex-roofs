"""Do the round-1 reviewer's independent levels reproduce the five-cost table?
From the repository root: bin/light -- .venv/bin/python -I test/rebit/rb-bosons/check_review_levels.py

Adapted from the Opus reviewer's verify3.py. Operators are compressed from the
full tensor product. The complex level and circle roof use separate SDPs.
"""
import json
from itertools import product
from math import comb, log2, pi, sqrt
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from scipy.optimize import minimize

Z = np.diag([1., -1.])
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
ROOT = Path(__file__).resolve().parents[3]


def occupations(n):
    columns = np.zeros((2**n, n + 1))
    for index, word in enumerate(product((0, 1), repeat=n)):
        j = sum(word)
        columns[index, j] = 1 / sqrt(comb(n, j))
    return columns


def lift(operator, k, n, columns):
    return columns.T @ np.kron(operator, np.eye(2**(n - k))) @ columns


def level(hamiltonian, n, m, columns):
    state = cp.Variable((n + 1, n + 1), hermitian=True)
    constraints = [state >> 0, cp.trace(state) == 1]
    for observable, mean in ((Z, m.real), (X, m.imag), (Y, 0)):
        constraints.append(cp.real(cp.trace(lift(observable, 1, n, columns) @ state)) == mean)
    problem = cp.Problem(cp.Minimize(cp.real(cp.trace(hamiltonian @ state))), constraints)
    # A conservative cone step keeps the near-singular small levels accurate.
    return problem.solve(solver=cp.CLARABEL, max_step_fraction=.95)


def harmonic_gap(coefficients, n, m):
    """The cost is the real part of sum_d coefficients[d] exp(i*d*theta)."""
    k = max(coefficients)
    moment = cp.Variable((k + 1, k + 1), hermitian=True)
    constraints = [moment >> 0, cp.diag(moment) == 1, moment[0, 1] == m]
    for d in range(1, k):
        constraints.extend(moment[j, j + d] == moment[0, d] for j in range(1, k + 1 - d))
    cost = cp.real(sum(c * moment[0, d] for d, c in coefficients.items()))
    roof = cp.Problem(cp.Minimize(cost), constraints).solve(solver=cp.CLARABEL)

    operator = np.zeros((2**k, 2**k), dtype=complex)
    for d, c in coefficients.items():
        term = np.array([[1]])
        for _ in range(d):
            term = np.kron(term, Z + 1j * X)
        term = np.kron(c * term, np.eye(2**(k - d)))
        operator += (term + term.conj().T) / 2
    columns = occupations(n)
    return roof - level(lift(operator, k, n, columns), n, m, columns)


def square_level(n, s, v):
    """Maximise over two fields using only the lowest tridiagonal eigenvalue."""
    axis = 1 - 2 * np.arange(n + 1) / n
    energies = (n * axis**2 - 1) / (n - 1)
    j = np.arange(n)
    neighbors = np.sqrt((j + 1) * (n - j)) / n

    def objective(fields):
        a, b = fields
        lowest = eigvalsh_tridiagonal(energies - a * axis, -b * neighbors,
                                      select="i", select_range=(0, 0))[0]
        return -(lowest + a * s + b * v)

    options = dict(xatol=1e-12, fatol=1e-15, maxiter=40000)
    starts = ([0., .5], [2 * s, 2.], [1., 1.], [-1., 4.])
    return -min(minimize(objective, start, method="Nelder-Mead", options=options).fun
                for start in starts)


def entropy_gap(n, m):
    counts = [comb(n, j) - (comb(n, j - 1) if j else 0) for j in range(n // 2 + 1)]
    diagonal = [sum(count * log2(count) for count in counts[:min(j, n - j) + 1])
                / (n * comb(n, j)) for j in range(n + 1)]
    probability = (1 - sqrt(1 - m.imag**2)) / 2
    roof = -sum(p * log2(p) for p in (probability, 1 - probability) if p)
    return roof - level(np.diag(diagonal), n, m, occupations(n))


def main():
    m = .6 * np.exp(2j * pi * 5 / 48)
    data = json.loads((ROOT / "runs/rebit/rb-bosons/levels.json").read_text())
    reference = {(row["cost"], row["N"]): row["gap"] for row in data["example_gaps"]}
    estimates = [("sq", n, m.real**2 - square_level(n, m.real, abs(m.imag))) for n in (4, 48)]
    columns = occupations(4)
    hamiltonian = lift(np.kron(Z, Z), 2, 4, columns)
    estimates.append(("sq", 4, m.real**2 - level(hamiltonian, 4, m, columns)))
    specs = {"c3": {3: 1}, "c4": {4: 1}, "q4": {1: .1, 2: .4 - .3j, 3: .5 + .2j, 4: .6 - .25j}}
    for cost, n in (("c3", 4), ("c3", 8), ("c4", 8), ("q4", 4)):
        estimates.append((cost, n, harmonic_gap(specs[cost], n, m)))
    for n in (4, 8):
        estimates.append(("ent", n, entropy_gap(n, m)))
    for cost, n, estimate in estimates:
        error = abs(estimate - reference[cost, n])
        if not error <= 1e-7:
            raise AssertionError((cost, n, estimate, reference[cost, n]))
        print(f"{cost}  N={n}  absolute gap difference {error:.3g}")


if __name__ == "__main__":
    main()
