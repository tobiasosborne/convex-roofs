"""Exact-arithmetic checker for the bo-rate logical-qubit certificates.

Called by bin/light -- .venv/bin/python test/bo-rate/check_bo-rate.py.
This module reconstructs the compressed observables. It imports no solver code.
"""
from fractions import Fraction
from functools import lru_cache
from math import isqrt

GRID = 1 << 80


def ceil_ratio(x, y):
    return -((-x) // y)


def ln_from_atanh(num, den):
    """Enclose 2 atanh(num/den) on GRID for 0 <= num/den <= 1/3."""
    assert 0 <= 3 * num <= den
    lo, hi = GRID * num // den, ceil_ratio(GRID * num, den)
    square_lo, square_hi = lo * lo // GRID, ceil_ratio(hi * hi, GRID)
    total_lo = total_hi = 0
    for degree in range(1, 64, 2):
        total_lo += 2 * lo // degree
        total_hi += ceil_ratio(2 * hi, degree)
        lo = lo * square_lo // GRID
        hi = ceil_ratio(hi * square_hi, GRID)
    # The discarded tail is at most 2(1/3)^65/(1-1/9) < 1/GRID.
    return total_lo, total_hi + 1


LN_TWO = ln_from_atanh(1, 3)


@lru_cache(maxsize=300_000)
def log2_bounds(integer):
    """Floor and ceiling enclosures, measured in units of 1/GRID."""
    k = integer.bit_length() - 1
    base = 1 << k
    if integer == base:
        return k * GRID, k * GRID
    lo, hi = ln_from_atanh(integer - base, integer + base)
    return k * GRID + GRID * lo // LN_TWO[1], k * GRID + ceil_ratio(GRID * hi, LN_TWO[0])


def diagonal_bounds(n):
    lo, hi = [0] * (n + 1), [0] * (n + 1)
    # B_j=binom(n,j), f_j=B_j*(n-2j+1)/(n-j+1). All enclosures
    # stay on the binary grid without constructing exponentially large dimensions.
    type_lo = type_hi = 0
    for j in range(1, n // 2 + 1):
        den = n - j + 1
        new = n - 2*j + 1
        log_den = log2_bounds(den)
        log_j = log2_bounds(j)
        log_new = log2_bounds(new)
        type_lo += log_den[0] - log_j[1]
        type_hi += log_den[1] - log_j[0]
        dim_lo = type_lo + log_new[0] - log_den[1]
        dim_hi = type_hi + log_new[1] - log_den[0]
        # Old sectors have total weight B_(j-1)/B_j=j/den.
        lo[j] = lo[n-j] = (n * j * lo[j-1] + new * dim_lo) // (n * den)
        hi[j] = hi[n-j] = ceil_ratio(n * j * hi[j-1] + new * dim_hi, n * den)
    return lo, hi


def verify(n, target, field, intercept, vector):
    """Certify a dual affine bound and a feasible primal upper bound."""
    lo, hi = diagonal_bounds(n)
    b = field * GRID
    e = intercept * GRID
    assert b.denominator == e.denominator == 1
    b, e = int(b), int(e)
    pivot = lo[0] - e
    assert pivot > 0
    for i in range(1, n + 1):
        edge_squared = b * b * i * (n - i + 1)
        pivot = lo[i] - e - ceil_ratio(edge_squared, n * n * pivot)
        assert pivot > 0, (n, i, "dual positivity failed")

    assert len(vector) == n + 1 and all(isinstance(v, int) and v >= 0 for v in vector)
    assert vector == vector[::-1]
    mass = sum(v * v for v in vector)
    assert mass > 0 and 0 < target < 1
    energy = Fraction(sum(h * v * v for h, v in zip(hi, vector)), GRID * mass)
    spin_sum = sum(2 * vector[i-1] * vector[i] * isqrt(i * (n-i+1) * GRID**2)
                   for i in range(1, n + 1))
    spin_lo = Fraction(spin_sum, GRID * mass * n)
    # Above target, mix in the two fair poles (x=0), of cost zero.
    # Below target, mix in the +X condensate, of cost at most max(hi)/GRID.
    top = Fraction(max(hi), GRID)
    upper = min(top, energy + top * max(0, target - spin_lo) / (1 - target))
    lower = max(0, intercept + field * target)
    assert lower <= upper
    return Fraction(lower), upper
