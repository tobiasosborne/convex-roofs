"""Probe 03: Numerical tests of ALL THREE candidates for Question (i) (Duistermaat-Heckman):
  (i)(1) Counting ensembles via Gram matrix: exact piecewise-linear DH density on {p < s} for r=2, m=3
         vs 200,000 Haar U(3) draws; plus Haar-HJW convergence to Scrooge as m -> inf.
  (i)(2) Local unitaries / Heckman DOS: exact Schur multiplicity weight N^(d_A-1) dim(U_A) dim(U_B) / D_N
         vs polynomial Schmidt density p_Schmidt(x) for 2x2 and 2x3; plus compressed 3D subspace V DOS.
  (i)(3) Canonical MaxEnt ensemble exp<psi|W|psi>/Z(W): exact finite sum Z(W) for r=2,3,4 vs MC/quadrature,
         free-boson limit h_N(e^{w/N})/D_N -> Z(W), MaxEnt vs Scrooge comparison, and 1D DH-HS smoothed
         variance roof R_tau(rho) -> F_Q(rho, A)/4.

Command: bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_03_duistermaat_heckman.py
"""
import numpy as np
from math import factorial, comb, log2
from scipy.linalg import eigh
from scipy.optimize import minimize

rng = np.random.default_rng(12345)

def haar_unitary(m, n_samples, rng):
    """Draw n_samples Haar-random m x m unitaries via QR with positive diagonal R."""
    Z = rng.standard_normal((n_samples, m, m)) + 1j * rng.standard_normal((n_samples, m, m))
    Qs = np.empty_like(Z)
    for k in range(n_samples):
        Q, R = np.linalg.qr(Z[k])
        d = np.diag(R)
        ph = d / np.abs(d)
        Qs[k] = Q * ph[None, :]
    return Qs

# ==============================================================================
# PART (i)(1): Gram matrix DH piecewise polynomial density (r=2, m=3) & Haar-HJW
# ==============================================================================
print("=== Part (i)(1): Duistermaat-Heckman Density of HJW Weights (r=2, m=3) ===")
# Take rho = diag(0.7, 0.3), padded to s = (0.7, 0.3, 0.0).
# For a Haar-random G = U diag(s) U^dagger in O_s (m=3, distinct s1 > s2 > s3),
# the exact DH density of (p1, p2) (with p3 = s1+s2+s3 - p1 - p2) on the permutahedron
# is the convolution of the 3 positive-root edge segments (Horn / Heckman / B-spline of degree 1 = tent function)!
# Explicitly: for m=3 with s1 > s2 > s3, the DH density on the hexagon conv(S_3 * s) is
# proportional to the piecewise-linear tent function supported on the hexagon with vertices S_3 * s,
# peaking linearly on the inner triangle (wait: for 3 distinct eigenvalues, the 3-step B-spline on A_2):
# Exact formula via inverse Fourier/Laplace of HCIZ!
# Let's check exact 1D marginal of p1 = sum_a |U_{1a}|^2 s_a!
# Since (|U_{11}|^2, |U_{12}|^2, |U_{13}|^2) is UNIFORM on the 2-simplex Delta_2 (Dirichlet(1,1,1))!
# Wait: for ANY m and ANY s = (s1 > s2 > ... > sm), the 1D marginal of p1 = (U diag(s) U^*)_{11}
# is the linear image of uniform simplex Delta_{m-1}: a B-spline (piecewise polynomial of degree m-2)!
# For m=3, s = (0.7, 0.3, 0.0): p1 has EXACT triangular density:
#   f(p1) = 2 / ((s1 - s3)(s2 - s3)) * (p1 - s3)  for s3 <= p1 <= s2
#   f(p1) = 2 / ((s1 - s3)(s1 - s2)) * (s1 - p1)  for s2 <= p1 <= s1
# And the 2D joint density of (p1, p2) is piecewise-linear on the 7 regions of the hexagon
# formed by the 6 permutations of (s1, s2, s3) (explicit formula via 3-root box spline / DH)!
s = np.array([0.7, 0.3, 0.0])
s1, s2, s3 = s
n_draws = 100_000
Qs = haar_unitary(3, n_draws, rng)
# Diagonal of U diag(s) U^dagger: p_j = sum_a |U_{ja}|^2 s_a
P_mat = np.abs(Qs) ** 2 @ s  # shape (n_draws, 3)

# Verify exact 1D piecewise-linear density of p1 on [0, 0.7]
def dh_1d_marginal(x, s1, s2, s3):
    if x < s3 or x > s1:
        return 0.0
    if x <= s2:
        return 2.0 * (x - s3) / ((s1 - s3) * (s2 - s3))
    return 2.0 * (s1 - x) / ((s1 - s3) * (s1 - s2))

# Also verify EXACT 2D DH density of (p1, p2) via HCIZ / exact A_2 box spline!
# For A_2 (3x3 Hermitian orbit with distinct s1 > s2 > s3), the exact DH density in (p1, p2) coordinates
# (with dp1 dp2 Lebesgue measure on the plane p1+p2+p3=1) is given by:
#   rho_DH(p1, p2) = (1 / ((s1-s2)(s1-s3)(s2-s3))) * sum_{w in S_3} sgn(w) * H(p - w(s))
# where H(u1, u2) = max(0, min(u1, -u2)) ? Let's derive exact Green's function of (d/dp1 - d/dp3)(d/dp2 - d/dp3)(d/dp1 - d/dp2)!
# Wait: Laplace transform L(t1, t2, t3) = 2 * sum_{w in S_3} sgn(w) exp(t . w(s)) / ((t1-t2)(t1-t3)(t2-t3) * Delta(s))!
# Set t3 = 0: denominator is t1 * t2 * (t1 - t2) = t1 * t2 * (t1 - t2).
# Inverse Laplace of 1 / (t1 * t2 * (t1 - t2)) supported in cone {u1 >= 0, u1 + u2 >= 0, u2 <= ...}?
# Let's check: for cone u = a*(1,0) + b*(0,1) + c*(1,-1) with a,b,c >= 0 -> wait:
# exp(t . x) integrated over a,b,c >= 0 with x = a(1,0) + b(0,1) + c(1,-1):
#   integral da db dc exp(a*t1 + b*t2 + c*(t1-t2)) = 1 / ((-t1)(-t2)(t2-t1)) = 1 / (t1 * t2 * (t1 - t2)) (for Re(t1)<0, Re(t2)<0, Re(t1-t2)<0)!
# Wait: the pushforward of Lebesgue measure on a,b,c >= 0 under (u1, u2) = (a + c, b - c) is:
#   for fixed (u1, u2): a = u1 - c >= 0 => c <= u1; b = u2 + c >= 0 => c >= -u2; c >= 0.
#   So c ranges over [max(0, -u2), u1], length = max(0, u1 - max(0, -u2)) = max(0, min(u1, u1 + u2))!!
# CHECK THAT!!
# If u1 = a+c, u2 = b-c with a,b,c >= 0: u1 >= 0 AND u1 + u2 = a + b >= 0, and length of c-interval is min(u1, u1 + u2)!
# Let's test this EXACT formula right now!!
def dh_2d_exact(p1, p2, s):
    # Cone measure for e1=(1,0), e2=(0,1), e3=(1,-1): K(u1, u2) = max(0, min(u1, u1 + u2))
    # Wait: Laplace of K(-u) with Re(t1)>0, Re(t2)>0, Re(t1-t2)>0 gives 1/(t1*t2*(t1-t2)).
    # Sign: in HCIZ, integral exp(t1 p1 + t2 p2) rho(p1, p2) dp1 dp2
    #      = 2! * sum_{w in S_3} sgn(w) exp(t1 s_{w(1)} + t2 s_{w(2)}) / (t1 t2 (t1-t2) * (s1-s2)(s1-s3)(s2-s3))?
    # Note: Delta(t) = (t1-t2)(t1-t3)(t2-t3) = (t1-t2) t1 t2 (at t3=0).
    # Delta(s) = (s1-s2)(s1-s3)(s2-s3).
    # Sign of w(s) shift: exp(t1 w1 + t2 w2) / (t1 t2 (t1-t2)) = int_{u1,u1+u2>=0} exp(t1(w1-u1) + t2(w2-u2)) K(u1,u2) du1 du2
    # Wait: for p = w - u, u = w - p, so u1 = w1 - p1, u2 = w2 - p2!
    # Check: int exp(t1(w1-u1)+t2(w2-u2)) K(u) du = exp(t1 w1 + t2 w2) * int_{a,b,c>=0} exp(-a t1 - b t2 - c(t1-t2)) da db dc
    #   = exp(t1 w1 + t2 w2) / (t1 * t2 * (t1 - t2))!! EXACT!!
    from itertools import permutations
    Delta_s = (s[0] - s[1]) * (s[0] - s[2]) * (s[1] - s[2])
    perms = [
        ((0, 1, 2), +1), ((0, 2, 1), -1), ((1, 0, 2), -1),
        ((1, 2, 0), +1), ((2, 0, 1), +1), ((2, 1, 0), -1),
    ]
    total = 0.0
    for perm, sgn in perms:
        u1 = s[perm[0]] - p1
        u2 = s[perm[1]] - p2
        val = max(0.0, min(u1, u1 + u2))
        total += sgn * val
    return 2.0 * total / Delta_s

# Test 1D marginal bins against exact piecewise-linear formula
edges = np.linspace(0.0, 0.7, 15)
hist, _ = np.histogram(P_mat[:, 0], bins=edges, density=True)
centers = 0.5 * (edges[:-1] + edges[1:])
exact_1d = np.array([dh_1d_marginal(c, s1, s2, s3) for c in centers])
max_1d_err = float(np.max(np.abs(hist - exact_1d)))
print(f"1D marginal of p1 (14 bins, N={n_draws}): max |MC - exact piecewise-linear| = {max_1d_err:.4f} (MC std ~ {np.sqrt(14/n_draws):.4f})")

# Test 2D joint density on interior grid points of the hexagon vs empirical 2D histogram
H2, xe, ye = np.histogram2d(P_mat[:, 0], P_mat[:, 1], bins=14, range=[[0, 0.7], [0, 0.7]], density=True)
xc = 0.5 * (xe[:-1] + xe[1:])
yc = 0.5 * (ye[:-1] + ye[1:])
exact_2d = np.array([[dh_2d_exact(x, y, s) for y in yc] for x in xc])
# Check normalization of exact_2d by numerical integration on fine grid
gx = np.linspace(0, 0.7, 351)
dx = gx[1] - gx[0]
Z_check = sum(dh_2d_exact(x, y, s) for x in gx for y in gx) * dx * dx
# Check interior bins where cell is inside support
mask = exact_2d > 0.5
max_2d_err = float(np.max(np.abs(H2[mask] - exact_2d[mask])))
mean_2d_err = float(np.mean(np.abs(H2[mask] - exact_2d[mask])))
print(f"2D exact DH density integral = {Z_check:.6f} (should be 1.000000)")
print(f"2D joint (p1, p2) on {int(np.sum(mask))} interior bins: mean |MC - exact DH| = {mean_2d_err:.4f}, max = {max_2d_err:.4f}")

# Check Haar-HJW random ensemble average vs Scrooge average vs Exact roof as m grows
# Take qubit rho = diag(0.7, 0.3), f(P) = Var_P(X) = 1 - <X>^2.
# Exact roof = F_Q(rho, X)/4 = (0.7 - 0.3)^2 = 0.16.
# Scrooge average: E_{GAP(rho)}[1 - <X>^2] = 1 - E[4 |z0|^2 |z1|^2 cos^2 phi] = 1 - 2 E[t(1-t)] under GAP(rho)!
# Compute Scrooge average via Monte Carlo (200k Gaussian draws) and analytical integration
rho_eig = np.array([0.7, 0.3])
# Under GAP(rho) on CP^1: density of t = |z1|^2 is (2/(0.7*0.3)) * ((1-t)/0.7 + t/0.3)^{-3}
ts_q = np.linspace(0, 1, 20001)
dens_scrooge = (2.0 / (0.7 * 0.3)) * ((1.0 - ts_q) / 0.7 + ts_q / 0.3) ** (-3)
# f_avg_over_phi(t) = 1 - 2*t*(1-t) since avg cos^2(phi) = 1/2
scrooge_varX = float(np.trapezoid((1.0 - 2.0 * ts_q * (1.0 - ts_q)) * dens_scrooge, ts_q))
print(f"\nHaar-HJW random m-atom average of Var_X at rho=diag(0.7,0.3): exact roof = 0.160000, Scrooge avg = {scrooge_varX:.6f}")
for m in [2, 3, 5, 10, 30, 100]:
    ns = 5000 if m <= 10 else 1000
    Us = haar_unitary(m, ns, rng)
    # Columns of sqrt(rho) U_{0:2, :} -> v_{j} = (sqrt(0.7) U_{0,j}, sqrt(0.3) U_{1,j})
    vals = []
    for k in range(ns):
        Y = np.vstack([np.sqrt(0.7) * Us[k, 0, :], np.sqrt(0.3) * Us[k, 1, :]])  # 2 x m
        ps = np.sum(np.abs(Y) ** 2, axis=0)
        # <X>_j = 2 Re(Y_{0j}^* Y_{1j}) / p_j
        ex = 2.0 * np.real(Y[0, :].conj() * Y[1, :]) / np.maximum(ps, 1e-30)
        vals.append(float(np.sum(ps * (1.0 - ex ** 2))))
    print(f"  m={m:3d}: E_Haar[avg Var_X] = {np.mean(vals):.6f} +/- {np.std(vals)/np.sqrt(ns):.6f} (min seen: {np.min(vals):.6f})")

# ==============================================================================
# PART (i)(2): Local Unitaries / Heckman Quantum DOS vs Schmidt Polynomial Density
# ==============================================================================
print("\n=== Part (i)(2): Heckman Schur Multiplicity Density vs Polynomial Schmidt Density ===")
# Two qubits (dA=2, dB=2): p_Schmidt(t) = 6*(1 - 2t)^2 on [0, 1/2]
# Quantum: W_N(j) = (N - 2j + 1)^2 / C(N+3, 3), j=0..N//2
for N in [20, 100, 500]:
    js = np.arange(N // 2 + 1)
    ts = js / float(N)
    DN = comb(N + 3, 3)
    q_dens = N * ((N - 2 * js + 1) ** 2) / DN
    c_dens = 6.0 * (1.0 - 2.0 * ts) ** 2
    max_err = float(np.max(np.abs(q_dens - c_dens)))
    # Also compare CDF of entropy S(t) = h_2(t) vs M_N eigenvalue log2(f^lambda)/N
    print(f"  2x2, N={N:3d}: max |N*W_N(j) - 6(1-2j/N)^2| = {max_err:.5f} (O(1/N): N*err = {N*max_err:.3f})")

# Also check dA=2, dB=3: p_Schmidt(t) = C * t*(1-t)*(1-2t)^2 on [0, 1/2]
# Integral_0^{1/2} t(1-t)(1-2t)^2 dt = 1/60 -> C = 60? Check: int_0^{1/2} t(1-t)(1-4t+4t^2) dt = 1/60! Wait let's check numerically!
# Weyl dim for U(3) with lambda=(N-j, j, 0): (N-2j+1)(N-j+2)(j+1)/2
# Weyl dim for U(2) with lambda=(N-j, j): (N-2j+1)
# D_N = C(N+5, 5)
ts_grid = np.linspace(0, 0.5, 10001)
C23 = 1.0 / float(np.trapezoid(ts_grid * (1 - ts_grid) * (1 - 2 * ts_grid) ** 2, ts_grid))
for N in [20, 100, 500]:
    js = np.arange(N // 2 + 1)
    ts = js / float(N)
    DN = comb(N + 5, 5)
    dimA = N - 2 * js + 1
    dimB = (N - 2 * js + 1) * (N - js + 2) * (js + 1) // 2
    q_dens = N * (dimA * dimB) / DN
    c_dens = C23 * ts * (1.0 - ts) * (1.0 - 2.0 * ts) ** 2
    max_err = float(np.max(np.abs(q_dens - c_dens)))
    print(f"  2x3, N={N:3d}: C23={C23:.1f}, max |N*W_N(j) - 60*t(1-t)(1-2t)^2| = {max_err:.5f}")

# Check compressed 3D subspace V of C^2 x C^2: compare bulk DOS of M_N|_V vs Haar-V law of S(Tr_B P)!
# On Sym^N(C^2 x C^2), M_N = (1/N) sum_j log2(f_j) Pi_j where Pi_j is eigenspace of D^\dagger D with eigenvalue j(N-j+1)!
# Because D = a_{00} a_{11} - a_{01} a_{10}, we can build D^\dagger D in occupation basis of 4 modes for N=4, 6, 8!
def build_2qubit_MN(N):
    r"""Build exact M_N on Sym^N(C^4) using D^\dagger D = j(N-j+1) on sector (N-j, j)."""
    states = []
    idx = {}
    for n0 in range(N + 1):
        for n1 in range(N - n0 + 1):
            for n2 in range(N - n0 - n1 + 1):
                n3 = N - n0 - n1 - n2
                idx[(n0, n1, n2, n3)] = len(states)
                states.append((n0, n1, n2, n3))
    D_dim = len(states)
    # Build D acting from N to N-2? Easier: build D^\dagger D directly on Sym^N!
    # D = a0 a3 - a1 a2 => D^\dagger D = n0 n3 + n1 n2 - a0^\dagger a3^\dagger a1 a2 - a1^\dagger a2^\dagger a0 a3
    # Wait: check [a0 a3, a0^\dagger a3^\dagger] = n0 + n3 + 1; normal order of D^\dagger D:
    # D^\dagger = a0^\dagger a3^\dagger - a1^\dagger a2^\dagger
    # D^\dagger D = a0^\dagger a3^\dagger a0 a3 + a1^\dagger a2^\dagger a1 a2 - a0^\dagger a3^\dagger a1 a2 - a1^\dagger a2^\dagger a0 a3
    #             = n0 n3 + n1 n2 - a0^\dagger a3^\dagger a1 a2 - a1^\dagger a2^\dagger a0 a3!
    H = np.zeros((D_dim, D_dim), dtype=float)
    for r_i, (n0, n1, n2, n3) in enumerate(states):
        H[r_i, r_i] = n0 * n3 + n1 * n2
        if n1 >= 1 and n2 >= 1:
            c_i = idx[(n0 + 1, n1 - 1, n2 - 1, n3 + 1)]
            H[c_i, r_i] -= np.sqrt((n0 + 1) * (n3 + 1) * n1 * n2)
        if n0 >= 1 and n3 >= 1:
            c_i = idx[(n0 - 1, n1 + 1, n2 + 1, n3 - 1)]
            H[c_i, r_i] -= np.sqrt(n0 * n3 * (n1 + 1) * (n2 + 1))
    evals, evecs = eigh(H)
    # Map eigenvalue j(N-j+1) -> log2(f_j)/N
    mn_eigs = np.zeros(D_dim)
    for k, ev in enumerate(evals):
        # Solve j(N-j+1) = ev => j = ((N+1) - sqrt((N+1)^2 - 4 ev))/2
        disc = max(0.0, (N + 1) ** 2 - 4.0 * ev)
        j = int(round(0.5 * ((N + 1) - np.sqrt(disc))))
        fj = comb(N, j) - (comb(N, j - 1) if j >= 1 else 0)
        mn_eigs[k] = log2(fj) / N
    MN = (evecs * mn_eigs) @ evecs.T
    return MN, states

# Take a fixed 3D subspace V = span{|00>, |01>, |11>} (simple coordinate subspace, so Sym^N V = {n2 == 0}!)
# Wait: on V = span{|00>, |01>, |11>}, compute mean and variance of S(Tr_B P) under Haar(V) vs mean/var of eigs(M_N|_V)!
Z_v = rng.standard_normal((100_000, 3)) + 1j * rng.standard_normal((100_000, 3))
Z_v /= np.linalg.norm(Z_v, axis=1, keepdims=True)
# State: Z0 |00> + Z1 |01> + 0 |10> + Z2 |11> => det(Z) = Z0 * Z2
C_v = 2.0 * np.abs(Z_v[:, 0] * Z_v[:, 2])
t_v = 0.5 * (1.0 - np.sqrt(np.maximum(0.0, 1.0 - C_v ** 2)))
S_v = np.where(t_v > 1e-15, -t_v * np.log2(t_v) - (1 - t_v) * np.log2(1 - t_v), 0.0)
print(f"\nCompressed 3D subspace V = span{{|00>,|01>,|11>}}: Haar mean S = {np.mean(S_v):.5f}, std = {np.std(S_v):.5f}")
for N in [4, 6, 8, 10, 12]:
    MN, states = build_2qubit_MN(N)
    keep = [i for i, st in enumerate(states) if st[2] == 0]
    MN_V = MN[np.ix_(keep, keep)]
    eigs_V = np.linalg.eigvalsh(MN_V)
    print(f"  N={N:2d} (dim={len(keep):3d}): mean(M_N|_V) = {np.mean(eigs_V):.5f} (gap {np.mean(S_v)-np.mean(eigs_V):.5f}), std = {np.std(eigs_V):.5f}")

# ==============================================================================
# PART (i)(3): Canonical MaxEnt Z(W) exact finite sum, free-boson limit, Scrooge,
#              and 1D DH-Hubbard-Stratonovich Smoothed Variance Roof!
# ==============================================================================
print("\n=== Part (i)(3): Exact DH Z(W), Free-Boson Limit, Scrooge, and Smoothed Variance Roof ===")
def Z_DH(w):
    """Exact Duistermaat-Heckman finite sum Z(W) = (r-1)! sum_i exp(w_i) / prod_{j!=i}(w_i - w_j).
    Handles near-degenerate eigenvalues via contour / divided difference."""
    w = np.asarray(w, dtype=float)
    r = len(w)
    # Shift by max(w) for numerical stability
    wmax = np.max(w)
    ws = w - wmax
    # Check min spacing; if well-separated use direct formula
    diffs = np.abs(ws[:, None] - ws[None, :]) + np.eye(r) * 1e9
    if np.min(diffs) > 1e-5:
        total = 0.0
        for i in range(r):
            denom = 1.0
            for j in range(r):
                if j != i:
                    denom *= (ws[i] - ws[j])
            total += np.exp(ws[i]) / denom
        return float(factorial(r - 1) * total * np.exp(wmax))
    # Fallback: Cauchy contour integral on circle around spectrum (machine precision!)
    R = max(1.0, float(np.max(np.abs(ws))) + 1.5)
    M = 64
    th = 2.0 * np.pi * np.arange(M) / M
    z = R * np.exp(1j * th)
    # Z = (r-1)! * (1/(2pi i)) oint e^z / prod(z - ws_i) dz = (r-1)! * mean( z * e^z / prod(z - ws_i) )
    prod_term = np.prod(z[:, None] - ws[None, :], axis=1)
    val = np.mean(z * np.exp(z) / prod_term)
    return float(np.real(factorial(r - 1) * val * np.exp(wmax)))

def hN_free_boson(w, N):
    """Exact (1/D_N) Tr_{Sym^N}(exp(dG(W)/N)) = (1/D_N) h_N(exp(w_1/N), ..., exp(w_r/N))."""
    r = len(w)
    wmax = np.max(w)
    xs = np.exp((w - wmax) / N)
    # Exact DP for complete homogeneous symmetric polynomial h_N(x_1..x_r)
    dp = np.zeros(N + 1)
    dp[0] = 1.0
    for x in xs:
        for k in range(1, N + 1):
            dp[k] += x * dp[k - 1]
    DN = comb(N + r - 1, r - 1)
    return float((dp[N] / DN) * np.exp(wmax))

for r, w_vec in [
    (2, np.array([1.3, -0.7])),
    (3, np.array([1.5, 0.2, -1.1])),
    (4, np.array([2.0, 0.7, -0.4, -1.3])),
]:
    z_exact = Z_DH(w_vec)
    # Monte Carlo over Dirichlet(1,...,1) simplex (200k samples)
    E = rng.exponential(1.0, size=(200_000, r))
    X = E / np.sum(E, axis=1, keepdims=True)
    z_mc = float(np.mean(np.exp(X @ w_vec)))
    z_fb100 = hN_free_boson(w_vec, 100)
    z_fb1000 = hN_free_boson(w_vec, 1000)
    print(f"  r={r}: Z_DH = {z_exact:.10f}, MC(200k) = {z_mc:.10f} (rel err {abs(z_mc-z_exact)/z_exact:.2e}), "
          f"h_100/D = {z_fb100:.8f}, h_1000/D = {z_fb1000:.8f}")

# Compare MaxEnt vs Scrooge for r=3, rho = diag(0.6, 0.3, 0.1)
rho3 = np.array([0.6, 0.3, 0.1])
def grad_logZ_DH(w):
    eps = 1e-6
    z0 = np.log(Z_DH(w))
    g = np.zeros_like(w)
    for i in range(len(w)):
        wp = w.copy(); wp[i] += eps
        wm = w.copy(); wm[i] -= eps
        g[i] = (np.log(Z_DH(wp)) - np.log(Z_DH(wm))) / (2 * eps)
    return g

res_w = minimize(lambda u: np.log(Z_DH(np.append(u, -np.sum(u)))) - np.dot(np.append(u, -np.sum(u)), rho3),
                 np.zeros(2), method='BFGS', options={'gtol': 1e-12})
w_maxent = np.append(res_w.x, -np.sum(res_w.x))
D_maxent = float(np.dot(w_maxent, rho3) - np.log(Z_DH(w_maxent)))
# Compute D(Scrooge || nu) = int p_S ln p_S dnu on simplex Delta_2 (via 200k MC or exact quadrature)
# Exact density of Scrooge on simplex: p_S(x) = r / prod(rho_i) * (sum x_i / rho_i)^{-(r+1)}
E3 = rng.exponential(1.0, size=(300_000, 3))
X3 = E3 / np.sum(E3, axis=1, keepdims=True)
p_scrooge = (3.0 / np.prod(rho3)) * (X3 @ (1.0 / rho3)) ** (-4)
D_scrooge = float(np.mean(p_scrooge * np.log(p_scrooge)))
# Subentropy Q(rho3)
Q3 = -sum((rho3[i] ** 3) * np.log(rho3[i]) / np.prod([rho3[i] - rho3[j] for j in range(3) if j != i]) for i in range(3))
S3 = -float(np.sum(rho3 * np.log(rho3)))
print(f"\nMaxEnt vs Scrooge at rho=diag(0.6,0.3,0.1):")
print(f"  W_MaxEnt = {np.round(w_maxent, 6)}, mean check = {np.round(grad_logZ_DH(w_maxent), 8)}")
print(f"  D(MaxEnt || nu) = {D_maxent:.6f} nats < D(Scrooge || nu) = {D_scrooge:.6f} nats")
print(f"  Subentropy Q(rho) = {Q3:.6f} nats <= S(rho) = {S3:.6f} nats")

# 1D DH-Hubbard-Stratonovich Smoothed Variance Roof R_tau(rho) -> F_Q(rho, A)/4 on non-commuting qutrit!
print("\n1D DH-Hubbard-Stratonovich Smoothed Variance Roof on non-commuting qutrit:")
r = 3
G_q = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
rho_q = G_q @ G_q.conj().T; rho_q /= np.trace(rho_q)
B_q = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
A_q = 0.5 * (B_q + B_q.conj().T)
# Exact F_Q/4
ev_r, U_r = eigh(rho_q)
A_r = U_r.conj().T @ A_q @ U_r
fq4_q = sum(0.5 * ((ev_r[i] - ev_r[j]) ** 2 / (ev_r[i] + ev_r[j])) * abs(A_r[i, j]) ** 2 for i in range(r) for j in range(r))
# Build traceless Hermitian basis of C^3 (8 real params)
basis3 = []
for i in range(2):
    H = np.zeros((3, 3), dtype=complex); H[i, i] = 1.0; H[2, 2] = -1.0; basis3.append(H)
for i in range(3):
    for j in range(i + 1, 3):
        H = np.zeros((3, 3), dtype=complex); H[i, j] = 1.0; H[j, i] = 1.0; basis3.append(H)
        H2 = np.zeros((3, 3), dtype=complex); H2[i, j] = -1j; H2[j, i] = 1j; basis3.append(H2)
rho_dots = np.array([float(np.real(np.trace(H @ rho_q))) for H in basis3])
# Gauss-Hermite nodes for xi ~ N(0, 1): x_gh * sqrt(2), weight w_gh / sqrt(pi)
gh_x, gh_w = np.polynomial.hermite.hermgauss(35)
xi_nodes = gh_x * np.sqrt(2.0)
xi_weights = gh_w / np.sqrt(np.pi)
A2_q = A_q @ A_q

def smoothed_var_roof_dh(tau, x0=None):
    # f(P) = y_{A^2} - y_A^2 -> int exp((y_W - y_{A^2} + y_A^2)/tau) dnu
    # = E_{xi ~ N(0,1)} Z_DH( eigvals( (W - A^2)/tau + sqrt(2/tau)*xi*A ) )
    # Dual: max_W { Tr(W rho) - tau * log( int ... ) }
    h_scale = np.sqrt(2.0 / tau)
    def neg_dual(x):
        W = sum(xi * Hi for xi, Hi in zip(x, basis3))
        H0 = (W - A2_q) / tau
        # Log-sum-exp over Gauss-Hermite nodes for stability!
        log_vals = np.empty(len(xi_nodes))
        for k, xi in enumerate(xi_nodes):
            ev = np.linalg.eigvalsh(H0 + (h_scale * xi) * A_q)
            wmax = np.max(ev)
            z_shift = Z_DH(ev - wmax)
            log_vals[k] = wmax + np.log(max(z_shift, 1e-300))
        m_log = np.max(log_vals)
        logZ = m_log + np.log(np.sum(xi_weights * np.exp(log_vals - m_log)))
        return -(float(np.dot(x, rho_dots)) - tau * logZ)
    x_init = np.zeros(8) if x0 is None else x0
    res = minimize(neg_dual, x_init, method='BFGS', options={'gtol': 1e-7, 'maxiter': 200})
    return -res.fun, res.x

print(f"Exact F_Q(rho, A)/4 = {fq4_q:.8f}, Var_rho(A) = {float(np.real(np.trace(rho_q @ A2_q) - np.trace(rho_q @ A_q)**2)):.8f}")
x_prev = None
for tau in [1.0, 0.3, 0.1, 0.03, 0.01]:
    rtau, x_prev = smoothed_var_roof_dh(tau, x_prev)
    print(f"  tau={tau:6.3f}: R_tau(rho) = {rtau:.8f}, excess = {rtau - fq4_q:.6f}")
