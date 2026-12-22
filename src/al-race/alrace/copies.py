"""The prover's symmetric-copies floor of nodes/al-copies.md as race members (imported, not edited).

What al-copies adds to al-lower Statement 16 (our bound 10, `moments.py`):
  - Statement 3: on a given preparation, the best minorant of degree 2j is the Hermite interpolant
    at the j Gaussian quadrature nodes of x dmu (mu = Schmidt probabilities of the atoms, weighted
    by the atom probabilities); `nodes.radau`, with an optional guard measure for weak entanglement;
  - Statement 4: refit the field W against the lifted cost at the same copy number (a concave
    maximisation; proximal cutting planes, `refit.optimize`); only a fresh spectral check accepts it;
  - copies N above the degree (`operators.lift`); the native operator by a C kernel
    (`cuts.native`, `operators.moment`); a shifted Cholesky with a replayed residual for the floor
    (`operators.spectral_floor`); one more copy without storing the lift (`stream.Elevation`,
    `stream.certify`, the packed block-column Cholesky);
  - the cubic with a spectral ceiling B (`cubic.ceiling`, `cubic.coefficients`) and the purity
    retune of a degree-2 price (`purity.retune`).

The bound is the same as bound 10: E_F(rho_r) >= tr(W rho_r) + lambda_min(lift_N(sum_n c_n M_n) - W),
where rho_r is the support state (eigenvalues below the cut removed, Winter's Cor. 4 paid for the
cut, as in bound 4). Ours: the support and factor, the starting field (the upper ensemble's
witness), the atoms, the choice of degree and N under a time and memory budget, and the screen
(loss at the atoms before any eigenvalue problem).
"""
import math
import os
import sys
import time
import numpy as np

from .bounds import Result
from . import moments


def _copies():
    moments._prover()                                    # src/al-lower on the path
    here = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "al-copies"))
    if here not in sys.path:
        sys.path.insert(0, here)
    import nodes, operators, refit, cuts, stream, cubic, purity   # noqa: E401
    return dict(nodes=nodes, operators=operators, refit=refit, cuts=cuts, stream=stream,
                cubic=cubic, purity=purity)


def atom_spectra(S):
    a = S["atoms"] / np.linalg.norm(S["atoms"], axis=1)[:, None]
    d = S["d"]
    lam = np.linalg.svd((a @ S["sp"].v.T).reshape(-1, d, d), compute_uv=False) ** 2
    return lam, S["weights"] / S["weights"].sum()


def poly_loss(lam, w, coeff):
    with np.errstate(divide='ignore', invalid='ignore'):
        ent = -np.where(lam > 0, lam * np.log2(np.where(lam > 0, lam, 1)), 0).sum(1)
    poly = np.polynomial.polynomial.polyval(lam, np.r_[0, coeff]).sum(1)
    return float(w @ (ent - poly))


def quadrature_nodes(S, degree, mc):
    """Statement 3 nodes (and the guarded variant); the one with the smaller loss at the atoms."""
    C = _copies()
    lam, w = atom_spectra(S)
    best = None
    for guard in (0.0, 1e-3):
        try:
            nd = np.sort(np.asarray(C["nodes"].radau(lam, w, degree // 2, guard), float))
        except (ArithmeticError, ValueError):
            continue
        nd = nd[nd > 1e-12]
        if len(nd) != degree // 2 or (len(nd) > 1 and np.min(np.diff(nd)) < 1e-9):
            continue
        co = mc.entropy_coeff([float(x) for x in nd])
        l = poly_loss(lam, w, co)
        if np.isfinite(l) and (best is None or l < best[0]):
            best = (l, [float(x) for x in nd], guard)
    return best


def side(r, N):
    return math.comb(r + N - 1, N)


def _support_floor(sp, lo, d):
    """al-copies' roof assembly: tr(W rho) with its error, the frame and padding terms."""
    return sp.mean - sp.mean_error + lo - sp.qerr * (10 * math.sqrt(d) + 10) - 2 * sp.pad


def copies_floor(state, ensemble, degree, N, refit_iters=0, packed_last=False, S=None,
                 screen_tol=None, rank=None, retune=True, node_rule="quadrature"):
    """One certificate: degree, N copies (N >= degree), optional field refit at N (Statement 4),
    optional final copy by the packed Cholesky. Returns a Result whose value is the best checked L
    among the levels computed (each level is a separate proved bound)."""
    t0 = time.perf_counter()
    S = S or moments.setup(state, ensemble, rank)
    C = _copies()
    mc, sc, pp, mb = moments._prover()
    from bounds import gamma, norm, prepare             # the prover's
    d, r = S["d"], S["r"]
    if node_rule == "quadrature" or degree == 2:
        q = quadrature_nodes(S, degree, mc)
    else:                                   # al-lower's node fit (moment_benchmark.propose)
        nd = sorted(float(x) for x in mb.propose(S["sp"], degree // 2, S["atoms"], 0))
        lam, wa = atom_spectra(S)
        q = (poly_loss(lam, wa, mc.entropy_coeff(nd)), nd, None)
    rec = dict(degree=degree, N=N, rank=r, winter_allowance=S["allowance"], refit=refit_iters,
               packed=packed_last, node_rule=node_rule if degree > 2 else "quadrature")
    if q is None:
        rec["error"] = "no quadrature nodes"
        return Result("copies_floor", 0.0, time=time.perf_counter() - t0, record=rec)
    loss, nd, guard = q
    rec.update(nodes=nd, guard=guard, atom_loss=loss)
    if screen_tol is not None and loss > screen_tol:
        rec["screened_out"] = True
        return Result("copies_floor", 0.0, time=time.perf_counter() - t0, record=rec)
    factor = S["factor"]
    sp, op, er, occ = C["cuts"].native(factor, S["w"], nd)
    top = N - 1 if packed_last else N
    for _ in range(degree, top):
        op, er, occ = C["operators"].lift(op, er, occ)
    levels = []
    fl = C["operators"].spectral_floor(op, er)
    levels.append(dict(N=top, side=len(op), field="witness", L=_support_floor(sp, fl["lo"], d)))
    w = S["w"]
    if refit_iters:
        R = C["refit"]
        a = sp.v.conj().T @ prepare(factor)[0].reshape(d * d, r)
        change, hist = R.optimize(op, occ, a @ a.conj().T, refit_iters)
        new = w + change
        new = (new + new.conj().T) / 2
        change = new - w
        m = R.field_matrix(change, *R.remove_indices(occ), len(op))
        err = gamma(64 * r + 128) * math.sqrt(len(op)) * (norm(change) + 1) + gamma(16) * (norm(op) + norm(m.data))
        mm = m.tocoo()
        shifted = op.copy()
        shifted[mm.row, mm.col] -= mm.data
        sp2 = sc.Support(factor, new)
        fl2 = C["operators"].spectral_floor(shifted, er + err)
        levels.append(dict(N=top, side=len(op), field="refit", L=_support_floor(sp2, fl2["lo"], d),
                           refit_history=[float(x) for x in hist]))
        if levels[-1]["L"] > levels[0]["L"]:
            op, er, sp, w = shifted, er + err, sp2, new
        del shifted
    if packed_last:
        St = C["stream"]
        from scipy.sparse.linalg import LinearOperator, eigsh
        elev = St.Elevation(op, occ)
        h = LinearOperator((elev.side,) * 2, matvec=elev.apply, dtype=complex)
        v = eigsh(h, k=1, which="SA", v0=np.random.default_rng(349).normal(size=elev.side), tol=5e-7,
                  return_eigenvectors=False)[0]
        dist = 2e-6
        for _ in range(8):
            try:
                lo, e2 = St.certify(elev, v - dist, er)
                levels.append(dict(N=N, side=elev.side, field="refit" if w is not S["w"] else "witness",
                                   L=_support_floor(sp, lo, d), packed=True))
                break
            except np.linalg.LinAlgError:
                dist *= 4
    best = max(levels, key=lambda x: x["L"])
    Lsupp = best["L"]
    if retune and degree == 2:
        try:
            cap, Lr = C["purity"].retune(Lsupp, nd, sp.qerr)
            rec.update(purity_cap=cap, retuned=Lr)
            Lsupp = max(Lsupp, Lr)
        except (ValueError, ArithmeticError) as e:
            rec["retune_error"] = repr(e)[:200]
    L = max(0.0, Lsupp - S["allowance"])
    rec.update(levels=levels, side=best["side"], best_level=best["N"])
    return Result("copies_floor", L, time=time.perf_counter() - t0, record=dict(
        statement="E_F >= tr(W rho) + lambda_min of the N-copy lift of the Hermite interpolant at "
                  "the quadrature nodes minus W (nodes/al-copies.md Statements 1, 3, 4; al-lower 16)",
        source="the prover's src/al-copies (nodes, cuts, operators, refit, stream, purity), imported",
        numerics="validated in double precision (shifted Cholesky with replayed residual); "
                 "Winter Cor. 4 for the support cut", **rec),
        payload=dict(kind="poly", S=sp.v, W=w, nodes=np.array(nd, float), N=int(best["N"]),
                     packed=bool(best.get("packed", False))))


def cubic_floor(state, ensemble, S=None, rank=None):
    """al-copies' odd-degree member: simple nodes 0 and B (a validated ceiling on the Schmidt
    probabilities in the support), a double node u inside; the field refitted to the cubic by the
    prover's Sylvester rule; three copies."""
    t0 = time.perf_counter()
    S = S or moments.setup(state, ensemble, rank)
    C = _copies()
    mc, sc, pp, mb = moments._prover()
    from bounds import gamma, norm
    from scipy.linalg import solve_sylvester
    d, r = S["d"], S["r"]
    sp = S["sp"]
    B = float(C["cubic"].ceiling(sp.v, d))
    lam, m = atom_spectra(S)
    if not B < 1:
        return Result("cubic_floor", 0.0, time=time.perf_counter() - t0, record=dict(B=B, error="B >= 1"))
    wt = m[:, None] * lam * (B - lam)
    t = float(np.sum(lam * wt) / wt.sum())
    c = C["cubic"].coefficients(t, B)
    vals = np.polynomial.polynomial.polyval(lam, np.r_[0, c])
    der = np.polynomial.polynomial.polyval(lam, c * np.arange(1, 4))
    correct = vals.sum(1) - (lam * der).sum(1)
    z = S["atoms"] / np.linalg.norm(S["atoms"], axis=1)[:, None]
    a = (z @ sp.v.T).reshape(-1, d, d)
    u, v, vh = np.linalg.svd(a)
    b = ((u * (v * (der + correct[:, None]))[:, None, :]) @ vh).reshape(len(z), -1) @ sp.v.conj()
    rho = (z.T * m) @ z.conj()
    rhs = (b.T * m) @ z.conj()
    w = solve_sylvester(rho, rho, rhs + rhs.conj().T)
    w = (w + w.conj().T) / 2
    sp = sc.Support(S["factor"], w)
    op = -w.copy()
    er = 0.
    O = C["operators"]
    for j in range(1, 4):
        mat, me, occ = O.moment(sp.v.reshape(d, d, r), j)
        er += abs(c[j - 1]) * me + gamma(16) * (norm(op) + abs(c[j - 1]) * norm(mat))
        op += c[j - 1] * mat
        del mat
        if j < 3:
            op, er, occ = O.lift(op, er, occ)
    fl = O.spectral_floor(op, er)
    Ls = _support_floor(sp, fl["lo"], d)
    loss = float(np.sum(m[:, None] * (-np.where(lam > 0, lam * np.log2(np.where(lam > 0, lam, 1)), 0) - vals)))
    L = max(0.0, Ls - S["allowance"])
    return Result("cubic_floor", L, time=time.perf_counter() - t0, record=dict(
        statement="cubic Hermite minorant on [0, B] (nodes/al-copies.md, 'An odd degree'), 3 copies",
        source="the prover's src/al-copies/cubic.py steps (ceiling, coefficients), imported",
        B=B, node=t, atom_loss=loss, side=len(op), L_support=Ls, winter_allowance=S["allowance"]))


def plan(r, budget_s, max_side=7000):
    """The certificates to try, cheapest first, within the budget (rough cost model from the
    prover's timings: dense floor ~ (side/1000)^3 * 3 s, refit ~ 10 floors, packed ~ 8 dense floors
    of the previous side). Each entry: (degree, N, refit_iters, packed)."""
    out = []
    for degree in (8, 6, 4, 2):
        if side(r, degree) > max_side and not (side(r, degree - 1) <= max_side and degree > 2):
            continue
        Ns = [n for n in range(degree, degree + 7) if side(r, n) <= max_side]
        if not Ns:
            continue
        N = Ns[-1]
        cost = 3 * (side(r, N) / 1000) ** 3 + 2 * side(r, degree) ** 2 * math.comb(degree, degree // 2) ** 2 / 1e8
        out.append((degree, N, 0, False, cost))
        if cost * 10 < budget_s:
            out.append((degree, N, 16, False, cost * 10))
    return out


def race_plan(r):
    """The certificates the race tries at support rank r, best first, with a rough wall-time
    estimate (seconds, one thread; measured at d = 20 on this machine). Degree and copy number
    follow the prover's frontier (nodes/al-copies.md, first table): degree 8 to rank 6, degree 6
    at rank 7-10, degree 4 at rank 11-16, the cubic and degree 2 beyond."""
    P = []
    if r <= 6:
        N = max(n for n in range(8, 17) if side(r, n) <= 1500)
        P += [dict(degree=8, N=N, refit=16, packed=False, nodes="propose", est=30),
              dict(degree=8, N=N, refit=16, packed=False, nodes="quadrature", est=30)]
    elif r <= 8:
        P += [dict(degree=6, N=8, refit=16, packed=True, nodes="propose", est=300)]
    elif r <= 10:
        N = max(n for n in range(6, 12) if side(r, n) <= 7000)
        P += [dict(degree=6, N=N, refit=16, packed=False, nodes="propose", est=300)]
    elif r <= 12:
        P += [dict(degree=4, N=5, refit=16, packed=False, nodes="propose", est=200)]
    elif r <= 16:
        P += [dict(degree=4, N=5, refit=16, packed=True, nodes="propose", est=700)]
    elif r <= 40:
        P += [dict(degree=2, N=3, refit=0, packed=False, nodes="quadrature", est=150)]
    else:
        P += [dict(degree=2, N=2, refit=8, packed=False, nodes="quadrature", est=60)]
    return P
