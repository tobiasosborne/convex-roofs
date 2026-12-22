"""The tie pair, the critical pair, and parts (A), (B) of src/bk-steep/SPEC.md. Exact integer arithmetic (enclose.py).
Question: see certify.py, which has the commands. Hand steps: README.md, sections 1 to 3. Floats occur only in propose_c.

u = 1-q, L(q) = ln((m-1) q/u), d = L/2, c(q) = (1/2) ln((m-1)/(q u)) - 1, F(q) = V(q, c(q)) - (ln m - c(q))^2.
F is increasing on (1/2,1), and its zero is q*.  S(q) > c(q) iff L(q)(2q-1) < 2.
"""
import math
from fractions import Fraction as Fr
from functools import lru_cache
from enclose import I, S, ONE, Domain, ln, xlnx, sqrt, LN2

HALF = Fr(1, 2)


def need_m(m, least):
    if type(m) is not int or m < least:
        raise Domain("m must be an integer >= %d, got %r" % (least, m))


def c_of(q, m):
    """c with q u = (m-1) exp(-2c-2)."""
    return ln((m - 1) / (q * (1 - q))) / 2 - 1


def V(q, c, m):
    u = 1 - q
    return q * (-ln(q) - c).sq() + u * (ln((m - 1) / u) - c).sq()


def F(q, m):
    c = c_of(q, m)
    return V(q, c, m) - (ln(m) - c).sq()


def crit(q, m):
    """L(q)(2q-1) - 2: negative iff S(q) > c(q), zero at the maximum of the variance."""
    return ln((m - 1) * q / (1 - q)) * (2 * q - 1) - 2


def bracket(f, a, b, bits=48):
    """f increasing on [a,b]: rationals a < b with f(a) < 0 < f(b), both certified."""
    if not (f(a).neg() and f(b).pos()):
        raise Domain("no certified sign change on the starting interval")
    while b - a > Fr(1, 1 << bits):
        k = (a + b) / 2
        v = f(k)
        if v.neg():
            a = k
        elif v.pos():
            b = k
        else:
            break
    return a, b


TOP = 1 - Fr(1, 1024)


@lru_cache(None)
def tie(m, bits=48):
    """Rationals a < q* < b; enclosure of c*."""
    need_m(m, 3)
    a, b = bracket(lambda q: F(q, m), HALF, TOP, bits)
    return a, b, I(c_of(a, m).lo, c_of(b, m).hi)


def variance_max(m):
    """Enclosures of the q that maximises the variance and of max_q 2 sqrt(Var), Var = q u L^2."""
    need_m(m, 2)
    a, b = bracket(lambda q: crit(q, m), HALF, TOP, 60)
    val = lambda q: 2 * sqrt(q * (1 - q)) * ln((m - 1) * q / (1 - q))
    return a, b, I(max(val(a).lo, val(b).lo), val(I.of(a, b)).hi)


def part_b(m):
    """m <= 46: a rational p with F(p) > 0 and crit(p) < 0, so q* < p < q_crit and S(q*) > c*.
    m >= 47: F(p) < 0 and crit(p) > 0, so q* > p > q_crit and S(q*) < c*."""
    need_m(m, 3)
    a, b, _ = tie(m)
    x, y, _ = variance_max(m)
    p = ((a + b + x + y) / 4).limit_denominator(10 ** 6)
    f, k = F(p, m), crit(p, m)
    ok = (f.pos() and k.neg()) if m <= 46 else (f.neg() and k.pos())
    return {"witness": str(p), "F": f.dec(9), "crit": k.dec(9), "claim": "S>c" if m <= 46 else "S<c", "ok": ok}


# ---- (A) ------------------------------------------------------------------------------------------------------------
GRID = 40                                               # cells have endpoints k/2^40
SH = S - GRID


@lru_cache(maxsize=400000)
def _lng(k):
    return ln(I(k << SH, k << SH))


def _term(lo, hi, K):
    """Upper bound (units 2^-S) of x (K - ln x)^2 on x in [lo,hi]/2^40; None if not available.
    Derivative y(y-2) with y = K - ln x: increasing where y >= 2."""
    if hi == 0:
        return 0
    a = K - _lng(hi)
    h = I(hi << SH, hi << SH)
    if a.lo >= 2 * ONE:
        return (h * a.sq()).hi
    if lo == 0:
        return None
    b = K - _lng(lo)
    return (h * I(a.lo, b.hi).sq()).hi


def variance_bound(m, c, B, maxcells=200000):
    """Certify V(q,c) <= B (an interval; its lower end is used) for all q in [0,1]. Returns (verdict, cells)."""
    need_m(m, 2)
    C = I.of(c)
    K = ln(m - 1) - C
    st, n = [(0, 1 << GRID)], 0
    while st:
        l, h = st.pop()
        n += 1
        s, t = _term(l, h, -C), _term((1 << GRID) - h, (1 << GRID) - l, K)
        if s is not None and t is not None and s + t <= B.lo:
            continue
        if h - l <= 1 << 12 or n > maxcells:
            return False, n
        k = (l + h) // 2
        st += [(l, k), (k, h)]
    return True, n


def propose_c(m):
    """Floating point proposal for c in (A): ternary search on max_q V."""
    qs = [i / 2000 for i in range(1, 2000)]
    W = [(q, math.log(q), math.log((m - 1) / (1 - q))) for q in qs]
    v = lambda c: max(max(q * (a + c) ** 2 + (1 - q) * (b - c) ** 2 for q, a, b in W), (math.log(m) - c) ** 2)
    a, b = -1.0, math.log(m)
    for _ in range(28):
        x, y = a + (b - a) / 3, b - (b - a) / 3
        if v(x) < v(y):
            b = y
        else:
            a = x
    return Fr(round((a + b) / 2 * 1000), 1000)


def part_a(m):
    need_m(m, 2)
    if m > 74:
        raise Domain("(A) is stated for m = 2..74")
    c = propose_c(m)
    ok, n = variance_bound(m, c, ln(2 * m).sq() / 4)
    return {"c": str(c), "cells": n, "ok": ok}


def part_a2(q0=Fr(596, 10000), M=150):
    """q a - u b > 0 and q a^2 + u b^2 <= ln(M) (q a - u b) on [q0,1], a = ln(2/q), b = -ln u.
    On a cell: a between its values at the ends; u b and u b^2 bounded by u_max times the largest b, and when u = 0 is
    in the cell by their values at u_max, both being increasing in u for b >= 2."""
    M0 = ln(M)
    top = 1 << GRID
    st, n = [((q0.numerator << GRID) // q0.denominator, top)], 0
    while st:
        l, h = st.pop()
        n += 1
        a = I((LN2 - _lng(h)).lo, (LN2 - _lng(l)).hi)
        ql, qh, um = I(l << SH, l << SH), I(h << SH, h << SH), I((top - l) << SH, (top - l) << SH)
        if h == top:
            b = -_lng(top - l)
            good = b.lo >= 2 * ONE
        else:
            b, good = -_lng(top - h), True
        if good:
            den = ql * I(a.lo, a.lo) - um * b
            if den.pos() and (M0 * den - qh * I(a.hi, a.hi).sq() - um * b.sq()).lo >= 0:
                continue
        if h - l <= 1 << 12:
            return {"q0": str(q0), "M0": "ln %d" % M, "cells": n, "ok": False, "stuck_at": l / top}
        k = (l + h) // 2
        st += [(l, k), (k, h)]
    return {"q0": str(q0), "M0": "ln %d" % M, "cells": n, "ok": True}
