"""Small rank: spatial branch and bound on the rays of the support (a cover of the rays).

The bound. For any Hermitian W on the support V (rank r), E_F(rho) >= tr(W rho) + e(W) with
e(W) = min over unit psi in V of g(psi) = S(psi) - <psi|W|psi>. We take W from the upper
ensemble (al-simplex Statement 12, W = Herm(S rho^-1)), for which tr(W rho) = U and e(W) is
minus the remaining gap, and prove a lower bound on e(W) by branch and bound.

Charts. In the eigenbasis (v_1..v_r) of V, every ray has a representative
psi~ = e_k + sum_{j != k} z_j e_j with |z_j| <= 1 (k the index of its largest component),
so the boxes Re z_j, Im z_j in [-1, 1] of the r charts cover all rays.

A box. Centre psi_0, offsets delta over the box (|delta| <= D). With Q~ = psi~ psi~^dag =
L(delta) + delta delta^dag, L(delta) = psi_0 psi_0^dag + psi_0 delta^dag + delta psi_0^dag (affine):
 * the homogeneous entropy S_h(X) = -tr X log2 X + tr X log2 tr X is concave and of degree one
   on positive matrices, hence superadditive: S_h(sigma_A(L + dd^dag)) >= S_h(sigma_A(L)) when
   sigma_A(L) >= 0 (sigma_A(dd^dag) >= 0, S_h >= 0);
 * -tr(W dd^dag) >= -lambda_max(W)_+ D^2;
 * so the numerator h = S_h(sigma_A Q~) - tr(W Q~) >= [S_h(sigma_A L) - tr(W L)] - lambda_max(W)_+ D^2,
   and the bracket is concave in delta: its minimum over the box is at one of the 2^(2r-2)
   vertices, PROVIDED sigma_A(L) is positive semidefinite at every vertex (then on the box);
 * (version 2, used) replace S_h by F_eta (see _ent_F): concave and of degree one on all
   Hermitian matrices of positive trace, F_eta <= S_h on positive matrices and F_eta >= 0 there.
   Then S_h(sigma_A Q~) >= F_eta(sigma_A Q~) >= F_eta(sigma_A L) + F_eta(sigma_A dd^dag)
   >= F_eta(sigma_A L), with no positivity condition on sigma_A(L): only tr L > 0 at the
   vertices. Near rays with a singular reduced state the negative eigenvalues of sigma_A(L)
   are of second order in the box size, so the loss there is second order too. Each eta gives
   a valid bound; the box takes the best of a few;
 * g = h / |psi~|^2 with |psi~|^2 in [N_min, N_max] (triangle inequality).
 Error: second order in the box size. Where positivity fails (near rays whose reduced state is
 singular) the box is bounded by continuity instead: for psi in the box the normalised rays are
 at trace distance T <= D / |psi_0|, so S(psi) >= S(psi_0) - [T log2(d-1) + h2(T)]
 (Audenaert-Petz, Winter CMP 2016 Lemma 1, for T <= 1 - 1/d) and <W> moves by <= 2 ||W|| T.
Branch: split the box of smallest lower bound along its widest coordinate. Stop at tolerance
(lowest box bound within tol of the best evaluated g) or time limit.
Rounding: entropies lowered by d * eta(eigenvalue allowance), positivity required with margin,
every other term rounded by a relative 1e-12. Entropy only (any concave homogeneous f works).
"""
import time
import numpy as np

from . import xp as X
from .bounds import Result, support, winter_continuity
from .scalar import h2

U = 2.0 ** -53


def _ent_h(Xm, dA):
    """Homogeneous entropy (bits) of a stack of Hermitian matrices with a lower allowance;
    returns (S_h lower, min eigenvalue minus allowance)."""
    w = np.linalg.eigvalsh(Xm)
    e = 8 * dA * U * np.linalg.norm(Xm, axis=(-2, -1)) + 1e-300
    wc = np.clip(w, 0, None)
    tr = wc.sum(-1)
    with np.errstate(divide='ignore', invalid='ignore'):
        Sv = -np.where(wc > 0, wc * np.log2(np.where(wc > 0, wc, 1)), 0).sum(-1)
        Sh = Sv + np.where(tr > 0, tr * np.log2(np.where(tr > 0, tr, 1)), 0)
    dS = dA * (-e * np.log2(e)) + 1e-12 * np.abs(Sh)
    return Sh - dS, w[..., 0] - e


ETAS = (1e-2, 1e-3, 1e-5, 1e-8)


def _ent_F(Xm, dA, etas=ETAS):
    """F_eta(X) = t * sum_k phi_eta(x_k / t), t = tr X > 0, x_k the eigenvalues of X, where
    phi_eta(y) = -y log2 y for y >= eta and y log2(1/eta) for y < eta (the chord from 0, extended
    linearly to y < 0). phi_eta is concave on the real line, so X -> tr phi_eta(X) is concave on
    Hermitian matrices and its perspective F_eta is concave and of degree one on {tr X > 0}
    (no positivity needed). On positive X, F_eta <= S_h, and F_eta(Y) >= 0 for Y >= 0.
    Returns lower values (len(etas), ...) with the eigenvalue allowance and the trace t."""
    w = np.linalg.eigvalsh(Xm)
    t = np.real(np.trace(Xm, axis1=-2, axis2=-1))
    e = 8 * dA * U * np.linalg.norm(Xm, axis=(-2, -1))
    out = []
    for eta in etas:
        with np.errstate(divide='ignore', invalid='ignore'):
            y = w / t[..., None]
            big = y >= eta
            phi = np.where(big, -y * np.log2(np.where(big, y, 1)), y * np.log2(1 / eta))
            F = t * phi.sum(-1)
        slope = np.log2(1 / eta) + 1 / np.log(2) + 1
        out.append(F - dA * e * slope - 1e-12 * np.abs(F))
    return np.array(out), t


class RayBnB:
    def __init__(self, state, W=None, ensemble=None, rank=None):
        dA, dB = state.dims
        Vr, lam, eps = support(state, rank)
        self.dA, self.dB, self.d = dA, dB, min(dA, dB)
        self.r = r = Vr.shape[1]
        self.eps = eps
        self.Vr = Vr
        Psi = Vr.T.reshape(r, dA, dB)
        self.T = np.einsum('aij,bkj->abik', Psi, Psi.conj())       # T[a,b] = Psi_a Psi_b^dag
        self.rhoV = X.herm(Vr.conj().T @ state.rho @ Vr)
        if W is None:
            from .bnb import witness
            W, _ = witness(state, ensemble[0], ensemble[1], Vr)
        self.W = X.herm(W)
        wW = np.linalg.eigvalsh(self.W)
        self.lmaxW = max(float(wW[-1]), 0.0) * (1 + 1e-12)
        self.normW = float(np.abs(wW).max()) * (1 + 1e-12)
        self.e_known = -self.lmaxW            # g >= 0 - lambda_max(W): a proved lower bound on e(W)
        nv = 2 * (r - 1)
        self.signs = np.array(np.meshgrid(*[[-1.0, 1.0]] * nv, indexing='ij')).reshape(nv, -1).T

    def sigmaA(self, Q):
        return np.einsum('...ab,abik->...ik', Q, self.T)

    def g_at(self, psi):
        """g at (unnormalised) points psi (n, r): value, float (an upper estimate of e)."""
        nrm = np.einsum('ni,ni->n', psi.conj(), psi).real
        Q = np.einsum('na,nb->nab', psi, psi.conj())
        w = np.clip(np.linalg.eigvalsh(self.sigmaA(Q)), 0, None) / nrm[:, None]
        with np.errstate(divide='ignore', invalid='ignore'):
            S = -np.where(w > 0, w * np.log2(np.where(w > 0, w, 1)), 0).sum(-1)
        return S - np.einsum('na,ab,nb->n', psi.conj(), self.W, psi).real / nrm

    def _points(self, chart, cx, cy):
        """Embed chart coordinates (n, r-1) real/imag into psi (n, r)."""
        n = len(chart)
        psi = np.zeros((n, self.r), complex)
        idx = np.array([[j for j in range(self.r) if j != k] for k in range(self.r)])
        rows = np.arange(n)[:, None]
        psi[rows, idx[chart]] = cx + 1j * cy
        psi[np.arange(n), chart] = 1.0
        return psi

    def lower(self, chart, cx, cy, hx, hy):
        """Rigorous lower bound of g on each box (batched)."""
        n, m = cx.shape
        psi0 = self._points(chart, cx, cy)
        D2 = (hx ** 2 + hy ** 2).sum(1)
        D = np.sqrt(D2)
        n0 = np.sqrt(np.einsum('ni,ni->n', psi0.conj(), psi0).real)
        # vertices: offsets delta (n, nv, r)
        sg = self.signs                                   # (nv, 2m)
        dx = sg[None, :, :m] * hx[:, None, :]
        dy = sg[None, :, m:] * hy[:, None, :]
        idx = np.array([[j for j in range(self.r) if j != k] for k in range(self.r)])
        delta = np.zeros((n, sg.shape[0], self.r), complex)
        rows = np.arange(n)[:, None, None]
        cols = idx[chart][:, None, :]
        delta[rows, np.arange(sg.shape[0])[None, :, None], cols] = dx + 1j * dy
        p0 = psi0[:, None, :]
        Lm = (np.einsum('nva,nvb->nvab', np.broadcast_to(p0, delta.shape), np.broadcast_to(p0, delta.shape).conj())
              + np.einsum('nva,nvb->nvab', np.broadcast_to(p0, delta.shape), delta.conj())
              + np.einsum('nva,nvb->nvab', delta, np.broadcast_to(p0, delta.shape).conj()))
        Fl, tL = _ent_F(self.sigmaA(Lm), self.dA)               # (neta, n, nv), (n, nv)
        trWL = np.einsum('nvab,ba->nv', Lm, self.W).real
        num = Fl - trWL[None] - 1e-12 * np.abs(trWL)[None]
        ok = (tL > 1e-12).all(1)
        # the dropped term F(sigma(dd^dag)) - tr(W dd^dag): >= -lambda_max(W)_+ |d|^2 (F >= 0), and
        # >= |d|^2 (e_known - d eta/(e ln 2)) (F >= S_h - that, and S_h - <W> >= e(W) >= e_known
        # on the unit vector d/|d| of the support); e_known is a proved lower bound on e(W)
        etas = np.array(ETAS)
        coef = np.minimum(self.lmaxW, np.maximum(0.0, self.d * etas / (np.e * np.log(2))
                                                    - self.e_known)) * (1 + 1e-12)
        hlow = (num.min(2) - coef[:, None] * D2[None]).max(0)
        Nmin = np.maximum(n0 - D, 0.0) ** 2
        Nmax = (n0 + D) ** 2
        with np.errstate(divide='ignore', invalid='ignore'):
            conc = np.where(hlow >= 0, hlow / Nmax, np.where(Nmin > 0, hlow / Nmin, -np.inf))
        # continuity fallback
        T = np.minimum(D / n0, 1.0)
        dd = self.d
        fa = np.where(T <= 1 - 1 / dd, T * np.log2(max(dd - 1, 1)) + h2(T), np.log2(dd))
        g0 = self.g_at(psi0)
        cont = g0 - fa - 2 * self.normW * T - 1e-10
        return np.where(ok, np.maximum(conc, cont), cont), g0

    def run(self, time_limit=60.0, tol=1e-3, batch=512, max_boxes=2_000_000, verbose=False,
            seeds=None, target=None):
        """target: stop as soon as the lower bound on e reaches it (e.g. -allowed gap)."""
        t0 = time.perf_counter()
        r, m = self.r, self.r - 1
        chart = np.arange(r)
        cx = np.zeros((r, m)); cy = np.zeros((r, m))
        hx = np.ones((r, m)); hy = np.ones((r, m))
        lb, g0 = self.lower(chart, cx, cy, hx, hy)
        best_up = float(g0.min())
        if seeds is not None and len(seeds):
            best_up = min(best_up, float(self.g_at(seeds).min()))
        hist = []
        nproc = r
        while True:
            k = min(batch, len(lb))
            sel = np.argpartition(lb, k - 1)[:k] if k < len(lb) else np.arange(len(lb))
            glob = float(lb.min())
            self.e_known = max(self.e_known, glob)     # proved: every ray lies in a live box
            hist.append((nproc, glob, best_up, time.perf_counter() - t0))
            if best_up - glob <= tol or (target is not None and glob >= target) or time.perf_counter() - t0 > time_limit or len(lb) > max_boxes:
                break
            keep = np.ones(len(lb), bool); keep[sel] = False
            # split selected boxes along their widest coordinate
            H = np.concatenate([hx[sel], hy[sel]], 1)
            j = H.argmax(1)
            ch = np.concatenate([chart[sel]] * 2)
            ncx = np.concatenate([cx[sel]] * 2); ncy = np.concatenate([cy[sel]] * 2)
            nhx = np.concatenate([hx[sel]] * 2); nhy = np.concatenate([hy[sel]] * 2)
            nb = len(sel)
            for half, sgn in ((slice(0, nb), -1.0), (slice(nb, 2 * nb), 1.0)):
                rows = np.arange(nb)
                jj = j
                isx = jj < m
                rx, cxj = rows[isx], jj[isx]
                ry, cyj = rows[~isx], jj[~isx] - m
                base = half.start
                nhx[base + rx, cxj] = hx[sel][rx, cxj] / 2
                ncx[base + rx, cxj] = cx[sel][rx, cxj] + sgn * hx[sel][rx, cxj] / 2
                nhy[base + ry, cyj] = hy[sel][ry, cyj] / 2
                ncy[base + ry, cyj] = cy[sel][ry, cyj] + sgn * hy[sel][ry, cyj] / 2
            nlb, ng0 = self.lower(ch, ncx, ncy, nhx, nhy)
            nproc += len(ch)
            best_up = min(best_up, float(ng0.min()))
            chart = np.concatenate([chart[keep], ch]); lb = np.concatenate([lb[keep], nlb])
            cx = np.concatenate([cx[keep], ncx]); cy = np.concatenate([cy[keep], ncy])
            hx = np.concatenate([hx[keep], nhx]); hy = np.concatenate([hy[keep], nhy])
            # prune boxes that can no longer hold the minimum: none needed for a lower bound,
            # but drop boxes far above the incumbent to save memory
            far = lb > best_up + 1.0
            if far.any() and len(lb) > 200000:
                chart, lb, cx, cy, hx, hy = (a[~far] for a in (chart, lb, cx, cy, hx, hy))
            if verbose and len(hist) % 50 == 0:
                print(f"   boxes {len(lb):8d} processed {nproc:9d} lower {glob:+.5f} "
                      f"best {best_up:+.5f} t={time.perf_counter()-t0:.1f}s")
        trWr = float(np.real(np.trace(self.W @ self.rhoV)))
        e_low = float(lb.min())
        L = trWr + e_low - 1e-12 * (abs(trWr) + abs(e_low)) - winter_continuity(self.eps, self.d)
        return L, dict(e_low=e_low, e_up=best_up, trWrho=trWr, boxes=int(len(lb)),
                       processed=int(nproc), history=hist, time=time.perf_counter() - t0)


def chart_bnb(state, ensemble=None, W=None, time_limit=60.0, tol=1e-3, rank=None, verbose=False,
              target=None):
    t0 = time.perf_counter()
    B = RayBnB(state, W=W, ensemble=ensemble, rank=rank)
    seeds = None
    if ensemble is not None:
        seeds = np.asarray(ensemble[1]) @ B.Vr.conj()      # atoms (rows) in the support basis
    L, info = B.run(time_limit=time_limit, tol=tol, verbose=verbose, seeds=seeds, target=target)
    return Result("chart_bnb", max(L, 0.0), time=time.perf_counter() - t0, record=dict(
        statement="E_F >= tr(W rho) + (branch-and-bound lower bound on min_psi S(psi) - <W>), "
                  "boxes in affine charts of the rays of supp(rho)",
        source="nodes/al-race.md, bound 'chart_bnb'; concavity of the homogeneous entropy; "
               "Audenaert-Petz (Winter Lemma 1); Winter Cor. 4 for the support cut",
        numerics="entropy lowered by d*eta(allowance), positivity with margin, 1e-12 relative",
        rank=B.r, **{k: v for k, v in info.items() if k != "history"},
        history=info["history"][-20:], costs="entropy (any concave degree-one f)"),
        payload=dict(kind="chart", S=B.Vr, W=B.W))
