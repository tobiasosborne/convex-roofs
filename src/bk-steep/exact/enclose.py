"""Enclosures of ln, exp, sqrt and pi in integer arithmetic (Python ints and Fractions only).
Question: none; this is the arithmetic under certify.py. Tests: bin/light -- .venv/bin/pytest test/bk-steep/test_exact.py

A closed interval is I(lo, hi): integers lo <= hi, standing for [lo/2^S, hi/2^S]. Every operation rounds outward:
`//` is the floor, `-((-a)//b)` the ceiling. No floating point occurs in this file.

ln.   For a rational n/d > 0: write n/d = 2^e * y with 1 <= y < 2, j = floor(128(y-1)), y = (1+j/128) z with
      1 <= z < 1+1/128.  ln z = 2 atanh(v), v = (z-1)/(z+1) in [0, 1/257).  atanh v = sum_{k odd} v^k/k; all terms are >= 0,
      so a truncated sum rounded down is a lower bound; what is left out after the last term v^k/k is at most
      v^(k+2)/((k+2)(1-v^2)) <= v^(k+2), as k+2 >= 3 and v <= 1/5.  ln 2 and the 128 table entries ln(1+j/128) use the same series
      with v <= 1/5 (ln 2 = ln(4/3) + ln(3/2)).
exp.  x = k ln 2 + r with |r| <= 1/2 (checked).  sum_{i<=N} r^i/i! by interval Horner; the rest is at most
      |r|^(N+1)/(N+1)! * 1/(1-|r|) <= 2 * 2^-(N+1) / (N+1)!.
sqrt. floor(sqrt(a)) = math.isqrt(a), exact.
pi.   Machin: pi = 16 atan(1/5) - 4 atan(1/239); the series alternate with decreasing terms, so consecutive partial sums
      (exact Fractions) enclose the value.
"""
from fractions import Fraction as Fr
from math import isqrt, factorial

S = 80
ONE = 1 << S


class Domain(ValueError):
    """Input outside the domain of validity."""


def _ceil(a, b):
    return -((-a) // b)


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        if lo > hi:
            raise Domain("empty interval")
        self.lo, self.hi = lo, hi

    @staticmethod
    def of(a, b=None):
        """Smallest I containing the rationals a <= b."""
        a = _rat(a)
        b = a if b is None else _rat(b)
        return I((a.numerator << S) // a.denominator, _ceil(b.numerator << S, b.denominator))

    def __add__(self, o):
        o = _coerce(o)
        return I(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        o = _coerce(o)
        return I(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return _coerce(o) - self

    def __mul__(self, o):
        if type(o) is int:                              # exact
            return I(self.lo * o, self.hi * o) if o >= 0 else I(self.hi * o, self.lo * o)
        o = _coerce(o)
        a, b, c, d = self.lo, self.hi, o.lo, o.hi
        if a >= 0 and c >= 0:
            return I((a * c) >> S, -((-(b * d)) >> S))
        p = (a * c, a * d, b * c, b * d)
        return I(min(p) >> S, -((-max(p)) >> S))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = _coerce(o)
        if o.lo <= 0:
            raise Domain("division by an interval that is not positive")
        a, b, c, d = self.lo, self.hi, o.lo, o.hi
        return I((a << S) // (d if a >= 0 else c), _ceil(b << S, c if b >= 0 else d))

    def __rtruediv__(self, o):
        return _coerce(o) / self

    def sq(self):
        a, b = self.lo, self.hi
        m = 0 if a <= 0 <= b else min(a * a, b * b)
        return I(m >> S, -((-max(a * a, b * b)) >> S))

    def meet(self, o):
        return I(max(self.lo, o.lo), min(self.hi, o.hi))

    def contains(self, x):
        x = _rat(x)
        return self.lo * x.denominator <= (x.numerator << S) <= self.hi * x.denominator

    def pos(self):                                      # certified > 0; an undecided sign gives False
        return self.lo > 0

    def neg(self):
        return self.hi < 0

    def fr(self):
        return Fr(self.lo, ONE), Fr(self.hi, ONE)

    def dec(self, n=12):
        """Decimal strings, rounded outward."""
        t = 10 ** n
        return [_dstr(self.lo * t // ONE, n), _dstr(_ceil(self.hi * t, ONE), n)]


def _dstr(k, n):
    s = str(abs(k)).rjust(n + 1, "0")
    return ("-" if k < 0 else "") + s[:-n] + "." + s[-n:]


def _rat(x):
    if isinstance(x, float) or not isinstance(x, (int, Fr)):
        raise Domain("only integers and Fractions are accepted, got %r" % (x,))
    return Fr(x)


def _coerce(x):
    return x if type(x) is I else I.of(x)


def _ln_series(a, b):
    """(lo, hi) for 2 atanh((a-b)/(a+b)), 1 <= a/b <= 3/2 (so v <= 1/5), units 2^-S."""
    n, d = a - b, a + b
    if n == 0:
        return 0, 0
    v = (n << S) // d
    V = v + 1
    v2, V2 = v * v >> S, (V * V >> S) + 1
    lo = hi = 0
    k = 1
    while True:
        lo += v // k
        hi += V // k + 1
        v = v * v2 >> S
        V = (V * V2 >> S) + 1
        k += 2
        if V <= 2 or k > 199:                           # V >= v^k, the first power left out
            break
    return 2 * lo, 2 * (hi + V)


_a, _b = _ln_series(4, 3), _ln_series(3, 2)
_L2 = (_a[0] + _b[0], _a[1] + _b[1])
LN2 = I(*_L2)
_TAB = []
for _j in range(128):
    if _j <= 64:
        _TAB.append(_ln_series(128 + _j, 128))
    else:                                               # ln(1+j/128) = ln(3/2) + ln((128+j)/192)
        _c = _ln_series(128 + _j, 192)
        _TAB.append((_b[0] + _c[0], _b[1] + _c[1]))


def _ln(n, d):
    if n <= 0 or d <= 0:
        raise Domain("ln needs a positive argument")
    e = n.bit_length() - d.bit_length()
    if e >= 0:
        d <<= e
    else:
        n <<= -e
    if n < d:
        n <<= 1
        e -= 1
    j = ((n - d) << 7) // d
    lo, hi = _ln_series(n << 7, d * (128 + j))
    t = _TAB[j]
    lo += t[0]
    hi += t[1]
    if e >= 0:
        return lo + e * _L2[0], hi + e * _L2[1]
    return lo + e * _L2[1], hi + e * _L2[0]


def ln(x):
    """ln of a positive rational or of a positive interval."""
    if type(x) is I:
        lo = _ln(x.lo, ONE)
        return I(lo[0], lo[1] if x.lo == x.hi else _ln(x.hi, ONE)[1])
    x = _rat(x)
    return I(*_ln(x.numerator, x.denominator))


def xlnx(x):
    """Range of z ln z on an interval in [0, oo), with 0 ln 0 = 0; decreasing on [0,1/e], increasing after."""
    if x.lo < 0:
        raise Domain("x ln x needs x >= 0")
    a = _zlnz(x.lo)
    b = a if x.lo == x.hi else _zlnz(x.hi)
    lo = min(a.lo, b.lo)
    if x.lo < _INVE.hi and x.hi > _INVE.lo:
        lo = min(lo, -_INVE.hi)
    return I(lo, max(a.hi, b.hi))


def _zlnz(n):
    return I(0, 0) if n == 0 else I(n, n) * I(*_ln(n, ONE))


_N = 24


def _exp_point(n):
    """Enclosure of exp(n/2^S) for an integer n."""
    k = (n + _L2[0] // 2) // _L2[0]
    r = I(n, n) - LN2 * k
    if not (2 * r.lo >= -ONE and 2 * r.hi <= ONE):
        raise Domain("exp: argument too large")
    s = I.of(1)
    for i in range(_N, 0, -1):
        s = 1 + s * r * I.of(Fr(1, i))
    t = _ceil(2 * ONE, factorial(_N + 1) << (_N + 1))
    lo, hi = s.lo - t, s.hi + t
    if k >= 0:
        return lo << k, hi << k
    return lo >> -k, -((-hi) >> -k)


def exp(x):
    x = _coerce(x)
    return I(max(0, _exp_point(x.lo)[0]), _exp_point(x.hi)[1])


def sqrt(x):
    x = _coerce(x)
    if x.lo < 0:
        raise Domain("sqrt needs a non-negative argument")
    h = isqrt(x.hi << S)
    return I(isqrt(x.lo << S), h + (h * h != x.hi << S))


def _atan_inv(k, terms):
    s = Fr(0)
    for i in range(terms):
        s += Fr((-1) ** i, (2 * i + 1) * k ** (2 * i + 1))
    nxt = s + Fr((-1) ** terms, (2 * terms + 1) * k ** (2 * terms + 1))
    return min(s, nxt), max(s, nxt)


_p, _q = _atan_inv(5, 22), _atan_inv(239, 8)
PI = I.of(16 * _p[0] - 4 * _q[1], 16 * _p[1] - 4 * _q[0])
PI2_3 = PI.sq() / 3
_INVE = exp(-1)
