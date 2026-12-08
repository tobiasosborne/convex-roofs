"""The grid linear programme of plan item A8 (node al-grid), certified (code node co-grid).

Question.  For a state rho of rank r > 1 with support V and least positive eigenvalue lambda_min,
a finite set of rays of V with covering radius h, 0 < h^2 < lambda_min, and a continuous cost f,
A8 asserts
    U - m_f(h) - h * osc f / (lambda_min - h^2)  <=  roof_f(rho)  <=  U,
where U = min sum_i w_i f(z_i) over w >= 0 with sum_i w_i P_{z_i} = rho (the grid programme).
`grid_bound` returns the upper bound with its ensemble and the lower bound.

What is certified, and how.
  * h: the net of `net.py` (box charts) has a covering radius proved by construction; the code
    uses the exact rational bound h^2 <= (n_max/n_min)(r-1)/(2M^2) and refuses unless
    h^2 < lambda_lo, with lambda_lo <= lambda_min proved by an exact LDL test that
    B^dag rho B - lambda_lo G is positive definite (B an exact basis of V, G = B^dag B).
    Rays supplied by the caller are accepted only after an exact-interval covering check.
  * upper: the LP is solved in floating point (HiGHS).  Its support atoms get the float weights
    w~ (exact binary rationals); the residual Delta = rho - sum w~ P is absorbed exactly: for the
    least t = 2^-j with R = t rho + (1-t) Delta >= 0 (exact LDL test) the ensemble is
    (1-t) w~ on the LP atoms plus the r rank-one terms of the exact LDL factorisation of R.
    Its mean is rho exactly ("rationalise and repair", not the rf-continuity estimate).  Its cost
    is exact (polynomial cost) or enclosed by the cost's `enclose` (general cost).
  * lower: for any Hermitian W on V,
        roof_f(rho) >= Tr(W rho) + min_grid (f - y_W) - m_f(h) - h b(W)              (L_W)
    (every ray is within h of a grid ray; y_W moves by <= h b(W) there, b(W) the spread of W on
    V, and f by <= m_f(h)), and, since D = Tr(W rho) + min_grid(f - y_W) <= U by LP duality,
        roof_f(rho) >= D - m_f(h) - h osc f / (lambda_min - h^2)                     (L_A8)
    which is A8 with U replaced by its certified lower bound D.  W is the LP dual.  min_grid is
    evaluated in interval arithmetic (`ival.py`) over every grid ray; b(W), osc f and m_f are
    proved by exact LDL tests (polynomial costs) or supplied by the caller (general costs).
    `lower` = max(L_W, L_A8).
  * refine=True: column generation (local minimisation of f - y_W from the LP atoms, new atoms
    added to the LP) lowers the upper bound; the new ensemble is repaired exactly as above.

Costs (shared interface, waves/wave-03-tasks/_code-common.md):
  * polynomial: (k, K), K Hermitian d^k x d^k, f(P) = Tr(K P^{(x)k});
  * general: dict(f=callable on unit vectors, osc=..., lip=...) or tuple (f, osc, lip);
    optional keys: modulus (callable h -> m_f(h), used instead of lip*h) and enclose (callable
    on an exact vector, a list of (Fraction re, Fraction im), returning a rigorous (lo, hi) for f
    at its ray).  Without `enclose` the result is numerical (certified=False).

Command (example): bin/light -- .venv/bin/python src/co-grid/run_grid.py
Checks: test/co-grid/ (exact roofs first, then an independent LP and the independent checker
src/co-grid/check.py, which imports nothing from this file).
"""
from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))

import net as netmod  # noqa: E402
import qexact as qx  # noqa: E402
from ival import CIA, IA  # noqa: E402
from qexact import QI  # noqa: E402

DEFAULT_N_RAYS = 20000
MAX_RAYS = 3_000_000


class GridDomainError(ValueError):
    """Input outside the validated domain of grid_bound."""


# ======================================================================== input parsing


class Cost:
    """Parsed cost: kind 'pol' (k, K exact and float) or 'gen' (f, osc, modulus, enclose)."""

    def __init__(self, cost, d: int):
        self.d = d
        self.enclose = None
        self.modulus = None
        if isinstance(cost, tuple) and len(cost) == 2 and isinstance(cost[0], (int, np.integer)):
            self.kind = "pol"
            self.k = int(cost[0])
            K = np.asarray(cost[1], dtype=complex)
            if self.k < 1:
                raise GridDomainError("polynomial cost needs degree k >= 1")
            if K.shape != (d**self.k, d**self.k):
                raise GridDomainError(f"K has shape {K.shape}, expected {(d**self.k,) * 2}")
            if not np.allclose(K, K.conj().T, atol=1e-12 * (1 + np.abs(K).max())):
                raise GridDomainError("K is not Hermitian")
            self.K = (K + K.conj().T) / 2
            self.K_exact = qx.herm_part(qx.qmat(np.asarray(cost[1], dtype=complex)))
        else:
            self.kind = "gen"
            if isinstance(cost, dict):
                f, osc = cost["f"], cost["osc"]
                lip = cost.get("lip")
                self.modulus = cost.get("modulus")
                self.enclose = cost.get("enclose")
            elif isinstance(cost, tuple) and len(cost) == 3 and callable(cost[0]):
                f, osc, lip = cost
            else:
                raise GridDomainError("cost must be (k, K), (f, osc, lip) or dict(f=, osc=, lip=)")
            if not callable(f):
                raise GridDomainError("general cost: f must be callable")
            if osc is None or not np.isfinite(osc) or osc < 0:
                raise GridDomainError("general cost: osc must be a finite number >= 0")
            if self.modulus is None and (lip is None or not np.isfinite(lip) or lip < 0):
                raise GridDomainError("general cost: need a finite lip >= 0 or a modulus")
            self.f = f
            self.osc = float(osc)
            self.lip = None if lip is None else float(lip)

    def values(self, Z: np.ndarray) -> np.ndarray:
        """Float values at unit ambient vectors Z (n, d)."""
        if self.kind == "pol":
            T = Z
            for _ in range(self.k - 1):
                T = (T[:, :, None] * Z[:, None, :]).reshape(len(Z), -1)
            out = np.empty(len(Z))
            for s in range(0, len(Z), 20000):
                t = T[s : s + 20000]
                out[s : s + 20000] = np.real(np.sum(t.conj() * (t @ self.K.T), axis=1))
            return out
        return np.array([float(self.f(z)) for z in Z])

    def modulus_upper(self, h: float) -> float:
        if self.modulus is not None:
            return float(self.modulus(h))
        return self.lip * h


def _parse_rho(rho):
    """Exact Hermitian, trace-one copy of rho (list of lists of QI) and a float copy."""
    if isinstance(rho, list) or (isinstance(rho, np.ndarray) and rho.dtype == object):
        rq = [[QI.of(x) for x in row] for row in rho]
        rf = qx.to_complex(rq)
    else:
        rf = np.asarray(rho, dtype=complex)
        rq = qx.qmat(rf)
    if rf.ndim != 2 or rf.shape[0] != rf.shape[1]:
        raise GridDomainError("rho must be a square matrix")
    if not np.allclose(rf, rf.conj().T, atol=1e-12):
        raise GridDomainError("rho is not Hermitian")
    ev = np.linalg.eigvalsh((rf + rf.conj().T) / 2)
    if ev.min() < -1e-12:
        raise GridDomainError(f"rho is not positive semidefinite (eigenvalue {ev.min():.3g})")
    tr = np.trace(rf).real
    if abs(tr - 1) > 1e-9:
        raise GridDomainError(f"rho has trace {tr}, not 1")
    rq = qx.herm_part(rq)
    t = qx.trace(rq).re
    rq = qx.scal(QI(1 / t), rq)
    return rq, qx.to_complex(rq)


def _support(rq):
    """Exact basis B (d x r, orthogonal columns) of supp rho and squared column norms n_i."""
    d = len(rq)
    pivots, cols = qx.column_basis(rq)
    r = len(pivots)
    # coordinate support: rows outside `keep` vanish exactly and the principal block has rank r
    keep = [i for i in range(d) if any(not rq[i][j].is_zero() for j in range(d))]
    if len(keep) == r:
        B = [[qx.ONE if i == c else qx.ZERO for c in keep] for i in range(d)]
        return B, [Fraction(1)] * r, r
    orth = qx.gram_schmidt(cols)
    # rescale each column to squared norm ~ 1 by a rational factor
    scaled = []
    for v in orth:
        n = qx.inner(v, v).re
        s = Fraction(1 / math.sqrt(float(n))).limit_denominator(2**40)
        scaled.append([s * x for x in v])
    B = [[scaled[c][i] for c in range(r)] for i in range(d)]
    norms = [qx.inner(v, v).re for v in scaled]
    return B, norms, r


def _lambda_lower(BrB, norms):
    """Rational lambda_lo <= lambda_min, proved by exact positive definiteness of BrB - lam G."""
    r = len(norms)
    Gf = np.array([float(n) for n in norms])
    A = qx.to_complex(BrB)
    Ah = A / np.sqrt(np.outer(Gf, Gf))
    lam = float(np.linalg.eigvalsh((Ah + Ah.conj().T) / 2).min())
    if lam <= 0:
        raise GridDomainError("rho restricted to its support is not positive definite (numerically)")
    rel = 1e-12
    for _ in range(40):
        lam_lo = Fraction(lam * (1 - rel))
        test = [[BrB[i][j] - (QI(lam_lo * norms[i]) if i == j else qx.ZERO) for j in range(r)] for i in range(r)]
        if qx.is_pos_def(test):
            return lam_lo, lam
        rel *= 4
    raise RuntimeError("could not certify lambda_min")  # pragma: no cover


def _pencil_spread(A, Gd, symmetric_proj=None):
    """Rational (nu, mu) with nu*G < A < mu*G proved exactly, A Hermitian exact, Gd exact PD.

    With symmetric_proj = (Pi_exact, Pi_float): the pencil is taken on the range of Pi only, by
    shifting with c (returned) so that eigenvalue 0 of the complement is inside [nu, mu]:
    returns (nu, mu, c) with nu <= f - c <= mu.
    """
    Af = qx.to_complex(A)
    Gf = qx.to_complex(Gd)
    gi = np.diag(1 / np.sqrt(np.real(np.diag(Gf))))  # Gd is diagonal here
    H = gi @ Af @ gi
    H = (H + H.conj().T) / 2
    c = Fraction(0)
    if symmetric_proj is not None:
        Pi_f = symmetric_proj[1]
        w, v = np.linalg.eigh(Pi_f)
        S = v[:, w > 0.5]
        hs = np.linalg.eigvalsh(S.conj().T @ H @ S)
        c = Fraction((hs.max() + hs.min()) / 2)
        Pi_q = symmetric_proj[0]
        # Pi A Pi - c Pi G: equal to f - c on symmetric tensors, zero on their complement
        A = qx.matadd(qx.matmul(qx.matmul(Pi_q, A), Pi_q), qx.matmul(Pi_q, Gd), -QI(c))  # Pi commutes with Gd
        lo, hi = hs.min() - float(c), hs.max() - float(c)
    else:
        ev = np.linalg.eigvalsh(H)
        lo, hi = ev.min(), ev.max()
    n = len(A)
    scale = max(abs(lo), abs(hi), 1e-300)
    eps = 1e-12 * scale + 1e-300
    for _ in range(60):
        mu = Fraction(hi + eps)
        nu = Fraction(lo - eps)
        if symmetric_proj is not None:
            mu = max(mu, Fraction(eps))
            nu = min(nu, -Fraction(eps))
        up = [[QI(mu) * Gd[i][j] - A[i][j] for j in range(n)] for i in range(n)]
        dn = [[A[i][j] - QI(nu) * Gd[i][j] for j in range(n)] for i in range(n)]
        if qx.is_pos_def(up) and qx.is_pos_def(dn):
            return nu, mu, c
        eps *= 4
    raise RuntimeError("could not certify a spread")  # pragma: no cover


def _sym_projector(r: int, k: int):
    """Exact and float projector onto Sym^k C^r inside (C^r)^{(x)k}."""
    import itertools

    n = r**k
    perms = list(itertools.permutations(range(k)))
    P = np.zeros((n, n))
    for idx in itertools.product(range(r), repeat=k):
        a = np.ravel_multi_index(idx, (r,) * k)
        for p in perms:
            b = np.ravel_multi_index(tuple(idx[i] for i in p), (r,) * k)
            P[a, b] += 1.0
    P /= len(perms)
    Pq = [[QI(Fraction(int(round(P[i, j] * len(perms))), len(perms))) for j in range(n)] for i in range(n)]
    return Pq, P


def _kron_power_vec(c, k):
    out = c
    for _ in range(k - 1):
        out = [a * b for a in out for b in c]
    return out


# ======================================================================== the main routine


def grid_bound(
    cost,
    rho,
    h=None,
    n_rays=None,
    seed=0,
    rays=None,
    refine=False,
    refine_iters=8,
    max_rays=MAX_RAYS,
):
    """Certified grid bounds lower <= roof_f(rho) <= upper (A8, node al-grid).

    Parameters: cost (see module docstring); rho (d x d, floats are read as exact binary
    rationals, renormalised to trace one exactly); h (requested covering radius; the net used has
    certified radius <= h); n_rays (alternatively, a budget for the net size; default 20000);
    rays (optional user rays, (n, d), with h their claimed covering radius on the rays of the
    support, checked); refine (column generation for the upper bound); seed (only for the order
    of local searches; the result is deterministic given seed).

    Returns dict(upper, lower, ensemble, h, certified, info).
    """
    t0 = time.time()
    rng = np.random.default_rng(seed)
    rq, rf = _parse_rho(rho)
    d = len(rq)
    c = Cost(cost, d)
    B, norms, r = _support(rq)
    if r < 2:
        raise GridDomainError("rank 1: rho is a pure state and roof_f(rho) = f(rho); A8 needs r > 1")
    n_ratio = max(norms) / min(norms)
    Gd = [[QI(norms[i]) if i == j else qx.ZERO for j in range(r)] for i in range(r)]
    Bdag = qx.adj(B)
    BrB = qx.matmul(qx.matmul(Bdag, rq), B)  # = G M_rho G
    Mrho = [[BrB[i][j] / QI(norms[i] * norms[j]) for j in range(r)] for i in range(r)]
    lam_lo, lam_num = _lambda_lower(BrB, norms)

    # ------------------------------------------------------------------ the net and h
    if rays is not None:
        if h is None:
            raise GridDomainError("supplied rays need a claimed covering radius h")
        h2_claim = Fraction(float(h)) ** 2
        if h2_claim >= lam_lo:
            raise GridDomainError(
                f"h^2 = {float(h2_claim):.4g} >= lambda_min ~ {lam_num:.4g}: A8 needs h^2 < lambda_min "
                "(without it the lower end can exceed the upper, two-pole qubit grid)"
            )
        C, M = _user_rays_coeffs(rays, B, norms), None
        h2 = h2_claim
        _check_user_cover(C, norms, Fraction(float(h)), r)
    else:
        if h is not None:
            if not (h > 0):
                raise GridDomainError("h must be > 0")
            if Fraction(float(h)) ** 2 >= lam_lo:
                raise GridDomainError(
                    f"h^2 = {float(h)**2:.4g} >= lambda_min ~ {lam_num:.4g}: A8 needs h^2 < lambda_min "
                    "(without it the lower end can exceed the upper, two-pole qubit grid)"
                )
            M = netmod.choose_M(r, float(h), float(n_ratio))
        else:
            M = netmod.M_for_budget(r, n_rays if n_rays is not None else DEFAULT_N_RAYS)
        h2 = netmod.covering_h2_bound(r, M, n_ratio)
        if h2 >= lam_lo:
            raise GridDomainError(
                f"net radius^2 {float(h2):.4g} >= lambda_min ~ {lam_num:.4g}; increase n_rays or lower h"
            )
        size = netmod.net_size(r, M)
        if size > max_rays:
            raise GridDomainError(f"net would have {size} rays > max_rays = {max_rays}")
        C = netmod.box_net(r, M)  # Gaussian integers, scale 2M
    h_up = qx.sqrt_upper(h2)

    # ------------------------------------------------------------------ float geometry
    Bf = qx.to_complex(B)  # d x r
    sq = np.sqrt(np.array([float(n) for n in norms]))
    Y = C * sq[None, :]
    Y = Y / np.linalg.norm(Y, axis=1, keepdims=True)  # orthonormal coords of V
    Qf = Bf / sq[None, :]  # d x r, orthonormal columns (numerically)
    Z = Y @ Qf.T  # ambient unit vectors
    t1 = time.time()
    fvals = c.values(Z)
    t2 = time.time()
    rho_on = Qf.conj().T @ rf @ Qf

    # ------------------------------------------------------------------ LP on the grid
    lp = _solve_lp(Y, fvals, rho_on)
    t3 = time.time()
    U_float = lp["value"]

    # ------------------------------------------------------------------ exact upper (grid)
    atoms_c = [C[i] for i in lp["support"]]
    atoms_w = [lp["w"][i] for i in lp["support"]]
    ens = _repair(atoms_c, atoms_w, Mrho, norms)
    upper_grid, upper_grid_cert = _ensemble_value(c, ens, B, norms)
    t4 = time.time()

    # ------------------------------------------------------------------ certified lower bound
    Kc = None
    if c.kind == "pol":
        Kc = _coef_cost_matrix(c.K_exact, B, c.k)
        Pi = _sym_projector(r, c.k)
        Gk = Gd
        for _ in range(c.k - 1):
            Gk = qx.kron(Gk, Gd)
        nu_f, mu_f, cshift = _pencil_spread(Kc, Gk, symmetric_proj=Pi)
        spread_f = (nu_f, mu_f, cshift)
        osc_hi = mu_f - nu_f
        q = 1 - (1 - h2) ** c.k
        mf = osc_hi * qx.sqrt_upper(q)
        mf_certified = True
        kappa_f = osc_hi * (qx.sqrt_upper(Fraction(3 * c.k * c.k - 2 * c.k)) + c.k)
    else:
        osc_hi = Fraction(c.osc)
        mf = Fraction(c.modulus_upper(float(h_up)))
        spread_f = None
        kappa_f = None
        mf_certified = c.enclose is not None
    asin2 = h2 / (1 - h2)  # arcsin(h)^2 <= tan(arcsin h)^2 = h^2/(1-h^2)

    def lower_for(W_on):
        Wc = _rational_witness(W_on, sq)
        D_lo, gmin_float, fmax_hi = _grid_dual_lower(c, Wc, Kc, C, B, norms, Mrho)
        nu_w, mu_w, _ = _pencil_spread(Wc, Gd)
        b_hi = mu_w - nu_w
        LW = D_lo - mf - h_up * b_hi
        LA8 = D_lo - mf - h_up * osc_hi / (lam_lo - h2)
        # al-grid Statement 2(c) with b_* = (M_G - U)/(lambda_min - h^2), U replaced by D <= U
        LA8s = D_lo - mf - h_up * max(fmax_hi - D_lo, Fraction(0)) / (lam_lo - h2)
        # second-order bound (al-grid 2(d)/3(a) under H4), polynomial costs: kappa_f proved in the docstring
        LC2 = None
        if kappa_f is not None:
            LC2 = D_lo - (kappa_f + 2 * b_hi) / 2 * asin2
        cands = [LW, LA8, LA8s] + ([LC2] if LC2 is not None else [])
        return dict(
            Wc=Wc, D_lo=D_lo, b_hi=b_hi, L_W=LW, L_A8=LA8, L_A8s=LA8s, L_C2=LC2, best=max(cands),
            gmin_float=gmin_float, spread_W=(nu_w, mu_w), fmax_hi=fmax_hi,
        )

    low_grid = lower_for(lp["W_on"])
    t5 = time.time()

    best_ens, upper_best, upper_best_cert = ens, upper_grid, upper_grid_cert
    low_best = low_grid
    refine_info = None
    if refine:
        rf_res = _refine(c, Y, fvals, rho_on, Qf, lp, refine_iters, rng)
        mv_y, mv_w, mv_val = _move_atoms(c, Qf, rho_on, rf_res["atoms_y"], rf_res["atoms_w"])
        ens_r = _repair(
            [np.asarray(v) / sq for v in mv_y],
            mv_w,
            Mrho,
            norms,
        )
        up_r, up_r_cert = _ensemble_value(c, ens_r, B, norms)
        low_r = lower_for(rf_res["W_on"])
        refine_info = dict(
            U_float=rf_res["value"],
            moved_float=mv_val,
            upper=float(up_r),
            iterations=rf_res["iterations"],
            n_new_atoms=rf_res["n_new"],
            gain_upper=float(upper_grid - up_r),
            lower=float(low_r["best"]),
            lower_W=float(low_r["L_W"]),
            lower_A8=float(low_r["L_A8"]),
        )
        if up_r < upper_best:
            best_ens, upper_best, upper_best_cert = ens_r, up_r, up_r_cert
        if low_r["best"] > low_best["best"]:
            low_best = low_r
    t6 = time.time()

    lower_exact = low_best["best"]
    certified = bool(upper_best_cert and mf_certified and (c.kind == "pol" or c.enclose is not None))
    ensemble = _ensemble_out(best_ens, B, norms)
    info = dict(
        r=r,
        d=d,
        M=M,
        n_rays=int(len(C)),
        h2_bound=h2,
        lambda_min_lower=lam_lo,
        lambda_min_float=lam_num,
        osc_upper=osc_hi,
        m_f_h=mf,
        U_lp_float=U_float,
        upper_grid=upper_grid,
        upper_grid_float=float(upper_grid),
        lower_W=low_best["L_W"],
        lower_A8=low_best["L_A8"],
        lower_A8_star=low_best["L_A8s"],
        lower_C2=low_best["L_C2"],
        grid_fmax_upper=low_best["fmax_hi"],
        kappa_f=kappa_f,
        lower_grid_W=low_grid["L_W"],
        lower_grid_A8=low_grid["L_A8"],
        D_lower=low_best["D_lo"],
        b_W_upper=low_best["b_hi"],
        a8_constant=osc_hi / (lam_lo - h2),
        repair_t=ens["t"],
        n_lp_atoms=len(atoms_c),
        refine=refine_info,
        witness_coef=low_best["Wc"],
        spread_W=low_best["spread_W"],
        spread_f=spread_f,
        n_ratio=n_ratio,
        support_basis=B,
        support_norms=norms,
        rho_exact=rq,
        grid_coeffs=C,
        cost_kind=c.kind,
        times=dict(f=t2 - t1, lp=t3 - t2, upper=t4 - t3, lower=t5 - t4, refine=t6 - t5, total=time.time() - t0),
        certified_parts=dict(
            h="proved by construction" if rays is None else "checked (interval cover test)",
            upper="exact" if upper_best_cert else "numerical",
            lower="exact/interval" if certified else "relative to supplied osc/modulus, numerical f",
        ),
    )
    return dict(
        upper=qx.frac_ceil_float(upper_best) if isinstance(upper_best, Fraction) else float(upper_best),
        lower=qx.frac_floor_float(lower_exact),
        ensemble=ensemble,
        h=qx.frac_ceil_float(h_up),
        certified=certified,
        info=info,
    )


# ======================================================================== LP


def _herm_coords(r):
    """Index map for the real orthonormal coordinates of r x r Hermitian matrices."""
    idx = [(a, a, 0) for a in range(r)]
    idx += [(a, b, 1) for a in range(r) for b in range(a + 1, r)]
    idx += [(a, b, 2) for a in range(r) for b in range(a + 1, r)]
    return idx


def _vecs_to_coords(Y):
    """Rows: coordinates of y y^dag for unit rows y of Y (n, r) -> (r^2, n)."""
    n, r = Y.shape
    out = np.empty((r * r, n))
    s2 = math.sqrt(2)
    for m, (a, b, kind) in enumerate(_herm_coords(r)):
        if kind == 0:
            out[m] = np.abs(Y[:, a]) ** 2
        else:
            p = Y[:, a] * Y[:, b].conj()
            out[m] = s2 * (p.real if kind == 1 else p.imag)
    return out


def _mat_to_coords(X):
    r = X.shape[0]
    s2 = math.sqrt(2)
    out = []
    for a, b, kind in _herm_coords(r):
        if kind == 0:
            out.append(X[a, a].real)
        else:
            out.append(s2 * (X[a, b].real if kind == 1 else X[a, b].imag))
    return np.array(out)


def _coords_to_mat(y, r):
    W = np.zeros((r, r), dtype=complex)
    s2 = math.sqrt(2)
    for m, (a, b, kind) in enumerate(_herm_coords(r)):
        if kind == 0:
            W[a, a] = y[m]
        elif kind == 1:
            W[a, b] += y[m] / s2
            W[b, a] += y[m] / s2
        else:
            W[a, b] += 1j * y[m] / s2
            W[b, a] -= 1j * y[m] / s2
    return W


def _solve_lp(Y, fvals, rho_on):
    r = Y.shape[1]
    A = _vecs_to_coords(Y)
    b = _mat_to_coords(rho_on)
    res = linprog(fvals, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    if res.status != 0:
        raise RuntimeError(f"grid LP failed: {res.message}")
    w = res.x
    y = res.eqlin.marginals
    W_on = _coords_to_mat(y, r)
    support = np.nonzero(w > 1e-14)[0]
    return dict(value=float(res.fun), w=w, y=y, W_on=W_on, support=list(support))


# ======================================================================== exact repair of the mean


def _repair(atoms_c, atoms_w, Mrho, norms):
    """Ensemble with mean exactly rho: (1-t) w~ on the LP atoms plus the LDL atoms of R.

    Works in coefficient space: a ray Bc has coefficient matrix c c^dag / (c^dag G c), and rho
    has M_rho; mean rho exactly iff sum_i w_i c_i c_i^dag/(c_i^dag G c_i) = M_rho.
    """
    r = len(norms)
    cs = [qx.qvec(np.asarray(cv)) for cv in atoms_c]
    ws = [Fraction(float(w)) for w in atoms_w]
    mats = []
    sigma = qx.zeros(r, r)
    for cv, w in zip(cs, ws):
        nG = sum((norms[i] * cv[i].abs2() for i in range(r)), Fraction(0))
        Mi = qx.scal(QI(1 / nG), qx.outer(cv, cv))
        mats.append(Mi)
        sigma = qx.matadd(sigma, Mi, QI(w))
    Delta = qx.matadd(Mrho, sigma, -1)
    t = Fraction(1, 2**52)
    while True:
        R = qx.matadd(qx.scal(QI(t), Mrho), qx.scal(QI(1 - t), Delta))
        L, D, ok = qx.ldl(R)
        if ok:
            break
        if t >= 1:
            raise RuntimeError("repair failed: M_rho not positive definite")  # pragma: no cover
        t = min(Fraction(1), 2 * t)
    atoms = [(cv, (1 - t) * w) for cv, w in zip(cs, ws) if w > 0]
    # LDL atoms: R = sum_j D_j l_j l_j^dag, l_j column j of L
    for j in range(r):
        lj = [L[i][j] for i in range(r)]
        nG = sum((norms[i] * lj[i].abs2() for i in range(r)), Fraction(0))
        atoms.append((lj, D[j] * nG))
    # exact verification of the mean (cheap, r x r)
    mean = qx.zeros(r, r)
    for cv, w in atoms:
        nG = sum((norms[i] * cv[i].abs2() for i in range(r)), Fraction(0))
        mean = qx.matadd(mean, qx.scal(QI(w / nG), qx.outer(cv, cv)))
    if mean != Mrho:
        raise RuntimeError("repair: mean is not exactly rho")  # pragma: no cover
    if any(w < 0 for _, w in atoms):
        raise RuntimeError("repair: negative weight")  # pragma: no cover
    return dict(atoms=atoms, t=t)


def _ambient(B, cv):
    d, r = len(B), len(cv)
    return [sum((B[i][a] * cv[a] for a in range(r)), qx.ZERO) for i in range(d)]


def _coef_cost_matrix(K_exact, B, k):
    """K' = (B^dag)^{(x)k} K B^{(x)k}, exact (r^k x r^k)."""
    Bk = B
    for _ in range(k - 1):
        Bk = qx.kron(Bk, B)
    return qx.matmul(qx.matmul(qx.adj(Bk), K_exact), Bk)


def _ensemble_value(c: Cost, ens, B, norms):
    """Exact value (polynomial) or rigorous upper end (enclosure); numerical otherwise."""
    r = len(norms)
    if c.kind == "pol":
        Kc = _coef_cost_matrix(c.K_exact, B, c.k)
        total = Fraction(0)
        for cv, w in ens["atoms"]:
            t = _kron_power_vec(cv, c.k)
            num = qx.inner(t, qx.matvec(Kc, t)).re
            nG = sum((norms[i] * cv[i].abs2() for i in range(r)), Fraction(0))
            total += w * num / nG**c.k
        return total, True
    if c.enclose is not None:
        total = Fraction(0)
        for cv, w in ens["atoms"]:
            v = _ambient(B, cv)
            lo, hi = c.enclose([(x.re, x.im) for x in v])
            total += w * Fraction(hi)
        return total, True
    total = 0.0
    for cv, w in ens["atoms"]:
        v = qx.to_complex([_ambient(B, cv)])[0]
        total += float(w) * float(c.f(v / np.linalg.norm(v)))
    return total, False


def _ensemble_out(ens, B, norms):
    weights, rays, rays_exact, w_exact = [], [], [], []
    for cv, w in ens["atoms"]:
        v = _ambient(B, cv)
        vf = qx.to_complex([v])[0]
        rays.append(vf / np.linalg.norm(vf))
        weights.append(float(w))
        rays_exact.append([(x.re, x.im) for x in v])
        w_exact.append(w)
    return dict(weights=np.array(weights), rays=np.array(rays), weights_exact=w_exact, rays_exact=rays_exact)


# ======================================================================== the certified grid minimum


def _rational_witness(W_on, sq):
    """Exact Hermitian W' in coefficient space with y_W(Bc) = c^dag W' c / c^dag G c."""
    Wf = (W_on * sq[:, None]) * sq[None, :]
    r = len(sq)
    out = qx.zeros(r, r)
    for a in range(r):
        out[a][a] = QI(Fraction(float(Wf[a, a].real)))
        for b in range(a + 1, r):
            x = QI.of(complex(Wf[a, b]))
            out[a][b] = x
            out[b][a] = x.conj()
    return out


def _cia_const(x: QI) -> CIA:
    return CIA.const(x.re, x.im)


def _herm_form(Hq, T):
    """Interval enclosure of Re(t^dag H t) for rows t of T (list of CIA columns), H exact."""
    n = len(Hq)
    acc = None
    for i in range(n):
        hii = Hq[i][i].re
        if hii != 0:
            term = IA.const(hii) * T[i].abs2()
            acc = term if acc is None else acc + term
        for j in range(i + 1, n):
            hij = Hq[i][j]
            if hij.is_zero():
                continue
            # 2 Re(conj(t_i) h_ij t_j)
            p = T[i].conj() * T[j]
            term = (IA.const(2 * hij.re) * p.re) - (IA.const(2 * hij.im) * p.im)
            acc = term if acc is None else acc + term
    if acc is None:
        acc = IA.exact(np.zeros(len(T[0].re.lo)))
    return acc


def _grid_dual_lower(c: Cost, Wc, Kc, C, B, norms, Mrho):
    """Certified D_lo <= Tr(W rho) + min over grid rays of (f - y_W)."""
    r = C.shape[1]
    n = len(C)
    trW = sum((Wc[i][j] * Mrho[j][i] for i in range(r) for j in range(r)), qx.ZERO).re
    gmin_lo = math.inf
    fmax_hi = -math.inf
    gmin_float = math.inf
    step = 50000
    for s in range(0, n, step):
        Cs = C[s : s + step]
        # the coefficients are floats, hence exact numbers; every operation below rounds outward
        cols = [CIA.exact(Cs[:, a]) for a in range(r)]
        nG = None
        for a in range(r):
            term = IA.const(norms[a]) * cols[a].abs2()
            nG = term if nG is None else nG + term
        yW = _herm_form(Wc, cols) / nG
        if c.kind == "pol":
            T = cols
            for _ in range(c.k - 1):
                T = [x * y for x in T for y in cols]
            den = nG
            for _ in range(c.k - 1):
                den = den * nG
            fI = _herm_form(Kc, T) / den
            g = fI - yW
            gmin_float = min(gmin_float, float(np.min((fI.lo + fI.hi) / 2 - (yW.lo + yW.hi) / 2)))
        else:
            if c.enclose is not None:
                lo = np.empty(len(Cs))
                hi = np.empty(len(Cs))
                for i, cv in enumerate(Cs):
                    v = _ambient(B, [QI.of(complex(x)) for x in cv])
                    elo, ehi = c.enclose([(x.re, x.im) for x in v])
                    lo[i] = qx.frac_floor_float(Fraction(elo))
                    hi[i] = qx.frac_ceil_float(Fraction(ehi))
                fI = IA(lo, hi)
            else:
                Bf = qx.to_complex(B)
                Z = Cs @ Bf.T
                Z = Z / np.linalg.norm(Z, axis=1, keepdims=True)
                fv = c.values(Z)
                fI = IA(fv, fv)
            g = fI - yW
            gmin_float = min(gmin_float, float(np.min(fI.lo - (yW.lo + yW.hi) / 2)))
        gmin_lo = min(gmin_lo, g.min_lo())
        fmax_hi = max(fmax_hi, float(np.max(fI.hi)))
    return trW + Fraction(gmin_lo), gmin_float, Fraction(fmax_hi)


# ======================================================================== supplied rays


def _user_rays_coeffs(rays, B, norms):
    """Coefficients c (exact floats) with B c = v exactly for each supplied ray v; refuse otherwise."""
    rays = np.asarray(rays, dtype=complex)
    d, r = len(B), len(norms)
    if rays.ndim != 2 or rays.shape[1] != d:
        raise GridDomainError(f"rays must have shape (n, {d})")
    Bdag = qx.adj(B)
    out = []
    for v in rays:
        vq = qx.qvec(v)
        cv = [qx.inner([B[i][a] for i in range(d)], vq) / QI(norms[a]) for a in range(r)]
        if _ambient(B, cv) != vq:
            raise GridDomainError("a supplied ray is not in the support of rho")
        if all(x.is_zero() for x in cv):
            raise GridDomainError("a supplied ray is zero")
        cf = np.array([complex(x) for x in cv])
        if any(QI.of(complex(x)) != y for x, y in zip(cf, cv)):
            raise GridDomainError("supplied ray coefficients are not exact floats; pass rays in a coordinate support")
        out.append(cf)
    del Bdag
    return np.array(out)


def _check_user_cover(C, norms, h: Fraction, r: int, max_M: int = 64):
    """Prove that every ray of V is within h of a supplied ray, via the box-chart cells.

    For cells of radius eps (net of parameter M'), each cell centre must be within h - eps of a
    supplied ray (interval test of dist^2); the triangle inequality for dist then gives h.
    """
    n_ratio = max(norms) / min(norms)
    Cu = C
    G = np.array([float(x) for x in norms])
    Yu = Cu * np.sqrt(G)[None, :]
    Yu = Yu / np.linalg.norm(Yu, axis=1, keepdims=True)
    M = 2
    while M <= max_M:
        eps = qx.sqrt_upper(netmod.covering_h2_bound(r, M, n_ratio))
        if eps < h:
            cells = netmod.box_net(r, M)
            Yc = cells * np.sqrt(G)[None, :]
            Yc = Yc / np.linalg.norm(Yc, axis=1, keepdims=True)
            ok = True
            # nearest supplied ray (numerically), then an interval test for that pair
            ov = np.abs(Yc.conj() @ Yu.T) ** 2
            nearest = np.argmax(ov, axis=1)
            target = (h - eps) ** 2
            d2 = _dist2_interval(cells, Cu[nearest], norms)
            if np.all(d2.hi <= qx.frac_floor_float(target)):
                return M
            ok = False
            del ok
        M *= 2
    raise GridDomainError("could not certify the claimed covering radius h for the supplied rays")


def _dist2_interval(U, V, norms) -> IA:
    """Interval enclosure of dist^2 = 1 - |<u,v>_G|^2/(|u|_G^2 |v|_G^2), rows of U, V exact floats."""
    r = U.shape[1]
    cu = [CIA.exact(U[:, a]) for a in range(r)]
    cv = [CIA.exact(V[:, a]) for a in range(r)]
    ip = None
    nu = None
    nv = None
    for a in range(r):
        g = norms[a]
        t = cu[a].conj() * cv[a]
        t = CIA(IA.const(g) * t.re, IA.const(g) * t.im)
        ip = t if ip is None else ip + t
        x = IA.const(g) * cu[a].abs2()
        y = IA.const(g) * cv[a].abs2()
        nu = x if nu is None else nu + x
        nv = y if nv is None else nv + y
    return IA.const(Fraction(1)) - ip.abs2() / (nu * nv)


# ======================================================================== refinement (column generation)


def _refine(c: Cost, Y, fvals, rho_on, Qf, lp, iters, rng):
    """Lower the upper bound by adding locally optimal rays (minima of f - y_W) to the LP.

    Column generation: with W the current LP dual, f - y_W >= 0 on every column; a local minimum
    of f - y_W below zero is a ray whose column lowers the LP value.  Starts: the LP support,
    the 8 grid rays with smallest f - y_W, and 4 random rays (rng).  Stops when no start finds a
    negative minimum, or when the value has not moved by 1e-13 for 3 rounds, or after `iters`.
    """
    r = Y.shape[1]
    Yall = Y
    fall = fvals
    cur = lp
    n_new = 0
    stall = 0

    def fz(y):
        z = Qf @ y
        return float(c.values((z / np.linalg.norm(z))[None, :])[0])

    Ks = None
    if c.kind == "pol":
        # K in orthonormal coordinates of V, symmetrised, as a tensor with 2k indices
        Qk = Qf
        for _ in range(c.k - 1):
            Qk = np.kron(Qk, Qf)
        Kon = Qk.conj().T @ c.K @ Qk
        import itertools

        perms = list(itertools.permutations(range(c.k)))
        T = Kon.reshape((r,) * (2 * c.k))
        Ts = np.zeros_like(T)
        for p in perms:
            for q in perms:
                Ts += T.transpose(list(p) + [c.k + i for i in q])
        Ks = Ts / len(perms) ** 2

    def g_and_grad(x, W):
        y = x[:r] + 1j * x[r:]
        N = np.vdot(y, y).real
        Wy = W @ y
        yWy = np.vdot(y, Wy).real
        if Ks is None:
            return fz(y) - yWy / N, None
        k = c.k
        v = Ks
        for _ in range(k):
            v = v @ y  # contract the last (ket) index each time
        # v has k bra indices left: F = conj(y)^k . v
        u = v
        for _ in range(k - 1):
            u = u @ y.conj()
        F = np.vdot(y, u).real
        dF = k * u  # dF/d conj(y)
        G = dF / N**k - k * F * y / N ** (k + 1) - Wy / N + yWy * y / N**2
        return F / N**k - yWy / N, np.concatenate([2 * G.real, 2 * G.imag])

    it = 0
    for it in range(1, iters + 1):
        W = cur["W_on"]
        gvals = fall - np.real(np.einsum("ni,ij,nj->n", Yall.conj(), W, Yall))
        starts = [Yall[i] for i in cur["support"]]
        starts += [Yall[i] for i in np.argsort(gvals)[:8]]
        rnd = rng.standard_normal((4, r)) + 1j * rng.standard_normal((4, r))
        starts += list(rnd / np.linalg.norm(rnd, axis=1, keepdims=True))
        viol = []
        for y0 in starts:
            x0 = np.concatenate([y0.real, y0.imag]) + 1e-7 * rng.standard_normal(2 * r)

            if Ks is None:
                res = minimize(lambda x: g_and_grad(x, W)[0], x0, method="BFGS", options=dict(gtol=1e-11, maxiter=600))
            else:
                res = minimize(lambda x: g_and_grad(x, W), x0, jac=True, method="BFGS", options=dict(gtol=1e-12, maxiter=600))
            if res.fun < -1e-12:
                y = res.x[:r] + 1j * res.x[r:]
                viol.append(y / np.linalg.norm(y))
        if not viol:
            break
        Ynew = np.array(viol)
        fnew = np.array([fz(y) for y in Ynew])
        Yall = np.vstack([Yall, Ynew])
        fall = np.concatenate([fall, fnew])
        n_new += len(viol)
        prev = cur["value"]
        cur = _solve_lp(Yall, fall, rho_on)
        stall = stall + 1 if prev - cur["value"] < 1e-13 else 0
        if stall >= 3:
            break
    return dict(**_pack(cur, Yall), iterations=it, n_new=n_new)


def _move_atoms(c: Cost, Qf, rho_on, atoms_y, atoms_w, maxiter=500):
    """Move the atoms of an ensemble keeping its mean: optimise over isometries (fd-ensembles).

    With rho_on = E diag(s) E^dag, every list of m weighted vectors psi_i = sqrt(p_i) z_i with
    sum_i psi_i psi_i^dag = rho_on is psi_i = sum_a V_ia sqrt(s_a) e_a for an isometry V (m x r)
    (fd-ensembles, Statement 2, finite form).  Parametrise V = A (A^dag A)^(-1/2) by an
    unconstrained A and minimise J(A) = sum_i |psi_i|^2 f(psi_i/|psi_i|) (L-BFGS, numerical
    gradient).  Returns atoms (unit vectors, orthonormal coordinates of V) and weights; the mean
    is rho_on up to rounding and is repaired exactly afterwards.
    """
    r = len(rho_on)
    s, E = np.linalg.eigh((rho_on + rho_on.conj().T) / 2)
    s = np.clip(s, 1e-300, None)
    X = np.array([math.sqrt(w) * y for y, w in zip(atoms_y, atoms_w)])  # m x r
    V0 = (X @ E.conj()) / np.sqrt(s)[None, :]  # x_ia / sqrt(s_a), x_ia = <e_a, X_i>
    m = len(V0)

    def vecs(a):
        A = a[: m * r].reshape(m, r) + 1j * a[m * r :].reshape(m, r)
        H = A.conj().T @ A
        w, U = np.linalg.eigh(H)
        V = A @ (U / np.sqrt(w)) @ U.conj().T
        return (V * np.sqrt(s)[None, :]) @ E.T  # psi_i in orthonormal coordinates

    def J(a):
        P = vecs(a)
        p = np.real(np.sum(P.conj() * P, axis=1))
        keep = p > 1e-300
        Z = (P[keep] / np.sqrt(p[keep])[:, None]) @ Qf.T
        return float(np.dot(p[keep], c.values(Z)))

    a0 = np.concatenate([V0.real.ravel(), V0.imag.ravel()])
    res = minimize(J, a0, method="L-BFGS-B", options=dict(maxiter=maxiter, ftol=1e-15, gtol=1e-12))
    P = vecs(res.x)
    p = np.real(np.sum(P.conj() * P, axis=1))
    keep = p > 1e-15
    return [P[i] / math.sqrt(p[i]) for i in np.nonzero(keep)[0]], [p[i] for i in np.nonzero(keep)[0]], float(res.fun)


def _pack(cur, Yall):
    sup = cur["support"]
    return dict(
        value=cur["value"],
        W_on=cur["W_on"],
        atoms_y=[Yall[i] for i in sup],
        atoms_w=[cur["w"][i] for i in sup],
    )


# ======================================================================== the A8 formula itself


def a8_lower_formula(U, m_f_h, h, osc, lam_min):
    """The bare A8 expression U - m_f(h) - h osc/(lambda_min - h^2); refuses h^2 >= lambda_min."""
    if h * h >= lam_min:
        raise GridDomainError("A8 needs h^2 < lambda_min")
    return U - m_f_h - h * osc / (lam_min - h * h)
