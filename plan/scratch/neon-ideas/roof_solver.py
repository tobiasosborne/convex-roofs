"""Isotropic Primal-Dual Column-Generation Convex Roof Solver (IPDCG-Cert).

Computes the convex roof
    R_f(rho) = min { int f(P) dmu(P) : int P dmu(P) = rho }
for any finite-dimensional density matrix rho and continuous pure-state cost f,
returning:
  - an exact feasible pure-state ensemble {p_i, |z_i>} with sum p_i |z_i><z_i| = rho
    (rigorous upper bound U = sum p_i f(P_i) >= R_f(rho)),
  - an optimal Hermitian witness W on V = supp(rho) with numerical dual value L_num,
  - optional certified global lower bound L_cert <= R_f(rho) via either:
      (a) adaptive geodesic branch-and-bound on CP^{r-1} given a chord-distance modulus m_f(h), or
      (b) exact bosonic / Hermitian Gram eigenvalue check for polynomial costs.

Domain of validity:
  - rho must be a 2D square finite complex/real Hermitian positive semidefinite matrix
    with Tr(rho) = 1 (tolerance 1e-9). Inputs outside this domain raise ValueError.
  - f(z) accepts a unit vector z in C^d (ambient space) and returns a finite real float.
  - Adaptive branch-and-bound certification is practical for support rank r <= 3.

Command (run test suite):
    bin/light -- .venv/bin/python plan/scratch/neon-ideas/test_roof_solver.py
"""
from __future__ import annotations

import heapq
import math
from dataclasses import dataclass
from typing import Callable, Optional, Tuple

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog, minimize


@dataclass
class RoofResult:
    upper_bound: float
    dual_lower_num: float
    certified_lower: Optional[float]
    weights: np.ndarray          # shape (m,), >= 0, sum == 1
    atoms_ambient: np.ndarray    # shape (m, d), unit vectors in ambient C^d
    witness_support: np.ndarray  # r x r Hermitian witness on V = supp(rho)
    support_basis: np.ndarray    # d x r isometry V -> C^d
    barycentre_error: float      # ||sum p_i P_i - rho||_F
    iterations: int
    n_rays_final: int
    cert_nodes: int = 0


def validate_and_reduce_support(
    rho: np.ndarray,
    herm_tol: float = 1e-9,
    psd_tol: float = 1e-9,
    trace_tol: float = 1e-9,
    rank_tol: float = 1e-12,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Validate rho as a density matrix and reduce to V = supp(rho).

    Returns (rho_V, eigvals_V, Q_V) where Q_V is d x r with orthonormal columns,
    rho_V = Q_V^dagger rho Q_V > 0 on C^r, and eigvals_V are its positive eigenvalues.
    Raises ValueError outside the domain of validity.
    """
    rho = np.asarray(rho, dtype=np.complex128)
    if rho.ndim != 2 or rho.shape[0] != rho.shape[1] or rho.shape[0] == 0:
        raise ValueError(f"rho must be a non-empty square 2D array, got shape {rho.shape}")
    if not np.all(np.isfinite(rho)):
        raise ValueError("rho contains non-finite entries")
    if np.linalg.norm(rho - rho.conj().T, ord="fro") > herm_tol:
        raise ValueError("rho is not Hermitian within tolerance")
    rho_h = 0.5 * (rho + rho.conj().T)
    tr = float(np.real(np.trace(rho_h)))
    if abs(tr - 1.0) > trace_tol:
        raise ValueError(f"Tr(rho) = {tr} != 1 within tolerance {trace_tol}")
    evals, evecs = eigh(rho_h)
    if float(evals[0]) < -psd_tol:
        raise ValueError(f"rho is not positive semidefinite: min eigenvalue = {evals[0]:.3e}")
    keep = evals > rank_tol
    if not np.any(keep):
        raise ValueError("rho has zero numerical rank")
    eigvals_V = np.real(evals[keep])
    eigvals_V = eigvals_V / np.sum(eigvals_V)
    Q_V = evecs[:, keep]
    rho_V = np.diag(eigvals_V.astype(np.complex128))
    return rho_V, eigvals_V, Q_V


def _hermitian_basis(r: int) -> Tuple[list[np.ndarray], np.ndarray]:
    """Orthonormal basis of Herm(C^r) under Hilbert-Schmidt inner product <A, B> = Tr(AB).
    First element is I / sqrt(r); remaining r^2 - 1 are traceless."""
    basis = [np.eye(r, dtype=np.complex128) / math.sqrt(r)]
    # Traceless diagonal Gell-Mann elements
    for k in range(1, r):
        H = np.zeros((r, r), dtype=np.complex128)
        for j in range(k):
            H[j, j] = 1.0
        H[k, k] = -float(k)
        H /= math.sqrt(k * (k + 1))
        basis.append(H)
    # Off-diagonal symmetric and antisymmetric
    s2 = 1.0 / math.sqrt(2.0)
    for i in range(r):
        for j in range(i + 1, r):
            H = np.zeros((r, r), dtype=np.complex128)
            H[i, j] = s2
            H[j, i] = s2
            basis.append(H)
            H2 = np.zeros((r, r), dtype=np.complex128)
            H2[i, j] = -1j * s2
            H2[j, i] = 1j * s2
            basis.append(H2)
    B_mat = np.array([H.reshape(-1) for H in basis])  # (r^2, r^2)
    return basis, B_mat


def _projectors_to_coords(rays: np.ndarray, basis: list[np.ndarray]) -> np.ndarray:
    """For unit rays of shape (m, r), return matrix A of shape (r^2, m) with A[a, j] = <z_j | B_a | z_j>."""
    # Faster via einsum: P_j = z_j z_j^dagger => <z|B|z> = sum_{p,q} conj(z_p) B_{pq} z_q
    B_stack = np.stack(basis, axis=0)  # (r^2, r, r)
    return np.real(np.einsum("mp,apq,mq->am", rays.conj(), B_stack, rays))


def _spanning_seed_rays(r: int) -> np.ndarray:
    """Return a deterministic set of rays in C^r whose projectors strictly surround I/r
    (all coordinate basis vectors plus (e_i + s e_j)/sqrt(2) for s in {1, -1, i, -i})."""
    rays = []
    for i in range(r):
        v = np.zeros(r, dtype=np.complex128)
        v[i] = 1.0
        rays.append(v)
    for i in range(r):
        for j in range(i + 1, r):
            for s in (1.0, -1.0, 1j, -1j):
                v = np.zeros(r, dtype=np.complex128)
                v[i] = 1.0
                v[j] = s
                v /= np.linalg.norm(v)
                rays.append(v)
    return np.array(rays, dtype=np.complex128)


def _stiefel_warm_start(
    f_support: Callable[[np.ndarray], float],
    eigvals: np.ndarray,
    n_atoms: int,
    n_restarts: int,
    rng: np.random.Generator,
    maxiter: int = 80,
) -> Tuple[np.ndarray, float]:
    """Polar-projected Stiefel manifold optimization (Zhu et al. 2025) for fast primal warm start.
    Returns best unit rays (shape (n_atoms, r)) and upper bound."""
    r = len(eigvals)
    sq_eig = np.sqrt(eigvals)
    best_val = float("inf")
    best_rays = None

    def unpack(x: np.ndarray) -> np.ndarray:
        half = n_atoms * r
        A = (x[:half] + 1j * x[half:]).reshape(n_atoms, r)
        # Polar projection U = A (A^H A)^{-1/2} in St(n_atoms, r)
        G = A.conj().T @ A
        ev, Uv = eigh(0.5 * (G + G.conj().T))
        ev = np.maximum(ev, 1e-14)
        inv_sqrt = (Uv * (1.0 / np.sqrt(ev))) @ Uv.conj().T
        return A @ inv_sqrt

    def obj(x: np.ndarray) -> float:
        U = unpack(x)
        # Subnormalized states: row j is U[j, :] * sq_eig
        Y = U * sq_eig[None, :]
        ps = np.sum(np.abs(Y) ** 2, axis=1)
        total = 0.0
        for j in range(n_atoms):
            if ps[j] > 1e-14:
                z = Y[j] / math.sqrt(float(ps[j]))
                total += float(ps[j]) * f_support(z)
        return total

    for _ in range(n_restarts):
        x0 = rng.standard_normal(2 * n_atoms * r)
        res = minimize(obj, x0, method="L-BFGS-B", options={"maxiter": maxiter, "ftol": 1e-10, "eps": 1e-7})
        if res.fun < best_val:
            best_val = float(res.fun)
            U = unpack(res.x)
            Y = U * sq_eig[None, :]
            ps = np.sum(np.abs(Y) ** 2, axis=1)
            rays = []
            for j in range(n_atoms):
                if ps[j] > 1e-12:
                    rays.append(Y[j] / math.sqrt(float(ps[j])))
            best_rays = np.array(rays, dtype=np.complex128)
    return best_rays, best_val


def _price_witness(
    f_support: Callable[[np.ndarray], float],
    W: np.ndarray,
    r: int,
    seed_rays: np.ndarray,
    n_random_starts: int,
    rng: np.random.Generator,
) -> Tuple[float, list[np.ndarray]]:
    """Minimize g_W(z) = f(z) - <z|W|z> over unit vectors z in C^r using multi-start L-BFGS-B.
    Returns (min_val, list of distinct low-energy unit vectors)."""
    def gW_vec(x: np.ndarray) -> float:
        z = x[:r] + 1j * x[r:]
        nrm = float(np.linalg.norm(z))
        if nrm < 1e-14:
            return 1e6
        z = z / nrm
        return f_support(z) - float(np.real(np.vdot(z, W @ z)))

    starts = []
    # 1. Top eigenvectors of W (where -<z|W|z> is smallest!)
    _, evecs_W = eigh(0.5 * (W + W.conj().T))
    for k in range(r):
        starts.append(evecs_W[:, k])
    # 2. Perturbations of active rays
    for z in seed_rays[: min(len(seed_rays), 8)]:
        pert = z + 0.15 * (rng.standard_normal(r) + 1j * rng.standard_normal(r))
        pert /= np.linalg.norm(pert)
        starts.append(pert)
    # 3. Random Haar starts on C^r
    for _ in range(n_random_starts):
        u = rng.standard_normal(r) + 1j * rng.standard_normal(r)
        u /= np.linalg.norm(u)
        starts.append(u)

    candidates = []
    min_val = float("inf")
    for z0 in starts:
        x0 = np.concatenate([np.real(z0), np.imag(z0)])
        res = minimize(gW_vec, x0, method="L-BFGS-B", options={"maxiter": 60, "ftol": 1e-12, "gtol": 1e-7})
        z_opt = res.x[:r] + 1j * res.x[r:]
        z_opt /= np.linalg.norm(z_opt)
        val = f_support(z_opt) - float(np.real(np.vdot(z_opt, W @ z_opt)))
        if val < min_val:
            min_val = val
        candidates.append((val, z_opt))

    # Deduplicate candidates within chord distance 1e-4, keeping lowest values
    candidates.sort(key=lambda t: t[0])
    chosen = []
    for val, z in candidates:
        if val > min_val + 1e-3 and val > -1e-6:
            break
        is_dup = any(abs(np.vdot(z, c)) > 1.0 - 1e-7 for c in chosen)
        if not is_dup:
            chosen.append(z)
        if len(chosen) >= 8:
            break
    return min_val, chosen


def certify_witness_bnb(
    f_support: Callable[[np.ndarray], float],
    W: np.ndarray,
    modulus_f: Callable[[float], float],
    tol: float = 1e-3,
    max_nodes: int = 40_000,
) -> Tuple[float, int]:
    """Adaptive geodesic branch-and-bound lower bound on e(W) = min_{P in CP^{r-1}} (f(P) - Tr(WP)).

    Uses the r standard affine charts where the k-th coordinate has largest magnitude (fixed to 1)
    and the remaining r-1 complex coordinates lie in [-1, 1]^{2(r-1)}.
    For a box of half-width delta in each of the 2(r-1) real coordinates with center vector v_c
    (||v_c|| >= 1), any vector v in the box has ||v - v_c|| <= delta * sqrt(2(r-1)),
    so chord distance dist(P_v, P_{v_c}) <= min(1.0, delta * sqrt(2(r-1)) / ||v_c||).
    Wait: check that! Let u = v/||v||, u_c = v_c/||v_c||.
    dist(P_u, P_{u_c}) = sqrt(1 - |<u, u_c>|^2) = min_{alpha in C} ||u - alpha u_c||.
    Taking alpha = ||v_c|| / ||v|| gives ||u - alpha u_c|| = ||v - v_c|| / ||v|| <= ||v - v_c|| / ||v_min||,
    where ||v_min|| >= 1 because the chart coordinate equals 1!
    Even tighter: ||v|| >= sqrt(1 + sum_{j != k} max(0, |c_j| - delta)^2) >= 1!
    And |Tr(W P_v) - Tr(W P_{v_c})| <= (lambda_max(W) - lambda_min(W)) * dist(P_v, P_{v_c}).
    """
    r = W.shape[0]
    W_h = 0.5 * (W + W.conj().T)
    evW = np.linalg.eigvalsh(W_h)
    spread_W = float(evW[-1] - evW[0])
    dim_real = 2 * (r - 1)
    sqrt_dim = math.sqrt(dim_real)

    def eval_box(chart: int, center: np.ndarray, half_widths: np.ndarray) -> Tuple[float, float]:
        # Build unnormalized vector v_c in C^r with v_c[chart] = 1
        v = np.empty(r, dtype=np.complex128)
        v[chart] = 1.0
        pos = 0
        min_norm_sq = 1.0
        for j in range(r):
            if j == chart:
                continue
            re_c, im_c = center[pos], center[pos + 1]
            re_hw, im_hw = half_widths[pos], half_widths[pos + 1]
            v[j] = re_c + 1j * im_c
            min_re = max(0.0, abs(re_c) - re_hw)
            min_im = max(0.0, abs(im_c) - im_hw)
            min_norm_sq += min_re * min_re + min_im * min_im
            pos += 2
        z_c = v / np.linalg.norm(v)
        val_c = f_support(z_c) - float(np.real(np.vdot(z_c, W_h @ z_c)))
        # Exact upper bound on ||v - v_c|| over the box
        box_rad = float(np.linalg.norm(half_widths))
        # Exact chord distance bound: ||v - v_c|| / min_v ||v||
        h_bound = min(1.0, box_rad / math.sqrt(min_norm_sq))
        lb = val_c - modulus_f(h_bound) - spread_W * h_bound
        return lb, val_c

    # Priority queue of (lb, tie_breaker, chart, center, half_widths)
    heap = []
    best_upper = float("inf")
    node_id = 0
    for chart in range(r):
        c0 = np.zeros(dim_real, dtype=float)
        hw0 = np.ones(dim_real, dtype=float)
        lb, val_c = eval_box(chart, c0, hw0)
        best_upper = min(best_upper, val_c)
        heapq.heappush(heap, (lb, node_id, chart, c0, hw0))
        node_id += 1

    nodes_expanded = 0
    while heap and nodes_expanded < max_nodes:
        lb, _, chart, center, hw = heapq.heappop(heap)
        if best_upper - lb <= tol:
            # Global minimum is guaranteed >= lb!
            return lb, nodes_expanded
        # Split along the coordinate with largest half-width
        split_idx = int(np.argmax(hw))
        hw_child = hw.copy()
        hw_child[split_idx] *= 0.5
        for sign in (-1.0, 1.0):
            c_child = center.copy()
            c_child[split_idx] += sign * hw_child[split_idx]
            lb_c, val_c = eval_box(chart, c_child, hw_child)
            if val_c < best_upper:
                best_upper = val_c
            if lb_c < best_upper:
                heapq.heappush(heap, (lb_c, node_id, chart, c_child, hw_child))
                node_id += 1
        nodes_expanded += 1

    global_lb = heap[0][0] if heap else best_upper
    return global_lb, nodes_expanded


def solve_convex_roof(
    rho: np.ndarray,
    f: Callable[[np.ndarray], float],
    use_isotropic: bool = True,
    tol: float = 1e-7,
    max_iter: int = 25,
    seed: int = 0,
    n_stiefel_restarts: int = 2,
    modulus_f: Optional[Callable[[float], float]] = None,
    cert_tol: float = 1e-3,
    cert_max_nodes: int = 30_000,
) -> RoofResult:
    """Compute R_f(rho) via Isotropic Primal-Dual Column Generation (IPDCG-Cert).

    Parameters
    ----------
    rho : (d, d) Hermitian PSD matrix with trace 1.
    f : callable taking unit vector z in C^d and returning real float f(|z><z|).
    use_isotropic : if True, applies the exact congruence bijection T_rho to map
        (rho, f) -> (I_V/r, f_rho) before LP/pricing (eliminating boundary ill-conditioning).
    tol : stopping tolerance on primal-dual gap U - L_num.
    max_iter : max column-generation iterations.
    seed : RNG seed for deterministic reproducibility.
    n_stiefel_restarts : number of Stiefel warm-start runs (0 disables warm start).
    modulus_f : optional chord-distance modulus m_f(h) of f on C^d for rigorous
        branch-and-bound lower certification (recommended for r <= 3).
    """
    rho_V, eigvals_V, Q_V = validate_and_reduce_support(rho)
    r = len(eigvals_V)

    # Trivial rank-1 case
    if r == 1:
        z0 = Q_V[:, 0]
        val = float(f(z0))
        return RoofResult(
            upper_bound=val,
            dual_lower_num=val,
            certified_lower=val if modulus_f is not None else None,
            weights=np.array([1.0]),
            atoms_ambient=z0[None, :],
            witness_support=np.array([[val]], dtype=np.complex128),
            support_basis=Q_V,
            barycentre_error=0.0,
            iterations=0,
            n_rays_final=1,
        )

    rng = np.random.default_rng(seed)
    sq_eig = np.sqrt(eigvals_V)
    inv_sq_eig = 1.0 / sq_eig

    def f_supp(z_v: np.ndarray) -> float:
        return float(f(Q_V @ z_v))

    # Define working problem: either isotropic (I_r/r, f_rho) or direct (rho_V, f_supp)
    if use_isotropic:
        rho_work = np.eye(r, dtype=np.complex128) / float(r)

        def f_work(w: np.ndarray) -> float:
            # w unit in C^r; q = <w|rho_V|w> = sum eigvals_V * |w_i|^2
            v = sq_eig * w
            q = float(np.real(np.vdot(v, v)))
            return float(r) * q * f_supp(v / math.sqrt(q))
    else:
        rho_work = rho_V
        f_work = f_supp

    basis, _ = _hermitian_basis(r)
    b_target = np.array([float(np.real(np.trace(H @ rho_work))) for H in basis])

    # Initial ray dictionary: spanning seed + Stiefel warm-start rays + Haar random rays
    rays_list = list(_spanning_seed_rays(r))
    if n_stiefel_restarts > 0:
        n_stiefel_atoms = min(r * r, max(2 * r, 6))
        st_rays, _ = _stiefel_warm_start(f_supp, eigvals_V, n_stiefel_atoms, n_stiefel_restarts, rng)
        if st_rays is not None:
            for z_v in st_rays:
                if use_isotropic:
                    w = inv_sq_eig * z_v
                    w /= np.linalg.norm(w)
                    rays_list.append(w)
                else:
                    rays_list.append(z_v)
    for _ in range(4 * r):
        u = rng.standard_normal(r) + 1j * rng.standard_normal(r)
        u /= np.linalg.norm(u)
        rays_list.append(u)

    rays = np.array(rays_list, dtype=np.complex128)
    costs = np.array([f_work(z) for z in rays], dtype=float)

    best_dual = -float("inf")
    best_W_work = np.zeros((r, r), dtype=np.complex128)
    best_e_work = -float("inf")
    upper = float("inf")
    p_opt = None
    iters = 0

    for it in range(1, max_iter + 1):
        iters = it
        A_eq = _projectors_to_coords(rays, basis)  # (r^2, m)
        res_lp = linprog(
            c=costs,
            A_eq=A_eq,
            b_eq=b_target,
            bounds=(0.0, None),
            method="highs",
            options={"primal_feasibility_tolerance": 1e-10, "dual_feasibility_tolerance": 1e-10},
        )
        if not res_lp.success:
            raise RuntimeError(f"Master LP failed at iter {it}: {res_lp.message}")

        p_opt = np.maximum(res_lp.x, 0.0)
        upper = float(res_lp.fun)

        # Dual multipliers y satisfy A_eq^T y <= c, max b_target^T y = upper
        # In SciPy HiGHS, res_lp.eqlin.marginals gives dual y with c - A_eq^T y >= 0
        # Wait: check sign convention! linprog minimizes c^T x s.t. A_eq x = b_eq => marginals = -y or +y?
        # Verify directly: d(min)/d(b_eq) = y_dual, so b_target . y_dual == upper!
        y_raw = res_lp.eqlin.marginals
        if abs(float(np.dot(b_target, y_raw)) - upper) < abs(float(np.dot(b_target, -y_raw)) - upper):
            y_dual = y_raw
        else:
            y_dual = -y_raw
        W_work = sum(float(ya) * Ha for ya, Ha in zip(y_dual, basis))
        W_work = 0.5 * (W_work + W_work.conj().T)

        active_idx = np.where(p_opt > 1e-12)[0]
        active_rays = rays[active_idx]

        # Price witness W_work
        e_num, new_rays = _price_witness(
            f_work,
            W_work,
            r,
            active_rays,
            n_random_starts=max(6, 2 * r),
            rng=rng,
        )
        dual_val = float(np.real(np.trace(W_work @ rho_work))) + e_num
        if dual_val > best_dual:
            best_dual = dual_val
            best_W_work = W_work.copy()
            best_e_work = e_num

        if upper - best_dual <= tol:
            break

        # Append genuinely new rays
        added = 0
        for z_new in new_rays:
            if f_work(z_new) - float(np.real(np.vdot(z_new, W_work @ z_new))) < -1e-11:
                if not np.any(np.abs(rays @ z_new.conj()) > 1.0 - 1e-8):
                    rays = np.vstack([rays, z_new[None, :]])
                    costs = np.append(costs, f_work(z_new))
                    added += 1
        if added == 0:
            # Try a deeper random pricing burst before stopping
            e_num2, new_rays2 = _price_witness(f_work, W_work, r, active_rays, n_random_starts=20, rng=rng)
            dual_val2 = float(np.real(np.trace(W_work @ rho_work))) + e_num2
            if dual_val2 > best_dual:
                best_dual = dual_val2
                best_W_work = W_work.copy()
                best_e_work = e_num2
            for z_new in new_rays2:
                if f_work(z_new) - float(np.real(np.vdot(z_new, W_work @ z_new))) < -1e-11:
                    if not np.any(np.abs(rays @ z_new.conj()) > 1.0 - 1e-8):
                        rays = np.vstack([rays, z_new[None, :]])
                        costs = np.append(costs, f_work(z_new))
                        added += 1
            if added == 0:
                break

    # Extract active primal ensemble and map back from isotropic coordinates to support V and ambient C^d
    active = np.where(p_opt > 1e-12)[0]
    if use_isotropic:
        # Map w_i -> z_i = rho_V^{1/2} w_i / ||...||, p_phys_i = r * ||rho_V^{1/2} w_i||^2 * p_iso_i
        phys_weights = []
        phys_rays_V = []
        for idx in active:
            w = rays[idx]
            v = sq_eig * w
            q = float(np.real(np.vdot(v, v)))
            phys_weights.append(float(p_opt[idx]) * float(r) * q)
            phys_rays_V.append(v / math.sqrt(q))
        weights = np.array(phys_weights, dtype=float)
        weights /= np.sum(weights)
        rays_V = np.array(phys_rays_V, dtype=np.complex128)
        # Transform witness W_work (on isotropic problem: f_rho(w) - <w|W_work|w> >= e_work)
        # Notice: r <w|rho_V|w> f(Phi_rho(w)) - <w|W_work|w> >= e_work <w|w>
        # Substitute w = rho_V^{-1/2} z / ||rho_V^{-1/2} z||:
        #   r f(z) - <z| rho_V^{-1/2} (W_work + e_work I) rho_V^{-1/2} |z> >= 0
        # => W_phys = (1/r) * rho_V^{-1/2} (W_work + e_work I) rho_V^{-1/2} satisfies f(z) - <z|W_phys|z> >= 0
        #    and Tr(W_phys rho_V) = (1/r) Tr(W_work + e_work I) = Tr(W_work (I/r)) + e_work == best_dual!!
        W_shift = best_W_work + best_e_work * np.eye(r, dtype=np.complex128)
        W_phys = (1.0 / float(r)) * (inv_sq_eig[:, None] * W_shift * inv_sq_eig[None, :])
        W_phys = 0.5 * (W_phys + W_phys.conj().T)
    else:
        weights = p_opt[active]
        weights /= np.sum(weights)
        rays_V = rays[active]
        W_phys = best_W_work

    # Lift rays to ambient C^d and compute exact upper bound and barycentre error
    atoms_amb = (Q_V @ rays_V.T).T  # shape (m, d)
    atoms_amb /= np.linalg.norm(atoms_amb, axis=1, keepdims=True)
    upper_exact = float(sum(w * float(f(z)) for w, z in zip(weights, atoms_amb)))
    rho_rec = sum(w * np.outer(z, z.conj()) for w, z in zip(weights, atoms_amb))
    bary_err = float(np.linalg.norm(rho_rec - rho, ord="fro"))

    # Optional rigorous lower-bound certification via adaptive geodesic branch-and-bound on V
    cert_lower = None
    cert_nodes = 0
    if modulus_f is not None:
        e_cert, cert_nodes = certify_witness_bnb(
            f_supp, W_phys, modulus_f, tol=cert_tol, max_nodes=cert_max_nodes
        )
        cert_lower = float(np.real(np.trace(W_phys @ rho_V))) + e_cert

    return RoofResult(
        upper_bound=upper_exact,
        dual_lower_num=best_dual,
        certified_lower=cert_lower,
        weights=weights,
        atoms_ambient=atoms_amb,
        witness_support=W_phys,
        support_basis=Q_V,
        barycentre_error=bary_err,
        iterations=iters,
        n_rays_final=len(rays),
        cert_nodes=cert_nodes,
    )
