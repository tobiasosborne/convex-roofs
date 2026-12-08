"""Probe 01: QFI exact optimal witness, L_2^pol vs Wigner-Yanase skew information,
and the N-boson climb L_N^pol(Var_X; rho) for N = 2..32 on a qubit.

Command: bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_01_qfi_bosons.py
"""
import numpy as np
from scipy.linalg import eigh, sqrtm
from scipy.optimize import minimize

def qfi_and_witness(rho, A):
    """Return F_Q(rho, A)/4, exact optimal witness W_* = -L^2/4 - i[A,L]/2,
    SLD L, M = A - i L/2, and Yu's optimal ensemble."""
    vals, vecs = eigh(rho)
    A_eig = vecs.conj().T @ A @ vecs
    r = len(vals)
    L_eig = np.zeros((r, r), dtype=complex)
    for i in range(r):
        for j in range(r):
            if vals[i] + vals[j] > 1e-15:
                L_eig[i, j] = -2j * (vals[j] - vals[i]) * A_eig[i, j] / (vals[i] + vals[j])
    L = vecs @ L_eig @ vecs.conj().T
    W_star = -0.25 * (L @ L) + 0.5j * (A @ L - L @ A)
    W_star = 0.5 * (W_star + W_star.conj().T)
    M = A - 0.5j * L
    fq4 = 0.25 * float(np.real(np.trace(rho @ L @ L)))
    # Yu's ensemble from Hermitian Y_H = rho^{-1/2} M rho^{1/2}
    s_inv = np.diag(1.0 / np.sqrt(vals))
    s_pos = np.diag(np.sqrt(vals))
    YH_eig = s_inv @ (vecs.conj().T @ M @ vecs) @ s_pos
    YH_eig = 0.5 * (YH_eig + YH_eig.conj().T)
    alphas, U = eigh(YH_eig)
    # Atoms: |U_k> = rho^{1/2} vecs @ U[:,k] / sqrt(u_k)
    atoms = []
    weights = []
    for k in range(r):
        v = vecs @ (np.sqrt(vals) * U[:, k])
        uk = float(np.real(np.vdot(v, v)))
        atoms.append(v / np.sqrt(uk))
        weights.append(uk)
    return fq4, W_star, L, M, weights, atoms, alphas

def wigner_yanase(rho, A):
    srho = sqrtm(rho)
    return float(np.real(np.trace(rho @ A @ A) - np.trace(srho @ A @ srho @ A)))

def qubit_LN_pol_VarX(p, N):
    """Exact L_N^pol(Var_X; diag(p, 1-p)) on Sym^N(C^2) via dual optimization.
    Var_X(z) = 1 - <z|X|z>^2.
    On Sym^N(C^2), basis |n> = |0>^{N-n} |1>^n (symmetrized), n=0..N:
      dGamma(X) |n> = sqrt(n(N-n+1)) |n-1> + sqrt((n+1)(N-n)) |n+1>
      H_N = I - (dGamma(X)^2 - N*I) / (N*(N-1))   [check: <z;N|dG(X)^2|z;N> = N(N-1)<X>^2 + N<X^2>]
    Wait: <z;N| (dG(X)^2 - N*I) |z;N> = N(N-1) <z|X|z>^2 since X^2 = I!
    So H_N = I - (dG(X)^2 - N*I)/(N*(N-1)) = (N^2*I - dG(X)^2)/(N*(N-1))!
    Wait: check that! On |z;N>, <H_N> = 1 - <X>^2 = Var_X(z)! Exact!
    By Z-flip symmetry? Wait: rho = diag(p, 1-p) commutes with Z, and X -> -X under Z,
    so by symmetry W = b * Z!
    Let's verify both with W = b*Z and general W = bx*X + by*Y + bz*Z!
    """
    n = np.arange(N + 1, dtype=float)
    off = np.sqrt((n[:-1] + 1.0) * (N - n[:-1]))
    dGX = np.diag(off, 1) + np.diag(off, -1)
    dGZ = np.diag(N - 2.0 * n)
    HN = (N * N * np.eye(N + 1) - dGX @ dGX) / (N * (N - 1))
    # Verify on a random pure state |z;N>
    theta = 0.73
    z0, z1 = np.cos(theta / 2), np.sin(theta / 2)
    from math import lgamma
    psiN = np.array([np.exp(0.5 * (lgamma(N + 1) - lgamma(k + 1) - lgamma(N - k + 1))) * (z0 ** (N - k)) * (z1 ** k) for k in range(N + 1)])
    sym_val = float(psiN @ HN @ psiN)
    exact_var = 1.0 - (2 * z0 * z1) ** 2
    assert abs(sym_val - exact_var) < 1e-12, f"Mismatch: {sym_val} vs {exact_var}"

    # Dual: max_b { b*(2p - 1) + lambda_min(HN - b * dGZ / N) }
    s = 2.0 * p - 1.0
    def neg_dual(b):
        M = HN - (b[0] / N) * dGZ
        return -(b[0] * s + float(np.linalg.eigvalsh(M)[0]))

    res = minimize(neg_dual, [0.0], method='Nelder-Mead', options={'xatol': 1e-13, 'fatol': 1e-14})
    # Refine with 1D golden/brent around optimum
    from scipy.optimize import minimize_scalar
    res2 = minimize_scalar(lambda b: neg_dual([b]), bounds=(res.x[0] - 2.0, res.x[0] + 2.0), method='bounded', options={'xatol': 1e-13})
    return -res2.fun, res2.x

print("=== Part 1: Exact QFI Witness Verification (20 random states, r=2..5) ===")
rng = np.random.default_rng(2026)
max_tr_err = 0.0
max_atom_err = 0.0
max_reconst_err = 0.0
for r in [2, 3, 4, 5]:
    for trial in range(5):
        G = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
        rho = G @ G.conj().T
        rho /= np.trace(rho)
        B = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
        A = 0.5 * (B + B.conj().T)
        fq4, W_star, L, M, weights, atoms, alphas = qfi_and_witness(rho, A)
        tr_err = abs(float(np.real(np.trace(W_star @ rho))) - fq4)
        max_tr_err = max(max_tr_err, tr_err)
        rho_rec = sum(w * np.outer(v, v.conj()) for w, v in zip(weights, atoms))
        max_reconst_err = max(max_reconst_err, float(np.linalg.norm(rho_rec - rho)))
        for v in atoms:
            eA = float(np.real(np.vdot(v, A @ v)))
            varA = float(np.real(np.vdot(v, A @ A @ v))) - eA ** 2
            gW = varA - float(np.real(np.vdot(v, W_star @ v)))
            sq = float(np.linalg.norm((M - eA * np.eye(r)) @ v) ** 2)
            max_atom_err = max(max_atom_err, abs(gW), abs(gW - sq))
        # Random pure states: verify g_{W_*}(P) == ||(M - <A>_P)psi||^2 >= 0
        for _ in range(20):
            u = rng.standard_normal(r) + 1j * rng.standard_normal(r)
            u /= np.linalg.norm(u)
            eA = float(np.real(np.vdot(u, A @ u)))
            varA = float(np.real(np.vdot(u, A @ A @ u))) - eA ** 2
            gW = varA - float(np.real(np.vdot(u, W_star @ u)))
            sq = float(np.linalg.norm((M - eA * np.eye(r)) @ u) ** 2)
            assert abs(gW - sq) < 1e-12 and gW >= -1e-13
print(f"Max |Tr(W_* rho) - F_Q/4|: {max_tr_err:.3e}")
print(f"Max |g_{{W_*}}(atom)| & identity err: {max_atom_err:.3e}")
print(f"Max ensemble reconstruction err: {max_reconst_err:.3e}")

print("\n=== Part 2: N-boson climb L_N^pol(Var_X; diag(p, 1-p)) for p = 0.8 ===")
p = 0.8
fq4_exact = (2 * p - 1) ** 2
iwy_exact = (np.sqrt(p) - np.sqrt(1 - p)) ** 2
print(f"Exact I_WY = {iwy_exact:.12f}, Exact F_Q/4 = {fq4_exact:.12f}")
print(f"{'N':>4s} {'L_N^pol':>14s} {'gap (FQ/4 - LN)':>16s} {'N * gap':>12s} {'b_opt':>12s}")
for N in [2, 3, 4, 5, 6, 8, 12, 16, 24, 32, 64, 128]:
    ln, bopt = qubit_LN_pol_VarX(p, N)
    gap = fq4_exact - ln
    print(f"{N:4d} {ln:14.10f} {gap:16.10e} {N * gap:12.6f} {bopt:12.6f}")
