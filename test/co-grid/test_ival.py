"""Interval arithmetic (src/co-grid/ival.py): every enclosure contains the exact Fraction value.

Command: bin/light -- .venv/bin/pytest test/co-grid/test_ival.py
"""
from fractions import Fraction

import numpy as np
import pytest

from ival import CIA, IA


def _contains(I, k, q):
    return Fraction(float(I.lo[k])) <= q <= Fraction(float(I.hi[k]))


def test_rational_expression_enclosed():
    rng = np.random.default_rng(3)
    a = rng.standard_normal(200)
    b = rng.standard_normal(200)
    c = rng.uniform(0.1, 3, 200)
    third = Fraction(1, 3)
    A, Bi, C = IA.exact(a), IA.exact(b), IA.exact(c)
    E = ((A * Bi - IA.const(third)) * A + Bi.sq()) / C - A
    for k in range(200):
        x, y, z = Fraction(a[k]), Fraction(b[k]), Fraction(c[k])
        exact = ((x * y - third) * x + y * y) / z - x
        assert _contains(E, k, exact)


def test_complex_abs2():
    rng = np.random.default_rng(4)
    z = rng.standard_normal(50) + 1j * rng.standard_normal(50)
    w = rng.standard_normal(50) + 1j * rng.standard_normal(50)
    P = (CIA.exact(z).conj() * CIA.exact(w)).abs2()
    for k in range(50):
        zr, zi, wr, wi = map(Fraction, (z[k].real, z[k].imag, w[k].real, w[k].imag))
        re = zr * wr + zi * wi
        im = zr * wi - zi * wr
        assert _contains(P, k, re * re + im * im)


def test_division_by_zero_interval_refused():
    with pytest.raises(ZeroDivisionError):
        IA.exact(np.array([1.0])) / IA(np.array([-1.0]), np.array([1.0]))
