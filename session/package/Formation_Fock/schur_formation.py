"""Certified Schur-multiplicity lower bounds on E_F for a rank-two Bell mixture.

Target in the |00>, |11> basis is [[1/2, 3/10], [3/10, 1/2]].
The symmetric support has N+1 occupation states. NumPy/SciPy propose a dual
field and eigenvalue. Integer arithmetic verifies the lower bound.
"""
import argparse
from fractions import Fraction
from functools import lru_cache

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar


SCALE = 1 << 80
LOG_SCALE = 1 << 12


@lru_cache(maxsize=16384)
def mantissa_log_lower(mantissa):
    return (mantissa**LOG_SCALE).bit_length() - 1


def integer_log_lower(value):
    """Integer no greater than LOG_SCALE * log2(value)."""
    shift = max(0, value.bit_length() - 13)
    return LOG_SCALE * shift + mantissa_log_lower(value >> shift)


def diagonal_lower(N):
    """Dyadic lower bounds on the exact Schur observable in the occupation basis."""
    diagonal = [0] * (N + 1)
    choose = 1
    prev_choose = 0
    weighted_sum = 0
    for j in range(N // 2 + 1):
        dim = choose - prev_choose
        weighted_sum += dim * integer_log_lower(dim)
        entry = SCALE * weighted_sum // (choose * N * LOG_SCALE)
        diagonal[j] = diagonal[N - j] = entry
        prev_choose, choose = choose, choose * (N - j) // (j + 1)
    return diagonal


def positive_shift(diagonal, N, b, e):
    """Check lower positivity pivots of D-bX-eI in units 1/SCALE."""
    pivot = diagonal[0] - e
    for j in range(1, N + 1):
        if pivot <= 0:
            return False
        numerator = b * b * j * (N - j + 1)
        denominator = N * N * pivot
        upper_quotient = (numerator + denominator - 1) // denominator
        pivot = diagonal[j] - e - upper_quotient
    return pivot > 0


def certified_level(N):
    if N < 1:
        raise ValueError("N must be positive")
    diagonal = diagonal_lower(N)
    d = np.asarray([v / SCALE for v in diagonal])
    j = np.arange(1, N + 1, dtype=float)
    x = np.sqrt(j * (N - j + 1)) / N

    def ground(field):
        return eigh_tridiagonal(d, -field * x, eigvals_only=True,
                                select='i', select_range=(0, 0), lapack_driver='stebz')[0]

    fit = minimize_scalar(lambda field: -(0.6 * field + ground(field)),
                          bounds=(0, 3), method='bounded', options={'xatol': 1e-11})
    b = round(float(fit.x) * (1 << 35)) * (SCALE >> 35)
    approximate = float(ground(b / SCALE))
    margin = 1e-11
    while True:
        e = int(np.floor((approximate - margin) * SCALE))
        if positive_shift(diagonal, N, b, e):
            return max(Fraction(0), Fraction(3*b + 5*e, 5*SCALE))
        margin *= 2


def rounded_down(x, digits):
    return x.numerator * 10**digits // x.denominator


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='*', type=int, default=[8, 32, 128, 512, 2048])
    args = parser.parse_args()
    print('bosons   certified lower bound (ebits, rounded down)')
    for n in args.orders:
        scaled = rounded_down(certified_level(n), 8)
        whole, frac = divmod(scaled, 10**8)
        print(f'{n:6d}   {whole}.{frac:08d}')
