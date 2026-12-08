"""Verify V4: astra-analysis Statement 6.
Question: For every mu in M(rho), check lambda_{r-1}^down(C_mu) >= lambda_min / (r^2 - r + 1),
verify equality for the uniform qubit law, and attempt to break it numerically
for r = 2, 3, 4 with random and adversarially optimized finite ensembles.
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-2/verify_v4.py
"""
import numpy as np
from scipy.optimize import minimize


def traceless_hermitian_basis(r):
    """Real orthonormal basis of Herm_0(C^r) with inner product Tr(A B)."""
    basis = []
    # Symmetric and antisymmetric off-diagonal
    for i in range(r):
        for j in range(i + 1, r):
            E_re = np.zeros((r, r), dtype=np.complex128)
            E_re[i, j] = E_re[j, i] = 1.0 / np.sqrt(2.0)
            basis.append(E_re)
            E_im = np.zeros((r, r), dtype=np.complex128)
            E_im[i, j] = -1j / np.sqrt(2.0)
            E_im[j, i] = 1j / np.sqrt(2.0)
            basis.append(E_im)
    # Diagonal Gell-Mann-like basis
    for k in range(1, r):
        D = np.zeros((r, r), dtype=np.complex128)
        for i in range(k):
            D[i, i] = 1.0
        D[k, k] = -float(k)
        D /= np.sqrt(k * (k + 1.0))
        basis.append(D)
    assert len(basis) == r * r - 1
    # Verify orthonormality
    B = np.array(basis)
    G = np.real(np.einsum('aij,bji->ab', B, B))
    assert np.linalg.norm(G - np.eye(r * r - 1)) < 1e-13
    return B


def ensemble_from_isometry(evals, U):
    """Given diagonal rho = diag(evals) and m x r isometry U (U^dag U = I_r),
    construct ensemble {p_k, P_k} with sum_k p_k P_k = rho via HJW:
      v_k = row k of (U * sqrt(evals)), p_k = ||v_k||^2, z_k = v_k / sqrt(p_k).
    """
    V = U * np.sqrt(evals)[None, :]  # (m, r)
    p = np.sum(np.abs(V)**2, axis=1)
    mask = p > 1e-15
    p = p[mask]
    Z = V[mask] / np.sqrt(p)[:, None]
    return p, Z


def covariance_matrix(p, Z, basis):
    """Compute C_mu in the orthonormal basis of Herm_0(C^r)."""
    # y_a(P_k) = <z_k | E_a | z_k>
    Y = np.real(np.einsum('ki,aij,kj->ka', Z.conj(), basis, Z))  # (m, d)
    mean = p @ Y  # (d,)
    Yc = Y - mean[None, :]
    C = (Yc.T * p[None, :]) @ Yc
    return 0.5 * (C + C.T)


def random_isometry(rng, m, r):
    G = rng.normal(size=(m, r)) + 1j * rng.normal(size=(m, r))
    Q, R = np.linalg.qr(G)
    d = np.diag(R)
    Q *= (d / np.abs(d))[None, :]
    return Q


def check_uniform_qubit():
    print("=== V4 Part A: Uniform qubit law at rho = I/2 ===")
    basis = traceless_hermitian_basis(2)
    # Exact check using spherical 2-design (octahedron: 6 cardinal points of Bloch sphere)
    # which has exact 1st and 2nd moments equal to uniform measure nu!
    z_list = [
        [1, 0], [0, 1],
        [1 / np.sqrt(2), 1 / np.sqrt(2)], [1 / np.sqrt(2), -1 / np.sqrt(2)],
        [1 / np.sqrt(2), 1j / np.sqrt(2)], [1 / np.sqrt(2), -1j / np.sqrt(2)],
    ]
    Z = np.array(z_list, dtype=np.complex128)
    p = np.full(6, 1.0 / 6.0)
    C = covariance_matrix(p, Z, basis)
    eigs = np.sort(np.linalg.eigvalsh(C))[::-1]
    bound = 0.5 / (2**2 - 2 + 1)
    print(f"  Eigenvalues of C_nu (qubit, I/2): {eigs}, bound lambda_min/(r^2-r+1) = {bound:.12f}")
    assert np.max(np.abs(eigs - bound)) < 1e-14


def search_counterexamples():
    print("\n=== V4 Part B: Random & adversarial finite ensembles (r = 2, 3, 4) ===")
    rng = np.random.default_rng(20261208)

    for r in (2, 3, 4):
        basis = traceless_hermitian_basis(r)
        denom = r * r - r + 1
        min_ratio = np.inf
        worst_info = None

        # Test suite of spectra: uniform, moderate, skewed, extreme
        spectra = [
            np.full(r, 1.0 / r),
            np.linspace(1.0, 2.0, r) / np.sum(np.linspace(1.0, 2.0, r)),
            np.array([1.0 - (r - 1) * 0.05] + [0.05] * (r - 1)),
            np.array([1.0 - (r - 1) * 0.002] + [0.002] * (r - 1)),
        ]
        # Add 6 random Dirichlet spectra
        for _ in range(6):
            w = rng.exponential(size=r)
            spectra.append(w / np.sum(w))

        n_trials = 0
        for s_idx, evals in enumerate(spectra):
            lmin = float(np.min(evals))
            bound = lmin / denom
            # Try various ensemble sizes m
            m_list = [r, r + 1, r + 2, r * r, 2 * r * r]
            for m in m_list:
                for trial in range(120):
                    # Mix of Haar isometries and spiked/block isometries
                    if trial < 100:
                        U = random_isometry(rng, m, r)
                    else:
                        # Perturbed identity / block isometry
                        U0 = np.zeros((m, r), dtype=np.complex128)
                        U0[:r, :] = np.eye(r)
                        G = U0 + (10.0 ** rng.uniform(-3, 0)) * (
                            rng.normal(size=(m, r)) + 1j * rng.normal(size=(m, r))
                        )
                        U, _ = np.linalg.qr(G)
                    p, Z = ensemble_from_isometry(evals, U)
                    # Verify barycentre
                    rho_rec = np.einsum('k,ki,kj->ij', p, Z, Z.conj())
                    assert np.linalg.norm(rho_rec - np.diag(evals)) < 1e-12
                    C = covariance_matrix(p, Z, basis)
                    eigs = np.sort(np.linalg.eigvalsh(C))[::-1]
                    val = float(eigs[r - 2])  # (r-1)-th largest (0-indexed: r-2)
                    ratio = val / bound
                    n_trials += 1
                    if ratio < min_ratio:
                        min_ratio = ratio
                        worst_info = (evals.copy(), m, val, bound, eigs.copy())

        # Adversarial optimization: directly minimize lambda_{r-1}^down(C_mu) / bound
        # over m x r complex matrices G -> Q(G) via QR
        adv_min_ratio = min_ratio
        for evals in [
            np.full(r, 1.0 / r),
            np.array([1.0 - (r - 1) * 0.05] + [0.05] * (r - 1)),
            np.array([0.8, 0.15, 0.05] if r == 3 else ([0.7, 0.2, 0.08, 0.02] if r == 4 else [0.8, 0.2])),
        ]:
            lmin = float(np.min(evals))
            bound = lmin / denom
            for m in (r + 1, r * r):
                def obj(x):
                    G = (x[:m * r] + 1j * x[m * r:]).reshape(m, r)
                    U, _ = np.linalg.qr(G)
                    p, Z = ensemble_from_isometry(evals, U)
                    C = covariance_matrix(p, Z, basis)
                    eigs = np.sort(np.linalg.eigvalsh(C))[::-1]
                    return float(eigs[r - 2]) / bound

                for restart in range(4):
                    x0 = rng.normal(size=2 * m * r)
                    res = minimize(obj, x0, method='BFGS', options={'maxiter': 80, 'gtol': 1e-6})
                    if res.fun < adv_min_ratio:
                        adv_min_ratio = res.fun
                for restart in range(2):
                    x0 = rng.normal(size=2 * m * r)
                    res = minimize(obj, x0, method='Powell', options={'maxfev': 3000, 'ftol': 1e-6})
                    if res.fun < adv_min_ratio:
                        adv_min_ratio = res.fun

        print(f"  r={r} (denom={denom}, random trials={n_trials}): "
              f"min_random_ratio={min_ratio:.6f}, min_adversarial_ratio={adv_min_ratio:.6f}")
        assert min_ratio >= 1.0 - 1e-10
        assert adv_min_ratio >= 1.0 - 1e-10

    # Also test the block-subspace construction for r=3 at I/3:
    # 1/3 |0><0| + 2/3 (uniform on span{|1>, |2>}) -> lambda_2^down = 1/9 vs bound 1/21
    basis3 = traceless_hermitian_basis(3)
    z_block = [
        [1, 0, 0],
        [0, 1, 0], [0, 0, 1],
        [0, 1 / np.sqrt(2), 1 / np.sqrt(2)], [0, 1 / np.sqrt(2), -1 / np.sqrt(2)],
        [0, 1 / np.sqrt(2), 1j / np.sqrt(2)], [0, 1 / np.sqrt(2), -1j / np.sqrt(2)],
    ]
    p_block = np.array([1.0 / 3.0] + [2.0 / 18.0] * 6)
    C_block = covariance_matrix(p_block, np.array(z_block, dtype=np.complex128), basis3)
    eigs_block = np.sort(np.linalg.eigvalsh(C_block))[::-1]
    print(f"  r=3 block-subspace construction at I/3: eigs={np.round(eigs_block, 6)}, "
          f"lambda_2^down={eigs_block[1]:.6f} (ratio to 1/21 = {eigs_block[1]/(1/21):.4f})")


if __name__ == "__main__":
    check_uniform_qubit()
    search_counterexamples()
    print("\nALL V4 CHECKS PASSED (NO COUNTEREXAMPLES FOUND).")
