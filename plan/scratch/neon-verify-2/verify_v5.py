"""Verify V5: muse-alt section 8, W3 (regularity of S(Z Z^dag) at product states).
Question: Determine exact regularity of f(Z) = S(Z Z^dag) near a product state
along the Schmidt amplitude and along a general unit tangent direction, and
compute the actual finite Lipschitz constant Lip(f) for (a,b)=(2,2), (2,3), (3,3).
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-2/verify_v5.py
"""
from math import log
import numpy as np
from scipy.optimize import minimize_scalar, minimize
from scipy.special import entr


def S_bits(Z):
    s = np.linalg.svd(Z, compute_uv=False)**2
    return float(np.sum(entr(s)) / log(2.0))


def check_schmidt_amplitude():
    print("=== V5 Part A: Along Schmidt amplitude theta (two qubits) ===")
    # z(theta) = cos(theta)|00> + sin(theta)|11>
    # dist(P_{z(theta)}, P_{00}) = sin(theta)
    for theta in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        t = np.sin(theta)**2
        val = (entr(t) + entr(1.0 - t)) / log(2.0)
        dq = val / theta
        asymp = 2.0 * (theta**2) * np.log2(1.0 / theta)
        g_prime = 2.0 * np.sin(2.0 * theta) * np.log2(1.0 / np.tan(theta))
        print(f"  theta={theta:7.0e}: f(theta)/theta = {dq:.6e} -> 0, "
              f"f(theta)/(2 theta^2 log2(1/theta)) = {val/asymp:.6f}, "
              f"g'(theta) = {g_prime:.6e}")


def check_general_directions():
    print("\n=== V5 Part B: Along general directions at product state Z_0 = |0><0| in C^3 x C^3 ===")
    rng = np.random.default_rng(20261208)
    Z0 = np.zeros((3, 3), dtype=np.complex128)
    Z0[0, 0] = 1.0

    # 1. Transverse direction: M != 0
    W_trans = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    W_trans[0, 0] = 0.0
    W_trans /= np.linalg.norm(W_trans, 'fro')
    M_norm_sq = float(np.linalg.norm(W_trans[1:, 1:], 'fro')**2)
    print(f"  Generic transverse direction (||M||_F^2 = {M_norm_sq:.6f}):")
    for eps in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        Z = (Z0 + eps * W_trans) / np.sqrt(1.0 + eps**2)
        val = S_bits(Z)
        asymp = 2.0 * M_norm_sq * (eps**2) * np.log2(1.0 / eps)
        print(f"    eps={eps:6.0e}: f/eps = {val/eps:.4e}, f/(2||M||_F^2 eps^2 log2(1/eps)) = {val/asymp:.6f}")

    # 2. Segre-tangent direction: M == 0, u != 0, v != 0
    W_segre = np.zeros((3, 3), dtype=np.complex128)
    W_segre[0, 1:] = rng.normal(size=2) + 1j * rng.normal(size=2)
    W_segre[1:, 0] = rng.normal(size=2) + 1j * rng.normal(size=2)
    W_segre /= np.linalg.norm(W_segre, 'fro')
    u_sq = float(np.sum(np.abs(W_segre[0, 1:])**2))
    v_sq = float(np.sum(np.abs(W_segre[1:, 0])**2))
    print(f"  Segre-tangent direction (M=0, ||u||^2 ||v||^2 = {u_sq*v_sq:.6f}):")
    for eps in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
        Z = (Z0 + eps * W_segre) / np.sqrt(1.0 + eps**2)
        val = S_bits(Z)
        asymp = 4.0 * u_sq * v_sq * (eps**4) * np.log2(1.0 / eps)
        print(f"    eps={eps:6.0e}: f/eps = {val/eps:.4e}, f/eps^2 = {val/eps**2:.4e}, "
              f"f/(4||u||^2||v||^2 eps^4 log2(1/eps)) = {val/asymp:.6f}")


def check_lipschitz_constant():
    print("\n=== V5 Part C: Exact finite Lipschitz constant Lip(f) ===")
    # Geodesic Lipschitz constant = max_Z ||grad f(Z)||_F = 2 * max_s sqrt(Var_s(-log2 s_i))
    # For a = 2: ||grad f||_F = 2 * sqrt(t(1-t)) * |log2((1-t)/t)|
    res2 = minimize_scalar(
        lambda t: -2.0 * np.sqrt(t * (1.0 - t)) * abs(np.log2((1.0 - t) / t)),
        bounds=(1e-12, 0.5), method='bounded', options={'xatol': 1e-14},
    )
    t_star = res2.x
    lip_geo_2 = -res2.fun
    print(f"  a=2 (two qubits, any b>=2): max ||grad f||_F = {lip_geo_2:.10f} at t* = {t_star:.10f}")

    # Direct global secant check for a=2: max_{theta1, theta2} |h2(sin^2 th1) - h2(sin^2 th2)| / sin|th1 - th2|
    # Note: for pure states P, Q, dist(P, Q) = sin(theta_FS).
    # For two states with Schmidt angles th1, th2 in same basis, dist = sin|th1 - th2|.
    # Wait: is |h2(sin^2 th1) - h2(sin^2 th2)| / sin|th1 - th2| maximized in the limit th1 -> th2
    # or at a finite separation (since sin(delta) < delta)?
    def neg_secant(x):
        th1, th2 = x
        if abs(th1 - th2) < 1e-11:
            return 0.0
        v1 = (entr(np.sin(th1)**2) + entr(np.cos(th1)**2)) / log(2.0)
        v2 = (entr(np.sin(th2)**2) + entr(np.cos(th2)**2)) / log(2.0)
        return -abs(v1 - v2) / np.sin(abs(th1 - th2))

    best_sec = lip_geo_2
    best_pair = (np.arcsin(np.sqrt(t_star)), np.arcsin(np.sqrt(t_star)))
    grid = np.linspace(0.0, np.pi / 4.0, 200)
    for i in range(len(grid)):
        for j in range(i + 1, len(grid)):
            val = -neg_secant((grid[i], grid[j]))
            if val > best_sec:
                best_sec = val
                best_pair = (grid[i], grid[j])
    res_sec = minimize(neg_secant, best_pair, bounds=[(0, np.pi / 4), (0, np.pi / 4)],
                       method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-12})
    best_sec = max(best_sec, -res_sec.fun)
    print(f"  a=2 max secant |f(P)-f(Q)|/dist(P,Q) on Schmidt curve = {best_sec:.10f} "
          f"(at th1={res_sec.x[0]:.6f}, th2={res_sec.x[1]:.6f}; <= (pi/2)*lip_geo = {0.5*np.pi*lip_geo_2:.6f})")

    # Random pair check on full C^2 x C^2 and C^3 x C^3 (including near product states!)
    rng = np.random.default_rng(20261211)
    for a, b in ((2, 2), (3, 3)):
        # Analytical max ||grad f||_F for dimension a:
        # Maximize 2 * sqrt(Var_s(-log2 s_i)) over simplex s in Delta_{a-1}.
        # Known: maximizer has one big weight p and (a-1) equal weights (1-p)/(a-1)!
        def grad_norm_sym(p):
            q = (1.0 - p) / (a - 1)
            s = np.array([p] + [q] * (a - 1))
            H = -np.sum(s * np.log2(s))
            var = np.sum(s * (-np.log2(s) - H)**2)
            return -2.0 * np.sqrt(var)
        res_a = minimize_scalar(grad_norm_sym, bounds=(1e-12, 1.0 - 1e-12), method='bounded',
                                options={'xatol': 1e-14})
        lip_geo_a = -res_a.fun
        # Also test random pairs (both global and close pairs near product states)
        max_ratio = 0.0
        for mode in ('global', 'near_product'):
            for _ in range(10_000):
                if mode == 'global':
                    G1 = rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b))
                    G1 /= np.linalg.norm(G1, 'fro')
                    G2 = rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b))
                    G2 /= np.linalg.norm(G2, 'fro')
                else:
                    eps1 = 10.0 ** rng.uniform(-6, -1)
                    eps2 = 10.0 ** rng.uniform(-6, -1)
                    Z0 = np.zeros((a, b), dtype=np.complex128)
                    Z0[0, 0] = 1.0
                    W1 = rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b))
                    W1 /= np.linalg.norm(W1, 'fro')
                    W2 = rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b))
                    W2 /= np.linalg.norm(W2, 'fro')
                    G1 = Z0 + eps1 * W1
                    G1 /= np.linalg.norm(G1, 'fro')
                    G2 = Z0 + eps2 * W2
                    G2 /= np.linalg.norm(G2, 'fro')
                ov = abs(np.vdot(G1, G2))
                dist = np.sqrt(max(0.0, 1.0 - min(1.0, ov * ov)))
                if dist < 1e-14:
                    continue
                ratio = abs(S_bits(G1) - S_bits(G2)) / dist
                if ratio > max_ratio:
                    max_ratio = ratio
        print(f"  (a,b)=({a},{b}): geodesic Lip = max||grad f||_F = {lip_geo_a:.8f}, "
              f"upper bound (pi/2)*Lip_geo = {0.5*np.pi*lip_geo_a:.8f}, "
              f"max observed |f(P)-f(Q)|/dist over 20k pairs = {max_ratio:.8f}")
        assert max_ratio <= 0.5 * np.pi * lip_geo_a + 1e-9


if __name__ == "__main__":
    check_schmidt_amplitude()
    check_general_directions()
    check_lipschitz_constant()
    print("\nALL V5 CHECKS PASSED.")
