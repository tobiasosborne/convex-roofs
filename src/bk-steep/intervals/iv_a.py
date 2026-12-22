"""Question (A): for m = 2..74, is there a rational c with V(q,c) <= (ln 2m)^2/4 for all q in [0,1]? And for q in [0.0596, 1],
a = ln(2/q), b = -ln(1-q), M0 = ln 150: is q a - u b > 0 and q a^2 + u b^2 <= M0 (q a - u b)?
Command: bin/light -- .venv/bin/python src/bk-steep/intervals/certify.py a --out scratch/bk-steep-1/a.json

Port of explore/book/lipschitz_interval.py: V is the sum of f(q; -c) and f(u; ln(m-1) - c) with f(x; k) = x (k - ln x)^2; each is enclosed on a cell
and the q-interval is bisected. Near x = 0, f(.; k) increases as long as ln x <= k - 2 (its derivative is (k - ln x)(k - ln x - 2)).
c = k/10000 is found by floating point; any c that passes is a proof."""
import math
from fractions import Fraction
from mpmath import mpf
from iv_core import I, iv, log, lo, hi, pos, check_m, DomainError

MAX_DEPTH = 40


def _f_upper(l, h, k):
    """Upper bound of x (k - ln x)^2 on [l, h], or None if not decided."""
    if l == 0:
        X = I(h); lx = log(X)
        return hi(X * (k - lx)**2) if hi(lx) <= lo(k - 2) else None
    X = I(l, h)
    return hi(X * (k - log(X))**2)


def _bisect(ok, l, h):
    """(True, cells) if ok(l, h) certifies every cell of a bisection of [l, h]. Ends are dyadic, so 1-l and 1-h are exact floats."""
    n, stack = 0, [(l, h, 0)]
    while stack:
        l, h, d = stack.pop(); n += 1
        if ok(l, h): continue
        if d >= MAX_DEPTH: return False, n
        c = (l + h) / 2; stack += [(l, c, d + 1), (c, h, d + 1)]
    return True, n


def centre(m):
    """A good c = k/10000 (floating point, ternary search of a convex function)."""
    L, N = math.log(m), m - 1
    def V(c): return max([(L - c)**2] + [q * (-math.log(q) - c)**2 + (1 - q) * (math.log(N / (1 - q)) - c)**2 for q in (k / 2000 for k in range(1, 2000))])
    a, b = -1.0, L
    for _ in range(40):
        x, y = a + (b - a) / 3, b - (b - a) / 3
        if V(x) < V(y): b = y
        else: a = x
    return Fraction(round((a + b) / 2 * 10000), 10000)


def first(m, c=None, constant=1):
    """Is V(q,c) <= ((ln m + constant*ln 2)/2)^2 on [0,1]? constant = 1 is (A). Returns (verdict, cells, c)."""
    check_m(m, 2)
    c = centre(m) if c is None else Fraction(c)
    C, Lam = I(c), log(I(m - 1)) if m > 2 else iv.mpf(0)
    bound = lo(((log(I(m)) + I(Fraction(constant)) * log(I(2))) / 2)**2)
    def ok(l, h):
        s = _f_upper(l, h, -C); t = _f_upper(1 - h, 1 - l, Lam - C)
        return s is not None and t is not None and hi(iv.mpf(s) + iv.mpf(t)) <= bound
    v, n = _bisect(ok, 0.0, 1.0)
    return v, n, c


LEFT = 61 / 1024                      # 0.0595703125 < 0.0596


def second(M0=150, left=LEFT):
    """The inequality for q in [left, 1], left dyadic. At q -> 1: u b and u b^2 increase in u for u < e^-2, and vanish at u = 0."""
    if not 0 < left < 1: raise DomainError("left end must lie in (0,1)")
    M = log(I(M0))
    def ok(l, h):
        Q = I(l, h); a = log(2 / Q); ul, uh = 1 - h, 1 - l
        if ul == 0:
            if uh > 0.13: return False
            U = I(uh); b = -log(U)
            ub, ub2 = iv.mpf([mpf(0), hi(U * b)]), iv.mpf([mpf(0), hi(U * b**2)])
        else:
            U = I(ul, uh); b = -log(U); ub, ub2 = U * b, U * b**2
        den = Q * a - ub
        return pos(den) and hi(Q * a**2 + ub2 - M * den) <= 0
    return _bisect(ok, left, 1.0)
