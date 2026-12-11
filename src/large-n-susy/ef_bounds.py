"""One copy, lead L2: two-sided numerical bounds on E_F of the flat state P_V/D on a Haar support,
from the dual pair (an ensemble above, a feasible H below), compared with the minimum m_1(V).

Column generation: the ensemble LP  min sum_j p_j s(f_j)  s.t.  sum_j p_j f_j f_j^dag = 1/D, p >= 0
over sampled unit vectors f_j of C^D (s = Alice entropy of W f_j) gives an upper bound (an actual
ensemble).  Its dual variables form a Hermitian H; then H - v*1 with
v = -min_f [s(f) - <f|H|f>] (local search, many starts) is feasible, giving the lower bound
tr H - v.  The lower bound is numerical: it assumes the local search found the global minimum.
From the repository root:
    bin/light -- .venv/bin/python -B src/large-n-susy/ef_bounds.py
Writes runs/large-n-susy/ef_bounds.json.
"""
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

SEEDS = [41, 42]


def columns(F, D):
    """Constraint matrix rows: Re F_aa, Re F_ab (a<b), Im F_ab (a<b) for each column F = f f^dag."""
    iu = np.triu_indices(D, 1)
    cols = []
    for f in F:
        M = np.outer(f, f.conj())
        cols.append(np.concatenate([np.diag(M).real, M[iu].real, M[iu].imag]))
    return np.array(cols).T


def H_from_duals(y, D):
    iu = np.triu_indices(D, 1)
    n = len(iu[0])
    H = np.diag(y[:D]).astype(complex)
    H[iu] = (y[D:D + n] + 1j * y[D + n:]) / 2
    H[(iu[1], iu[0])] = np.conj(H[iu])
    return H


def bounds(W, k, rng, rounds=60, oracle_starts=16, add=12):
    D = W.shape[1]
    amap = core.OneCopy(W, k)
    m1, f1, _ = core.min_entropy(amap, rng, starts=30)
    F = [x / np.linalg.norm(x) for x in
         (rng.standard_normal((40 * D, D)) + 1j * rng.standard_normal((40 * D, D)))]
    F.append(f1)
    s = [core.entropy_and_grad(f, amap)[0] for f in F]
    b = np.concatenate([np.full(D, 1.0 / D), np.zeros(D * D - D)])
    history = []
    best_lb = -np.inf
    for r in range(rounds):
        A = columns(F, D)
        lp = linprog(np.array(s), A_eq=A, b_eq=b, bounds=(0, None), method='highs')
        if lp.status != 0:
            raise RuntimeError(lp.message)
        ub = float(lp.fun)
        H = H_from_duals(lp.eqlin.marginals, D)
        trH = float(np.trace(H).real) / D

        def extra(f):
            n = float(np.vdot(f, f).real)
            q = float(np.vdot(f, H @ f).real) / n
            return -q, -(2.0 / n) * (H @ f - q * f)

        # oracle: local search from random starts and from the cheapest current columns
        vals = []
        cand = []
        for _ in range(oracle_starts):
            v, f, _ = core.min_entropy(amap, rng, starts=1, extra=extra)
            vals.append(v)
            cand.append((v, f))
        cand.sort(key=lambda x: x[0])
        v = cand[0][0]
        lb = trH + min(0.0, v)
        best_lb = max(best_lb, lb)
        resid = float(np.abs(A @ lp.x - b).max())
        history.append(dict(round=r, upper=ub, lower=lb, trH=trH, violation=v, columns=len(F),
                            mean_residual=resid))
        if v >= -1e-7:
            break
        for v_, f in cand[:add]:
            if v_ < 0:
                F.append(f)
                s.append(core.entropy_and_grad(f, amap)[0])
    support = int((lp.x > 1e-9).sum())
    best_lb = max(best_lb, m1)          # H = m_1 * 1 is always feasible
    return dict(D=D, m1=m1, upper=ub, lower=best_lb, rounds=len(history), atoms=support,
                history=history)


def main():
    t0 = time.time()
    head = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()
    plan = [(2, 0.5, [2, 3, 4, 5, 6]), (2, 0.25, [8, 12]), (3, 1 / 3, [3, 4, 5])]
    rows = []
    for k, t, ms in plan:
        for m in ms:
            for sd in SEEDS:
                D = int(round(t * k * m))
                rng = np.random.default_rng(1000 * m + sd + 17 * k)
                W = core.haar_isometry(k, m, D, rng)
                r = bounds(W, k, rng)
                r.update(k=k, t=t, m=m, seed=sd, limit_m1=core.bcn_min_entropy(k, t))
                rows.append(r)
                print(k, t, m, D, 'm1 %.4f  lower %.4f  upper %.4f  rounds %d' %
                      (r['m1'], r['lower'], r['upper'], r['rounds']), flush=True)
    data = dict(question=__doc__.strip().splitlines()[0],
                command='bin/light -- .venv/bin/python -B src/large-n-susy/ef_bounds.py',
                commit=head, seeds=SEEDS, rows=rows, seconds=time.time() - t0)
    out = ROOT / 'runs/large-n-susy/ef_bounds.json'
    out.write_text(json.dumps(data, indent=1))
    print('wrote', out, 'in', round(data['seconds']), 's')


if __name__ == '__main__':
    main()
