"""Part (C) of src/bk-steep/SPEC.md: D(t) >= 0 on [0,1] at the tie pair, for every integer m >= 47. Exact integer arithmetic.
Question and commands: certify.py. The hand steps (Lemmas 1 to 6) are written out in README.md, sections 4 to 6.

Notation: e = 1/m, el = (ln m)/m, ell = ln m, om = ln(1-1/m), w = 1-t, u = 1-q, b = u/(m-1), h = -q ln q - u ln u.
The three lemma functions take intervals for q, e, el, ell, so one code serves a single m and all m >= M at once.
"""
from fractions import Fraction as Fr
from enclose import I, ONE, Domain, ln, exp, sqrt, xlnx, PI2_3
from pairs import need_m, tie, c_of, F, crit


# ---- D itself, on a cell of t -----------------------------------------------------------------------------------------
class Cell:
    """Enclosure of D over t in [a,b], for one m and q in a (thin) interval, from the formula of the SPEC. Affine functions of t
    are enclosed by their values at the two ends."""

    def __init__(self, m, q):
        need_m(m, 47)
        self.m, self.K, self.q, self.u = m, m - 2, q, 1 - q
        self.b = self.u / (m - 1)
        sq, sb = sqrt(q), sqrt(self.b)
        self.p, self.c2, self.k1 = sq * sb, sq + sb, (sq - sb).sq()
        self.lm = ln(m)
        self.S = -xlnx(q) - xlnx(self.u) + self.u * ln(m - 1)
        self.gap = self.lm - self.S
        self.pk = PI2_3 / (self.K - 1)

    def D(self, a, b):
        """a < b are integers in units 2^-S. Uses sqrt x = (sqrt g + sqrt beta + sqrt(4 alpha + (sqrt g - sqrt beta)^2))/2,
        x y = P (README, Lemma 1)."""
        m, K = self.m, self.K
        ta, tb = I(a, a), I(b, b)
        aa, ab = (1 - ta) / m, (1 - tb) / m             # alpha at the ends (decreasing)
        ba, bb = ta * self.b, tb * self.b               # beta at the ends (increasing)
        hull = lambda x, y: I(min(x.lo, y.lo), max(x.hi, y.hi))
        in_ = hull(4 * aa + ta * self.k1, 4 * ab + tb * self.k1)
        sx = (sqrt(I(a, b)) * self.c2 + sqrt(in_)) / 2
        x = sx.sq()
        y = hull(ta * self.p - aa, tb * self.p - ab).sq() / x
        mu = I(max(ab.lo, ba.lo), max(aa.hi, bb.hi))
        nu = I(min(ab.lo, ba.lo), min(aa.hi, bb.hi))
        sm = hull(aa + ba, ab + bb)
        if nu.lo <= 0:
            r = I(0, (self.pk * mu).hi)
        else:
            rat = I((nu / mu).lo, min(ONE, (nu / mu).hi))
            r = self.pk * mu * exp(ln(rat) * K / 2)     # this is K r
        lin = hull(ta * self.gap, tb * self.gap) - self.lm
        return -xlnx(x) - xlnx(y) - K * (sm * ln(mu)) - 2 * K * nu - r + lin

    def positive(self, a, b, minwidth=1 << 40, maxcells=400000):
        """Certify D > 0 on [a,b] (rationals in (0,1)) by bisection: (verdict, cells, smallest certified lower bound)."""
        a, b = I.of(a).lo, I.of(b).hi
        st, n, least = [(a, b)], 0, None
        while st:
            l, h = st.pop()
            n += 1
            if h - l <= ONE // 16:
                v = self.D(l, h)
                if v.pos():
                    least = v.lo if least is None else min(least, v.lo)
                    continue
            if h - l <= minwidth or n > maxcells:
                return False, n, float(l / ONE)
            k = (l + h) // 2
            st += [(l, k), (k, h)]
        return True, n, least


# ---- the parameters of one m, or of all m >= M ------------------------------------------------------------------------
class Par:
    def __init__(self, q, e, el, ell):
        self.q, self.e, self.el, self.ell = q, e, el, ell
        self.u = u = 1 - q
        self.b = u * e / (1 - e)                        # u/(m-1)
        self.eta = PI2_3 * e.sq() / ((1 - e) * (1 - 3 * e))      # (pi^2/3)/((m-1)(m-3))
        self.h = -xlnx(q) - xlnx(u)
        self.ka = 1 / (1 - sqrt(self.b / q))            # kappa; Domain error if b >= q
        self.lu, self.lq = ln(u), ln(q)
        if not (q - 2 * self.ka * e).pos():             # condition (K): 2 kappa/m <= q
            raise Domain("2 kappa/m <= q is not certified")

    @staticmethod
    def one(m, q):
        need_m(m, 47)
        l = ln(m)
        return Par(q, I.of(Fr(1, m)), l / m, l)

    @staticmethod
    def beyond(M, q):
        """All m >= M: 1/m in [0,1/M], (ln m)/m in [0,(ln M)/M], and ell = ln M, a lower bound of ln m, used only where the
        expression is increasing in ln m."""
        need_m(M, 47)
        l = ln(M)
        return Par(q, I.of(0, Fr(1, M)), I(0, (l / M).hi), l)


def lemma_tail(p, w=None):
    """Lemma 3: D(t) >= (1-t) T for all t < 1 with alpha2 <= beta2. w = range of 1-t; by default [0, u m/(m-1)]."""
    if w is None:
        w = I(0, (p.u / (1 - p.e)).hi)
    e = p.e
    om = ln(1 - e)
    if not (1 + p.lq + p.ell + om - p.lu).pos():        # the bracket multiplying xi is positive (increasing in ln m)
        raise Domain("bracket of Lemma 3 not certified positive")
    br = e * (1 + p.lq + om - p.lu + w) + p.el
    return -p.lu - 1 + om + 4 * e - PI2_3 * e.sq() / (1 - 3 * e) - 2 * p.ka * br


def lemma_zero(p, C):
    """Lemma 5: D(t) >= t Z for 0 < t <= C/m. Increasing in ln m."""
    C = I.of(C)
    w = 1 - C * p.e
    if not (w - p.u * C * p.e / (1 - p.e)).pos():       # beta2 <= alpha2 at t = C/m
        raise Domain("beta2 <= alpha2 not certified at C/m")
    q, b = p.q, p.b
    s = sqrt(q) + sqrt(b)
    return (q * p.ell - p.h + 1 - 2 * (q + b) - 2 * sqrt(q * b) - C * (q.sq() + b.sq()) / (2 * w)
            - sqrt(C / w) * s * s * s / 2 - p.u * (2 + p.eta))


def lemma_mid_low(p, C):
    """Lemma 4 at t = C/m with tangent at w1 = 1: a lower bound for m E_1(C/m). Increasing in ln m."""
    C = I.of(C)
    w = 1 - C * p.e
    Y = C * p.q + 2 * p.ka * w
    return C * p.q * p.ell - xlnx(Y) + C * (p.u + (p.q - 2 * p.ka * p.e) * w) - C * (p.h + p.u * (2 + p.eta))


def lemma_mid(p, t, w1):
    """Lemma 4: E_{w1}(t)."""
    w = 1 - t
    X = t * p.q + 2 * p.ka * w * p.e
    return (-xlnx(X) + p.u * (1 - ln(w1) - w / w1) - (p.q - 2 * p.ka * p.e) * xlnx(w)
            - t * (p.h + p.u * (2 + p.eta)) - 2 * p.ka * w * p.el)


C0 = Fr(2)                                              # the zero lemma is used on (0, C0/m]
BREAKS = [Fr(2, 5), Fr(13, 20)]                         # Lemma 4 on [C0/m, 2/5], [2/5, 13/20], [13/20, 1/(1+u)]
TANG = [Fr(1), Fr(1, 2), Fr(1, 4)]                      # the tangent points w1 on the three pieces


def hand_argument(p, C=C0):
    """All inequalities that together give D >= 0 on [0,1]: name -> certified lower end."""
    v = {"zero": lemma_zero(p, C), "mid_C/m": lemma_mid_low(p, C), "tail": lemma_tail(p)}
    ends = [I.of(t) for t in BREAKS] + [1 / (1 + p.u)]
    v["mid_2/5_w1=1"] = lemma_mid(p, ends[0], TANG[0])
    for i in (1, 2):
        for t in (ends[i - 1], ends[i]):
            name = "2/5" if t is ends[0] else "13/20" if t is ends[1] else "1/(1+u)"
            v["mid_%s_w1=%s" % (name, TANG[i])] = lemma_mid(p, t, TANG[i])
    if not (I.of(C) * p.e - ends[0]).neg():
        raise Domain("C/m < 2/5 fails")
    return v


# ---- one m ----------------------------------------------------------------------------------------------------------
TA, TB = Fr(1), Fr(99, 100)                             # direct bisection on [TA/m, TB]


def one_m(m, q=None):
    """Certify D >= 0 on [0,1] for this m, at the enclosed tie pair (or at a given q, for the controls)."""
    need_m(m, 47)
    if q is None:
        a, b, _ = tie(m)
        q = I.of(a, b)
    else:
        q = I.of(q)
    p = Par.one(m, q)
    z = lemma_zero(p, TA)
    if not (I.of(TB) * p.b - I.of((1 - TB) / m)).pos():
        raise Domain("alpha2 <= beta2 not certified at t = 99/100")
    T = lemma_tail(p, I.of(0, 1 - TB))
    ok, n, least = Cell(m, q).positive(TA / m, TB)
    return {"ok": z.pos() and T.pos() and ok, "zero": z.dec(6)[0], "tail": T.dec(6)[0], "cells": n,
            "bulk_ok": ok, "bulk_least" if ok else "stuck_at_t": least / ONE if ok else least}


# ---- all m >= M ------------------------------------------------------------------------------------------------------
Q_HI = Fr(797, 1000)


def q_range(M):
    """Lemma 6: rationals p0 < q* < Q_HI for all real m >= M. Returns p0 or raises."""
    need_m(M, 47)
    G = lambda q: 2 * (-xlnx(q) - xlnx(1 - q)) - ln(q) * ln(1 - q)
    A = lambda q: -ln(1 - q) - 2 * q
    lM = ln(M)
    a, b = Fr(7, 10), Fr(796, 1000)                     # search for the largest p0 on a grid of 10^-4
    low = lambda p: (lM * A(I.of(p)) + G(I.of(p))).neg() and A(I.of(p)).neg() and (2 * (1 - p) + ln(p)).pos()
    if not low(a):
        raise Domain("no lower end for q*")
    while b - a > Fr(1, 10000):
        k = (a + b) / 2
        a, b = (k, b) if low(k) else (a, k)
    p0 = Fr(int(a * 10000), 10000)
    if not low(p0):
        raise Domain("lower end lost in rounding")
    q = I.of(Q_HI)
    e = I.of(0, Fr(1, M))
    el = I(0, (lM / M).hi)
    if not (A(q).pos() and (G(q) - (el + 2 * (1 - q) * e) / (1 - e)).pos()):
        raise Domain("no upper end for q*")
    return p0


def uniform(M, pieces=100):
    """Certify (C) and S(q*) < c* for all m >= M."""
    p0 = q_range(M)
    low, bad = {}, []
    for i in range(pieces):
        q = I.of(p0 + (Q_HI - p0) * Fr(i, pieces), p0 + (Q_HI - p0) * Fr(i + 1, pieces))
        for k, v in hand_argument(Par.beyond(M, q)).items():
            low[k] = min(low.get(k, v.lo), v.lo)
            if not v.pos():
                bad.append((i, k))
    sc = crit(p0, M)                                    # increasing in q and in m
    return {"M": M, "q_range": [str(p0), str(Q_HI)], "pieces": pieces, "ok": not bad and sc.pos(), "failed": bad[:10],
            "lower_bounds": {k: I(v, v).dec(6)[0] for k, v in low.items()}, "crit_at_p0": sc.dec(6)[0], "S<c": sc.pos()}
