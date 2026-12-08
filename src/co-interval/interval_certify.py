"""co-interval / interval_certify.py -- the independent checker of node `co-interval`.

Question.  Given a candidate certificate produced by `co-level` (a one-body field W at level N)
or by `co-grid` (an ensemble: weights and rays), prove the inequality it stands for, in exact
integer/rational arithmetic or in floating point with a proved error bound.  This file imports
nothing from `src/co-level/` or `src/co-grid/` and shares no code with them.

What it proves (dictionary notation; `ρ` is always the exact rational state
ρ_* = (ρ̂ + ρ̂†)/2 / Tr ρ̂ built from the float input ρ̂):

* `level_lower(...)`: for a field W and a dyadic number c, the operator
  G = H_N - dΓ(W)/N - c·I on Sym^N V  (polynomial cost, `bo-lift`)  or
  G = M_N^- - dΓ(W)/N - c·I            (formation, `bo-formation`; M_N^- has rational lower
  bounds ℓ_λ ≤ log2 f^λ in place of log2 f^λ, so M_N ⪰ M_N^-)
  is positive semidefinite.  Then every Γ on Sym^N V with Γ^(1) = ρ has Tr(H_N Γ) ≥ Tr(Wρ) + c,
  so roof_f(ρ) ≥ L_N^pol(f;ρ) ≥ Tr(Wρ) + c  (resp. E_F(ρ) ≥ L_N^S(ρ) ≥ Tr(Wρ) + c).
  The matrix of G is built exactly, with integers, in the basis of the unnormalised symmetric
  vectors m_α = Σ (all strings with occupation α), whose Gram matrix is diag(N!/α!); positivity
  is then proved by `psd_certificate` (floating-point Cholesky with a proved residual bound).
* `ensemble_upper(...)`: for weights p_i ≥ 0 and rays z_i, the exact barycentre σ = Σ p_i P_i
  (normalised by s = Σ p_i) is compared with ρ in exact rationals; a t ∈ [0,1] is found with
  ρ - (1-t)σ/s ⪰ 0 (exact LDL), so ρ = (1-t)σ/s + tτ with τ a state, and by convexity of the roof
  roof_f(ρ) ≤ (1-t) Σ (p_i/s) f(P_i) + t·max f.  Each f(P_i) is replaced by a proved upper bound:
  exact for polynomial costs; for the entropy of entanglement a Schur--Horn bound
  S(σ_A) ≤ H(diag of σ_A in an exactly unitary rational basis), evaluated in interval arithmetic.

Error model for `psd_certificate` (stated, and used nowhere else): IEEE double, round to nearest,
unit roundoff u = 2^-53; every entry of a BLAS matrix product is a sum of products in which each
term passes through at most m roundings (m = inner dimension), hence
|fl(XY) - XY| ≤ γ_m |X||Y| entrywise with γ_m = m u/(1 - m u); a nonnegative sum has
fl ≥ (1 - γ_m)·exact; conversion int -> float and a single subtraction have relative error ≤ u.
Underflow is covered by an absolute slack.

Command (the checks): `bin/light -- .venv/bin/pytest test/co-interval`.
"""
from __future__ import annotations

import itertools
import math
from fractions import Fraction
from functools import lru_cache

import numpy as np
from mpmath import iv

U_ROUND = 2.0 ** -53
iv.prec = 120


# ---------------------------------------------------------------- exact helpers
def frac(x) -> Fraction:
    """Exact rational value of a float (or int / Fraction)."""
    return x if isinstance(x, Fraction) else Fraction(float(x)) if not isinstance(x, int) else Fraction(x)


def dyadic_ints(A):
    """Complex float array A = (Re + i Im) / 2^e with Re, Im integer object arrays.  Exact."""
    A = np.asarray(A, dtype=complex)
    fr = [Fraction(float(x)) for x in A.real.ravel()]
    fi = [Fraction(float(x)) for x in A.imag.ravel()]
    if not all(math.isfinite(float(x)) for x in fr + fi):
        raise ValueError("non-finite entry")
    e = max([f.denominator.bit_length() - 1 for f in fr + fi] + [0])

    def scale(fs):
        return np.array([f.numerator << (e - (f.denominator.bit_length() - 1)) for f in fs],
                        dtype=object).reshape(A.shape)
    return scale(fr), scale(fi), e


def frac_matrix(A):
    """Complex float array -> (Re, Im) object arrays of Fractions, exact."""
    A = np.asarray(A, dtype=complex)
    re = np.array([Fraction(float(x)) for x in A.real.ravel()], dtype=object).reshape(A.shape)
    im = np.array([Fraction(float(x)) for x in A.imag.ravel()], dtype=object).reshape(A.shape)
    return re, im


def exact_state(rho):
    """ρ_* = Herm(ρ̂)/Tr ρ̂ as exact Fractions (Re, Im)."""
    re, im = frac_matrix(rho)
    re = (re + re.T) / 2
    im = (im - im.T) / 2
    tr = sum(re[i, i] for i in range(re.shape[0]))
    if tr <= 0:
        raise ValueError("trace must be positive")
    return re / tr, im / tr


def cmatmul(A, B):
    (ar, ai), (br, bi) = A, B
    return (np.dot(ar, br) - np.dot(ai, bi), np.dot(ar, bi) + np.dot(ai, br))


def is_pd_exact(re, im) -> bool:
    """Exact test that the Hermitian matrix re + i·im (Fractions) is positive definite:
    LDL^T of the real symmetric embedding [[re, -im], [im, re]], all pivots > 0."""
    n = re.shape[0]
    M = [[None] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            M[i][j] = Fraction(re[i, j]); M[n + i][n + j] = Fraction(re[i, j])
            M[i][n + j] = -Fraction(im[i, j]); M[n + i][j] = Fraction(im[i, j])
    m = 2 * n
    for k in range(m):
        piv = M[k][k]
        if piv <= 0:
            return False
        for i in range(k + 1, m):
            if M[i][k] != 0:
                f = M[i][k] / piv
                Mi, Mk = M[i], M[k]
                for j in range(k + 1, m):
                    if Mk[j] != 0:
                        Mi[j] -= f * Mk[j]
    return True


def fraction_of_ivendpoint(raw) -> Fraction:
    sign, man, exp, _ = raw
    v = Fraction(man) * (Fraction(2) ** exp)
    return -v if sign else v


def float_up(x: Fraction) -> float:
    """Smallest float ≥ x (x exact rational)."""
    f = float(x)
    if Fraction(f) < x:
        f = math.nextafter(f, math.inf)
    return f


def float_down(x: Fraction) -> float:
    f = float(x)
    if Fraction(f) > x:
        f = math.nextafter(f, -math.inf)
    return f


def log2_bounds(n: int):
    """Rational (lower, upper) bounds on log2 n, from interval arithmetic."""
    if n == 1:
        return Fraction(0), Fraction(0)
    v = iv.log(iv.mpf(n)) / iv.log(iv.mpf(2))
    lo, hi = v._mpi_
    return fraction_of_ivendpoint(lo), fraction_of_ivendpoint(hi)


# ---------------------------------------------------------------- symmetric spaces
@lru_cache(maxsize=None)
def multisets(d: int, n: int):
    """All occupations of n bosons in d modes, as sorted tuples of mode labels."""
    return tuple(itertools.combinations_with_replacement(range(d), n))


def occ_factorial(ms) -> int:
    """α! for the occupation given as a sorted tuple."""
    out = 1
    for _, g in itertools.groupby(ms):
        out *= math.factorial(len(list(g)))
    return out


def _merge(a, b):
    return tuple(sorted(a + b))


def onebody_m(Wr, Wi, d, N, basis, index):
    """Integer matrices (Re, Im) of <m_β| W_1 |m_α> (= <m_β|dΓ(W)/N|m_α>) for integer W."""
    D = len(basis)
    R = np.zeros((D, D), dtype=object); I = np.zeros((D, D), dtype=object)
    for g in multisets(d, N - 1):
        cnt = math.factorial(N - 1) // occ_factorial(g)
        idx = [index.get(_merge(g, (i,))) for i in range(d)]
        for a, ia in enumerate(idx):
            if ia is None:
                continue
            for b, ib in enumerate(idx):
                if ib is None:
                    continue
                R[ia, ib] += cnt * Wr[a, b]; I[ia, ib] += cnt * Wi[a, b]
    return R, I


def kbody_m(Kr, Ki, d, k, N, basis, index):
    """Integer matrices of <m_β| K_{1..k} ⊗ I |m_α> (= <m_β|H_N|m_α>) for integer K on V^{⊗k}."""
    ks = multisets(d, k)
    # aggregate K over orderings: Kagg[S, T] = Σ_{I ∈ S, J ∈ T} K[I, J]
    pos = {s: [] for s in ks}
    for I in itertools.product(range(d), repeat=k):
        pos[tuple(sorted(I))].append(int(np.ravel_multi_index(I, (d,) * k)))
    nk = len(ks)
    Ar = np.zeros((nk, nk), dtype=object); Ai = np.zeros((nk, nk), dtype=object)
    for a, s in enumerate(ks):
        for b, t in enumerate(ks):
            Ar[a, b] = sum(Kr[i, j] for i in pos[s] for j in pos[t])
            Ai[a, b] = sum(Ki[i, j] for i in pos[s] for j in pos[t])
    D = len(basis)
    R = np.zeros((D, D), dtype=object); I = np.zeros((D, D), dtype=object)
    for g in multisets(d, N - k):
        cnt = math.factorial(N - k) // occ_factorial(g)
        idx = [index.get(_merge(g, s)) for s in ks]
        for a, ia in enumerate(idx):
            if ia is None:
                continue
            for b, ib in enumerate(idx):
                if ib is None:
                    continue
                R[ia, ib] += cnt * Ar[a, b]; I[ia, ib] += cnt * Ai[a, b]
    return R, I


# ---------------------------------------------------------------- characters of S_N
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


@lru_cache(maxsize=None)
def character(lam: tuple, mu: tuple) -> int:
    """χ^λ(μ) by the Murnaghan--Nakayama rule (beta-numbers; removing a rim hook of length
    μ_1 moves one bead down by μ_1, with sign (-1)^(beads jumped))."""
    if not mu:
        return 1 if sum(lam) == 0 else 0
    k, rest = mu[0], mu[1:]
    n = len(lam)
    beta = [lam[i] + (n - 1 - i) for i in range(n)]
    bset = set(beta)
    total = 0
    for b in beta:
        nb = b - k
        if nb >= 0 and nb not in bset:
            sign = (-1) ** sum(1 for c in beta if nb < c < b)
            newbeta = sorted([c for c in beta if c != b] + [nb], reverse=True)
            newlam = tuple(x for x in (newbeta[i] - (n - 1 - i) for i in range(n)) if x > 0)
            total += sign * character(newlam, rest)
    return total


def cycle_type(perm) -> tuple:
    n = len(perm); seen = [False] * n; ct = []
    for i in range(n):
        if not seen[i]:
            L = 0; j = i
            while not seen[j]:
                seen[j] = True; j = perm[j]; L += 1
            ct.append(L)
    return tuple(sorted(ct, reverse=True))


LOG_DEN_BITS = 60


def schur_m(dA, dB, N, basis, index):
    """Integer matrix X with  X / (N! 2^60)  =  <m_β| C_N^- |m_α>,  C_N^- = Σ_λ ℓ_λ Π_λ^A ⊗ I_B,
    ℓ_λ = floor(2^60 · (rigorous lower bound of log2 f^λ)) / 2^60 ≤ log2 f^λ.
    Uses <m_β|Π_λ|m_α> = (f^λ/α!) Σ_π χ^λ(π) [occupation of π_A s_0(α) = β]."""
    lams = [lam for lam in partitions(N) if len(lam) <= dA]
    f = {lam: character(lam, (1,) * N) for lam in lams}
    ell = {}
    for lam in lams:
        lo, _ = log2_bounds(f[lam])
        ell[lam] = math.floor(lo * 2 ** LOG_DEN_BITS)          # integer, ℓ_λ = ell/2^60
    perms = list(itertools.permutations(range(N)))
    cts = [cycle_type(p) for p in perms]
    cval = {}
    for ct in set(cts):
        cval[ct] = sum(ell[lam] * f[lam] * character(lam, ct) for lam in lams)
    D = len(basis)
    X = np.zeros((D, D), dtype=object)
    fN = math.factorial(N)
    for ia, ms in enumerate(basis):
        a_lab = [p // dB for p in ms]; b_lab = [p % dB for p in ms]
        w = fN // occ_factorial(ms)
        for p, ct in zip(perms, cts):
            c = cval[ct]
            if c == 0:
                continue
            new = tuple(sorted(a_lab[p[j]] * dB + b_lab[j] for j in range(N)))
            ib = index.get(new)
            if ib is not None:
                X[ib, ia] += w * c
    return X


# ---------------------------------------------------------------- rigorous PSD test
def psd_certificate(Rint, Iint, eps_rel=None):
    """Prove that the Hermitian matrix A = Rint + i Iint (integer object arrays) is positive
    semidefinite.  Returns (ok, info).  Proof: with R the float real embedding of A/2^s,
    B = fl(R - εI), L = chol(B), F = fl(L Lᵀ), the error terms below bound
    ||R_exact - εI - L Lᵀ||_F by τ; if τ ≤ ε then R_exact ⪰ (ε - τ) I ⪰ 0."""
    D = Rint.shape[0]
    mx = max([abs(int(x)) for x in Rint.ravel()] + [abs(int(x)) for x in Iint.ravel()] + [1])
    s = mx.bit_length()
    if s > 1020:
        raise ValueError("integer entries too large for this checker")
    # float(int) is correctly rounded (relative error ≤ u); ldexp by -s is exact up to underflow
    Rf = np.ldexp(np.array([float(int(x)) for x in Rint.ravel()]).reshape(D, D), -s)
    If = np.ldexp(np.array([float(int(x)) for x in Iint.ravel()]).reshape(D, D), -s)
    m = 2 * D
    R = np.block([[Rf, -If], [If, Rf]])
    u = U_ROUND
    gm = m * u / (1 - m * u)
    normR = np.linalg.norm(R)
    if eps_rel is None:
        eps_rel = 8 * m * u
    eps = eps_rel * float(np.trace(np.abs(R)) + 1e-300)
    B = R - eps * np.eye(m)
    try:
        L = np.linalg.cholesky(B)
    except np.linalg.LinAlgError:
        return False, dict(reason="cholesky failed", eps=eps, D=D)
    if not np.all(np.isfinite(L)):
        return False, dict(reason="non-finite factor", eps=eps, D=D)
    F = L @ L.T
    Rres = B - F
    absLL = np.abs(L) @ np.abs(L).T
    tau = (np.linalg.norm(Rres) * (1 + 2 * u)
           + u / (1 - u) * np.linalg.norm(np.diag(B))
           + gm / (1 - gm) * np.linalg.norm(absLL)
           + u / (1 - u) * normR
           + m * 2.0 ** -1000) * (1 + 1e-6)
    return bool(tau <= eps), dict(eps=eps, tau=tau, D=D, m=m)


# ---------------------------------------------------------------- level certificates
def _combine(terms):
    """terms: list of (coef: Fraction, (R, I) integer object arrays).  Returns (R, I) integer
    arrays equal to L · Σ coef_j (R_j + i I_j) for the positive integer L = lcm of denominators."""
    L = 1
    for c, _ in terms:
        L = L * c.denominator // math.gcd(L, c.denominator)
    R = None; I = None
    for c, (r, i) in terms:
        k = int(c * L)
        R = r * k if R is None else R + r * k
        I = i * k if I is None else I + i * k
    return R, I


def _to_float(R, I, scale: Fraction):
    """Approximate float value (numerical use only)."""
    sc = float(scale)
    if sc == 0.0 or not math.isfinite(sc):
        raise ValueError("scale out of float range")
    return R.astype(float) * sc + 1j * (I.astype(float) * sc)


def level_lower(W, rho, N, cost=None, formation=None, support=None, margins=None):
    """Independent certified lower bound Tr(Wρ) + c from a field W at level N.

    cost = (k, K) polynomial cost on the support V (K a d_V^k × d_V^k Hermitian array), or
    formation = (dA, dB) for the Schur level of `bo-formation`.  `support`: list of coordinate
    indices of V inside the full space (formation only; None = full space).  W is given on V
    (r × r) or on the full space (then its V-block is used).  rho: float array on the full
    space.  Returns dict(lower (float, rounded down), certified, c, margin, D, info)."""
    rho = np.asarray(rho, dtype=complex)
    d_full = rho.shape[0]
    supp = list(range(d_full)) if support is None else list(support)
    r = len(supp)
    W = np.asarray(W, dtype=complex)
    if W.shape == (d_full, d_full) and r != d_full:
        W = W[np.ix_(supp, supp)]
    if W.shape != (r, r):
        raise ValueError("W has the wrong shape")
    W = (W + W.conj().T) / 2
    fre, fim = exact_state(rho)
    outside = [i for i in range(d_full) if i not in supp]
    if any(fre[i, j] != 0 or fim[i, j] != 0 for i in outside for j in range(d_full)):
        raise ValueError("ρ must vanish exactly outside the support coordinates")
    rre = fre[np.ix_(supp, supp)]; rim = fim[np.ix_(supp, supp)]
    Wr, Wi, eW = dyadic_ints(W)
    if formation is not None:
        dA, dB = formation
        if dA * dB != d_full:
            raise ValueError("dA·dB must equal the dimension")
        modes, nmodes = supp, d_full
    else:
        k, K = cost
        modes, nmodes = list(range(r)), r
    basis_all = [ms for ms in multisets(nmodes, N) if all(x in set(modes) for x in ms)]
    index = {ms: i for i, ms in enumerate(basis_all)}
    D = len(basis_all)
    # one-body part on V: expand W (r×r on V) to mode labels
    if formation is not None:
        Wfr = np.zeros((nmodes, nmodes), dtype=object); Wfi = np.zeros((nmodes, nmodes), dtype=object)
        for a, ia in enumerate(supp):
            for b, ib in enumerate(supp):
                Wfr[ia, ib] = Wr[a, b]; Wfi[ia, ib] = Wi[a, b]
        G1 = onebody_m(Wfr, Wfi, nmodes, N, basis_all, index)
        X = schur_m(dA, dB, N, basis_all, index)
        G0 = (X, np.zeros_like(X))
        s0 = Fraction(1, math.factorial(N) * 2 ** LOG_DEN_BITS * N)     # M_N^- = C_N^-/N
    else:
        Kr, Ki, eK = dyadic_ints(np.asarray(K, dtype=complex))
        G1 = onebody_m(Wr, Wi, nmodes, N, basis_all, index)
        G0 = kbody_m(Kr, Ki, nmodes, k, N, basis_all, index)
        s0 = Fraction(1, 2 ** eK)
    s1 = Fraction(1, 2 ** eW)
    gram = np.array([math.factorial(N) // occ_factorial(ms) for ms in basis_all], dtype=object)
    Gram = (np.diag(gram).astype(object), np.zeros((D, D), dtype=object))
    # numerical lowest generalized eigenvalue of M = G0 s0 - G1 s1 relative to Gram
    Mf = _to_float(*G0, s0) - _to_float(*G1, s1)
    Mf = (Mf + Mf.conj().T) / 2
    gf = np.array([float(g) for g in gram])
    sc = 1 / np.sqrt(gf)
    Mn = sc[:, None] * Mf * sc[None, :]
    ev = np.linalg.eigvalsh(Mn)
    lam = float(ev[0])
    nrm = max(1.0, float(np.max(np.abs(ev))))
    # diagonal congruence S ≈ diag(sqrt(α!/N!)) (rational) to balance the m-basis
    S = np.array([int(round(math.sqrt(1 / g) * 2 ** 30)) or 1 for g in gf], dtype=object)
    trW = sum(Fraction(rre[i, j]) * Fraction(Wr[j, i]) - Fraction(rim[i, j]) * Fraction(Wi[j, i])
              for i in range(r) for j in range(r)) * s1
    info = dict(lam_numeric=lam, D=D)
    for margin in (margins or (1e-12, 1e-10, 1e-8, 1e-6, 1e-4)):
        c = Fraction(float_down(Fraction(lam) - Fraction(margin) * Fraction(nrm)))
        R, I = _combine([(s0, G0), (-s1, G1), (-c, Gram)])
        R = R * S[:, None] * S[None, :]
        I = I * S[:, None] * S[None, :]
        if any(R[i, j] != R[j, i] or I[i, j] != -I[j, i] for i in range(D) for j in range(i, D)):
            raise AssertionError("level matrix is not Hermitian: construction error")
        ok, pinfo = psd_certificate(R, I)
        if ok:
            low = trW + c
            return dict(lower=float_down(low), certified=True, c=float(c), margin=margin * nrm,
                        trace_W_rho=float(trW), D=D, info={**info, **pinfo})
    return dict(lower=float(trW) + lam, certified=False, c=lam, margin=None,
                trace_W_rho=float(trW), D=D, info={**info, **pinfo})


# ---------------------------------------------------------------- ray costs (upper bounds)
def exact_vector(z):
    """A vector given as floats (complex array) or exactly (list of (re, im) rationals) ->
    (re, im) object arrays of Fractions."""
    if isinstance(z, (list, tuple)) and len(z) > 0 and isinstance(z[0], tuple):
        re = np.array([Fraction(a) for a, _ in z], dtype=object)
        im = np.array([Fraction(b) for _, b in z], dtype=object)
        return re, im
    return frac_matrix(np.asarray(z, dtype=complex))


def int_vector(z):
    """Gaussian-integer vector (ar, ai) proportional (positive factor) to z."""
    re, im = exact_vector(z)
    L = 1
    for x in list(re) + list(im):
        L = L * x.denominator // math.gcd(L, x.denominator)
    ar = np.array([int(x * L) for x in re], dtype=object)
    ai = np.array([int(x * L) for x in im], dtype=object)
    return ar, ai


def poly_ray_cost_exact(k, K):
    """f(z) = Tr(K P_z^{⊗k}) exactly, as a Fraction (z float or exact; any nonzero norm)."""
    Kr, Ki, eK = dyadic_ints(np.asarray(K, dtype=complex))

    def f(z):
        ar, ai = int_vector(z)            # f is homogeneous of degree 0 in z
        wr, wi = ar.copy(), ai.copy()
        for _ in range(k - 1):
            wr, wi = (np.multiply.outer(wr, ar) - np.multiply.outer(wi, ai)).ravel(), \
                     (np.multiply.outer(wr, ai) + np.multiply.outer(wi, ar)).ravel()
        u = np.dot(Kr, wr) - np.dot(Ki, wi)
        v = np.dot(Kr, wi) + np.dot(Ki, wr)
        num = int(np.dot(wr, u) + np.dot(wi, v))
        n2 = int(np.dot(ar, ar) + np.dot(ai, ai))
        if n2 == 0:
            raise ValueError("zero vector")
        return Fraction(num, (2 ** eK) * n2 ** k)
    return f


def poly_max_upper(k, K) -> Fraction:
    """max_P Tr(K P^{⊗k}) ≤ ||K||_op ≤ ||K||_F: a rational upper bound."""
    Kr, Ki, eK = dyadic_ints(np.asarray(K, dtype=complex))
    s = int(sum(int(x) ** 2 for x in Kr.ravel()) + sum(int(x) ** 2 for x in Ki.ravel()))
    root = math.isqrt(s)
    if root * root < s:
        root += 1
    return Fraction(root, 2 ** eK)


def _householder_basis(Uf):
    """Householder vectors v_1..v_{n-1} (floats) with H_1⋯H_{n-1} ≈ Uf up to column phases."""
    A = np.array(Uf, dtype=complex); n = A.shape[0]; vs = []
    for kk in range(n - 1):
        x = A[kk:, kk].copy()
        nx = np.linalg.norm(x)
        ph = x[0] / abs(x[0]) if abs(x[0]) > 0 else 1.0
        v = x.copy(); v[0] += ph * nx
        if np.linalg.norm(v) == 0:
            vs.append(None); continue
        full = np.zeros(n, dtype=complex); full[kk:] = v
        vs.append(full)
        H = np.eye(n) - 2 * np.outer(full, full.conj()) / np.vdot(full, full).real
        A = H @ A
    return vs


def _iv_entropy(mu):
    """Interval enclosure (mpmath iv) of H(μ) in bits for exact rationals μ."""
    tot = iv.mpf(0)
    for x in mu:
        if x == 0:
            continue
        xv = iv.mpf(x.numerator) / iv.mpf(x.denominator)
        tot = tot - xv * iv.log(xv)
    return tot / iv.log(iv.mpf(2))


def _sqrt_up(x: Fraction) -> Fraction:
    """A rational ≥ sqrt(x), x ≥ 0 rational."""
    if x == 0:
        return Fraction(0)
    s = Fraction(math.sqrt(float(x)) * (1 + 1e-12) + 1e-300)
    while s * s < x:
        s *= Fraction(1000001, 1000000)
    return s


def entropy_ray_upper(dA, dB):
    """Proved bounds (Fractions, bits) on the entropy of entanglement S(σ_A) of a ray z of A⊗B
    (z float or exact, any nonzero norm).
    upper: S(σ) ≤ H(μ), μ_i = <u_i|σ|u_i> in an exactly unitary rational basis u_i (product of
      rational Householder reflections): the spectrum of σ majorises its diagonal in any
      orthonormal basis (Schur--Horn) and H is Schur-concave.
    lower (both=True): σ' = U diag(μ) U† has S(σ') = H(μ) and ½||σ - σ'||_1 ≤ ε :=
      ½ sqrt(n)·||offdiag(U†σU)||_F (Cauchy--Schwarz); Fannes--Audenaert (Winter 2015, Lemma 1)
      gives S(σ) ≥ H(μ) - ε log2(n-1) - h2(ε) for ε ≤ 1 - 1/n (else the bound 0 is used)."""
    def f(z, both=False):
        zr, zi = exact_vector(z)
        zr = zr.reshape(dA, dB); zi = zi.reshape(dA, dB)
        if dA > dB:
            zr, zi = zr.T, zi.T
        n = min(dA, dB)
        sr, si = cmatmul((zr, zi), (zr.T, -zi.T))          # Z Z†
        tr = sum(sr[i, i] for i in range(n))
        if tr == 0:
            raise ValueError("zero vector")
        sr, si = sr / tr, si / tr
        sf = np.array([[complex(float(sr[i, j]), float(si[i, j])) for j in range(n)] for i in range(n)])
        _, Uf = np.linalg.eigh((sf + sf.conj().T) / 2)
        Ur = np.eye(n, dtype=object) * Fraction(1); Ui = np.zeros((n, n), dtype=object) * Fraction(1)
        for v in _householder_basis(Uf):
            if v is None:
                continue
            vr, vi = frac_matrix(v)
            vv = sum(vr[i] ** 2 + vi[i] ** 2 for i in range(n))
            Hr = np.eye(n, dtype=object) * Fraction(1) - 2 * (np.multiply.outer(vr, vr) + np.multiply.outer(vi, vi)) / vv
            Hi = -2 * (np.multiply.outer(vi, vr) - np.multiply.outer(vr, vi)) / vv
            Ur, Ui = cmatmul((Ur, Ui), (Hr, Hi))
        Tr_, Ti_ = cmatmul((Ur.T, -Ui.T), cmatmul((sr, si), (Ur, Ui)))
        mu = [Fraction(Tr_[i, i]) for i in range(n)]
        if any(x < 0 for x in mu) or sum(mu) != 1:
            raise AssertionError("Schur--Horn diagonal is not a probability vector")
        H = _iv_entropy(mu)
        hi = fraction_of_ivendpoint(H._mpi_[1])
        if not both:
            return hi
        off2 = sum(Tr_[i, j] ** 2 + Ti_[i, j] ** 2 for i in range(n) for j in range(n) if i != j)
        eps = _sqrt_up(Fraction(n) * off2) / 2
        if eps > 1 - Fraction(1, n):
            return Fraction(0), hi
        if eps == 0:
            corr = iv.mpf(0)
        else:
            e = iv.mpf(eps.numerator) / iv.mpf(eps.denominator)
            corr = e * (iv.log(iv.mpf(n - 1)) / iv.log(iv.mpf(2))) - (e * iv.log(e) + (1 - e) * iv.log(1 - e)) / iv.log(iv.mpf(2))
        lo = fraction_of_ivendpoint((H - corr)._mpi_[0])
        return max(Fraction(0), lo), hi
    return f


def ensemble_upper(weights, rays, rho, ray_cost_upper, maxf_upper: Fraction, support=None):
    """Certified upper bound on roof_f(ρ_*) from an ensemble: weights p_i ≥ 0 (floats or
    Fractions), rays z_i in the full space (complex arrays or exact lists of (re, im)), any
    nonzero norm.  ray_cost_upper(z) -> Fraction ≥ f(P_z); maxf_upper ≥ max f.
    The support V of ρ_* must be a coordinate subspace (rows of ρ_* outside it exactly zero);
    then σ must vanish outside V too, and the positivity test is done on the V block.
    Returns dict(upper (float, rounded up), upper_exact, t, bary_err, ensemble_cost)."""
    rho = np.asarray(rho, dtype=complex)
    d = rho.shape[0]
    fre, fim = exact_state(rho)
    supp = [i for i in range(d) if any(fre[i, j] != 0 or fim[i, j] != 0 for j in range(d))]
    r = len(supp)
    p = [Fraction(w) if isinstance(w, Fraction) else Fraction(float(w)) for w in weights]
    if any(x < 0 for x in p) or sum(p) <= 0:
        raise ValueError("weights must be nonnegative with positive sum")
    if len(p) != len(rays):
        raise ValueError("as many weights as rays are needed")
    s = sum(p)
    zero = np.zeros((d, d), dtype=object) * Fraction(0)
    sr, si = zero.copy(), zero.copy()
    C = Fraction(0)
    for pi_, z in zip(p, rays):
        if pi_ == 0:
            continue
        zr, zi = exact_vector(z)
        if len(zr) != d:
            raise ValueError("rays must live in the full space")
        n2 = sum(zr[i] ** 2 + zi[i] ** 2 for i in range(d))
        sr = sr + pi_ * (np.multiply.outer(zr, zr) + np.multiply.outer(zi, zi)) / n2
        si = si + pi_ * (np.multiply.outer(zi, zr) - np.multiply.outer(zr, zi)) / n2
        C += pi_ * ray_cost_upper(z)
    sr, si = sr / s, si / s
    C = C / s
    outside = [i for i in range(d) if i not in supp]
    if any(sr[i, i] != 0 for i in outside):
        # the ensemble leaks out of the support of ρ_*: its mean cannot be repaired into ρ_*
        return dict(upper=math.inf, upper_exact=None, t=1.0, bary_err=math.inf, ensemble_cost=float(C))
    ix = np.ix_(supp, supp)
    rre, rim, sr, si = fre[ix], fim[ix], sr[ix], si[ix]
    exact_mean = all(rre[i, j] == sr[i, j] and rim[i, j] == si[i, j] for i in range(r) for j in range(r))
    dif = np.array([[complex(float(sr[i, j] - rre[i, j]), float(si[i, j] - rim[i, j])) for j in range(r)]
                    for i in range(r)])
    err = float(np.linalg.norm(dif, 2))
    t = Fraction(0)
    if not exact_mean:
        rf = np.array([[complex(float(rre[i, j]), float(rim[i, j])) for j in range(r)] for i in range(r)])
        lmin = float(np.linalg.eigvalsh(rf)[0])
        t = Fraction(float(min(1.0, 2.0 * err / max(lmin, 1e-300)))) if err > 0 else Fraction(1, 2 ** 60)
        t = max(t, Fraction(1, 2 ** 60))
        while t < 1:
            if is_pd_exact(rre - (1 - t) * sr, rim - (1 - t) * si):
                break
            t = min(Fraction(1), 4 * t)
    up = (1 - t) * C + t * maxf_upper
    return dict(upper=float_up(up), upper_exact=up, t=float(t), bary_err=err, ensemble_cost=float(C),
                exact_mean=exact_mean)
