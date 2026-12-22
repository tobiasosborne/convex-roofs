"""Exact failure of finite-N monotonicity at N = 3 (node bo-locc), and a second reading of the proof
proposed for every N >= 3 in reviews/bo-locc.md (Major 3).

Question 1.  rho = (2/3)|00><00| + (1/3)|psi><psi|, psi = (|01>+|10>)/sqrt 2; Alice measures with
  k_0 = diag(t, 1), k_1 = diag(sqrt(1-t^2), 0), t^2 = 1/3.  Is L_3^S(rho) = 0 and
  sum_x p_x L_3^S(rho_x) = 1/108, exactly?
  Arithmetic: numbers a + b sqrt 3 with a, b rational (class Q3); no floating point.  Method: the full
  64-dimensional space of three pairs, M_3 = (I - S_A)/3 with S_A the symmetriser of Alice's three
  qubits (f = 1 for type (3), f = 2 for type (2,1), so log2 f = 0, 1).  Upper bounds: explicit bosonic
  states whose marginal is computed.  Lower bound on L_3^S(rho_0): an explicit Hermitian W on the
  support V' of rho_0 with M_3 - (W_1+W_2+W_3) >= 0 on Sym^3 V', so tr(M_3 Gamma) >= 3 tr(W rho_0) for
  every feasible Gamma.
Question 2.  The steps of the proposed proof, in rational arithmetic at rational t:
  (a) N = 3: b = (0, 0, 2 tau/9, 2 tau/3), tau = t^2/(1+t^2)^2, and the excess (2/27) t^2(1-t^2)/(1+t^2)^2.
  (b) N = 3..6: on the occupation vector |n> of Sym^N span{|00>, chi} the weight of Alice's type
      (N-1,1) with one 1 in Alice's word is n t^(2(n-1))/(1+t^2)^n * (n-1)/N (a closed form found in
      this second reading; positive exactly for n >= 2).
  (c) N w > 1 for N = 3..40 on a grid of t.
Imports nothing from src/, scratch/ or the other files of test/bo-locc.

Command (from the repository root; a few seconds):
  bin/light -- .venv/bin/python -B test/bo-locc/exact_n3.py [--write]
Prints; with --write also writes runs/bo-locc/exact_n3.txt.
"""
import argparse
import subprocess
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb

OUT = []


def out(s=""):
    print(s, flush=True)
    OUT.append(s)


class Q3:
    """a + b sqrt 3, a and b rational."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q3) else Q3(x)

    def __add__(self, o):
        o = Q3.of(o)
        return Q3(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-Q3.of(o))

    def __rsub__(self, o):
        return Q3.of(o) + (-self)

    def __mul__(self, o):
        o = Q3.of(o)
        return Q3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def __truediv__(self, c):                 # by a rational number only
        return Q3(self.a / Fr(c), self.b / Fr(c))

    def __eq__(self, o):
        o = Q3.of(o)
        return self.a == o.a and self.b == o.b

    def rational(self):
        assert self.b == 0
        return self.a

    def __repr__(self):
        return str(self.a) if self.b == 0 else f"({self.a}+{self.b}r3)"


# ---- vectors on N pairs: dict {(word of pairs)} -> amplitude; a pair is (a, b), a Alice, b Bob ----
def tensor(vs):
    r = {(): 1}
    for v in vs:
        r = {k + (p,): x * y for k, x in r.items() for p, y in v.items()}
    return r


def add(u, v):
    r = dict(u)
    for k, x in v.items():
        r[k] = r.get(k, 0) + x
    return r


def dot(u, v):          # all amplitudes here are real
    return sum((x * v[k] for k, x in u.items() if k in v), 0 * Fr(1))


def occupation(phi0, phi1, N, n):
    """Unnormalised occupation vector: sum over the n-subsets of pairs in phi1, the others in phi0."""
    r = {}
    for S in combinations(range(N), n):
        r = add(r, tensor([phi1 if i in S else phi0 for i in range(N)]))
    return r


def sym_alice(v, N):
    """Symmetriser of Alice's N qubits applied to v (Bob's word untouched)."""
    perms = list(permutations(range(N)))
    r = {}
    for w, x in v.items():
        for p in perms:
            u = tuple((w[p[i]][0], w[i][1]) for i in range(N))
            r[u] = r.get(u, 0) + x * Fr(1, len(perms))
    return r


def M3(v):
    s = sym_alice(v, 3)
    return {k: (v.get(k, 0) - s.get(k, 0)) * Fr(1, 3) for k in set(v) | set(s)}


PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def marginal(v, N):
    """Unnormalised density matrix of each pair; checks that all pairs agree; returns pair 1's."""
    res = []
    for i in range(N):
        rows = {}
        for w, x in v.items():
            rows.setdefault(w[:i] + w[i + 1:], {})[w[i]] = x
        m = {(p, q): sum((r.get(p, 0) * r.get(q, 0) for r in rows.values()), 0 * Fr(1))
             for p in PAIRS for q in PAIRS}
        res.append(m)
    assert all(m[k] == res[0][k] for m in res for k in m)
    return res[0]


def outer(v, c=1):
    return {(p, q): v.get(p, 0) * v.get(q, 0) * c for p in PAIRS for q in PAIRS}


def madd(*ms):
    return {k: sum((m[k] for m in ms), 0 * Fr(1)) for k in ms[0]}


def meq(m1, m2):
    return all(Q3.of(m1[k]) == Q3.of(m2[k]) for k in m1)


def trace(m):
    return sum((m[(p, p)] for p in PAIRS), 0 * Fr(1))


def filt(d, m):
    """(diag(d) x I) m (diag(d) x I)."""
    return {(p, q): d[p[0]] * m[(p, q)] * d[q[0]] for p, q in m}


def question1():
    t = Q3(0, Fr(1, 3))                       # 1/sqrt 3
    assert t * t == Fr(1, 3)
    out("[1] N = 3, t^2 = 1/3, exact arithmetic in a + b sqrt 3")
    e00 = {(0, 0): Fr(1)}
    psi = {(0, 1): Fr(1), (1, 0): Fr(1)}      # norm^2 = 2
    rho = madd(outer(e00, Fr(2, 3)), outer(psi, Fr(1, 6)))
    assert trace(rho) == 1
    # rho has level 0
    Psi = occupation(e00, psi, 3, 1)
    nn = dot(Psi, Psi)
    mg = {k: x / nn for k, x in marginal(Psi, 3).items()}
    y = dot(Psi, M3(Psi)) / nn
    assert meq(mg, rho) and y == 0
    out(f"    state sum_i psi_i |00> |00>: marginal == rho: {meq(mg, rho)}; yield = {y};  so L_3^S(rho) = 0")
    # the measurement; k_1 = sqrt(1-t^2) |0><0| enters only through its square 1-t^2
    q1 = 1 - Fr(1, 3)
    assert t * t + q1 == 1                    # completeness: diag(t^2 + (1-t^2), 1 + 0) = I
    r0 = filt((t, Q3(1)), rho)
    r1 = {k: q1 * x for k, x in filt((1, 0), rho).items()}
    p0, p1 = Q3.of(trace(r0)).rational(), Q3.of(trace(r1)).rational()
    assert p0 + p1 == 1
    rho0 = {k: x * (1 / p0) for k, x in r0.items()}
    rho1 = {k: x * (1 / p1) for k, x in r1.items()}
    chi = {(0, 1): t, (1, 0): Q3(1)}          # norm^2 = 1 + t^2
    c2 = Q3.of(sum((x * x for x in chi.values()), Q3(0))).rational()
    w = Fr(1, 2)
    assert meq(rho0, madd(outer(e00, 1 - w), outer(chi, w / c2)))
    out(f"    p_0 = {p0}, p_1 = {p1}; rho_0 = (1-w)|00><00| + w chi chi^T with w = {w}, N w = {3 * w}")
    # outcome 1: a mixture of the products |00>, |01>
    assert all(x == 0 for (p, q), x in rho1.items() if p != q or p[0] == 1)
    prod_yield = [dot(tensor([{p: Fr(1)}] * 3), M3(tensor([{p: Fr(1)}] * 3))) for p in PAIRS[:2]]
    assert prod_yield == [0, 0]
    out(f"    rho_1 is diagonal on |00>, |01>; yields of |00>^3 and |01>^3: {[str(x) for x in prod_yield]};  so L_3^S(rho_1) = 0")
    # M_3 on Sym^3 span{|00>, chi}
    V = [occupation(e00, chi, 3, n) for n in range(4)]
    nrm = [Q3.of(dot(v, v)).rational() for v in V]
    MV = [M3(v) for v in V]
    assert all(dot(V[i], MV[j]) == 0 and dot(V[i], V[j]) == 0 for i in range(4) for j in range(4) if i != j)
    b = [Q3.of(dot(V[n], MV[n])).rational() / nrm[n] for n in range(4)]
    out(f"    M_3 on Sym^3 span{{|00>, chi}} is diagonal in the occupation basis; b_0..b_3 = {[str(x) for x in b]}")
    # upper bound: (|1><1| + |2><2|)/2
    mg = madd(*[{k: x / nrm[n] * Fr(1, 2) for k, x in marginal(V[n], 3).items()} for n in (1, 2)])
    up = (b[1] + b[2]) / 2
    assert meq(mg, rho0)
    out(f"    state (|1><1| + |2><2|)/2: marginal == rho_0: {meq(mg, rho0)}; yield = {up}")
    # lower bound: W = b_2 (|chi><chi| - I/3) on span{|00>, chi}; W_1+W_2+W_3 has eigenvalue b_2 (n-1) on |n>
    slack = [b[n] - b[2] * (n - 1) for n in range(4)]
    assert min(slack) >= 0
    ov = sum((chi.get(p, 0) * rho0[(p, q)] * chi.get(q, 0) for p in PAIRS for q in PAIRS), Q3(0)) * (1 / c2)
    low = 3 * b[2] * (Q3.of(ov).rational() - Fr(1, 3))
    out(f"    W = b_2(|chi><chi| - I/3): slack of M_3 - (W_1+W_2+W_3) on |n>: {[str(x) for x in slack]} >= 0; "
        f"3 tr(W rho_0) = {low}")
    assert low == up
    exc = p0 * low
    assert exc == Fr(1, 108)
    out(f"    L_3^S(rho_0) = {low} exactly;  sum_x p_x L_3^S(rho_x) = {exc} = {float(exc):.6f}  >  L_3^S(rho) = 0")


def envelope(b, m):
    N = len(b) - 1
    c = [b[i] + (b[j] - b[i]) * (m - i) / (j - i) for i in range(N + 1) for j in range(i + 1, N + 1) if i <= m <= j]
    return min(c)


def question2():
    out("[2] steps of the proof proposed for every N >= 3, rational arithmetic")
    e00 = {(0, 0): Fr(1)}
    ok_b = ok_e = True
    ts = [Fr(k, 10) for k in range(1, 10)]
    for t in ts:
        chi = {(0, 1): t, (1, 0): Fr(1)}
        s = t * t
        V = [occupation(e00, chi, 3, n) for n in range(4)]
        b = [dot(v, M3(v)) / dot(v, v) for v in V]
        tau = s / (1 + s) ** 2
        ok_b &= b == [0, 0, 2 * tau / 9, 2 * tau / 3]
        p0 = Fr(2, 3) * s + (1 + s) / 6
        w = (1 + s) / (6 * p0)
        if s >= Fr(1, 7):
            ok_e &= p0 * envelope(b, 3 * w) == Fr(2, 27) * s * (1 - s) / (1 + s) ** 2
    assert ok_b and ok_e
    out(f"    (a) t = 1/10..9/10: b = (0, 0, 2tau/9, 2tau/3): {ok_b}; "
        f"excess = (2/27) t^2(1-t^2)/(1+t^2)^2 for t^2 >= 1/7: {ok_e}")
    t = Fr(1, 2)
    chi = {(0, 1): t, (1, 0): Fr(1)}
    for N in (3, 4, 5, 6):
        ok = True
        for n in range(N + 1):
            v = occupation(e00, chi, N, n)
            one = {k: x for k, x in v.items() if sum(p[0] for p in k) == 1}
            # symmetriser on words with a single 1: average over its position
            weight = Fr(0)
            if one:
                sec = {}
                for k, x in one.items():
                    B = tuple(p[1] for p in k)
                    sec.setdefault(B, Fr(0))
                    sec[B] += x
                weight = (dot(one, one) - sum(x * x for x in sec.values()) / N) / dot(v, v)
            want = Fr(n) * t ** (2 * (n - 1)) / (1 + t * t) ** n * Fr(n - 1, N) if n >= 1 else Fr(0)
            ok &= weight == want and (weight > 0) == (n >= 2)
        assert ok
        out(f"    (b) N = {N}, t = 1/2, n = 0..{N}: weight of type (N-1,1) in the sector with one 1 at Alice "
            f"== n t^(2n-2)/(1+t^2)^n (n-1)/N, positive iff n >= 2: {ok}")
    ok = True
    for N in range(3, 41):
        for t in ts:
            s = t * t
            p0 = Fr(N - 1, N) * s + (1 + s) / (2 * N)
            ok &= (1 + s) / (2 * p0) > 1
        ok &= comb(N, 1) - 1 >= 2
    assert ok
    out(f"    (c) N = 3..40, t = 1/10..9/10: N w > 1: {ok}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="also write runs/bo-locc/exact_n3.txt")
    args = ap.parse_args()
    com = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    out("# exact_n3.py: node bo-locc, sum_x p_x L_3^S(rho_x) > L_3^S(rho), exact")
    out(f"# command: bin/light -- .venv/bin/python -B test/bo-locc/exact_n3.py --write ; commit {com}")
    out("# exact arithmetic throughout (Fraction, and a + b sqrt 3); every True below is an exact equality")
    question1()
    question2()
    if args.write:
        with open("runs/bo-locc/exact_n3.txt", "w") as fh:
            fh.write("\n".join(OUT) + "\n")
