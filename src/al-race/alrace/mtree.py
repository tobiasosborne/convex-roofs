"""A tree on reduced matrices (nodes/al-lower.md, Statement 11), to measure how many leaves gold needs.

The bound. For W Hermitian on the support V of rho, E_F >= tr(W rho) + e(W), e(W) = min over unit
z in V of S(sigma_z) - <z|W|z>, sigma_z the reduced state on A (as in alrace.chart). Here the
minimisation is split by the REDUCED STATE: coordinates c_j = tr(sigma X_j) in an orthonormal
basis X_j of traceless Hermitian d x d matrices (sigma = I/d + sum_j c_j X_j); a leaf is a box
lo <= c <= hi; the root box [-s, s]^(d^2-1), s = sqrt(1 - 1/d), holds every density matrix
(||sigma - I/d||_F^2 = tr sigma^2 - 1/d <= 1 - 1/d). On a leaf with centre M and Euclidean
half-diagonal h (so ||sigma - M||_op <= ||sigma - M||_F <= h), two affine minorants of S:

 (a) operator monotone log (Statement 11): sigma <= T := (M + hI)_+ + delta I, so
     S(sigma) >= -tr sigma log2 T; loss <= log2 tr T (first order in h);
 (b) Gibbs with a reference tau > 0 of trace one: S(sigma) = -tr sigma log2 tau - D(sigma||tau),
     and D(sigma||tau) <= log2 tr(sigma^2 tau^-1) (relative entropy <= Petz-Renyi 2) =
     log2(1 + tr(D tau^-1 D)) <= log2(1 + ||D||_F^2 / lambda_min(tau)), D = sigma - tau (proof:
     expand (tau + D)^2 tau^-1, tr D = 0). With tau = (1-s) M + s I/d and ||D||_F <=
     h + s ||M - I/d||_F this is a constant subtraction (second order in h when lambda_min(M) is
     not small).
For a minorant -tr sigma K - k0 the leaf price with multipliers mu is
     b = lambda_min( Pi[(K + sum_j mu_j X_j) x I]Pi - W ) - sum_j max(mu_j lo_j, mu_j hi_j) - k0,
valid for every z whose reduced state lies in the leaf (the multiplier term is <= 0 there).
min over live leaves of b is a proved lower bound on e(W). Empty leaves (lambda_min(M) + h < 0)
are discarded. Children keep their parent's price as a floor.
Rounding: r x r and d x d eigenvalues carry 8 n u ||A||_F; a relative 1e-12 elsewhere.
This module is a MEASUREMENT of the leaf count; its bound is proved but it is not raced.
"""
import time
import numpy as np

from .bounds import support, winter_continuity

U = 2.0 ** -53


def traceless_basis(d):
    """Orthonormal (Frobenius) basis of traceless Hermitian d x d matrices, (d^2-1, d, d)."""
    B = []
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((d, d), complex); E[i, j] = -1j / np.sqrt(2); E[j, i] = 1j / np.sqrt(2)
            B.append(E)
    for k in range(1, d):
        D = np.zeros(d); D[:k] = 1; D[k] = -k
        B.append(np.diag(D / np.linalg.norm(D)).astype(complex))
    return np.array(B)


class MarginalTree:
    def __init__(self, state, W=None, ensemble=None, rank=None):
        dA, dB = state.dims
        Vr, lam, eps = support(state, rank)
        self.d, self.dB, self.r, self.eps = dA, dB, Vr.shape[1], eps
        self.dmin = min(dA, dB)
        r = self.r
        Psi = Vr.T.reshape(r, dA, dB)
        self.Tab = np.einsum('aij,bkj->abik', Psi, Psi.conj())          # Psi_a Psi_b^dag
        self.X = traceless_basis(dA)
        # G[j, a, b] = <v_a|(X_j x 1)|v_b> = tr(X_j Psi_b Psi_a^dag)
        self.G = np.einsum('jik,baki->jab', self.X, self.Tab)
        if W is None:
            from .bnb import witness
            W, _ = witness(state, ensemble[0], ensemble[1], Vr)
        self.W = 0.5 * (W + W.conj().T)
        self.rhoV = Vr.conj().T @ state.rho @ Vr
        self.n = len(self.X)
        self.s0 = np.sqrt(1 - 1 / dA)

    def _Kr(self, K):
        """<v_a|(K x 1)|v_b> for a stack of d x d matrices K: (m, r, r)."""
        return np.einsum('mik,baki->mab', K, self.Tab)

    def price(self, lo, hi, mu_steps=8):
        """Proved lower price on each leaf (m leaves); -inf for none, +inf for empty leaves."""
        m, d = len(lo), self.d
        c = 0.5 * (lo + hi)
        hw = 0.5 * (hi - lo)
        h = np.sqrt((hw ** 2).sum(1)) * (1 + 1e-12)
        M = np.eye(d) / d + np.einsum('mj,jik->mik', c, self.X)
        lm, Um = np.linalg.eigh(M)
        e_d = 8 * d * U * np.linalg.norm(M, axis=(1, 2)) + 1e-15
        empty = lm[:, 0] + h + e_d < 0
        cands = []                                            # (K stacks, k0)
        for delta in (1e-2, 1e-4, 1e-7):
            t = np.clip(lm + h[:, None] + e_d[:, None], 0, None) + delta
            K = np.einsum('mik,mk,mjk->mij', Um, -np.log2(t), Um.conj())
            cands.append((K, np.zeros(m)))
        mnorm = np.sqrt(np.clip((lm ** 2).sum(1) - 1 / d, 0, None))  # ||M - I/d||_F
        for s in (0.0, 0.01, 0.1, 0.3):
            tl = (1 - s) * lm + s / d - e_d[:, None]
            ok = tl[:, 0] > 1e-14
            tl = np.where(ok[:, None], tl, 1.0)
            Dn = h + s * mnorm
            k0 = np.where(ok, np.log2(1 + Dn ** 2 / tl[:, 0]), np.inf)
            K = np.einsum('mik,mk,mjk->mij', Um, -np.log2(tl), Um.conj())
            cands.append((K, k0))
        best = np.full(m, -np.inf)
        bestK, bestk0 = None, None
        for K, k0 in cands:
            A = self._Kr(K) - self.W[None]
            A = 0.5 * (A + np.conj(np.swapaxes(A, 1, 2)))
            w = np.linalg.eigvalsh(A)[:, 0]
            er = 8 * self.r * U * np.linalg.norm(A, axis=(1, 2))
            b = w - er - k0 - 1e-12 * np.abs(w)
            better = b > best
            if bestK is None:
                bestK, bestk0 = K.copy(), k0.copy()
            bestK[better], bestk0[better] = K[better], k0[better]
            best = np.maximum(best, b)
        # multipliers on the coordinates, by supergradient ascent from the best candidate
        if mu_steps:
            fin = np.isfinite(bestk0) & ~empty
            if fin.any():
                Kb = self._Kr(bestK[fin]) - self.W[None]
                lo_f, hi_f, k0f = lo[fin], hi[fin], bestk0[fin]
                mu = np.zeros((fin.sum(), self.n))
                scale = np.maximum(hw[fin].max(1), 1e-6)
                bf = best[fin].copy()
                for it in range(mu_steps):
                    A = Kb + np.einsum('mj,jab->mab', mu, self.G)
                    A = 0.5 * (A + np.conj(np.swapaxes(A, 1, 2)))
                    wv, vv = np.linalg.eigh(A)
                    er = 8 * self.r * U * np.linalg.norm(A, axis=(1, 2))
                    pen = np.maximum(mu * lo_f, mu * hi_f).sum(1)
                    b = wv[:, 0] - er - pen - k0f - 1e-12 * (np.abs(wv[:, 0]) + np.abs(pen))
                    bf = np.maximum(bf, b)
                    z = vv[:, :, 0]
                    cz = np.einsum('ma,jab,mb->mj', z.conj(), self.G, z).real
                    g = cz - np.where(mu > 0, hi_f, np.where(mu < 0, lo_f, 0.5 * (lo_f + hi_f)))
                    gn = np.linalg.norm(g, axis=1) + 1e-300
                    mu = mu + (0.5 / (it + 1)) * g / gn[:, None] / scale[:, None]
                best[fin] = bf
        best[empty] = np.inf
        return best

    def run(self, time_limit=60.0, batch=256, target=None, verbose=False, max_leaves=3_000_000):
        t0 = time.perf_counter()
        n = self.n
        lo = -self.s0 * np.ones((1, n)); hi = self.s0 * np.ones((1, n))
        pr = self.price(lo, hi)
        hist = []
        nproc = 1
        trWr = float(np.real(np.trace(self.W @ self.rhoV)))
        while True:
            live = np.isfinite(pr) | (pr == -np.inf)
            live &= pr < np.inf
            lo, hi, pr = lo[live], hi[live], pr[live]
            glob = float(pr.min()) if len(pr) else np.inf
            hist.append((nproc, len(pr), glob, time.perf_counter() - t0))
            if (target is not None and glob >= target) or time.perf_counter() - t0 > time_limit \
                    or len(pr) > max_leaves or not len(pr):
                break
            k = min(batch, len(pr))
            sel = np.argpartition(pr, k - 1)[:k] if k < len(pr) else np.arange(len(pr))
            keep = np.ones(len(pr), bool); keep[sel] = False
            w = hi[sel] - lo[sel]
            j = w.argmax(1)
            mid = 0.5 * (hi[sel, j] + lo[sel, j])
            lo1, hi1 = lo[sel].copy(), hi[sel].copy(); hi1[np.arange(k), j] = mid
            lo2, hi2 = lo[sel].copy(), hi[sel].copy(); lo2[np.arange(k), j] = mid
            nlo = np.concatenate([lo1, lo2]); nhi = np.concatenate([hi1, hi2])
            npr = np.maximum(self.price(nlo, nhi), np.concatenate([pr[sel], pr[sel]]))
            nproc += 2 * k
            lo = np.concatenate([lo[keep], nlo]); hi = np.concatenate([hi[keep], nhi])
            pr = np.concatenate([pr[keep], npr])
            if verbose and len(hist) % 20 == 0:
                print(f"   leaves {len(pr):8d} processed {nproc:9d} lower {glob:+.4f} "
                      f"t={time.perf_counter()-t0:.1f}s", flush=True)
        L = trWr + glob - 1e-12 * (abs(trWr) + abs(glob)) - winter_continuity(self.eps, self.dmin)
        return L, dict(e_low=glob, trWrho=trWr, leaves=int(len(pr)), processed=int(nproc),
                       history=hist, time=time.perf_counter() - t0)
