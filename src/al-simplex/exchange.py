"""Cheapest finite preparation and certified threshold pricing.
Command: bin/light -- .venv/bin/pytest -p no:cacheprovider test/al-simplex
"""
from itertools import chain, combinations

import numpy as np
import sympy as sp
from scipy.optimize import linprog


def master(columns, costs, target):
    """The LP basis is a hint. Every returned equality and inequality is exact."""
    a = sp.Matrix.hstack(*(sp.Matrix(v) for v in columns))
    b, c = sp.Matrix(target), sp.Matrix(costs)
    # Redundant equations are common in the first few masters.
    rows = a.T.rref()[1]
    if a.row_join(b).rank() != len(rows):
        return None
    s, t = a[list(rows), :], b[list(rows), :]
    d = len(rows)
    hints = []
    nearby = ()
    try:
        fit = linprog(np.array(c, float).ravel(), A_eq=np.array(s, float),
                      b_eq=np.array(t, float).ravel(), bounds=(0, None), method="highs-ds",
                      options={"dual_feasibility_tolerance":1e-10,"primal_feasibility_tolerance":1e-10})
        if fit.success:
            tight = list(np.argsort(fit.lower.marginals))
            order = list(dict.fromkeys([*np.flatnonzero(fit.x > 0), *tight]))
            basis = []
            for j in order:
                if s[:, basis + [j]].rank() > len(basis):
                    basis.append(j)
                if len(basis) == d:
                    break
            hints.append(basis)
            # At a degenerate optimum more than d columns can be tight. Try
            # other completions of the positive support before an exhaustive scan.
            active = list(np.flatnonzero(fit.x > 1e-10))
            if len(active)<=d:
                eligible = [j for j in tight if j not in active][:2*d]
                nearby = (active+list(rest) for rest in combinations(eligible,d-len(active)))
    except (ValueError, OverflowError):
        pass
    for basis in chain(hints, nearby, combinations(range(a.cols), d)):
        block = s[:, list(basis)]
        if block.det() == 0:
            continue
        p = block.inv() * t
        if min(p) < 0:
            continue
        y = block.T.inv() * c[list(basis), :]
        if min(c - s.T * y) < 0:
            continue
        witness = [sp.S.Zero] * a.rows
        for row, value in zip(rows, y):
            witness[row] = value
        return [(int(j), w) for j, w in zip(basis, p) if w], witness
    return None


def solve(model, tolerance):
    """Model supplies rational columns, enclosures, a stabilising seed and a global pricer."""
    eps = sp.Rational(tolerance)
    if eps <= 0:
        raise ValueError("positive tolerance required")
    direct = model.shortcut(eps)
    if direct is not None:
        return direct
    rays = list(dict.fromkeys(model.seed()))
    costs = [model.bounds(ray, eps / 16)[1] for ray in rays]
    columns = [model.column(ray) for ray in rays]
    while True:
        fit = master(columns, costs, model.target)
        if fit is None:
            raise ValueError("initial dictionary cannot prepare the target")
        atoms, y = fit
        upper = sum(costs[j] * p for j, p in atoms)
        floor = getattr(model, "floor_record", None)
        if floor is not None and upper-sp.Rational(floor["L"])<=eps:
            return dict(**floor,U=str(upper),
                        ensemble=[(str(p), model.encode(rays[j])) for j, p in atoms],
                        additions=len(rays)-len(set(model.initial)))
        ray, price_lo, proof = model.price(y, eps)
        if ray is None:
            lower = upper + price_lo
            if not 0 <= upper - lower <= eps:
                raise ArithmeticError("invalid price interval")
            return dict(method="exchange", L=str(lower), U=str(upper), witness=list(map(str, y)),
                        ensemble=[(str(p), model.encode(rays[j])) for j, p in atoms],
                        additions=len(rays) - len(set(model.initial)), proof=proof)
        if ray in rays:
            raise ArithmeticError("pricing returned an archived ray")
        rays.append(ray)
        costs.append(model.bounds(ray, eps / 16)[1])
        columns.append(model.column(ray))
