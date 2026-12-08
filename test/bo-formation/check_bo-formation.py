"""How far below formation is the minimum Schur yield at a fixed two-qubit mean?

Run from the repository root:
    bin/light -- .venv/bin/python test/bo-formation/check_bo-formation.py

Deterministic, s=4/5, N=1..8, 32, 128, 512. All comparisons are numerical
with absolute tolerance 1e-10. The scalar field root uses tolerance 1e-13.
"""

from math import comb, log2, sqrt

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq


TOL = 1e-10
ROOT_TOL = 1e-13


def occupation_yields(n):
    """Diagonal of M_N in normalised occupations of the two logical modes."""
    dimensions = [comb(n, j) - (comb(n, j - 1) if j else 0)
                  for j in range(n // 2 + 1)]
    # At fixed weight w, the allowed diagrams j=0..min(w,n-w)
    # have f_j coordinates each in Alice's uniform mixture of weight-w words.
    weighted_logs = np.cumsum([f * log2(f) for f in dimensions])
    return np.array([weighted_logs[min(w, n - w)] / comb(n, w) / n
                     for w in range(n + 1)])


def least_yield(n, s):
    diagonal = occupation_yields(n)
    if n <= 2:
        # All occurring permutation representations have dimension one.
        assert np.all(diagonal == 0)
        return 0.0, 0.0, 0.0

    # Off-diagonal of dΓ(X)/N. Weighted sums below are intensive.
    w = np.arange(n)
    hopping = np.sqrt((n - w) * (w + 1)) / n

    def ground(field):
        values, vectors = eigh_tridiagonal(
            diagonal, -field * hopping, select="i", select_range=(0, 0),
            lapack_driver="stebz", tol=1e-15)
        vec = vectors[:, 0]
        x = 2 * np.dot(hopping, vec[:-1] * vec[1:])
        return values[0], vec, x

    # At zero field either endpoint occupation minimises and has x=0.
    # X=+1 is feasible, and its energy is at most 1 bit per pair, so
    # a ground state at b=2/(1-s) has x >= 1-1/b > s.
    def residual(field):
        if field == 0:
            return -s
        return ground(field)[2] - s

    field = brentq(residual, 0.0, 2 / (1 - s), xtol=ROOT_TOL)
    lowest, vec, x = ground(field)
    dual = lowest + field * s
    # Average the real ground vector's projector with its occupation reversal.
    # This sets the one-pair Z and Y means to zero and preserves X and M_N.
    weights = (vec**2 + vec[::-1]**2) / 2
    primal = diagonal @ weights
    pop = np.arange(n + 1) @ weights / n
    mean_error = max(abs(x - s), abs(pop - 0.5), abs(weights.sum() - 1))
    assert mean_error < TOL and abs(primal - dual) < TOL
    return primal, mean_error, abs(primal - dual)


def best_block_bound(n):
    """Minimise the displayed block bound in the node, using exact qubit δ_k."""
    def bound(k):
        # dim U_(k-j,j) = k-2j+1 for j <= k/2. Sum the arithmetic series.
        rows = k // 2 + 1
        delta = log2(rows * (k + 2 - rows)) / k
        rounding = min(1.0, 2 * (k - 1) / (n - 1) + sqrt((k - 1) / (n + 1)))
        return delta + rounding + (n % k) / n

    return min((bound(k), k) for k in range(1, n))


def main():
    s = 4 / 5
    t = (1 - sqrt(1 - s * s)) / 2
    formation = -t * log2(t) - (1 - t) * log2(1 - t)
    levels = [*range(1, 9), 32, 128, 512]
    max_mean_error = max_duality_error = 0.0

    # Independently solve the N=3 level in its even subspace. If q is the
    # probability in the inner two occupations, its energy is 2q/9 and its
    # largest X-mean is 2q/3 + 2 sqrt(q(1-q)/3). The positive even vector
    # attains this maximum, also an upper bound for any state by Cauchy-Schwarz.
    exact_three = (1 + s - sqrt((1 - s) * (1 + 3 * s))) / 12

    print(f"s={s}, E_F={formation:.10f} bits per pair")
    print("  N       L_N^S          gap   block bound   k")
    for n in levels:
        value, mean_error, duality_error = least_yield(n, s)
        max_mean_error = max(max_mean_error, mean_error)
        max_duality_error = max(max_duality_error, duality_error)
        gap = formation - value
        assert value >= -TOL and gap >= -TOL
        if n == 3:
            assert abs(value - exact_three) < TOL
        if n == 1:
            print(f"{n:3}  {value:11.8f}  {gap:11.8f}             -   -")
        else:
            bound, k = best_block_bound(n)
            assert gap <= bound + TOL
            print(f"{n:3}  {value:11.8f}  {gap:11.8f}   {bound:11.8f}  {k:2}")
    print(f"max one-pair constraint error {max_mean_error:.3e}, "
          f"max energy difference between state and field {max_duality_error:.3e}")


if __name__ == "__main__":
    main()
