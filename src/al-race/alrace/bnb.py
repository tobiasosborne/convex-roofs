"""Branch and bound in the space of reduced states, with a two-copy relaxation (small sizes).

The bound. For a field W on the support V and any cover of the pure states of V by regions
R_1..R_K, E_F(rho) >= tr(W rho) + min_k e_k, where e_k is any lower bound on
min_{psi in R_k} [S(psi) - <psi|W|psi>] (average over an optimal ensemble; every atom lies in
some region).

The regions are Voronoi cells of reduced states: centres C_1..C_K (density matrices on A),
R_k = {psi : ||sigma(psi) - C_k||_2 <= ||sigma(psi) - C_j||_2 for all j}, i.e. the LINEAR
conditions tr(sigma (C_k - C_j)) >= (||C_k||^2 - ||C_j||^2)/2. They cover all pure states.

The minorant on R_k (Muse, explore/lower-bounds/muse.md, Idea 3; proof checked in
nodes/al-race.md): for every density matrix sigma and positive definite tau_k,
S(sigma) >= [1 - tr(sigma ln tau) - sum_pq w_pq |sigma_pq|^2] / ln 2, sigma_pq in the eigenbasis
of tau, w_pq = (ln t_p - ln t_q)/(t_p - t_q) (w_pp = 1/t_p); equality at sigma = tau.

The relaxation: every term is an expectation in psi x psi, which lies in Sym^2 V:
  1 = <psi psi|I|psi psi>,  <psi|Y|psi> = <psi psi|lift(Y)|psi psi>, lift(Y) = (Y x 1 + 1 x Y)/2,
  sum w_pq |sigma_pq|^2 = <psi psi|O_tau|psi psi>,
and on R_k, nu_j >= 0 times (tr(sigma X_kj) - c_kj) >= 0 may be subtracted. So
  e_k >= max_{nu >= 0} lambda_min( G_k - lift(W) - sum_j nu_j (lift(Y_kj) - c_kj I) ) on Sym^2 V,
  G_k = [I - lift(ln tau_k on A) - O_tau_k] / ln 2.
Every number of the bound is a smallest eigenvalue of a dense Hermitian matrix of side
r(r+1)/2, lowered by its allowance. Entropy only.
"""
import time
import numpy as np

from . import xp as X
from .bounds import Result, support, winter_continuity


def sym_basis(r):
    iu, ju = np.triu_indices(r)
    return iu, ju


class TwoCopy:
    """Matrices on Sym^2 V in the orthonormal basis |ii>, (|ij> + |ji>)/sqrt 2 (i < j)."""

    def __init__(self, Vr, dA, dB):
        self.r = r = Vr.shape[1]
        self.dA, self.dB = dA, dB
        self.Psi = Vr.T.reshape(r, dA, dB)
        self.iu, self.ju = sym_basis(r)
        self.c = np.where(self.iu == self.ju, 1.0, 1 / np.sqrt(2))
        self.s = len(self.iu)

    def sym(self, M4):
        """M4[i,j,k,l] = <v_i v_j|M|v_k v_l> (M commuting with the copy swap) -> Sym^2 block."""
        I, J = self.iu[:, None], self.ju[:, None]
        K, L = self.iu[None, :], self.ju[None, :]
        Ms = M4[I, J, K, L] + M4[J, I, K, L] + M4[I, J, L, K] + M4[J, I, L, K]
        fi = np.where(self.iu == self.ju, 0.5, 1.0) * self.c
        return X.herm(Ms * (fi[:, None] * fi[None, :]))

    def lift(self, Y):
        """(Y x 1 + 1 x Y)/2 for Y (r x r) on V."""
        r = self.r
        E = np.eye(r)
        M4 = 0.5 * (np.einsum('ik,jl->ijkl', Y, E) + np.einsum('ik,jl->ijkl', E, Y))
        return self.sym(M4)

    def onebody_A(self, Z):
        """Y = V^dag (Z x 1_B) V for Z on A."""
        return np.einsum('iab,ac,kcb->ik', self.Psi.conj(), Z, self.Psi)

    def quad_tau(self, tau):
        """O_tau = sum_pq w_pq (P_pq x 1)(x)(P_qp x 1) on Sym^2 V, and the data of tau."""
        t, Ut = np.linalg.eigh(tau)
        lt = np.log(t)
        dt = t[:, None] - t[None, :]
        with np.errstate(divide='ignore', invalid='ignore'):
            w = np.where(np.abs(dt) > 1e-13 * np.maximum(t[:, None], t[None, :]),
                         (lt[:, None] - lt[None, :]) / dt, 1 / t[:, None])
        Phi = np.einsum('ap,iab->ipb', Ut.conj(), self.Psi)          # Phi_i = Ut^dag Psi_i
        Gt = np.einsum('kpb,iqb->kipq', Phi, Phi.conj())              # (Phi_k Phi_i^dag)[p,q]
        M4 = np.einsum('pq,kipq,ljqp->ijkl', w, Gt, Gt)
        lnt = (Ut * lt) @ Ut.conj().T
        return self.sym(M4), lnt


def witness(state, w, V, Vr):
    """W = Herm(S rho^-1) on V (al-simplex Statement 12), from an ensemble (w, V atoms)."""
    dA, dB = state.dims
    Psi = V.reshape(-1, dA, dB)
    sig = Psi @ np.conj(np.swapaxes(Psi, 1, 2))
    ev, U_ = np.linalg.eigh(sig)
    ev = np.clip(ev, 1e-300, None)
    K = np.einsum('nij,nj,nkj->nik', U_, -np.log2(ev), U_.conj())
    KPsi = np.einsum('nac,ncb->nab', K, Psi).reshape(len(w), -1)    # (K x 1) psi
    Sm = Vr.conj().T @ ((KPsi.T * w) @ V.conj()) @ Vr                 # V^dag S V
    lam = np.real(np.diag(Vr.conj().T @ state.rho @ Vr))
    Wm = Sm / lam[None, :]
    return X.herm(Wm), lam


def region_bound(tc, Gk, LW, cons, iters=60):
    """max over nu >= 0 of lambda_min(Gk - LW - sum nu_j cons_j) by projected supergradient
    ascent (any nu gives a valid bound; we keep the best evaluated)."""
    base = Gk - LW
    J = len(cons)
    nu = np.zeros(J)
    best, bestnu = -np.inf, nu.copy()
    step = 1.0
    for it in range(iters if J else 1):
        M = base - sum(n * c for n, c in zip(nu, cons)) if J else base
        w_, v_ = np.linalg.eigh(M)
        val = w_[0] - float(X.eig_err(M))
        if val > best:
            best, bestnu = val, nu.copy()
        if not J:
            break
        g = np.array([-np.real(v_[:, 0].conj() @ c @ v_[:, 0]) for c in cons])
        nu = np.clip(nu + step * g / (np.linalg.norm(g) + 1e-12), 0, None)
        step *= 0.93
    return best, bestnu


def bnb(state, w, V, K_max=64, time_limit=120.0, shrink=0.05, rank=None, W=None, verbose=False):
    """Branch on Voronoi regions of reduced states. Returns Result and the history of
    (number of regions, L)."""
    t0 = time.perf_counter()
    dA, dB = state.dims
    Vr, lam_r, eps = support(state, rank)
    tc = TwoCopy(Vr, dA, dB)
    if W is None:
        W, _ = witness(state, w, V, Vr)
    rhoV = Vr.conj().T @ state.rho @ Vr
    trWr = float(np.real(np.trace(W @ rhoV)))
    LW = tc.lift(W)
    I = np.eye(tc.s)
    Psi = V.reshape(-1, dA, dB)
    sig = Psi @ np.conj(np.swapaxes(Psi, 1, 2))
    wn = w / w.sum()
    # initial centre: the average reduced state
    centres = [np.einsum('n,nij->ij', wn, sig)]
    cache = {}

    def region(k, C):
        tau = (1 - shrink) * C[k] + shrink * np.eye(dA) / dA
        Oq, lnt = tc.quad_tau(tau)
        Gk = (I - tc.lift(tc.onebody_A(lnt)) - Oq) / np.log(2)
        cons = []
        for j in range(len(C)):
            if j == k:
                continue
            Xk = C[k] - C[j]
            ck = 0.5 * (np.linalg.norm(C[k]) ** 2 - np.linalg.norm(C[j]) ** 2)
            cons.append(tc.lift(tc.onebody_A(Xk)) - ck * I)
        return region_bound(tc, Gk, LW, cons)

    hist = []
    best = (-np.inf, None)
    while True:
        vals = [region(k, centres)[0] for k in range(len(centres))]
        L = trWr + min(vals) - winter_continuity(eps, min(dA, dB))
        hist.append((len(centres), float(L), time.perf_counter() - t0))
        if verbose:
            print(f"  K={len(centres):3d}  L={L:.5f}  worst region {int(np.argmin(vals))}")
        if L > best[0]:
            best = (L, [c.copy() for c in centres])
        if len(centres) >= K_max or time.perf_counter() - t0 > time_limit:
            break
        # branch: split the worst region by adding the atom of largest loss inside it
        k = int(np.argmin(vals))
        C = np.array(centres)
        D = -2 * np.real(np.einsum('nij,kji->nk', sig, C)) + \
            np.real(np.einsum('kij,kji->k', C, C))[None, :]
        lab = D.argmin(1)
        inside = np.nonzero(lab == k)[0]
        if len(inside) == 0:
            break
        dist = np.real(np.einsum('nij,nji->n', sig[inside] - C[k], sig[inside] - C[k]))
        new = sig[inside[np.argmax(wn[inside] * dist)]]
        centres.append(new)
        # recentre (one Lloyd step) so that centres stay near clusters of atoms
        C = np.array(centres)
        D = -2 * np.real(np.einsum('nij,kji->nk', sig, C)) + \
            np.real(np.einsum('kij,kji->k', C, C))[None, :]
        lab = D.argmin(1)
        centres = [np.einsum('n,nij->ij', wn[lab == q], sig[lab == q]) / wn[lab == q].sum()
                   if (lab == q).any() else C[q] for q in range(len(C))]
    return Result("bnb_voronoi", max(float(best[0]), 0.0), time=time.perf_counter() - t0,
                  record=dict(statement="E_F >= tr(W rho) + min_k lambda_min(G_k - lift W - "
                                        "sum nu (region constraints)) on Sym^2 V",
                              source="Muse Idea 3 minorant; Voronoi regions of reduced states; "
                                     "nodes/al-race.md", history=hist, regions=len(best[1]),
                              numerics="dense eigh, smallest eigenvalue lowered by allowance"))


def onebody_marginal(tc, v):
    """One-copy reduced state (r x r) of a unit vector v of Sym^2 V."""
    C = np.zeros((tc.r, tc.r), complex)
    C[tc.iu, tc.ju] = np.where(tc.iu == tc.ju, v, v / np.sqrt(2))
    C = C + C.T - np.diag(np.diag(C))
    return C @ C.conj().T


def bnb_joint(state, w, V, K_list=(1, 2, 4, 8, 16), iters=400, shrink=0.3, tscale=(1.0,),
              rank=None, seed=0, ppt_cuts=0):
    """Diagnostic (numerical): Voronoi regions of the atoms' reduced states, Muse's minorant per
    region, the field W and all multipliers optimised jointly by supergradient ascent.
    Returns {K: best value of tr(W rho) + min_k lambda_min(...)} WITHOUT eigenvalue allowances;
    used only to measure whether regions reduce the relaxation error."""
    dA, dB = state.dims
    Vr, lam_r, eps = support(state, rank)
    tc = TwoCopy(Vr, dA, dB)
    I = np.eye(tc.s)
    rhoV = Vr.conj().T @ state.rho @ Vr
    W0, _ = witness(state, w, V, Vr)
    Psi = V.reshape(-1, dA, dB)
    sig = Psi @ np.conj(np.swapaxes(Psi, 1, 2))
    wn = w / w.sum()
    rng = np.random.default_rng(seed)
    out = {}
    for K in K_list:
        # k-means centres of the atoms' reduced states
        idx = rng.choice(len(wn), min(K, len(wn)), replace=False, p=wn)
        C = sig[idx].copy()
        for _ in range(20):
            D = -2 * np.real(np.einsum('nij,kji->nk', sig, C)) + \
                np.real(np.einsum('kij,kji->k', C, C))[None, :]
            lab = D.argmin(1)
            for q in range(len(C)):
                if (lab == q).any():
                    C[q] = np.einsum('n,nij->ij', wn[lab == q], sig[lab == q]) / wn[lab == q].sum()
        regs = []
        for k in range(len(C)):
            Gs = []
            for ts in tscale:
                tau = ts * ((1 - shrink) * C[k] + shrink * np.eye(dA) / dA)
                Oq, lnt = tc.quad_tau(tau)
                Gs.append((I - tc.lift(tc.onebody_A(lnt)) - Oq) / np.log(2))
            cons = []
            for j in range(len(C)):
                if j != k:
                    ck = 0.5 * (np.linalg.norm(C[k]) ** 2 - np.linalg.norm(C[j]) ** 2)
                    cons.append(tc.lift(tc.onebody_A(C[k] - C[j])) - ck * I)
            regs.append(dict(G=Gs, cons=cons, nu=np.zeros(len(cons)), g=0))
        best = -np.inf
        for start in (W0, np.zeros_like(W0)):
            Wc = start.copy()
            for R in regs:
                R["nu"][:] = 0
            step = 0.5
            LWc = tc.lift(Wc)
            for it in range(iters):
                vals, vecs = [], []
                for R in regs:
                    bestg = None
                    for gi, G in enumerate(R["G"]):
                        M = G - LWc - sum(n * c for n, c in zip(R["nu"], R["cons"]))
                        ev, vv = np.linalg.eigh(M)
                        if bestg is None or ev[0] > bestg[0]:
                            bestg = (ev[0], vv[:, 0], gi)
                    vals.append(bestg[0]); vecs.append(bestg[1])
                    # multiplier step for this region
                    if len(R["cons"]):
                        g = np.array([-np.real(bestg[1].conj() @ c @ bestg[1]) for c in R["cons"]])
                        R["nu"] = np.clip(R["nu"] + step * g / (np.linalg.norm(g) + 1e-12), 0, None)
                k = int(np.argmin(vals))
                val = float(np.real(np.trace(Wc @ rhoV))) + vals[k]
                best = max(best, val)
                gW = rhoV - onebody_marginal(tc, vecs[k])
                Wc = Wc + step * gW / (np.linalg.norm(gW) + 1e-12)
                LWc = tc.lift(Wc)
                step *= 0.99
        out[K] = best
    return out


def sym_isometry(tc):
    """B: Sym^2 V -> V x V (r^2 x s), orthonormal columns."""
    r, s = tc.r, tc.s
    B = np.zeros((r * r, s))
    for a, (i, j) in enumerate(zip(tc.iu, tc.ju)):
        if i == j:
            B[i * r + i, a] = 1
        else:
            B[i * r + j, a] = B[j * r + i, a] = 1 / np.sqrt(2)
    return B


def pt2(M, r):
    """Partial transpose on the second copy of an operator on V x V (basis v_i)."""
    return M.reshape(r, r, r, r).transpose(0, 3, 2, 1).reshape(r * r, r * r)


def twocopy_ppt(state, w, V, ts=(0.3, 0.5, 0.7, 0.9), iters=300, max_cuts=30, rank=None,
                eig_allow=True):
    """One region, minorant a tangent of -log2 q (tau = t I), field W optimised by supergradient,
    plus partial-transpose cuts across the two copies (Muse Idea 1): for PSD Y on V x V,
    <psi psi|Y^T2|psi psi> >= 0, so lambda_min(G - lift W - sum s_j B^dag Y_j^T2 B) is still a
    lower bound on the price. Returns (proved value with allowances, history)."""
    dA, dB = state.dims
    Vr, lam_r, eps = support(state, rank)
    tc = TwoCopy(Vr, dA, dB)
    r = tc.r
    I = np.eye(tc.s)
    Bm = sym_isometry(tc)
    rhoV = Vr.conj().T @ state.rho @ Vr
    W0, _ = witness(state, w, V, Vr)
    hist = []
    bestall = (-np.inf, None)
    for t in ts:
        Oq, lnt = tc.quad_tau(t * np.eye(dA))
        G = (I - tc.lift(tc.onebody_A(lnt)) - Oq) / np.log(2)
        cuts, scal = [], []
        Wc = W0.copy()
        step = 0.5
        for it in range(iters):
            M = G - tc.lift(Wc) - sum(s * Z for s, Z in zip(scal, cuts)) if cuts else G - tc.lift(Wc)
            ev, vv = np.linalg.eigh(M)
            lo = ev[0] - (float(X.eig_err(M)) if eig_allow else 0.0)
            val = float(np.real(np.trace(Wc @ rhoV))) + lo
            if val > bestall[0]:
                bestall = (val, dict(t=t, cuts=len(cuts)))
            v = vv[:, 0]
            # supergradients: field and cut scales
            gW = rhoV - onebody_marginal(tc, v)
            Wc = Wc + step * gW / (np.linalg.norm(gW) + 1e-12)
            for j, Z in enumerate(cuts):
                g = -np.real(v.conj() @ Z @ v)
                scal[j] = max(0.0, scal[j] + step * g)
            # new cut from the ground vector every 10 steps
            if it % 10 == 5 and len(cuts) < max_cuts:
                Om = Bm @ v
                Gam = pt2(np.outer(Om, Om.conj()), r)
                e2, U2 = np.linalg.eigh(X.herm(Gam))
                neg = e2 < -1e-9
                if neg.any():
                    Y = (U2[:, neg]) @ U2[:, neg].conj().T
                    Z = X.herm(Bm.T @ pt2(Y, r) @ Bm)
                    cuts.append(Z)
                    scal.append(0.0)
            step *= 0.99
            hist.append((t, it, val))
    return bestall, hist
