"""Node sh-series, smallest-case check (two qubits).

Questions.
 (1) Is 0 <= S(sigma) - S_L(sigma) <= (k-1)/((L+1) ln 2) on random two-qubit pure states,
     L = 1..20 (k = Schmidt rank = 2), and how does the worst case over the population t
     compare with the sharp constant c* = max_a a E_1(a)?
 (2) Is K_L = (1/ln2) Pi [sum_j (1/j) (I-F_01)...(I-F_0j)] Pi, built on (C^4)^{(L+1)},
     Hermitian with condensate symbol S_L(Tr_B P) (L = 1, 2, 3), and are its eigenvalues on
     Sym^{L+1}(C^4) the sector values v_lambda with multiplicities d_lambda?
 (3) Sector values v_lambda (exact rationals times 1/ln2) for two qubits, L <= 20; spread
     Delta_L = max v - min v; every L <= 20 for at most three and at most four rows, by two
     independent character formulas; every diagram with at most 12 boxes, any number of rows
     (where v_lambda first turns negative, and Delta_L against the crude (1/ln2) sum 2^j/j).
 (4) Chebyshev cut S*_L: is 0 <= S - S*_L <= k/(ln2 L(L+1)) (grid and random states)?
 (5) Best uniform polynomial approximation of h_2 on [0,1] (linear programme on a grid,
     numerical) against the proved bounds 1/(8 ln2 (2L+1)(2L+2)) <= E_L <= 1/(2 ln2 L(L-1)).
 (6) Fourier coefficients of -x ln x at x = sin^2(theta/2) (numerical quadrature).
 (7) Statement 4: along z(s) ~ |00> + s|Phi+>, S / (s^q log2(1/s)) stays bounded away from 0.
 (8) Sector values of the representative of the Chebyshev cut S*_L at level L (two and three
     rows, L <= 14; 60-digit arithmetic), for the remark on its spread.
 (9) The paragraph "On the circle": the closed form and degree of S_L(theta); the diagonal
     entries b_n (exact rationals against sums over words, and against K_L built from swaps);
     the Fourier coefficients of the cost; the tail tau_L, its bounds and the best error; the
     Chebyshev cut as the Fourier partial sum minus a constant.
Exact command (from the repository root):
    bin/light -- .venv/bin/python -B test/sh-series/check_sh-series.py
Output: runs/sh-series/check_sh-series.txt (seed 20261208).
"""
import itertools
import os
import subprocess
from fractions import Fraction
from math import comb, factorial, log

import numpy as np
from scipy.optimize import linprog, minimize_scalar
from scipy.special import exp1

SEED = 20261208
LN2 = log(2)
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "runs", "sh-series", "check_sh-series.txt")
lines = []


def out(s=""):
    print(s)
    lines.append(s)


def entropy_bits(x):
    x = np.asarray(x, float)
    x = x[x > 1e-300]
    return float(-(x * np.log2(x)).sum())


def S_L(x, L):
    x = np.asarray(x, float)
    return float(sum((x * (1 - x) ** j).sum() / j for j in range(1, L + 1)) / LN2)


def schmidt(z):
    Z = z.reshape(2, 2)
    return np.clip(np.linalg.eigvalsh(Z @ Z.conj().T), 0, 1)


def haar(rng, d):
    z = rng.normal(size=d) + 1j * rng.normal(size=d)
    return z / np.linalg.norm(z)


# ---------------------------------------------------------------- (1) the error bound
def part1(rng):
    out("== (1) series error on two qubits ==")
    r = minimize_scalar(lambda a: -a * exp1(a), bounds=(1e-3, 5), method="bounded",
                        options={"xatol": 1e-12})
    cstar = -r.fun
    out(f"c* = max_a a E_1(a) = {cstar:.10f} at a = {r.x:.8f}")
    states = [haar(rng, 4) for _ in range(2000)]
    spectra = [schmidt(z) for z in states]
    t = np.linspace(0, 0.5, 400001)[1:]
    x = np.concatenate([np.logspace(-6, -1, 20001), np.linspace(0.1, 1, 20001)])
    worst = max(((L + 0.5) * (-x * np.log(x) - sum(x * (1 - x) ** j / j for j in range(1, L + 1))).max(), L)
                for L in range(1, 61))
    assert worst[0] <= cstar + 1e-12
    out(f"max over L<=60 and x on a grid of (L+1/2) T_L(x) = {worst[0]:.6f} (at L={worst[1]}) <= c*")
    out("L  min(S-S_L)  max(S-S_L)[random]  sup_t(S-S_L)  bound (k-1)/((L+1)ln2)  sharp bound  L*ln2*sup_t")
    for L in range(1, 21):
        errs = [entropy_bits(x) - S_L(x, L) for x in spectra]
        e_t = (-(t * np.log2(t) + (1 - t) * np.log2(1 - t))
               - sum((t * (1 - t) ** j + (1 - t) * t ** j) / j for j in range(1, L + 1)) / LN2)
        bound = 1 / ((L + 1) * LN2)
        sharp = (cstar / (L + 0.5) + 0.5 ** (L + 1) / (L + 1)) / LN2
        assert min(errs) >= -1e-12 and max(errs) <= bound + 1e-12
        assert e_t.min() >= -1e-12 and e_t.max() <= min(bound, sharp) + 1e-12
        out(f"{L:2d}  {min(errs):.2e}  {max(errs):.6f}  {e_t.max():.6f}  {bound:.6f}  {sharp:.6f}  "
            f"{L * LN2 * e_t.max():.6f}")
    return cstar


# ---------------------------------------------------------------- (2) the operator
def perm_matrix(images, nq):
    """Permutation of nq qubit slots: the content of slot i moves to slot images[i]."""
    dim = 2 ** nq
    rows = np.empty(dim, int)
    for idx in range(dim):
        bits = [(idx >> (nq - 1 - i)) & 1 for i in range(nq)]
        new = [0] * nq
        for i in range(nq):
            new[images[i]] = bits[i]
        rows[idx] = int("".join(map(str, new)), 2)
    P = np.zeros((dim, dim))
    P[rows, np.arange(dim)] = 1
    return P


def pair_perm(sigma, n):
    """Permutation sigma of n copies of A⊗B (slot order A0 B0 A1 B1 ...)."""
    images = [0] * (2 * n)
    for c in range(n):
        images[2 * c] = 2 * sigma[c]
        images[2 * c + 1] = 2 * sigma[c] + 1
    return perm_matrix(images, 2 * n)


def alice_swap(s, n):
    images = list(range(2 * n))
    images[0], images[2 * s] = 2 * s, 0
    return perm_matrix(images, 2 * n)


def build_K(L, n=None):
    """Compression of Y_L (acting on copies 0..L) to Sym^n(C^4), n >= L+1, divided by ln 2."""
    n = L + 1 if n is None else n
    dim = 4 ** n
    Pi = sum(pair_perm(p, n) for p in itertools.permutations(range(n))) / factorial(n)
    I = np.eye(dim)
    inner = np.zeros((dim, dim))
    prod = I.copy()
    for j in range(1, L + 1):
        prod = prod @ (I - alice_swap(j, n))
        inner += prod / j
    return Pi @ inner @ Pi / LN2, Pi


def part2(rng, vtable):
    out("\n== (2) the (L+1)-body operator, built from swaps ==")
    for L in (1, 2, 3):
        K, Pi = build_K(L)
        herm = np.abs(K - K.conj().T).max()
        diffs = []
        for _ in range(200):
            z = haar(rng, 4)
            zn = z
            for _ in range(L):
                zn = np.kron(zn, z)
            diffs.append(abs(zn.conj() @ K @ zn - S_L(schmidt(z), L)))
        # eigenvalues on Sym^{L+1}(C^4)
        w, U = np.linalg.eigh(Pi)
        B = U[:, w > 0.5]
        ev = np.sort(np.linalg.eigvalsh(B.conj().T @ K @ B))
        n = L + 1
        expect = []
        for q in range(n // 2 + 1):
            expect += [float(vtable[L][q]) / LN2] * (n - 2 * q + 1) ** 2
        expect = np.sort(expect)
        assert herm < 1e-12 and max(diffs) < 1e-12 and np.abs(ev - expect).max() < 1e-10
        out(f"L={L}: dim Sym = {B.shape[1]}, max|K-K^dag| = {herm:.1e}, "
            f"max|symbol - S_L| over 200 rays = {max(diffs):.1e}, "
            f"max|eig - v_lambda| = {np.abs(ev - expect).max():.1e}")
    out("level N > L+1: Hamiltonian Pi^(N) (Y_L x I) Pi^(N)/ln2 against w_lambda, lambda with N boxes")
    for L, N in ((1, 3), (2, 4), (1, 4)):
        H, Pi = build_K(L, N)
        w, U = np.linalg.eigh(Pi)
        B = U[:, w > 0.5]
        ev = np.sort(np.linalg.eigvalsh(B.conj().T @ H @ B))
        expect = []
        for q in range(N // 2 + 1):
            f = comb(N, q) - (comb(N, q - 1) if q else 0)
            wl = sum(sum(comb(j, i) * (-1) ** i * Fraction(chi_two_row(N, q, i + 1), f)
                         for i in range(j + 1)) / j for j in range(1, L + 1))
            expect += [float(wl) / LN2] * (N - 2 * q + 1) ** 2
        expect = np.sort(expect)
        assert np.abs(ev - expect).max() < 1e-10
        out(f"L={L}, N={N}: dim Sym = {B.shape[1]}, max|eig - w_lambda| = {np.abs(ev - expect).max():.1e}, "
            f"distinct w (bits) = {sorted(set(float(x) for x in np.round(expect, 6)))}")


# ---------------------------------------------------------------- (3) sector values
def flam(lam):
    n = sum(lam)
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    h = 1
    for i, r in enumerate(lam):
        for j in range(r):
            h *= (r - j - 1) + (conj[j] - i - 1) + 1
    return factorial(n) // h


def chi_cycle(lam, l):
    """Character of an l-cycle (other letters fixed): remove one l-rim hook (beta numbers)."""
    if l == 1:
        return flam(lam)
    k = len(lam)
    B = [lam[i] + (k - 1 - i) for i in range(k)]
    S = set(B)
    tot = 0
    for b in B:
        if b - l >= 0 and (b - l) not in S:
            sign = (-1) ** sum(1 for c in B if b - l < c < b)
            nb = sorted([c for c in B if c != b] + [b - l], reverse=True)
            mu = tuple(x for x in (nb[i] - (k - 1 - i) for i in range(k)) if x > 0)
            tot += sign * flam(mu)
    return tot


def chi_two_row(n, q, l):
    """Independent formula for lambda=(n-q,q): fixed q-subsets minus fixed (q-1)-subsets."""
    def psi(m):
        if m < 0:
            return 0
        return comb(n - l, m) + (comb(n - l, m - l) if m - l >= 0 else 0)
    return psi(q) - psi(q - 1)


def chi_frobenius(lam, l):
    """Character of an l-cycle from Frobenius' formula: the coefficient of x^(lam+delta) in
    prod_{i<j}(x_i-x_j) * p_l * p_1^(n-l), summed over the terms of the first factor."""
    n, k = sum(lam), len(lam)

    def words(a):       # coefficient of x^a in p_1^(n-l)
        if min(a) < 0:
            return 0
        c, left = 1, sum(a)
        for m in a:
            c *= comb(left, m)
            left -= m
        return c

    tot = 0
    for w in itertools.permutations(range(k)):
        a = [lam[i] - i + w[i] for i in range(k)]
        if min(a) < 0:
            continue
        sign = (-1) ** sum(w[i] > w[j] for i in range(k) for j in range(i + 1, k))
        tot += sign * sum(words(a[:i] + [a[i] - l] + a[i + 1:]) for i in range(k))
    return tot


def partitions(n, rows, top=None):
    top = n if top is None else top
    if n == 0:
        yield ()
        return
    if rows == 0:
        return
    for p in range(min(n, top), 0, -1):
        for rest in partitions(n - p, rows - 1, p):
            yield (p,) + rest


def v_lambda_ln2(lam, chi=None):
    """ln2 * v_lambda as an exact rational (chi: the character formula, rim hooks by default)."""
    chi = chi or chi_cycle
    n = sum(lam)
    L = n - 1
    f = flam(lam)
    ch = [None] + [Fraction(chi(lam, l), f) for l in range(1, n + 1)]
    return sum(sum(comb(j, i) * (-1) ** i * ch[i + 1] for i in range(j + 1)) / j
               for j in range(1, L + 1))


def part3(rng):
    out("\n== (3) sector values v_lambda (eigenvalues of K_L on Alice type lambda) ==")
    vtable = {}
    out("two qubits: L, min v, max v, Delta_L = spread (bits); v listed for lambda=(L+1-q,q), q=0,1,..")
    for L in range(1, 21):
        n = L + 1
        vals = []
        for q in range(n // 2 + 1):
            lam = (n - q, q) if q else (n,)
            a = v_lambda_ln2(lam)
            f = comb(n, q) - (comb(n, q - 1) if q else 0)
            # independent two-row characters
            b = sum(sum(comb(j, i) * (-1) ** i * Fraction(chi_two_row(n, q, i + 1), f)
                        for i in range(j + 1)) / j for j in range(1, L + 1))
            assert a == b
            vals.append(a)
        vtable[L] = vals
        fl = [float(v) / LN2 for v in vals]
        out(f"L={L:2d}  min {min(fl):.4f}  max {max(fl):.4f}  Delta_L {max(fl) - min(fl):.4f}  "
            + " ".join(f"{v:.3f}" for v in fl[:6]) + (" ..." if len(fl) > 6 else ""))
        # symbol identity S_L(x) = sum_q f^lambda s_lambda(x) v_lambda at random x
        for _ in range(3):
            x1 = rng.uniform()
            x2 = 1 - x1
            rhs = 0.0
            for q in range(n // 2 + 1):
                f = comb(n, q) - (comb(n, q - 1) if q else 0)
                k = n - 2 * q
                schur = (x1 * x2) ** q * sum(x1 ** i * x2 ** (k - i) for i in range(k + 1))
                rhs += f * schur * float(vals[q]) / LN2
            assert abs(rhs - S_L([x1, x2], L)) < 1e-9
    out("checked: two independent character formulas agree exactly; "
        "sum_lambda f^lambda s_lambda(x) v_lambda = S_L(x) at 3 random spectra per L")
    for rows in (3, 4):
        out(f"at most {rows} rows (d_A = {rows}): L, min v, max v (bits), maximising lambda, log2 d_A = {np.log2(rows):.4f}")
        top = (Fraction(-1), None, None)
        prev = None
        rises = []
        for L in range(1, 21):
            vals = [(v_lambda_ln2(l), l) for l in partitions(L + 1, rows)]
            for v, l in vals:
                assert v == v_lambda_ln2(l, chi_frobenius)
                assert (v == 0) if l == (L + 1,) else (v > 0)
            m = max(vals)
            top = max(top, (m[0], L, m[1]))
            if prev is not None and m[0] > prev:
                rises.append(L)
            prev = m[0]
            out(f"  L={L:2d}  min {float(min(vals)[0]) / LN2:.4f}  max {float(m[0]) / LN2:.4f}  {m[1]}")
        out(f"  largest: {float(top[0]) / LN2:.4f} (ln2*v = {top[0]}) at L={top[1]}, lambda={top[2]}; "
            f"the maximum rises from L-1 to L at L = {rises}")
    out("asserted there: rim-hook and Frobenius characters agree exactly; v_lambda = 0 at lambda=(L+1), > 0 elsewhere")
    out("every diagram with L+1 boxes: L, number of diagrams, min ln2*v, attained at, max ln2*v, attained at, "
        "crude = sum_{j<=L} 2^j/j, spread minus crude")
    for L in range(1, 12):
        vals = [(v_lambda_ln2(l), l) for l in partitions(L + 1, L + 1)]
        crude = sum(Fraction(2 ** j, j) for j in range(1, L + 1))
        lo, hi = min(vals), max(vals)
        assert hi == (crude, (1,) * (L + 1)) and max(abs(v) for v, _ in vals) <= crude
        out(f"  L={L:2d}  {len(vals):3d}  {lo[0]}  {lo[1]}  {hi[0]}  (1^{L + 1})  {float(crude):.4f}  {hi[0] - lo[0] - crude}")
    neg = [(v, l) for v, l in vals if v < 0]
    out(f"negative values at L=11 (12 boxes): " + "; ".join(f"ln2*v = {v} = {float(v):.6f}, v = {float(v) / LN2:.6f} bits at {l}" for v, l in neg))
    for v, l in neg:
        assert v == v_lambda_ln2(l, chi_frobenius)
    out("  confirmed by the Frobenius characters")
    return vtable


# ---------------------------------------------------------------- (4)-(6) Chebyshev cut
def beta(m):
    if m == 0:
        return 0.5 - LN2
    if m == 1:
        return LN2 - 0.75
    return 1 / ((m - 1) * m * (m + 1))


def q_cut(x, L):
    th = np.arccos(np.clip(1 - 2 * np.asarray(x, float), -1, 1))
    return -sum(beta(m) * np.cos(m * th) for m in range(L + 1)) / LN2


def q_star(x, L):
    return q_cut(x, L) - q_cut(0.0, L)


def h2(t):
    t = np.asarray(t, float)
    a = np.where(t > 0, t, 1.0)
    b = np.where(t < 1, 1 - t, 1.0)
    return -(np.where(t > 0, t * np.log2(a), 0) + np.where(t < 1, (1 - t) * np.log2(b), 0))


def best_uniform(L, M=6001):
    th = np.linspace(0, np.pi, M)
    t = 0.5 * (1 - np.cos(th))
    y = h2(t)
    B = np.polynomial.chebyshev.chebvander(2 * t - 1, L)
    c = np.zeros(L + 2)
    c[-1] = 1
    A = np.vstack([np.hstack([B, -np.ones((M, 1))]), np.hstack([-B, -np.ones((M, 1))])])
    res = linprog(c, A_ub=A, b_ub=np.concatenate([y, -y]),
                  bounds=[(None, None)] * (L + 1) + [(0, None)], method="highs")
    return res.x[-1]


def part456(rng):
    out("\n== (6) cosine coefficients of -x log2 x at x = sin^2(theta/2) ==")
    th = np.linspace(0, np.pi, 400001)
    x = np.sin(th / 2) ** 2
    hx = np.where(x > 0, -x * np.log2(np.where(x > 0, x, 1)), 0)
    worst = 0
    for m in range(0, 11):
        cm = (1 if m else 0.5) * 2 / np.pi * np.trapezoid(hx * np.cos(m * th), th)
        worst = max(worst, abs(cm + beta(m) / LN2))
    assert worst < 1e-8
    out(f"max_m<=10 |quadrature - (-beta_m/ln2)| = {worst:.1e}")

    out("\n== (4) Chebyshev cut: 0 <= h - q*_L <= 2 eta_L = 1/(ln2 L(L+1)) per eigenvalue ==")
    xs = np.linspace(0, 1, 200001)
    hxs = np.where(xs > 0, -xs * np.log2(np.where(xs > 0, xs, 1)), 0)
    states = [schmidt(haar(rng, 4)) for _ in range(2000)]
    for L in (1, 2, 3, 5, 10, 15, 20):
        e = hxs - q_star(xs, L)
        bound = 1 / (LN2 * L * (L + 1))
        errs = [entropy_bits(s) - float(q_star(s, L).sum()) for s in states]
        assert e.min() >= -1e-12 and e.max() <= bound + 1e-12
        assert min(errs) >= -1e-12 and max(errs) <= 2 * bound + 1e-12
        out(f"L={L:2d}  grid: min {e.min():.1e} max {e.max():.6f} bound {bound:.6f};  "
            f"two-qubit random: max S-S*_L {max(errs):.6f} <= 2*bound {2 * bound:.6f}")

    out("\n== (5) best uniform approximation of h_2 on [0,1] (LP on 6001 Chebyshev-spaced points; numerical) ==")
    out("L  E_L(grid LP)  lower 1/(8ln2(2L+1)(2L+2))  upper 1/(2ln2 L(L-1))  L^2*E_L (bits)  L^2*E_L*ln2 (nats)")
    for L in (2, 3, 4, 6, 8, 10, 14, 20):
        E = best_uniform(L)
        lo = 1 / (8 * LN2 * (2 * L + 1) * (2 * L + 2))
        up = 1 / (2 * LN2 * L * (L - 1))
        assert lo <= E <= up
        out(f"{L:2d}  {E:.6f}  {lo:.6f}  {up:.6f}  {L * L * E:.4f}  {L * L * E * LN2:.4f}")


def part7():
    out("\n== (7) Statement 4 along z(s) = (|00> + s|Phi+>)/norm, s -> 0 ==")
    phi = np.array([1, 0, 0, 1]) / np.sqrt(2)
    e00 = np.array([1, 0, 0, 0], float)
    for s in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        z = e00 + s * phi
        z = z / np.linalg.norm(z)
        Z = z.reshape(2, 2)
        sig = Z @ Z.T
        u = 1 - np.trace(sig @ sig)
        S = entropy_bits(np.linalg.eigvalsh(sig))
        out(f"s={s:.0e}  u=1-tr sigma^2={u:.3e}  S={S:.3e}  S/(s^2 log2(1/s))={S / (s * s * np.log2(1 / s)):.4f}")


def part8():
    import mpmath as mp
    mp.mp.dps = 60
    ln2 = mp.log(2)

    def b(m):
        if m == 1:
            return ln2 - mp.mpf(3) / 4
        return mp.mpf(1) / ((m - 1) * m * (m + 1))

    out("\n== (8) Chebyshev cut S*_L: sector values of its level-L representative ==")
    for rows in (2, 3):
        for L in (2, 4, 6, 8, 10, 14):
            # q_L(x) = -(1/ln2) sum_{m=1}^L b_m (T_m(1-2x) - 1), expanded in powers of x
            T = [[mp.mpf(1)], [mp.mpf(0), mp.mpf(1)]]
            for k in range(2, L + 1):
                a = [mp.mpf(0)] + [2 * c for c in T[k - 1]]
                c2 = T[k - 2] + [mp.mpf(0)] * (len(a) - len(T[k - 2]))
                T.append([a[i] - c2[i] for i in range(len(a))])
            coef = [mp.mpf(0)] * (L + 1)
            for m in range(1, L + 1):
                for i, tc in enumerate(T[m]):
                    for k in range(i + 1):
                        coef[k] += -b(m) / ln2 * tc * comb(i, k) * (-2) ** k
            coef[0] = mp.mpf(0)
            vals = []
            for lam in partitions(L, rows):
                f = flam(lam)
                vals.append(sum(coef[l] * chi_cycle(lam, l) / f for l in range(1, L + 1)))
            out(f"rows={rows} L={L:2d}  min {float(min(vals)):.4f}  max {float(max(vals)):.4f}  "
                f"max|coefficient of Tr sigma^l| {float(max(abs(c) for c in coef)):.4g}")


# ---------------------------------------------------------------- (9) the circle
def b_words(N, n, L):
    """ln2 * (diagonal entry at occupation n of the Hamiltonian of S_L), by running over the words."""
    tot = Fraction(0)
    words = list(itertools.combinations(range(N), n))
    for w in words:
        ones = set(w)
        for j in range(1, L + 1):
            if all((i in ones) != (0 in ones) for i in range(1, j + 1)):
                tot += Fraction(1, j)
    return tot / len(words)


def b_sum(N, n, L):
    """The same entry as the finite sum over j."""
    return sum((n * Fraction(comb(N - n, j)) + (N - n) * Fraction(comb(n, j))) / (N * comb(N - 1, j) * j)
               for j in range(1, L + 1))


def kap(m):
    return sum((Fraction(1, i) for i in range(1, m + 1)), Fraction(0))


def b_closed(N, n):
    """The closed form at L = N-1."""
    t = kap(N - 1)
    if n > 0:
        t -= Fraction(n, N) * kap(n - 1)
    if n < N:
        t -= Fraction(N - n, N) * kap(N - n - 1)
    return t


def part9():
    out("\n== (9) on the circle: pure rebits cos(theta/2)|00> + sin(theta/2)|11> ==")
    M = 4096
    th = 2 * np.pi * np.arange(M) / M
    c = np.cos(th)
    p = (1 + c) / 2
    worst, degs = 0, []
    for L in range(1, 21):
        S = np.sin(th) ** 2 / (4 * LN2) * sum(((1 + c) ** (j - 1) + (1 - c) ** (j - 1)) / (j * 2 ** (j - 1))
                                             for j in range(1, L + 1))
        S0 = sum((p * (1 - p) ** j + (1 - p) * p ** j) / j for j in range(1, L + 1)) / LN2
        worst = max(worst, np.abs(S - S0).max())
        assert np.abs(np.fft.rfft(S0)[1::2]).max() / M < 1e-14
        # exact degree: S0*ln2 as a polynomial in cos(theta), rational coefficients
        P = np.zeros(L + 2, dtype=object) + Fraction(0)
        for j in range(1, L + 1):
            for i in range(0, j, 2):
                q = Fraction(2 * comb(j - 1, i), 4 * j * 2 ** (j - 1))
                P[i] += q
                P[i + 2] -= q
        degs.append(max(i for i in range(L + 2) if P[i] != 0))
        assert degs[-1] == 2 * ((L + 1) // 2)
    assert worst < 1e-13
    out(f"closed form of S_L(theta) against the spectrum, L<=20: {worst:.1e}; odd frequencies vanish; "
        f"exact degree in cos(theta), L=1..20: {degs}")
    for N in range(2, 11):
        for n in range(N + 1):
            for L in range(1, N):
                assert b_words(N, n, L) == b_sum(N, n, L)
    for N in range(2, 61):
        for n in range(N + 1):
            assert b_sum(N, n, N - 1) == b_closed(N, n)
    out("entries b_n: words = finite sum (N<=10, every L<N); finite sum = closed form at L=N-1 (N<=60), exact")
    dev = 0
    for L, N in ((1, 2), (2, 3), (3, 4), (1, 3), (2, 4)):
        H, _ = build_K(L, N)
        V = np.zeros((4 ** N, N + 1))
        for w in itertools.product((0, 1), repeat=N):
            V[int("".join(str(3 * a) for a in w), 4), sum(w)] = 1
        V /= np.linalg.norm(V, axis=0)
        dev = max(dev, np.abs(V.T @ H @ V - np.diag([float(b_sum(N, n, L)) / LN2 for n in range(N + 1)])).max())
    assert dev < 1e-12
    out(f"swap-built Hamiltonian on span(|00>,|11>), (L,N) = (1,2),(2,3),(3,4),(1,3),(2,4): max deviation from diag(b_n) {dev:.1e}")
    M = 2 ** 18
    f = h2((1 + np.cos(2 * np.pi * np.arange(M) / M)) / 2)
    F = np.fft.rfft(f).real / M
    dev = max([abs(F[0] - (2 - 1 / LN2))] + [abs(F[l] + 1 / (LN2 * l * (l * l - 1))) for l in range(2, 41, 2)]
              + [abs(F[l]) for l in range(1, 41, 2)])
    assert dev < 1e-13
    out(f"Fourier coefficients of the cost, |l|<=40: max deviation {dev:.1e}")
    out("tau_L = max|f - f_L| (f_L the Fourier partial sum), bound = (1/(2ln2(e+1)(e+2)))(1+2/(e+3)), e=2 floor(L/2)")
    out("L  tau_2L/4  E_L(grid LP)  tau_L  bound  1/(2ln2 L(L-1))")

    def tau(L):      # the discarded coefficients all have one sign; sum of 2/((l-1)l(l+1))/ln2, even l > L
        head = sum(2 / ((l - 1) * l * (l + 1)) for l in range(2, L + 1, 2))
        return (2 * LN2 - 1 - head) / LN2

    tt = 2 * np.pi * np.arange(4096) / 4096
    ft = h2((1 + np.cos(tt)) / 2)
    for L in (1, 2, 3, 4, 6, 8, 10, 14, 20):
        fL = (2 - 1 / LN2) - sum(2 * np.cos(l * tt) / (l * (l * l - 1)) for l in range(2, L + 1, 2)) / LN2
        t = tau(L)
        assert abs(np.abs(fL - ft).max() - t) < 1e-10
        # the Chebyshev cut is the partial sum minus 1/(ln2 L(L+1))
        assert np.abs(q_star((1 + np.cos(tt)) / 2, L) + q_star((1 - np.cos(tt)) / 2, L) - (fL - 1 / (LN2 * L * (L + 1)))).max() < 1e-10
        e = 2 * (L // 2)
        bound = (1 + 2 / (e + 3)) / (2 * LN2 * (e + 1) * (e + 2))
        E = best_uniform(L)
        weak = 1 / (2 * LN2 * L * (L - 1)) if L > 1 else float("inf")
        assert tau(2 * L) / 4 <= E <= t + 1e-9 and t <= bound < weak
        out(f"{L:2d}  {tau(2 * L) / 4:.6f}  {E:.6f}  {t:.6f}  {bound:.6f}  {weak:.6f}")
    out("asserted: max|f-f_L| on 4096 angles = tau_L; S*_L = f_L - 1/(ln2 L(L+1)); tau_2L/4 <= E_L <= tau_L <= bound < 1/(2ln2 L(L-1))")


def main():
    rng = np.random.default_rng(SEED)
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True,
                             text=True, cwd=os.path.dirname(__file__)).stdout.strip()
    except OSError:
        rev = "unknown"
    out("# sh-series check. Command: bin/light -- .venv/bin/python -B test/sh-series/check_sh-series.py")
    out(f"# seed {SEED}; git {rev}; all assertions passed if this file is complete (last line 'ALL CHECKS PASSED')")
    part1(rng)
    vtable = part3(rng)
    part2(rng, vtable)
    part456(rng)
    part7()
    part8()
    part9()
    out("\nALL CHECKS PASSED")
    with open(OUT, "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
