"""co-interval / interval.py -- certified two-sided intervals for a roof (code node `co-interval`).

Question.  Combine the level lower bounds of `co-level` (L_N^pol of `bo-lift`, L_N^S of
`bo-formation`) with the grid bounds of `co-grid` (upper bound from an ensemble of mean ρ; lower
bounds L_W (weak duality on a covering grid) and L_A8 (plan item A8, node `al-grid`)) into
    roof_interval(cost, ρ)           ->  L ≤ roof_f(ρ) ≤ U
    formation_interval(ρ, d_A, d_B)  ->  L ≤ E_F(ρ)   ≤ U
and re-check every side that is reported as certified with the independent checker
`interval_certify.py`, which imports nothing from co-level or co-grid.

The state.  ρ is read as the exact rational matrix ρ_* = Herm(ρ̂)/Tr ρ̂ of the float input ρ̂
(as co-grid does); every certified statement is about ρ_*.

Costs (shared interface of wave 3): polynomial `(k, K)`, K Hermitian d^k × d^k with
f(P) = Tr(K P^{⊗k}); or general `dict(f=, osc=, lip=)` (optional `modulus`, `enclose`).
Formation uses the entropy of entanglement S(σ_A) in bits, with
  osc = log2 min(d_A, d_B),
  modulus m(h) = h log2(d-1) + h2(h) for h ≤ 1 - 1/d, log2 d beyond (d = min(d_A, d_B)):
the Fannes--Audenaert bound (Winter 2015, Lemma 1, refs/winter-2015-tight-continuity-1507.07775)
applied to the reduced states, whose half trace distance is at most dist(P, Q) (partial trace
does not increase the trace norm).  It is not Lipschitz at h = 0.

What is certified.  A side is reported `certified` when (i) the sibling module's own checker says
so and (ii) for the lower level bounds and for the upper bound, `interval_certify.py` re-proves the bound
from the returned certificate (field W, resp. ensemble).  The grid lower bounds are certified by
co-grid's checker only (not re-proved here); L_A8 depends on A8 (node `al-grid`, not yet
accepted) and is reported as conditional; L_W is weak duality plus the covering radius.

Command (tables): bin/light -- .venv/bin/python src/co-interval/tables.py
Checks: bin/light -- .venv/bin/pytest test/co-interval
"""
from __future__ import annotations

import importlib.util
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
import interval_certify as cf  # noqa: E402

TOL_HERM = 1e-10
TOL_TRACE = 1e-9
TOL_PSD = 1e-12
MAX_DIM = 16            # validated: d ≤ 9 (3×3); refused above 16
MAX_SYM_DIM = 3000      # largest Sym^N V the independent checker handles


class IntervalDomainError(ValueError):
    """Input outside the validated domain of co-interval."""


class InconsistentInterval(RuntimeError):
    """A certified lower bound exceeds a certified upper bound: a bug somewhere."""


# ------------------------------------------------------------------ sibling modules
def _load(name, path):
    if not path.exists():
        return None
    d = str(path.parent)
    if d not in sys.path:
        sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_LEVEL = None
_GRID = None


def level_module():
    global _LEVEL
    if _LEVEL is None:
        _LEVEL = _load("co_level_level", REPO / "src" / "co-level" / "level.py")
    return _LEVEL


def grid_module():
    global _GRID
    if _GRID is None:
        _GRID = _load("co_grid_grid", REPO / "src" / "co-grid" / "grid.py")
    return _GRID


# ------------------------------------------------------------------ inputs
def check_state(rho):
    """Validate ρ̂; return (float Hermitian copy, coordinate support list)."""
    rho = np.asarray(rho)
    if rho.ndim != 2 or rho.shape[0] != rho.shape[1]:
        raise IntervalDomainError("rho must be a square matrix")
    if not np.all(np.isfinite(rho)):
        raise IntervalDomainError("rho has non-finite entries")
    d = rho.shape[0]
    if d < 2 or d > MAX_DIM:
        raise IntervalDomainError(f"dimension {d} outside the validated range 2..{MAX_DIM}")
    rho = rho.astype(complex)
    if np.max(np.abs(rho - rho.conj().T)) > TOL_HERM:
        raise IntervalDomainError("rho is not Hermitian")
    if abs(np.trace(rho).real - 1) > TOL_TRACE:
        raise IntervalDomainError("rho does not have trace one")
    ev = np.linalg.eigvalsh((rho + rho.conj().T) / 2)
    if ev[0] < -TOL_PSD:
        raise IntervalDomainError(f"rho is not positive semidefinite (eigenvalue {ev[0]:.3g})")
    zero_rows = [i for i in range(d) if np.all(rho[i, :] == 0) and np.all(rho[:, i] == 0)]
    supp = [i for i in range(d) if i not in zero_rows]
    sub = rho[np.ix_(supp, supp)]
    lmin = float(np.linalg.eigvalsh((sub + sub.conj().T) / 2)[0])
    if len(supp) < 2:
        raise IntervalDomainError("rank one: ρ is pure and roof_f(ρ) = f(ρ); nothing to bound")
    if lmin <= 1e-9 * max(1.0, float(ev[-1])):
        raise IntervalDomainError(
            "rho is rank-deficient with a support that is not spanned by coordinate vectors "
            "(or has eigenvalues below 1e-9): rotate ρ so that its support is a coordinate "
            "subspace, or restrict the problem to the support")
    return rho, supp


def parse_cost(cost, d):
    if isinstance(cost, tuple) and len(cost) == 2 and isinstance(cost[0], (int, np.integer)):
        k = int(cost[0])
        K = np.asarray(cost[1])
        if k < 1:
            raise IntervalDomainError("polynomial degree k must be ≥ 1")
        if K.shape != (d ** k, d ** k):
            raise IntervalDomainError(f"K must be {d**k}×{d**k}")
        if not np.all(np.isfinite(K)):
            raise IntervalDomainError("K has non-finite entries")
        K = K.astype(complex)
        if np.max(np.abs(K - K.conj().T)) > 1e-12 * (1 + np.max(np.abs(K))):
            raise IntervalDomainError("K is not Hermitian")
        return dict(kind="pol", k=k, K=(K + K.conj().T) / 2)
    if isinstance(cost, dict) or (isinstance(cost, tuple) and len(cost) == 3 and callable(cost[0])):
        c = dict(cost) if isinstance(cost, dict) else dict(f=cost[0], osc=cost[1], lip=cost[2])
        if not callable(c.get("f")):
            raise IntervalDomainError("general cost needs a callable f")
        osc = c.get("osc")
        if osc is None or not np.isfinite(osc) or osc < 0:
            raise IntervalDomainError("general cost needs a finite osc ≥ 0")
        lip = c.get("lip")
        if c.get("modulus") is None and (lip is None or not np.isfinite(lip) or lip < 0):
            raise IntervalDomainError("general cost needs a finite lip ≥ 0 or a modulus")
        c["kind"] = "gen"
        return c
    raise IntervalDomainError("cost must be (k, K), (f, osc, lip) or dict(f=, osc=, lip=)")


def restrict_poly(K, k, d, supp):
    """K restricted to (coordinate V)^{⊗k}."""
    import itertools
    idx = [int(np.ravel_multi_index(I, (d,) * k)) for I in itertools.product(supp, repeat=k)]
    return K[np.ix_(idx, idx)]


# ------------------------------------------------------------------ costs used by the tables
def linear_entropy_cost(dA, dB):
    """(2, K) with f(z) = 1 - Tr σ_A^2 (linear entropy of the reduced state), K = I - SWAP_A on
    (A⊗B)⊗(A⊗B), index order (a1, b1, a2, b2).  osc = 1 - 1/min(dA, dB)."""
    d = dA * dB
    S = np.zeros((d * d, d * d))
    for a1 in range(dA):
        for b1 in range(dB):
            for a2 in range(dA):
                for b2 in range(dB):
                    src = (a1 * dB + b1) * d + (a2 * dB + b2)
                    dst = (a2 * dB + b1) * d + (a1 * dB + b2)
                    S[dst, src] = 1.0
    return (2, np.eye(d * d) - S)


def concurrence_squared_cost():
    """(2, K) on two qubits with f(z) = c(P_z)^2 = 4|det Z|^2 (dictionary: concurrence)."""
    v = np.zeros(16)
    # det Z = z00 z11 - z01 z10 = v^T (z⊗z), symmetrised
    for (i, j), s in {((0, 3), 0.5), ((3, 0), 0.5), ((1, 2), -0.5), ((2, 1), -0.5)}:
        v[i * 4 + j] = s
    return (2, 4.0 * np.outer(v, v))


def entanglement_entropy(z, dA, dB):
    Z = np.asarray(z, dtype=complex).reshape(dA, dB)
    s = np.linalg.svd(Z, compute_uv=False) ** 2
    s = s / s.sum()
    s = s[s > 0]
    return float(-(s * np.log2(s)).sum())


def _h2_iv(x):
    from mpmath import iv
    if x == 0:
        return iv.mpf(0)
    return -(x * iv.log(x) + (1 - x) * iv.log(1 - x)) / iv.log(iv.mpf(2))


def fannes_audenaert_modulus(dmin):
    """m(h) = h log2(d-1) + h2(h) (h ≤ 1-1/d), log2 d beyond; returns a float ≥ the true value."""
    from mpmath import iv
    lg_hi = cf.float_up(cf.log2_bounds(dmin)[1])

    def m(h):
        h = float(h)
        if h <= 0:
            return 0.0
        if h > 1 - 1 / dmin:
            return lg_hi
        x = iv.mpf(h)
        val = x * (iv.log(iv.mpf(dmin - 1)) / iv.log(iv.mpf(2))) + _h2_iv(x)
        return min(lg_hi, cf.float_up(cf.fraction_of_ivendpoint(val._mpi_[1])))
    return m


def entropy_enclose(dA, dB):
    """Rigorous (lo, hi) for S(σ_A) at an exact vector [(re, im), ...] (Fractions; any norm):
    hi from Schur--Horn in an exactly unitary rational basis (interval_certify.entropy_ray_upper);
    lo = H(μ) - [ε log2(n-1) + h2(ε)] with ε ≥ ½||σ - σ'||_1, σ' = U diag(μ) U† (Fannes--Audenaert)."""
    up = cf.entropy_ray_upper(dA, dB)

    def enc(v):
        return up(v, both=True)
    return enc


def formation_cost(dA, dB):
    dmin = min(dA, dB)
    lg_hi = cf.float_up(cf.log2_bounds(dmin)[1])
    return dict(f=lambda z: entanglement_entropy(z, dA, dB), osc=lg_hi, lip=None,
                modulus=fannes_audenaert_modulus(dmin), enclose=entropy_enclose(dA, dB))


# ------------------------------------------------------------------ random states
def random_state(d, seed):
    """Hilbert--Schmidt random state of full rank: ρ = G G†/Tr(G G†), G a d×d matrix of
    independent standard complex Gaussians (numpy default_rng(seed))."""
    rng = np.random.default_rng(seed)
    G = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    rho = G @ G.conj().T
    rho = rho / np.trace(rho).real
    return (rho + rho.conj().T) / 2


# ------------------------------------------------------------------ the combination
DEFAULT_BUDGET = dict(levels=(2, 3), n_rays=2000, h=None, refine=True, check=True, seed=0,
                      grid="auto", bipartite=None, refine_iters=12, level_method=None)


def _budget(b):
    out = dict(DEFAULT_BUDGET)
    if b:
        unknown = set(b) - set(out)
        if unknown:
            raise IntervalDomainError(f"unknown budget keys {sorted(unknown)}")
        out.update(b)
    if out["grid"] not in ("auto", "net", "rays", "none"):
        raise IntervalDomainError("budget['grid'] must be 'auto', 'net', 'rays' or 'none'")
    if not all(isinstance(N, (int, np.integer)) and N >= 1 for N in out["levels"]):
        raise IntervalDomainError("levels must be integers ≥ 1")
    if out["n_rays"] is not None and (not isinstance(out["n_rays"], (int, np.integer)) or out["n_rays"] < 1):
        raise IntervalDomainError("n_rays must be a positive integer")
    return out


def _assemble(lowers, uppers, extra):
    """lowers/uppers: lists of dict(value, certified, source, independent, conditional)."""
    cert_l = [x for x in lowers if x["certified"] and not x.get("conditional")]
    cert_u = [x for x in uppers if x["certified"]]
    best_l = max(cert_l, key=lambda x: x["value"]) if cert_l else None
    best_u = min(cert_u, key=lambda x: x["value"]) if cert_u else None
    if best_l and best_u and best_l["value"] > best_u["value"] + 1e-12 * (1 + abs(best_u["value"])):
        raise InconsistentInterval(f"certified lower {best_l} > certified upper {best_u}")
    cond = [x for x in lowers if x.get("conditional") and x["certified"]]
    out = dict(
        lower=best_l["value"] if best_l else -math.inf,
        upper=best_u["value"] if best_u else math.inf,
        lower_source=best_l["source"] if best_l else None,
        upper_source=best_u["source"] if best_u else None,
        certified=bool(best_l and best_u),
        lower_independent=max([x["value"] for x in cert_l if x.get("independent")], default=-math.inf),
        upper_independent=min([x["value"] for x in cert_u if x.get("independent")], default=math.inf),
        lower_numerical=max([x["value"] for x in lowers], default=-math.inf),
        upper_numerical=min([x["value"] for x in uppers], default=math.inf),
        lower_conditional_A8=max([x["value"] for x in cond], default=-math.inf),
        lowers=lowers, uppers=uppers,
    )
    out["width"] = out["upper"] - out["lower"]
    out.update(extra)
    return out


def random_rays(d, n, seed, bipartite=None):
    """n rays of C^d: invariant-measure rays (normalised complex Gaussians, dictionary entry
    'Invariant measure'), and, if bipartite = (dA, dB), half of them replaced by products of
    invariant-measure rays of A and of B.  numpy default_rng(seed)."""
    rng = np.random.default_rng(seed)

    def haar(m, k):
        g = rng.normal(size=(m, k)) + 1j * rng.normal(size=(m, k))
        return g / np.linalg.norm(g, axis=1, keepdims=True)
    if bipartite is None:
        return haar(n, d)
    dA, dB = bipartite
    n2 = n // 2
    a, bb = haar(n2, dA), haar(n2, dB)
    prod = (a[:, :, None] * bb[:, None, :]).reshape(n2, d)
    return np.vstack([haar(n - n2, d), prod])


def _rays_upper(GR, cost, rho, n_rays, seed, refine, refine_iters, bipartite):
    """Upper bound from co-grid's own LP, column generation and exact repair of the mean, run on
    a seeded random ray set plus the eigenvectors of ρ (so that the LP is feasible).  No covering
    claim, hence no lower bound.  Uses co-grid's private helpers (_solve_lp, _refine, _repair,
    _ensemble_value, _ensemble_out); full-rank or coordinate-support ρ only."""
    import qexact as qx   # co-grid's exact arithmetic (its directory is on sys.path)
    t0 = time.time()
    rq, rf = GR._parse_rho(rho)
    d = len(rq)
    c = GR.Cost(cost, d)
    B, norms, r = GR._support(rq)
    if any(nn != 1 for nn in norms):
        raise IntervalDomainError("ray mode needs a coordinate support")
    Qf = qx.to_complex(B)
    rho_on = Qf.conj().T @ rf @ Qf
    Mrho = qx.matmul(qx.matmul(qx.adj(B), rq), B)
    Z = random_rays(d, n_rays, seed, bipartite) @ Qf @ Qf.conj().T      # project to V
    Y = Z @ Qf
    keep = np.linalg.norm(Y, axis=1) > 1e-8
    Y = Y[keep] / np.linalg.norm(Y[keep], axis=1, keepdims=True)
    _, ev = np.linalg.eigh((rho_on + rho_on.conj().T) / 2)
    Y = np.vstack([ev.T, Y])
    fvals = c.values(Y @ Qf.T)
    t1 = time.time()
    lp = GR._solve_lp(Y, fvals, rho_on)
    atoms_y = [Y[i] for i in lp["support"]]; atoms_w = [lp["w"][i] for i in lp["support"]]
    value_lp, n_new, iters = lp["value"], 0, 0
    t2 = time.time()
    if refine:
        res = GR._refine(c, Y, fvals, rho_on, Qf, lp, refine_iters, np.random.default_rng(seed))
        atoms_y, atoms_w, n_new, iters = res["atoms_y"], res["atoms_w"], res["n_new"], res["iterations"]
        value_lp = res["value"]
    t3 = time.time()
    ens = GR._repair([np.asarray(v) for v in atoms_y], atoms_w, Mrho, norms)
    val, cert = GR._ensemble_value(c, ens, B, norms)
    out = GR._ensemble_out(ens, B, norms)
    t4 = time.time()
    up = cf.float_up(val) if isinstance(val, Fraction) else float(val)
    return dict(upper=up, certified=bool(cert), ensemble=out, n_rays=int(len(Y)), lp_value=value_lp,
                refine_new=n_new, refine_iters=iters, repair_t=float(ens["t"]),
                times=dict(f=t1 - t0, lp=t2 - t1, refine=t3 - t2, repair=t4 - t3))


def _grid_side(cost, rho, b, ray_up, maxf, independent, bipartite):
    """The upper side (and the grid lower bounds when a certified net exists).
    Returns (lowers, uppers, grid_record, seconds)."""
    GR = grid_module()
    if GR is None or b["grid"] == "none":
        return [], [], None, dict(grid=0.0, grid_check=0.0)
    lowers, uppers = [], []
    t0 = time.time()
    rec = None
    if b["grid"] in ("auto", "net"):
        try:
            g = GR.grid_bound(cost, rho, h=b["h"], n_rays=b["n_rays"], seed=b["seed"], refine=b["refine"],
                              **({"refine_iters": b["refine_iters"]} if b["refine"] else {}))
            info = g["info"]
            cert = bool(g["certified"])
            lowers = [dict(value=cf.float_down(Fraction(info["lower_W"])), certified=cert, source="grid L_W",
                           independent=False, conditional=False),
                      dict(value=cf.float_down(Fraction(info["lower_A8"])), certified=cert,
                           source="grid L_A8 (al-grid)", independent=False, conditional=True)]
            uppers = [dict(value=float(g["upper"]), certified=cert, source="grid ensemble (co-grid check)",
                           independent=False)]
            rec = dict(mode="net", upper=float(g["upper"]), lower=float(g["lower"]), h=float(g["h"]),
                       certified=cert, n_rays=info["n_rays"], lower_W=float(info["lower_W"]),
                       lower_A8=float(info["lower_A8"]), times=info["times"], ensemble=g["ensemble"])
        except GR.GridDomainError as e:
            if b["grid"] == "net":
                raise
            rec = dict(mode="rays", net_refusal=str(e))
    if rec is None or rec["mode"] == "rays":
        g = _rays_upper(GR, cost, rho, b["n_rays"], b["seed"], b["refine"], b["refine_iters"], bipartite)
        uppers = [dict(value=g["upper"], certified=g["certified"], source="ray-set LP ensemble (co-grid code)",
                       independent=False)]
        rec = {**(rec or {}), **{k: v for k, v in g.items()}, "mode": "rays"}
    t1 = time.time()
    if b["check"]:
        ens = rec["ensemble"]
        chk = cf.ensemble_upper(ens.get("weights_exact", ens["weights"]), ens.get("rays_exact", ens["rays"]),
                                rho, ray_up, maxf)
        rec["check"] = chk
        uppers.append(dict(value=chk["upper"], certified=independent, source="ensemble re-proved here",
                           independent=independent))
    return lowers, uppers, rec, dict(grid=t1 - t0, grid_check=time.time() - t1)


def _level_side(rho, supp, b, kind, cost=None, dims=None):
    LV = level_module()
    lowers, levels = [], []
    times = dict(level=0.0, level_check=0.0)
    if LV is None:
        return lowers, levels, times
    d = rho.shape[0]
    for N in b["levels"]:
        t0 = time.time()
        if kind == "pol":
            res = LV.level_bound((cost["k"], cost["K"]), rho, N, kind="pol", method=b["level_method"])
        else:
            res = LV.formation_level(rho, dims[0], dims[1], N, method=b["level_method"])
        t1 = time.time()
        tag = "pol" if kind == "pol" else "S"
        ent = dict(N=N, lower=float(res["lower"]), certified=bool(res["certified"]), time=t1 - t0,
                   method=(res.get("info") or {}).get("method"))
        lowers.append(dict(value=float(res["lower"]), certified=bool(res["certified"]),
                           source=f"co-level L_{N}^{tag}", independent=False, N=N))
        if b["check"] and res.get("witness_W") is not None:
            W = np.asarray(res["witness_W"])
            if kind == "pol":
                if W.shape == (d, d):
                    W = W[np.ix_(supp, supp)]
                Kv = restrict_poly(cost["K"], cost["k"], d, supp)
                chk = cf.level_lower(W, rho[np.ix_(supp, supp)], N, cost=(cost["k"], Kv))
            else:
                chk = cf.level_lower(W, rho, N, formation=dims, support=supp)
            ent["check"] = {k: v for k, v in chk.items() if k != "info"}
            ent["check_info"] = chk.get("info")
            lowers.append(dict(value=chk["lower"], certified=chk["certified"],
                               source=f"L_{N}^{tag}, field re-proved here", independent=True, N=N))
        times["level"] += t1 - t0
        times["level_check"] += time.time() - t1
        levels.append(ent)
    return lowers, levels, times


def _check_sizes(levels, r, kmin=1):
    for N in levels:
        if N < kmin:
            raise IntervalDomainError(f"level N = {N} below the degree k = {kmin}")
        D = math.comb(N + r - 1, N)
        if D > MAX_SYM_DIM:
            raise IntervalDomainError(f"Sym^{N} V has dimension {D} > {MAX_SYM_DIM}")


def roof_interval(cost, rho, budget=None):
    """Certified interval L ≤ roof_f(ρ_*) ≤ U.

    budget: dict(levels=(N, ...) for the polynomial levels, n_rays (grid budget), h, refine
    (column generation), check (independent re-proof), seed, grid ('auto': certified net, and if
    co-grid refuses it, a seeded random ray set for the upper bound only; 'net'; 'rays'; 'none'),
    bipartite (dA, dB) to add product rays in ray mode, refine_iters).
    Returns dict(lower, upper, width, certified, lower_source, upper_source, lower_independent,
    upper_independent, lower_conditional_A8, lowers, uppers, levels, grid, times)."""
    b = _budget(budget)
    rho, supp = check_state(rho)
    d = rho.shape[0]
    c = parse_cost(cost, d)
    if c["kind"] == "pol":
        _check_sizes(b["levels"], len(supp), c["k"])
        lowers, levels, times = _level_side(rho, supp, b, "pol", cost=c)
        ray_up = cf.poly_ray_cost_exact(c["k"], c["K"])
        maxf = cf.poly_max_upper(c["k"], c["K"])
        independent = True
        gcost = (c["k"], c["K"])
    else:
        lowers, levels, times = [], [], dict(level=0.0, level_check=0.0)
        enc = c.get("enclose")
        if enc is not None:
            ray_up = lambda z: Fraction(enc(_exact_vec(z))[1])    # noqa: E731
        else:
            ray_up = lambda z: Fraction(float(c["f"](_unit(z))))   # noqa: E731
        maxf = None
        independent = enc is not None
        gcost = {k: v for k, v in c.items() if k != "kind"}
    if maxf is None:   # general cost: max f ≤ f(z) + osc for any z
        e1 = np.zeros(d, dtype=complex); e1[supp[0]] = 1
        maxf = ray_up(e1) + Fraction(float(c["osc"]))
    gl, gu, grid, gt = _grid_side(gcost, rho, b, ray_up, maxf, independent, b["bipartite"])
    times.update(gt)
    return _assemble(lowers + gl, gu, dict(levels=levels, grid=grid, times=times))


def _unit(z):
    if isinstance(z, (list, tuple)) and z and isinstance(z[0], tuple):
        z = np.array([complex(float(a), float(b)) for a, b in z])
    z = np.asarray(z, dtype=complex)
    return z / np.linalg.norm(z)


def _exact_vec(z):
    if isinstance(z, (list, tuple)) and z and isinstance(z[0], tuple):
        return z
    return [(Fraction(float(x.real)), Fraction(float(x.imag))) for x in np.asarray(z, dtype=complex)]


def formation_interval(rho, dA, dB, budget=None):
    """Certified interval L ≤ E_F(ρ_*) ≤ U (bits).  Lower: max(0, Schur levels L_N^S re-proved
    here, grid L_W when a certified net exists); upper: an ensemble from co-grid (net, or a
    seeded ray set with half product rays) with the entropy enclosed rigorously.  ρ may be
    rank-deficient if its support is a coordinate subspace (e.g. the family ρ_s of rf-flat)."""
    b = _budget(budget)
    if not (isinstance(dA, (int, np.integer)) and isinstance(dB, (int, np.integer)) and dA >= 2 and dB >= 2):
        raise IntervalDomainError("d_A, d_B must be integers ≥ 2")
    rho, supp = check_state(rho)
    d = rho.shape[0]
    if dA * dB != d:
        raise IntervalDomainError(f"d_A·d_B = {dA*dB} ≠ dimension {d}")
    _check_sizes(b["levels"], len(supp))
    lowers, levels, times = _level_side(rho, supp, b, "S", dims=(dA, dB))
    lowers = [dict(value=0.0, certified=True, source="trivial (entropy ≥ 0)", independent=True)] + lowers
    up = cf.entropy_ray_upper(dA, dB)
    maxf = cf.log2_bounds(min(dA, dB))[1]
    bb = dict(b); bb["bipartite"] = (dA, dB)
    gl, gu, grid, gt = _grid_side(formation_cost(dA, dB), rho, bb, up, maxf, True, (dA, dB))
    times.update(gt)
    return _assemble(lowers + gl, gu, dict(levels=levels, grid=grid, times=times))
