"""Independent exact checker for the purity bounds of node mc-renyi.  Imports nothing from the
solver modules (core, bounds, search).

Question: is ζ_n(d) (stored in runs/mc-renyi/ppt_lp.json with a dual vector) a valid upper bound
on the value of the Christandl–Schuch–Winter linear programme?  This file
  (1) re-types the closed-form coefficient table (rows Ψ, Q, P; columns 1111, 22, 211),
  (2) rebuilds the constraints of the programme for n sites from scratch,
  (3) checks, in exact rational arithmetic, the dual inequalities
        obj_c + Σ_r y_r cons_{r,c} <= ζ · mult_c   for every variable c,  with y >= 0,
      which prove  obj·x <= ζ  for every feasible x.
  (4) checks, also exactly, the stored primal point: x >= 0, Σ_c mult_c x_c = 1, every
      constraint cons_r·x >= 0, and obj·x = ζ.  With (3) this proves that ζ is the exact optimum
      of the (corrected) programme.
  (5) `exact_table(d)` recomputes the table itself from permutation operators in exact integer
      arithmetic (numpy int64 with tracked denominators), for small d, and compares.

Command (from the repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/check_certificate.py runs/mc-renyi/ppt_lp.json
"""
from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction

import numpy as np

COLS = ("1111", "22", "211")
TV = {"1111": Fraction(-1), "22": Fraction(1, 2), "211": Fraction(0)}


def table(d):
    D = Fraction(d)
    rows = {
        "Psi": {"1111": 2 / (D * (D - 1)), "22": 2 / (D * (D - 1)), "211": -2 / (D * (D - 1))},
        "Q": {"1111": -4 * (D + 1) / (D * (D - 2)), "22": 2 / D, "211": 4 / (D * (D - 2))},
    }
    if d >= 4:
        rows["P"] = {y: 1 - rows["Psi"][y] - rows["Q"][y] for y in COLS}
        cols = list(COLS)
    else:
        cols = ["22", "211"]
    return rows, cols


def programme(d, n):
    rows, cols = table(d)
    var = [c for c in itertools.combinations_with_replacement(cols, n)
           if sum(y == "211" for y in c) % 2 == 0]
    mult, obj = [], []
    for c in var:
        orderings = set(itertools.permutations(c))
        mult.append(len(orderings))
        v = Fraction(len(orderings))
        for y in c:
            v *= TV[y]
        obj.append(v)
    cons = []
    for z in itertools.product(list(rows), repeat=n):
        cons.append([sum((np_prod(rows[zj][yj] for zj, yj in zip(z, o))
                          for o in set(itertools.permutations(c))), Fraction(0)) for c in var])
    return var, mult, obj, cons


def np_prod(it):
    v = Fraction(1)
    for x in it:
        v *= x
    return v


def check(d, n, zeta, y):
    var, mult, obj, cons = programme(d, n)
    if len(y) != len(cons):
        return False, "wrong length of the dual vector"
    if any(v < 0 for v in y):
        return False, "negative multiplier"
    for ci in range(len(var)):
        lhs = obj[ci] + sum(y[r] * cons[r][ci] for r in range(len(cons)))
        if lhs > zeta * mult[ci]:
            return False, f"dual inequality fails at {var[ci]}"
    return True, "ok"


def check_primal(d, n, zeta, primal):
    """primal: dict 'y1,y2,...' -> value (Fraction) of the orbit variable; omitted ones are 0."""
    var, mult, obj, cons = programme(d, n)
    x = []
    keys = set(primal)
    for c in var:
        key = ",".join(c)
        x.append(primal.get(key, Fraction(0)))
        keys.discard(key)
    if keys:
        return False, f"unknown primal variables {sorted(keys)}"
    if any(v < 0 for v in x):
        return False, "negative primal entry"
    if sum(m * v for m, v in zip(mult, x)) != 1:
        return False, "primal not normalised"
    for r, row in enumerate(cons):
        if sum(a * v for a, v in zip(row, x)) < 0:
            return False, f"primal violates constraint {r}"
    if sum(o * v for o, v in zip(obj, x)) != zeta:
        return False, "primal objective differs from zeta"
    return True, "ok"


# ------------------------------------------------------------------------------------------
# Exact recomputation of the table from permutation operators (integer arithmetic)


def _perm(d, perm):
    """Integer matrix of the permutation of the four tensor factors (order A B A' B')."""
    D = d ** 4
    idx = np.arange(D).reshape(d, d, d, d)
    M = np.zeros((D, D), dtype=np.int64)
    M[np.arange(D), np.transpose(idx, perm).reshape(-1)] = 1
    return M


def exact_table(d):
    """Returns the table as Fractions, computed with integer matrices.  Every operator is written
    as (integer matrix, integer denominator)."""
    D = d ** 4
    I = np.eye(D, dtype=np.int64)
    FAB = _perm(d, (1, 0, 2, 3))
    FApBp = _perm(d, (0, 1, 3, 2))
    PP = (I - FAB) @ (I - FApBp)                      # = 4 (P ⊗ P)
    R = _perm(d, (2, 3, 0, 1))                         # replica swap
    # antisymmetriser on all four factors, times 24
    A4 = np.zeros((D, D), dtype=np.int64)
    for perm in itertools.permutations(range(4)):
        sign = 1
        p = list(perm)
        for i in range(4):
            for j in range(i + 1, 4):
                if p[i] > p[j]:
                    sign = -sign
        A4 += sign * _perm(d, perm)
    # pieces (as integer matrix / denominator): 1111 = A4/24, 211 = PP (I - R)/8, 22 = PP/4 - 1111 - 211
    P1111 = (A4, 24)
    P211 = (PP @ (I - R), 8)
    P22 = (6 * PP - A4 - 3 * (PP @ (I - R)), 24)
    pieces = {"1111": P1111, "22": P22, "211": P211} if d >= 4 else {"22": P22, "211": P211}
    for y, (M, den) in pieces.items():
        if not np.array_equal(M @ M, den * M):
            raise AssertionError(f"piece {y} is not a projector at d = {d}")

    def PT(M):
        return np.transpose(M.reshape([d] * 8), (0, 1, 6, 7, 4, 5, 2, 3)).reshape(D, D)

    # block projectors of the transposed side: Ψ = |ψ><ψ|, ψ = (1/√k) Σ_{a<b} e_ab ⊗ e_ab, so
    # k·Ψ = (1/4) Σ_{a<b} |ab - ba>|ab - ba> <...|; and Ψ + Q = (P⊗P)(1 ⊗ Φ_{BB'})(P⊗P)·2d/(d-2)?
    # We avoid the second formula: Q is identified as the part of the range of
    # (P⊗P)(1_{AA'} ⊗ dΦ_{BB'})(P⊗P) orthogonal to Ψ, and checked to be a projector of rank d²-1.
    k = d * (d - 1) // 2
    v = np.zeros(D, dtype=np.int64)
    for a in range(d):
        for b in range(a + 1, d):
            e = np.zeros((d, d), dtype=np.int64)
            e[a, b], e[b, a] = 1, -1
            v += np.multiply.outer(e, e).reshape(-1)
    Psi = (np.outer(v, v), 4 * k)                          # |v><v| / (4k)
    # dΦ_{BB'} on (B, B') = Σ_{b,c} |bb><cc|; as an operator on A B A' B':
    phi = np.zeros((d,) * 8, dtype=np.int64)
    for a in range(d):
        for ap in range(d):
            for b in range(d):
                for c in range(d):
                    phi[a, b, ap, b, a, c, ap, c] = 1
    Phi = phi.reshape(D, D)
    X = PP @ Phi @ PP                                       # 16 (P⊗P)(1⊗dΦ)(P⊗P)
    # Q = c·X - Ψ for the scalar c making it idempotent; find c from traces: Tr(Ψ X) known exactly
    # Use rational arithmetic on the needed traces only.
    trX = Fraction(int(np.trace(X)), 16)
    # X/16 restricted has eigenvalue λ_Ψ on Ψ and λ_Q on Q; get them from Tr and Tr of square
    trX2 = Fraction(int(np.trace(X @ X)), 256)
    psiX = Fraction(int(v @ X @ v), 16 * 4 * k)            # <ψ| X/16 |ψ>
    # Tr X/16 = λ_Ψ + λ_Q (d²-1);  Tr (X/16)^2 = λ_Ψ² + λ_Q² (d²-1)
    lamPsi = psiX
    lamQ = (trX - lamPsi) / (d * d - 1)
    if trX2 != lamPsi ** 2 + lamQ ** 2 * (d * d - 1):
        raise AssertionError("X/16 is not of the form λ_Ψ Ψ + λ_Q Q")
    out = {"Psi": {}, "Q": {}}
    if d >= 4:
        out["P"] = {}
    for y, (M, den) in pieces.items():
        dim = Fraction(int(np.trace(M)), den)
        G = PT(M)                                           # ρ_y^Γ = G / (den·dim)
        wPsi = Fraction(int(v @ G @ v), 4 * k) / (den * dim)
        wX = Fraction(int(np.trace(G @ X)), 16) / (den * dim)     # = λ_Ψ wΨ + λ_Q wQ
        wQ = (wX - lamPsi * wPsi) / lamQ
        out["Psi"][y], out["Q"][y] = wPsi, wQ
        if d >= 4:
            out["P"][y] = 1 - wPsi - wQ
    return out


def main(path):
    data = json.load(open(path))
    ok_all = True
    for rec in data["certificates"]:
        d, n = rec["d"], rec["n"]
        zeta = Fraction(rec["zeta"])
        y = [Fraction(s) for s in rec["dual"]]
        ok, msg = check(d, n, zeta, y)
        ok_all &= ok
        if "primal" in rec:
            okp, msgp = check_primal(d, n, zeta, {k: Fraction(v) for k, v in rec["primal"].items()})
        else:
            okp, msgp = False, "no primal stored"
        ok_all &= okp
        print(f"d={d} n={n} zeta={zeta}: dual {msg}, primal {msgp}")
    for d in data.get("exact_table_d", []):
        ex = exact_table(d)
        cl, cols = table(d)
        same = all(ex[r][c] == cl[r][c] for r in cl for c in cols)
        ok_all &= same
        print(f"d={d}: exact table {'equals' if same else 'DIFFERS FROM'} the closed form")
    print("ALL OK" if ok_all else "FAILURES")
    return ok_all


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1]) else 1)
