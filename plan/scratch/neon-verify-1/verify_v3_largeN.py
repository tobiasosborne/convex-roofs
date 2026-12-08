"""Nontrivial-regime check for V3: r=2, N=20, 30, k=2 (where bound < 2).
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v3_largeN.py
"""
import numpy as np
from math import comb

SEED = 20261211
rng = np.random.default_rng(SEED)


def exact_two_body_marginal_qubit(psi_sym: np.ndarray, N: int) -> np.ndarray:
    """Compute Gamma^(2) on (C^2)^{otimes 2} directly from Sym^N(C^2) occupation amplitudes.
    Occupation basis: index j has (N-j) in |0> and j in |1>.
    """
    # Use mode operators: <a b | Gamma^(2) | c d> = <psi | a_c^dag a_d^dag a_a a_b | psi> / (N(N-1))
    # Wait: let's check index order!
    # For |z;N>: <a b | z z><z z | c d> = z_a z_b conj(z_c) conj(z_d).
    # And <z;N | a_c^dag a_d^dag a_a a_b | z;N> = N(N-1) conj(z_c) conj(z_d) z_a z_b!
    # EXACT!
    G2 = np.zeros((4, 4), dtype=complex)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2):
                    # Apply a_a a_b to psi_sym, and a_c a_d to psi_sym, then inner product!
                    v_ab = np.zeros(N - 1, dtype=complex)  # Sym^{N-2} has dim N-1
                    v_cd = np.zeros(N - 1, dtype=complex)
                    for j in range(N + 1):
                        n0, n1 = N - j, j
                        # apply a_b then a_a
                        occ = [n0, n1]
                        if occ[b] > 0:
                            amp = np.sqrt(occ[b])
                            occ[b] -= 1
                            if occ[a] > 0:
                                amp *= np.sqrt(occ[a])
                                occ[a] -= 1
                                v_ab[occ[1]] += amp * psi_sym[j]
                        occ = [n0, n1]
                        if occ[d] > 0:
                            amp = np.sqrt(occ[d])
                            occ[d] -= 1
                            if occ[c] > 0:
                                amp *= np.sqrt(occ[c])
                                occ[c] -= 1
                                v_cd[occ[1]] += amp * psi_sym[j]
                    G2[2 * a + b, 2 * c + d] = np.vdot(v_cd, v_ab) / (N * (N - 1))
    return G2


def exact_one_body_marginal_qubit(psi_sym: np.ndarray, N: int) -> np.ndarray:
    G1 = np.zeros((2, 2), dtype=complex)
    for a in range(2):
        for c in range(2):
            va = np.zeros(N, dtype=complex)
            vc = np.zeros(N, dtype=complex)
            for j in range(N + 1):
                occ = [N - j, j]
                if occ[a] > 0:
                    va[occ[1] - (1 if a == 1 else 0)] += np.sqrt(occ[a]) * psi_sym[j]
                if occ[c] > 0:
                    vc[occ[1] - (1 if c == 1 else 0)] += np.sqrt(occ[c]) * psi_sym[j]
            G1[a, c] = np.vdot(vc, va) / N
    return G1


def test_largeN_qubit(N: int, psi_sym: np.ndarray, label: str, n_theta: int = 80, n_phi: int = 80):
    r = 2
    M = N - 1
    DM = M + 1
    G1 = exact_one_body_marginal_qubit(psi_sym, N)
    G2 = exact_two_body_marginal_qubit(psi_sym, N)

    # Precompute binomial sqrt coefficients for |z; M>
    sqrt_binom_M = np.array([np.sqrt(comb(M, j)) for j in range(M + 1)])
    # v_z[0] = sum_{j=0}^M psi[j] sqrt((N-j)/N) conj(<j|z;M>)
    # v_z[1] = sum_{j=0}^M psi[j+1] sqrt((j+1)/N) conj(<j|z;M>)
    c0 = np.array([psi_sym[j] * np.sqrt((N - j) / N) for j in range(M + 1)])
    c1 = np.array([psi_sym[j + 1] * np.sqrt((j + 1) / N) for j in range(M + 1)])

    us, ws_u = np.polynomial.legendre.leggauss(n_theta)
    phis = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    w_phi = 1.0 / n_phi
    js = np.arange(M + 1)

    mean_P = np.zeros((2, 2), dtype=complex)
    G2_mu = np.zeros((4, 4), dtype=complex)
    A = np.zeros((4, 4), dtype=complex)
    J0 = np.zeros((4, 4), dtype=complex)
    J1 = np.zeros((4, 4), dtype=complex)
    exp_d2 = 0.0
    total_mass = 0.0

    for u, wu in zip(us, ws_u):
        ct = np.sqrt(0.5 * (1.0 + u))
        st = np.sqrt(0.5 * (1.0 - u))
        w_th = 0.5 * wu
        mag_zM = sqrt_binom_M * (ct ** (M - js)) * (st ** js)
        for phi in phis:
            w_nu = w_th * w_phi
            phase_conj = np.exp(-1j * js * phi)
            zM_conj = mag_zM * phase_conj
            v0 = np.dot(c0, zM_conj)
            v1 = np.dot(c1, zM_conj)
            nrm2 = float(abs(v0) ** 2 + abs(v1) ** 2)
            prob = DM * nrm2 * w_nu
            total_mass += prob
            if nrm2 < 1e-24:
                continue
            w = np.array([v0, v1]) / np.sqrt(nrm2)
            z = np.array([ct, np.exp(1j * phi) * st])
            P = np.outer(w, w.conj())
            Q = np.outer(z, z.conj())
            mean_P += prob * P
            exp_d2 += prob * (1.0 - abs(np.vdot(w, z)) ** 2)
            G2_mu += prob * np.kron(P, P)
            A += prob * np.kron(Q, Q)
            J0 += prob * np.kron(P, Q)
            J1 += prob * np.kron(Q, P)

    tr_norm = lambda X: float(np.sum(np.linalg.svd(X, compute_uv=False)))
    theta_N = (r - 1) / (N + r - 1)
    err_mean = tr_norm(mean_P - G1)
    err_d2 = abs(exp_d2 - theta_N)
    err_tot = tr_norm(G2_mu - G2)
    err_A = tr_norm(A - G2)
    err_J = max(tr_norm(J0 - G2), tr_norm(J1 - G2))
    err_tay = tr_norm(G2_mu - (J0 + J1 - A))
    bnd_tay = 4 * theta_N
    bnd_chir = 16 / (N - 1)
    bnd_tot = min(2.0, bnd_tay + bnd_chir)
    bnd_grow = 8 / (N - 1) + 2 * np.sqrt(2 * theta_N)
    assert err_tot <= bnd_tot + 1e-6
    assert err_tot <= bnd_grow + 1e-6
    print(
        f"[r=2 {label:10s} N={N:2d} k=2] mass={total_mass:.12f}, ||mean-G1||_1={err_mean:.2e}, |E[d^2]-th|={err_d2:.2e}, "
        f"||G2-G2[mu]||_1={err_tot:.5f} <= {bnd_tot:.5f} (grow:{bnd_grow:.5f}), A={err_A:.4f}, J={err_J:.4f}, tay={err_tay:.4f}<={bnd_tay:.4f}"
    )


for N in [20, 30]:
    psi_dicke = np.zeros(N + 1, dtype=complex)
    psi_dicke[N // 2] = 1.0
    psi_rand = rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)
    psi_rand /= np.linalg.norm(psi_rand)
    test_largeN_qubit(N, psi_dicke, "Dicke")
    test_largeN_qubit(N, psi_rand, "RandPure")
print("V3 large-N nontrivial-regime checks passed!")
