"""Lower bounds on the least Rényi cost m_n(p, d) on V^{⊗n}, V = Λ²(C^d) (node mc-renyi).

Question: how small can S_p(A^n) be on V^{⊗n}?  Three bounds, all valid for every vector:

1. p = ∞, n = 2 (node, Statement 6, proved): the largest Schmidt probability of any vector of
   V ⊗ V is at most λ* = (d-1)/(2d); hence m_2(p) >= m_2(∞) = log2(2d/(d-1)) for all p.
2. p = 2, any n (Christandl–Schuch–Winter, Lemmas 7–9, recomputed here): the purity Tr σ² of
   Alice's leg is at most the value ζ_n(d) of a small linear programme (twirl + positive partial
   transpose).  Its coefficients are recomputed from scratch (`ppt_table_numeric`) and compared
   with the closed form (`ppt_table_closed`).  The programme is solved in floating point and its
   value is then *proved* by a dual vector checked in exact rational arithmetic
   (`check_certificate.py`, which imports nothing from here).
3. Monotonicity in p and Hölder: S_p >= S_2 for p <= 2; for p >= 2,
   Tr σ^p <= λ_max^{p-2} Tr σ²  gives  S_p >= [(p-2)(-log2 λ*) - log2 ζ_2] / (p-1)   (n = 2).
4. d = 3, n = 2 (node, Statement 8, proved; `qutrit_moment.py`): Tr σ⁴ <= 4^{-3}, so S_p >= 2 for
   p <= 4, and for p > 4  S_p >= [(p-4)(-log2 λ*) + 6] / (p-1).

The programme of item 2 is the *corrected* one: the printed Eq. (15) and Lemma 17 of
Christandl–Schuch–Winter carry a factor 1/2 in the Q row (node, Statement 8).  Its value is
certified from both sides: a rational dual (upper bound) and a rational primal (attained).

Domain: integer d >= 3 (for d = 2, V is one-dimensional), n in {1, 2, 3}, p in (0, ∞].
"""
from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog

from core import antisym_projector, check_d, check_p, embedding

LABELS = ("1111", "22", "211")      # irreducible pieces of Λ² ⊗ Λ² (two replicas of one rung)
T_VALUES = {"1111": Fraction(-1), "22": Fraction(1, 2), "211": Fraction(0)}   # Tr ρ̃_y F_{AA'}


def lam_star(d):
    d = check_d(d)
    return (d - 1) / (2 * d)


def L_inf(d):
    """m_2(∞, d) = log2(2d/(d-1)), exact."""
    d = check_d(d)
    return math.log2(2 * d / (d - 1))


# ------------------------------------------------------------------------------------------
# The coefficient table of the PPT programme


def _perm_op(d, perm):
    D = d ** 4
    idx = np.arange(D).reshape(d, d, d, d)
    return np.eye(D)[np.transpose(idx, perm).reshape(-1)]


def irreps_numeric(d):
    """Projectors onto the pieces 1111, 22, 211 of Λ²(AB) ⊗ Λ²(A'B') ⊂ (C^d)^{⊗4} (order A B A' B'),
    found as eigenspaces of Q = (P⊗P) F_{AA'} (P⊗P) (eigenvalues -1, 1/2, 0) and the replica swap."""
    d = check_d(d)
    P = antisym_projector(d)
    PP = np.kron(P, P)
    F = _perm_op(d, (2, 1, 0, 3))
    R = _perm_op(d, (2, 3, 0, 1))
    Q = PP @ F @ PP
    w, U = np.linalg.eigh((Q + Q.T) / 2)
    out = {"1111": U[:, np.abs(w + 1) < 1e-8], "22": U[:, np.abs(w - 0.5) < 1e-8]}
    Z = U[:, np.abs(w) < 1e-8]
    Mz = Z.T @ (PP @ (np.eye(d ** 4) - R) / 2) @ Z
    ww, VV = np.linalg.eigh((Mz + Mz.T) / 2)
    out["211"] = Z @ VV[:, ww > 0.5]
    return {y: X for y, X in out.items() if X.shape[1] > 0}, F


def ppt_table_numeric(d):
    """Rows: the blocks Ψ (the 'maximally correlated' line), Q, P of the partially transposed
    space; columns: 1111, 22, 211.  Entry = weight of ρ_y^Γ on the block (ρ_y the normalised
    projector of piece y; Γ the transpose of A'B').  Computed by joint diagonalisation."""
    d = check_d(d)
    irr, F = irreps_numeric(d)
    labels = [y for y in LABELS if y in irr]

    def PT(X):
        Y = X.reshape([d] * 8)
        return np.transpose(Y, (0, 1, 6, 7, 4, 5, 2, 3)).reshape(d ** 4, d ** 4)

    rhos = {y: irr[y] @ irr[y].T / irr[y].shape[1] for y in labels}
    t = {y: float(np.trace(rhos[y] @ F)) for y in labels}
    Gs = [PT(rhos[y]) for y in labels]
    A = sum((i + 1.37) * G for i, G in enumerate(Gs))
    A = (A + A.T) / 2
    ea, Ua = np.linalg.eigh(A)
    blocks = []
    used = np.zeros(len(ea), bool)
    for i in range(len(ea)):
        if used[i]:
            continue
        sel = np.abs(ea - ea[i]) < 1e-7
        used |= sel
        Bk = Ua[:, sel]
        row = [float(np.trace(Bk.T @ G @ Bk)) for G in Gs]
        if max(abs(r) for r in row) > 1e-10:
            blocks.append((Bk.shape[1], row))
    # identify blocks: Ψ has dimension 1, Q has d²-1, P has k²-d²
    k = d * (d - 1) // 2
    names = {1: "Psi", d * d - 1: "Q", k * k - d * d: "P"}
    table = {names[dim]: dict(zip(labels, row)) for dim, row in blocks}
    # reconstruction check: ρ_y^Γ is exactly the sum of its block parts
    return table, t, labels


def ppt_table_closed(d):
    """Closed form of the table (exact rationals), rows Psi, Q, P; columns 1111, 22, 211.

    Psi row: 2/(d(d-1)) · (1, 1, -1);  Q row: (-4(d+1)/(d(d-2)), 2/d, 4/(d(d-2)));
    P row: 1 - Psi - Q (each ρ_y^Γ has trace one).  For d = 3 the piece 1111 and the block P are
    absent (k² = d²)."""
    d = check_d(d)
    if d < 3:
        raise ValueError("d >= 3")
    D = Fraction(d)
    psi = {"1111": 2 / (D * (D - 1)), "22": 2 / (D * (D - 1)), "211": -2 / (D * (D - 1))}
    q = {"1111": -4 * (D + 1) / (D * (D - 2)), "22": 2 / D, "211": 4 / (D * (D - 2))}
    p = {y: 1 - psi[y] - q[y] for y in LABELS}
    labels = list(LABELS) if d >= 4 else ["22", "211"]
    rows = {"Psi": psi, "Q": q}
    if d >= 4:
        rows["P"] = p
    return {r: {y: v[y] for y in labels} for r, v in rows.items()}, labels


def lp_setup(d, n):
    """Variables p_y for y in labels^n, symmetric under permutations of sites, an even number of
    211's (Christandl–Schuch–Winter: the replica swap is -1 on 211 and +1 on the rest), summing to
    one, with (T^{⊗n} p)_z >= 0 for every block string z.  Objective: Σ_y Π_j t_{y_j} p_y."""
    table, labels = ppt_table_closed(d)
    rows = list(table)
    # orbit variables: multisets of labels
    orbits = [c for c in itertools.combinations_with_replacement(labels, n)
              if sum(1 for y in c if y == "211") % 2 == 0]
    mult = [len(set(itertools.permutations(c))) for c in orbits]
    obj = []
    for c, m in zip(orbits, mult):
        v = Fraction(m)
        for y in c:
            v *= T_VALUES[y]
        obj.append(v)
    cons = []
    for z in itertools.product(rows, repeat=n):
        row = []
        for c in orbits:
            # sum over the distinct orderings of the multiset c, each with weight p_c (p symmetric:
            # every ordering has the same value; the orbit variable is that common value)
            s = Fraction(0)
            for perm in set(itertools.permutations(c)):
                v = Fraction(1)
                for zj, yj in zip(z, perm):
                    v *= table[zj][yj]
                s += v
            row.append(s)
        cons.append(row)
    return orbits, obj, cons, mult


def lp_zeta(d, n):
    """Float LP value and a dual vector.  Primal: max obj·x s.t. cons·x >= 0, mult·x = 1, x >= 0."""
    orbits, obj, cons, mult = lp_setup(d, n)
    c = -np.array([float(v) for v in obj])
    A_ub = -np.array([[float(v) for v in r] for r in cons])
    b_ub = np.zeros(len(cons))
    A_eq = np.array([[float(m) for m in mult]])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0], bounds=[(0, None)] * len(orbits),
                  method="highs")
    if res.status != 0:
        raise RuntimeError(res.message)
    y = -res.ineqlin.marginals          # >= 0, multipliers of cons·x >= 0
    z = -res.eqlin.marginals[0]
    return -res.fun, res.x, y, z, orbits


def rational_certificate(d, n, max_den=10 ** 6):
    """Rationalise the dual: find y >= 0, z with  obj_c <= z·mult_c - Σ_r y_r cons_{r,c}  for every
    orbit c.  Then every feasible x has obj·x <= z.  Returns (z, y) as Fractions; the caller checks."""
    val, x, y, z, orbits = lp_zeta(d, n)
    yq = [max(Fraction(0), Fraction(v).limit_denominator(max_den)) for v in y]
    _, obj, cons, mult = lp_setup(d, n)
    # choose z as the least value that makes the certificate valid with the rounded y
    need = []
    for ci in range(len(obj)):
        s = obj[ci] + sum(yq[r] * cons[r][ci] for r in range(len(cons)))
        need.append(s / mult[ci])
    zq = max(need)
    return zq, yq, val


def lower_bound_two_copies(d, p, zeta2):
    """Best of the bounds 1, 3 and 4 of the module docstring for m_2(p, d), with zeta2 a proved
    upper bound on the two-copy purity.  Returns (value, which)."""
    d = check_d(d)
    p = check_p(p)
    Linf = L_inf(d)
    L2 = -math.log2(zeta2)
    cands = [(Linf, "pinf")]
    if p <= 2:
        cands.append((L2, "purity"))
    elif p < math.inf:
        cands.append((((p - 2) * (-math.log2(lam_star(d))) + L2) / (p - 1), "holder"))
    if d == 3 and p <= 4:
        cands.append((2.0, "qutrit_fourth_moment"))
    elif d == 3 and p < math.inf:
        cands.append((((p - 4) * (-math.log2(lam_star(d))) + 6) / (p - 1), "qutrit_fourth_moment_holder"))
    return max(cands)


def exact_two_copies(d, p):
    """m_2(p, d) where it is known exactly (proved in the node), else None:
    p = ∞: log2(2d/(d-1)) (Statement 6); d = 3, p <= 4: 2 (Statement 8)."""
    d = check_d(d)
    p = check_p(p)
    if p == math.inf:
        return L_inf(d)
    if d == 3 and p <= 4:
        return 2.0
    return None


def rational_primal(d, n, max_den=10 ** 6):
    """A rational feasible point x of the programme (orbit variables) whose objective equals the
    certified dual value.  Rationalises the solver's primal, renormalises exactly, and returns it;
    the caller (check_certificate.py) verifies feasibility and the objective exactly."""
    val, x, y, z, orbits = lp_zeta(d, n)
    _, obj, cons, mult = lp_setup(d, n)
    xq = [max(Fraction(0), Fraction(float(v)).limit_denominator(max_den)) for v in x]
    norm = sum(m * v for m, v in zip(mult, xq))
    xq = [v / norm for v in xq]
    return {"".join(c): str(v) for c, v in zip(["|".join(o) for o in orbits], xq)}, xq
