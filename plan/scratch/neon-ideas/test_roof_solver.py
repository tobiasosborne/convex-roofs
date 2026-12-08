"""Verification & benchmark suite for IPDCG-Cert (roof_solver.py).

Tests against exact analytical convex roofs:
  1. Two-qubit Entanglement of Formation (Wootters 1998):
     (a) Rank-2 maximally correlated state rho_s = (I + s X)/2 at s = 0.6,
         WITH rigorous adaptive branch-and-bound lower certificate!
     (b) Two-qubit Werner states rho_W(p) = p |Psi^-><Psi^-| + (1-p) I/4 across p in [0.2, 0.9].
     (c) 8 random full-rank (rank-4) two-qubit states (entangled & separable).
  2. Quantum Fisher Information (Yu 2013): random states in ranks r = 2, 3, 4,
     including certified branch-and-bound on rank 2.
  3. Symmetry-known qutrit four-ray polynomial f(z) = |z1^2-z2^2|^2 + |z2^2-z3^2|^2 at rho = I/3
     (exact roof = 0; note session's co-roof stalled at upper bound 0.0025).
  4. Ratio family f(P) = <B> - <A>^2/<C> on a random qutrit (exact Lyapunov solution).
  5. Domain-of-validity refusal tests (non-Hermitian, negative eigenvalue, bad trace, non-square).

Command:
    bin/light -- .venv/bin/python plan/scratch/neon-ideas/test_roof_solver.py
"""
from __future__ import annotations

import math
import time
import numpy as np
from scipy.linalg import eigh, sqrtm, solve_continuous_lyapunov

from roof_solver import solve_convex_roof


# --- Exact analytical reference formulas ---

def h2(x: float) -> float:
    x = min(max(float(x), 0.0), 1.0)
    if x <= 1e-15 or x >= 1.0 - 1e-15:
        return 0.0
    return -(x * math.log2(x) + (1.0 - x) * math.log2(1.0 - x))


def pure_2qubit_eof(z: np.ndarray) -> float:
    """Entropy of entanglement S(Tr_B |z><z|) in bits for a 2-qubit unit vector z in C^4."""
    Z = z.reshape(2, 2)
    C = 2.0 * abs(Z[0, 0] * Z[1, 1] - Z[0, 1] * Z[1, 0])
    C = min(C, 1.0)
    t = 0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - C * C)))
    return h2(t)


def wootters_exact_eof(rho: np.ndarray) -> tuple[float, float]:
    """Wootters (1998) Eqs. (9)-(10): exact concurrence C(rho) and E_F(rho) for any 2-qubit state."""
    sy = np.array([[0.0, -1j], [1j, 0.0]], dtype=np.complex128)
    sysy = np.kron(sy, sy)
    rho_tilde = sysy @ rho.conj() @ sysy
    ev, U = eigh(0.5 * (rho + rho.conj().T))
    srho = (U * np.sqrt(np.maximum(0.0, ev))) @ U.conj().T
    R2 = srho @ rho_tilde @ srho
    R2 = 0.5 * (R2 + R2.conj().T)
    eigs = np.sort(np.sqrt(np.maximum(0.0, np.real(np.linalg.eigvalsh(R2)))))[::-1]
    C = max(0.0, float(eigs[0] - eigs[1] - eigs[2] - eigs[3]))
    t = 0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - C * C)))
    return C, h2(t)


def exact_qfi_quarter(rho: np.ndarray, A: np.ndarray) -> float:
    evals, evecs = eigh(0.5 * (rho + rho.conj().T))
    A_e = evecs.conj().T @ A @ evecs
    val = 0.0
    for i in range(len(evals)):
        for j in range(len(evals)):
            if evals[i] + evals[j] > 1e-15:
                val += 0.5 * ((evals[i] - evals[j]) ** 2 / (evals[i] + evals[j])) * abs(A_e[i, j]) ** 2
    return float(val)


def exact_ratio_roof(rho: np.ndarray, A: np.ndarray, B: np.ndarray, C: np.ndarray) -> float:
    """Exact roof of f(P) = <B> - <A>^2/<C> for C > 0 via DX + XD = 2E."""
    srho = sqrtm(rho)
    D = srho @ C @ srho
    E = srho @ A @ srho
    D = 0.5 * (D + D.conj().T)
    E = 0.5 * (E + E.conj().T)
    X = solve_continuous_lyapunov(D, 2.0 * E)
    return float(np.real(np.trace(rho @ B) - np.trace(D @ X @ X)))


def audenaert_modulus_qubit(h: float) -> float:
    """Exact chord-distance modulus for 2-qubit S(Tr_B P):
    T(Tr_B P, Tr_B Q) <= dist(P, Q) = h => |S(P_A) - S(Q_A)| <= h_2(min(h, 1/2))."""
    return h2(min(max(h, 0.0), 0.5))


def run_all_tests() -> None:
    t0_all = time.perf_counter()

    # ==========================================================================
    # TEST 1a: Rank-2 two-qubit Bell mixture with ADAPTIVE CERTIFIED LOWER BOUND
    # ==========================================================================
    print("=== Test 1a: Two-qubit rho_s = 0.8 |Phi+><Phi+| + 0.2 |Phi-><Phi-| (s=0.6) + Certified BnB ===")
    phi_p = np.array([1, 0, 0, 1], dtype=complex) / math.sqrt(2.0)
    phi_m = np.array([1, 0, 0, -1], dtype=complex) / math.sqrt(2.0)
    rho_bell = 0.8 * np.outer(phi_p, phi_p.conj()) + 0.2 * np.outer(phi_m, phi_m.conj())
    _, ef_exact = wootters_exact_eof(rho_bell)
    t0 = time.perf_counter()
    res_bell = solve_convex_roof(
        rho_bell,
        pure_2qubit_eof,
        use_isotropic=True,
        tol=1e-10,
        seed=1,
        modulus_f=audenaert_modulus_qubit,
        cert_tol=5e-4,
        cert_max_nodes=20_000,
    )
    dt = time.perf_counter() - t0
    print(f"  Exact E_F         = {ef_exact:.12f}")
    print(f"  Upper bound U     = {res_bell.upper_bound:.12f} (err {res_bell.upper_bound - ef_exact:+.2e})")
    print(f"  Num dual L_num    = {res_bell.dual_lower_num:.12f} (err {res_bell.dual_lower_num - ef_exact:+.2e})")
    print(f"  Certified L_cert  = {res_bell.certified_lower:.12f} (width {res_bell.upper_bound - res_bell.certified_lower:.3e}, {res_bell.cert_nodes} BnB nodes)")
    print(f"  Barycentre err    = {res_bell.barycentre_error:.2e}, atoms = {len(res_bell.weights)}, time = {dt:.3f}s")
    assert res_bell.certified_lower <= ef_exact + 1e-12
    assert res_bell.upper_bound >= ef_exact - 1e-10
    assert abs(res_bell.upper_bound - ef_exact) < 1e-9
    assert res_bell.barycentre_error < 1e-10

    # ==========================================================================
    # TEST 1b: Two-qubit Werner states (rank 4) across separability threshold
    # ==========================================================================
    print("\n=== Test 1b: Two-qubit Werner States rho_W(p) (rank 4) vs Wootters ===")
    psi_m = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2.0)
    P_sing = np.outer(psi_m, psi_m.conj())
    print(f"  {'p':>5s} {'Exact E_F':>12s} {'Upper U':>12s} {'Dual L_num':>12s} {'|U - Exact|':>12s} {'BaryErr':>10s} {'Time(s)':>8s}")
    for p in [0.2, 1.0 / 3.0, 0.5, 0.7, 0.9]:
        rho_W = p * P_sing + (1.0 - p) * np.eye(4, dtype=complex) / 4.0
        _, ef_ex = wootters_exact_eof(rho_W)
        t0 = time.perf_counter()
        res = solve_convex_roof(rho_W, pure_2qubit_eof, use_isotropic=True, tol=1e-6, max_iter=15, seed=10)
        dt = time.perf_counter() - t0
        print(f"  {p:5.3f} {ef_ex:12.8f} {res.upper_bound:12.8f} {res.dual_lower_num:12.8f} "
              f"{abs(res.upper_bound - ef_ex):12.3e} {res.barycentre_error:10.2e} {dt:8.3f}")
        assert abs(res.upper_bound - ef_ex) < 1e-5
        assert res.barycentre_error < 1e-9

    # ==========================================================================
    # TEST 1c: 8 Random Full-Rank (rank 4) Two-Qubit States vs Wootters
    # ==========================================================================
    print("\n=== Test 1c: 8 Random Full-Rank Two-Qubit States vs Wootters ===")
    rng = np.random.default_rng(777)
    max_eof_err = 0.0
    n_entangled = 0
    for k in range(8):
        # Mix a random entangled pure state with random full-rank noise so we hit both C>0 and C=0
        if k < 5:
            z_ent = rng.standard_normal(4) + 1j * rng.standard_normal(4)
            z_ent /= np.linalg.norm(z_ent)
            G = rng.standard_normal((4, 4)) + 1j * rng.standard_normal((4, 4))
            noise = G @ G.conj().T; noise /= np.trace(noise)
            alpha = 0.65 + 0.06 * k
            rho_r = alpha * np.outer(z_ent, z_ent.conj()) + (1.0 - alpha) * noise
        else:
            G = rng.standard_normal((4, 4)) + 1j * rng.standard_normal((4, 4))
            rho_r = G @ G.conj().T; rho_r /= np.trace(rho_r)
        C_ex, ef_ex = wootters_exact_eof(rho_r)
        if C_ex > 1e-6:
            n_entangled += 1
        res = solve_convex_roof(rho_r, pure_2qubit_eof, use_isotropic=True, tol=1e-5, max_iter=10, seed=100 + k)
        err = abs(res.upper_bound - ef_ex)
        max_eof_err = max(max_eof_err, err)
        print(f"  trial {k}: C={C_ex:.4f}, Exact={ef_ex:.8f}, U={res.upper_bound:.8f}, L_num={res.dual_lower_num:.8f}, err={err:.2e}")
        assert err < 2e-4
        assert res.barycentre_error < 1e-9
    print(f"  Summary: {n_entangled}/8 entangled, max |U - Wootters| = {max_eof_err:.3e}")

    # ==========================================================================
    # TEST 2: QFI / Variance Roof in ranks r = 2, 3, 4 (with BnB cert at r=2)
    # ==========================================================================
    print("\n=== Test 2: Quantum Fisher Information (Var_A roof) in ranks r = 2, 3, 4 ===")
    for r in [2, 3, 4]:
        G = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
        rho_q = G @ G.conj().T; rho_q /= np.trace(rho_q)
        B = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
        A = 0.5 * (B + B.conj().T)
        A2 = A @ A
        fq4 = exact_qfi_quarter(rho_q, A)
        def f_var(z, A=A, A2=A2):
            return float(np.real(np.vdot(z, A2 @ z)) - float(np.real(np.vdot(z, A @ z))) ** 2)
        # Lipschitz constant of Var_P(A) in chord distance: |Var_P(A) - Var_Q(A)| <= (||A^2|| + 2||A||^2) * 2 * h
        nA = float(np.linalg.norm(A, ord=2))
        lip_var = 6.0 * nA * nA
        mod_var = (lambda h, L=lip_var: L * h) if r == 2 else None
        res = solve_convex_roof(
            rho_q, f_var, use_isotropic=True, tol=1e-9, max_iter=35, seed=200 + r,
            modulus_f=mod_var, cert_tol=1e-3, cert_max_nodes=25_000,
        )
        cert_str = f", L_cert={res.certified_lower:.8f} ({res.cert_nodes} nodes)" if res.certified_lower is not None else ""
        print(f"  r={r}: Exact={fq4:.10f}, U={res.upper_bound:.10f}, L_num={res.dual_lower_num:.10f}, "
              f"err={abs(res.upper_bound - fq4):.2e}{cert_str}")
        assert abs(res.upper_bound - fq4) < 1e-6
        if res.certified_lower is not None:
            assert res.certified_lower <= fq4 + 1e-10

    # ==========================================================================
    # TEST 3: Qutrit Four-Ray Symmetry Polynomial (exact roof = 0)
    # ==========================================================================
    print("\n=== Test 3: Qutrit Four-Ray Polynomial f(z) = |z1^2-z2^2|^2 + |z2^2-z3^2|^2 at I/3 ===")
    def f_four_ray(z: np.ndarray) -> float:
        return float(abs(z[0] ** 2 - z[1] ** 2) ** 2 + abs(z[1] ** 2 - z[2] ** 2) ** 2)
    rho_I3 = np.eye(3, dtype=complex) / 3.0
    t0 = time.perf_counter()
    res_4 = solve_convex_roof(rho_I3, f_four_ray, use_isotropic=True, tol=1e-12, max_iter=30, seed=42)
    dt = time.perf_counter() - t0
    print(f"  Exact = 0.0, U = {res_4.upper_bound:.3e}, L_num = {res_4.dual_lower_num:.3e}, "
          f"atoms = {len(res_4.weights)}, bary_err = {res_4.barycentre_error:.2e}, time = {dt:.3f}s")
    assert res_4.upper_bound < 1e-10
    assert res_4.barycentre_error < 1e-12

    # ==========================================================================
    # TEST 4: Ratio Family f(P) = <B> - <A>^2/<C> on Random Qutrit
    # ==========================================================================
    print("\n=== Test 4: Ratio Family f(P) = <B> - <A>^2/<C> on Random Qutrit ===")
    G = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
    rho_3 = G @ G.conj().T; rho_3 /= np.trace(rho_3)
    A3 = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3)); A3 = 0.5 * (A3 + A3.conj().T)
    B3 = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3)); B3 = 0.5 * (B3 + B3.conj().T)
    GC = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3)); C3 = GC @ GC.conj().T + 0.5 * np.eye(3)
    ex_ratio = exact_ratio_roof(rho_3, A3, B3, C3)
    def f_ratio(z):
        eB = float(np.real(np.vdot(z, B3 @ z)))
        eA = float(np.real(np.vdot(z, A3 @ z)))
        eC = float(np.real(np.vdot(z, C3 @ z)))
        return eB - (eA * eA) / eC
    res_rat = solve_convex_roof(rho_3, f_ratio, use_isotropic=True, tol=1e-9, max_iter=35, seed=99)
    print(f"  Exact = {ex_ratio:.10f}, U = {res_rat.upper_bound:.10f}, L_num = {res_rat.dual_lower_num:.10f}, "
          f"err = {abs(res_rat.upper_bound - ex_ratio):.2e}")
    assert abs(res_rat.upper_bound - ex_ratio) < 1e-7

    # ==========================================================================
    # TEST 5: Domain-of-Validity Refusals
    # ==========================================================================
    print("\n=== Test 5: Domain-of-Validity Refusal Checks ===")
    bad_inputs = [
        ("non-Hermitian", np.array([[0.5, 1.0], [0.0, 0.5]])),
        ("negative eig", np.array([[1.2, 0.0], [0.0, -0.2]])),
        ("wrong trace", np.array([[0.6, 0.0], [0.0, 0.6]])),
        ("non-square", np.zeros((2, 3))),
    ]
    for name, bad_rho in bad_inputs:
        raised = False
        try:
            solve_convex_roof(bad_rho, lambda z: 0.0)
        except ValueError as exc:
            raised = True
            print(f"  Refused {name:14s}: ValueError({exc})")
        assert raised, f"Failed to refuse {name}"

    print(f"\nALL TESTS PASSED in {time.perf_counter() - t0_all:.2f}s!")


if __name__ == "__main__":
    run_all_tests()
