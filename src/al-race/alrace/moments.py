"""The prover's whole-spectrum polynomial floor (nodes/al-lower.md, Statement 16) as a race member.

Statement 16: p(x) = sum_{n=1}^{2k} c_n x^n, the confluent (Hermite) interpolant of -x log2 x with
value 0 at 0 and value and slope at k positive nodes, lies below -x log2 x on [0, 1] (the
interpolation remainder has the sign of the (2k+1)-th derivative, positive). So for every pure
psi in the support, S(psi) - <psi|W|psi> >= sum_n c_n tr(sigma_psi^n) - <psi|W|psi>, a polynomial
in psi of degree n in psi and in psi-bar; lifted to N >= k symmetric copies of the support its
minimum is at least the smallest eigenvalue of one Hermitian matrix of side C(r+N-1, N)
(N >= 2k, the degree, since tr(sigma^n) needs n copies), and
E_F >= tr(W rho) + that eigenvalue. No branching.

Everything numerical is the prover's code, imported and not edited:
  src/al-lower/support_caps.py (Support: frame, field, error terms),
  src/al-lower/moment_caps.py (entropy_coeff, symbol, moment_price),
  src/al-lower/polynomial_price.py (lift), src/al-lower/moment_benchmark.py (propose: nodes).
`moment_price` refuses r > 4 and sides above 1500 (its dense reference budget). For larger r we
run the same steps (`_price_unguarded`, a copy of moment_price's body without that guard); the
error terms are the prover's.

Ours: the support and the factor (from the eigendecomposition, with Winter's Cor. 4 for the
discarded part, as in bound 4), the field (the upper ensemble's witness, moved into the
prover's frame), and the screen: the polynomial's loss at the atoms of the upper ensemble,
sum_i p_i [S(psi_i) - sum_k p(lambda_k(psi_i))], is a floor on its gap (Statement 9), known before
any eigenvalue problem.
"""
import math
import time
import numpy as np

from .bounds import Result, support, winter_continuity


def _prover():
    from .external import _roof
    _roof()                                    # puts src/al-lower on the path
    import moment_caps, support_caps, polynomial_price, moment_benchmark   # noqa: E401
    return moment_caps, support_caps, polynomial_price, moment_benchmark


def setup(state, ensemble, rank=None):
    """Factor, field in the prover's frame, atoms in that frame, Winter allowance."""
    from .bnb import witness
    dA, dB = state.dims
    if dA != dB:
        raise ValueError("square local dimensions")
    d = dA
    Vr, lam, eps = support(state, rank)
    r = Vr.shape[1]
    lam = np.clip(lam, 0, None)
    lam = lam / lam.sum()
    factor = (Vr * np.sqrt(lam)).reshape(d, d, r)
    W, _ = witness(state, ensemble[0], ensemble[1], Vr)          # in the basis Vr
    mc, sc, pp, mb = _prover()
    q, _ = np.linalg.qr(factor.reshape(d * d, r), mode="reduced")
    B = Vr.conj().T @ q                                           # Vr-coordinates of q's columns
    Wq = B.conj().T @ W @ B
    Wq = 0.5 * (Wq + Wq.conj().T)                                 # exactly Hermitian
    sp = sc.Support(factor, Wq)
    V = np.asarray(ensemble[1])
    atoms = V @ sp.v.conj()                                       # rows: atoms in the frame sp.v
    return dict(d=d, r=r, factor=factor, w=Wq, sp=sp, atoms=atoms, weights=np.asarray(ensemble[0]),
                allowance=winter_continuity(eps, d), eps=eps)


def atom_loss(S, coeff, weights, atoms, d):
    """Statement 9 floor of the polynomial minorant on the given preparation (numerical)."""
    a = atoms / np.linalg.norm(atoms, axis=1)[:, None]
    lam = np.linalg.svd((a @ S["sp"].v.T).reshape(-1, d, d), compute_uv=False) ** 2
    with np.errstate(divide='ignore', invalid='ignore'):
        ent = -np.where(lam > 0, lam * np.log2(np.where(lam > 0, lam, 1)), 0).sum(1)
    poly = sum(c * (lam ** (n + 1)).sum(1) for n, c in enumerate(coeff))
    w = weights / weights.sum()
    return float(w @ (ent - poly))


def _price_unguarded(factor, w, nodes, orders, max_side):
    """The prover's moment_price without its dense budget guard (same steps, same error terms)."""
    mc, sc, pp, mb = _prover()
    from bounds import gamma, norm, spec_error            # the prover's
    sp = sc.Support(factor, w); r, d = sp.r, sp.d
    co = mc.entropy_coeff(nodes); k = len(co)
    if min(orders) < k or math.comb(max(orders) + r - 1, r - 1) > max_side:
        raise ValueError("side above max_side")
    amp = sp.v.reshape(d, d, r)
    occ = pp.occupations(r, 1); op = -sp.w.copy(); er = 0.
    ans = []
    for n in range(1, max(orders) + 1):
        if n <= k:
            v, ve, _ = mc.symbol(amp, n)
            er += abs(co[n - 1]) * ve + gamma(16) * (norm(op) + abs(co[n - 1]) * norm(v))
            op += co[n - 1] * v
        if n in orders:
            lam, u = np.linalg.eigh(op)
            floor = lam[0] - er - spec_error(op, u, lam, u.conj().T) - sp.qerr * (10 * np.sqrt(d) + 10) - sp.pad
            ans.append(dict(order=n, side=len(op), L=max(0., float(sp.mean - sp.mean_error + floor - sp.pad)),
                            price_lower=float(floor), symbol_error=er))
        if n < max(orders):
            op, er, occ = pp.lift(op, er, occ)
    return ans


def moment_floor(state, ensemble, degree=8, orders=None, max_side=7000, seed=0, rank=None,
                 screen_tol=None, S=None):
    """Statement 16 member. Returns a Result (value = best proved L over the orders)."""
    t0 = time.perf_counter()
    S = S or setup(state, ensemble, rank)
    mc, sc, pp, mb = _prover()
    k = degree // 2
    if k == 1:
        # one node (the prover's propose needs two): take the node with the least loss at the atoms
        best = None
        for t in np.geomspace(1e-3, 0.999, 60):
            c = mc.entropy_coeff([float(t)])
            l = atom_loss(S, c, S["weights"], S["atoms"], S["d"])
            if best is None or l < best[0]:
                best = (l, [float(t)])
        nodes = best[1]
    else:
        nodes = mb.propose(S["sp"], k, S["atoms"], seed)
    coeff = mc.entropy_coeff(list(nodes))
    loss = atom_loss(S, coeff, S["weights"], S["atoms"], S["d"])
    rec = dict(degree=degree, nodes=[float(x) for x in nodes], atom_loss=loss, rank=S["r"],
               winter_allowance=S["allowance"])
    if screen_tol is not None and loss > screen_tol:
        rec.update(screened_out=True)
        return Result("moment_floor", 0.0, time=time.perf_counter() - t0, record=rec)
    r = S["r"]
    if orders is None:     # tr(sigma^n) needs n copies: N >= degree; the largest N with side <= max_side
        N = degree
        if math.comb(N + r - 1, r - 1) > max_side:
            rec.update(too_large=True, side_needed=math.comb(N + r - 1, r - 1))
            return Result("moment_floor", 0.0, time=time.perf_counter() - t0, record=rec)
        while math.comb(N + 1 + r - 1, r - 1) <= max_side and N < 16:
            N += 1
        orders = sorted({degree, N})
    if r <= 4 and math.comb(max(orders) + r - 1, r - 1) <= 1500 and degree <= 8:
        levels = mc.moment_price(S["factor"], S["w"], list(nodes), orders)
        rec["code"] = "moment_caps.moment_price"
    else:
        levels = _price_unguarded(S["factor"], S["w"], list(nodes), orders, max_side)
        rec["code"] = "moment_price steps without the size guard"
    best = max(levels, key=lambda x: x["L"])
    L = max(0.0, best["L"] - S["allowance"])
    rec.update(levels=levels, order=best["order"], side=best["side"])
    return Result("moment_floor", L, time=time.perf_counter() - t0, record=dict(
        statement="E_F >= tr(W rho) + lambda_min of the N-copy lift of sum_n c_n tr(sigma^n) - W "
                  "(nodes/al-lower.md Statement 16)",
        source="Statement 16; the prover's src/al-lower/moment_caps.py (imported)",
        numerics="the prover's validated BLAS errors; Winter Cor. 4 for the support cut", **rec),
        payload=dict(kind="poly", S=S["sp"].v, W=S["w"], nodes=np.array(nodes, float), N=int(best["order"]),
                     packed=False))
