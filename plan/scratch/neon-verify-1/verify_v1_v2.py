"""Verify V1 (qubit y_Z^2 gap) and V2 (t(K_2)/(N-1) bound and Jeronimo-Wu-Xu Prop 3.5).
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v1_v2.py
"""
import numpy as np
from scipy.optimize import minimize
from itertools import combinations_with_replacement
from math import factorial, comb

SEED = 20261208
rng = np.random.default_rng(SEED)


def sym_basis(r: int, N: int):
    """Return list of occupation tuples alpha (length r, sum N) for Sym^N(C^r)."""
    basis = []
    def gen(idx, rem, cur):
        if idx == r - 1:
            basis.append(tuple(cur + [rem]))
            return
        for k in range(rem + 1):
            gen(idx + 1, rem - k, cur + [k])
    gen(0, N, [])
    return basis


def lift_two_body(K2: np.ndarray, r: int, N: int) -> np.ndarray:
    """Build intensive H_N = C(N,2)^{-1} sum_{i<j} (K2)_{ij} on Sym^N(C^r).
    K2 is given in the occupation basis of Sym^2(C^r).
    Uses normal ordering: H_N = (1/(N(N-1))) sum_{i,j,k,l} c_{ij,kl} a_i^dag a_j^dag a_k a_l.
    """
    b2 = sym_basis(r, 2)
    bN = sym_basis(r, N)
    idx2 = {t: i for i, t in enumerate(b2)}
    idxN = {t: i for i, t in enumerate(bN)}
    D2 = len(b2)
    DN = len(bN)
    assert K2.shape == (D2, D2)

    # Convert K2 in occupation basis of Sym^2 to tensor entries K_{ab,cd} = <e_a e_b|K2|e_c e_d>
    # Note: |alpha> for alpha = e_a + e_b is:
    #   if a==b: e_a \otimes e_a  (norm 1)
    #   if a!=b: (e_a \otimes e_b + e_b \otimes e_a)/sqrt(2)
    # So <e_a e_b | alpha> = 1 if a==b, else 1/sqrt(2).
    def pair_to_occ(a, b):
        occ = [0] * r
        occ[a] += 1
        occ[b] += 1
        return idx2[tuple(occ)], (1.0 if a == b else 1.0 / np.sqrt(2.0))

    # Build Ktensor[a, b, c, d] = <e_a e_b | K2 | e_c e_d>
    Kt = np.zeros((r, r, r, r), dtype=complex)
    for a in range(r):
        for b in range(r):
            i_ab, w_ab = pair_to_occ(a, b)
            for c in range(r):
                for d in range(r):
                    i_cd, w_cd = pair_to_occ(c, d)
                    Kt[a, b, c, d] = w_ab * w_cd * K2[i_ab, i_cd]

    # Now H_N = (1/(N(N-1))) sum_{a,b,c,d} Kt[a,b,c,d] a_a^dag a_b^dag a_c a_d
    # Wait: check action on condensate |z; N>:
    # a_c a_d |z; N> = sqrt(N(N-1)) z_c z_d |z; N-2>
    # so <z; N | a_a^dag a_b^dag a_c a_d | z; N> = N(N-1) conj(z_a) conj(z_b) z_c z_d
    # and dividing by N(N-1) gives <z;2 | K2 | z;2>! Exact!
    HN = np.zeros((DN, DN), dtype=complex)
    for col, occ in enumerate(bN):
        for c in range(r):
            if occ[c] == 0:
                continue
            amp1 = np.sqrt(occ[c])
            o1 = list(occ)
            o1[c] -= 1
            for d in range(r):
                if o1[d] == 0:
                    continue
                amp2 = amp1 * np.sqrt(o1[d])
                o2 = list(o1)
                o2[d] -= 1
                for b in range(r):
                    o3 = list(o2)
                    o3[b] += 1
                    amp3 = amp2 * np.sqrt(o3[b])
                    for a in range(r):
                        coeff = Kt[a, b, c, d]
                        if abs(coeff) < 1e-15:
                            continue
                        o4 = list(o3)
                        o4[a] += 1
                        amp4 = amp3 * np.sqrt(o4[a])
                        row = idxN[tuple(o4)]
                        HN[row, col] += coeff * amp4
    HN /= (N * (N - 1))
    return HN


def dGamma(W: np.ndarray, r: int, N: int) -> np.ndarray:
    """Build dGamma(W) = sum_{i,j} W_{ij} a_i^dag a_j on Sym^N(C^r)."""
    bN = sym_basis(r, N)
    idxN = {t: i for i, t in enumerate(bN)}
    DN = len(bN)
    op = np.zeros((DN, DN), dtype=complex)
    for col, occ in enumerate(bN):
        for j in range(r):
            if occ[j] == 0:
                continue
            amp1 = np.sqrt(occ[j])
            o1 = list(occ)
            o1[j] -= 1
            for i in range(r):
                if abs(W[i, j]) < 1e-15:
                    continue
                o2 = list(o1)
                o2[i] += 1
                amp2 = amp1 * np.sqrt(o2[i])
                op[idxN[tuple(o2)], col] += W[i, j] * amp2
    return op


def one_body_marginal(Gamma: np.ndarray, r: int, N: int) -> np.ndarray:
    """Compute (Gamma^(1))_{ji} = Tr(Gamma a_i^dag a_j)/N."""
    rho = np.zeros((r, r), dtype=complex)
    for i in range(r):
        for j in range(r):
            Eij = np.zeros((r, r), dtype=complex)
            Eij[i, j] = 1.0
            op = dGamma(Eij, r, N)
            rho[j, i] = np.trace(Gamma @ op) / N
    return rho


def double_excitation_trace_norm(K2: np.ndarray, z: np.ndarray) -> float:
    """Compute ||Mat_z(P_{Sym^2(z^perp)} K2 |z;2>)||_1 for unit z in C^r."""
    r = len(z)
    if r == 1:
        return 0.0
    z = z / np.linalg.norm(z)
    # Build orthonormal basis of z^perp via QR
    Q, _ = np.linalg.qr(np.column_stack([z, np.eye(r, dtype=complex)]))
    # Ensure first col is parallel to z; rest span z^perp
    # Safer: SVD of I - |z><z|
    U, S, _ = np.linalg.svd(np.eye(r, dtype=complex) - np.outer(z, z.conj()))
    basis_perp = U[:, :r - 1]  # columns are orthonormal basis of z^perp

    b2 = sym_basis(r, 2)
    idx2 = {t: i for i, t in enumerate(b2)}

    def state_to_sym2(u, v):
        """Return vector in Sym^2 occupation basis for Sym(u \otimes v) = (u\otimes v + v\otimes u)/2 projected?
        Specifically <alpha | u \otimes v>.
        """
        vec = np.zeros(len(b2), dtype=complex)
        for a in range(r):
            for b in range(r):
                occ = [0] * r
                occ[a] += 1
                occ[b] += 1
                w = 1.0 if a == b else 1.0 / np.sqrt(2.0)
                vec[idx2[tuple(occ)]] += w * u[a] * v[b]
        return vec

    z2 = state_to_sym2(z, z)
    K2z2 = K2 @ z2

    # Complex symmetric matrix Z_{pq} = <e_p \otimes e_q | K2 | z;2>
    Zmat = np.zeros((r - 1, r - 1), dtype=complex)
    for p in range(r - 1):
        for q in range(r - 1):
            ep_eq = state_to_sym2(basis_perp[:, p], basis_perp[:, q])
            Zmat[p, q] = np.vdot(ep_eq, K2z2)
    # Verify symmetry
    assert np.max(np.abs(Zmat - Zmat.T)) < 1e-12
    svals = np.linalg.svd(Zmat, compute_uv=False)
    return float(np.sum(svals))


def estimate_t_K2(K2: np.ndarray, r: int, n_samples: int = 2000, n_opt: int = 20) -> float:
    """Estimate t(K2) = sup_{||z||=1} ||Mat_z(P_{Sym^2(z^perp)} K2 |z;2>)||_1."""
    best = 0.0
    best_zs = []
    for _ in range(n_samples):
        z = rng.normal(size=r) + 1j * rng.normal(size=r)
        z /= np.linalg.norm(z)
        val = double_excitation_trace_norm(K2, z)
        if val > best:
            best = val
        best_zs.append((val, z))
    best_zs.sort(key=lambda x: -x[0])
    for _, z0 in best_zs[:n_opt]:
        x0 = np.concatenate([z0.real, z0.imag])
        def neg_f(x):
            z = x[:r] + 1j * x[r:]
            nrm = np.linalg.norm(z)
            if nrm < 1e-12:
                return 0.0
            return -double_excitation_trace_norm(K2, z / nrm)
        res = minimize(neg_f, x0, method="Nelder-Mead", options={"maxiter": 500})
        if -res.fun > best:
            best = -res.fun
    return best


def symbol_K2(K2: np.ndarray, z: np.ndarray) -> float:
    r = len(z)
    z = z / np.linalg.norm(z)
    b2 = sym_basis(r, 2)
    idx2 = {t: i for i, t in enumerate(b2)}
    vec = np.zeros(len(b2), dtype=complex)
    for a in range(r):
        for b in range(r):
            occ = [0] * r
            occ[a] += 1
            occ[b] += 1
            w = 1.0 if a == b else 1.0 / np.sqrt(2.0)
            vec[idx2[tuple(occ)]] += w * z[a] * z[b]
    return float(np.real(np.vdot(vec, K2 @ vec)))


def max_symbol(K2: np.ndarray, r: int, n_samples: int = 2000, n_opt: int = 15) -> float:
    best = -1e18
    cands = []
    for _ in range(n_samples):
        z = rng.normal(size=r) + 1j * rng.normal(size=r)
        z /= np.linalg.norm(z)
        val = symbol_K2(K2, z)
        if val > best:
            best = val
        cands.append((val, z))
    cands.sort(key=lambda x: -x[0])
    for _, z0 in cands[:n_opt]:
        x0 = np.concatenate([z0.real, z0.imag])
        def neg_f(x):
            z = x[:r] + 1j * x[r:]
            return -symbol_K2(K2, z)
        res = minimize(neg_f, x0, method="Nelder-Mead", options={"maxiter": 500})
        if -res.fun > best:
            best = -res.fun
    return best


def compute_LN_pol_dual(HN: np.ndarray, rho: np.ndarray, r: int, N: int) -> float:
    """Compute L_N^pol(f; rho) = max_{W=W^dag} [Tr(W rho) + lambda_min(H_N - dGamma(W)/N)]."""
    # Parametrize traceless Hermitian W (trace cancels out in Tr(W rho) - Tr(W)/N? Wait: dGamma(I)/N = I, so trace shifts cancel!)
    # Basis of Hermitian r x r matrices (r^2 real params, omit I -> r^2 - 1 params)
    basis = []
    for i in range(r - 1):
        M = np.zeros((r, r), dtype=complex)
        M[i, i] = 1.0
        M[r - 1, r - 1] = -1.0
        basis.append(M)
    for i in range(r):
        for j in range(i + 1, r):
            M1 = np.zeros((r, r), dtype=complex)
            M1[i, j] = 1.0
            M1[j, i] = 1.0
            basis.append(M1)
            M2 = np.zeros((r, r), dtype=complex)
            M2[i, j] = -1j
            M2[j, i] = 1j
            basis.append(M2)
    dG_basis = [dGamma(B, r, N) / N for B in basis]
    tr_rho = np.array([np.real(np.trace(B @ rho)) for B in basis])

    def neg_dual(x):
        H_adj = HN.copy()
        for c, op in zip(x, dG_basis):
            H_adj -= c * op
        lmin = np.linalg.eigvalsh(H_adj)[0]
        return -(float(np.dot(x, tr_rho)) + float(lmin))

    x0 = np.zeros(len(basis))
    res = minimize(neg_dual, x0, method="BFGS", options={"gtol": 1e-10, "maxiter": 500})
    # Refine with Nelder-Mead in case of nonsmoothness at degenerate eigenvalues
    res2 = minimize(neg_dual, res.x, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 5000})
    return -min(res.fun, res2.fun)


if __name__ == "__main__":
    print("=== V1: Qubit f = y_Z^2, rho = I/2 ===")
    # On Sym^2(C^2), basis is (2,0), (1,1), (0,2)
    # Z \otimes Z acts as diag(1, -1, 1) on (2,0), (1,1), (0,2)!
    K2_ZZ = np.diag([1.0, -1.0, 1.0]).astype(complex)
    Z_mat = np.diag([1.0, -1.0]).astype(complex)
    rho_half = 0.5 * np.eye(2, dtype=complex)

    max_err_v1 = 0.0
    for N in range(2, 13):
        HN = lift_two_body(K2_ZZ, 2, N)
        dGZ = dGamma(Z_mat, 2, N)
        HN_formula = (dGZ @ dGZ - N * np.eye(N + 1)) / (N * (N - 1))
        diff_H = np.max(np.abs(HN - HN_formula))
        evals = np.linalg.eigvalsh(HN)
        lmin = evals[0]
        expected = -1.0 / (N - 1) if N % 2 == 0 else -1.0 / N
        bN = sym_basis(2, N)
        if N % 2 == 0:
            idx = bN.index((N // 2, N // 2))
            Gamma = np.zeros((N + 1, N + 1), dtype=complex)
            Gamma[idx, idx] = 1.0
        else:
            idx1 = bN.index((N // 2 + 1, N // 2))
            idx2 = bN.index((N // 2, N // 2 + 1))
            Gamma = np.zeros((N + 1, N + 1), dtype=complex)
            Gamma[idx1, idx1] = 0.5
            Gamma[idx2, idx2] = 0.5
        marg = one_body_marginal(Gamma, 2, N)
        energy = float(np.real(np.trace(HN @ Gamma)))
        marg_err = np.max(np.abs(marg - rho_half))
        dual_val = compute_LN_pol_dual(HN, rho_half, 2, N)
        err = max(diff_H, abs(lmin - expected), abs(energy - expected), marg_err, abs(dual_val - expected))
        max_err_v1 = max(max_err_v1, err)
        print(f"N={N:2d}: L_N^pol={energy:+.12f}, expected={expected:+.12f}, dual={dual_val:+.12f}, ||H-formula||={diff_H:.1e}, ||Gamma^(1)-I/2||={marg_err:.1e}")

    print(f"V1 max discrepancy across N=2..12: {max_err_v1:.2e}")

    print("\n=== V2: Check t(Z x Z) and Jeronimo-Wu-Xu Prop 3.5 for r=2, 3 ===")
    t_ZZ = estimate_t_K2(K2_ZZ, 2, n_samples=500, n_opt=10)
    print(f"t(Z x Z) estimated = {t_ZZ:.12f} (exact = 1.0, err = {abs(t_ZZ - 1.0):.2e})")

    for r in [2, 3]:
        D2 = comb(r + 1, 2)
        worst_ratio = 0.0
        for trial in range(10):
            A = rng.normal(size=(D2, D2)) + 1j * rng.normal(size=(D2, D2))
            M = 0.5 * (A + A.conj().T)
            M /= np.linalg.norm(M, 2)
            tM = estimate_t_K2(M, r, n_samples=1500, n_opt=10)
            hM = max_symbol(M, r, n_samples=1500, n_opt=10)
            for N in [2, 3, 4, 5]:
                MN = lift_two_body(M, r, N)
                lmax = float(np.linalg.eigvalsh(MN)[-1])
                gap = lmax - hM
                bound = tM / (N - 1)
                ratio = gap / bound if bound > 1e-12 else 0.0
                worst_ratio = max(worst_ratio, ratio)
                assert gap <= bound + 1e-4, f"VIOLATION! r={r}, trial={trial}, N={N}: gap={gap}, bound={bound}"
        print(f"r={r} (10 random M, N=2..5): max ratio (lambda_max - h(M)) / (t(M)/(N-1)) = {worst_ratio:.6f} (must be <= 1)")
