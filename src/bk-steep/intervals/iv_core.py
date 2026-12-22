"""Question: none by itself; the interval arithmetic that iv_tie, iv_a, iv_c and iv_uniform share.
Command: none (imported). See certify.py.

mpmath's `iv` rounds +, -, *, /, sqrt outward. Its log and exp round the last bit of a value that was computed with guard bits, which is
faithful but not proved to be outward, so `log` and `exp` here widen the result by 2^(8-PREC) relative and 2^(8-PREC) absolute.
Endpoints are read exactly by `lo` and `hi`.
A comparison is true only if it holds for the worst endpoints; None or False always means "not certified"."""
from fractions import Fraction
from mpmath import iv, mp, mpf
from mpmath.libmp import to_rational

PREC = 90
iv.prec = PREC
mp.prec = 2 * PREC              # endpoints are passed around as mp numbers; at this precision they, -v and abs(v) are exact
_FUZZ = iv.mpf([-1, 1]) * iv.mpf(2) ** (8 - PREC)
ONE = iv.mpf(1)


class DomainError(ValueError):
    """The input is outside the domain in which the statement is defined."""


def I(lo, hi=None):
    """The interval [lo, hi]; ints, floats (taken exactly), Fractions, decimal strings and interval endpoints are accepted."""
    if hi is None:
        if isinstance(lo, Fraction):
            return iv.mpf(lo.numerator) / iv.mpf(lo.denominator)
        return iv.mpf(lo)
    return iv.mpf([I(lo).a, I(hi).b])


def lo(x):
    """The exact lower end. (mpf(x.a) would round it to mp.prec bits, to nearest, which is not outward.)"""
    if mp.prec < PREC: raise ArithmeticError("mp.prec is below the interval precision: -v and abs(v) of an endpoint would be rounded")
    return mp.make_mpf(x._mpi_[0])


def hi(x):
    if mp.prec < PREC: raise ArithmeticError("mp.prec is below the interval precision: -v and abs(v) of an endpoint would be rounded")
    return mp.make_mpf(x._mpi_[1])


def pos(x): return bool(lo(x) > 0)
def neg(x): return bool(hi(x) < 0)
def hull(x, y): return iv.mpf([min(lo(x), lo(y)), max(hi(x), hi(y))])
def clip(x, a, b):
    """x intersected with [a, b]; used only where the true value is known to lie in [a, b]."""
    return iv.mpf([max(lo(x), mpf(a)), min(hi(x), mpf(b))])


def log(x):
    if not lo(x) > 0:
        raise DomainError("log of an interval that is not positive")
    y = iv.log(x)
    return y + _FUZZ * (ONE + abs(y))


def exp(x):
    y = iv.exp(x)
    return y * (ONE + _FUZZ)


def sqrt(x):
    """Square root of a quantity known to be >= 0 (a negative lower end is rounding, and is cut at 0)."""
    return iv.sqrt(clip(x, 0, max(hi(x), mpf(0))))


INV_E_LO = mpf(0.3678)          # < 1/e


def xlogx(x):
    """x ln x for x >= 0, with 0 ln 0 = 0. On [0, 1/e] the function is decreasing; elsewhere plain interval evaluation."""
    if lo(x) < 0:
        x = clip(x, 0, hi(x))
    if hi(x) == 0:
        return iv.mpf(0)
    if hi(x) < INV_E_LO:
        low = iv.mpf(hi(x)); low = low * log(low)
        if lo(x) == 0:
            return iv.mpf([lo(low), mpf(0)])
        up = iv.mpf(lo(x)); up = up * log(up)
        return iv.mpf([lo(low), hi(up)])
    if lo(x) == 0:                       # x ln x >= -1/e > -0.3679, and it is at most max(0, end value)
        X = iv.mpf(hi(x))
        return iv.mpf([mpf(-0.3679), max(mpf(0), hi(X * log(X)))])
    return x * log(x)


def frac(x):
    """The exact rational value of an endpoint."""
    return Fraction(*(int(k) for k in to_rational(x._mpf_)))


def dec(x, digits=14):
    """[lower, upper] as decimal strings, rounded outward to `digits` places after the point."""
    s = 10 ** digits
    a, b = frac(lo(x)) * s, frac(hi(x)) * s
    lo_, hi_ = a.numerator // a.denominator, -((-b.numerator) // b.denominator)
    def show(n):
        sign, n = ("-" if n < 0 else ""), abs(n)
        return f"{sign}{n // s}.{n % s:0{digits}d}"
    return [show(lo_), show(hi_)]


def check_m(m, least, most=None):
    if isinstance(m, bool) or not isinstance(m, int):
        raise DomainError(f"m must be an integer, got {m!r}")
    if m < least or (most is not None and m > most):
        raise DomainError(f"m = {m} is outside the domain [{least}, {most if most is not None else 'infinity'})")
