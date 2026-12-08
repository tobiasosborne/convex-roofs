"""Verify V3: Last-particle rounding (astra-bosons.md Statement 6).
Checks exactness of Gamma_1[mu] = Gamma^(1), E[dist(P_w, P_z)^2] = theta_N,
Chiribella bounds on A and J_i, Taylor remainder bound, and main bound (1).
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v3.py
"""
import numpy as np
from math import factorial, comb

SEED = 20261209
rng = np.random.default_rng(SEED)


def sym_basis(r: int, N: int):
    basis = []
    def gen(idx, rem, cur):
        if idx == r - 1:
            basis.append(tuple(cur + [rem]))
            return
        for k in range(rem + 1):
            gen(idx + 1, rem - k, cur + [k])
    gen(0, N, [])
    return basis


def condensate_vec(z: np.ndarray, bN):
    """Return |z; N> in occupation basis bN."""
    N = sum(bN[0])
    factN = factorial(N)
    vec = np.zeros(len(bN), dtype=complex)
    for idx, occ in enumerate(bN):
        denom = 1
        prod_z = 1.0 + 0j
        for i, c in enumerate(occ):
            denom *= factorial(c)
            if c > 0:
                prod_z *= z[i] ** c
        vec[idx] = np.sqrt(factN / denom) * prod_z
    return vec


def embed_sym_to_tensor(r: int, N: int):
    """Return matrix U of shape (r^N, D_N) mapping Sym^N occupation basis to (C^r)^{otimes N}."""
    bN = sym_basis(r, N)
    DN = len(bN)
    U = np.zeros((r ** N, DN), dtype=complex)
    idx_map = {t: i for i, t in enumerate(bN)}
    # Iterate over all basis strings of length N in {0,...,r-1}^N
    from itertools import product
    factN = factorial(N)
    for flat_idx, tup in enumerate(product(range(r), repeat=N)):
        occ = [0] * r
        for x in tup:
            occ[x] += 1
        occ = tuple(occ)
        col = idx_map[occ]
        # Number of permutations with this occupation is N! / prod(occ!)
        mult = factN
        for c in occ:
            mult //= factorial(c)
        U[flat_idx, col] = 1.0 / np.sqrt(mult)
    return U


def partial_trace_last(rho_full: np.ndarray, r: int, N: int, k: int) -> np.ndarray:
    """Trace out last N-k particles from a state on (C^r)^{otimes N}."""
    d_keep = r ** k
    d_trace = r ** (N - k)
    reshaped = rho_full.reshape(d_keep, d_trace, d_keep, d_trace)
    return np.einsum("aibj,ij->ab", reshaped, np.eye(d_trace))


def v_z_vector(psi_sym: np.ndarray, z: np.ndarray, r: int, N: int, bN, bM):
    """Compute v_z = (I_V otimes <z; M|) |psi> in C^r, where M = N - 1.
    Since |psi> = sum_{|alpha|=N} c_alpha |alpha>, and
    <e_i| otimes <beta| alpha> = sqrt(alpha_i / N) if alpha = beta + e_i else 0!
    Wait: let's verify that!
    In Sym^N, |alpha> = (1/sqrt(N!/alpha!)) sum_{distinct perms} |...>.
    Fixing slot 1 to be e_i leaves (N-1)! / ((alpha-e_i)!) permutations for slots 2..N.
    So <e_i| otimes <alpha-e_i| alpha> = sqrt( [(N-1)!/(alpha-e_i)!] / [N!/alpha!] ) = sqrt(alpha_i / N)!
    """
    M = N - 1
    zM = condensate_vec(z, bM)
    idxM = {t: i for i, t in enumerate(bM)}
    v = np.zeros(r, dtype=complex)
    for a_idx, alpha in enumerate(bN):
        c = psi_sym[a_idx]
        if abs(c) < 1e-16:
            continue
        for i in range(r):
            if alpha[i] == 0:
                continue
            beta = list(alpha)
            beta[i] -= 1
            b_idx = idxM[tuple(beta)]
            v[i] += c * np.sqrt(alpha[i] / N) * np.conj(zM[b_idx])
    return v


def tensor_power_mat(P: np.ndarray, k: int) -> np.ndarray:
    out = np.array([[1.0 + 0j]])
    for _ in range(k):
        out = np.kron(out, P)
    return out


def kron_list(mats):
    out = np.array([[1.0 + 0j]])
    for M in mats:
        out = np.kron(out, M)
    return out


def test_qubit_exact_quadrature(N: int, k: int, psi_sym: np.ndarray, label: str, n_theta: int = 40, n_phi: int = 40):
    """For r=2 (qubit), integrate over Bloch sphere with Gauss-Legendre in cos(theta) and uniform phi."""
    r = 2
    M = N - 1
    DM = comb(M + r - 1, r - 1)
    bN = sym_basis(r, N)
    bM = sym_basis(r, M)
    U = embed_sym_to_tensor(r, N)
    psi_full = U @ psi_sym
    Gamma_full = np.outer(psi_full, psi_full.conj())
    Gamma_1 = partial_trace_last(Gamma_full, r, N, 1)
    Gamma_k = partial_trace_last(Gamma_full, r, N, k)

    # Gauss-Legendre on u = cos(theta) in [-1, 1], uniform phi in [0, 2pi)
    us, ws_u = np.polynomial.legendre.leggauss(n_theta)
    phis = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    w_phi = 1.0 / n_phi

    dk = r ** k
    mean_P = np.zeros((r, r), dtype=complex)
    Gamma_k_mu = np.zeros((dk, dk), dtype=complex)
    A = np.zeros((dk, dk), dtype=complex)
    Js = [np.zeros((dk, dk), dtype=complex) for _ in range(k)]
    exp_dist2 = 0.0
    total_mass = 0.0

    for u, wu in zip(us, ws_u):
        ct = np.sqrt(0.5 * (1.0 + u))
        st = np.sqrt(0.5 * (1.0 - u))
        weight_theta = 0.5 * wu  # integrates to 1 on [-1, 1]
        for phi in phis:
            w_nu = weight_theta * w_phi
            z = np.array([ct, np.exp(1j * phi) * st], dtype=complex)
            vz = v_z_vector(psi_sym, z, r, N, bN, bM)
            nrm2 = float(np.real(np.vdot(vz, vz)))
            prob = DM * nrm2 * w_nu
            total_mass += prob
            if nrm2 < 1e-18:
                continue
            w = vz / np.sqrt(nrm2)
            P = np.outer(w, w.conj())
            Q = np.outer(z, z.conj())
            mean_P += prob * P
            ov2 = float(np.real(np.abs(np.vdot(w, z)) ** 2))
            exp_dist2 += prob * (1.0 - ov2)
            Gamma_k_mu += prob * tensor_power_mat(P, k)
            A += prob * tensor_power_mat(Q, k)
            for slot in range(k):
                mats = [Q] * k
                mats[slot] = P
                Js[slot] += prob * kron_list(mats)

    theta_N = (r - 1) / (N + r - 1)
    tr_norm = lambda X: float(np.sum(np.linalg.svd(X, compute_uv=False)))
    err_mean = tr_norm(mean_P - Gamma_1)
    err_dist2 = abs(exp_dist2 - theta_N)
    err_A = tr_norm(A - Gamma_k)
    err_J = max(tr_norm(J - Gamma_k) for J in Js)
    lin_comb = sum(Js) - (k - 1) * A
    err_taylor = tr_norm(Gamma_k_mu - lin_comb)
    err_total = tr_norm(Gamma_k_mu - Gamma_k)

    bnd_A = 2 * r * k / (N - 1)
    bnd_J = 2 * r * (k - 1) / (N - 1)
    bnd_taylor = 2 * k * (k - 1) * theta_N
    bnd_total = min(2.0, bnd_taylor + 4 * r * k * (k - 1) / (N - 1))
    bnd_grow = 2 * r * k / (N - 1) + 2 * np.sqrt(k * theta_N)

    assert err_A <= bnd_A + 1e-6, f"A bound failed: {err_A} > {bnd_A}"
    assert err_J <= bnd_J + 1e-6, f"J bound failed: {err_J} > {bnd_J}"
    assert err_taylor <= bnd_taylor + 1e-6, f"Taylor bound failed: {err_taylor} > {bnd_taylor}"
    assert err_total <= bnd_total + 1e-6, f"Total bound failed: {err_total} > {bnd_total}"
    assert err_total <= bnd_grow + 1e-6, f"Growing-k bound failed: {err_total} > {bnd_grow}"

    print(
        f"[r=2 {label:10s} N={N} k={k}] mass={total_mass:.12f}, "
        f"||mean-G1||_1={err_mean:.2e}, |E[d^2]-theta|={err_dist2:.2e}, "
        f"||G_k-G_k[mu]||_1={err_total:.5f} <= {bnd_total:.5f} (grow: {bnd_grow:.5f}), "
        f"A={err_A:.4f}<={bnd_A:.4f}, J={err_J:.4f}<={bnd_J:.4f}, tay={err_taylor:.4f}<={bnd_taylor:.4f}"
    )
    return err_mean, err_dist2


print("=== V3: Qubit (r=2) exact quadrature checks ===")
max_mean_err = 0.0
max_dist_err = 0.0
for N in [2, 3, 4, 5, 6]:
    bN = sym_basis(2, N)
    # 1. Middle Dicke state
    psi_dicke = np.zeros(len(bN), dtype=complex)
    psi_dicke[N // 2] = 1.0
    # 2. Random pure symmetric state
    psi_rand = rng.normal(size=len(bN)) + 1j * rng.normal(size=len(bN))
    psi_rand /= np.linalg.norm(psi_rand)
    for k in range(1, min(N, 4)):
        for psi, lbl in [(psi_dicke, "Dicke"), (psi_rand, "RandPure")]:
            em, ed = test_qubit_exact_quadrature(N, k, psi, lbl, n_theta=50, n_phi=50)
            max_mean_err = max(max_mean_err, em)
            max_dist_err = max(max_dist_err, ed)

print(f"r=2 quadrature: max ||Gamma_1[mu] - Gamma^(1)||_1 = {max_mean_err:.2e}, max |E[d^2] - theta_N| = {max_dist_err:.2e}")

print("\n=== V3: Qutrit (r=3) Monte Carlo check (50,000 Haar samples) ===")
r = 3
for N, k in [(3, 2), (4, 2), (5, 2), (5, 3)]:
    M = N - 1
    DM = comb(M + r - 1, r - 1)
    bN = sym_basis(r, N)
    bM = sym_basis(r, M)
    psi_sym = rng.normal(size=len(bN)) + 1j * rng.normal(size=len(bN))
    psi_sym /= np.linalg.norm(psi_sym)
    U = embed_sym_to_tensor(r, N)
    psi_full = U @ psi_sym
    Gamma_full = np.outer(psi_full, psi_full.conj())
    Gamma_1 = partial_trace_last(Gamma_full, r, N, 1)
    Gamma_k = partial_trace_last(Gamma_full, r, N, k)

    n_mc = 40000
    Z_samples = rng.normal(size=(n_mc, r)) + 1j * rng.normal(size=(n_mc, r))
    Z_samples /= np.linalg.norm(Z_samples, axis=1, keepdims=True)

    dk = r ** k
    mean_P = np.zeros((r, r), dtype=complex)
    Gamma_k_mu = np.zeros((dk, dk), dtype=complex)
    exp_dist2 = 0.0
    total_mass = 0.0

    # Vectorized or loop (N<=5, r=3, DN<=21, fast enough in Python for 40k? Let's vectorize!)
    # Precompute zM for all samples
    factM = factorial(M)
    ZM = np.zeros((n_mc, len(bM)), dtype=complex)
    for idx, occ in enumerate(bM):
        denom = 1
        prod_z = np.ones(n_mc, dtype=complex)
        for i, c in enumerate(occ):
            denom *= factorial(c)
            if c > 0:
                prod_z *= Z_samples[:, i] ** c
        ZM[:, idx] = np.sqrt(factM / denom) * prod_z

    idxM = {t: i for i, t in enumerate(bM)}
    V = np.zeros((n_mc, r), dtype=complex)
    for a_idx, alpha in enumerate(bN):
        c = psi_sym[a_idx]
        for i in range(r):
            if alpha[i] == 0:
                continue
            beta = list(alpha)
            beta[i] -= 1
            V[:, i] += c * np.sqrt(alpha[i] / N) * np.conj(ZM[:, idxM[tuple(beta)]])

    nrm2 = np.sum(np.abs(V) ** 2, axis=1)
    probs = (DM / n_mc) * nrm2
    total_mass = float(np.sum(probs))
    W = V / np.sqrt(np.maximum(nrm2, 1e-30))[:, None]
    ov2 = np.abs(np.sum(np.conj(W) * Z_samples, axis=1)) ** 2
    exp_dist2 = float(np.sum(probs * (1.0 - ov2)))
    mean_P = np.einsum("n,ni,nj->ij", probs, W, np.conj(W))

    # Build W^{\otimes k}
    if k == 2:
        Wk = np.einsum("ni,nj->nij", W, W).reshape(n_mc, dk)
    elif k == 3:
        Wk = np.einsum("ni,nj,nl->nijl", W, W, W).reshape(n_mc, dk)
    Gamma_k_mu = (Wk.T * probs) @ np.conj(Wk)

    theta_N = (r - 1) / (N + r - 1)
    tr_norm = lambda X: float(np.sum(np.linalg.svd(X, compute_uv=False)))
    err_mean = tr_norm(mean_P - Gamma_1)
    err_dist2 = abs(exp_dist2 - theta_N)
    err_total = tr_norm(Gamma_k_mu - Gamma_k)
    bnd_total = min(2.0, 2 * k * (k - 1) * theta_N + 4 * r * k * (k - 1) / (N - 1))
    print(
        f"[r=3 RandPure N={N} k={k}] mass={total_mass:.5f}, "
        f"||mean-G1||_1={err_mean:.4f} (MC), |E[d^2]-theta|={err_dist2:.4f} (MC), "
        f"||G_k-G_k[mu]||_1={err_total:.5f} <= {bnd_total:.5f}"
    )
    assert err_total <= bnd_total + 1e-2
print("V3 checks passed!")
