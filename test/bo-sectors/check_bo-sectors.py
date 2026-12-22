"""Sector weights, the two numbers on a sector, and the distance between them (node bo-sectors).

Run from the repository root (about ten seconds):
    nice -n 10 bin/light -- .venv/bin/python -B test/bo-sectors/check_bo-sectors.py
It writes runs/bo-sectors/check.txt, with parameters and commit.

Questions, by statement of nodes/bo-sectors.tex:
 (1) Is Sym^N(A x B) the sum over types of one copy of U^A x U^B, and is Pr(type) = d/D_N?
     Exact: weight counting and rational integrals, two qubits N <= 10 and 2x3 N <= 10.
 (2) Are T_N(S) and M_N numbers on the sectors?  Dense matrices, two qubits, N <= 4: T_N(S) by quadrature
     over all rays, M_N from swaps of Alice's slots; neither assumes the sector structure.
 (3) How far is the sector law from the Schmidt law?  Two qubits, two-row diagrams.
 (4) Closed formula for T_N(S) on a sector: against quadrature, and against Page's mean (exact).
     The bounds of the comparison with M_N, all sectors.
 (circle) The real states cos(u/2)|00> + sin(u/2)|11>, u uniform.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, lgamma, log, pi, prod, sqrt
from pathlib import Path
import subprocess
import sys

import numpy as np

OUT = []
LN2 = log(2)


def say(line=""):
    print(line, flush=True)
    OUT.append(line)


@lru_cache(None)
def H(n):                                   # harmonic number, exact
    return F(0) if n == 0 else H(n - 1) + F(1, n)


def diagrams(N, a, cap=None):
    cap = N if cap is None else cap
    if a == 1:
        if N <= cap:
            yield (N,)
        return
    for k in range(min(N, cap), -1, -1):
        if k * a < N:
            return
        for rest in diagrams(N - k, a - 1, k):
            yield (k,) + rest


def dim_u(lam, d):                          # Weyl's dimension formula
    lam = tuple(lam) + (0,) * (d - len(lam))
    num = prod(lam[i] - lam[j] + j - i for i in range(d) for j in range(i + 1, d))
    den = prod(j - i for i in range(d) for j in range(i + 1, d))
    assert num % den == 0
    return num // den


def shifted(lam):                           # l_i = lambda_i + a - i
    a = len(lam)
    return [lam[i] + a - 1 - i for i in range(a)]


def f_dim(lam):                             # dimension of the permutation factor, exact
    l = shifted(lam)
    a = len(l)
    num = factorial(sum(lam)) * prod(l[i] - l[j] for i in range(a) for j in range(i + 1, a))
    den = prod(factorial(x) for x in l)
    assert num % den == 0
    return num // den


def log_f(lam):
    l = shifted(lam)
    a = len(l)
    return (lgamma(sum(lam) + 1) + sum(log(l[i] - l[j]) for i in range(a) for j in range(i + 1, a))
            - sum(lgamma(x + 1) for x in l))


def divided(xs, h):
    row = [h(x) for x in xs]
    for k in range(1, len(xs)):
        row = [(row[i] - row[i + 1]) / (xs[i] - xs[i + k]) for i in range(len(xs) - k)]
    return row[0]


def t_nats(lam, b, harm=H):
    """Closed formula: ln2 * (value of T_N(S) on the sector); rational with harm=H."""
    a, N = len(lam), sum(lam)
    M = N + a * b
    v = [x + b - a + 1 for x in shifted(lam)]
    total = sum(divided([v[i] for i in K], lambda x: x * harm(x))
                for r in range(1, a + 1) for K in combinations(range(a), r))
    half = F(a * (a - 1), 2) if harm is H else a * (a - 1) / 2
    return harm(M) - (total + half) / M


HF = np.concatenate([[0.0], np.cumsum(1.0 / np.arange(1, 200001))])


def t_nats_box(lam, b):
    """The form in Statement 3: weights p_j = law of the row that the next particle lengthens (exact)."""
    N, a = sum(lam), len(lam)
    M = N + a * b
    v = [lam[i] + b - i for i in range(a)]
    p = [F(v[j], M) for j in range(a)]
    for j in range(a):
        for i in range(a):
            if i != j:
                p[j] *= 1 + F(1, v[j] - v[i])
    assert sum(p) == 1 and min(p) >= 0
    for j in range(a):                      # a row that cannot grow has p_j = 0
        assert (p[j] == 0) == (j > 0 and lam[j] == lam[j - 1])
    return H(M) - F(a * (a - 1), 2 * M) - sum(p[j] * H(v[j]) for j in range(a))


def hf(n):
    return HF[n]


# ---------------------------------------------------------------- (1)
def weight_table(N, a, b):
    """Number of occupations of a*b modes with given row sums and column sums."""
    table = {}

    def rec(cell, left, rows, cols):
        if cell == a * b - 1:
            r, c = list(rows), list(cols)
            r[-1] += left
            c[-1] += left
            key = (tuple(r), tuple(c))
            table[key] = table.get(key, 0) + 1
            return
        i, j = divmod(cell, b)
        for n in range(left + 1):
            rows[i] += n
            cols[j] += n
            rec(cell + 1, left - n, rows, cols)
            rows[i] -= n
            cols[j] -= n
    rec(0, N, [0] * a, [0] * b)
    return table


def perms(d):
    from itertools import permutations
    for p in permutations(range(d)):
        yield p, (-1) ** sum(p[i] > p[j] for i in range(d) for j in range(i + 1, d))


def multiplicity(table, lam, mu):
    """Copies of U_lam x U_mu: signed sum of weight counts at w(lam + delta) - delta."""
    out = 0
    for (p, sp), (q, sq) in product(perms(len(lam)), perms(len(mu))):
        r = tuple(lam[p[i]] + i - p[i] for i in range(len(lam)))
        c = tuple(mu[q[i]] + i - q[i] for i in range(len(mu)))
        out += sp * sq * table.get((r, c), 0)
    return out


def check_one():
    say("(1) exact")
    for b in (2, 3):
        const = F(factorial(2 * b - 1), factorial(b - 1) * factorial(b - 2))
        for N in range(1, 11):
            table = weight_table(N, 2, b)
            DN = comb(N + 2 * b - 1, N)
            assert sum(table.values()) == DN
            lams, mus = list(diagrams(N, 2)), list(diagrams(N, b))
            for lam in lams:
                for mu in mus:
                    same = tuple(lam) + (0,) * (b - 2) == tuple(mu)
                    assert multiplicity(table, lam, mu) == int(same)
            assert sum(dim_u(l, 2) * dim_u(l, b) for l in lams) == DN
            for lam in lams:                # integral of f s_lam against the Schmidt density
                n, m = lam
                # s_lam(x,1-x) = sum_k x^(m+k) (1-x)^(n-k); (2x-1)^2 = x^2 - 2x(1-x) + (1-x)^2
                beta = lambda p, q: F(factorial(p) * factorial(q), factorial(p + q + 1))
                integral = sum(beta(m + k + b, n - k + b - 2) - 2 * beta(m + k + b - 1, n - k + b - 1)
                               + beta(m + k + b - 2, n - k + b) for k in range(n - m + 1)) / 2
                d = dim_u(lam, 2) * dim_u(lam, b)
                assert const * f_dim(lam) * integral == F(d, DN)
                if b == 2:
                    assert d == (n - m + 1) ** 2
        say(f"  2x{b}, N=1..10: one copy of U^A x U^B per type, no other pair of labels;"
            f" Pr(type) = d/D_N; all exact")
    for a, b in ((2, 2), (2, 3), (3, 3), (3, 4), (4, 4)):
        for N in range(1, 9):
            c0 = prod(factorial(a - i) * factorial(b - i) for i in range(1, a + 1))
            for lam in diagrams(N, a):
                l = shifted(lam)
                poly = prod((l[i] - l[j]) ** 2 for i in range(a) for j in range(i + 1, a)) * prod(
                    x + u for x in l for u in range(1, b - a + 1))
                assert F(poly, c0) == dim_u(lam, a) * dim_u(lam, b)
    say("  polynomial form of d with its constant: exact for 2x2, 2x3, 3x3, 3x4, 4x4, N=1..8")


# ---------------------------------------------------------------- (2)
def check_two():
    say("(2) dense matrices, two qubits")
    for N in range(1, 5):
        occ = [o for o in product(range(N + 1), repeat=4) if sum(o) == N]
        DN = len(occ)
        # condensate vectors on a product quadrature exact for degree N in z and in conj z
        ang = 2 * pi * np.arange(N + 1) / (N + 1)
        cx, cw = np.polynomial.legendre.leggauss(N // 2 + 1)
        gx, gw = np.polynomial.legendre.leggauss(200)
        s = (gx + 1) / 2                    # smaller Schmidt weight x = s^3/2
        x, xw = s ** 3 / 2, gw / 2 * 1.5 * s ** 2 * 6
        xw = xw * (1 - 2 * x) ** 2
        S = -(x * np.log2(x) + (1 - x) * np.log2(1 - x))
        T = np.zeros((DN, DN), complex)
        one = np.zeros((DN, DN), complex)
        coef = np.array([sqrt(factorial(N) / prod(map(factorial, o))) for o in occ])

        def unitary(phi, c):
            u, w = sqrt((1 + c) / 2), sqrt((1 - c) / 2)
            return np.array([[u, -w * np.exp(-1j * phi)], [w * np.exp(1j * phi), u]])
        for pa, pb, chi in product(ang, repeat=3):
            for (ca, wa), (cb, wb) in product(zip(cx, cw), repeat=2):
                UA, UB = unitary(pa, ca), unitary(pb, cb)
                Z = (np.sqrt(1 - x)[:, None, None] * np.outer(UA[:, 0], UB[:, 0])
                     + np.exp(1j * chi) * np.sqrt(x)[:, None, None] * np.outer(UA[:, 1], UB[:, 1]))
                z = Z.reshape(len(x), 4)
                psi = coef * np.prod([z[:, [k]] ** np.array([o[k] for o in occ]) for k in range(4)], axis=0)
                w = xw * wa * wb / 4 / (N + 1) ** 3
                T += (psi * (w * S)[:, None]).T @ psi.conj()
                one += (psi * w[:, None]).T @ psi.conj()
        T *= DN
        err_one = np.linalg.norm(one * DN - np.eye(DN), 2)
        # isometry Sym^N(AB) -> (AB)^N, and the sum of swaps of Alice's halves
        words = list(product(range(4), repeat=N))
        index = {o: i for i, o in enumerate(occ)}
        W = np.zeros((4 ** N, DN))
        for r, word in enumerate(words):
            o = tuple(word.count(k) for k in range(4))
            W[r, index[o]] = 1 / coef[index[o]]
        pos = {word: r for r, word in enumerate(words)}
        swaps = np.zeros((4 ** N, 4 ** N))
        for i, j in combinations(range(N), 2):
            for r, word in enumerate(words):
                new = list(word)
                ai, aj = word[i] // 2, word[j] // 2
                new[i], new[j] = 2 * aj + word[i] % 2, 2 * ai + word[j] % 2
                swaps[pos[tuple(new)], r] += 1
        val, vec = np.linalg.eigh(swaps)
        Mfull = np.zeros_like(swaps)
        sectors, seen = [], 0
        for lam in diagrams(N, 2):
            content = lam[0] * (lam[0] - 1) // 2 + lam[1] * (lam[1] - 3) // 2
            cols = vec[:, np.abs(val - content) < 1e-8]
            seen += cols.shape[1]
            P = cols @ cols.T
            f = cols.shape[1] / (dim_u(lam, 2) * 2 ** N)
            assert abs(f - f_dim(lam)) < 1e-9
            Mfull += log(f, 2) / N * P
            sectors.append((lam, W.T @ P @ W))
        assert seen == 4 ** N
        M = W.T @ Mfull @ W
        for lam, Q in sectors:
            assert np.linalg.norm(Q @ Q - Q, 2) < 1e-10 and round(np.trace(Q)) == dim_u(lam, 2) ** 2
        eT = np.linalg.norm(T - sum(float(t_nats(l, 2)) / LN2 * Q for l, Q in sectors), 2)
        eM = np.linalg.norm(M - sum(log(f_dim(l), 2) / N * Q for l, Q in sectors), 2)
        assert err_one < 1e-9 and eT < 1e-8 and eM < 1e-10
        dist = np.linalg.norm(T - M, 2)
        say(f"  N={N}: |T_N(1)-I| = {err_one:.1e}, |T_N(S) - closed formula on sectors| = {eT:.1e},"
            f" |M_N - log2(f)/N on sectors| = {eM:.1e}; |T_N(S)-M_N| = {dist:.6f} bits")
    for lam in ((2, 0), (1, 1)):
        say(f"  N=2, type {lam}: ln2 * t = {t_nats(lam, 2)} exactly, t = {float(t_nats(lam, 2)) / LN2:.6f} bits")


# ---------------------------------------------------------------- (3)
def check_three():
    say("(3) two qubits: largest distance between the distribution functions of j/N and of 6(1-2t)^2 on [0,1/2]")
    for N in (10, 100, 400):
        cum, worst = 0.0, 0.0
        for j in range(N // 2 + 1):
            G = 1 - (1 - 2 * j / N) ** 3
            worst = max(worst, abs(cum - G))
            cum += (N - 2 * j + 1) ** 2 / comb(N + 3, 3)
            worst = max(worst, abs(cum - G))
        assert abs(cum - 1) < 1e-12
        say(f"  N={N}: {worst:.4f}  (times N: {worst * N:.2f})")


# ---------------------------------------------------------------- (4)
def check_four():
    say("(4) closed formula")
    for a, b in ((2, 2), (2, 3), (2, 5), (3, 3), (3, 4), (4, 4), (4, 6)):
        page = sum(F(1, k) for k in range(b + 1, a * b + 1)) - F(a - 1, 2 * b)
        assert t_nats((0,) * a, b) == page
        for N in range(1, 9):
            DN = comb(N + a * b - 1, N)
            mean = sum(F(dim_u(l, a) * dim_u(l, b), DN) * t_nats(l, b) for l in diagrams(N, a))
            assert mean == page
    say("  mean over the sectors = Page's mean entropy, exact, seven pairs (a,b) up to 4x6, N=0..8")
    s, w = np.polynomial.legendre.leggauss(400)
    x = ((s + 1) / 2) ** 3
    w = w / 2 * 3 * ((s + 1) / 2) ** 2       # nodes on [0,1], clustered at 0
    worst = 0.0
    for b in (2, 3, 5):
        y, wy = x / 2, w / 2
        ent = -(y * np.log(y) + (1 - y) * np.log(1 - y))
        for N in range(1, 11):
            for lam in diagrams(N, 2):
                l = shifted(lam)
                dens = ((1 - y) ** l[0] * y ** l[1] - y ** l[0] * (1 - y) ** l[1]) * (1 - 2 * y) * (y * (1 - y)) ** (b - 2)
                worst = max(worst, abs((wy * dens * ent).sum() / (wy * dens).sum() - float(t_nats(lam, b))))
    say(f"  against quadrature, 2x2, 2x3, 2x5, N=1..10, every sector: largest error {worst:.1e} nats")
    assert worst < 1e-9
    # 3x3 and 3x4 on the simplex: x1 = p, x2 = (1-p) q, x3 = (1-p)(1-q)
    g, gw = np.polynomial.legendre.leggauss(160)
    r = (g + 1) / 2
    p1 = r ** 3 * (10 - 15 * r + 6 * r ** 2)  # clustered at both ends
    pw = gw / 2 * 30 * r ** 2 * (1 - r) ** 2
    P, Q = np.meshgrid(p1, p1, indexing="ij")
    WW = np.outer(pw, pw) * (1 - P)
    X = [P, (1 - P) * Q, (1 - P) * (1 - Q)]
    ent = -sum(c * np.log(c) for c in X)
    worst = 0.0
    for b in (3, 4):
        for N in (1, 2, 3, 5):
            for lam in diagrams(N, 3):
                l = shifted(lam)
                det = sum(sg * prod(X[i] ** l[q[i]] for i in range(3)) for q, sg in perms(3))
                dens = det * (X[0] - X[1]) * (X[0] - X[2]) * (X[1] - X[2]) * (X[0] * X[1] * X[2]) ** (b - 3)
                worst = max(worst, abs((WW * dens * ent).sum() / (WW * dens).sum() - float(t_nats(lam, b))))
    say(f"  against quadrature, 3x3, 3x4, N=1,2,3,5, every sector: largest error {worst:.1e} nats")
    assert worst < 1e-7

    say("  bounds: ((a-1)/2) log2 N - c <= N (t - m) <= kappa log2 N + c, every sector")
    for a, b, Ns in ((2, 2, range(1, 401)), (2, 3, range(1, 201)), (2, 5, range(1, 201)),
                     (3, 3, range(1, 41)), (3, 4, range(1, 41)), (4, 4, range(1, 21))):
        kappa = max((a - 1) * (b - 1), (a * a - 1) / 2)
        c = (2 * a * b * (1 + log(1 + a * b)) + 2 ** a) / LN2
        low, high, least, worst_lam = 1e9, -1e9, 1e9, 0.0
        for N in Ns:
            for lam in diagrams(N, a):
                l = shifted(lam)
                gap = (N * t_nats(lam, b, hf) - log_f(lam)) / LN2
                Lam = ((a * b - .5) * log(N) - (b - a + .5) * sum(log(max(q, 1)) for q in l)
                       - sum(log(l[i]) + log(l[i] - l[j]) for i in range(a) for j in range(i + 1, a))) / LN2
                worst_lam = max(worst_lam, abs(gap - Lam))
                low = min(low, gap - (a - 1) / 2 * log(N, 2))
                high = max(high, gap - kappa * log(N, 2))
                least = min(least, gap)
        assert -low <= c and high <= c and worst_lam <= c and least > 0
        say(f"    {a}x{b}, N={Ns[0]}..{Ns[-1]}: kappa = {kappa:g}; N(t-m) - ((a-1)/2) log2 N >= {low:.3f};"
            f" N(t-m) - kappa log2 N <= {high:.3f}; |N(t-m) - Lambda| <= {worst_lam:.2f}; proved c = {c:.1f};"
            f" least N(t-m) = {least:.3f} > 0")
    say("  two qubits, in bits: max over sectors of t - m (= |T_N(S)-M_N|), min, and N/log2 N times each")
    for N in (2, 10, 50, 100, 200, 400):
        gaps = [((N * t_nats(l, 2, hf) - log_f(l)) / LN2 / N, l) for l in diagrams(N, 2)]
        hi, lo = max(gaps), min(gaps)
        k = N / log(N, 2)
        say(f"    N={N}: max {hi[0]:.5f} at {hi[1]}, min {lo[0]:.5f} at {lo[1]}; scaled {hi[0] * k:.3f}, {lo[0] * k:.3f}")
    say("  slope of N(t-m) against log2 N between N and 2N (N=24000): sector, slope, coefficient in the node")
    N = 24000
    for name, b, shape, want in (("2x2 singlet", 2, lambda n: (n // 2, n // 2), 1.5), ("2x2 one row", 2, lambda n: (n, 0), 1),
                                 ("2x2 (3N/4,N/4)", 2, lambda n: (3 * n // 4, n // 4), .5), ("2x5 one row", 5, lambda n: (n, 0), 4),
                                 ("3x3 staircase (3,2,1)/6", 3, lambda n: (n // 2, n // 3, n // 6), 1),
                                 ("3x3 rectangle", 3, lambda n: (n // 3,) * 3, 4),
                                 ("3x4 one row", 4, lambda n: (n, 0, 0), 6)):
        g1, g2 = ((n * t_nats(shape(n), b, hf) - log_f(shape(n))) / LN2 for n in (N, 2 * N))
        assert abs(g2 - g1 - want) < 0.02
        say(f"    {name}: {g2 - g1:.4f}, {want}")


def check_box_form():
    count = 0
    for (a, b, top) in ((2, 2, 30), (2, 3, 20), (2, 5, 12), (3, 3, 9), (3, 4, 8), (4, 4, 6)):
        for N in range(1, top + 1):
            for lam in diagrams(N, a):
                lam = tuple(lam) + (0,) * (a - len(lam))
                assert t_nats_box(lam, b) == t_nats(lam, b)
                count += 1
    say(f"(4b) Statement 3: the form with the law of the next box equals the sum over subsets exactly in {count} sectors;")
    say("     the weights are nonnegative, add to one, and vanish exactly for the rows that cannot grow")
    say()


# ---------------------------------------------------------------- circle
def check_circle():
    say("(circle) real states cos(u/2)|00> + sin(u/2)|11>, u uniform")
    for N in range(1, 11):
        total = F(0)
        for j in range(N // 2 + 1):
            f = f_dim((N - j, j))
            pr = f * sum(F(comb(2 * n, n) * comb(2 * N - 2 * n, N - n), 4 ** N * comb(N, n)) for n in range(j, N - j + 1))
            # direct: mean of f * sum_n p^(N-n) q^n, p = cos^2(u/2); the trapezoid rule is exact here
            u = 2 * pi * np.arange(2 * N + 2) / (2 * N + 2)
            p = np.cos(u / 2) ** 2
            direct = f * np.mean(sum(p ** (N - n) * (1 - p) ** n for n in range(j, N - j + 1)))
            assert abs(float(pr) - direct) < 1e-12
            total += pr
            if N == 2:
                say(f"  N=2, j={j}: circle {pr}, sphere of all two-qubit states {F((N - 2 * j + 1) ** 2, comb(N + 3, 3))}")
        assert total == 1
    say("  type probabilities: closed sum = direct mean, N=1..10; they add to one exactly")
    from scipy.special import digamma
    e = lambda N, n: digamma(N + 2) - ((n + .5) * digamma(n + 1.5) + (N - n + .5) * digamma(N - n + 1.5)) / (N + 1)
    u = (np.arange(20000) + .5) * pi / 20000
    p = np.cos(u / 2) ** 2
    ent = -(p * np.log(p) + (1 - p) * np.log(1 - p))
    err = max(abs((p ** (N - n) * (1 - p) ** n * ent).sum() / (p ** (N - n) * (1 - p) ** n).sum() - e(N, n))
              for N in (1, 2, 5, 10) for n in range(N + 1))
    assert err < 1e-6
    say(f"  mean entropy given the occupation n, digamma formula against the midpoint rule: error {err:.1e} nats")
    for N in (2, 10, 50, 100, 200, 400):
        lf = [log_f((N - j, j)) / LN2 for j in range(N // 2 + 1)]
        gaps = []
        for n in range(N + 1):
            lb = (lgamma(N + 1) - lgamma(n + 1) - lgamma(N - n + 1)) / LN2
            bn = sum(2 ** (q - lb) * q for q in lf[:min(n, N - n) + 1]) / N
            gaps.append(e(N, n) / LN2 - bn)
        k = N / log(N, 2)
        assert min(gaps) > 0
        say(f"    N={N}: max over n of (mean entropy - b_n) = {max(gaps):.5f} at n={int(np.argmax(gaps))},"
            f" min {min(gaps):.5f} at n={int(np.argmin(gaps))}; times N/log2 N: {max(gaps) * k:.3f}, {min(gaps) * k:.3f}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    for part in (check_one, check_two, check_three, check_four, check_box_form, check_circle):
        part()
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip()
    head = ["# question: sector weights, the numbers of T_N(S) and M_N on a sector, and their distance (node bo-sectors)",
            "# command (from the repository root): nice -n 10 bin/light -- .venv/bin/python -B test/bo-sectors/check_bo-sectors.py",
            "# parameters: in the lines below; no random numbers; 'exact' = rational arithmetic, the rest double precision",
            f"# commit: {commit} (this script is newer than that commit); python {sys.version.split()[0]}, numpy {np.__version__}",
            "# every assertion passed; output follows"]
    (root / "runs/bo-sectors").mkdir(parents=True, exist_ok=True)
    (root / "runs/bo-sectors/check.txt").write_text("\n".join(head + OUT) + "\n")
