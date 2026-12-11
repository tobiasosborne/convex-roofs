"""Check node sh-rates in the smallest case: two qubits.

Questions.
  A. Repeated blocks (Statement 1). For the source of two condensates
     mu = 1/2 delta_{|00>} + 1/2 delta_{Phi},  Phi = (|00>+|11>)/sqrt2,
     whose mean entropy is 1/2, are the two computable lower bounds on
     D_->(Gamma_N[mu])/N (the hashing value and the Schur yield) at least
     1/2 - log2(D_N)/N and 1/2 - delta_N^S respectively, and at most 1/2?
  B. One growing block (Statement 2). Does Matsumoto's random variable
     X_N = -(1/N) log2(p_lambda / f^lambda) split into two lumps, near
     ess inf s = 0 and near ess sup s = 1, with mass 1/2 each?  And do the
     explicit tail bounds of Statement 2, step <1>2, hold for one non-flat
     qubit spectrum (0.8, 0.2)?
  C. Distillation from copies is not a roof (Statement 5), at s = 1/2:
     E_D(rho_s) = 1 - h2((1-s)/2), E_F(rho_s) = E_C(rho_s) = F(s), and the
     gap identity F(s) - E_D = g(q) + g(p), g(x) = h2(x) - 4x(1-x).
     Also the flat two-ray law of rho_s, the weight of the atom |00>, and
     the three-by-three example of Statement 4.
  D. Two limits (Statement 3) at s = 1/2: dual lower bounds on L_N^S(rho_s)
     next to the lower bound F(s) - log2(N+1)/N for condensate sources.
  E. (wave 6) The elementary converse of Statement 5, step <2>4: for every
     threshold test t on n bits, Q^n(t) >= 2^{-n(D+d)} (P^n(t) - P^n[l_n > D+d]),
     P = ((1+s)/2, (1-s)/2), Q = (1/2, 1/2), D = 1 - h2((1-s)/2); exact rationals.
     And the best exponent -log2 Q^n(t)/n at P^n(t) >= 0.95 against D.
  F. (wave 6) Statement 1, step <2>1: from Phi_K both parties' local isometry
     i -> (i mod L, floor(i/L)) and discarding leave a state whose overlap with
     Phi_L is exactly L m/K + (K - L m)/(K L), m = floor(K/L), hence at least
     1 - L/K (dense linear algebra, K <= 12).
  G. (wave 6) Statement 1 with the reader's rank r_min in place of d_A: random
     few-atom condensate sources on a plane V inside A0 (x) C^3, A0 a random
     plane of C^3 (so r_A = 2 < d_A = 3). Type projectors of (C^3)^{(x)N} are
     computed independently, as eigenspaces of the sum of all transpositions
     (content sums are distinct for N <= 4). Checks: types with three rows
     have zero probability; Schur yield >= N (sbar - delta_N^S[2]); hashing
     value S(B^N) - S(Gamma) >= N sbar - log2(N+1); both <= N sbar.
  I. (round 2) Statement 7: D(rho||Delta rho) = S(rho_B) - S(rho) on the logical ball of
     W, and F(|x|) >= hashing value on a grid of the disc.
  J. (round 2) Statement 6(vi): the random-phase source, its spectrum and entropy bounds.
  H. (wave 6) On the circle and Statement 6: log2(N+1) <= log2 D with
     rb-formation's D = (j*+1)(N+1-j*); the per-use window bound
     log2(e(1 + min(r^n, r_min^{2n})/N))/n at r = r_min = 2 for N = 2^n, 4^n,
     next to bo-limits' Statement 5 bound (1/2n) log2(2e(1 + 4^n/N)).

Command, from the repository root:
    bin/light -- .venv/bin/python test/sh-rates/check_sh-rates.py [--write-runs]

Output: scratch/sh-rates/check_sh-rates.json, or runs/sh-rates/check_sh-rates.json
with --write-runs (parameters, numbers, git commit).
Deterministic (random draws only in C, G, I, J, seed 20261208). Exact integer
and rational arithmetic where stated; logarithms in double precision.
Comparison tolerance TOL = 1e-12 unless stated.
"""

import itertools
import json
import os
import subprocess
import sys
from fractions import Fraction
from math import comb, log2, sqrt, isclose

import numpy as np
import sympy as sp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar

TOL = 1e-12
SEED = 20261208
OUT_SCRATCH = "scratch/sh-rates/check_sh-rates.json"
OUT_RUNS = "runs/sh-rates/check_sh-rates.json"


def h2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def F(s):
    return h2(0.5 * (1 - sqrt(1 - s * s)))


def flog2(q):
    """log2 of a positive Fraction or int with huge numerator/denominator."""
    q = Fraction(q)
    return log2(q.numerator) - log2(q.denominator)


def f_dim(N, j):
    """Dimension f^(N-j,j) of the permutation action, two-row diagram."""
    return comb(N, j) - (comb(N, j - 1) if j else 0)


def schur_probs_qubit(N, a, b):
    """p_j = tr(Pi_(N-j,j) sigma^{(x)N}) for a qubit sigma with eigenvalues a, b.

    Exact in rational arithmetic when a, b are Fractions:
    p_j = f_j * (a^{N-j+1} b^j - b^{N-j+1} a^j)/(a-b), and for a = b the
    limit f_j (N-2j+1) a^N (dim U_(N-j,j) = N-2j+1).
    """
    out = []
    for j in range(N // 2 + 1):
        f = f_dim(N, j)
        if a == b:
            s_lam = (N - 2 * j + 1) * a ** N
        else:
            s_lam = (a ** (N - j + 1) * b ** j - b ** (N - j + 1) * a ** j) / (a - b)
        out.append(f * s_lam)
    return out


# ---------------------------------------------------------------- Part A
def part_a(Ns):
    rows = []
    half = Fraction(1, 2)
    for N in Ns:
        DN = N + 1  # dim Sym^N V, V = span{|00>,|11>}, r = 2
        # Schur error term for a qubit Alice: sum of dim U_(N-j,j) = N-2j+1.
        sumU = sum(N - 2 * j + 1 for j in range(N // 2 + 1))
        deltaS = log2(sumU) / N
        # Hashing value S(B^N) - S(Gamma), exact spectra.
        ov = 2.0 ** (-N / 2)  # <00..0|Phi^{(x)N}>
        evG = [0.5 * (1 + ov), 0.5 * (1 - ov)]
        SG = -sum(x * log2(x) for x in evG if x > 0)
        top = 0.5 + 2.0 ** (-N - 1)
        rest = 2.0 ** (-N - 1)
        SB = -top * log2(top) - (2 ** N - 1) * rest * log2(rest)
        hashing = (SB - SG) / N
        # Schur yield tr(C_N Gamma)/N: product condensate yields 0; Bell
        # condensate has Alice's state I/2, p_j = f_j (N-2j+1)/2^N.
        pb = schur_probs_qubit(N, half, half)
        assert sum(pb) == 1  # exact
        bell_yield = sum(float(p) * log2(f_dim(N, j)) for j, p in enumerate(pb)) / N
        schur = 0.5 * bell_yield
        lb_dim = 0.5 - log2(DN) / N
        lb_schur = 0.5 - deltaS
        ok = (hashing >= lb_dim - TOL and schur >= lb_schur - TOL
              and hashing <= 0.5 + TOL and schur <= 0.5 + TOL)
        rows.append(dict(N=N, sbar=0.5, lower_dim=lb_dim, lower_schur=lb_schur,
                         hashing_over_N=hashing, schur_over_N=schur,
                         upper=0.5, ok=ok))
        assert ok, rows[-1]
    return rows


# ---------------------------------------------------------------- Part B
def part_b(Ns, cut_lo=0.1, cut_hi=0.9):
    """Law of X_N for the source of Part A, exact probabilities."""
    rows = []
    half = Fraction(1, 2)
    for N in Ns:
        pb = schur_probs_qubit(N, half, half)
        p = [half * x for x in pb]
        p[0] += half  # |00>^{(x)N} lies in the type (N) with certainty
        assert sum(p) == 1
        lo = mid = hi = Fraction(0)
        for j, pj in enumerate(p):
            if pj == 0:
                continue
            X = (log2(f_dim(N, j)) - flog2(pj)) / N
            if X <= cut_lo:
                lo += pj
            elif X >= cut_hi:
                hi += pj
            else:
                mid += pj
        rows.append(dict(N=N, P_X_le_0p1=float(lo), P_X_in_between=float(mid),
                         P_X_ge_0p9=float(hi)))
    return rows


def part_b_tails(Ns, a=Fraction(4, 5), eps=0.1):
    """Explicit tail bounds of Statement 2 for one qubit spectrum (a, 1-a)."""
    b = 1 - a
    S = h2(float(a))
    V = float(a) * (log2(float(a)) + S) ** 2 + float(b) * (log2(float(b)) + S) ** 2
    rows = []
    for N in Ns:
        p = schur_probs_qubit(N, a, b)
        assert sum(p) == 1
        Y = [log2(f_dim(N, j)) / N for j in range(len(p))]
        up = float(sum(pj for pj, y in zip(p, Y) if y > S + eps))
        down = float(sum(pj for pj, y in zip(p, Y) if y < S - eps))
        mean = float(sum(pj * Fraction(y) for pj, y in zip(p, Y)))
        sumU = sum(N - 2 * j + 1 for j in range(N // 2 + 1))
        deltaS = log2(sumU) / N
        bound_up = V / (N * eps ** 2)
        # lower tail bound: inf over eps' of (eps' + deltaS + logd * V/(N eps'^2))/(eps+eps'), logd = 1
        grid = np.linspace(1e-3, 1.0, 4000)
        bound_down = float(np.min((grid + deltaS + V / (N * grid ** 2)) / (eps + grid)))
        ok = up <= bound_up + TOL and down <= bound_down + TOL and mean >= S - deltaS - TOL
        rows.append(dict(N=N, S=S, variance=V, eps=eps, P_up=up, bound_up=bound_up,
                         P_down=down, bound_down=min(1.0, bound_down),
                         mean_Y=mean, S_minus_deltaS=S - deltaS, ok=ok))
        assert ok, rows[-1]
    return rows


# ---------------------------------------------------------------- Part C
def part_c(s=0.5):
    q = 0.5 * (1 - sqrt(1 - s * s))
    p = 0.5 * (1 - s)
    ED = 1 - h2(p)
    EF = F(s)
    hashing = 1 - h2(0.5 * (1 + s))  # S(rho_B) - S(rho_s)
    g = lambda x: h2(x) - 4 * x * (1 - x)
    gap = EF - ED
    assert isclose(gap, g(q) + g(p), abs_tol=TOL)
    assert isclose(hashing, ED, abs_tol=TOL)
    # Grid checks: g > 0 on (0, 1/2) and F(s) > 1 - h2((1-s)/2) on (0, 1).
    xs = np.linspace(1e-6, 0.5 - 1e-6, 200001)
    gmin = min(g(float(x)) for x in xs[::50])
    ss = np.linspace(1e-4, 1 - 1e-4, 20001)
    gaps = [F(float(t)) - (1 - h2(0.5 * (1 - float(t)))) for t in ss]
    assert gmin > 0 and min(gaps) > 0
    # Exact identities with sympy.
    S_ = sp.Rational(1, 2)
    qs = (1 - sp.sqrt(1 - S_ ** 2)) / 2
    ps = (1 - S_) / 2
    assert sp.simplify(4 * qs * (1 - qs) - S_ ** 2) == 0
    assert sp.simplify(4 * ps * (1 - ps) - (1 - S_ ** 2)) == 0
    # Flat two-ray law of rho_s in the logical basis |00>,|11>.
    rho = sp.Matrix([[S_ * 0 + sp.Rational(1, 2), S_ / 2], [S_ / 2, sp.Rational(1, 2)]])
    v1 = sp.Matrix([sp.sqrt(1 - qs), sp.sqrt(qs)])
    v2 = sp.Matrix([sp.sqrt(qs), sp.sqrt(1 - qs)])
    mean = (v1 * v1.T + v2 * v2.T) / 2
    assert sp.simplify(mean - rho) == sp.zeros(2, 2)
    # Weight of the atom |00> in some decomposition: w = 1/<00|rho^{-1}|00>.
    w = 1 / (rho.inv()[0, 0])
    assert sp.simplify(w - (1 - S_ ** 2) / 2) == 0
    rem = rho - w * sp.Matrix([[1, 0], [0, 0]])
    assert sp.simplify(rem.det()) == 0 and rem[1, 1] > 0
    # Three-by-three example: a|00> + b(|11>+|22>)/sqrt2 has entropy h2(x) + 1 - x, x = |a|^2.
    rng = np.random.default_rng(SEED)
    worst = 0.0
    for _ in range(200):
        a, bb = rng.normal(size=2) + 1j * rng.normal(size=2)
        nrm = sqrt(abs(a) ** 2 + abs(bb) ** 2)
        a, bb = a / nrm, bb / nrm
        Z = np.zeros((3, 3), complex)
        Z[0, 0] = a
        Z[1, 1] = Z[2, 2] = bb / sqrt(2)
        ev = np.linalg.eigvalsh(Z @ Z.conj().T)
        ent = -sum(e * log2(e) for e in ev if e > 1e-15)
        x = abs(a) ** 2
        worst = max(worst, abs(ent - (h2(x) + 1 - x)))
    assert worst < 1e-12
    xs2 = np.linspace(0, 0.5, 100001)
    smin = min(h2(float(x)) + 1 - float(x) for x in xs2)
    assert abs(smin - 1.0) < 1e-12
    return dict(s=s, q=q, p=p, E_D=ED, hashing_value=hashing, E_F_equals_E_C=EF,
                gap=gap, g_q=g(q), g_p=g(p), grid_min_g_on_0_half=gmin,
                grid_min_gap_on_0_1=min(gaps), atom_weight_00=float(w),
                three_by_three_entropy_formula_max_err=worst,
                three_by_three_min_s_on_0_half=smin)


# ---------------------------------------------------------------- Part D
def occupation_yields(N):
    """Diagonal of M_N on Sym^N span{|00>,|11>} (bo-formation, Two-qubit check)."""
    fs = [f_dim(N, j) for j in range(N // 2 + 1)]
    cum = np.cumsum([f * log2(f) for f in fs])
    return np.array([cum[min(n, N - n)] / comb(N, n) / N for n in range(N + 1)])


def dual_lower_bound(N, s):
    diag = occupation_yields(N)
    if N == 1:
        return 0.0
    n = np.arange(N)
    hop = np.sqrt((N - n) * (n + 1)) / N  # off-diagonal of dGamma(X)/N

    def neg_dual(v):
        lo = eigh_tridiagonal(diag, -v * hop, eigvals_only=True,
                              select="i", select_range=(0, 0))[0]
        return -(lo + v * s)

    res = minimize_scalar(neg_dual, bounds=(0.0, 50.0), method="bounded",
                          options=dict(xatol=1e-12))
    return -res.fun


def part_d(Ns, s=0.5):
    rows = []
    for N in Ns:
        lb = dual_lower_bound(N, s)
        restricted_lb = F(s) - log2(N + 1) / N
        rows.append(dict(N=N, L_N_S_dual_lower_bound=lb,
                         condensate_sources_lower_bound=restricted_lb, E_F=F(s)))
        assert lb <= F(s) + 1e-9
    return rows


# ---------------------------------------------------------------- Part E
def part_e(s=Fraction(1, 2), ns=(16, 64, 256), level=Fraction(19, 20), js=range(-4, 80)):
    """Statement 5, step <2>4, in exact rational arithmetic (round 2).

    (a) The inequality used in the proof, Q^n(t) >= (P^n(t) - P^n[P^n/Q^n > lam]) / lam,
        for every lam = 2^j (j in js, exact rationals) and every test t accepting all strings
        with fewer than k ones plus a fraction phi in {0, 1/3, 1/2, 1} of the strings with
        exactly k ones (all k). Exact Fractions throughout; no logarithm enters.
    (b) The most powerful test at power P^n(t) >= level (Neyman-Pearson: accept strings in
        decreasing order of probability; Q is uniform), deterministic (whole strings of the
        boundary weight) and fractional (a fraction of one string). Its exponent
        -log2 Q^n(t)/n is a floating-point logarithm of an exact rational (numerical).
    """
    P0 = (1 + s) / 2            # weight of Phi+ (bit 0)
    P1 = 1 - P0                 # weight of Phi- (bit 1), = p
    D = 1 - h2(float(P1))
    rows = []
    checked = 0
    for n in ns:
        cnt = [comb(n, k) for k in range(n + 1)]
        pstr = [P0 ** (n - k) * P1 ** k for k in range(n + 1)]        # one string of weight k
        qstr = Fraction(1, 2 ** n)
        Pk = [cnt[k] * pstr[k] for k in range(n + 1)]
        # (a)
        for j in js:
            lam = Fraction(2) ** j
            bad = sum(Pk[k] for k in range(n + 1) if pstr[k] > lam * qstr)
            cumP = Fraction(0)
            cumQ = Fraction(0)
            for k in range(n + 1):
                for phi in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1)):
                    Pt = cumP + phi * Pk[k]
                    Qt = cumQ + phi * cnt[k] * qstr
                    assert Qt * lam >= Pt - bad, (n, j, k, phi)
                    checked += 1
                cumP += Pk[k]
                cumQ += cnt[k] * qstr
        # (b) strings ordered by decreasing probability = increasing weight k (P0 > P1)
        cumP = Fraction(0)
        nstr = 0
        for k in range(n + 1):
            if cumP + Pk[k] >= level:
                need = level - cumP                      # probability still needed
                whole = -(-need // pstr[k])              # ceil: whole strings of weight k
                det_Q = Fraction(nstr + whole, 2 ** n)
                frac_Q = Fraction(nstr, 2 ** n) + (need / pstr[k]) * qstr
                assert cumP + whole * pstr[k] >= level and cumP + (whole - 1) * pstr[k] < level
                rows.append(dict(n=n, boundary_weight=k, accepted_strings=nstr + int(whole),
                                 exponent_deterministic=-flog2(det_Q) / n,
                                 exponent_fractional=-flog2(frac_Q) / n, D=D))
                break
            cumP += Pk[k]
            nstr += cnt[k]
    return dict(s=float(s), D=D, level=str(level), lambdas="2^j, j=%d..%d" % (min(js), max(js)),
                exact_inequalities_checked=checked, rows=rows)


# ---------------------------------------------------------------- Part F
def part_f(Kmax=12):
    """Message-free conversion Phi_K -> Phi_L: overlap L m/K + (K-Lm)/(KL) >= 1 - L/K."""
    worst = 0.0
    for K in range(1, Kmax + 1):
        for L in range(1, K + 1):
            m = K // L
            # local isometry i -> (first, second, flag), first in [0,L), second in [0, max(m, K-mL))
            S2 = max(m, K - m * L, 1)
            dim = L * S2 * 2

            def W(i):
                if i < m * L:
                    a, b, fl = i % L, i // L, 0
                else:
                    a, b, fl = 0, i - m * L, 1
                return (a * S2 + b) * 2 + fl

            psi = np.zeros((dim, dim))
            for i in range(K):
                psi[W(i), W(i)] = 1 / sqrt(K)
            # reshape: Alice index (a, rest), Bob index (a', rest'); trace out rest on both
            T = psi.reshape(L, S2 * 2, L, S2 * 2)
            tau = np.einsum('arbs,crds->abcd', T, T.conj()).reshape(L * L, L * L)
            phi = np.zeros(L * L)
            for a in range(L):
                phi[a * L + a] = 1 / sqrt(L)
            ov = float(phi @ tau @ phi)
            worst = max(worst, abs(ov - (L * m / K + (K - L * m) / (K * L))))
            assert ov >= 1 - L / K - TOL
    assert worst < 1e-12
    return dict(Kmax=Kmax, max_abs_error_vs_formula=worst)


# ---------------------------------------------------------------- Part G
def _transposition_sum(d, N):
    dim = d ** N
    J = np.zeros((dim, dim))
    idx = list(itertools.product(range(d), repeat=N))
    pos = {t: i for i, t in enumerate(idx)}
    for a in range(N):
        for b in range(a + 1, N):
            for i, t in enumerate(idx):
                u = list(t)
                u[a], u[b] = u[b], u[a]
                J[pos[tuple(u)], i] += 1
    return J


def _partitions(N):
    if N == 0:
        return [()]
    out = []

    def rec(n, mx, cur):
        if n == 0:
            out.append(tuple(cur))
            return
        for k in range(min(n, mx), 0, -1):
            rec(n - k, k, cur + [k])
    rec(N, N, [])
    return out


def _content(lam):
    return sum(j - i for i, row in enumerate(lam) for j in range(row))


def _hook_dim(lam):
    N = sum(lam)
    cols = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    prod = 1
    for i, row in enumerate(lam):
        for j in range(row):
            prod *= (row - j - 1) + (cols[j] - i - 1) + 1
    from math import factorial
    return factorial(N) // prod


def _vn(M):
    ev = np.linalg.eigvalsh((M + M.conj().T) / 2)
    ev = ev[ev > 1e-14]
    return float(-np.sum(ev * np.log2(ev)))


def part_g(Ns=(1, 2, 3, 4), trials=6, atoms=3, seed=SEED):
    rng = np.random.default_rng(seed)
    d = 3
    rows = []
    for N in Ns:
        J = _transposition_sum(d, N)
        evals, evecs = np.linalg.eigh(J)
        lams = [lam for lam in _partitions(N)]
        conts = {lam: _content(lam) for lam in lams}
        assert len(set(conts.values())) == len(lams)   # distinct for N <= 4
        proj = {}
        for lam in lams:
            sel = np.abs(evals - conts[lam]) < 1e-8
            Vl = evecs[:, sel]
            proj[lam] = Vl @ Vl.conj().T
        f = {lam: _hook_dim(lam) for lam in lams}
        dimU3 = {lam: int(round(np.trace(proj[lam]).real / f[lam])) for lam in lams}
        sumU2 = sum(N - 2 * j + 1 for j in range(N // 2 + 1))
        delta2 = log2(sumU2) / N
        delta3 = log2(sum(dimU3.values())) / N
        for _ in range(trials):
            Q0, _r = np.linalg.qr(rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)))
            A0 = Q0[:, :2]                                        # random plane of C^3
            # V = span of two random vectors of A0 (x) C^3
            Vb = []
            for _g in range(2):
                M = A0 @ (rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3)))
                Vb.append(M.reshape(9))
            Vq, _r = np.linalg.qr(np.array(Vb).T)
            w = rng.random(atoms)
            w = w / w.sum()
            vecs, sbar, yield_mix, ok_rows = [], 0.0, 0.0, True
            sigmasB = []
            for a in range(atoms):
                c = rng.normal(size=2) + 1j * rng.normal(size=2)
                v = Vq @ c
                v = v / np.linalg.norm(v)
                Z = v.reshape(3, 3)
                sigA = Z @ Z.conj().T
                sigB = (Z.T @ Z.conj())
                sP = _vn(sigA)
                sbar += w[a] * sP
                big = sigA
                for _k in range(N - 1):
                    big = np.kron(big, sigA)
                pl = {lam: float(np.trace(proj[lam] @ big).real) for lam in lams}
                three_rows = sum(pl[lam] for lam in lams if len(lam) >= 3)
                assert abs(three_rows) < 1e-10
                yield_mix += w[a] * sum(pl[lam] * log2(f[lam]) for lam in lams)
                vecs.append(v)
                sigmasB.append(sigB)
            # hashing value: S(Gamma_{B^N}) - S(Gamma), Gamma = sum_a w_a (v_a v_a^*)^{(x)N}
            G = np.array([[sqrt(w[a] * w[b]) * (np.vdot(vecs[a], vecs[b]) ** N)
                           for b in range(atoms)] for a in range(atoms)])
            SG = _vn(G)
            GB = 0
            for a in range(atoms):
                big = sigmasB[a]
                for _k in range(N - 1):
                    big = np.kron(big, sigmasB[a])
                GB = GB + w[a] * big
            SB = _vn(GB)
            hashing = SB - SG
            okk = (yield_mix >= N * (sbar - delta2) - 1e-9 and hashing >= N * sbar - log2(N + 1) - 1e-9
                   and yield_mix <= N * sbar + 1e-9 and hashing <= N * sbar + 1e-9)
            assert okk, (N, yield_mix, hashing, sbar)
            rows.append(dict(N=N, sbar=sbar, schur_over_N=yield_mix / N, hashing_over_N=hashing / N,
                             lower_schur_rmin=sbar - delta2, lower_schur_dA=sbar - delta3,
                             lower_dim=sbar - log2(N + 1) / N))
    return rows


# ---------------------------------------------------------------- Part H
def part_h(Nmax=400, ns=range(1, 11)):
    worst = None
    for N in range(1, Nmax + 1):
        js = N // 2
        D = (js + 1) * (N + 1 - js)
        assert D >= N + 1
        gap = log2(D) - log2(N + 1)
        worst = gap if worst is None else min(worst, gap)
    from math import e
    table = []
    for n in ns:
        for label, N in (("2^n", 2 ** n), ("4^n", 4 ** n)):
            window = log2(e * (1 + min(2 ** n, 4 ** n) / N)) / n
            schur = log2(2 * e * (1 + 4 ** n / N)) / (2 * n)
            table.append(dict(n=n, N=label, window_per_use=window, bo_limits_st5_per_use=schur))
    return dict(Nmax=Nmax, min_log2D_minus_log2_Nplus1=worst, statement6_circle=table)


# ---------------------------------------------------------------- Part I
def _logm_psd(M):
    ev, U = np.linalg.eigh((M + M.conj().T) / 2)
    return ev, U


def _relent(rho, sigma):
    """D(rho||sigma) in bits, supp rho inside supp sigma (dense, numerical)."""
    er, Ur = _logm_psd(rho)
    es, Us = _logm_psd(sigma)
    lr = np.where(er > 1e-14, np.log2(np.clip(er, 1e-300, None)), 0.0)
    mask = es > 1e-14
    ls = Us[:, mask] @ np.diag(np.log2(es[mask])) @ Us[:, mask].conj().T
    return float(np.sum(er * lr) - np.trace(rho @ ls).real)


def part_i(trials=200, grid=81, seed=SEED):
    """Statement 7 on the logical ball of W = span{|00>,|11>} (round 2), numerical.

    (a) D(rho || Delta rho) = h2((1+z)/2) - h2((1+|r|)/2) = S(rho_B) - S(rho) for random
        logical Bloch vectors r (Delta deletes the off-diagonal entries in |00>,|11>).
    (b) On a grid of the closed real disc, F(|x|) >= h2((1+z)/2) - h2((1+|m|)/2), with
        equality on the diameter x = 0, and the smallest gap at |x| >= 0.05 inside |m| <= 0.999.
    """
    rng = np.random.default_rng(seed)
    worst = 0.0
    for _ in range(trials):
        v = rng.normal(size=3)
        v = v / np.linalg.norm(v) * rng.random() ** (1 / 3) * 0.999
        x, y, z = v
        rho = 0.5 * np.array([[1 + z, x - 1j * y], [x + 1j * y, 1 - z]])
        delta = np.diag(np.diag(rho))
        lhs = _relent(rho, delta)
        rB = h2((1 + z) / 2) - h2((1 + np.linalg.norm(v)) / 2)
        worst = max(worst, abs(lhs - rB))
    assert worst < 1e-10
    gaps_x0 = 0.0
    min_gap = None
    for z in np.linspace(-1, 1, grid):
        for x in np.linspace(-1, 1, grid):
            m = sqrt(z * z + x * x)
            if m > 1:
                continue
            d = h2((1 + z) / 2) - h2((1 + min(m, 1.0)) / 2)
            gap = F(min(abs(x), 1.0)) - d
            assert gap >= -1e-12, (z, x, gap)
            if abs(x) < 1e-12:
                gaps_x0 = max(gaps_x0, abs(gap))
            elif abs(x) >= 0.05 and m <= 0.999:
                min_gap = gap if min_gap is None else min(min_gap, gap)
    return dict(max_abs_error_relent_identity=worst, max_abs_gap_on_x0=gaps_x0,
                min_gap_off_diameter=min_gap, grid=grid)


# ---------------------------------------------------------------- Part J
def part_j(cases=((1, 1), (1, 2), (1, 3), (2, 2), (1, 4)), seed=SEED):
    """Statement 6(vi): the random-phase source (round 2), numerical, exact phase average.

    For a random state rho on W (logical Bloch vector r), w, e_i = spectrum and eigenvectors of
    rho^{(x)n}. The source draws independent phases theta_i and emits the condensate of
    sum_i sqrt(w_i) e^{i theta_i} e_i. Averaging over theta_i in the (N+1)-th roots of unity is
    exact for the matrix entries of N copies. Checks: one-particle marginal = rho^{(x)n};
    spectrum of G = law of the occupation vector of N draws from w; S(G) >= N n S(rho) - log2 N!;
    S(G_B) <= N n S(rho_B); and the two bounds of Statement 6(vi).
    """
    from math import factorial
    rng = np.random.default_rng(seed)
    rows = []
    for (n, N) in cases:
        v = rng.normal(size=3)
        v = v / np.linalg.norm(v) * 0.8
        x, y, z = v
        rl = 0.5 * np.array([[1 + z, x - 1j * y], [x + 1j * y, 1 - z]])   # logical
        emb = np.zeros((4, 2))
        emb[0, 0] = emb[3, 1] = 1.0                                         # |0>->|00>, |1>->|11>
        rho = emb @ rl @ emb.T
        rn = rho
        for _ in range(n - 1):
            rn = np.kron(rn, rho)
        # reorder rho^{(x)n} from (A1B1)(A2B2).. is fine: one particle = n pairs
        w, E = np.linalg.eigh(rn)
        keep = w > 1e-12
        w, E = w[keep], E[:, keep]
        L = len(w)
        dim1 = rn.shape[0]
        M = N + 1
        G = np.zeros((dim1 ** N, dim1 ** N), complex)
        npts = 0
        for ks in itertools.product(range(M), repeat=L):
            ph = np.exp(2j * np.pi * np.array(ks) / M)
            psi = E @ (np.sqrt(w) * ph)
            big = psi
            for _ in range(N - 1):
                big = np.kron(big, psi)
            G += np.outer(big, big.conj())
            npts += 1
        G /= npts
        # one-particle marginal (trace out particles 2..N)
        G1 = np.trace(G.reshape(dim1, dim1 ** (N - 1), dim1, dim1 ** (N - 1)), axis1=1, axis2=3)
        err_marg = float(np.max(np.abs(G1 - rn)))
        # occupation law
        occ = {}
        for word in itertools.product(range(L), repeat=N):
            c = tuple(word.count(i) for i in range(L))
            occ[c] = occ.get(c, 0.0) + float(np.prod(w[list(word)]))
        law = np.sort(np.array(list(occ.values())))[::-1]
        spec = np.sort(np.linalg.eigvalsh((G + G.conj().T) / 2))[::-1][:len(law)]
        err_spec = float(np.max(np.abs(spec - law)))
        SG = _vn(G)
        S_rho = _vn(rl)
        S_rhoB = h2((1 + z) / 2)
        # Bob's state: particles are (A1 B1 ... An Bn); trace out all A's
        dimp = 2 * n * N
        T = G.reshape([2] * dimp + [2] * dimp)
        a_axes = [2 * k for k in range(n * N)]
        # partial trace over A qubits
        GB = T
        for cnt_, ax in enumerate(sorted(a_axes, reverse=True)):
            nd = GB.ndim // 2
            GB = np.trace(GB, axis1=ax, axis2=ax + nd)
        GB = GB.reshape(2 ** (n * N), 2 ** (n * N))
        SGB = _vn(GB)
        d_rho = S_rhoB - S_rho
        upper = (SGB - SG) / (n * N)                     # Statement 7 bound on E_D(G)/(nN)
        upper2 = d_rho + log2(factorial(N)) / (n * N)    # Statement 6(vi) bound
        assert err_marg < 1e-10 and err_spec < 1e-10
        assert SG >= N * n * S_rho - log2(factorial(N)) - 1e-9
        assert SGB <= N * n * S_rhoB + 1e-9
        assert upper <= upper2 + 1e-9
        rows.append(dict(n=n, N=N, err_marginal=err_marg, err_spectrum=err_spec, S_G=SG,
                         NnS_minus_log2Nfact=N * n * S_rho - log2(factorial(N)),
                         S_GB=SGB, NnS_B=N * n * S_rhoB, hashing_d=d_rho,
                         ED_upper_per_use=upper, statement6_upper=upper2))
    return rows


def main():
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True).stdout.strip()
    except Exception:
        rev = "unknown"
    result = dict(
        node="sh-rates",
        command="bin/light -- .venv/bin/python test/sh-rates/check_sh-rates.py"
                + (" --write-runs" if "--write-runs" in sys.argv[1:] else ""),
        git_head=rev, seed=SEED, tolerance=TOL,
        A_repeated_blocks=part_a([1, 2, 3, 4, 5, 6, 8, 12, 16, 32, 64]),
        B_one_block_law=part_b([10, 100, 1000, 4000]),
        B_tail_bounds=part_b_tails([100, 1000, 4000]),
        C_not_a_roof=part_c(0.5),
        D_two_limits=part_d([1, 2, 3, 4, 5, 6, 7, 8, 16, 32, 64]),
        E_converse=part_e(),
        F_conversion=part_f(),
        G_reader_rank=part_g(),
        H_circle_blocks=part_h(),
        I_hashing_on_W=part_i(),
        J_random_phase_source=part_j(),
    )
    OUT = OUT_RUNS if "--write-runs" in sys.argv[1:] else OUT_SCRATCH
    result["output"] = OUT
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    # Short console summary.
    for r in result["A_repeated_blocks"]:
        print("A N=%3d  lower(dim)=% .6f lower(Schur)=% .6f hashing/N=% .6f Schur/N=% .6f upper=0.5"
              % (r["N"], r["lower_dim"], r["lower_schur"], r["hashing_over_N"], r["schur_over_N"]))
    for r in result["B_one_block_law"]:
        print("B N=%4d  P(X<=0.1)=%.6f  P(0.1<X<0.9)=%.6f  P(X>=0.9)=%.6f"
              % (r["N"], r["P_X_le_0p1"], r["P_X_in_between"], r["P_X_ge_0p9"]))
    for r in result["B_tail_bounds"]:
        print("B tails N=%4d S=%.6f  P_up=%.3e<=%.3e  P_down=%.3e<=%.3e  meanY=%.6f>=%.6f"
              % (r["N"], r["S"], r["P_up"], r["bound_up"], r["P_down"], r["bound_down"],
                 r["mean_Y"], r["S_minus_deltaS"]))
    c = result["C_not_a_roof"]
    print("C s=1/2: E_D=%.10f  E_F=E_C=%.10f  gap=%.10f = g(q)+g(p)=%.10f+%.10f"
          % (c["E_D"], c["E_F_equals_E_C"], c["gap"], c["g_q"], c["g_p"]))
    for r in result["D_two_limits"]:
        print("D N=%3d  L_N^S >= %.6f   condensate sources >= %.6f   E_F=%.6f"
              % (r["N"], r["L_N_S_dual_lower_bound"], r["condensate_sources_lower_bound"], r["E_F"]))
    e_ = result["E_converse"]
    print("E converse: %d exact inequalities; D=%.8f" % (e_["exact_inequalities_checked"], e_["D"]))
    for r in e_["rows"]:
        print("E n=%3d boundary weight %d, %d strings: exponent det %.8f frac %.8f"
              % (r["n"], r["boundary_weight"], r["accepted_strings"], r["exponent_deterministic"], r["exponent_fractional"]))
    print("F conversion: max |overlap - (Lm/K + (K-Lm)/(KL))| = %.2e" % result["F_conversion"]["max_abs_error_vs_formula"])
    for r in result["G_reader_rank"]:
        print("G N=%d sbar=%.6f schur/N=%.6f >= %.6f (r_min) [%.6f with d_A]; hashing/N=%.6f >= %.6f"
              % (r["N"], r["sbar"], r["schur_over_N"], r["lower_schur_rmin"], r["lower_schur_dA"],
                 r["hashing_over_N"], r["lower_dim"]))
    h = result["H_circle_blocks"]
    print("H min(log2 D - log2(N+1)) for N<=%d: %.6f" % (h["Nmax"], h["min_log2D_minus_log2_Nplus1"]))
    for r in h["statement6_circle"]:
        print("H n=%2d N=%s window/use=%.4f  bo-limits St5/use=%.4f" % (r["n"], r["N"], r["window_per_use"], r["bo_limits_st5_per_use"]))
    i_ = result["I_hashing_on_W"]
    print("I relent identity max err %.2e; |gap| on x=0 <= %.2e; min gap off diameter %.6f"
          % (i_["max_abs_error_relent_identity"], i_["max_abs_gap_on_x0"], i_["min_gap_off_diameter"]))
    for r in result["J_random_phase_source"]:
        print("J n=%d N=%d marg err %.1e spec err %.1e S(G)=%.6f >= %.6f; S(G_B)=%.6f <= %.6f; ED/use <= %.6f <= %.6f (d=%.6f)"
              % (r["n"], r["N"], r["err_marginal"], r["err_spectrum"], r["S_G"], r["NnS_minus_log2Nfact"],
                 r["S_GB"], r["NnS_B"], r["ED_upper_per_use"], r["statement6_upper"], r["hashing_d"]))
    print("all checks passed; wrote", OUT)


if __name__ == "__main__":
    main()
