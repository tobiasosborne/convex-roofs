"""Rank two: a certified field on the Bloch sphere of the support (branching on rays).

Setting. rho has support V = span(v1, v2) (after a cut paid for by Winter's continuity). A pure
state of V is a point n of the unit sphere: |psi><psi| = Q(n) = (1 + n.sigma)/2 in the basis
(v1, v2); rho itself is Q at the Bloch vector r = (0, 0, (l1 - l2)/(l1 + l2)). Its reduced state
is sigma_A(Q) = sum_ab Q_ab Psi_a Psi_b^dag, LINEAR in Q (Psi_a = v_a as a dA x dB matrix).

The bound. For any (a, b) with a + b.n <= S(sigma_A(Q(n))) on the whole sphere,
E_F(rho) >= a + b.r (average over an optimal ensemble: sum p_i n_i = r).

Checking a + b.n <= S on a spherical triangle T with unit vertices u1, u2, u3:
 (i) concavity. T lies in the cone over the flat triangle, between it and the sphere, so
     T is inside the polytope P = conv{u_j, u_j / h}, h = distance from 0 to the plane of
     the flat triangle (a point t*y of T, y in the flat triangle, has 1 <= t <= 1/h).
     n -> sigma_A(Q(n)) is affine; if it is positive semidefinite at the six vertices of P it is
     so on P, and X -> -tr X log X is concave on positive semidefinite matrices of any trace, so
     S - a - b.n is concave on P and its minimum over P is at a vertex: it suffices to check the
     six vertices. Error is second order in the size of T (the outer vertices are at distance
     about (angle)^2 / 2 from the sphere).
 (ii) continuity, where (i) fails (outer vertices not positive: near the d rays of V whose
     reduced state is singular). T lies in the cap of angle alpha about the normalised centroid
     c; for n in it the pure states are at trace distance <= sin(alpha/2), so are their
     reduced states, and Audenaert-Petz (Winter CMP 2016, Lemma 1) gives
     S(n) >= S(c) - [s log2(d-1) + h2(s)], s = sin(alpha/2) <= 1 - 1/d, while
     b.n <= b.c + |b| 2 s.
The field (a, b) is chosen by a linear program over the constraints of all triangles; the
proved value is then recomputed for that (a, b) with every constraint rounded outward:
entropies lowered by their eigenvalue allowance, positivity required with margin.
Triangles whose constraint is nearly active are subdivided (branching), and the LP re-solved.
Holds for f = entropy; for any f concave on positive matrices with a Fannes-type modulus the
same proof works with that modulus.
"""
import time
import numpy as np
from scipy.optimize import linprog

from . import xp as X
from .bounds import Result, support, winter_continuity
from .scalar import h2

U = 2.0 ** -53


def icosphere(level):
    t = (1 + 5 ** 0.5) / 2
    V = np.array([[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t],
                  [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]], float)
    V /= np.linalg.norm(V, axis=1)[:, None]
    F = np.array([[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4],
                  [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8],
                  [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]])
    T = V[F]                     # (20, 3, 3): triangles as vertex triples
    for _ in range(level):
        T = subdivide(T)
    return T


def subdivide(T):
    a, b, c = T[:, 0], T[:, 1], T[:, 2]
    def mid(x, y):
        m = x + y
        return m / np.linalg.norm(m, axis=1)[:, None]
    ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
    return np.concatenate([np.stack(s, 1) for s in
                           ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))])


def _Q(m):
    """Q(m) = (1 + m.sigma)/2 for an array of 3-vectors, shape (..., 2, 2)."""
    x, y, z = m[..., 0], m[..., 1], m[..., 2]
    Q = np.empty(m.shape[:-1] + (2, 2), complex)
    Q[..., 0, 0] = (1 + z) / 2
    Q[..., 1, 1] = (1 - z) / 2
    Q[..., 0, 1] = (x - 1j * y) / 2
    Q[..., 1, 0] = (x + 1j * y) / 2
    return Q


class Rank2:
    def __init__(self, state, cut_rank=2):
        dA, dB = state.dims
        Vr, lam, eps = support(state, rank=cut_rank)
        self.d = min(dA, dB)
        self.dA, self.dB = dA, dB
        self.eps = eps
        self.lam = lam / lam.sum()
        self.r = np.array([0.0, 0.0, self.lam[0] - self.lam[1]])
        Psi = Vr.T.reshape(2, dA, dB)
        self.T = np.einsum('aij,bkj->abik', Psi, Psi.conj())        # T[a,b] = Psi_a Psi_b^dag

    def sigma(self, m):
        return np.einsum('...ab,abik->...ik', _Q(m), self.T)

    def ent(self, m):
        """(lower bound on S, min eigenvalue minus allowance) at points m (not normalised)."""
        X_ = self.sigma(m)
        w = np.linalg.eigvalsh(X_)
        e = 8 * self.dA * U * np.linalg.norm(X_, axis=(-2, -1)) + 1e-300
        wc = np.clip(w, 0, None)
        with np.errstate(divide='ignore', invalid='ignore'):
            S = -np.where(wc > 0, wc * np.log2(np.where(wc > 0, wc, 1)), 0).sum(-1)
        dS = self.dA * (-e * np.log2(e))
        return S - dS, w[..., 0] - e

    def cell_data(self, T):
        """For triangles T (n,3,3): kind 'vert' with 6 points and lower entropies, or 'cap'."""
        n1 = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        n1 /= np.linalg.norm(n1, axis=1)[:, None]
        h = np.abs(np.einsum('ij,ij->i', n1, T[:, 0]))
        outer = T / h[:, None, None] * (1 + 4 * U)
        P = np.concatenate([T, outer], 1)                        # (n, 6, 3)
        S, mineig = self.ent(P)
        ok = (mineig > 0).all(1)
        c = T.sum(1)
        c /= np.linalg.norm(c, axis=1)[:, None]
        cosang = np.clip(np.einsum('nj,nkj->nk', c, T).min(1), -1, 1)
        alpha = np.arccos(cosang) * (1 + 1e-12) + 1e-15
        s = np.sin(alpha / 2)
        Sc, _ = self.ent(c)
        dd = self.d
        fa = np.where(s <= 1 - 1 / dd, s * np.log2(max(dd - 1, 1)) + h2(s), np.log2(dd))
        return dict(P=P, S=S, ok=ok, c=c, s=s, capS=Sc - fa)

    def value(self, a, b, data):
        """Per-triangle lower bound on min_T [S - b.n]; then L = min + b.r (with rounding)."""
        nb = np.linalg.norm(b)
        vert = (data["S"] - data["P"] @ b).min(1) - 1e-12 * (1 + nb)
        cap = data["capS"] - data["c"] @ b - nb * 2 * data["s"] - 1e-12 * (1 + nb)
        return np.where(data["ok"], vert, cap)


def chart2(state, max_cells=200000, rounds=25, level0=4, tol=1e-9, time_limit=60.0,
           cap_s=1e-5, per_round=3000):
    """Proved E_F lower bound for a state of rank two (support cut paid by Winter)."""
    t0 = time.perf_counter()
    R = Rank2(state)
    T = icosphere(level0)
    data = R.cell_data(T)

    def refine(T, data, sel):
        Tn = subdivide(T[sel])
        dn = R.cell_data(Tn)
        return (np.concatenate([T[~sel], Tn]),
                {k: np.concatenate([data[k][~sel], dn[k]]) for k in data})

    # the cells where concavity cannot be used (near rays with a singular reduced state) are
    # few; refine them until their continuity term is small
    for _ in range(40):
        bad = (~data["ok"]) & (data["s"] > cap_s)
        if not bad.any() or len(T) > max_cells:
            break
        T, data = refine(T, data, bad)
    best, bestab, hist = -np.inf, None, []
    bnorm = 10.0
    for it in range(rounds):
        ok = data["ok"]
        Pk = data["P"][ok].reshape(-1, 3)
        Sk = data["S"][ok].reshape(-1)
        A_ub = [np.hstack([np.ones((len(Pk), 1)), Pk])]
        b_ub = [Sk]
        if (~ok).any():
            cc = data["c"][~ok]
            A_ub.append(np.hstack([np.ones((len(cc), 1)), cc]))
            b_ub.append(data["capS"][~ok] - 1.5 * bnorm * 2 * data["s"][~ok])
        A_ub, b_ub = np.vstack(A_ub), np.concatenate(b_ub)
        res = linprog(-np.concatenate([[1.0], R.r]), A_ub=A_ub, b_ub=b_ub,
                      bounds=[(None, None)] + [(-100, 100)] * 3, method="highs")
        if res.status != 0:
            break
        b = res.x[1:]
        bnorm = max(np.linalg.norm(b), 1e-3)
        cellv = R.value(None, b, data)
        a = cellv.min()
        L = a + b @ R.r - 1e-12 * (1 + np.linalg.norm(b))
        if L > best:
            best, bestab = L, (a, b.copy())
        hist.append((len(T), float(L), time.perf_counter() - t0))
        if time.perf_counter() - t0 > time_limit or len(T) >= max_cells:
            break
        # branch: subdivide the cells whose bound is nearly active
        slack = cellv - a
        k = min(per_round, len(T))
        sel = np.zeros(len(T), bool)
        sel[np.argsort(slack)[:k]] = True
        sel &= slack < max(np.quantile(slack, 0.5), tol)
        if not sel.any():
            break
        T, data = refine(T, data, sel)
    val = best - winter_continuity(R.eps, R.d)
    a, b = bestab
    return Result("chart2", max(float(val), 0.0), time=time.perf_counter() - t0, record=dict(
        statement="E_F >= a + b.r with a + b.n <= S(n) on the Bloch sphere of supp(rho), "
                  "checked on spherical triangles by concavity (6 vertices) or Audenaert-Petz",
        source="nodes/al-race.md, bound 'chart2'; Winter CMP 2016 Lemma 1 and Cor. 4",
        numerics="entropies lowered by d * eta(eig allowance); positivity with margin; "
                 "b.n rounded by 1e-12(1+|b|); Winter for the rank-2 cut",
        a=float(a), b=b.tolist(), cells=len(T), cut_eps=R.eps, history=hist,
        costs="entropy (any concave f with a continuity modulus)"))
