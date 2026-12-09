"""Check of node bo-hbar in the smallest case (one qubit, i.e. spin N/2), plus three-mode cases and the rebit.

Question: do the statements of nodes/bo-hbar.tex hold on exact matrices?
  (S1) the area form: Omega(d_theta z, d_phi z horizontal) = sin(theta)/2, total area 2*pi on the
       Bloch sphere; Omega(X_A,u) = dy_A(u); {y_A,y_B} = y_{-i[A,B]}  (numerical, finite differences)
  (S2) [dG(A),dG(B)] = dG([A,B]) on Sym^N C^2, N = 1..40 (EXACT, integer arithmetic) and on
       Sym^N C^3, N = 1..12 (EXACT); same in the orthonormal occupation basis (floating point)
  (S3) Var of dG(A)/N in |z;N> equals Var_P(A)/N, N = 1..40 (EXACT, rational arithmetic)
  (S4) |<z;N|w;N>|^2 = (1 - dist^2)^N, N = 1..40 (EXACT, rational arithmetic)
  (S5) E_N|zhat_N(v);N> -> |alpha_v>: norm distance, N * distance, the bound e^{s^2/4N} Xi_0(s)/N and
       the limit (s/2) sqrt(s+1/2) (s = |v|^2, the node's varsigma); matrix elements of
       atilde^{dag m} atilde^n (the node's rescaled transverse operators, B in this code) against
       conj(v)^m v'^n <a_v|a_v'> and the bound of Statement 5(4) (Xi_M is A_M in this code);
       qubit for v = 0.7 and v = 1.5+0.5i, N up to 2560; three modes (r = 3), N <= 80, states and
       all 49 pairs of two-mode multi-indices m, n with |m|, |n| <= 2 or (2,1)  (floating point)
  (S3, S4, r = 3) mean, variance, mixture variance, commutator mean and overlap of three-mode
       condensates, N = 1, 2, 3, 5, 8 (floating point; added in wave 5, attack finding F12)
  (S5, round 2) the coefficient bound of step <1>2 term by term; Xi_0(s)^2 = 5/16 s^4 + s^3 + s^2/2
       against the Poisson sum; at N = 1, s -> 0, bound/distance -> 1 (so no multiplier c < 1 works
       for all s, N); at fixed s, N -> infinity, bound/distance -> 2 sqrt((5s^2/16 + s + 1/2)/(s + 1/2));
       the exact mean v/(1 + s/N) of one rescaled lowering operator (order 1/N attained)
  (circle) rebit condensates: overlap = Fourier series of the binomial weights; |theta;N> =
       e^{-i theta J_y}|0...0>; mean of [dG(X)/N, dG(Z)/N] = 0; variance of dG(Z)/N and dG(X)/N in a
       real mixture of condensates in terms of c_1, c_2 (floating point; added in wave 5)

Exact command (from the repository root):
    bin/light -- .venv/bin/python test/bo-hbar/check_bo-hbar.py               (writes scratch only)
    bin/light -- .venv/bin/python test/bo-hbar/check_bo-hbar.py --write-runs  (writes runs/)
Output: check_bo-hbar.json (all numbers) and check_bo-hbar.txt (summary), in
scratch/bo-hbar/check-output/ by default (untracked, so a rerun by a reviewer does not touch the
shared checkout), and in runs/bo-hbar/ only with --write-runs.
Seeds: numpy default_rng(20261208) for the random test matrices and points.
"""
import json
import math
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.special import gammaln

ROOT = Path(__file__).resolve().parents[2]
WRITE_RUNS = "--write-runs" in sys.argv[1:]
OUT = ROOT / "runs" / "bo-hbar" if WRITE_RUNS else ROOT / "scratch" / "bo-hbar" / "check-output"
SEED = 20261208
rng = np.random.default_rng(SEED)
T0 = time.time()
results = {}
failures = []


def check(name, ok, info=""):
    if not ok:
        failures.append(f"{name}: {info}")


# ---------------------------------------------------------------------------------------------
# Gaussian rationals as pairs of Fractions (exact)
# ---------------------------------------------------------------------------------------------
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gconj(a):
    return (a[0], -a[1])


ZERO = (Fraction(0), Fraction(0))


# ---------------------------------------------------------------------------------------------
# S2 exact: Fischer (polynomial) representation, a_i^dag = x_i, a_i = d/dx_i, monomial basis.
# dG(A) = sum_ij A_ij x_i d_j has integer matrix entries for Gaussian-integer A.
# ---------------------------------------------------------------------------------------------
def monomials(N, r):
    if r == 1:
        return [(N,)]
    out = []
    for a in range(N, -1, -1):
        for rest in monomials(N - a, r - 1):
            out.append((a,) + rest)
    return out


def dG_fischer(A, N):
    """Matrix of sum_ij A_ij x_i d_j on homogeneous polynomials of degree N (monomial basis),
    as two integer-valued float arrays (real, imag); A given as integer complex array."""
    r = A.shape[0]
    mons = monomials(N, r)
    idx = {m: k for k, m in enumerate(mons)}
    D = len(mons)
    M = np.zeros((D, D), dtype=complex)
    for col, m in enumerate(mons):
        for i in range(r):
            for j in range(r):
                if A[i, j] == 0 or m[j] == 0:
                    continue
                new = list(m)
                new[j] -= 1
                new[i] += 1
                M[idx[tuple(new)], col] += A[i, j] * m[j]
    return M


def rand_gauss_int(r, herm=False, lo=-3, hi=4):
    X = rng.integers(lo, hi, size=(r, r)) + 1j * rng.integers(lo, hi, size=(r, r))
    if herm:
        X = X + X.conj().T
    return X


def exact_commutator_check(r, Nmax):
    A = rand_gauss_int(r)
    B = rand_gauss_int(r)
    C = A @ B - B @ A
    worst = 0.0
    maxentry = 0.0
    for N in range(1, Nmax + 1):
        DA, DB, DC = dG_fischer(A, N), dG_fischer(B, N), dG_fischer(C, N)
        P1, P2 = DA @ DB, DB @ DA
        maxentry = max(maxentry, np.abs(P1).max(), np.abs(P2).max())
        worst = max(worst, np.abs(P1 - P2 - DC).max())
    # all entries are Gaussian integers below 2^53, so float arithmetic is exact
    exact = maxentry < 2.0**50
    return dict(r=r, Nmax=Nmax, max_abs_residual=float(worst), max_abs_entry=float(maxentry),
                integer_exact=bool(exact), A=str(A.tolist()), B=str(B.tolist()))


res = [exact_commutator_check(2, 40), exact_commutator_check(3, 12)]
results["S2_commutator_exact"] = res
for x in res:
    check("S2 exact", x["max_abs_residual"] == 0.0 and x["integer_exact"], str(x))


# ---------------------------------------------------------------------------------------------
# S2 floating point, orthonormal occupation basis (independent implementation), qubit
# occupation |N-k, k>, k = number of bosons in mode 2
# ---------------------------------------------------------------------------------------------
def dG_occ(A, N):
    k = np.arange(N + 1)
    M = np.zeros((N + 1, N + 1), dtype=complex)
    M[k, k] = A[0, 0] * (N - k) + A[1, 1] * k
    # a_1^dag a_2 : |N-k,k> -> sqrt((N-k+1) k) |N-k+1,k-1>
    kk = np.arange(1, N + 1)
    M[kk - 1, kk] += A[0, 1] * np.sqrt((N - kk + 1) * kk)
    # a_2^dag a_1 : |N-k,k> -> sqrt((N-k)(k+1)) |N-k-1,k+1>
    kk = np.arange(0, N)
    M[kk + 1, kk] += A[1, 0] * np.sqrt((N - kk) * (kk + 1))
    return M


def condensate_occ(z, N):
    """coefficients sqrt(C(N,k)) z1^{N-k} z2^k, computed in log space (z1, z2 nonzero)"""
    k = np.arange(N + 1)
    lc = 0.5 * (gammaln(N + 1) - gammaln(k + 1) - gammaln(N - k + 1))
    mag = np.exp(lc + (N - k) * np.log(abs(z[0])) + k * np.log(abs(z[1])))
    ph = np.exp(1j * ((N - k) * np.angle(z[0]) + k * np.angle(z[1])))
    return mag * ph


Af = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
Af = Af + Af.conj().T
Bf = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
Bf = Bf + Bf.conj().T
worst = 0.0
for N in range(1, 41):
    DA, DB = dG_occ(Af, N), dG_occ(Bf, N)
    lhs = (DA / N) @ (DB / N) - (DB / N) @ (DA / N)
    rhs = dG_occ(Af @ Bf - Bf @ Af, N) / N**2
    worst = max(worst, np.abs(lhs - rhs).max())
results["S2_commutator_float"] = dict(Nmax=40, max_abs_residual=float(worst), tol=1e-12)
check("S2 float", worst < 1e-12, worst)

# collective Pauli: [X/N-avg, Y/N-avg] = 2i Z-avg / N
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0 + 0j, -1.0])
worst = 0.0
for N in range(1, 41):
    lhs = dG_occ(X, N) @ dG_occ(Y, N) / N**2 - dG_occ(Y, N) @ dG_occ(X, N) / N**2
    worst = max(worst, np.abs(lhs - 2j * dG_occ(Z, N) / N**2).max())
results["S2_pauli_float"] = dict(Nmax=40, max_abs_residual=float(worst))
check("S2 pauli", worst < 1e-12, worst)


# ---------------------------------------------------------------------------------------------
# S3, S4 exact in the Fischer representation, qubit, N = 1..40
# vector of u^{(x)N}: polynomial (u1 x + u2 y)^N, coefficient C(N,k) u1^{N-k} u2^k on x^{N-k} y^k;
# Fischer inner product <x^a y^b, x^a y^b> = a! b!.
# ---------------------------------------------------------------------------------------------
def gpow(a, n):
    out = (Fraction(1), Fraction(0))
    for _ in range(n):
        out = gmul(out, a)
    return out


def power_poly(u, N):
    return [gmul((Fraction(math.comb(N, k)), Fraction(0)), gmul(gpow(u[0], N - k), gpow(u[1], k)))
            for k in range(N + 1)]


def fischer_ip(p, q, N):
    s = ZERO
    for k in range(N + 1):
        w = Fraction(math.factorial(N - k) * math.factorial(k))
        s = gadd(s, gmul((w, Fraction(0)), gmul(gconj(p[k]), q[k])))
    return s


def apply_dG(A, p, N):
    """sum_ij A_ij x_i d_j on coefficient list p (index k = power of y)"""
    out = [ZERO] * (N + 1)
    for k in range(N + 1):
        c = p[k]
        if c == ZERO:
            continue
        # x d_x and y d_y
        out[k] = gadd(out[k], gmul(c, (A[0][0][0] * (N - k) + A[1][1][0] * k,
                                         A[0][0][1] * (N - k) + A[1][1][1] * k)))
        if k >= 1:  # x d_y : x^{N-k} y^k -> k x^{N-k+1} y^{k-1}
            out[k - 1] = gadd(out[k - 1], gmul(c, (A[0][1][0] * k, A[0][1][1] * k)))
        if k <= N - 1:  # y d_x : -> (N-k) x^{N-k-1} y^{k+1}
            out[k + 1] = gadd(out[k + 1], gmul(c, (A[1][0][0] * (N - k), A[1][0][1] * (N - k))))
    return out


def F(x):
    return Fraction(int(x))


# Hermitian Gaussian-integer A, Gaussian-integer u, w (fixed, from the seeded generator)
Ai = rand_gauss_int(2, herm=True)
A_ex = [[(F(Ai[i, j].real), F(Ai[i, j].imag)) for j in range(2)] for i in range(2)]
ui = rng.integers(-3, 4, size=2) + 1j * rng.integers(-3, 4, size=2)
wi = rng.integers(-3, 4, size=2) + 1j * rng.integers(-3, 4, size=2)
u_ex = [(F(c.real), F(c.imag)) for c in ui]
w_ex = [(F(c.real), F(c.imag)) for c in wi]


def one_particle(u, A):
    nu = (u[0][0] ** 2 + u[0][1] ** 2) + (u[1][0] ** 2 + u[1][1] ** 2)
    Au = [gadd(gmul(A[i][0], u[0]), gmul(A[i][1], u[1])) for i in range(2)]
    m = gadd(gmul(gconj(u[0]), Au[0]), gmul(gconj(u[1]), Au[1]))[0] / nu
    AAu = [gadd(gmul(A[i][0], Au[0]), gmul(A[i][1], Au[1])) for i in range(2)]
    m2 = gadd(gmul(gconj(u[0]), AAu[0]), gmul(gconj(u[1]), AAu[1]))[0] / nu
    return m, m2 - m * m, nu


yA, varP, nu = one_particle(u_ex, A_ex)
ip1 = gadd(gmul(gconj(u_ex[0]), w_ex[0]), gmul(gconj(u_ex[1]), w_ex[1]))
nw = (w_ex[0][0] ** 2 + w_ex[0][1] ** 2) + (w_ex[1][0] ** 2 + w_ex[1][1] ** 2)
overlap1 = (ip1[0] ** 2 + ip1[1] ** 2) / (nu * nw)  # |<z|w>|^2 = 1 - dist^2
mean_ok = var_ok = ov_ok = True
for N in range(1, 41):
    p = power_poly(u_ex, N)
    q = power_poly(w_ex, N)
    n2 = fischer_ip(p, p, N)[0]
    Dp = apply_dG(A_ex, p, N)
    DDp = apply_dG(A_ex, Dp, N)
    m1 = fischer_ip(p, Dp, N)
    m2 = fischer_ip(p, DDp, N)
    mean = m1[0] / n2
    var = (m2[0] / n2 - mean * mean) / N**2
    mean_ok &= (m1[1] == 0 and mean / N == yA)
    var_ok &= (m2[1] == 0 and var == varP / N)
    ipN = fischer_ip(p, q, N)
    lhs = (ipN[0] ** 2 + ipN[1] ** 2) / (n2 * fischer_ip(q, q, N)[0])
    ov_ok &= (lhs == overlap1**N)
results["S3_variance_exact"] = dict(Nmax=40, A=str(Ai.tolist()), u=str(ui.tolist()),
                                    y_A=str(yA), Var_P=str(varP), mean_equal=bool(mean_ok),
                                    variance_equal=bool(var_ok))
results["S4_overlap_exact"] = dict(Nmax=40, u=str(ui.tolist()), w=str(wi.tolist()),
                                   one_minus_dist2=str(overlap1), equal_all_N=bool(ov_ok))
check("S3 exact", mean_ok and var_ok)
check("S4 exact", ov_ok)

# floating-point cross-check of S3/S4 in the orthonormal basis (independent implementation)
zf = ui / np.linalg.norm(ui)
wf = wi / np.linalg.norm(wi)
Ah = Ai.astype(complex)
werr_v = werr_o = 0.0
for N in range(1, 41):
    psi = condensate_occ(zf, N)
    phi = condensate_occ(wf, N)
    D = dG_occ(Ah, N) / N
    m = np.vdot(psi, D @ psi).real
    v = np.vdot(psi, D @ (D @ psi)).real - m**2
    vp = (np.vdot(zf, Ah @ (Ah @ zf)) - np.vdot(zf, Ah @ zf) ** 2).real
    werr_v = max(werr_v, abs(v - vp / N))
    werr_o = max(werr_o, abs(abs(np.vdot(psi, phi)) ** 2 - abs(np.vdot(zf, wf)) ** (2 * N)))
results["S3_S4_float"] = dict(Nmax=40, max_err_variance=float(werr_v), max_err_overlap=float(werr_o))
check("S3/S4 float", werr_v < 1e-10 and werr_o < 1e-12, (werr_v, werr_o))

# Robertson equality at the north pole, X and Y
for N in [1, 7, 40]:
    psi = np.zeros(N + 1, complex)
    psi[0] = 1.0
    vx = np.vdot(psi, dG_occ(X, N) @ dG_occ(X, N) @ psi).real / N**2
    vy = np.vdot(psi, dG_occ(Y, N) @ dG_occ(Y, N) @ psi).real / N**2
    check("S3 Robertson", abs(vx * vy - 1 / N**2) < 1e-14, (N, vx, vy))
results["S3_robertson_northpole"] = "Var(X avg) Var(Y avg) = 1/N^2 = (hbar^2/4){n_x,n_y}^2 at N = 1, 7, 40"


# ---------------------------------------------------------------------------------------------
# S1 area form (numerical)
# ---------------------------------------------------------------------------------------------
def zq(th, ph):
    return np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])


def Omega(u, v):
    return 2 * np.vdot(u, v).imag


h = 1e-6
errs = []
for _ in range(20):
    th, ph = rng.uniform(0.1, np.pi - 0.1), rng.uniform(0, 2 * np.pi)
    z = zq(th, ph)
    dth = (zq(th + h, ph) - zq(th - h, ph)) / (2 * h)
    dph = (zq(th, ph + h) - zq(th, ph - h)) / (2 * h)
    dph = dph - np.vdot(z, dph) * z
    dth = dth - np.vdot(z, dth) * z
    errs.append(abs(Omega(dth, dph) - np.sin(th) / 2))
xg, wg = np.polynomial.legendre.leggauss(64)  # in cos(theta); sin(th) dth dph = dcos dph
area = 2 * np.pi * np.sum(wg * 0.5)  # integrand sin(th)/2 dth dph = (1/2) dcos dph
results["S1_area"] = dict(max_err_Omega_vs_sin_over_2=float(max(errs)), total_area=float(area),
                          two_pi=2 * np.pi, points=20, fd_step=h)
check("S1 area", max(errs) < 1e-8 and abs(area - 2 * np.pi) < 1e-12)


def ray(x):
    return x / np.linalg.norm(x)


def yA_of(A, z):
    return np.vdot(z, A @ z).real


errs_gen, errs_br = [], []
for r in [2, 3, 4]:
    for _ in range(10):
        A = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
        A = A + A.conj().T
        B = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
        B = B + B.conj().T
        z = ray(rng.normal(size=r) + 1j * rng.normal(size=r))
        u = rng.normal(size=r) + 1j * rng.normal(size=r)
        u = u - np.vdot(z, u) * z
        XA = -1j * (A @ z - yA_of(A, z) * z)
        dyA_u = (yA_of(A, ray(z + h * u)) - yA_of(A, ray(z - h * u))) / (2 * h)
        errs_gen.append(abs(Omega(XA, u) - dyA_u))
        XB = -1j * (B @ z - yA_of(B, z) * z)
        br = (yA_of(A, ray(z + h * XB)) - yA_of(A, ray(z - h * XB))) / (2 * h)
        errs_br.append(abs(br - yA_of(-1j * (A @ B - B @ A), z)))
results["S1_generator_bracket"] = dict(r=[2, 3, 4], cases_per_r=10, fd_step=h,
                                       max_err_Omega_XA_vs_dyA=float(max(errs_gen)),
                                       max_err_bracket=float(max(errs_br)))
check("S1 generator/bracket", max(errs_gen) < 1e-7 and max(errs_br) < 1e-7)


# ---------------------------------------------------------------------------------------------
# S5 coherent-state limit
# ---------------------------------------------------------------------------------------------
def poisson_moments(s, Jmax=400):
    J = np.arange(Jmax)
    w = np.exp(-s + J * np.log(s) - gammaln(J + 1)) if s > 0 else (J == 0).astype(float)
    return J, w


def falling(J, M):
    out = np.ones_like(J, dtype=float)
    for i in range(M):
        out = out * (J - i)
    return out


def A_M(s, M):
    J, w = poisson_moments(s)
    # Round 2 (review of 2026-12-09): the sum of the squares, s^4/16 + (J(J-1))^2/4, in place of the
    # square of the sum (s^2/4 + J(J-1)/2)^2; for M = 0 this is 5/16 s^4 + s^3 + s^2/2 (was 9/16 s^4 + ...).
    t1 = np.sum(w * falling(J, M) * (s**4 / 16 + (J * (J - 1)) ** 2 / 4))
    t2 = np.sum(w * falling(J, M) * J**2)
    return math.sqrt(t1) + M * math.sqrt(t2)


def zhat(v, N):
    s = abs(v) ** 2
    return np.array([1.0, v / math.sqrt(N)]) / math.sqrt(1 + s / N)


def glauber(v, K):
    k = np.arange(K)
    if v == 0:
        return (k == 0).astype(complex)
    return np.exp(-abs(v) ** 2 / 2 + k * np.log(abs(v)) - 0.5 * gammaln(k + 1)) * np.exp(1j * k * np.angle(v))


def hp_state(v, N):
    """U_N |zhat_N(v);N>: occupation coefficients of z^{(x)N}, index = transverse count"""
    z = zhat(v, N)
    if v == 0:
        out = np.zeros(N + 1, complex)
        out[0] = 1
        return out
    return condensate_occ(z, N)


def B_apply(x, N):
    """B = a_1^dag a_2 / sqrt(N) on the transverse-count index k: k -> k-1 with sqrt((N-k+1)k/N)"""
    k = np.arange(1, N + 1)
    out = np.zeros_like(x)
    out[k - 1] = x[k] * np.sqrt((N - k + 1) * k / N)
    return out


V1, V2 = 0.7 + 0j, 1.5 + 0.5j
Ns = [5, 10, 20, 40, 80, 160, 320, 640, 1280, 2560]
states = []
for v in [V1, V2]:
    s = abs(v) ** 2
    lim = (s / 2) * math.sqrt(s + 0.5)
    for N in Ns:
        hpv = hp_state(v, N)
        K = N + 1 + 200
        g = glauber(v, K)
        hh = np.zeros(K, complex)
        hh[: N + 1] = hpv
        d = np.linalg.norm(hh - g)
        bnd = math.exp(s * s / (4 * N)) * A_M(s, 0) / N
        states.append(dict(v=str(v), s=s, N=N, distance=float(d), N_times_distance=float(N * d),
                           bound=float(bnd), limit_of_N_times_distance=lim, holds=bool(d <= bnd)))
        check("S5 state bound", d <= bnd, (v, N, d, bnd))
results["S5_states_qubit"] = states

mono = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (2, 1), (2, 2), (3, 1)]
mels = []
for (va, vb) in [(V1, V2), (V2, V2)]:
    sa, sb = abs(va) ** 2, abs(vb) ** 2
    gab = math.exp(-sa / 2 - sb / 2) * np.exp(np.conj(va) * vb)
    for N in Ns:
        pa, pb = hp_state(va, N), hp_state(vb, N)
        for (m, n) in mono:
            x = pa.copy()
            for _ in range(m):
                x = B_apply(x, N)
            y = pb.copy()
            for _ in range(n):
                y = B_apply(y, N)
            val = np.vdot(x, y)
            target = np.conj(va) ** m * vb**n * gab
            err = abs(val - target)
            bnd = math.exp((sa * sa + sb * sb) / (4 * N)) * (A_M(sa, m) * sb ** (n / 2) + sa ** (m / 2) * A_M(sb, n)) / N
            mels.append(dict(v=str(va), vprime=str(vb), m=m, n=n, N=N, error=float(err),
                             N_times_error=float(N * err), bound=float(bnd), holds=bool(err <= bnd)))
            check("S5 matrix element bound", err <= bnd, (va, vb, m, n, N, err, bnd))
results["S5_matrix_elements_qubit"] = mels

# exact small-N check that the matrix B built from the full Sym^N C^2 operator a_1^dag a_2 agrees
# with B_apply (independent construction through dG of |e1><e2|)
E12 = np.array([[0, 1], [0, 0]], dtype=complex)
worst = 0.0
for N in [3, 10, 40]:
    Bm = dG_occ(E12, N) / math.sqrt(N)
    x = rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)
    worst = max(worst, np.abs(Bm @ x - B_apply(x, N)).max())
results["S5_B_consistency"] = float(worst)
check("S5 B consistency", worst < 1e-12, worst)

# commutator mean [B,B^dag] in zhat_N(v): delta - (s + |v|^2)/(N+s) for one transverse mode
cm = []
for v in [V1, V2]:
    s = abs(v) ** 2
    for N in [5, 10, 20, 40]:
        Bm = dG_occ(E12, N) / math.sqrt(N)
        psi = hp_state(v, N)
        val = np.vdot(psi, (Bm @ Bm.conj().T - Bm.conj().T @ Bm) @ psi)
        target = 1 - 2 * s / (N + s)
        cm.append(dict(v=str(v), N=N, mean=float(val.real), formula=target, err=float(abs(val - target))))
        check("S5 commutator mean", abs(val - target) < 1e-12, (v, N, val, target))
results["S5_commutator_mean_qubit"] = cm


# three modes (r = 3): Sym^N C^3 occupation basis (n1, n2, n3), n1 = N - n2 - n3
def three_mode(vv, N):
    z = np.array([1.0, vv[0] / math.sqrt(N), vv[1] / math.sqrt(N)])
    z = z / np.linalg.norm(z)
    occ = [(N - a - b, a, b) for a in range(N + 1) for b in range(N + 1 - a)]
    coef = []
    for (n1, n2, n3) in occ:
        lc = 0.5 * (gammaln(N + 1) - gammaln(n1 + 1) - gammaln(n2 + 1) - gammaln(n3 + 1))
        c = np.exp(lc)
        for zi, ni in zip(z, (n1, n2, n3)):
            c = c * (zi**ni if ni > 0 else 1.0)
        coef.append(c)
    return occ, np.array(coef, dtype=complex)


def glauber2(vv, occ):
    s = abs(vv[0]) ** 2 + abs(vv[1]) ** 2
    out = []
    for (_, a, b) in occ:
        out.append(math.exp(-s / 2) * vv[0] ** a * vv[1] ** b / math.sqrt(math.factorial(a) * math.factorial(b)))
    return np.array(out, dtype=complex)


_IDX = {}


def B_three(x, occ, N, k):
    """B_k = a_1^dag a_k / sqrt(N), k in {2,3}, on the occupation list"""
    if N not in _IDX:
        _IDX[N] = {o: i for i, o in enumerate(occ)}
    idx = _IDX[N]
    out = np.zeros_like(x)
    for i, (n1, n2, n3) in enumerate(occ):
        nk = (n2, n3)[k - 2]
        if nk == 0:
            continue
        new = (n1 + 1, n2 - (k == 2), n3 - (k == 3))
        out[idx[new]] += x[i] * math.sqrt((n1 + 1) * nk / N)
    return out


VV = (0.6 + 0j, 0.4j)
VVp = (-0.3 + 0j, 0.5 + 0j)
three = []
for N in [5, 10, 20, 40]:
    occ, psi = three_mode(VV, N)
    s = abs(VV[0]) ** 2 + abs(VV[1]) ** 2
    # Glauber restricted to n2 + n3 <= N, plus the exact norm of its tail
    g = glauber2(VV, occ)
    tail = 1 - np.linalg.norm(g) ** 2
    d = math.sqrt(np.linalg.norm(psi - g) ** 2 + max(tail, 0.0))
    bnd = math.exp(s * s / (4 * N)) * A_M(s, 0) / N
    # one matrix element: <zhat(VV)| B_2^dag B_3 |zhat(VVp)>
    occ2, psi2 = three_mode(VVp, N)
    sp = abs(VVp[0]) ** 2 + abs(VVp[1]) ** 2
    val = np.vdot(B_three(psi, occ, N, 2), B_three(psi2, occ, N, 3))
    gab = math.exp(-s / 2 - sp / 2) * np.exp(np.conj(VV[0]) * VVp[0] + np.conj(VV[1]) * VVp[1])
    target = np.conj(VV[0]) * VVp[1] * gab
    err = abs(val - target)
    bnd_me = math.exp((s * s + sp * sp) / (4 * N)) * (A_M(s, 1) * sp ** 0.5 + s ** 0.5 * A_M(sp, 1)) / N
    three.append(dict(N=N, v=str(VV), s=s, distance=float(d), bound=float(bnd), N_times_distance=float(N * d),
                      limit_of_N_times_distance=(s / 2) * math.sqrt(s + 0.5),
                      me_B2dag_B3_error=float(err), me_bound=float(bnd_me),
                      holds=bool(d <= bnd and err <= bnd_me)))
    check("S5 three-mode", d <= bnd and err <= bnd_me, (N, d, bnd, err, bnd_me))
results["S5_three_modes"] = three

# three modes: all normally ordered two-mode monomials atilde^{dag m} atilde^n, m, n in MI
MI = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1)]
PAIRS3 = [((0.6 + 0j, 0.4j), (-0.3 + 0j, 0.5 + 0j)), ((1.2 + 0j, -0.7j), (0.2 + 0j, 1.1 + 0.4j))]


def apply_mi(x, occ, N, mi):
    for _ in range(mi[0]):
        x = B_three(x, occ, N, 2)
    for _ in range(mi[1]):
        x = B_three(x, occ, N, 3)
    return x


three_me = []
for (va, vb) in PAIRS3:
    sa = abs(va[0]) ** 2 + abs(va[1]) ** 2
    sb = abs(vb[0]) ** 2 + abs(vb[1]) ** 2
    gab = math.exp(-sa / 2 - sb / 2) * np.exp(np.conj(va[0]) * vb[0] + np.conj(va[1]) * vb[1])
    for N in [5, 10, 20, 40, 80]:
        occ, pa = three_mode(va, N)
        _, pb = three_mode(vb, N)
        Xa = {mi: apply_mi(pa, occ, N, mi) for mi in MI}
        Xb = {mi: apply_mi(pb, occ, N, mi) for mi in MI}
        for m in MI:
            for n in MI:
                val = np.vdot(Xa[m], Xb[n])
                target = (np.conj(va[0]) ** m[0] * np.conj(va[1]) ** m[1] * vb[0] ** n[0] * vb[1] ** n[1] * gab)
                err = abs(val - target)
                M, L = sum(m), sum(n)
                bnd = math.exp((sa * sa + sb * sb) / (4 * N)) * (A_M(sa, M) * sb ** (L / 2) + sa ** (M / 2) * A_M(sb, L)) / N
                three_me.append(dict(v=str(va), vprime=str(vb), m=m, n=n, N=N, error=float(err),
                                     N_times_error=float(N * err), bound=float(bnd), holds=bool(err <= bnd)))
                check("S5 three-mode matrix element", err <= bnd, (va, vb, m, n, N, err, bnd))
results["S5_three_mode_matrix_elements"] = three_me

# ---------------------------------------------------------------------------------------------
# Added in wave 5 (attack finding F12, and the paragraph "On the circle"). A second generator, so
# that every number above is unchanged.
# (a) Statements 3 and 4 for three modes (r = 3), N in {1, 2, 3, 5, 8}, floating point, in the
#     orthonormal occupation basis of Sym^N C^r built here from a_i^dag a_j.
# (b) The circle (rebit condensates, qubit): the overlap as the Fourier series of the binomial
#     weights; the mean of [dG(X)/N, dG(Z)/N] in a real condensate is 0; the variance of dG(Z)/N
#     and dG(X)/N in a real mixture of condensates, written with the Fourier coefficients c_1, c_2.
# ---------------------------------------------------------------------------------------------
rng2 = np.random.default_rng(SEED + 1)


def occ_basis(N, r):
    if r == 1:
        return [(N,)]
    return [(k,) + rest for k in range(N, -1, -1) for rest in occ_basis(N - k, r - 1)]


def dG_r(A, N, r):
    basis = occ_basis(N, r)
    idx = {a: i for i, a in enumerate(basis)}
    M = np.zeros((len(basis), len(basis)), dtype=complex)
    for col, a in enumerate(basis):
        for i in range(r):
            for j in range(r):
                if a[j] == 0:
                    continue
                b = list(a)
                b[j] -= 1
                b[i] += 1
                M[idx[tuple(b)], col] += A[i, j] * math.sqrt(a[j] * b[i])
    return M


def cond_r(z, N, r):
    basis = occ_basis(N, r)
    out = np.zeros(len(basis), dtype=complex)
    for k, a in enumerate(basis):
        c = math.sqrt(math.factorial(N) / math.prod(math.factorial(x) for x in a))
        out[k] = c * np.prod([z[i] ** a[i] for i in range(r)])
    return out


def rand_herm(r):
    A = rng2.normal(size=(r, r)) + 1j * rng2.normal(size=(r, r))
    return A + A.conj().T


def rand_unit(r):
    x = rng2.normal(size=r) + 1j * rng2.normal(size=r)
    return x / np.linalg.norm(x)


worst34 = dict(mean=0.0, variance=0.0, overlap=0.0, mixture_variance=0.0, commutator_mean=0.0)
for N in [1, 2, 3, 5, 8]:
    for _ in range(5):
        A, Bm = rand_herm(3), rand_herm(3)
        z, w = rand_unit(3), rand_unit(3)
        p = rng2.uniform(0.1, 0.9)
        DA, DB = dG_r(A, N, 3) / N, dG_r(Bm, N, 3) / N
        cz, cw = cond_r(z, N, 3), cond_r(w, N, 3)
        yA = lambda u: np.vdot(u, A @ u).real
        varP = lambda u: np.vdot(u, A @ (A @ u)).real - yA(u) ** 2
        m_z = np.vdot(cz, DA @ cz).real
        v_z = np.vdot(cz, DA @ (DA @ cz)).real - m_z ** 2
        worst34["mean"] = max(worst34["mean"], abs(m_z - yA(z)))
        worst34["variance"] = max(worst34["variance"], abs(v_z - varP(z) / N))
        ov = abs(np.vdot(cz, cw)) ** 2
        worst34["overlap"] = max(worst34["overlap"], abs(ov - (1 - (1 - abs(np.vdot(z, w)) ** 2)) ** N))
        G = p * np.outer(cz, cz.conj()) + (1 - p) * np.outer(cw, cw.conj())
        mean_mix = np.trace(G @ DA).real
        var_mix = np.trace(G @ DA @ DA).real - mean_mix ** 2
        pred = (p * yA(z) ** 2 + (1 - p) * yA(w) ** 2 - (p * yA(z) + (1 - p) * yA(w)) ** 2
                + (p * varP(z) + (1 - p) * varP(w)) / N)
        worst34["mixture_variance"] = max(worst34["mixture_variance"], abs(var_mix - pred))
        C = -1j * (A @ Bm - Bm @ A)
        cm = np.vdot(cz, (DA @ DB - DB @ DA) @ cz)
        worst34["commutator_mean"] = max(worst34["commutator_mean"], abs(cm - 1j / N * np.vdot(z, C @ z).real))
results["S3_S4_three_modes_float"] = dict(r=3, N=[1, 2, 3, 5, 8], cases_per_N=5, seed=SEED + 1,
                                          max_abs_errors={k: float(v) for k, v in worst34.items()})
check("S3/S4 three modes", max(worst34.values()) < 1e-10, worst34)

from scipy.linalg import expm  # noqa: E402

worst_c = dict(binomial_fourier=0.0, condensate_is_rotation=0.0, commutator_mean_real=0.0,
               variance_Z_fourier=0.0, variance_X_fourier=0.0)
for N in range(1, 13):
    j = np.arange(N + 1)
    b = np.array([math.comb(N, k) for k in j]) / 2 ** N
    DX, DZ, DY = dG_occ(X, N) / N, dG_occ(Z, N) / N, dG_occ(Y, N)
    vac = np.zeros(N + 1, dtype=complex)
    vac[0] = 1.0
    for _ in range(4):
        phi = rng2.uniform(-np.pi, np.pi)
        worst_c["binomial_fourier"] = max(worst_c["binomial_fourier"],
                                          abs(np.sum(b * np.exp(1j * (j - N / 2) * phi)) - np.cos(phi / 2) ** N))
        th = rng2.uniform(0.05, np.pi - 0.05)
        c = condensate_occ(np.array([np.cos(th / 2), np.sin(th / 2)]), N)
        rot = expm(-1j * th * DY / 2) @ vac      # e^{-i theta J_y}|0...0>, J_y = dG(Y)/2
        worst_c["condensate_is_rotation"] = max(worst_c["condensate_is_rotation"], np.abs(rot - c).max())
        worst_c["commutator_mean_real"] = max(worst_c["commutator_mean_real"],
                                              abs(np.vdot(c, (DX @ DZ - DZ @ DX) @ c)))
    # a real mixture of three condensates: thetas t_i, weights q_i; c_l = sum q_i e^{i l t_i}
    ts = rng2.uniform(0.05, np.pi - 0.05, size=3) * np.array([1, 1, -1])
    qs = rng2.dirichlet(np.ones(3))
    G = sum(qs[i] * np.outer(v, v.conj()) for i, v in
            enumerate(condensate_occ(np.array([np.cos(t / 2), np.sin(t / 2)]), N) for t in ts))
    c1, c2 = np.sum(qs * np.exp(1j * ts)), np.sum(qs * np.exp(2j * ts))
    for D, pred in [(DZ, (1 + c2.real) / 2 - c1.real ** 2 + (1 - c2.real) / (2 * N)),
                    (DX, (1 - c2.real) / 2 - c1.imag ** 2 + (1 + c2.real) / (2 * N))]:
        mean = np.trace(G @ D).real
        var = np.trace(G @ D @ D).real - mean ** 2
        key = "variance_Z_fourier" if D is DZ else "variance_X_fourier"
        worst_c[key] = max(worst_c[key], abs(var - pred))
results["circle_float"] = dict(N=list(range(1, 13)), seed=SEED + 1,
                               max_abs_errors={k: float(v) for k, v in worst_c.items()})
check("circle", max(worst_c.values()) < 1e-10, worst_c)

# ---------------------------------------------------------------------------------------------
# Added in round 2 (review of 2026-12-09): the bound of Statement 5(2) with the coefficient 5/16
# and what is and is not sharp about it. No random numbers.
# ---------------------------------------------------------------------------------------------
def coeffs(s, N, K):
    """psi_j (j <= N, else 0) and psi_inf_j, j < K, for a real v with |v|^2 = s (step <1>2)"""
    j = np.arange(K)
    pinf = np.exp(-s / 2 + j * 0.5 * math.log(s) - 0.5 * gammaln(j + 1))
    c = np.zeros(K)
    for jj in range(min(N, K - 1) + 1):
        c[jj] = math.sqrt(math.prod(1 - i / N for i in range(jj)))
    kappa = (1 + s / N) ** (-N / 2)
    return kappa * c * np.exp(j * 0.5 * math.log(s) - 0.5 * gammaln(j + 1)), pinf


r2 = {}
# (a) step <1>2, term by term: (psi_j - psi_inf_j)^2 <= e^{s^2/2N} psi_inf_j^2 ((s^2/4N)^2 + ((j)_2/2N)^2)
worst_ratio = 0.0
for s in [1e-3, 0.1, 0.49, 1.0, 2.5, 6.0]:
    for N in [1, 2, 3, 5, 10, 40, 320]:
        psi, pinf = coeffs(s, N, 400)
        j = np.arange(400)
        rhs = math.exp(s * s / (2 * N)) * pinf**2 * ((s * s / (4 * N)) ** 2 + (j * (j - 1) / (2 * N)) ** 2)
        mask = pinf > 1e-150
        worst_ratio = max(worst_ratio, float(np.max((psi[mask] - pinf[mask]) ** 2 / np.maximum(rhs[mask], 1e-300))))
r2["step12_max_lhs_over_rhs"] = worst_ratio
check("round 2 step <1>2", worst_ratio <= 1 + 1e-12, worst_ratio)
# (b) Xi_0(s)^2 from the Poisson sum against 5/16 s^4 + s^3 + s^2/2
worst_xi = max(abs(A_M(s, 0) ** 2 - (5 / 16 * s**4 + s**3 + s**2 / 2)) / (5 / 16 * s**4 + s**3 + s**2 / 2)
               for s in [0.01, 0.49, 1.0, 2.5, 6.0])
r2["Xi0_closed_form_rel_err"] = worst_xi
check("round 2 Xi_0 closed form", worst_xi < 1e-12, worst_xi)
# (c) N = 1: bound / distance -> 1 as s -> 0
n1 = []
for s in [1e-1, 1e-2, 1e-3, 1e-4]:
    psi, pinf = coeffs(s, 1, 400)
    d = math.sqrt(np.sum((psi - pinf) ** 2))
    bnd = math.exp(s * s / 4) * A_M(s, 0)
    n1.append(dict(s=s, distance=d, bound=bnd, ratio=bnd / d))
    check("round 2 N=1 bound holds", d <= bnd, (s, d, bnd))
r2["N1_bound_over_distance"] = n1
check("round 2 N=1 ratio -> 1", n1[-1]["ratio"] < 1.001, n1[-1])
# (d) fixed s, large N: bound / distance -> 2 sqrt((5s^2/16 + s + 1/2)/(s + 1/2)) >= 2
big_n = []
for s in [0.49, 2.5]:
    N = 2560
    psi, pinf = coeffs(s, N, 400)
    d = math.sqrt(np.sum((psi - pinf) ** 2))
    bnd = math.exp(s * s / (4 * N)) * A_M(s, 0) / N
    pred = 2 * math.sqrt((5 * s * s / 16 + s + 0.5) / (s + 0.5))
    big_n.append(dict(s=s, N=N, bound_over_distance=bnd / d, predicted_limit=pred))
    check("round 2 large-N ratio", abs(bnd / d - pred) < 1e-2 * pred, (s, bnd / d, pred))
r2["large_N_bound_over_distance"] = big_n
# (e) one lowering operator: <zhat(v);N| atilde |zhat(v);N> = v / (1 + s/N) exactly; N * error -> |v| s
low = []
worst_low = 0.0
for v in [V1, V2]:
    s = abs(v) ** 2
    for N in [5, 40, 2560]:
        x = hp_state(v, N)
        val = np.vdot(x, B_apply(x, N))
        worst_low = max(worst_low, abs(val - v / (1 + s / N)))
        low.append(dict(v=str(v), N=N, N_times_error=float(N * abs(val - v)), limit=abs(v) * s))
r2["one_lowering_operator"] = dict(max_abs_err_vs_v_over_1_plus_s_over_N=worst_low, cases=low)
check("round 2 one lowering operator", worst_low < 1e-10, worst_low)
results["round2"] = r2

# ---------------------------------------------------------------------------------------------
# write
# ---------------------------------------------------------------------------------------------
try:
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                         text=True).stdout.strip()
except Exception:
    rev = "unknown"
meta = dict(node="bo-hbar", command="bin/light -- .venv/bin/python test/bo-hbar/check_bo-hbar.py" + (" --write-runs" if WRITE_RUNS else ""),
            seed=SEED, git_head=rev, python=sys.version.split()[0], numpy=np.__version__,
            seconds=round(time.time() - T0, 2), failures=failures, all_passed=not failures)
OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "check_bo-hbar.json", "w") as f:
    json.dump(dict(meta=meta, results=results), f, indent=1)

lines = [f"bo-hbar check  ({meta['command']}; seed {SEED}; git {rev}; {meta['seconds']} s)",
         f"all passed: {not failures}"]
for x in results["S2_commutator_exact"]:
    lines.append(f"S2 exact commutator, r={x['r']}, N=1..{x['Nmax']}: max residual {x['max_abs_residual']} "
                 f"(integer arithmetic, entries < 2^50: {x['integer_exact']})")
lines.append(f"S2 float, qubit N<=40: max residual {results['S2_commutator_float']['max_abs_residual']:.2e}")
lines.append(f"S3 exact, N=1..40: mean equal {results['S3_variance_exact']['mean_equal']}, "
             f"variance = Var_P/N exactly {results['S3_variance_exact']['variance_equal']}")
lines.append(f"S4 exact, N=1..40: |<z;N|w;N>|^2 = (1-dist^2)^N exactly {results['S4_overlap_exact']['equal_all_N']}")
lines.append(f"S1 area: max |Omega - sin/2| {results['S1_area']['max_err_Omega_vs_sin_over_2']:.1e}; "
             f"total {results['S1_area']['total_area']:.12f} (2pi = {2*np.pi:.12f}); "
             f"Omega(X_A,u)-dy_A(u) err {results['S1_generator_bracket']['max_err_Omega_XA_vs_dyA']:.1e}; "
             f"bracket err {results['S1_generator_bracket']['max_err_bracket']:.1e} (r=2,3,4, 10 cases each)")
lines.append(f"S5 cases: {len(states)} qubit states, {len(mels)} qubit matrix elements, {len(three)} three-mode states, "
             f"{len(three_me)} three-mode matrix elements; all within the bounds of Statement 5: "
             f"{all(x['holds'] for x in states + mels + three + three_me)}")
r3 = [x["bound"] / x["error"] for x in three_me if x["N"] == 80 and x["error"] > 1e-12]
lines.append(f"S5 three-mode matrix elements at N=80: min bound/error {min(r3):.2f} over {len(r3)} nonzero cases")
lines.append("S5 three-mode matrix elements, N*error at N=5,10,20,40,80 for m=(1,0), n=(0,1) and m=(1,1), n=(2,0):")
for (va, vb) in PAIRS3:
    for (m, n) in [((1, 0), (0, 1)), ((1, 1), (2, 0))]:
        row = [x["N_times_error"] for x in three_me if x["v"] == str(va) and x["m"] == m and x["n"] == n]
        lines.append(f"  v={va} v'={vb} m={m} n={n}: " + " ".join(f"{y:.5f}" for y in row))
big = [x for x in states + mels if x["N"] == Ns[-1] and (x.get("error", x.get("distance")) > 0)]
ratios = [x["bound"] / x.get("error", x.get("distance")) for x in big]
results["S5_bound_over_error_at_Nmax"] = dict(N=Ns[-1], min=min(ratios), max=max(ratios), cases=len(ratios))
lines.append(f"S5 bound/error at N={Ns[-1]} over {len(ratios)} nonzero cases: min {min(ratios):.2f}, max {max(ratios):.2f}")
lines.append("S5 qubit states: v, N, distance, N*distance, bound, limit")
for x in states:
    if x["N"] in (5, 10, 20, 40, 320, 2560):
        lines.append(f"  {x['v']:>10} {x['N']:5d} {x['distance']:.6e} {x['N_times_distance']:.6f} "
                     f"{x['bound']:.6e} {x['limit_of_N_times_distance']:.6f}")
lines.append("S5 qubit matrix elements <zhat(v)|atilde^dag^m atilde^n|zhat(v')>: v, v', (m,n), N, error, N*error, bound")
for x in mels:
    if x["N"] in (40, 2560) and (x["m"], x["n"]) in [(1, 1), (2, 1), (3, 1)]:
        lines.append(f"  {x['v']:>10} {x['vprime']:>10} ({x['m']},{x['n']}) {x['N']:5d} {x['error']:.3e} "
                     f"{x['N_times_error']:.4f} {x['bound']:.3e}")
lines.append(f"S5 three modes v=(0.6,0.4i), s={three[0]['s']:.2f}, limit of N*distance {three[0]['limit_of_N_times_distance']:.6f}: "
             "N, distance, bound, N*distance, |err| of <atilde2^dag atilde3>, bound")
for x in three:
    lines.append(f"  {x['N']:3d} {x['distance']:.4e} {x['bound']:.4e} {x['N_times_distance']:.4f} "
                 f"{x['me_B2dag_B3_error']:.3e} {x['me_bound']:.3e}")
e34 = results["S3_S4_three_modes_float"]["max_abs_errors"]
lines.append("S3, S4 three modes (r=3, N=1,2,3,5,8, 5 cases each, float): max errors "
             + ", ".join(f"{k} {v:.1e}" for k, v in e34.items()))
ec = results["circle_float"]["max_abs_errors"]
lines.append("circle (rebit condensates, N=1..12, float): max errors "
             + ", ".join(f"{k} {v:.1e}" for k, v in ec.items()))
lines.append(f"round 2: step <1>2 term by term, max lhs/rhs {r2['step12_max_lhs_over_rhs']:.4f}; "
             f"Xi_0^2 = 5/16 s^4 + s^3 + s^2/2 to {r2['Xi0_closed_form_rel_err']:.1e} (relative)")
lines.append("round 2: N=1, bound/distance at s = 1e-1, 1e-2, 1e-3, 1e-4: "
             + ", ".join(f"{x['ratio']:.6f}" for x in r2["N1_bound_over_distance"]))
lines.append("round 2: N=2560, bound/distance against 2 sqrt((5s^2/16+s+1/2)/(s+1/2)): "
             + ", ".join(f"s={x['s']}: {x['bound_over_distance']:.4f} vs {x['predicted_limit']:.4f}"
                         for x in r2["large_N_bound_over_distance"]))
lines.append(f"round 2: <atilde> = v/(1+s/N) to {r2['one_lowering_operator']['max_abs_err_vs_v_over_1_plus_s_over_N']:.1e}; "
             "N*|<atilde> - v| at N=5, 40, 2560 (limit |v| s): "
             + "; ".join(f"v={x['v']}, N={x['N']}: {x['N_times_error']:.5f} ({x['limit']:.5f})"
                         for x in r2["one_lowering_operator"]["cases"]))
if failures:
    lines.append("FAILURES:")
    lines += failures
with open(OUT / "check_bo-hbar.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
sys.exit(1 if failures else 0)
