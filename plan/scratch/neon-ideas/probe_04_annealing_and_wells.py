"""Probe 04:
  (A) Sharp zero-temperature effective dimension d_eff = lim_{tau->0} (R_tau - R_f)/(tau ln(1/tau))
      for isolated nondegenerate (d_eff=1), equatorial quadratic (d_eff=1/2), and equatorial quartic (d_eff=1/4).
  (B) Asymmetric 2-well quantum-selection counterterm W_N = W_* + W_1/N + o(1/N) in fixed-marginal
      Toeplitz SDP L_N^T on a qubit with two unequal-curvature wells!
  (C) Modular E_F witness feasibility & BKM contact Hessian check on a two-qubit state.

Command: bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_04_annealing_and_wells.py
"""
import numpy as np
from math import lgamma
from scipy.optimize import minimize_scalar, minimize

# ==============================================================================
# PART (A): Sharp tau -> 0 effective dimension d_eff on CP^1 at rho = I/2
# ==============================================================================
print("=== Part (A): Effective Contact Dimension d_eff = (R_tau - R_f) / (tau ln(1/tau)) ===")
# On CP^1 with Bloch coordinates (x, y, z) = (sin th cos phi, sin th sin phi, cos th),
# Haar measure is (1/2) dz (1/(2pi)) dphi on z in [-1, 1], phi in [0, 2pi).
# All three costs are even under (x,y,z) -> (-x,-y,-z) and z -> -z, so by symmetry W_tau = 0 at rho = I/2!
# Thus R_tau(I/2) = -tau * ln( int exp(-f/tau) dnu ), and R_f(I/2) = 0 for all three!
# Wait: check exact roof = 0 for all three:
#   1) Isolated poles z=+-1: f_iso = (1 - z^2) + y^2 = (1 - z^2)*(1 + sin^2 phi).
#      Zeros ONLY at z = +-1 (two isolated nondegenerate wells on CP^1, codim 2 -> d_eff = 2/2 = 1)!
#   2) Equatorial quadratic: f_eq2 = z^2.
#      Zeros on whole equator z = 0 (dim 1, codim 1 -> d_eff = 1/2)!
#   3) Equatorial quartic: f_eq4 = z^4.
#      Zeros on whole equator z = 0 with quartic transverse (d_eff = 1/4)!

# Compute high-precision integrals by transforming variables near zeros (splitting z or Gauss-Legendre)
def int_1d_symmetric(fn, a, b, n=200):
    x, w = np.polynomial.legendre.leggauss(n)
    t = 0.5 * (b - a) * x + 0.5 * (b + a)
    return float(0.5 * (b - a) * np.sum(w * fn(t)))

def log_Z_iso(tau):
    # int_0^1 dz (1/(2pi)) int_0^{2pi} dphi exp(-(1-z^2)(1+sin^2 phi)/tau)
    # Substitute u = 1 - z^2 in [0, 1], z = sqrt(1-u), dz = du / (2 sqrt(1-u)).
    # Better: use z = 1 - v^2 near pole, or split u in [0, 10*tau] and [10*tau, 1]
    ph_x, ph_w = np.polynomial.legendre.leggauss(80)
    phi = np.pi * (ph_x + 1.0)
    s2 = 1.0 + np.sin(phi) ** 2
    def integrand_u(u):
        # u is 1D array
        ex = np.exp(-u[:, None] * s2[None, :] / tau)
        avg_phi = 0.5 * np.sum(ph_w[None, :] * ex, axis=1)
        return avg_phi / (2.0 * np.sqrt(1.0 - u))
    cut = min(0.5, 40.0 * tau)
    val = int_1d_symmetric(integrand_u, 0.0, cut, 200)
    if cut < 1.0:
        val += int_1d_symmetric(integrand_u, cut, 1.0 - 1e-14, 150)
    return np.log(val)

def log_Z_eq(tau, power):
    # int_0^1 exp(-z^power / tau) dz
    cut = min(1.0, (40.0 * tau) ** (1.0 / power))
    val = int_1d_symmetric(lambda z: np.exp(-(z ** power) / tau), 0.0, cut, 200)
    if cut < 1.0:
        val += int_1d_symmetric(lambda z: np.exp(-(z ** power) / tau), cut, 1.0, 100)
    return np.log(val)

print(f"{'tau':>10s} {'d_eff(iso, th=1)':>18s} {'d_eff(eq2, th=0.5)':>20s} {'d_eff(eq4, th=0.25)':>21s}")
for tau in [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    r_iso = -tau * log_Z_iso(tau)
    r_eq2 = -tau * log_Z_eq(tau, 2)
    r_eq4 = -tau * log_Z_eq(tau, 4)
    denom = tau * np.log(1.0 / tau)
    print(f"{tau:10.1e} {r_iso/denom:18.6f} {r_eq2/denom:20.6f} {r_eq4/denom:21.6f}")

# ==============================================================================
# PART (B): Asymmetric 2-well Quantum-Selection Counterterm W_N = W_* + W_1 / N
# ==============================================================================
print("\n=== Part (B): Asymmetric 2-Well Quantum-Selection Counterterm W_N = W_* + W_1 / N ===")
# Construct axially symmetric qubit cost f(t) (t = |z_1|^2 in [0, 1]) with TWO nondegenerate global minima
# at t1 = 0.25 and t2 = 0.75, with DIFFERENT curvatures!
# f(t) = (t - 0.25)^2 * (t - 0.75)^2 * (1 + 2*t)
# At t1 = 0.25: f''(t1) = 2 * (0.5)^2 * 1.5 = 0.75.
# At t2 = 0.75: f''(t2) = 2 * (0.5)^2 * 2.5 = 1.25.
# Exact roof at rho = I/2 (target t = 0.5) is 0, attained by 1/2 delta_{0.25} + 1/2 delta_{0.75},
# with UNIQUE optimal classical witness W_* = 0 (slope a_* = 0)!
# Wait: for Toeplitz operator T_N(f) diagonal in |n>, n=0..N:
#   eigs[n] = E[ f(T) | T ~ Beta(n+1, N-n+1) ].
# Expanding near t = n/N:
#   E[T] = (n+1)/(N+2) = t + (1 - 2t)/(N+2)
#   Var[T] = t(1-t)/(N+3) + O(N^{-2})
# So eigs[n] = f(t) + (1-2t) f'(t)/(N+2) + 0.5 * t(1-t) f''(t) / (N+3) + O(N^{-2})!
# At the two minima t1=0.25, t2=0.75, f'(t_i) = 0, so the level-N Toeplitz energy at well i is:
#   E_i(N) = 0.5 * t_i(1-t_i) * f''(t_i) / N + O(N^{-2})!
# Wait: t1(1-t1) = t2(1-t2) = 3/16!
#   Well 1 (flatter): E_1(N) = (3/32) * 0.75 / N = 0.0703125 / N!
#   Well 2 (steeper): E_2(N) = (3/32) * 1.25 / N = 0.1171875 / N!
# Without the marginal constraint, the ground state of T_N(f) collapses 100% into well 1 (t1=0.25)!
# To hold the mean at target t = 0.5, the optimal level-N dual witness slope a_N (for a_N * t) MUST tilt
# so that E_1(N) - a_N t1 = E_2(N) - a_N t2 => a_N = (E_2(N) - E_1(N)) / (t2 - t1)!
# Predicted: N * a_N -> (0.1171875 - 0.0703125) / (0.75 - 0.25) = 0.046875 / 0.5 = 0.09375000!!
# LET'S CHECK THIS EXACT PREDICTION NUMERICALLY!!
def f_asym(t):
    return ((t - 0.25) ** 2) * ((t - 0.75) ** 2) * (1.0 + 2.0 * t)

x_gl, w_gl = np.polynomial.legendre.leggauss(120)
t_gl = 0.5 * (x_gl + 1.0)
wt_gl = 0.5 * w_gl
f_gl = f_asym(t_gl)

pred_W1 = ((3.0 / 32.0) * (1.25 - 0.75)) / 0.5
print(f"Predicted quantum-selection counterterm N * a_N -> {pred_W1:.8f}")
print(f"{'N':>5s} {'L_N^T':>14s} {'a_N (dual slope)':>18s} {'N * a_N':>12s} {'|N*a_N - pred|':>16s}")
for N in [16, 32, 64, 128, 256, 512]:
    eigs = np.zeros(N + 1)
    for n in range(N + 1):
        lc = lgamma(N + 2) - lgamma(n + 1) - lgamma(N - n + 1)
        ker = np.exp(lc + n * np.log(t_gl) + (N - n) * np.log(1.0 - t_gl))
        eigs[n] = float(np.sum(wt_gl * f_gl * ker))
    xs = np.arange(N + 1) / float(N)
    # Exact dual: max_a { a*0.5 + min_n (eigs[n] - a*xs[n]) }
    res = minimize_scalar(lambda a: -(0.5 * a + np.min(eigs - a * xs)), bounds=(-0.5, 0.5), method='bounded', options={'xatol': 1e-13})
    a_N = res.x
    L_N = -res.fun
    print(f"{N:5d} {L_N:14.8e} {a_N:18.10e} {N * a_N:12.8f} {abs(N * a_N - pred_W1):16.3e}")

# ==============================================================================
# PART (C): Modular E_F Witness Feasibility & BKM Hessian Check on Two Qubits
# ==============================================================================
print("\n=== Part (C): Modular E_F Witness & BKM Contact Hessian Check (s = 0.6) ===")
# On V = span{|00>, |11>}, rho_s = (I + s X)/2, s = 0.6, t_* = 0.1, b = F'(0.6)
s = 0.6
t_star = 0.5 * (1.0 - np.sqrt(1.0 - s * s))  # 0.1
F_s = -t_star * np.log2(t_star) - (1 - t_star) * np.log2(1 - t_star)
# F'(s) = h_2'(t_*) * dt_*/ds = log2((1-t_*)/t_*) * (s / (2 sqrt(1-s^2)))
b_star = np.log2((1 - t_star) / t_star) * (s / (2.0 * np.sqrt(1 - s * s)))
e_star = F_s - b_star * s
W_mat = np.array([[0.0, b_star], [b_star, 0.0]], dtype=complex)
# Modular inequality on V: W + e_star * I <= (-log2 tau) \otimes I_B compressed to V = diag(-log2 tau_00, -log2 tau_11)
# Check min eigenvalue of diag(-log2 p, -log2(1-p)) - (W + e_star * I) over p in (0, 1)
ps_check = np.linspace(1e-4, 1.0 - 1e-4, 5000)
min_eig_all = min(float(np.linalg.eigvalsh(np.diag([-np.log2(p), -np.log2(1 - p)]) - (W_mat + e_star * np.eye(2)))[0]) for p in ps_check)
eig_at_tstar = float(np.linalg.eigvalsh(np.diag([-np.log2(1 - t_star), -np.log2(t_star)]) - (W_mat + e_star * np.eye(2)))[0])
print(f"Modular witness check over 5000 states tau: min eig = {min_eig_all:.3e} (>= 0), at contact t_*=0.1: eig = {eig_at_tstar:.3e}")

# Verify BKM Hessian formula along tangent Y at Z = diag(sqrt(1-t_*), sqrt(t_*))
Z = np.diag([np.sqrt(1 - t_star), np.sqrt(t_star)]).astype(complex)
sigma = Z @ Z.conj().T
K_mod = np.diag([-np.log2(1 - t_star), -np.log2(t_star)])
# Tangent directions Y in V (diagonal matrices orthogonal to Z):
# Y_pop = diag(-sqrt(t_*), sqrt(1-t_*)) (real population change), Y_ph = diag(0, i/sqrt(t_*)) projected perp to Z:
# Wait: for Z_vec = (sqrt(1-t), sqrt(t)), tangent vectors perp to Z_vec are:
#   Y_1 = (-sqrt(t), sqrt(1-t))  [population],  Y_2 = i*(-sqrt(t), sqrt(1-t)) [phase]
for name, y_vec in [
    ("population (real)", np.array([-np.sqrt(t_star), np.sqrt(1 - t_star)], dtype=complex)),
    ("phase (imag)", 1j * np.array([-np.sqrt(t_star), np.sqrt(1 - t_star)], dtype=complex)),
]:
    Y = np.diag(y_vec)
    sig_dot = Y @ Z.conj().T + Z @ Y.conj().T
    # T_sigma(X) for diagonal sigma = diag(s0, s1): T_sigma(X)_{ij} = X_{ij} * (ln(s_i) - ln(s_j))/(s_i - s_j) (or 1/s_i if i=j)
    s_diag = np.real(np.diag(sigma))
    T_sig_dot = np.zeros((2, 2), dtype=complex)
    for i in range(2):
        for j in range(2):
            if i == j:
                T_sig_dot[i, j] = sig_dot[i, j] / s_diag[i]
            else:
                T_sig_dot[i, j] = sig_dot[i, j] * (np.log(s_diag[i]) - np.log(s_diag[j])) / (s_diag[i] - s_diag[j])
    D_op = K_mod - W_mat
    z_vec = np.diag(Z)
    bkm_hess = float(np.real(2.0 * (np.vdot(y_vec, D_op @ y_vec) - np.vdot(y_vec, y_vec) * np.vdot(z_vec, D_op @ z_vec))
                             - np.trace(sig_dot @ T_sig_dot) / np.log(2.0)))
    # Finite-difference 2nd derivative of g_W((Z + h Y)/||Z + h Y||)
    def gW_h(h):
        v = z_vec + h * y_vec
        v /= np.linalg.norm(v)
        p0, p1 = abs(v[0]) ** 2, abs(v[1]) ** 2
        ent = -p0 * np.log2(p0) - p1 * np.log2(p1)
        return float(ent - np.real(np.vdot(v, W_mat @ v)))
    hh = 1e-5
    fd_hess = (gW_h(hh) - 2.0 * gW_h(0.0) + gW_h(-hh)) / (hh * hh)
    print(f"  BKM Hessian ({name:18s}): formula = {bkm_hess:.10f}, FD = {fd_hess:.10f}, diff = {abs(bkm_hess - fd_hess):.2e}")
