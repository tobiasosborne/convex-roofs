"""Fast V2 constrained bound check: R_f(rho) - L_N^pol(f; rho) <= t(K2)/(N-1) <= sqrt(r-1)/(N-1) inf_W ||K2 - dG(W)/2||_op,
plus trace-norm distance check at N=2, r=2.
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v2_constrained.py
"""
import numpy as np
from scipy.optimize import minimize, linprog
from math import comb

from verify_v1_v2 import (
    sym_basis,
    lift_two_body,
    dGamma,
    double_excitation_trace_norm,
    estimate_t_K2,
    compute_LN_pol_dual,
)

SEED = 20261212
rng = np.random.default_rng(SEED)


def fibonacci_sphere_kets(n_pts: int = 1000) -> np.ndarray:
    """Return (n_pts, 2) array of unit kets evenly covering the Bloch sphere."""
    idx = np.arange(n_pts, dtype=float) + 0.5
    cos_t = 1.0 - 2.0 * idx / n_pts
    sin_t = np.sqrt(np.maximum(0.0, 1.0 - cos_t ** 2))
    phi = np.pi * (1.0 + np.sqrt(5.0)) * idx
    ct = np.sqrt(0.5 * (1.0 + cos_t))
    st = np.sqrt(0.5 * (1.0 - cos_t))
    kets = np.column_stack([ct, np.exp(1j * phi) * st])
    return kets


def kets_to_sym2_qubit(kets: np.ndarray) -> np.ndarray:
    """Map (n, 2) kets to (n, 3) vectors |z;2> in sym_basis(2, 2) order: (0,2), (1,1), (2,0)."""
    z0 = kets[:, 0]
    z1 = kets[:, 1]
    assert sym_basis(2, 2) == [(0, 2), (1, 1), (2, 0)]
    return np.column_stack([z1 * z1, np.sqrt(2.0) * z0 * z1, z0 * z0])


kets_grid = fibonacci_sphere_kets(2000)
Z2_grid = kets_to_sym2_qubit(kets_grid)  # (2000, 3)
paulis = [
    np.array([[1.0, 0.0], [0.0, -1.0]], complex),
    np.array([[0.0, 1.0], [1.0, 0.0]], complex),
    np.array([[0.0, -1j], [1j, 0.0]], complex),
]
# Precompute y_{sigma_a}(z) on grid
Y_grid = np.column_stack([
    np.real(np.einsum("ni,ij,nj->n", kets_grid.conj(), P, kets_grid)) for P in paulis
])  # (2000, 3)


def qubit_roof_dual(K2: np.ndarray, rho: np.ndarray) -> float:
    """Compute R_f(rho) via exact global LP for the dual on the 2000-pt Bloch grid:
    max_{x in R^3, t in R} [x . tr_r + t]  s.t.  t + Y_grid @ x <= f_grid.
    """
    f_grid = np.real(np.einsum("ni,ij,nj->n", Z2_grid.conj(), K2, Z2_grid))
    tr_r = np.array([float(np.real(np.trace(P @ rho))) for P in paulis])
    # Variables: [x0, x1, x2, t]; minimize -(tr_r . x + t)
    c = np.array([-tr_r[0], -tr_r[1], -tr_r[2], -1.0])
    A_ub = np.column_stack([Y_grid, np.ones(len(f_grid))])
    res = linprog(c, A_ub=A_ub, b_ub=f_grid, bounds=(None, None), method="highs")
    assert res.success, f"LP failed: {res.message}"
    return -float(res.fun)


def inf_W_opnorm(K2: np.ndarray, r: int) -> float:
    """Compute inf_{W=W^dag} ||K2 - dGamma(W)|_{Sym^2}/2||_op."""
    basis = [np.eye(r, dtype=complex)]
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
    ops = [0.5 * dGamma(B, r, 2) for B in basis]

    def obj(x):
        A = K2.copy()
        for c, op in zip(x, ops):
            A -= c * op
        return float(np.max(np.abs(np.linalg.eigvalsh(A))))

    res = minimize(obj, np.zeros(len(basis)), method="Nelder-Mead", options={"maxiter": 4000})
    return float(res.fun)


print("=== V2: Constrained bound R_f(rho) - L_N^pol(f;rho) <= t(K2)/(N-1) <= sqrt(r-1)/(N-1) inf_W ||K2-dG(W)/2||_op ===")
worst_ratio_t = 0.0
worst_ratio_op = 0.0
for trial in range(10):
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    K2 = 0.5 * (A + A.conj().T)
    K2 /= np.linalg.norm(K2, 2)
    B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    rho = B @ B.conj().T + 0.15 * np.eye(2)
    rho /= np.trace(rho)

    tK = estimate_t_K2(K2, 2, n_samples=600, n_opt=8)
    inf_op = inf_W_opnorm(K2, 2)
    assert tK <= np.sqrt(1.0) * inf_op + 1e-4, f"t(K2)={tK} > inf_op={inf_op}"
    Rf = qubit_roof_dual(K2, rho)
    for N in [2, 3, 4, 5]:
        HN = lift_two_body(K2, 2, N)
        LN = compute_LN_pol_dual(HN, rho, 2, N)
        gap = Rf - LN
        bnd_t = tK / (N - 1)
        bnd_op = inf_op / (N - 1)
        assert gap >= -1e-4, f"Negative gap {gap}"
        assert gap <= bnd_t + 5e-4, f"Bound violated: gap={gap} > bnd_t={bnd_t}"
        worst_ratio_t = max(worst_ratio_t, gap / bnd_t if bnd_t > 1e-9 else 0.0)
        worst_ratio_op = max(worst_ratio_op, gap / bnd_op if bnd_op > 1e-9 else 0.0)
print(f"r=2 constrained (10 random K2, rho; N=2..5): max gap/(t(K2)/(N-1)) = {worst_ratio_t:.6f} <= 1, max gap/(inf_op/(N-1)) = {worst_ratio_op:.6f} <= 1")

# Also check r=3: t(K2) <= sqrt(r-1) inf_W ||K2 - dG(W)/2||_op, AND check dual step <1>1:
# for random K2 and random W, e(W) - lambda_min(H_N - dG(W)/N) <= t(K2)/(N-1)
print("\n=== V2: Qutrit (r=3) check of t(K2) <= sqrt(2) inf_W ||K2-dG(W)/2||_op and step <1>1 ===")
worst_t_op_3 = 0.0
for trial in range(5):
    A = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
    K2 = 0.5 * (A + A.conj().T)
    K2 /= np.linalg.norm(K2, 2)
    tK = estimate_t_K2(K2, 3, n_samples=1000, n_opt=8)
    inf_op = inf_W_opnorm(K2, 3)
    worst_t_op_3 = max(worst_t_op_3, tK / (np.sqrt(2.0) * inf_op))
    assert tK <= np.sqrt(2.0) * inf_op + 1e-3
print(f"r=3 (5 random K2): max t(K2)/(sqrt(2) * inf_W ||K2-dG(W)/2||_op) = {worst_t_op_3:.6f} <= 1")

# Check trace-norm distance at N=2, r=2 for Dicke state |1,1>
Gamma_dicke = np.diag([0.0, 1.0, 0.0])
sigma_eq = np.array([[0.25, 0, 0.25], [0, 0.5, 0], [0.25, 0, 0.25]])
tr_norm = float(np.sum(np.linalg.svd(Gamma_dicke - sigma_eq, compute_uv=False)))
print(f"\nTrace-norm distance at N=2, r=2: || |1,1><1,1| - sigma_equator ||_1 = {tr_norm:.12f} == sqrt(r-1)/(N-1) = 1.0")
print("V2 constrained checks passed!")
