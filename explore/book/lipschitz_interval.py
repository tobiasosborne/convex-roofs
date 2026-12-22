"""Question: does the constant log2(m)+1 in explore/book/lipschitz.md hold, with every number enclosed in an interval?
Command: bin/light -- .venv/bin/python explore/book/lipschitz_interval.py      (about 11 seconds)

Reduction (lipschitz.md, "One bit"): for fixed c the greatest value over p of  sum p_i (ln(1/p_i) - c)^2  is reached at
p = (q, (1-q)/(m-1), ...), the uniform vector included. So Lambda <= ln(2m) nats follows if, for some c and all q in [0,1],
    V(q) = q (-ln q - c)^2 + u (ln(m-1) - ln u - c)^2 <= (ln(2m))^2/4 ,   u = 1-q.                            (A)
(A) is checked for m = 2..74 (c is a decimal found by floating point; any c would do).
For m >= 75 the file proves (A) by hand for q <= 0.06, and for q >= 0.06 it is enough that
    q a^2 + u b^2 <= M0 (q a - u b),  a = ln(2/q), b = -ln u,  M0 = ln 150,  and  q a - u b > 0.             (B)
Every function is enclosed with mpmath's interval arithmetic (outward rounding) and the q-interval is bisected."""
import math
from mpmath import iv, mpf
iv.dps = 20
def xK2(lo, hi, K):
    """Upper bound of x (K - ln x)^2 on [lo, hi]; near 0 it is increasing as long as ln x <= K - 2."""
    if lo == 0:
        X = iv.mpf(hi)
        if not (iv.log(X)).b <= (K - 2).a: return None
        return (X * (K - iv.log(X))**2).b
    X = iv.mpf([lo, hi]); return (X * (K - iv.log(X))**2).b
def check(f, lo, hi, depth=0):
    """True if f(lo,hi) certifies the inequality on [lo,hi], after bisection. Points are dyadic, so 1-q is exact."""
    n, stack = 0, [(lo, hi, 0)]
    while stack:
        l, h, d = stack.pop(); n += 1
        if f(l, h): continue
        if d > 40: return False, n
        m = (l + h) / 2; stack += [(l, m, d+1), (m, h, d+1)]
    return True, n
def A(m, c):
    C, L, B = iv.mpf(c), iv.log(iv.mpf(m-1)), (iv.log(iv.mpf(2*m))**2/4).a
    def f(l, h):
        s, t = xK2(l, h, -C), xK2(1-h, 1-l, L - C)
        return s is not None and t is not None and iv.mpf(s) .b + iv.mpf(t).b < B
    return f
def Bf(l, h):
    M0 = iv.log(iv.mpf(150)); Q = iv.mpf([l, h]); a = iv.log(2/Q); ul, uh = 1-h, 1-l
    if ul == 0:                                   # u (-ln u)^k is increasing for u < e^-k
        if uh > 0.1: return False
        U = iv.mpf(uh); ub, ub2 = iv.mpf([0, (-U*iv.log(U)).b]), iv.mpf([0, (U*iv.log(U)**2).b])
    else:
        U = iv.mpf([ul, uh]); b = -iv.log(U); ub, ub2 = U*b, U*b**2
    den = Q*a - ub
    return den.a > 0 and (Q*a**2 + ub2 - M0*den).b <= 0
def best_c(m):
    q = lambda k: k/4000
    def V(c): return max([(math.log(m)-c)**2] + [q(k)*(-math.log(q(k))-c)**2 + (1-q(k))*(math.log((m-1)/(1-q(k)))-c)**2 for k in range(1, 4000)])
    lo, hi = -1.0, math.log(m)
    for _ in range(40):
        x, y = lo + (hi-lo)/3, hi - (hi-lo)/3
        if V(x) < V(y): hi = y
        else: lo = x
    return round((lo+hi)/2, 4)
if __name__ == "__main__":
    bad, tot = [], 0
    for m in range(2, 75):
        ok, n = check(A(m, best_c(m)), 0.0, 1.0); tot += n
        if not ok: bad.append(m)
    print("(A) m = 2..74:", "all certified" if not bad else f"FAILED {bad}", "with", tot, "intervals")
    ok, n = check(Bf, 0.0595703125, 1.0)          # 0.0595703125 = 61/1024 < 0.06
    print("(B) q in [0.0596, 1]:", "certified" if ok else "FAILED", "with", n, "intervals")
    # control for (A) only: at this c the inequality with ln 3 + 0.9 ln 2 is false, so the checker must refuse it
    C, L, B = iv.mpf(best_c(3)), iv.log(iv.mpf(2)), ((iv.log(iv.mpf(3))+iv.mpf('0.9')*iv.log(iv.mpf(2)))**2/4).a
    g = lambda l, h: (lambda s, t: s is not None and t is not None and s + t < B)(xK2(l, h, -C), xK2(1-h, 1-l, L-C))
    print("control, constant log2(3)+0.9 (must fail):", check(g, 0.0, 1.0)[0])
