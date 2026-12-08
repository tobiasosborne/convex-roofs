"""Probe: Compare L_2^pol(Var_A; rho) on Sym^2 V and V \otimes V against
Wigner-Yanase skew information I_WY(rho, A) and QFI/4 = F_Q(rho, A)/4.

Command: bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_qfi_wy.py
"""
import numpy as np
from scipy.linalg import eigh, sqrtm
from scipy.optimize import minimize

def sym2_basis(r):
    """Isometry S: Sym^2(C^r) -> C^r \otimes C^r."""
    cols = []
    for i in range(r):
        for j in range(i, r):
            v = np.zeros((r, r), dtype=complex)
            if i == j:
                v[i, i] = 1.0
            else:
                v[i, j] = 1.0 / np.sqrt(2.0)
                v[j, i] = 1.0 / np.sqrt(2.0)
            cols.append(v.reshape(-1))
    return np.column_stack(cols)

def wigner_yanase(rho, A):
    srho = sqrtm(rho)
    return float(np.real(np.trace(rho @ A @ A) - np.trace(srho @ A @ srho @ A)))

def qfi_quarter(rho, A):
    vals, vecs = eigh(rho)
    A_eig = vecs.conj().T @ A @ vecs
    val = 0.0
    for i in range(len(vals)):
        for j in range(len(vals)):
            if vals[i] + vals[j] > 1e-15:
                val += 0.5 * ((vals[i] - vals[j])**2 / (vals[i] + vals[j])) * abs(A_eig[i, j])**2
    return float(val)

def dual_L2_pol(rho, A, sym=True):
    """Solve max_W { Tr(W rho) + lambda_min(K_A - (W\otimes I + I\otimes W)/2) }."""
    r = rho.shape[0]
    I = np.eye(r, dtype=complex)
    KA = 0.5 * (np.kron(A @ A, I) + np.kron(I, A @ A)) - np.kron(A, A)
    if sym:
        S = sym2_basis(r)
        KA_sub = S.conj().T @ KA @ S
    else:
        S = None
        KA_sub = KA

    # Real basis of traceless Hermitians
    basis = []
    for i in range(r - 1):
        H = np.zeros((r, r), dtype=complex)
        H[i, i] = 1.0
        H[r - 1, r - 1] = -1.0
        basis.append(H)
    for i in range(r):
        for j in range(i + 1, r):
            H = np.zeros((r, r), dtype=complex)
            H[i, j] = 1.0; H[j, i] = 1.0
            basis.append(H)
            H2 = np.zeros((r, r), dtype=complex)
            H2[i, j] = -1j; H2[j, i] = 1j
            basis.append(H2)

    lifts = []
    rho_dots = []
    for H in basis:
        L = 0.5 * (np.kron(H, I) + np.kron(I, H))
        if sym:
            L = S.conj().T @ L @ S
        lifts.append(L)
        rho_dots.append(float(np.real(np.trace(H @ rho))))

    # Smooth log-sum-exp approximation refined with Powell/Nelder-Mead/BFGS
    def neg_dual(x):
        M = KA_sub.copy()
        for xi, Li in zip(x, lifts):
            M -= xi * Li
        lam = eigvalsh_min(M)
        return -(np.dot(x, rho_dots) + lam)

    def eigvalsh_min(M):
        return float(np.linalg.eigvalsh(M)[0])

    # First smooth optimization with decreasing tau, then Powell
    x = np.zeros(len(basis))
    for tau in [1e-1, 1e-2, 1e-3, 1e-4, 1e-5]:
        def smooth_obj(xv):
            M = KA_sub.copy()
            for xi, Li in zip(xv, lifts):
                M -= xi * Li
            evals, evecs = np.linalg.eigh(M)
            m0 = evals[0]
            ex = np.exp(-(evals - m0) / tau)
            Z = np.sum(ex)
            probs = ex / Z
            val = -(np.dot(xv, rho_dots) + m0 - tau * np.log(Z))
            # gradient
            Gamma = (evecs * probs) @ evecs.conj().T
            grad = np.array([float(np.real(np.trace(Li @ Gamma))) - rd for Li, rd in zip(lifts, rho_dots)])
            return val, grad
        res = minimize(smooth_obj, x, jac=True, method='BFGS', options={'gtol': 1e-11, 'maxiter': 500})
        x = res.x
    return -neg_dual(x)

rng = np.random.default_rng(42)
print(f"{'case':22s} {'r':>2s} {'L2_full':>12s} {'L2_sym':>12s} {'I_WY':>12s} {'QFI/4':>12s} {'L2sym-IWY':>12s}")
for label, r, real_only in [
    ("qubit-real", 2, True),
    ("qubit-complex", 2, False),
    ("qutrit-real-1", 3, True),
    ("qutrit-real-2", 3, True),
    ("qutrit-complex-1", 3, False),
    ("qutrit-complex-2", 3, False),
    ("ququart-real", 4, True),
    ("ququart-complex", 4, False),
]:
    if real_only:
        G = rng.standard_normal((r, r))
        rho = G @ G.T
        rho /= np.trace(rho)
        B = rng.standard_normal((r, r))
        A = 0.5 * (B + B.T)
    else:
        G = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
        rho = G @ G.conj().T
        rho /= np.trace(rho)
        B = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
        A = 0.5 * (B + B.conj().T)
    l2_full = dual_L2_pol(rho, A, sym=False)
    l2_sym = dual_L2_pol(rho, A, sym=True)
    wy = wigner_yanase(rho, A)
    qfi = qfi_quarter(rho, A)
    print(f"{label:22s} {r:2d} {l2_full:12.8f} {l2_sym:12.8f} {wy:12.8f} {qfi:12.8f} {l2_sym - wy:12.3e}")
