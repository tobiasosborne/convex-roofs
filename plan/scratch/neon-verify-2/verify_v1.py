"""Verify V1: astra-analysis Statements 11 and 12.
Question: Check Z_1(K) for r=2,3, the condensate mixture representation
omega_N(B) = Gamma_N[mu_{N,B}] with exponent -(N+r), its normalisation,
Scrooge equivalence at N=1, B=rho, and the trace-norm bound under B=e^{K/N}.
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-2/verify_v1.py
"""
from math import comb, factorial
import numpy as np
from scipy.integrate import quad, dblquad


def z1_formula(k):
    """Statement 11 formula for distinct eigenvalues k."""
    k = np.asarray(k, dtype=float)
    r = len(k)
    total = 0.0
    for i in range(r):
        denom = np.prod([k[i] - k[j] for j in range(r) if j != i])
        total += np.exp(k[i]) / denom
    return factorial(r - 1) * total


def z1_quad_r2(k):
    k1, k2 = k
    val, err = quad(lambda t: np.exp(k1 * t + k2 * (1 - t)), 0.0, 1.0,
                    epsabs=1e-13, epsrel=1e-13)
    return val, err


def z1_quad_r3(k):
    k1, k2, k3 = k
    val, err = dblquad(
        lambda t2, t1: 2.0 * np.exp(k1 * t1 + k2 * t2 + k3 * (1 - t1 - t2)),
        0.0, 1.0,
        lambda t1: 0.0, lambda t1: 1.0 - t1,
        epsabs=1e-12, epsrel=1e-12,
    )
    return val, err


def check_statement_11():
    print("=== V1 Part A: Statement 11 (Z_1(K)) ===")
    rng = np.random.default_rng(20261208)
    max_quad_err = 0.0
    for k in ([1.3, -0.7], [0.5, 0.501], [2.4, -1.1]):
        fval = z1_formula(k)
        qval, _ = z1_quad_r2(k)
        err = abs(fval - qval)
        max_quad_err = max(max_quad_err, err)
        print(f"  r=2, k={k}: formula={fval:.14f}, quad={qval:.14f}, diff={err:.2e}")

    for k in ([1.2, -0.3, -0.9], [2.0, 0.5, -1.5], [0.1, 0.4, 0.9]):
        fval = z1_formula(k)
        qval, _ = z1_quad_r3(k)
        err = abs(fval - qval)
        max_quad_err = max(max_quad_err, err)
        print(f"  r=3, k={k}: formula={fval:.14f}, quad={qval:.14f}, diff={err:.2e}")

    # Monte Carlo check for r=3 with non-diagonal Hermitian K
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    K = 0.5 * (A + A.conj().T)
    evals = np.linalg.eigvalsh(K)
    fval = z1_formula(evals)
    M = 200_000
    g = rng.normal(size=(M, 3)) + 1j * rng.normal(size=(M, 3))
    z = g / np.linalg.norm(g, axis=1, keepdims=True)
    yK = np.real(np.einsum('ij,jk,ik->i', z.conj(), K, z))
    samples = np.exp(yK)
    mc_mean = np.mean(samples)
    mc_se = np.std(samples, ddof=1) / np.sqrt(M)
    print(f"  r=3 MC (M={M}, seed=20261208): formula={fval:.8f}, MC={mc_mean:.8f} +/- {mc_se:.8f}, "
          f"z-score={abs(fval - mc_mean)/mc_se:.2f}")
    assert max_quad_err < 1e-11
    assert abs(fval - mc_mean) < 4 * mc_se
    return max_quad_err


def occupation_tuples(N, r):
    if r == 1:
        yield (N,)
        return
    for n0 in range(N + 1):
        for rest in occupation_tuples(N - n0, r - 1):
            yield (n0,) + rest


def check_statement_12_exact():
    print("\n=== V1 Part B: Statement 12 (omega_N(B) = Gamma_N[mu_{N,B}] & normalisation) ===")
    max_norm_err = 0.0
    max_state_err = 0.0

    # r = 2
    b2 = np.array([0.7, 0.3])
    for N in (1, 2, 3, 4):
        D_N = comb(N + 1, 1)
        # Exact omega_N(B) eigenvalues in occupation basis (n, N-n)
        occ = list(occupation_tuples(N, 2))
        tr_B_sym = sum(b2[0]**n0 * b2[1]**n1 for n0, n1 in occ)
        omega_diag = np.array([b2[0]**n0 * b2[1]**n1 / tr_B_sym for n0, n1 in occ])

        # Exact normalisation integral: int (y_{B^{-1}})^{-(N+r)} dnu
        Z_int, _ = quad(lambda t: (t / b2[0] + (1 - t) / b2[1])**(-(N + 2)),
                        0.0, 1.0, epsabs=1e-13, epsrel=1e-13)
        Z_pred = np.prod(b2) * tr_B_sym / D_N
        norm_err = abs(Z_int - Z_pred)
        max_norm_err = max(max_norm_err, norm_err)

        # Diagonal entries of Gamma_N[mu_{N,B}]
        gamma_diag = []
        for n0, n1 in occ:
            c = comb(N, n0)
            val, _ = quad(
                lambda t, n0=n0, n1=n1: c * (t**n0) * ((1 - t)**n1)
                * (t / b2[0] + (1 - t) / b2[1])**(-(N + 2)),
                0.0, 1.0, epsabs=1e-13, epsrel=1e-13,
            )
            gamma_diag.append(val / Z_int)
        gamma_diag = np.array(gamma_diag)
        state_err = np.sum(np.abs(omega_diag - gamma_diag))
        max_state_err = max(max_state_err, state_err)
        print(f"  r=2, N={N}: norm_err={norm_err:.2e}, L1_state_err={state_err:.2e}")

        # Verify wrong exponents fail
        if N == 2:
            for exp_shift in (-1, +1):
                p = -(N + 2 + exp_shift)
                Zw, _ = quad(lambda t: (t / b2[0] + (1 - t) / b2[1])**p, 0.0, 1.0)
                gd = [comb(N, n0) * quad(lambda t, n0=n0, n1=n1: (t**n0)*((1-t)**n1)*(t/b2[0]+(1-t)/b2[1])**p, 0, 1)[0] / Zw for n0, n1 in occ]
                print(f"    (sanity check: wrong exponent {p} gives L1_err={np.sum(np.abs(omega_diag - gd)):.4f})")

    # r = 3
    b3 = np.array([0.55, 0.30, 0.15])
    for N in (1, 2, 3):
        D_N = comb(N + 2, 2)
        occ = list(occupation_tuples(N, 3))
        tr_B_sym = sum(b3[0]**n0 * b3[1]**n1 * b3[2]**n2 for n0, n1, n2 in occ)
        omega_diag = np.array([b3[0]**n0 * b3[1]**n1 * b3[2]**n2 / tr_B_sym for n0, n1, n2 in occ])

        Z_int, _ = dblquad(
            lambda t2, t1: 2.0 * (t1 / b3[0] + t2 / b3[1] + (1 - t1 - t2) / b3[2])**(-(N + 3)),
            0.0, 1.0, lambda t1: 0.0, lambda t1: 1.0 - t1,
            epsabs=1e-12, epsrel=1e-12,
        )
        Z_pred = np.prod(b3) * tr_B_sym / D_N
        norm_err = abs(Z_int - Z_pred)
        max_norm_err = max(max_norm_err, norm_err)

        gamma_diag = []
        for n0, n1, n2 in occ:
            c = factorial(N) / (factorial(n0) * factorial(n1) * factorial(n2))
            val, _ = dblquad(
                lambda t2, t1, n0=n0, n1=n1, n2=n2: 2.0 * c * (t1**n0) * (t2**n1) * ((1 - t1 - t2)**n2)
                * (t1 / b3[0] + t2 / b3[1] + (1 - t1 - t2) / b3[2])**(-(N + 3)),
                0.0, 1.0, lambda t1: 0.0, lambda t1: 1.0 - t1,
                epsabs=1e-12, epsrel=1e-12,
            )
            gamma_diag.append(val / Z_int)
        gamma_diag = np.array(gamma_diag)
        state_err = np.sum(np.abs(omega_diag - gamma_diag))
        max_state_err = max(max_state_err, state_err)
        print(f"  r=3, N={N}: norm_err={norm_err:.2e}, L1_state_err={state_err:.2e}")

    assert max_norm_err < 1e-11
    assert max_state_err < 1e-11
    return max_norm_err, max_state_err


def check_scrooge_equivalence():
    print("\n=== V1 Part C: Scrooge equivalence at N=1, B=rho ===")
    rng = np.random.default_rng(20261209)
    rho = np.diag([0.55, 0.30, 0.15])
    r = 3
    # Compare E[f(P)] under dictionary Scrooge pushforward vs density (r/det rho) y_{rho^{-1}}^{-(r+1)}
    # Test function f(P) = t_1^2 + 0.5 t_2^3
    M = 300_000
    g = rng.normal(size=(M, r)) + 1j * rng.normal(size=(M, r))
    z = g / np.linalg.norm(g, axis=1, keepdims=True)
    t = np.abs(z)**2  # uniform on simplex
    evals = np.array([0.55, 0.30, 0.15])
    # Pushforward: Q -> sqrt(rho) Q sqrt(rho) / Tr(rho Q) with weight r Tr(rho Q)
    tr_rho_Q = t @ evals
    t_push = (t * evals[None, :]) / tr_rho_Q[:, None]
    f_push = t_push[:, 0]**2 + 0.5 * t_push[:, 1]**3
    est_push = np.mean(r * tr_rho_Q * f_push)
    se_push = np.std(r * tr_rho_Q * f_push, ddof=1) / np.sqrt(M)

    # Exact integral with density (r / det rho) * y_{rho^{-1}}^{-(r+1)}
    pref = r / np.prod(evals)
    exact_val, _ = dblquad(
        lambda t2, t1: 2.0 * pref * (t1**2 + 0.5 * t2**3)
        * (t1 / evals[0] + t2 / evals[1] + (1 - t1 - t2) / evals[2])**(-(r + 1)),
        0.0, 1.0, lambda t1: 0.0, lambda t1: 1.0 - t1,
        epsabs=1e-12, epsrel=1e-12,
    )
    print(f"  r=3 Scrooge test fn: exact_density={exact_val:.8f}, pushforward_MC={est_push:.8f} +/- {se_push:.8f}, "
          f"z-score={abs(exact_val - est_push)/se_push:.2f}")
    assert abs(exact_val - est_push) < 4 * se_push


def check_trace_norm_bound():
    print("\n=== V1 Part D: Trace-norm bound ||omega_N(e^{K/N}) - Gamma_N[pi_K]||_1 <= e^{2b_N} - 1 ===")
    # Test r=2 and r=3 for several K and N
    for label, k in [("r=2 traceless", np.array([0.8, -0.8])),
                     ("r=2 shifted", np.array([2.0, 0.4])),
                     ("r=3 traceless", np.array([0.9, -0.2, -0.7])),
                     ("r=3 shifted", np.array([1.5, 0.8, 0.1]))]:
        r = len(k)
        k_op = np.max(np.abs(k))
        k_span = np.max(k) - np.min(k)
        Z1 = z1_formula(k)
        print(f"  Case {label}, k={k.tolist()}:")
        Ns = (1, 2, 5, 10, 20) if r == 2 else (1, 2, 5, 10)
        for N in Ns:
            b_N = r * k_op / N + (N + r) * (k_span**2) / (8.0 * N**2)
            bound = np.expm1(2.0 * b_N)
            occ = list(occupation_tuples(N, r))
            # Exact omega_N(e^{K/N}) diagonal in occupation basis
            exps = np.array([sum(ni * ki for ni, ki in zip(n, k)) / N for n in occ])
            exps -= np.max(exps)
            w_omega = np.exp(exps)
            w_omega /= np.sum(w_omega)

            # Exact Gamma_N[pi_K] diagonal in occupation basis
            w_gamma = []
            if r == 2:
                for n0, n1 in occ:
                    c = comb(N, n0)
                    val, _ = quad(
                        lambda t, n0=n0, n1=n1: c * (t**n0) * ((1 - t)**n1) * np.exp(k[0] * t + k[1] * (1 - t)),
                        0.0, 1.0, epsabs=1e-13, epsrel=1e-13,
                    )
                    w_gamma.append(val / Z1)
            else:
                for n0, n1, n2 in occ:
                    c = factorial(N) / (factorial(n0) * factorial(n1) * factorial(n2))
                    val, _ = dblquad(
                        lambda t2, t1, n0=n0, n1=n1, n2=n2: 2.0 * c * (t1**n0) * (t2**n1) * ((1 - t1 - t2)**n2)
                        * np.exp(k[0] * t1 + k[1] * t2 + k[2] * (1 - t1 - t2)),
                        0.0, 1.0, lambda t1: 0.0, lambda t1: 1.0 - t1,
                        epsabs=1e-11, epsrel=1e-11,
                    )
                    w_gamma.append(val / Z1)
            w_gamma = np.array(w_gamma)
            assert abs(np.sum(w_gamma) - 1.0) < 1e-9
            tr_norm = float(np.sum(np.abs(w_omega - w_gamma)))
            print(f"    N={N:2d}: ||omega_N - Gamma_N[pi_K]||_1 = {tr_norm:.6f} <= e^{{2b_N}}-1 = {bound:.6f} (ratio={tr_norm/bound:.4f})")
            assert tr_norm <= bound + 1e-10


if __name__ == "__main__":
    check_statement_11()
    check_statement_12_exact()
    check_scrooge_equivalence()
    check_trace_norm_bound()
    print("\nALL V1 CHECKS PASSED.")
