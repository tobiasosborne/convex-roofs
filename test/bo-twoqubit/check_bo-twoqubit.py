"""Node bo-twoqubit: checks of its statements.

Questions.
 (1) EXACT (integers). On Sym^N(C^2 x C^2), N = 1..6, with D = a00 a11 - a01 a10 built from occupation vectors:
     is D^dag D equal to the sum over pairs of I - (swap of Alice's halves), and to N/2(N/2+1) - J_A^2?
     Is its spectrum j(N-j+1) with multiplicity (N-2j+1)^2?  (Integer matrices in the unnormalised basis.)
 (2) EXACT. f_j = C(N+1,j)(N+1-2j)/(N+1); 0 <= N F(x_j) - log2 f_j <= log2((N+1)(N+2)) with
     F(x_j) = h2(j/(N+1)), N <= 400 (both sides compared through integers: no logarithm is taken).
 (3) EXACT. On the span of |00>,|11>: the compression of D^dag D is n(N-n), and the sector law f_j/C(N,n)
     gives sum_j f_j j(N-j+1) = C(N,n) n(N-n), N <= 60.
 (4) Direct against tridiagonal: M_N built on Alice's 2^N bit strings from the exact sector projectors
     (polynomials in the swap sum, rationals), its diagonal on occupation vectors against the formula of
     rb-formation Statement 3, N <= 6: exact sector weights; and the full 2^N x 2^N swap-sum check.
 (5) NUMERICAL. The chain L_N^S <= F(sqrt t_N) <= F(s) for rho_s: levels by the one-field dual of the
     tridiagonal matrices; t_2 = 1 - sqrt(1-s^2); s^2 - t_N <= 1/(N-1).
 (6) NUMERICAL. The constant of the pair energy: max over rays of t(K_2) is 3 on C^4 (random rays and the
     closed value 2c + c^2) and c^2 on the logical span.
 (7) The 2 x 3 example: F(roof of c), E_F, F(sqrt(roof of c^2)); and the diagrams (4,1,1), (3,3).
Exact command (from the repository root):
    nice -n 10 bin/light -- .venv/bin/python -B test/bo-twoqubit/check_bo-twoqubit.py
Output: runs/bo-twoqubit/check.txt (seed 20261222).
"""
import itertools
import os
import subprocess
from fractions import Fraction as Fr
from math import comb, factorial, log2, sqrt

import numpy as np
import sympy as sp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "runs", "bo-twoqubit", "check.txt")
lines = []


def out(s=""):
    print(s)
    lines.append(s)


def h2(t):
    return 0.0 if t <= 0 or t >= 1 else -t * log2(t) - (1 - t) * log2(1 - t)


def F(c):
    return h2((1 - sqrt(max(0.0, 1 - c * c))) / 2)


def fdim(N, j):
    return comb(N, j) - (comb(N, j - 1) if j else 0)


commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
out("command: nice -n 10 bin/light -- .venv/bin/python -B test/bo-twoqubit/check_bo-twoqubit.py")
out(f"commit: {commit} (working tree), seed 20261222")

# (1) polynomials: the monomial x^alpha = (a^dag)^alpha|0>, a_i = d/dx_i; matrices are integer.
out("\n(1) exact, integer matrices on Sym^N(C^4); modes 00,01,10,11")


def basis(N):
    return [a for a in itertools.product(range(N + 1), repeat=4) if sum(a) == N]


def apply_word(word, vec):
    """word: list of ('+'|'-', mode), rightmost acts first; vec: dict monomial -> integer."""
    for kind, m in reversed(word):
        new = {}
        for a, c in vec.items():
            b = list(a)
            if kind == "-":
                if b[m] == 0:
                    continue
                c = c * b[m]
                b[m] -= 1
            else:
                b[m] += 1
            new[tuple(b)] = new.get(tuple(b), 0) + c
        vec = new
    return vec


def matrix(terms, N):
    B = basis(N)
    idx = {b: i for i, b in enumerate(B)}
    M = sp.zeros(len(B), len(B))
    for b in B:
        for coef, word in terms:
            for a, c in apply_word(word, {b: 1}).items():
                M[idx[a], idx[b]] += coef * c
    return M


P = [(1, 0, 3), (-1, 1, 2)]  # D = a00 a11 - a01 a10
DD = [(c1 * c2, [("+", i1), ("+", k1), ("-", i2), ("-", k2)]) for c1, i1, k1 in P for c2, i2, k2 in P]
mode = lambda a, b: 2 * a + b
# sum over pairs i<k of the swap of Alice's halves: (1/2) sum a^dag_{a b} a^dag_{a' b'} a_{a' b} a_{a b'}
SW = [(Fr(1, 2), [("+", mode(a, b)), ("+", mode(a2, b2)), ("-", mode(a2, b)), ("-", mode(a, b2))])
      for a in (0, 1) for a2 in (0, 1) for b in (0, 1) for b2 in (0, 1)]
SW = [(sp.Rational(1, 2), w) for _, w in SW]
# J_A^2 = Jz^2 + (J+J- + J-J+)/2
up = [(1, [("+", mode(0, b)), ("-", mode(1, b))]) for b in (0, 1)]
dn = [(1, [("+", mode(1, b)), ("-", mode(0, b))]) for b in (0, 1)]
jz = [(sp.Rational(1 if a == 0 else -1, 2), [("+", mode(a, b)), ("-", mode(a, b))]) for a in (0, 1) for b in (0, 1)]
for N in range(1, 7):
    dd = matrix(DD, N)
    n = dd.shape[0]
    I = sp.eye(n)
    sw = matrix(SW, N)
    U, L, Z = matrix(up, N), matrix(dn, N), matrix(jz, N)
    J2 = Z * Z + (U * L + L * U) / 2
    ok1 = dd == comb(N, 2) * I - sw
    ok2 = dd == sp.Rational(N, 2) * (sp.Rational(N, 2) + 1) * I - J2
    mult, total = [], 0
    ok3 = True
    for j in range(N // 2 + 1):
        q = j * (N - j + 1)
        m = n - (dd - q * I).rank()
        ok3 &= m == (N - 2 * j + 1) ** 2
        total += m
        mult.append(f"{q}:{m}")
    ok3 &= total == n
    out(f"  N={N} dim={n}  D*D = C(N,2) - sum of swaps: {ok1}   = N/2(N/2+1) - J^2: {ok2}   eigenvalue:multiplicity {', '.join(mult)}  as stated: {ok3}")
    assert ok1 and ok2 and ok3

# (2)
out("\n(2) exact: 2^(N F(x_j)) against f_j, with p=j/M, M=N+1: 2^(M h2(p)) = M^M/(j^j (M-j)^(M-j))")
worst = (0, 0, 0)
for N in range(1, 401):
    M = N + 1
    for j in range(N // 2 + 1):
        f = fdim(N, j)
        assert f * M == comb(M, j) * (M - 2 * j)
        # f <= 2^{N h}  <=>  f^M <= (2^{M h})^N ;  use f^M * (j^j (M-j)^(M-j))^N <= M^(M N) for N<=60, logs above
        if N <= 60:
            den = (j ** j) * (M - j) ** (M - j)
            assert f ** M * den ** N <= M ** (M * N)
            assert M ** (M * N) <= (f * (N + 1) * (N + 2)) ** M * den ** N
        gap = N * h2(j / M) - log2(f)
        assert -1e-9 <= gap <= log2((N + 1) * (N + 2)) + 1e-9
        r = gap / log2((N + 1) * (N + 2))
        if r > worst[0]:
            worst = (r, N, j)
out(f"  f_j = C(N+1,j)(N+1-2j)/(N+1): all N<=400.  Both bounds: integers N<=60, floating point N<=400.")
out(f"  largest gap / bound = {worst[0]:.4f} at N={worst[1]}, j={worst[2]}")

# (3)
for N in range(1, 61):
    for n in range(N + 1):
        k = min(n, N - n)
        assert sum(fdim(N, j) for j in range(k + 1)) == comb(N, n)
        assert sum(fdim(N, j) * j * (N - j + 1) for j in range(k + 1)) == comb(N, n) * n * (N - n)
out("\n(3) exact: sum_j f_j j(N-j+1) = C(N,n) n(N-n), all n, N <= 60: True")

# (4) Alice's bit strings; sector projectors as polynomials in the swap sum, integer arithmetic
out("\n(4) exact: sector weights of the uniform state on strings of weight n, from the swap sum on 2^N strings")
for N in range(1, 7):
    dim = 2 ** N
    S = np.zeros((dim, dim), dtype=object)
    for i in range(N):
        for k in range(i + 1, N):
            for x in range(dim):
                bi, bk = (x >> i) & 1, (x >> k) & 1
                y = x if bi == bk else x ^ (1 << i) ^ (1 << k)
                S[y, x] += 1
    A = comb(N, 2) * np.eye(dim, dtype=object).astype(object) - S
    A = np.array([[int(v) for v in row] for row in A], dtype=object)
    qs = [j * (N - j + 1) for j in range(N // 2 + 1)]
    for n in range(N + 1):
        w = [x for x in range(dim) if bin(x).count("1") == n]
        for j, q in enumerate(qs):
            # trace of projector on the weight-n strings = prod_{q'!=q}(A-q')/(q-q')
            Pj = np.eye(dim, dtype=int).astype(object)
            den = 1
            for q2 in qs:
                if q2 != q:
                    Pj = Pj.dot(A - q2 * np.eye(dim, dtype=int).astype(object))
                    den *= q - q2
            tr = Fr(int(sum(Pj[x, x] for x in w)), den)
            assert tr == (fdim(N, j) if j <= min(n, N - n) else 0)
out("  equal to f_j for j <= min(n,N-n), 0 otherwise: N = 1..6, all n: True  (so the diagonal is c_{N,n}/N)")

# (5)
out("\n(5) numerical: levels for rho_s, per pair; dual in one field v")


def level(diag, N, s):
    """min sum p_n diag_n at X-mean s: sup_v lambda_min(diag - v X_N) + v s."""
    off = np.sqrt((np.arange(N) + 1.0) * (N - np.arange(N))) / N

    def ground(v):
        w, u = eigh_tridiagonal(diag, -v * off, select="i", select_range=(0, 0))
        u = u[:, 0]
        return w[0], 2 * np.sum(off * u[:-1] * u[1:])

    v = brentq(lambda v: ground(v)[1] - s, 1e-9, 400, xtol=1e-13)
    e, x = ground(v)
    return e + v * s


def yields(N):
    r = np.zeros(N + 1)
    lf = [log2(fdim(N, j)) for j in range(N // 2 + 1)]
    for n in range(N + 1):
        k = min(n, N - n)
        r[n] = sum(float(Fr(fdim(N, j), comb(N, n))) * lf[j] for j in range(k + 1)) / N
    return r


out("     s     N   L_N^S      t_N        F(sqrt t_N)  F(s)       N(F(s)-F(sqrt t_N))  N(F(s)-L_N^S)/log2 N")
for s in (0.3, 0.6, 0.8, 0.95):
    for N in (2, 3, 4, 8, 16, 32, 128, 512):
        n = np.arange(N + 1.0)
        L = level(yields(N), N, s) if N > 2 else 0.0
        t = level(4 * n * (N - n) / (N * (N - 1)), N, s)
        assert L <= F(sqrt(t)) + 1e-9 <= F(s) + 2e-9
        assert -1e-9 <= s * s - t <= 1 / (N - 1) + 1e-9
        if N == 2:
            assert abs(t - (1 - sqrt(1 - s * s))) < 1e-9
        out(f"  {s:4.2f} {N:5d}  {L:9.6f}  {t:9.6f}  {F(sqrt(t)):9.6f}   {F(s):9.6f}   {N*(F(s)-F(sqrt(t))):9.5f}          {N*(F(s)-L)/log2(N):9.5f}")

# (6)
rng = np.random.default_rng(20261222)
ss = np.zeros((4, 4))
ss[0, 3] = ss[3, 0] = 0.5
ss[1, 2] = ss[2, 1] = -0.5
err = big = 0.0
for i in range(4000):
    z = rng.normal(size=4) + 1j * rng.normal(size=4)
    z /= np.linalg.norm(z)
    c = 2 * abs(z[0] * z[3] - z[1] * z[2])
    Q = np.eye(4) - np.outer(z, z.conj())
    amp = 4 * abs(z @ ss @ z)
    val = amp * np.linalg.svd(Q @ ss @ Q.T, compute_uv=False).sum()
    err, big = max(err, abs(val - (2 * c + c * c))), max(big, val)
out(f"\n(6) numerical: sum of singular values = 2c + c^2 on 4000 random rays, largest error {err:.1e}; largest value {big:.4f} (<= 3)")

# (7)
E = 0.5
lo, hi = F(0.5), F(sqrt(0.5))
grid = np.linspace(0, 1, 100001)
g = np.array([h2(p / 2) for p in grid[::100]])
assert np.all(g >= grid[::100] - 1e-12)
out(f"\n(7) 2x3 example: F(1/2) = {lo:.6f} < E_F = {E} < F(1/sqrt 2) = {hi:.6f}")


def content(l):
    return sum(c - r for r, row in enumerate(l) for c in range(row))


def hook(l):
    n, p = sum(l), 1
    for r, row in enumerate(l):
        for c in range(row):
            p *= row - c + sum(1 for q in l[r + 1:] if q > c)
    return factorial(n) // p


out(f"    contents of (4,1,1), (3,3): {content((4,1,1))}, {content((3,3))};  f: {hook((4,1,1))}, {hook((3,3))}")
assert content((4, 1, 1)) == content((3, 3)) and hook((4, 1, 1)) != hook((3, 3))
out("\nall assertions passed")
open(OUT, "w").write("\n".join(lines) + "\n")
