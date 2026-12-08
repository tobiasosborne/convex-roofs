"""Independent checker for the certificates of grid_bound (node co-grid).

Question: does the output of `grid.grid_bound` prove lower <= roof_f(rho) <= upper?  This file
imports nothing from grid.py, qexact.py, ival.py or net.py; it uses only `fractions` and its own
Gaussian-rational arithmetic (pairs of Fractions), and different algorithms:
  * rho, the cost matrix K and all derived matrices are rebuilt from the caller's float input;
  * the mean of the ensemble is recomputed in the ambient space (d x d), not in coefficients;
  * positive definiteness is tested by Sylvester's criterion (leading principal minors of the
    real 2n x 2n form, by fraction-free Bareiss elimination), not by LDL;
  * the net is regenerated from (r, M) by its own loop and compared as a set;
  * the grid minimum of f - y_W is recomputed exactly (polynomial costs: ambient tensor formula)
    over every grid ray; for general costs the cost's own `enclose` is used (it belongs to the
    cost, not to the solver);
  * the two lower bounds L_W and L_A8 are recomputed in exact rationals.

Command: used by test/co-grid/test_check.py and src/co-grid/run_grid.py.
"""
from __future__ import annotations

import math
from fractions import Fraction
from itertools import product, permutations

import numpy as np

# ------------------------------------------------------------------ Gaussian rationals as pairs


def c_(x):
    """(re, im) Fractions from float/complex/Fraction/int/object with .re, .im."""
    if hasattr(x, "re") and hasattr(x, "im") and isinstance(getattr(x, "re"), Fraction):
        return (x.re, x.im)
    if isinstance(x, tuple):
        return (Fraction(x[0]), Fraction(x[1]))
    if isinstance(x, (int, Fraction)):
        return (Fraction(x), Fraction(0))
    z = complex(x)
    return (Fraction(z.real), Fraction(z.imag))


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cconj(a):
    return (a[0], -a[1])


def cabs2(a):
    return a[0] * a[0] + a[1] * a[1]


Z0 = (Fraction(0), Fraction(0))


def _scale(a, q):
    return (a[0] * q, a[1] * q)


def mat(a):
    return [[c_(x) for x in row] for row in a]


def mm(a, b):
    n, m, p = len(a), len(b), len(b[0])
    return [[_sum(cmul(a[i][k], b[k][j]) for k in range(m)) for j in range(p)] for i in range(n)]


def _sum(it):
    s = Z0
    for x in it:
        s = cadd(s, x)
    return s


def dag(a):
    return [[cconj(a[j][i]) for j in range(len(a))] for i in range(len(a[0]))]


def kr(a, b):
    return [[cmul(a[i][j], b[k][l]) for j in range(len(a[0])) for l in range(len(b[0]))] for i in range(len(a)) for k in range(len(b))]


# ------------------------------------------------------------------ Sylvester's criterion


def _bareiss_minors(Mq):
    """Leading principal minors of a real Fraction matrix, by fraction-free Bareiss on integers."""
    n = len(Mq)
    den = 1
    for row in Mq:
        for x in row:
            den = den * x.denominator // math.gcd(den, x.denominator)
    A = [[int(x * den) for x in row] for row in Mq]
    minors = []
    prev = 1
    for k in range(n):
        if A[k][k] == 0:
            # leading minor zero -> not positive definite
            minors.append(Fraction(0))
            return minors
        minors.append(Fraction(A[k][k], den ** (k + 1)))
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return minors


def pos_def(H):
    """Hermitian H (pairs) positive definite?  Via the real symmetric form [[Re,-Im],[Im,Re]]."""
    n = len(H)
    for i in range(n):
        for j in range(n):
            if H[i][j] != cconj(H[j][i]):
                raise ValueError("pos_def: not Hermitian")
    R = [[Fraction(0)] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            a, b = H[i][j]
            R[i][j] = a
            R[n + i][n + j] = a
            R[i][n + j] = -b
            R[n + i][j] = b
    minors = _bareiss_minors(R)
    return len(minors) == 2 * n and all(m > 0 for m in minors)


def _sqrt_up(q: Fraction) -> Fraction:
    if q <= 0:
        return Fraction(0)
    a = math.isqrt(q.numerator * 4**100 // q.denominator) + 1
    s = Fraction(a, 2**100)
    assert s * s >= q
    return s


# ------------------------------------------------------------------ the net, regenerated


def regenerate_net(r, M):
    """Set of Gaussian-integer coefficient tuples of the box-chart net (own loop)."""
    S = 2 * M
    odds = list(range(-S + 1, S, 2))
    cells = []
    for x in odds:
        for y in odds:
            # closest point of the square [x-1,x+1] x [y-1,y+1] to 0 (scaled units)
            px = 0 if x - 1 <= 0 <= x + 1 else min(abs(x - 1), abs(x + 1))
            py = 0 if y - 1 <= 0 <= y + 1 else min(abs(y - 1), abs(y + 1))
            if px * px + py * py <= S * S:
                cells.append((x, y))
    out = set()
    for j in range(r):
        for combo in product(cells, repeat=r - 1):
            v = []
            it = iter(combo)
            for a in range(r):
                v.append((S, 0) if a == j else next(it))
            out.add(tuple(v))
    return out


# ------------------------------------------------------------------ the check


def check(result, cost, rho, full_grid=True):
    """Re-verify a grid_bound result.  Returns a dict of named booleans and exact values."""
    info = result["info"]
    out = {}
    # ---- rho, exactly, from the caller's input
    rq = mat(np.asarray(rho, dtype=complex)) if not isinstance(rho, list) else mat(rho)
    d = len(rq)
    rq = [[(Fraction(1, 2) * (rq[i][j][0] + rq[j][i][0]), Fraction(1, 2) * (rq[i][j][1] - rq[j][i][1])) for j in range(d)] for i in range(d)]
    tr = sum(rq[i][i][0] for i in range(d))
    rq = [[(x[0] / tr, x[1] / tr) for x in row] for row in rq]

    # ---- the support basis: orthogonal columns, rho = P_V rho P_V, rank = r
    B = [[c_(x) for x in row] for row in info["support_basis"]]
    r = len(B[0])
    G = mm(dag(B), B)
    norms = [G[a][a][0] for a in range(r)]
    out["basis_orthogonal"] = all(G[a][b] == Z0 for a in range(r) for b in range(r) if a != b)
    PV = [[_sum(_scale(cmul(B[i][a], cconj(B[j][a])), 1 / norms[a]) for a in range(r)) for j in range(d)] for i in range(d)]
    out["rho_on_support"] = mm(mm(PV, rq), PV) == rq
    out["rank_matches"] = _rank(rq) == r

    # ---- lambda_lo
    lam = info["lambda_min_lower"]
    BrB = mm(mm(dag(B), rq), B)
    out["lambda_lo"] = pos_def([[csub(BrB[i][j], (lam * norms[i], Fraction(0)) if i == j else Z0) for j in range(r)] for i in range(r)])

    # ---- covering radius
    M = info["M"]
    h2 = info["h2_bound"]
    n_ratio = max(norms) / min(norms)
    if M is not None:
        grid = info["grid_coeffs"]
        got = {tuple((int(z.real), int(z.imag)) for z in row) for row in grid}
        out["net_regenerated"] = got == regenerate_net(r, M)
        out["h2_formula"] = h2 == n_ratio * Fraction(r - 1, 2 * M * M)
    out["h_reported_ge_bound"] = Fraction(result["h"]) ** 2 >= h2
    out["h2_lt_lambda"] = h2 < lam

    # ---- the ensemble: weights >= 0, mean exactly rho
    ens = result["ensemble"]
    ws = [Fraction(w) for w in ens["weights_exact"]]
    vs = [[(Fraction(a), Fraction(b)) for a, b in v] for v in ens["rays_exact"]]
    out["weights_nonneg"] = all(w >= 0 for w in ws)
    mean = [[Z0] * d for _ in range(d)]
    for w, v in zip(ws, vs):
        n2 = sum(cabs2(x) for x in v)
        for i in range(d):
            for j in range(d):
                p = cmul(v[i], cconj(v[j]))
                mean[i][j] = cadd(mean[i][j], (w * p[0] / n2, w * p[1] / n2))
    out["mean_exact"] = mean == rq
    out["weights_sum_one"] = sum(ws) == 1

    # ---- the cost
    pol = isinstance(cost, tuple) and len(cost) == 2 and isinstance(cost[0], (int, np.integer))
    if pol:
        k = int(cost[0])
        Kq = mat(np.asarray(cost[1], dtype=complex))
        n = len(Kq)
        Kq = [[(Fraction(1, 2) * (Kq[i][j][0] + Kq[j][i][0]), Fraction(1, 2) * (Kq[i][j][1] - Kq[j][i][1])) for j in range(n)] for i in range(n)]

        def f_exact(v):
            t = v
            for _ in range(k - 1):
                t = [cmul(a, b) for a in t for b in v]
            Kt = [_sum(cmul(Kq[i][j], t[j]) for j in range(n) if Kq[i][j] != Z0) for i in range(n)]
            num = _sum(cmul(cconj(t[i]), Kt[i]) for i in range(n))[0]
            n2 = sum(cabs2(x) for x in v)
            return num / n2**k

        upper_exact = sum(w * f_exact(v) for w, v in zip(ws, vs))
        out["upper_value_exact"] = upper_exact
        out["upper_ok"] = upper_exact <= Fraction(result["upper"])
    else:
        enc = cost.get("enclose") if isinstance(cost, dict) else None
        if enc is None:
            out["upper_ok"] = None  # numerical only
        else:
            upper_hi = sum(w * Fraction(enc(v)[1]) for w, v in zip(ws, vs))
            out["upper_ok"] = upper_hi <= Fraction(result["upper"])

    # ---- the witness and its spread
    Wc = [[c_(x) for x in row] for row in info["witness_coef"]]
    nu_w, mu_w = info["spread_W"]
    out["spread_W"] = pos_def([[csub((mu_w * G[i][j][0], mu_w * G[i][j][1]), Wc[i][j]) for j in range(r)] for i in range(r)]) and pos_def(
        [[csub(Wc[i][j], (nu_w * G[i][j][0], nu_w * G[i][j][1])) for j in range(r)] for i in range(r)]
    )
    b_W = mu_w - nu_w
    # ambient witness W = B G^-1 W' G^-1 B^dag
    Ginv = [[(1 / norms[i], Fraction(0)) if i == j else Z0 for j in range(r)] for i in range(r)]
    Wamb = mm(mm(mm(mm(B, Ginv), Wc), Ginv), dag(B))
    trW = _sum(cmul(Wamb[i][j], rq[j][i]) for i in range(d) for j in range(d))[0]

    # ---- osc and modulus
    if pol:
        nu_f, mu_f, cs = info["spread_f"]
        Bk = B
        for _ in range(k - 1):
            Bk = kr(Bk, B)
        Kc = mm(mm(dag(Bk), Kq), Bk)
        Gk = G
        for _ in range(k - 1):
            Gk = kr(Gk, G)
        Pi = _sym(r, k)
        A = mm(mm(Pi, Kc), Pi)
        PG = mm(Pi, Gk)
        A = [[csub(A[i][j], (cs * PG[i][j][0], cs * PG[i][j][1])) for j in range(len(A))] for i in range(len(A))]
        nn = len(A)
        out["spread_f"] = pos_def([[csub((mu_f * Gk[i][j][0], mu_f * Gk[i][j][1]), A[i][j]) for j in range(nn)] for i in range(nn)]) and pos_def(
            [[csub(A[i][j], (nu_f * Gk[i][j][0], nu_f * Gk[i][j][1])) for j in range(nn)] for i in range(nn)]
        ) and nu_f <= 0 <= mu_f
        osc = mu_f - nu_f
        mf = osc * _sqrt_up(1 - (1 - h2) ** k)
    else:
        osc = Fraction(cost["osc"])
        mf = info["m_f_h"]  # supplied by the caller's modulus
    h_up = _sqrt_up(h2)

    # ---- the grid minimum, exactly
    if full_grid:
        grid = info["grid_coeffs"]
        gmin = None
        fmax = None
        enc = None if pol else cost.get("enclose")
        for row in grid:
            cv = [c_(z) for z in row]
            v = [_sum(cmul(B[i][a], cv[a]) for a in range(r)) for i in range(d)]
            n2 = sum(cabs2(x) for x in v)
            yw = _sum(cmul(cconj(v[i]), _sum(cmul(Wamb[i][j], v[j]) for j in range(d))) for i in range(d))[0] / n2
            if pol:
                fv = fhi = f_exact(v)
            elif enc is not None:
                e = enc(v)
                fv, fhi = Fraction(e[0]), Fraction(e[1])
            else:
                out["D"] = None
                break
            g = fv - yw
            gmin = g if gmin is None or g < gmin else gmin
            fmax = fhi if fmax is None or fhi > fmax else fmax
        if gmin is not None:
            D = trW + gmin
            out["D_exact"] = D
            out["D_ge_reported"] = D >= info["D_lower"]
            LW = D - mf - h_up * b_W
            LA8 = D - mf - h_up * osc / (lam - h2)
            LA8s = D - mf - h_up * max(fmax - D, Fraction(0)) / (lam - h2)
            cands = [LW, LA8, LA8s]
            if pol:
                # second order: kappa_f <= osc (sqrt(3k^2-2k) + k); arcsin(h)^2 <= h^2/(1-h^2)
                kap = osc * (_sqrt_up(Fraction(3 * k * k - 2 * k)) + k)
                LC2 = D - (kap + 2 * b_W) / 2 * (h2 / (1 - h2))
                cands.append(LC2)
                out["L_C2"] = LC2
            out["L_W"] = LW
            out["L_A8"] = LA8
            out["L_A8_star"] = LA8s
            out["lower_ok"] = Fraction(result["lower"]) <= max(cands)
    out["all_ok"] = all(v is True for kk, v in out.items() if isinstance(v, bool))
    return out


def _sym(r, k):
    n = r**k
    perms = list(permutations(range(k)))
    P = [[Z0] * n for _ in range(n)]
    for idx in product(range(r), repeat=k):
        a = 0
        for x in idx:
            a = a * r + x
        for p in perms:
            b = 0
            for i in p:
                b = b * r + idx[i]
            P[a][b] = cadd(P[a][b], (Fraction(1, len(perms)), Fraction(0)))
    return P


def _rank(Aq):
    """Exact rank via elimination on the real form (rank of the real form = 2 * complex rank)."""
    n = len(Aq)
    R = [[Fraction(0)] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            a, b = Aq[i][j]
            R[i][j] = a
            R[n + i][n + j] = a
            R[i][n + j] = -b
            R[n + i][j] = b
    rank = 0
    rows = [row[:] for row in R]
    m = len(rows[0])
    for col in range(m):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][col] != 0:
                f = rows[i][col] / rows[rank][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank // 2
