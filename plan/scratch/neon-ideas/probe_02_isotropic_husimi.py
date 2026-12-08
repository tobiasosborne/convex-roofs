"""Probe 02: Universal Isotropic Congruence Reduction (eta_N = 0) vs Raw Husimi/Toeplitz
hierarchy as lambda_min(rho) -> 0, plus Wehrl concentration floor check (quadratic vs quartic).

Command: bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_02_isotropic_husimi.py
"""
import numpy as np
from scipy.optimize import minimize_scalar

def exact_beta_quad_points(N_deg):
    """Gauss-Legendre nodes/weights on [0, 1] for exact integration of polynomials or smooth f."""
    x, w = np.polynomial.legendre.leggauss(N_deg)
    return 0.5 * (x + 1.0), 0.5 * w

def toeplitz_qubit_axially_symmetric(f_of_t, N, n_quad=200):
    """For axially symmetric cost f(P) = f(t) where t = P_11 in [0, 1] (uniform on [0,1] under Haar!),
    T_N(f) is diagonal in occupation basis |n>, n=0..N with eigenvalue:
       (N+1) * int_0^1 f(t) * C(N, n) * t^n * (1-t)^(N-n) dt.
    Wait: check for f(t) = 1: (N+1) C(N,n) B(n+1, N-n+1) = (N+1) C(N,n) n!(N-n)!/(N+1)! = 1! Exact!
    """
    from math import lgamma
    t, w = exact_beta_quad_points(n_quad)
    ft = f_of_t(t)
    eigs = np.zeros(N + 1)
    for n in range(N + 1):
        # log( (N+1) C(N,n) t^n (1-t)^(N-n) )
        log_c = lgamma(N + 2) - lgamma(n + 1) - lgamma(N - n + 1)
        # avoid log(0)
        ker = np.exp(log_c + n * np.log(np.maximum(t, 1e-300)) + (N - n) * np.log(np.maximum(1.0 - t, 1e-300)))
        eigs[n] = float(np.sum(w * ft * ker))
    return eigs

def solve_diagonal_qubit_level(eigs, target_t):
    """Minimize sum_n p_n eigs[n] s.t. p_n >= 0, sum p_n = 1, sum (n/N) p_n = target_t.
    Exact 2-point lower convex envelope of (n/N, eigs[n]) evaluated at target_t!"""
    N = len(eigs) - 1
    xs = np.arange(N + 1) / float(N)
    # Dual: max_a { a * target_t + min_n (eigs[n] - a * xs[n]) }
    # Exact via convex hull of points (xs, eigs):
    pts = list(zip(xs, eigs))
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = pt
            if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(pt)
    # Interpolate hull at target_t
    for i in range(len(hull) - 1):
        if hull[i][0] - 1e-15 <= target_t <= hull[i + 1][0] + 1e-15:
            x1, y1 = hull[i]
            x2, y2 = hull[i + 1]
            if abs(x2 - x1) < 1e-15:
                return min(y1, y2)
            alpha = (target_t - x1) / (x2 - x1)
            return (1.0 - alpha) * y1 + alpha * y2
    raise ValueError(f"target_t={target_t} outside [0, 1]")

print("=== Part 1: Raw vs Isotropic-Reduced Toeplitz/Husimi Bounds as lambda_min -> 0 ===")
# Cost on qubit: f(t) = 4*t*(1-t) = Var_Z(P) (wait: on diagonal rho = diag(1-eps, eps), roof = 0!)
# Better non-trivial test with nonzero roof: f(t) = (t - 0.5)^2 ? Wait: that's convex in t, so roof = (eps - 0.5)^2!
# Even better: NON-CONVEX f(t) = h_2(t) (concave! roof = 0) or f(t) = 4*t*(1-t) + 0.5*(t - 0.25)^2?
# Take f(t) = 0.5 * (1 - 2*t)^4 + 4*t*(1-t) ? Let's check: take W-shaped or non-convex f(t):
# f(t) = (t - 0.2)**2 * (t - 0.8)**2  -> exact roof is 0 on [0.2, 0.8], and f(t) outside!
# At eps = 0.05 (outside [0.2, 0.8]): exact roof is f(0.05) = (-0.15)^2 * (-0.75)^2 = 0.01265625?
# Wait: check tangent line from t=0 to [0.2, 0.8]: at t=0, f(0) = 0.04*0.64 = 0.0256, f(0.2)=0, so chord from 0 to 0.2 is 0.0256*(1 - t/0.2)!
# Let's compute EXACT lower convex envelope of f(t) = (t - 0.2)**2 * (t - 0.8)**2 on [0, 1] on a fine grid!
def f_cost(t):
    return np.sin(np.pi * t) ** 2 + 0.6 * (t - 0.5) ** 2  # smooth, non-convex near center, nonzero roof!

# Compute exact roof at t=eps via 10001-point lower convex envelope
grid_t = np.linspace(0.0, 1.0, 10001)
grid_f = f_cost(grid_t)
# Compute exact osc(f) and Lipschitz constant in chord distance dist(t1, t2) = |sin(th1/2 - th2/2)|
# For axially symmetric f(t), d/d(theta) = sqrt(t(1-t)) * f'(t) * 2; chord dist ~ d(theta)/2, so |df/d_chord| <= 2 sqrt(t(1-t)) |f'(t)|
osc_f = float(np.max(grid_f) - np.min(grid_f))

for eps in [0.25, 0.10, 0.03, 0.01]:
    exact_roof = solve_diagonal_qubit_level(grid_f, eps)
    print(f"\n--- rho = diag({1-eps:.2f}, {eps:.2f}), lambda_min = {eps:.2f}, exact roof = {exact_roof:.8f} ---")
    print(f"{'N':>4s} {'Raw L_N^T':>11s} {'Raw upper':>11s} {'eta_N':>8s} {'Iso U_N=L_N^T':>14s} {'Iso err (U-R)':>14s} {'Raw U_N valid?':>15s}")
    for N in [4, 8, 16, 32, 64]:
        # Raw L_N^T at target_t = eps
        eigs_raw = toeplitz_qubit_axially_symmetric(f_cost, N)
        LT_raw = solve_diagonal_qubit_level(eigs_raw, eps)
        eta_N = (1.0 - 2.0 * eps) / (1.0 + N * eps)
        raw_upper = LT_raw + eta_N * osc_f
        gamma_valid = (N >= (1.0 / eps - 2.0))

        # Isotropic reduced: f_rho(w) = 2 * ((1-eps)(1-w) + eps*w) * f( eps*w / ((1-eps)(1-w) + eps*w) )
        # Check: at w = P_11 under tilde_mu with mean 1/2:
        # Tr(rho P_w) = (1-eps)*(1-w) + eps*w = q(w)
        # Phi_rho(w)_11 = eps*w / q(w)
        def f_iso(w, eps=eps):
            q = (1.0 - eps) * (1.0 - w) + eps * w
            t_map = (eps * w) / q
            return 2.0 * q * f_cost(t_map)

        eigs_iso = toeplitz_qubit_axially_symmetric(f_iso, N, n_quad=300)
        UN_iso = solve_diagonal_qubit_level(eigs_iso, 0.5)
        print(f"{N:4d} {LT_raw:11.6f} {raw_upper:11.6f} {eta_N:8.4f} {UN_iso:14.6f} {UN_iso - exact_roof:14.6e} {str(gamma_valid):>15s}")

print("\n=== Part 2: Wehrl Concentration Floor (Quadratic vs Quartic Contacts at rho = I/2) ===")
# Equatorial costs: f_2(t) = (2t-1)^2 (quadratic, a=2), f_4(t) = (2t-1)^4 (quartic, a=4)
# Exact roof = 0 for both at rho = I/2.
print(f"{'N':>5s} {'U_N(quad)':>14s} {'N*U_N(quad)':>12s} {'U_N(quart)':>14s} {'N^2*U_N(quart)':>14s}")
for N in [4, 8, 16, 32, 64, 128]:
    e2 = toeplitz_qubit_axially_symmetric(lambda t: (2 * t - 1) ** 2, N)
    e4 = toeplitz_qubit_axially_symmetric(lambda t: (2 * t - 1) ** 4, N)
    u2 = solve_diagonal_qubit_level(e2, 0.5)
    u4 = solve_diagonal_qubit_level(e4, 0.5)
    print(f"{N:5d} {u2:14.8e} {N * u2:12.6f} {u4:14.8e} {N * N * u4:14.6f}")
