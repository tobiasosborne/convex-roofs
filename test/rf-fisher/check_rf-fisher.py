"""Is the Fisher roof the least within-condensate noise, and what happens off the condensates?

Checks node rf-fisher in the smallest cases (qubit, qutrit, one rank-two qutrit):
  St.1  Var_{Gamma_N[mu]}(dG(A)/N) = Var_mu(y_A) + N^{-1} Tr(K_A Gamma_2[mu]), min = F_Q/4,
        range of the within term = [F_Q/4, Var_rho(A)];
  St.2  min over separable couplings (lower bound by the PPT relaxation) = F_Q/4,
        rho x rho is not a lift, the degenerate-X minimiser omega_*, and the entangled example;
  St.3  semidefinite level minima / maxima of the noise over all bosonic states, the bounds,
        strictness, the bo-gap values, and the negative eigenvalue of the field operator.
F_Q is computed independently from the SLD equation (least squares), not from rf-ratio.

From the repository root:
  bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher.py
Writes runs/rf-fisher/check_rf-fisher.txt.
"""

import itertools
import subprocess
import sys
from math import factorial, sqrt
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.linalg import sqrtm

SEEDS = (3101, 3102, 3103, 3104)      # random qubit, qubit, qutrit, qutrit
EXACT_TOL = 1e-10                      # identities evaluated in floating point
SDP_TOL = 1e-7                         # comparisons involving a Clarabel SDP value
STRICT = 1e-6                          # a gap counts as strict above this
N_LAWS = 2000                          # random laws for the range of St.1(c)
OUT = Path("runs/rf-fisher/check_rf-fisher.txt")
lines = []
fails = []


def log(s=""):
    print(s)
    lines.append(s)


def check(name, ok, detail=""):
    log(f"  [{'ok' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        fails.append(name)


# ---------------- linear algebra helpers ----------------
def gauss(rng, shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def rand_density(rng, d, rank=None):
    rank = d if rank is None else rank
    F = gauss(rng, (d, rank))
    R = F @ F.conj().T + (0.1 * np.eye(d) if rank == d else 0)
    return R / np.trace(R).real


def rand_herm(rng, d):
    H = gauss(rng, (d, d))
    return (H + H.conj().T) / 2


def haar(rng, m):
    q, r = np.linalg.qr(gauss(rng, (m, m)))
    return q * (np.diag(r) / abs(np.diag(r)))


def fq_sld(rho, A):
    """F_Q = Tr(rho L^2), L Hermitian solving (rho L + L rho)/2 = -i[A,rho] (least squares)."""
    d = rho.shape[0]
    I = np.eye(d)
    M = 0.5 * (np.kron(rho, I) + np.kron(I, rho.T))      # row-major vec(rho L + L rho)/2
    rhs = (-1j * (A @ rho - rho @ A)).reshape(-1)
    L = np.linalg.lstsq(M, rhs, rcond=None)[0].reshape(d, d)
    L = (L + L.conj().T) / 2
    return np.trace(rho @ L @ L).real, L


def support(rho, tol=1e-12):
    s, U = np.linalg.eigh(rho)
    keep = s > tol
    return s[keep], U[:, keep]


def var_ray(z, A):
    z = z / np.linalg.norm(z)
    m = (z.conj() @ A @ z).real
    return (z.conj() @ A @ A @ z).real - m * m, m


def rfratio_X(rho, A):
    """X on V (in the eigenbasis coordinates of rho's support) solving rho X + X rho = 2 sqrt(rho) A_V sqrt(rho)."""
    s, U = support(rho)
    AV = U.conj().T @ A @ U
    E = np.sqrt(np.outer(s, s)) * AV
    X = 2 * E / (s[:, None] + s[None, :])
    return s, U, AV, X


def optimal_ensemble(rho, A):
    s, U, AV, X = rfratio_X(rho, A)
    lam, Uvec = np.linalg.eigh(X)
    rays, ps = [], []
    for k in range(len(s)):
        u = Uvec[:, k]
        v = U @ (np.sqrt(s) * u)            # sqrt(rho) u, ambient coordinates
        ps.append(np.linalg.norm(v) ** 2)
        rays.append(v / np.linalg.norm(v))
    return np.array(ps), rays, lam


def random_law(rng, rho, m):
    s, U = support(rho)
    W = haar(rng, m)[:, : len(s)]
    vecs = (W.conj() * np.sqrt(s)) @ U.T     # row i: sum_a conj(W_ia) sqrt(s_a) e_a
    ps = np.linalg.norm(vecs, axis=1) ** 2
    rays = [v / np.linalg.norm(v) for v in vecs]
    return ps, rays


def zero_diag_basis(T):
    d = T.shape[0]
    if d == 1:
        return np.eye(1, dtype=complex)
    t, E = np.linalg.eigh(T)
    if abs(t[-1]) < 1e-14 and abs(t[0]) < 1e-14:
        return np.eye(d, dtype=complex)
    th = np.arctan(np.sqrt(t[-1] / (-t[0])))
    phi = np.cos(th) * E[:, -1] + np.sin(th) * E[:, 0]
    Q, _ = np.linalg.qr(np.column_stack([phi, np.eye(d)]))
    comp = Q[:, 1:d]
    rest = comp @ zero_diag_basis(comp.conj().T @ T @ comp)
    return np.column_stack([phi, rest])


def KA(A):
    d = A.shape[0]
    I = np.eye(d)
    D = np.kron(A, I) - np.kron(I, A)
    return 0.5 * D @ D


def proj(v):
    return np.outer(v, v.conj())


# ---------------- Fock helpers ----------------
def occ_basis(r, N):
    return [a for a in itertools.product(range(N + 1), repeat=r) if sum(a) == N]


def mode_ops(r, N):
    B = occ_basis(r, N)
    idx = {b: i for i, b in enumerate(B)}
    D = len(B)
    E = [[np.zeros((D, D)) for _ in range(r)] for _ in range(r)]
    for k, b in enumerate(B):
        for i in range(r):
            for j in range(r):
                if b[j] == 0:
                    continue
                c = list(b)
                amp = sqrt(c[j]); c[j] -= 1
                amp *= sqrt(c[i] + 1); c[i] += 1
                E[i][j][idx[tuple(c)], k] += amp
    return B, E


def dG(E, M):
    r = len(E)
    return sum(M[i, j] * E[i][j] for i in range(r) for j in range(r))


def condensate(B, z, N):
    return np.array([sqrt(factorial(N) / np.prod([factorial(x) for x in a])) * np.prod(z ** np.array(a)) for a in B])


def marginal1(E, G, N):
    r = len(E)
    return np.array([[np.trace(G @ E[i][j]) / N for i in range(r)] for j in range(r)])


def H_N(E, A, N, B=None):
    """Average over pairs of K_2 = (B x I + I x B)/2 - A x A; B defaults to A^2."""
    B = A @ A if B is None else B
    GA, GB, GA2 = dG(E, A), dG(E, B), dG(E, A @ A)
    # sum_{i<j} [ (B_i + B_j)/2 - A_i A_j ] = [ (N-1) dG(B) - dG(A)^2 + dG(A^2) ] / 2
    return ((N - 1) * GB - GA @ GA + GA2) / (N * (N - 1))


def sym_embedding(B, r, N):
    """Columns: occupation vectors as unit vectors of (C^r)^{otimes N}."""
    cols = []
    for a in B:
        v = np.zeros(r ** N, dtype=complex)
        slots = [i for i in range(r) for _ in range(a[i])]
        perms = set(itertools.permutations(slots))
        for p in perms:
            v[np.ravel_multi_index(p, (r,) * N)] += 1
        cols.append(v / np.linalg.norm(v))
    return np.column_stack(cols)


def two_marginal(G, B, r, N):
    S = sym_embedding(B, r, N)
    big = S @ G @ S.conj().T
    big = big.reshape((r ** 2, r ** (N - 2), r ** 2, r ** (N - 2)))
    return np.einsum("ajbj->ab", big)


def sdp_level(rho, A, N, sense, Bmat=None):
    r = rho.shape[0]
    B, E = mode_ops(r, N)
    H = H_N(E, A, N, Bmat)
    D = len(B)
    G = cp.Variable((D, D), hermitian=True)
    cons = [G >> 0, cp.real(cp.trace(G)) == 1]
    for i in range(r):
        for j in range(r):
            cons.append(cp.trace(G @ E[i][j]) / N == rho[j, i])
    obj = cp.real(cp.trace(H @ G))
    prob = cp.Problem(cp.Minimize(obj) if sense == "min" else cp.Maximize(obj), cons)
    prob.solve(solver=cp.CLARABEL)
    return prob.value


def sdp_coupling(rho, K, ppt=True):
    d = rho.shape[0]
    W = cp.Variable((d * d, d * d), hermitian=True)
    cons = [W >> 0]
    if ppt:
        cons.append(cp.partial_transpose(W, (d, d), 1) >> 0)
    cons += [cp.partial_trace(W, (d, d), 1) == rho, cp.partial_trace(W, (d, d), 0) == rho]
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(K @ W))), cons)
    prob.solve(solver=cp.CLARABEL)
    return prob.value, prob.status


def sinkhorn(M, p, q, iters=400):
    for _ in range(iters):
        M = M * (p / M.sum(1))[:, None]
        M = M * (q / M.sum(0))[None, :]
    return M


# ---------------- the checks ----------------
def case(label, rho, A, Ns, rng):
    d = rho.shape[0]
    log(f"\n== {label}: ambient dim {d}, rank {len(support(rho)[0])}")
    fq, L = fq_sld(rho, A)
    a = np.trace(rho @ A).real
    var_rho = np.trace(rho @ A @ A).real - a * a
    log(f"  F_Q/4 (SLD) = {fq/4:.12f}   Var_rho(A) = {var_rho:.12f}")

    ps, rays, lam = optimal_ensemble(rho, A)
    mean = sum(p * proj(z) for p, z in zip(ps, rays))
    within = sum(p * var_ray(z, A)[0] for p, z in zip(ps, rays))
    check("optimal ensemble has mean rho", np.linalg.norm(mean - rho) < EXACT_TOL, f"err {np.linalg.norm(mean-rho):.1e}")
    check("St.1(c) least within term = F_Q/4", abs(within - fq / 4) < EXACT_TOL, f"err {abs(within-fq/4):.1e}")
    for z, l in zip(rays, lam):
        check("  y_A = eigenvalue of X on optimal ray", abs(var_ray(z, A)[1] - l) < EXACT_TOL, "")

    # St.1(a),(b) on the optimal law and on a random law
    for name, (pp, rr) in [("optimal", (ps, rays)), ("random 5-atom", random_law(rng, rho, 5))]:
        G2 = sum(p * np.kron(proj(z), proj(z)) for p, z in zip(pp, rr))
        ints = sum(p * var_ray(z, A)[0] for p, z in zip(pp, rr))
        ys = np.array([var_ray(z, A)[1] for z in rr])
        var_mu = pp @ ys ** 2 - (pp @ ys) ** 2
        err_b = abs(np.trace(KA(A) @ G2).real - ints)
        err_tot = abs(var_mu + ints - var_rho)
        worst = 0.0
        for N in Ns:
            B, E = mode_ops(d, N)
            Gam = sum(p * proj(condensate(B, z, N)) for p, z in zip(pp, rr))
            O = dG(E, A) / N
            v = np.trace(Gam @ O @ O).real - np.trace(Gam @ O).real ** 2
            worst = max(worst, abs(v - (var_mu + ints / N)))
            worst = max(worst, np.linalg.norm(marginal1(E, Gam, N) - rho))
        check(f"St.1(a),(b) {name} law, N in {Ns}", max(err_b, err_tot, worst) < EXACT_TOL,
              f"max err {max(err_b, err_tot, worst):.1e}")

    # St.1(c): the zero-diagonal ensemble and random laws
    s, U = support(rho)
    T = np.diag(np.sqrt(s)) @ (U.conj().T @ A @ U - a * np.eye(len(s))) @ np.diag(np.sqrt(s))
    Ub = zero_diag_basis(T)
    zs = [U @ (np.sqrt(s) * Ub[:, k]) for k in range(len(s))]
    pz = np.array([np.linalg.norm(z) ** 2 for z in zs])
    ys = [var_ray(z, A)[1] for z in zs]
    wz = sum(p * var_ray(z, A)[0] for p, z in zip(pz, zs))
    check("St.1(c) zero-diagonal law: y_A = a on every ray, within = Var_rho",
          max(abs(np.array(ys) - a)) < EXACT_TOL and abs(wz - var_rho) < EXACT_TOL and abs(pz.sum() - 1) < EXACT_TOL,
          f"err {max(max(abs(np.array(ys)-a)), abs(wz-var_rho)):.1e}")
    vals = []
    for _ in range(N_LAWS):
        pp, rr = random_law(rng, rho, int(rng.integers(len(s), 7)))
        vals.append(sum(p * var_ray(z, A)[0] for p, z in zip(pp, rr)))
    check(f"St.1(c) {N_LAWS} random laws inside [F_Q/4, Var_rho]",
          min(vals) >= fq / 4 - EXACT_TOL and max(vals) <= var_rho + EXACT_TOL,
          f"observed [{min(vals):.6f}, {max(vals):.6f}]")

    # Remark: sqrt(rho) X rho^{-1/2} = A_V - i L/2 on V
    s, U, AV, X = rfratio_X(rho, A)
    Mx = np.diag(np.sqrt(s)) @ X @ np.diag(1 / np.sqrt(s))
    LV = U.conj().T @ L @ U
    check("remark: sqrt(rho) X rho^{-1/2} = A_V - iL/2", np.linalg.norm(Mx - (AV - 0.5j * LV)) < 1e-8,
          f"err {np.linalg.norm(Mx-(AV-0.5j*LV)):.1e}")

    # St.2
    rr2 = np.kron(rho, rho)
    Fswap = np.zeros((d * d, d * d))
    for i in range(d):
        for j in range(d):
            Fswap[i * d + j, j * d + i] = 1
    anti = np.trace(rr2 @ (np.eye(d * d) - Fswap) / 2).real
    check("St.2(a) rho x rho antisymmetric weight = (1 - tr rho^2)/2 > 0",
          abs(anti - (1 - np.trace(rho @ rho).real) / 2) < EXACT_TOL and anti > 0, f"{anti:.6f}")
    # separable couplings sum_ij pi_ij P_i x Q_j from two random laws and a random coupling matrix pi
    vals = []
    for _ in range(N_LAWS // 4):
        p1, r1 = random_law(rng, rho, int(rng.integers(len(s), 6)))
        p2, r2 = random_law(rng, rho, int(rng.integers(len(s), 6)))
        pi = sinkhorn(rng.random((len(p1), len(p2))) ** 3 + 1e-3, p1, p2)
        v1 = np.array([var_ray(z, A) for z in r1])
        v2 = np.array([var_ray(z, A) for z in r2])
        cost = 0.5 * v1[:, 0][:, None] + 0.5 * v2[:, 0][None, :] + 0.5 * (v1[:, 1][:, None] - v2[:, 1][None, :]) ** 2
        marg = max(abs(pi.sum(1) - p1).max(), abs(pi.sum(0) - p2).max())
        vals.append((pi * cost).sum() if marg < 1e-9 else np.inf)
    P0, Q0 = proj(rays[0]), proj(random_law(rng, rho, 3)[1][0])
    lhs = np.trace(KA(A) @ np.kron(P0, Q0)).real
    v0, m0 = var_ray(rays[0], A)
    vq = var_ray(np.linalg.eigh(Q0)[1][:, -1], A)
    check("St.2 step <1>3 product formula", abs(lhs - (0.5 * v0 + 0.5 * vq[0] + 0.5 * (m0 - vq[1]) ** 2)) < EXACT_TOL, "")
    check(f"St.2(b) {N_LAWS // 4} random separable couplings >= F_Q/4", min(vals) >= fq / 4 - EXACT_TOL,
          f"least {min(vals):.6f}")
    s_, U_ = support(rho)
    rhoV_ = np.diag(s_).astype(complex)
    UU = np.kron(U_, U_)
    KV = UU.conj().T @ KA(A) @ UU
    ppt, st = sdp_coupling(rhoV_, KV, ppt=True)
    free, _ = sdp_coupling(rhoV_, KV, ppt=False)
    log(f"  St.2(b) PPT relaxation (a lower bound for the separable minimum): {ppt:.10f}, "
        f"minus F_Q/4 = {ppt - fq/4:.1e}, solver status {st}")
    if d == 2:
        check("St.2(b) qubit PPT relaxation equals F_Q/4", abs(ppt - fq / 4) < SDP_TOL, "")
    log(f"  St.2(d) unrestricted couplings: min {free:.10f} (F_Q/4 = {fq/4:.10f})")

    # St.3 for the levels
    s, U = support(rho)
    rhoV = np.diag(s).astype(complex)
    AV = U.conj().T @ A @ U
    eig = np.linalg.eigvalsh(AV)
    spread2 = (eig[-1] - eig[0]) ** 2
    Lam = U.conj().T @ A @ (np.eye(d) - U @ U.conj().T) @ A @ U
    shift = np.trace(rhoV @ Lam).real
    commute = np.linalg.norm(rhoV @ AV - AV @ rhoV) < 1e-12
    prev = -np.inf
    log(f"  St.3 levels (N, min noise, (F_Q/4-min)(N-1), max noise, N Var/(N-1)):")
    for N in Ns:
        if N < 2:
            continue
        BV = U.conj().T @ A @ A @ U
        lo = sdp_level(rhoV, AV, N, "min", BV)
        hi = sdp_level(rhoV, AV, N, "max", BV)
        log(f"    N={N}: {lo:.10f}  {(fq/4-lo)*(N-1):.6f}  {hi:.10f}  {N*var_rho/(N-1):.10f}")
        ok = (fq / 4 - spread2 / (4 * (N - 1)) - SDP_TOL <= lo <= fq / 4 + SDP_TOL and lo >= prev - SDP_TOL
              and var_rho - SDP_TOL <= hi <= N * var_rho / (N - 1) + SDP_TOL)
        ok = ok and ((fq / 4 - lo > STRICT) if not commute else abs(fq / 4 - lo) < SDP_TOL)
        check(f"St.3(b),(c) bounds and {'equality' if commute else 'strictness'} at N={N}", ok, "")
        prev = lo
        if d != len(s):     # rank-deficient: reduction to A_V on V
            loV = sdp_level(rhoV, AV, N, "min")
            check(f"St.3 step <2>1 reduction at N={N}", abs(lo - (loV + shift)) < SDP_TOL,
                  f"{lo:.10f} vs {loV + shift:.10f}")
            if N == 2:
                try:
                    amb = sdp_level(rho, A, N, "min")
                    check("St.3 step <1>1 ambient SDP (states on Sym^2 of C^3) agrees to 1e-4 (no interior: a harder SDP)", abs(amb - lo) < 1e-4,
                          f"{amb:.10f} vs {lo:.10f}")
                except cp.error.SolverError:
                    log("  ambient SDP failed (marginal of rank 2 leaves no interior); reduced SDP used")
    # negative eigenvalue of G = H_N - dG(W)/N at the rf-ratio witness (full rank only)
    if d == len(s) and not commute:
        s, U, AV, X = rfratio_X(rho, A)
        Wv = AV @ AV - np.diag(1 / np.sqrt(s)) @ X @ np.diag(s) @ X @ np.diag(1 / np.sqrt(s))
        W = U @ Wv @ U.conj().T
        ps, rays, _ = optimal_ensemble(rho, A)
        for N in (2, 3, 4):
            B, E = mode_ops(d, N)
            G = H_N(E, A, N) - dG(E, W) / N
            sym = max(abs(condensate(B, z, N).conj() @ G @ condensate(B, z, N)) for z in rays)
            low = np.linalg.eigvalsh(G)[0]
            check(f"St.3 step <2>4-5 at N={N}: symbol 0 on atoms, lambda_low(G) < 0",
                  sym < EXACT_TOL and low < -STRICT, f"symbol {sym:.1e}, lambda_low {low:.6f}")


def main():
    log(__doc__.strip().splitlines()[0])
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:
        rev = "?"
    log(f"command: bin/light -- .venv/bin/python test/rf-fisher/check_rf-fisher.py   git {rev}")
    log(f"seeds {SEEDS}; tolerances: exact {EXACT_TOL}, SDP {SDP_TOL} (Clarabel defaults), strict gap {STRICT}")

    # H_N formula and Statement 3(a) against an explicit two-particle marginal
    rng = np.random.default_rng(SEEDS[0])
    log("\n== Fock-space formulas against explicit tensors (qubit N=4, qutrit N=3)")
    for d, N in ((2, 4), (3, 3)):
        A = rand_herm(rng, d)
        B, E = mode_ops(d, N)
        F = gauss(rng, (len(B), len(B)))
        Gam = F @ F.conj().T
        Gam /= np.trace(Gam).real
        G2 = two_marginal(Gam, B, d, N)
        r1 = marginal1(E, Gam, N)
        nG = np.trace(KA(A) @ G2).real
        a = np.trace(r1 @ A).real
        varr = np.trace(r1 @ A @ A).real - a * a
        O = dG(E, A) / N
        v = np.trace(Gam @ O @ O).real - np.trace(Gam @ O).real ** 2
        check(f"n(Gamma) = Tr(H_N Gamma), d={d}, N={N}", abs(nG - np.trace(H_N(E, A, N) @ Gam).real) < EXACT_TOL, "")
        check(f"St.3(a) variance identity, d={d}, N={N}", abs(v - (varr - nG + nG / N)) < EXACT_TOL, "")
        cov = np.trace(np.kron(A - a * np.eye(d), A - a * np.eye(d)) @ G2).real
        check(f"St.3(a) bracket = two-particle covariance, d={d}, N={N}", abs(cov - (varr - nG)) < EXACT_TOL, "")

    case("random qubit (seed %d)" % SEEDS[0], rand_density(np.random.default_rng(SEEDS[0]), 2),
         rand_herm(np.random.default_rng(SEEDS[0] + 100), 2), (1, 2, 3, 4, 5, 6), np.random.default_rng(SEEDS[0]))
    case("random qubit (seed %d)" % SEEDS[1], rand_density(np.random.default_rng(SEEDS[1]), 2),
         rand_herm(np.random.default_rng(SEEDS[1] + 100), 2), (1, 2, 3, 4, 5, 6), np.random.default_rng(SEEDS[1]))
    case("random qutrit (seed %d)" % SEEDS[2], rand_density(np.random.default_rng(SEEDS[2]), 3),
         rand_herm(np.random.default_rng(SEEDS[2] + 100), 3), (1, 2, 3, 4), np.random.default_rng(SEEDS[2]))
    case("random qutrit (seed %d)" % SEEDS[3], rand_density(np.random.default_rng(SEEDS[3]), 3),
         rand_herm(np.random.default_rng(SEEDS[3] + 100), 3), (1, 2, 3, 4), np.random.default_rng(SEEDS[3]))
    case("rank-two qutrit (seed %d)" % SEEDS[3], rand_density(np.random.default_rng(SEEDS[3] + 7), 3, rank=2),
         rand_herm(np.random.default_rng(SEEDS[3] + 107), 3), (1, 2, 3), np.random.default_rng(SEEDS[3] + 7))
    rng = np.random.default_rng(SEEDS[2] + 1)
    rhoc = rand_density(rng, 3)
    s, U = np.linalg.eigh(rhoc)
    Ac = U @ np.diag([0.3, -0.5, 1.1]) @ U.conj().T
    case("commuting qutrit (A, rho share eigenvectors)", rhoc, Ac, (1, 2, 3), rng)

    # St.2(c): degenerate X
    log("\n== St.2(c) degenerate X (qutrit, seed %d)" % SEEDS[2])
    rng = np.random.default_rng(SEEDS[2] + 2)
    rho = rand_density(rng, 3)
    Uh = haar(rng, 3)
    X = Uh @ np.diag([1.0, 1.0, -0.7]) @ Uh.conj().T
    sq = sqrtm(rho)
    isq = np.linalg.inv(sq)
    A = isq @ ((rho @ X + X @ rho) / 2) @ isq
    A = (A + A.conj().T) / 2
    fq, _ = fq_sld(rho, A)
    om = 0
    for idx in ([0, 1], [2]):
        Pl = Uh[:, idx] @ Uh[:, idx].conj().T
        sig = sq @ Pl @ sq
        om = om + np.kron(sig, sig) / np.trace(sig).real
    d = 3
    Fswap = np.zeros((9, 9))
    for i in range(3):
        for j in range(3):
            Fswap[i * 3 + j, j * 3 + i] = 1
    m1 = np.einsum("ajbj->ab", om.reshape(3, 3, 3, 3))
    m2 = np.einsum("jajb->ab", om.reshape(3, 3, 3, 3))
    val = np.trace(KA(A) @ om).real
    anti = np.trace(om @ (np.eye(9) - Fswap) / 2).real
    check("omega_* has both marginals rho", max(np.linalg.norm(m1 - rho), np.linalg.norm(m2 - rho)) < EXACT_TOL, "")
    check("omega_* attains F_Q/4", abs(val - fq / 4) < 1e-9, f"{val:.12f} vs {fq/4:.12f}")
    check("omega_* has antisymmetric weight > 0 (so it is no Gamma_2)", anti > STRICT, f"{anti:.6f}")

    # St.2(d) and the N=2 example
    log("\n== St.2(d) / St.3 example: rho=(I+s sigma_z)/2, A=sigma_x")
    sx = np.array([[0, 1], [1, 0]], complex)
    for sv in (0.2, 0.6, 0.8):
        p = (1 + sv) / 2
        rho = np.diag([p, 1 - p]).astype(complex)
        psi = np.array([sqrt(p), 0, 0, sqrt(1 - p)], complex)
        val = (psi.conj() @ KA(sx) @ psi).real
        fq, _ = fq_sld(rho, sx)
        lo2 = sdp_level(rho, sx, 2, "min")
        check(f"s={sv}: <Psi|K|Psi> = 1-sqrt(1-s^2) < s^2 = F_Q/4",
              abs(val - (1 - sqrt(1 - sv * sv))) < EXACT_TOL and abs(fq / 4 - sv * sv) < 1e-9 and val < fq / 4, "")
        log(f"    s={sv}: 1-sqrt(1-s^2) = {1-sqrt(1-sv*sv):.10f}, SDP min at N=2 = {lo2:.10f}, F_Q/4 = {fq/4:.10f}")
        los = [sdp_level(rho, sx, N, "min") for N in range(2, 11)]
        log("    (F_Q/4 - min)(N-1), N=2..10: " + " ".join(f"{(fq/4-l)*(N-1):.5f}" for N, l in zip(range(2, 11), los)))
    log("  qutrit N=2 min vs Wigner-Yanase skew information:")
    for k in range(3):
        rng = np.random.default_rng(SEEDS[3] + 20 + k)
        rho = rand_density(rng, 3)
        A = rand_herm(rng, 3)
        sq = sqrtm(rho)
        wy = np.trace(rho @ A @ A).real - np.trace(sq @ A @ sq @ A).real
        lo2 = sdp_level(rho, A, 2, "min")
        log(f"    seed {SEEDS[3]+20+k}: min {lo2:.10f}, skew {wy:.10f}, F_Q/4 {fq_sld(rho, A)[0]/4:.10f}")

    # St.3(d): bo-gap
    log("\n== St.3(d) balanced qubit, A=Z")
    Z = np.diag([1.0, -1.0]).astype(complex)
    rho = np.eye(2, dtype=complex) / 2
    for N in range(2, 8):
        lo = sdp_level(rho, Z, N, "min")
        hi = sdp_level(rho, Z, N, "max")
        want = 1 + 1 / (N - 1) if N % 2 == 0 else 1 + 1 / N
        check(f"N={N}: min noise 0, max noise {want:.6f}", abs(lo) < SDP_TOL and abs(hi - want) < SDP_TOL,
              f"(min {lo:.2e}, max {hi:.10f})")

    log(f"\nRESULT: {'all checks passed' if not fails else 'FAILED: ' + '; '.join(fails)}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
