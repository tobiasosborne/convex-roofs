"""Question (C), one m: is D(t) >= 0 on [0,1] for q = q*(m)?   (D as in src/bk-steep/SPEC.md)
Command: bin/light -- .venv/bin/python src/bk-steep/intervals/certify.py c --from 47 --to 200 --out scratch/bk-steep-1/c1.json

Every quantity is enclosed for all q in the enclosure of q*. D(0) = D(1) = 0 for EVERY q (S is taken at the same q), so
    D' > 0 on [0, t0]   gives D > 0 on (0, t0],      D' < 0 on [t1, 1]   gives D > 0 on [t1, 1),
and on [t0, t1] D > 0 is shown cell by cell with D(t) >= D(centre) - radius * max |D'|. D is C^1 except at alpha2 = beta2, where it is
continuous and has one-sided derivatives; a cell in which the order of alpha2 and beta2 is not decided uses the hull of both formulas.

Formulas (README.md, step 3). w = sqrt(q u/(m-1)), p = t w - (1-t)/m, so P = p^2 and P' = 2 p p', p' = w + 1/m; s' = q + u/(m-1) - 2/m;
    (x-y)^2 = s^2 - 4P = t (sqrt q + sqrt(u/(m-1)))^2 * (4(1-t)/m + t (sqrt q - sqrt(u/(m-1)))^2).
With F = -x ln x - y ln y:  F' = -s' - A s' + B P',  A = (x ln x - y ln y)/(x-y),  B = (ln x - ln y)/(x-y).
With Z = (x-y)/s:  A = ln(s/2) + h(Z), h(Z) = 1 - sum_k Z^2k/(2k(2k+1)) decreasing;  B = (2/s) k(Z), k(Z) = atanh(Z)/Z increasing.
Where Z is near 1:  B P' = 4 p' p ln(x/|p|)/(x-y), and v ln(x/v) increases in v for v < x/e."""
import math
from mpmath import mpf
from iv_core import I, iv, log, exp, sqrt, lo, hi, pos, neg, hull, clip, xlogx, check_m, DomainError
from iv_tie import tie, S

MAX_DEPTH = 30
MAX_CELLS = 40000
PI2_3 = iv.pi**2 / 3


def _k(z):
    """atanh(z)/z at a point interval 0 <= z < 1."""
    if hi(z) < 1e-3:
        z2 = z**2
        return iv.mpf([lo(1 + z2 / 3), hi(1 + z2 / 3 + z2**2 / (5 * (1 - z2)))])
    return log((1 + z) / (1 - z)) / (2 * z)


def _h(z):
    """((1+z) ln(1+z) - (1-z) ln(1-z))/(2z) at a point interval 0 <= z < 1."""
    if hi(z) < 1e-3:
        z2 = z**2
        return iv.mpf([lo(1 - z2 / 6 - z2**2 / (20 * (1 - z2))), hi(1 - z2 / 6)])
    return ((1 + z) * log(1 + z) - (1 - z) * log(1 - z)) / (2 * z)


def _increasing(f, z): return iv.mpf([lo(f(iv.mpf(lo(z)))), hi(f(iv.mpf(hi(z))))])
def _decreasing(f, z): return iv.mpf([lo(f(iv.mpf(hi(z)))), hi(f(iv.mpf(lo(z))))])


def _signed_v_log(p, x):
    """Enclosure of p ln(x/|p|) for p in an interval (value 0 at p = 0), or None if |p| < x/e is not decided."""
    top = max(abs(lo(p)), abs(hi(p)))
    if not top < lo(x) * mpf(0.3678): return None
    def g(v, X): return iv.mpf(0) if v == 0 else iv.mpf(v) * log(X / iv.mpf(v))
    def G(v, side):                                   # increasing in v (for v < x/e) and in x
        return lo(g(v, iv.mpf(lo(x)))) if side < 0 else hi(g(v, iv.mpf(hi(x))))
    low = G(lo(p), -1) if lo(p) >= 0 else -G(-lo(p), 1)
    up = G(hi(p), 1) if hi(p) >= 0 else -G(-hi(p), -1)
    return iv.mpf([low, up])


class OneM:
    """D and D' for one integer m and an interval q."""

    def __init__(self, m, q):
        check_m(m, 4)                                  # K(K-1) > 0 needs K = m-2 >= 2
        if not (lo(q) > 0.5 and hi(q) < 1): raise DomainError("q must lie in (1/2, 1)")
        self.m, self.K, self.q, self.u = m, m - 2, q, 1 - q
        self.L, self.Sq = log(I(m)), S(m, q)
        self.e, self.b1 = 1 / I(m), self.u / (m - 1)
        rq, rb = sqrt(q), sqrt(self.b1)
        self.w, self.plus, self.minus = rq * rb, (rq + rb)**2, (rq - rb)**2
        self.ds, self.dp = q + self.b1 - 2 * self.e, self.w + self.e
        self.rc = PI2_3 / (self.K * (self.K - 1))

    def _pair(self, T):
        """s, p, x - y, x, y, Z"""
        R = 1 - T
        s = 2 * self.e + T * self.ds
        p = T * self.dp - self.e
        d = sqrt(T * self.plus * (4 * R * self.e + T * self.minus))
        x = (s + d) / 2
        return s, p, d, x, clip(p**2 / x, 0, hi(x)), clip(d / s, 0, 1)

    def _power(self, ratio, k2):
        """ratio^(k2/2) for ratio known to lie in [0,1], k2 > 0 an integer."""
        ratio = clip(ratio, 0, 1)
        f = lambda v: iv.mpf(0) if v == 0 else exp(log(iv.mpf(v)) * k2 / 2)
        return iv.mpf([max(lo(f(lo(ratio))), mpf(0)), min(hi(f(hi(ratio))), mpf(1))])

    def _orders(self, T):
        """The possible (mu, mu', nu, nu') on the cell."""
        a, b = (1 - T) * self.e, T * self.b1
        A, B = (a, -self.e, b, self.b1), (b, self.b1, a, -self.e)
        gap = self.e - T * (self.e + self.b1)          # alpha2 - beta2
        return [A] if lo(gap) >= 0 else [B] if hi(gap) <= 0 else [A, B]

    def D(self, T):
        s, p, d, x, y, Z = self._pair(T)
        F = -xlogx(x) - xlogx(y)
        a, b = (1 - T) * self.e, T * self.b1
        out = None
        for mu, _, nu, _ in self._orders(T):
            if not pos(mu): return None
            r = self.rc * mu * self._power(nu / mu, self.K)
            v = F - self.K * ((a + b) * log(mu) + 2 * nu + r) - (1 - T) * self.L - T * self.Sq
            out = v if out is None else hull(out, v)
        return out

    def dF(self, T):
        s, p, d, x, y, Z = self._pair(T)
        if hi(Z) < 0.9:
            A = log(s / 2) + _decreasing(_h, Z)
            BP = 2 / s * _increasing(_k, Z) * 2 * p * self.dp
        elif lo(Z) > 0.3:
            g = _signed_v_log(p, x)
            if g is None: return None
            A = (xlogx(x) - xlogx(y)) / d
            BP = 4 * self.dp * g / d
        else:
            return None
        return -self.ds - A * self.ds + BP

    def dD(self, T):
        dF = self.dF(T)
        if dF is None: return None
        a, b, K = (1 - T) * self.e, T * self.b1, self.K
        out = None
        for mu, dmu, nu, dnu in self._orders(T):
            if not pos(mu): return None
            rho = nu / mu
            dr = self.rc * (self._power(rho, K) * dmu * (2 - K) / 2 + self._power(rho, K - 2) * dnu * K / 2)
            v = dF - K * ((self.b1 - self.e) * log(mu) + (a + b) * dmu / mu + 2 * dnu + dr) + self.L - self.Sq
            out = v if out is None else hull(out, v)
        return out


def _sweep(l, h, test, cells):
    """Bisect [l, h]; test(l, h) returns 1 (cell certified), -1 (statement false somewhere in the cell) or 0 (split)."""
    stack = [(l, h, 0)]
    while stack:
        l, h, d = stack.pop(); cells[0] += 1
        v = test(l, h)
        if v == 1: continue
        if v == -1: return "refuted"
        if d >= MAX_DEPTH or cells[0] > MAX_CELLS: return "undecided"
        c = (l + h) / 2; stack += [(c, h, d + 1), (l, c, d + 1)]
    return "certified"


def certify_curve(f, t0, t1):
    """f has D(T), dD(T), and D(0) = D(1) = 0 exactly. Verdict and cell counts for D >= 0 on [0,1]; t0 < t1 dyadic."""
    def left(l, h):
        g = f.dD(I(l, h))
        if g is None: return 0
        return 1 if pos(g) else -1 if l == 0 and neg(g) else 0
    def right(l, h):
        g = f.dD(I(l, h))
        if g is None: return 0
        return 1 if neg(g) else -1 if h == 1 and pos(g) else 0
    def middle(l, h):
        c = (l + h) / 2; v = f.D(I(c))
        if v is not None and neg(v): return -1
        if v is None or not pos(v): return 0
        g = f.dD(I(l, h))
        if g is None: return 0
        big = max(abs(lo(g)), abs(hi(g)))
        return 1 if pos(v - iv.mpf(big) * (I(h) - I(l)) / 2) else 0
    end = f.dD(I(1))
    if end is not None and pos(end): return "refuted", {"right": 1}       # D(1) = 0 and D'(1) > 0: D < 0 just below t = 1
    out = {}
    for name, l, h, test in (("right", t1, 1.0, right), ("left", 0.0, t0, left), ("middle", t0, t1, middle)):
        cells = [0]; out[name] = (_sweep(l, h, test, cells), cells[0])
        if out[name][0] != "certified": break
    verdicts = [v for v, _ in out.values()]
    verdict = "certified" if verdicts == ["certified"] * 3 else verdicts[-1]
    return verdict, {k: n for k, (_, n) in out.items()}


T0, T1 = 1 / 16, 15 / 16


def certify(m, q=None, t0=T0, t1=T1):
    """(verdict, cells) for (C) at this m; q defaults to the certified enclosure of q*."""
    check_m(m, 4)
    if q is None: q, _ = tie(m)
    return certify_curve(OneM(m, q), t0, t1)
