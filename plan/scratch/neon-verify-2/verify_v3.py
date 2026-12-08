"""Verify V3: astra-symplectic Statement 8.
Question: On V = A x B (two qubits, a=b=2), check by exact matrix computation
on Sym^N(A x B) for N=1,2,3,4 that Pr(lambda) = d_lambda / D_N and
T_N(S)|_{Q_lambda} = E[S | lambda] * I, and compare with M_N|_{Q_lambda}.
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-2/verify_v3.py
"""
from math import comb, factorial, log, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import entr, roots_legendre


def h2_bits(x):
    return (entr(x) + entr(1.0 - x)) / log(2.0)


def occupation_basis(N):
    """All 4-tuples (n00, n01, n10, n11) summing to N."""
    basis = []
    for n00 in range(N + 1):
        for n01 in range(N - n00 + 1):
            for n10 in range(N - n00 - n01 + 1):
                n11 = N - n00 - n01 - n10
                basis.append((n00, n01, n10, n11))
    return basis


def build_alice_spin_sq(N, basis):
    """Build J_A^2 = J_x^2 + J_y^2 + J_z^2 on Sym^N(C^2 x C^2) in occupation basis.
    Modes: 0=|00>, 1=|01>, 2=|10>, 3=|11>.
    Alice spin-1/2 operators:
      J_z = 1/2 (n00 + n01 - n10 - n11)
      J_+ = a_00^dag a_10 + a_01^dag a_11
      J_- = J_+^dag
      J_A^2 = J_z^2 + 1/2 (J_+ J_- + J_- J_+).
    """
    idx = {b: i for i, b in enumerate(basis)}
    D = len(basis)
    Jz = np.zeros((D, D), dtype=float)
    Jp = np.zeros((D, D), dtype=float)
    for i, (n00, n01, n10, n11) in enumerate(basis):
        Jz[i, i] = 0.5 * (n00 + n01 - n10 - n11)
        if n10 > 0:
            j = idx[(n00 + 1, n01, n10 - 1, n11)]
            Jp[j, i] += sqrt((n00 + 1) * n10)
        if n11 > 0:
            j = idx[(n00, n01 + 1, n10, n11 - 1)]
            Jp[j, i] += sqrt((n01 + 1) * n11)
    Jm = Jp.T
    J2 = Jz @ Jz + 0.5 * (Jp @ Jm + Jm @ Jp)
    return J2


def condensate_vec(z, N, basis, norm_factors):
    """Normalized condensate |z; N> in occupation basis of Sym^N(C^4)."""
    # <n00,n01,n10,n11 | z; N> = sqrt(N! / (n00! n01! n10! n11!)) * z0^n00 z1^n01 z2^n10 z3^n11
    n_arr = np.array(basis)  # (D, 4)
    # Vectorized over batch of z of shape (M, 4)
    # returns (M, D)
    out = np.ones((z.shape[0], len(basis)), dtype=np.complex128)
    for m in range(4):
        out *= z[:, m:m+1] ** n_arr[None, :, m]
    out *= norm_factors[None, :]
    return out


def su2_design_quadrature(N):
    """Exact quadrature on SU(2) integrating polynomials of degree <= (N, N) in U, U*.
    Parametrize U = diag(e^{i a}, e^{-i a}) [[cos(b/2), -sin(b/2)], [sin(b/2), cos(b/2)]] diag(e^{i c}, e^{-i c})
    Haar measure: (da / 2pi) (dc / 2pi) (1/2 d(cos b)) for a, c in [0, 2pi), cos b in [-1, 1].
    Degree in e^{+-i a}, e^{+-i c} is at most 2N -> 2N+1 uniform points exact.
    Degree in cos b is at most N -> N+1 Gauss-Legendre points exact.
    """
    m_ang = 2 * N + 1
    m_b = N + 1
    angs = np.linspace(0.0, 2.0 * np.pi, m_ang, endpoint=False)
    cb, wb = roots_legendre(m_b)
    wb = wb / 2.0  # normalized on [-1, 1]
    cos_half = np.sqrt(0.5 * (1.0 + cb))
    sin_half = np.sqrt(0.5 * (1.0 - cb))

    Us = []
    ws = []
    w_ang = 1.0 / (m_ang * m_ang)
    for a in angs:
        ea = np.exp(1j * a)
        ema = np.exp(-1j * a)
        for c in angs:
            ec = np.exp(1j * c)
            emc = np.exp(-1j * c)
            for k in range(m_b):
                ch, sh = cos_half[k], sin_half[k]
                U = np.array([
                    [ea * ch * ec, -ea * sh * emc],
                    [ema * sh * ec, ema * ch * emc],
                ], dtype=np.complex128)
                Us.append(U)
                ws.append(w_ang * wb[k])
    return np.array(Us), np.array(ws)


def exact_schur_integrals(N):
    """Analytic 1D quadrature over Schmidt spectrum 6(1-2x)^2 dx for Pr(lambda) and E[S|lambda]."""
    results = {}
    for j in range(N // 2 + 1):
        f_lam = comb(N, j) - (comb(N, j - 1) if j > 0 else 0)
        deg = N - 2 * j

        def joint(x):
            y = 1.0 - x
            schur = (x * y)**j * sum(x**k * y**(deg - k) for k in range(deg + 1))
            return 6.0 * (1.0 - 2.0 * x)**2 * f_lam * schur

        pr_lam, _ = quad(joint, 0.0, 0.5, epsabs=1e-14, epsrel=1e-13)
        es_joint, _ = quad(lambda x: h2_bits(x) * joint(x), 0.0, 0.5, epsabs=1e-14, epsrel=1e-13)
        results[j] = (f_lam, pr_lam, es_joint / pr_lam)
    return results


def verify_N(N):
    basis = occupation_basis(N)
    D_N = len(basis)
    assert D_N == comb(N + 3, 3)
    norm_factors = np.array([
        sqrt(factorial(N) / (factorial(n00) * factorial(n01) * factorial(n10) * factorial(n11)))
        for n00, n01, n10, n11 in basis
    ])

    # Build Q_lambda from total Alice spin J_A^2
    J2 = build_alice_spin_sq(N, basis)
    evals, evecs = np.linalg.eigh(J2)
    Q_sectors = {}
    for j in range(N // 2 + 1):
        J = 0.5 * N - j
        target = J * (J + 1.0)
        mask = np.abs(evals - target) < 1e-9
        V = evecs[:, mask]
        Q = V @ V.T
        d_lam = int(np.sum(mask))
        assert d_lam == (N - 2 * j + 1)**2, f"Sector dim mismatch: {d_lam} vs {(N-2*j+1)**2}"
        Q_sectors[j] = (d_lam, Q)

    # Exact U(2) x U(2) quadrature + high-order Gauss-Legendre in x in [0, 1/2]
    Us, ws = su2_design_quadrature(N)
    # Build (U x V) on C^4 via factorized average:
    # First average over x using 48-point Gauss-Legendre on [0, 0.5] (sufficient since integrand
    # in x is 6(1-2x)^2 * poly_2N(sqrt(x), sqrt(1-x)) * h2(x); use 64 points with t = sqrt(x) substitution
    # to eliminate the sqrt(x) endpoint singularity of h2(x) and sqrt(x)!)
    # Substitute x = u^2, u in [0, 1/sqrt(2)], dx = 2u du!
    # Wait: near u=0, h2(u^2) ~ u^2 log(1/u^2), smooth enough for 80-pt GL or split interval!
    # Better: use scipy quad-like composite GL on [0, 1/sqrt(2)] with geometric grading near 0!
    edges = [0.0, 1e-6, 1e-4, 1e-2, 0.1, 0.3, 1.0 / sqrt(2.0)]
    u_pts_all, u_wts_all = [], []
    gl_x, gl_w = roots_legendre(24)
    for a, b in zip(edges[:-1], edges[1:]):
        u_pts_all.append(0.5 * (b - a) * gl_x + 0.5 * (b + a))
        u_wts_all.append(0.5 * (b - a) * gl_w)
    u_pts = np.concatenate(u_pts_all)
    u_wts = np.concatenate(u_wts_all)
    x_pts = u_pts**2
    # dx * 6(1-2x)^2 = 2 u du * 6 (1 - 2 u^2)^2
    x_wts = u_wts * (2.0 * u_pts) * 6.0 * (1.0 - 2.0 * x_pts)**2
    assert abs(np.sum(x_wts) - 1.0) < 1e-14

    # Construct diagonal states z_diag(x) = [sqrt(1-x), 0, 0, sqrt(x)]
    # Instead of looping over all (U, V, x) = |Us|^2 * |x|, first compute the exact matrix
    # A_0 = int P_{z_diag(x)}^{x N} dx and A_S = int S(x) P_{z_diag(x)}^{x N} dx on Sym^N(C^4),
    # then twirl over U(2) x U(2) by exact matrix action!
    # Wait: to avoid even assuming twirling equals integral of P_{(UxV)z}^{x N},
    # for N=1,2,3 let's do the DIRECT sum over (U, V) on the pre-integrated x-matrix (which is
    # algebraically identical by linearity of matrix multiplication:
    # sum_{U,V} w_U w_V R(U,V) (sum_x w_x f(x) |z_x;N><z_x;N|) R(U,V)^dag
    # = sum_{U,V,x} w_U w_V w_x f(x) |(UxV)z_x; N><(UxV)z_x; N|)!
    # Even better: compute R_A(U) and R_B(V) explicitly on Sym^N(C^4) as D_N x D_N matrices,
    # apply U-average first, then V-average! That is O(|Us| * D_N^3) instead of O(|Us|^2 * D_N^2)!
    # Let's build R_A(U) and R_B(V) on Sym^N(C^4) directly from single-particle action!

    def build_sym_rep(W4):
        """Given 4x4 unitary W4 on C^4, compute its exact D_N x D_N matrix on Sym^N(C^4)."""
        # Use polynomial coefficients or direct action on basis?
        # Simplest exact method: action of W4^{x N} on Sym^N(C^4) via recursion from N=1!
        # Even simpler: evaluate W4 @ z on a Vandermonde-free set? No, direct multinomial expansion
        # or represent Sym^N(C^4) inside (C^4)^{x N}? For N=4, 4^4 = 256! TINY!
        # Let's embed Sym^N(C^4) directly into (C^4)^{x N} via isometry E of shape (4^N, D_N)!
        pass

    # Build isometry E: Sym^N(C^4) -> (C^4)^{x N} (for N <= 4, 4^N <= 256!)
    dim_full = 4**N
    E = np.zeros((dim_full, D_N), dtype=np.complex128)
    idx_map = {b: i for i, b in enumerate(basis)}
    for flat in range(dim_full):
        # decode base-4 digits
        digits = []
        tmp = flat
        for _ in range(N):
            digits.append(tmp % 4)
            tmp //= 4
        counts = [0, 0, 0, 0]
        for d in digits:
            counts[d] += 1
        col = idx_map[tuple(counts)]
        # number of permutations with these counts is N! / prod(n_i!) = norm_factors[col]^2
        E[flat, col] = 1.0 / norm_factors[col]
    assert np.linalg.norm(E.conj().T @ E - np.eye(D_N)) < 1e-13

    # Build A_0 = int P_{z_diag}^{x N} dmu(x) and A_S = int h2(x) P_{z_diag}^{x N} dmu(x)
    z_diag = np.zeros((len(x_pts), 4), dtype=np.complex128)
    z_diag[:, 0] = np.sqrt(1.0 - x_pts)
    z_diag[:, 3] = np.sqrt(x_pts)
    vecs = condensate_vec(z_diag, N, basis, norm_factors)  # (M_x, D_N)
    S_vals = h2_bits(x_pts)
    A_0 = np.einsum('m,mi,mj->ij', x_wts, vecs, vecs.conj())
    A_S = np.einsum('m,mi,mj->ij', x_wts * S_vals, vecs, vecs.conj())

    # Apply exact U(2) twirl on Alice, then exact U(2) twirl on Bob!
    def kron_power(M, n):
        res = np.array([[1.0 + 0j]])
        for _ in range(n):
            res = np.kron(res, M)
        return res

    I2 = np.eye(2, dtype=np.complex128)
    # Step 1: average over U in SU(2) acting on Alice (U x I2)
    B_0 = np.zeros((D_N, D_N), dtype=np.complex128)
    B_S = np.zeros((D_N, D_N), dtype=np.complex128)
    for U, w in zip(Us, ws):
        W4 = np.kron(U, I2)
        R = E.conj().T @ kron_power(W4, N) @ E
        B_0 += w * (R @ A_0 @ R.conj().T)
        B_S += w * (R @ A_S @ R.conj().T)

    # Step 2: average over V in SU(2) acting on Bob (I2 x V)
    rho_avg = np.zeros((D_N, D_N), dtype=np.complex128)
    T_S = np.zeros((D_N, D_N), dtype=np.complex128)
    for V, w in zip(Us, ws):
        W4 = np.kron(I2, V)
        R = E.conj().T @ kron_power(W4, N) @ E
        rho_avg += w * (R @ B_0 @ R.conj().T)
        T_S += w * (R @ B_S @ R.conj().T)
    T_S *= D_N

    # Check 1: int P_z^{x N} dnu = I / D_N
    iso_err = np.linalg.norm(rho_avg - np.eye(D_N) / D_N)

    # Check 2: Pr(lambda) = Tr(Q_lambda rho_avg) == d_lambda / D_N
    # Check 3: T_N(S) == sum_lambda E[S | lambda] Q_lambda
    schur_ex = exact_schur_integrals(N)
    T_S_pred = np.zeros((D_N, D_N), dtype=np.complex128)
    max_pr_err = 0.0
    max_sector_es_err = 0.0
    print(f"\n--- Two qubits, N={N} (D_N={D_N}) ---")
    print(f"  ||int P^{{xN}} dnu - I/D_N||_F = {iso_err:.2e}")
    for j in range(N // 2 + 1):
        d_lam, Q = Q_sectors[j]
        f_lam, pr_quad, es_quad = schur_ex[j]
        pr_mat = float(np.real(np.trace(Q @ rho_avg)))
        pr_pred = d_lam / D_N
        max_pr_err = max(max_pr_err, abs(pr_mat - pr_pred), abs(pr_quad - pr_pred))
        es_mat = float(np.real(np.trace(Q @ T_S)) / d_lam)
        max_sector_es_err = max(max_sector_es_err, abs(es_mat - es_quad))
        T_S_pred += es_quad * Q
        m_energy = np.log2(f_lam) / N
        print(f"  lambda=({N-j},{j}): d_lam={d_lam:2d}, Pr_mat={pr_mat:.10f}, d/D_N={pr_pred:.10f}, "
              f"E[S|lam]={es_quad:.10f}, M_N={m_energy:.10f}")

    op_err = float(np.linalg.norm(T_S - T_S_pred, ord=2))
    print(f"  ||T_N(S) - sum_lam E[S|lam] Q_lam||_op = {op_err:.2e}, max_pr_err={max_pr_err:.2e}")
    assert iso_err < 1e-12
    assert max_pr_err < 1e-12
    assert op_err < 1e-11
    return iso_err, max_pr_err, op_err


if __name__ == "__main__":
    print("=== V3: Exact matrix verification of Statement 8 on Sym^N(C^2 x C^2) ===")
    for N in (1, 2, 3, 4):
        verify_N(N)
    print("\nALL V3 CHECKS PASSED.")
