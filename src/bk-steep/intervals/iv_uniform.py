"""Question (C), all m > M1 at once: is D(t) >= 0 on [0,1] for q = q*(m), every integer m > M1? Also S(q*) < c* for all of them.
Command: bin/light -- .venv/bin/python src/bk-steep/intervals/certify.py uniform --M1 1000 --out scratch/bk-steep-1/uniform.json

The hand steps are in README.md, steps 4 to 7. In short, with e = 1/m, l = (ln m)/m, zeta = m/(m-1), R = 1-t:
 U1  q*(m) lies in a fixed interval [q1, q2] for all m > M1 (signs of T at q1 and q2, uniformly in m).
 U2  0 < t <= T0: D/t is bounded below by elementary expressions in q, e, l, ln m (two cases, t m <= 2 and t m >= 2).
 U3  T0 <= t <= T1: D is evaluated with ln m cancelled by hand, for e in [0, 1/(M1+1)], l in [0, ln(M1+1)/(M1+1)], q in [q1, q2].
 U4  T1 <= t <= 1: D' < 0 on the same boxes, and D(1) = 0.
In U3 and U4 the variables e, l, q are treated as independent, which only enlarges the set of cases."""
from fractions import Fraction
from mpmath import mpf
from iv_core import I, iv, log, exp, sqrt, lo, hi, pos, neg, hull, clip, xlogx, check_m, DomainError

PI2_3 = iv.pi**2 / 3
T0, T1 = 1 / 16, 7 / 8
SLICES = 16
MAX_DEPTH = 25
Q2 = Fraction(797, 1000)


class Uniform:
    def __init__(self, M1):
        check_m(M1, 100)
        self.M1 = M1; n = I(M1 + 1)
        self.e = iv.mpf([mpf(0), hi(1 / n)])                    # 1/m
        self.l = iv.mpf([mpf(0), hi(log(n) / n)])               # ln m / m, decreasing for m > e
        self.re = iv.mpf([mpf(0), hi(sqrt(1 / n))])             # 1/sqrt m
        self.zeta = 1 / (1 - self.e)                            # m/(m-1)
        self.Lmin = lo(log(n))                                  # ln m >= Lmin

    # U1 ------------------------------------------------------------------------------------------------------------------------------
    def tie_sign(self, q):
        """-1 if T(q) < 0 for all m > M1, +1 if T(q) > 0 for all of them, 0 if not decided. q rational in (1/2,1)."""
        if not Fraction(1, 2) < q < 1: raise DomainError("q must lie in (1/2, 1)")
        Q = I(q); u = 1 - Q; N = I(self.M1)                     # m-1 >= M1
        lam = iv.mpf([mpf(0), hi(1 / N)])                       # ln(m/(m-1)) <= 1/(m-1)
        Lam_lam = iv.mpf([mpf(0), hi(log(N) / N)])              # ln(m-1) ln(m/(m-1)) <= ln(m-1)/(m-1)
        z = log(Q / u) / 2; kappa = -1 - log(Q * u) / 2
        slope = -2 * Q - log(u)
        rest = -Lam_lam + 1 + z**2 - 2 * z * (2 * Q - 1) - (kappa - lam)**2
        if neg(slope) and neg(slope * log(N) + rest): return -1
        if lo(slope) >= 0 and pos(slope * log(N) + rest): return 1
        return 0

    def q_interval(self, q2=Q2):
        """Fractions q1 < q* < q2 for all m > M1; q1 has four decimals and is found by search."""
        if self.tie_sign(q2) != 1: return None
        k = int(q2 * 10000)
        while k > 5000 and self.tie_sign(Fraction(k, 10000)) != -1: k -= 1
        return (Fraction(k, 10000), q2) if k > 5000 else None

    def gap_negative(self, Q):
        """S(q) - c(q) = ln(m-1) (u - 1/2) - q ln q - u ln u + 1 + ln(q u)/2 < 0 for all m > M1 and q in Q."""
        u = 1 - Q
        return neg(u - I(0.5)) and neg((u - I(0.5)) * log(I(self.M1)) - xlogx(Q) - xlogx(u) + 1 + log(Q * u) / 2)

    # U2 ------------------------------------------------------------------------------------------------------------------------------
    def small_t(self, Q, t0):
        """Lower bounds of D/t for 0 < t <= t0 on the two cases, and their first-case and second-case minimum."""
        if not 0 < t0 <= T0: raise DomainError("the hand argument needs 0 < t0 <= 1/16")
        e, u, L = self.e, 1 - Q, iv.mpf(self.Lmin)
        const = xlogx(Q) + xlogx(u) + (1 - 2 * e) * (1 - I(t0)) - 2 * u - e
        w = sqrt(Q * u * self.zeta) * self.re
        near = Q * L - (3 * Q + 2 * Q**2 + 4 * e + 4 * w) + const
        end1 = Q * L - (Q + 1) * log(2 + 2 * Q) + const
        inner = Q * I(t0) + 2 * e
        if not hi(inner) < 1: return None
        end2 = -Q * log(inner) - 2 * self.l / I(t0) + const
        return lo(near), lo(end1), lo(end2)

    # U3, U4 --------------------------------------------------------------------------------------------------------------------------
    def _pair(self, T, Q):
        """x, eta = m y, x - y, and p, p' (P = p/m), s'."""
        e, re, R, uz = self.e, self.re, 1 - T, (1 - Q) * self.zeta
        rq, rb = sqrt(Q), sqrt(uz)
        s = T * Q + e * (2 * R + T * uz)
        d = sqrt(T * (rq + rb * re)**2 * (4 * R * e + T * (rq - rb * re)**2))
        x = (s + d) / 2
        v = T * rq * rb - R * re; dv = rq * rb + re
        return x, clip(v**2 / x, 0, mpf('inf')), d, v**2, 2 * v * dv, Q + e * (uz - 2)

    def _power_hi(self, rho, minus):
        """Upper bound of rho^(K/2 - minus) for all K >= M1 - 1, rho in [0, 1]."""
        h = min(hi(rho), mpf(1))
        if h <= 0: return mpf(0)
        if h == 1: return mpf(1)
        return min(mpf(1), hi(exp(log(iv.mpf(h)) * (I(self.M1 - 1) / 2 - minus))))

    def D(self, T, Q):
        e, l, u, R = self.e, self.l, 1 - Q, 1 - T
        uz = u * self.zeta; tuz = T * uz
        x, eta, *_ = self._pair(T, Q)
        base = -xlogx(x) - e * xlogx(eta) + T * (xlogx(Q) + xlogx(u) + u * log(self.zeta)) + l * (eta - 2 * R - tuz)
        out = None
        for case in self._orders(R, tuz):
            mu, nu = (tuz, R) if case == "b" else (R, tuz)       # m times mu, nu
            if not pos(mu): return None
            Kr = PI2_3 * mu * iv.mpf([mpf(0), self._power_hi(nu / mu, 0)]) * e**2 / (1 - 3 * e)      # 1/(K-1) = e/(1-3e)
            v = base - (1 - 2 * e) * ((R + tuz) * log(mu) + 2 * nu) - Kr
            out = v if out is None else hull(out, v)
        return out

    @staticmethod
    def _orders(R, tuz):
        if hi(R) <= lo(tuz): return ["b"]
        if lo(R) >= hi(tuz): return ["a"]
        return ["a", "b"]

    def dD_right(self, T, Q):
        """D' where beta2 >= alpha2; None if that order is not certified on the box."""
        e, l, u, R = self.e, self.l, 1 - Q, 1 - T
        uz = u * self.zeta; tuz = T * uz
        if self._orders(R, tuz) != ["b"]: return None
        x, eta, d, p, dp, ds = self._pair(T, Q)
        if not (pos(eta) and pos(d)): return None
        dx = (x * ds - e * dp) / d; deta = (dp - eta * ds) / d
        rho = R / tuz; k1 = iv.mpf([mpf(0.5), hi(I(self.M1 - 1) / (2 * I(self.M1 - 2)))])      # (K/2)/(K-1), decreasing in K
        k0 = iv.mpf([mpf(0), mpf(0.5)])                                                         # (K/2-1)/(K-1)
        dKr = PI2_3 * e * (-k0 * iv.mpf([mpf(0), self._power_hi(rho, 0)]) * uz - k1 * iv.mpf([mpf(0), self._power_hi(rho, 1)]))
        return (-dx * (log(x) + 1) - e * deta * (log(eta) + 1) + xlogx(Q) + xlogx(u) + u * log(self.zeta) + l * (deta + 2 - uz)
                - (1 - 2 * e) * ((uz - 1) * log(tuz) + (R + tuz) / T - 2) - dKr)


def _sweep(l, h, ok):
    n, stack = 0, [(l, h, 0)]
    while stack:
        l, h, d = stack.pop(); n += 1
        if ok(I(l, h)): continue
        if d >= MAX_DEPTH: return False, n
        c = (l + h) / 2; stack += [(l, c, d + 1), (c, h, d + 1)]
    return True, n


def certify(M1, qbox=None, t0=T0, t1=T1, slices=SLICES):
    """dict with the verdict, the parts, q-interval and cell counts. A qbox given by hand is for controls only and is reported as such."""
    U = Uniform(M1)
    out = dict(M1=M1, t0=t0, t1=t1, slices=slices)
    box = U.q_interval() if qbox is None else qbox
    if box is None: return dict(out, verdict="undecided", failed="q-interval")
    out.update(q_interval=[str(box[0]), str(box[1])], q_interval_proved=qbox is None)
    step = (box[1] - box[0]) / slices
    qs = [I(box[0] + k * step, box[0] + (k + 1) * step) for k in range(slices)]
    parts = {"gap": all(U.gap_negative(q) for q in qs)}
    bounds = [U.small_t(q, t0) for q in qs]
    parts["small_t"] = all(b is not None and min(b) > 0 for b in bounds)
    out["small_t_bounds"] = [float(min(b[k] for b in bounds)) for k in range(3)] if all(bounds) else None
    cells = {}
    for name, l, h, ok in (("right", t1, 1.0, lambda T, q: (lambda g: g is not None and neg(g))(U.dD_right(T, q))),
                           ("middle", t0, t1, lambda T, q: (lambda g: g is not None and pos(g))(U.D(T, q)))):
        cells[name], parts[name] = 0, True
        for q in qs:
            v, n = _sweep(l, h, lambda T: ok(T, q)); cells[name] += n
            if not v: parts[name] = False; break
    out.update(parts=parts, cells=cells, verdict="certified" if all(parts.values()) else "undecided")
    return out
