"""Verify V6: astra-measures Statement 7.
Question: Check max_{sigma on V} w(sigma) = 2 min_W ||f - y_W||_inf and
2 lambda_min a <= w(rho) <= 2a on qubit examples (symmetric, odd, asymmetric
non-I/2 maximizer, and general non-axisymmetric).
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-2/verify_v6.py
"""
import numpy as np
from scipy.optimize import linprog


def solve_qubit_chebyshev_and_width(f_func, name, n_pts=4000, seed=20261208):
    """Compute a = min_W ||f - y_W||_inf and max_sigma w(sigma) on a Fibonacci sphere
    of pure qubit states (Bloch vectors n on S^2) via LP, plus check exact analytical values.
    """
    # Golden-spiral (Fibonacci) grid on S^2 + exact poles & equator points
    idx = np.arange(n_pts, dtype=float) + 0.5
    z_fib = 1.0 - 2.0 * idx / n_pts
    r_fib = np.sqrt(np.maximum(0.0, 1.0 - z_fib**2))
    phi = np.pi * (1.0 + np.sqrt(5.0)) * idx
    pts = np.column_stack([r_fib * np.cos(phi), r_fib * np.sin(phi), z_fib])
    # Add exact poles and key latitude circles (z = -1, -0.5, 0, 0.25, 0.5, 1)
    extra = [[0, 0, 1], [0, 0, -1]]
    for z0 in (-0.5, 0.0, 0.25, 0.5):
        r0 = np.sqrt(1.0 - z0**2)
        for ang in np.linspace(0, 2 * np.pi, 16, endpoint=False):
            extra.append([r0 * np.cos(ang), r0 * np.sin(ang), z0])
    pts = np.vstack([pts, np.array(extra)])
    M = len(pts)
    f_vals = f_func(pts)

    # LP 1: Dual (Chebyshev): min t s.t. |f_i - (w0 + w . n_i)| <= t
    # Variables: [t, w0, wx, wy, wz]
    c = np.array([1.0, 0.0, 0.0, 0.0, 0.0])
    A_ub = np.vstack([
        np.column_stack([-np.ones(M), -np.ones(M), -pts]),
        np.column_stack([-np.ones(M), np.ones(M), pts]),
    ])
    b_ub = np.concatenate([-f_vals, f_vals])
    bounds = [(0, None), (None, None), (None, None), (None, None), (None, None)]
    lp_opts = {'primal_feasibility_tolerance': 1e-10, 'dual_feasibility_tolerance': 1e-10}
    res_cheb = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs', options=lp_opts)
    assert res_cheb.success
    a_val = float(res_cheb.fun)
    w_opt = res_cheb.x[1:]  # [w0, wx, wy, wz]

    # LP 2: Primal max_{sigma} w(sigma) = max_{mu1, mu2} (int f dmu1 - int f dmu2)
    # s.t. mu1 >= 0, mu2 >= 0, sum mu1 = 1, sum mu2 = 1, sum (mu1 - mu2) n_i = 0.
    # Variables: [mu1 (M), mu2 (M)]
    c_primal = np.concatenate([-f_vals, f_vals])  # minimize -(f.mu1 - f.mu2)
    A_eq = np.zeros((5, 2 * M))
    A_eq[0, :M] = 1.0
    A_eq[1, M:] = 1.0
    A_eq[2:5, :M] = pts.T
    A_eq[2:5, M:] = -pts.T
    b_eq = np.array([1.0, 1.0, 0.0, 0.0, 0.0])
    res_primal = linprog(c_primal, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method='highs', options=lp_opts)
    assert res_primal.success
    max_w = float(-res_primal.fun)
    mu1 = res_primal.x[:M]
    mu2 = res_primal.x[M:]
    r_star = mu1 @ pts
    r_star2 = mu2 @ pts
    assert np.linalg.norm(r_star - r_star2) < 1e-10

    # Check 2 * lambda_min * a <= w(rho) <= 2a across random Bloch vectors r in unit ball
    rng = np.random.default_rng(seed)
    min_lower_margin = np.inf
    max_upper_margin = -np.inf
    for r_vec in [np.array([0.0, 0.0, 0.0]), r_star] + [
        rng.uniform(0.05, 0.95) * (v / np.linalg.norm(v))
        for v in rng.normal(size=(8, 3))
    ]:
        lmin = 0.5 * (1.0 - np.linalg.norm(r_vec))
        # Solve R_f(rho) and -R_{-f}(rho) via LP on grid
        A_r = np.vstack([np.ones(M), pts.T])
        b_r = np.concatenate([[1.0], r_vec])
        res_min = linprog(f_vals, A_eq=A_r, b_eq=b_r, bounds=(0, None), method='highs', options=lp_opts)
        res_max = linprog(-f_vals, A_eq=A_r, b_eq=b_r, bounds=(0, None), method='highs', options=lp_opts)
        assert res_min.success and res_max.success
        w_rho = float(-res_max.fun - res_min.fun)
        min_lower_margin = min(min_lower_margin, w_rho - 2.0 * lmin * a_val)
        max_upper_margin = max(max_upper_margin, w_rho - 2.0 * a_val)

    print(f"Case: {name}")
    print(f"  a = min_W ||f - y_W||_inf = {a_val:.10f}, 2a = {2*a_val:.10f}")
    print(f"  max_sigma w(sigma)        = {max_w:.10f}, |max_w - 2a| = {abs(max_w - 2*a_val):.2e}")
    print(f"  Optimal W = (w0={w_opt[0]:.6f}, w={np.round(w_opt[1:], 6)}), attaining Bloch vec r* = {np.round(r_star, 6)}")
    print(f"  Bounds check over 10 states: min(w - 2*lmin*a) = {min_lower_margin:+.2e}, "
          f"max(w - 2a) = {max_upper_margin:+.2e}")
    assert abs(max_w - 2.0 * a_val) < 1e-10
    assert min_lower_margin >= -1e-10
    assert max_upper_margin <= 1e-10
    return a_val, max_w, r_star


if __name__ == "__main__":
    print("=== V6: Numerical verification of astra-measures Statement 7 ===\n")
    a1, w1, _ = solve_qubit_chebyshev_and_width(lambda n: n[:, 2]**2, "f(n) = n_z^2 (exact a=1/2)")
    assert abs(a1 - 0.5) < 1e-6

    a2, w2, _ = solve_qubit_chebyshev_and_width(lambda n: n[:, 2]**3, "f(n) = n_z^3 (exact a=1/4)")
    assert abs(a2 - 0.25) < 1e-5

    a3, w3, r3 = solve_qubit_chebyshev_and_width(
        lambda n: np.maximum(0.0, n[:, 2])**2,
        "f(n) = max(0, n_z)^2 (exact a=9/32=0.28125, unique r*=(0,0,0.25))",
    )
    assert abs(a3 - 9.0 / 32.0) < 1e-5
    assert np.linalg.norm(r3 - np.array([0.0, 0.0, 0.25])) < 1e-4

    solve_qubit_chebyshev_and_width(
        lambda n: n[:, 0]**2 + 0.7 * n[:, 1] * n[:, 2] + 0.5 * n[:, 2]**3,
        "f(n) = n_x^2 + 0.7 n_y n_z + 0.5 n_z^3 (non-axisymmetric)",
    )
    print("\nALL V6 CHECKS PASSED.")
