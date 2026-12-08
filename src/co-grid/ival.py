"""Vectorised interval arithmetic on numpy float64 arrays (node co-grid).

Question: `grid.py` needs a rigorous lower bound on min_i (f(z_i) - Tr(W P_{z_i})) over grids
of 10^3..10^6 rays.  Exact Fractions are too slow there, so each quantity is carried as an
interval [lo, hi] of float64 arrays with outward rounding: after every IEEE operation (which is
correctly rounded to nearest, error <= 1/2 ulp) the lower end is moved one float down and the
upper end one float up (`numpy.nextafter`).  The enclosure is therefore rigorous for +, -, *, /
(division only by intervals of one sign), assuming IEEE-754 double arithmetic in numpy's
elementwise ufuncs (true on x86-64 and arm64).  No library functions (log, sqrt) are used.

Exact rational constants enter through `IA.const(Fraction)`, rounded outward.

Checks: test/co-grid/test_ival.py compares enclosures with exact Fraction results on random data.
Command: bin/light -- .venv/bin/pytest test/co-grid/test_ival.py
"""
from __future__ import annotations

from fractions import Fraction

import numpy as np

_NINF = -np.inf
_PINF = np.inf


def _down(x):
    return np.nextafter(x, _NINF)


def _up(x):
    return np.nextafter(x, _PINF)


def _flo(q: Fraction) -> float:
    f = float(q)
    if Fraction(f) > q:
        f = float(np.nextafter(f, _NINF))
    return f


def _fhi(q: Fraction) -> float:
    f = float(q)
    if Fraction(f) < q:
        f = float(np.nextafter(f, _PINF))
    return f


class IA:
    """Real interval array [lo, hi]."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        lo = np.asarray(lo, dtype=np.float64)
        hi = lo if hi is None else np.asarray(hi, dtype=np.float64)
        self.lo = lo
        self.hi = hi

    @staticmethod
    def exact(x):
        """Floats that are exact values (e.g. small integers)."""
        x = np.asarray(x, dtype=np.float64)
        return IA(x, x)

    @staticmethod
    def const(q) -> "IA":
        q = Fraction(q)
        return IA(np.float64(_flo(q)), np.float64(_fhi(q)))

    def __add__(self, o):
        o = _as_ia(o)
        return IA(_down(self.lo + o.lo), _up(self.hi + o.hi))

    __radd__ = __add__

    def __sub__(self, o):
        o = _as_ia(o)
        return IA(_down(self.lo - o.hi), _up(self.hi - o.lo))

    def __rsub__(self, o):
        return _as_ia(o) - self

    def __neg__(self):
        return IA(-self.hi, -self.lo)

    def __mul__(self, o):
        o = _as_ia(o)
        p1 = self.lo * o.lo
        p2 = self.lo * o.hi
        p3 = self.hi * o.lo
        p4 = self.hi * o.hi
        lo = np.minimum(np.minimum(p1, p2), np.minimum(p3, p4))
        hi = np.maximum(np.maximum(p1, p2), np.maximum(p3, p4))
        return IA(_down(lo), _up(hi))

    __rmul__ = __mul__

    def sq(self):
        """x^2, using that a square is nonnegative."""
        a = self.lo * self.lo
        b = self.hi * self.hi
        hi = _up(np.maximum(a, b))
        lo = _down(np.minimum(a, b))
        straddle = (self.lo <= 0) & (self.hi >= 0)
        lo = np.where(straddle, 0.0, np.maximum(lo, 0.0))
        return IA(lo, hi)

    def __truediv__(self, o):
        o = _as_ia(o)
        if not (np.all(o.lo > 0) or np.all(o.hi < 0)):
            raise ZeroDivisionError("interval division by an interval containing 0")
        q1 = self.lo / o.lo
        q2 = self.lo / o.hi
        q3 = self.hi / o.lo
        q4 = self.hi / o.hi
        lo = np.minimum(np.minimum(q1, q2), np.minimum(q3, q4))
        hi = np.maximum(np.maximum(q1, q2), np.maximum(q3, q4))
        return IA(_down(lo), _up(hi))

    def min_lo(self) -> float:
        return float(np.min(self.lo))

    def width(self):
        return self.hi - self.lo


def _as_ia(o) -> IA:
    if isinstance(o, IA):
        return o
    if isinstance(o, Fraction):
        return IA.const(o)
    if isinstance(o, int):
        return IA.const(Fraction(o))
    raise TypeError(f"cannot mix IA with {type(o)}; convert floats explicitly")


class CIA:
    """Complex interval array: real and imaginary parts as IA (a rectangle)."""

    __slots__ = ("re", "im")

    def __init__(self, re: IA, im: IA):
        self.re = re
        self.im = im

    @staticmethod
    def exact(z):
        z = np.asarray(z)
        return CIA(IA.exact(z.real), IA.exact(z.imag))

    @staticmethod
    def const(re: Fraction, im: Fraction = Fraction(0)) -> "CIA":
        return CIA(IA.const(re), IA.const(im))

    def __add__(self, o):
        return CIA(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return CIA(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        return CIA(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return CIA(self.re, -self.im)

    def abs2(self) -> IA:
        return self.re.sq() + self.im.sq()

    def is_const_zero(self) -> bool:
        return (
            np.all(self.re.lo == 0) and np.all(self.re.hi == 0) and np.all(self.im.lo == 0) and np.all(self.im.hi == 0)
        )
