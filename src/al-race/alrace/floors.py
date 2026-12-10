"""The loss at the atoms: a floor on what a family of entropy minorants can prove.

(explore/lower-bounds/advisor-atom-loss.md; checked here.) If a bound replaces S by m <= S on
pure states and then proves L = tr(W rho) + (a lower bound on min_psi [m(psi) - <psi|W|psi>]),
then for EVERY ensemble {p_i, psi_i} of rho, averaging m(psi_i) - <psi_i|W|psi_i> >= that lower
bound gives sum p_i m(psi_i) >= L. Hence U - L >= sum p_i [S(psi_i) - m(psi_i)] for the ensemble
behind U, whatever W and whatever relaxation. With branching into regions R_k with minorants
m_k, the same holds with m(psi_i) replaced by max over regions containing psi_i of m_k(psi_i)
(the branched bound is min_k of the region bounds). These are NUMERICAL diagnostics (floors),
never bounds.

Families (sigma = reduced state of an atom on A, q = tr sigma^2, all in bits):
  neglog_q  : m = -log2 q                         (Jensen)
  line_q    : best single line a - b q below S_min (tangent pricing, catalogue item 6)
  smin_q    : m = S_min(q), least entropy at purity q (Muse Idea 2; two-value vectors)
  tau_quad  : Muse Idea 3, m_tau(sigma) = [1 - tr sigma ln tau - sum_jk w_jk |sigma_jk|^2]/ln 2,
              w_jk = (ln tau_j - ln tau_k)/(tau_j - tau_k), one tau for all atoms
  gibbs_chi2: m = -tr sigma log2 tau - (tr(sigma tau^-1/2 sigma tau^-1/2) - 1)/ln 2 (Gibbs
              form with D <= sandwiched chi^2); dominated by tau_quad (w_jk <= 1/sqrt(tau_j tau_k))
  tau_quad[K]: tau_quad with K regions (one tau per cluster of atoms), the per-atom best.
  topk_k    : the prover's tail minorant (nodes/al-lower.md, "What survives the atom test"):
              keep the k largest Schmidt probabilities, -t log2 t - t log2(tail purity / t^2)
              for the tail of mass t; k = 1, 2, 4. Basis-free; its pricing is not built.
"""
import functools
import numpy as np


def reduced_states(V, dA, dB):
    Psi = V.reshape(-1, dA, dB)
    return Psi @ np.conj(np.swapaxes(Psi, 1, 2))


def ent_bits(sig):
    w = np.linalg.eigvalsh(sig)
    w = np.clip(w, 0, None)
    with np.errstate(divide='ignore', invalid='ignore'):
        return -np.where(w > 0, w * np.log2(np.where(w > 0, w, 1)), 0).sum(-1)


@functools.lru_cache(maxsize=16)
def smin_table(d, nq=4001):
    """Lower envelope (for diagnostics) of S_min(q) on a grid of q in [1/d, 1]."""
    qs = np.linspace(1 / d, 1, nq)
    best = np.full(nq, np.inf)
    for m in range(1, d + 1):
        q = 1 / m
        j = int(np.clip(np.round((q - 1 / d) / (1 - 1 / d) * (nq - 1)), 0, nq - 1))
        best[j] = min(best[j], np.log2(m))
        for n in range(1, d - m + 1):
            x = np.linspace(1 / (m + n), 1 / m, 8001)[1:]
            y = np.clip((1 - m * x) / n, 0, None)
            q = m * x * x + n * y * y
            with np.errstate(divide='ignore', invalid='ignore'):
                S = -(m * x * np.log2(x) + n * np.where(y > 0, y * np.log2(np.where(y > 0, y, 1)), 0))
            idx = np.clip(np.round((q - 1 / d) / (1 - 1 / d) * (nq - 1)).astype(int), 0, nq - 1)
            np.minimum.at(best, idx, S)
    for j in range(nq):
        if not np.isfinite(best[j]):
            best[j] = best[j - 1]
    # make it a lower envelope at grid resolution: min over neighbours
    b2 = best.copy()
    b2[1:] = np.minimum(b2[1:], best[:-1])
    b2[:-1] = np.minimum(b2[:-1], best[1:])
    return qs, b2


def tau_quad_minorant(sig, tau):
    """Muse Idea 3 in bits, batched over sig (n, d, d)."""
    t, Ut = np.linalg.eigh(tau)
    t = np.clip(t, 1e-300, None)
    lt = np.log(t)
    dt = t[:, None] - t[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        w = np.where(np.abs(dt) > 1e-14 * t[:, None], (lt[:, None] - lt[None, :]) / dt,
                     1 / t[:, None])
    s = np.conj(Ut.T) @ sig @ Ut
    lin = np.real(np.einsum('njj,j->n', s, lt))
    quad = np.real(np.einsum('jk,njk->n', w, np.abs(s) ** 2))
    return (1 - lin - quad) / np.log(2)


def gibbs_minorant(sig, tau):
    t, Ut = np.linalg.eigh(tau)
    t = np.clip(t, 1e-300, None)
    s = np.conj(Ut.T) @ sig @ Ut
    lin = np.real(np.einsum('njj,j->n', s, np.log2(t)))
    w = 1 / np.sqrt(t[:, None] * t[None, :])
    quad = np.real(np.einsum('jk,njk->n', w, np.abs(s) ** 2))
    return -lin - (quad - 1) / np.log(2)


def floors(w, V, dA, dB, K_list=(1, 4, 16, 64), rng=None):
    rng = rng or np.random.default_rng(0)
    w = w / w.sum()
    sig = reduced_states(V / np.linalg.norm(V, axis=1)[:, None], dA, dB)
    S = ent_bits(sig)
    U = float(w @ S)
    q = np.real(np.einsum('nij,nji->n', sig, sig))
    out = dict(U=U, atoms=len(w), purity_mean=float(w @ q),
               top_schmidt_mean=float(w @ np.linalg.eigvalsh(sig)[:, -1]))
    out["neglog_q"] = float(w @ (S + np.log2(q)))
    p = np.clip(np.linalg.eigvalsh(sig)[:, ::-1], 0, None)
    for k in (1, 2, 4):
        if k >= p.shape[1]:
            continue
        top = p[:, :k]
        t = np.clip(1 - top.sum(1), 0, None)
        tail2 = (p[:, k:] ** 2).sum(1)
        with np.errstate(divide='ignore', invalid='ignore'):
            mk = -np.where(top > 0, top * np.log2(np.where(top > 0, top, 1)), 0).sum(1) \
                - np.where(t > 0, t * np.log2(np.where(t > 0, t, 1)), 0) \
                - np.where(t > 0, t * np.log2(np.where(t > 0, tail2 / np.where(t > 0, t, 1) ** 2, 1)), 0)
        mk = np.where(t > 1e-15, mk, S)
        out[f"topk_{k}"] = float(w @ (S - mk))
    d = min(dA, dB)
    qs, sm = smin_table(d)
    out["smin_q"] = float(w @ (S - np.interp(q, qs, sm)))
    bestv = -np.inf
    for b in np.linspace(0, 80, 1601):
        a = (sm + b * qs).min()
        bestv = max(bestv, a - b * float(w @ q))
    out["line_q"] = U - bestv
    # one tau for all atoms: search over shrinkages of the average and t*I
    rhoA = np.einsum('n,nij->ij', w, sig)
    best_tq, best_g = -np.inf, -np.inf
    best_tau = None
    for u in (0.0, 0.05, 0.2, 0.5, 1.0):
        tau = (1 - u) * rhoA + u * np.eye(dA) / dA
        for s in (0.5, 1.0, 2.0):
            v = float(w @ tau_quad_minorant(sig, s * tau))
            if v > best_tq:
                best_tq, best_tau = v, s * tau
            best_g = max(best_g, float(w @ gibbs_minorant(sig, s * tau)))
    for t in np.geomspace(1 / dA, 1, 25):
        v = float(w @ tau_quad_minorant(sig, t * np.eye(dA)))
        if v > best_tq:
            best_tq, best_tau = v, t * np.eye(dA)
    out["tau_quad"] = U - best_tq
    out["gibbs_chi2"] = U - best_g
    # K regions: k-means style clustering of reduced states, tau_k = shrunk centroid,
    # each atom takes its best region minorant (the floor of an ideal branched bound)
    n = len(w)
    for K in K_list:
        if K == 1 or K > n:
            continue
        idx = rng.choice(n, K, replace=False, p=w)
        C = sig[idx].copy()
        for it in range(15):
            D = np.real(np.einsum('nij,kji->nk', sig, C)) * -2 + \
                np.real(np.einsum('kij,kji->k', C, C))[None, :]
            lab = D.argmin(1)
            for k in range(K):
                mk = lab == k
                if mk.any():
                    C[k] = np.einsum('n,nij->ij', w[mk], sig[mk]) / w[mk].sum()
        bestm = tau_quad_minorant(sig, best_tau)     # the single-tau region is always allowed
        for k in range(K):
            for u in (0.02, 0.1, 0.3):
                tau = (1 - u) * C[k] + u * np.eye(dA) / dA
                bestm = np.maximum(bestm, tau_quad_minorant(sig, tau))
        out[f"tau_quad[{K}]"] = float(w @ (S - bestm))
    return out
