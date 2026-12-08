"""Check the filtered Fisher roof, fixed-mean smoothing, and Schur block inequality.
From /home/tobias/Projects/convex-roofs run bin/light -- .venv/bin/python scratch/measures-on-cpn/roof-check.py
"""
from fractions import Fraction
from itertools import product
from math import comb, log2

import numpy as np


rng = np.random.default_rng(20261208)


def random_matrix(r):
    return rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))


def power(matrix, exponent):
    values, vectors = np.linalg.eigh(matrix)
    return (vectors * values**exponent) @ vectors.conj().T


def mean(matrix, state):
    return np.trace(matrix @ state).real


def check_perspective(r):
    """Compare the closed value with its ensemble reconstructed via Yu (6)–(8)."""
    source = random_matrix(r)
    rho = source @ source.conj().T + np.eye(r)
    rho /= np.trace(rho)
    source = random_matrix(r)
    c = source @ source.conj().T + np.eye(r)
    a, b = [m + m.conj().T for m in (random_matrix(r), random_matrix(r))]
    t = mean(c, rho)
    root, inverse = power(c, 0.5), power(c, -0.5)
    sigma, d = root @ rho @ root / t, inverse @ a @ inverse
    eig, vectors = np.linalg.eigh(sigma)
    de = vectors.conj().T @ d @ vectors
    left, right = eig[:, None], eig[None, :]
    fisher = 2 * np.sum((left - right)**2 * abs(de)**2 / (left + right))
    closed = mean(b, rho) - t * mean(d @ d, sigma) + t * fisher / 4
    _, rows_as_columns = np.linalg.eigh(2 * np.sqrt(left * right) * de / (left + right))
    ensemble = inverse @ vectors @ np.diag(np.sqrt(t * eig)) @ rows_as_columns
    direct = 0.
    for v in ensemble.T:
        weight = np.vdot(v, v).real
        p = np.outer(v, v.conj()) / weight
        direct += weight * (mean(b, p) - mean(a, p)**2 / mean(c, p))
    return max(abs(closed - direct), np.linalg.norm(ensemble @ ensemble.conj().T - rho))


def qubit_schur(bits):
    """Construct the yield from the total SU(2) Casimir, independent of branching."""
    i2 = np.eye(2)
    paulis = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    casimir = np.zeros((2**bits, 2**bits), complex)
    for pauli in paulis:
        total = np.zeros_like(casimir)
        for pos in range(bits):
            op = np.array([[1]])
            for site in range(bits):
                op = np.kron(op, pauli / 2 if site == pos else i2)
            total += op
        casimir += total @ total
    values, vectors = np.linalg.eigh(casimir)
    j = np.rint((bits + 1 - np.sqrt(1 + 4 * values)) / 2).astype(int)
    yield_bits = [log2(comb(bits, a) - (comb(bits, a - 1) if a else 0)) for a in j]
    return (vectors * yield_bits) @ vectors.conj().T


def check_block():
    ops = {n: qubit_schur(n) for n in range(1, 8)}
    minima = []
    for n in range(2, 8):
        for i in range(1, n):
            diff = ops[n] - np.kron(ops[i], np.eye(2**(n-i))) - np.kron(np.eye(2**i), ops[n-i])
            minima.append(np.linalg.eigvalsh(diff)[0])
    return len(minima), min(minima)


def check_caps():
    """Exact mean precompensation on distinct rational spectra."""
    count = 0
    for eigenvalues, u in product(((1, 4), (1, 3, 5), (1, 1, 1)), (Fraction(1, 100), Fraction(1, 25))):
        spectrum = [Fraction(x, sum(eigenvalues)) for x in eigenvalues]
        r, least = len(spectrum), min(spectrum)
        alpha = u / ((1-u)*r*least)
        for x in spectrum:
            xi = (1 + r*least)*x - least
            assert xi >= 0 and alpha <= 1
            adjusted = (1-u)*((1-alpha)*x + alpha*xi) + u/r
            assert x == adjusted
        count += 1
    return count


errors = [check_perspective(r) for r in (2, 3, 4) for _ in range(5)]
trials, lowest = check_block()
assert max(errors) < 1e-10
assert lowest > -1e-10
print(f"Filtered Fisher, {len(errors)} trials, max residual {max(errors):.3g}")
print(f"Schur block differences, {trials} splits for 2–7 qubits on Alice, minimum eigenvalue {lowest:.3g}")
print(f"Exact cap-repair checks: {check_caps()}")
