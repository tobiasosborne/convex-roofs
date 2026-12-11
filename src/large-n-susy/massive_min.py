"""Two copies, lead L4: is the least entanglement entropy on the massive sector of V (x) conj(V)
(the vectors orthogonal to Z = span{W^dag (c (x) 1) W : c in M_k}) at least twice the one-copy
minimum m_1(V), up to o(1)?  And on V (x) V (no invariant vector), and on the free proxy
V1 (x) conj(V2) with independent supports?  How do the differences scale with the size?

Local search (L-BFGS) from random starts and from products of one-copy local minima.
From the repository root:
    bin/light -- .venv/bin/python -B src/large-n-susy/massive_min.py
Writes runs/large-n-susy/massive_min.json.
"""
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

SEEDS = [31, 32, 33]
RANDOM_STARTS = 30
ONE_COPY_STARTS = 40


def search(amap, starts, proj=None):
    shape = amap.shape
    nre = int(np.prod(shape))

    def fun(x):
        f = (x[:nre] + 1j * x[nre:]).reshape(shape)
        S, G = core.entropy_and_grad(f, amap, proj)
        G = G.reshape(-1)
        return S, np.concatenate([G.real, G.imag])

    vals, best, bestf = [], np.inf, None
    for f0 in starts:
        v = f0.reshape(-1)
        r = minimize(fun, np.concatenate([v.real, v.imag]), jac=True, method='L-BFGS-B',
                     options={'maxiter': 5000, 'ftol': 1e-14, 'gtol': 1e-10})
        vals.append(float(r.fun))
        if r.fun < best:
            best = float(r.fun)
            bestf = (r.x[:nre] + 1j * r.x[nre:]).reshape(shape)
    if proj is not None:
        bestf = proj(bestf)
    return best, bestf / np.linalg.norm(bestf), vals


def one_copy_minima(W, k, rng, keep=3):
    amap = core.OneCopy(W, k)
    D = W.shape[1]
    starts = [rng.standard_normal(D) + 1j * rng.standard_normal(D) for _ in range(ONE_COPY_STARTS)]
    found = []
    for f0 in starts:
        _, f, vals = search(amap, [f0])
        found.append((vals[0], f))
    found.sort(key=lambda x: x[0])
    distinct = []
    for v, f in found:
        if all(abs(v - u) > 1e-6 for u, _ in distinct):
            distinct.append((v, f))
        if len(distinct) == keep:
            break
    return distinct


def copy_entanglement(Phi):
    s = np.linalg.svd(Phi, compute_uv=False) ** 2
    return core.entropy_bits(s / s.sum())


def one(k, t, m, seed):
    D = int(round(t * k * m))
    rng = np.random.default_rng(seed)
    W = core.haar_isometry(k, m, D, rng)
    W2 = core.haar_isometry(k, m, D, rng)
    T = core.tmats(W, k)
    mins1 = one_copy_minima(W, k, rng)
    mins2 = one_copy_minima(W2, k, rng)
    m1, m1b = mins1[0][0], mins2[0][0]
    Z = core.zero_mode_basis(T)
    P = core.projector_off(Z)

    def rand():
        return [rng.standard_normal((D, D)) + 1j * rng.standard_normal((D, D))
                for _ in range(RANDOM_STARTS)]

    out = dict(k=k, t=t, m=m, D=D, seed=seed, m1=m1, m1_second=m1b,
               one_copy_local_minima=[v for v, _ in mins1])
    res = {}
    # V (x) conj(V): full and massive
    prod_c = [np.outer(f, g.conj()) for _, f in mins1 for _, g in mins1]
    amap = core.TwoCopy(W, W, k, conj=True)
    for label, proj in [('VVbar_full', None), ('VVbar_massive', P)]:
        b_s, f_s, v_s = search(amap, prod_c, proj)
        b_r, f_r, v_r = search(amap, rand(), proj)
        best_f = f_s if b_s <= b_r else f_r
        res[label] = dict(best=min(b_s, b_r), best_structured=b_s, best_random=b_r,
                          copy_entanglement=copy_entanglement(best_f),
                          weight_in_Z=float(np.linalg.norm(Z.conj() @ best_f.reshape(-1)) ** 2),
                          random_local_minima=sorted(v_r)[:5])
    # projected product of the one-copy minimiser, before relaxation
    pp = P(np.outer(mins1[0][1], mins1[0][1].conj()))
    res['VVbar_massive']['projected_product_unrelaxed'] = core.entropy_and_grad(pp, amap)[0]
    res['VVbar_massive']['product_weight_in_Z'] = float(
        np.linalg.norm(Z.conj() @ np.outer(mins1[0][1], mins1[0][1].conj()).reshape(-1)) ** 2)
    # V (x) V
    amap = core.TwoCopy(W, W, k, conj=False)
    prod = [np.outer(f, g) for _, f in mins1 for _, g in mins1]
    b_s, f_s, _ = search(amap, prod)
    b_r, f_r, v_r = search(amap, rand())
    res['VV'] = dict(best=min(b_s, b_r), best_structured=b_s, best_random=b_r,
                     copy_entanglement=copy_entanglement(f_s if b_s <= b_r else f_r),
                     random_local_minima=sorted(v_r)[:5])
    # free proxy V1 (x) conj(V2)
    amap = core.TwoCopy(W, W2, k, conj=True)
    prod = [np.outer(f, g.conj()) for _, f in mins1 for _, g in mins2]
    b_s, f_s, _ = search(amap, prod)
    b_r, f_r, v_r = search(amap, rand())
    res['V1V2bar'] = dict(best=min(b_s, b_r), best_structured=b_s, best_random=b_r,
                          copy_entanglement=copy_entanglement(f_s if b_s <= b_r else f_r),
                          random_local_minima=sorted(v_r)[:5])
    out.update(res)
    out['bell_entropy'] = core.entropy_and_grad(np.eye(D, dtype=complex),
                                                core.TwoCopy(W, W, k, True))[0]
    return out


def main():
    t0 = time.time()
    head = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()
    plan = [(2, 0.25, [16, 24, 32, 48, 56]), (2, 0.375, [8, 16, 24, 32, 37]),
            (3, 0.25, [8, 16, 24, 32, 37]), (3, 0.45, [6, 9, 12, 16, 20])]
    rows = []
    for k, t, ms in plan:
        for m in ms:
            for s in SEEDS:
                r = one(k, t, m, 100 * m + s + 7 * k)
                r['limit_m1'] = core.bcn_min_entropy(k, t)
                r['limit_bell'] = core.bell_output_entropy(k, t)
                rows.append(r)
                print(k, t, m, r['D'], 'gaps',
                      round(r['VVbar_massive']['best'] - 2 * r['m1'], 4),
                      round(r['VV']['best'] - 2 * r['m1'], 4),
                      round(r['VVbar_full']['best'] - 2 * r['m1'], 4),
                      round(r['V1V2bar']['best'] - r['m1'] - r['m1_second'], 4), flush=True)
    data = dict(question=__doc__.strip().splitlines()[0],
                command='bin/light -- .venv/bin/python -B src/large-n-susy/massive_min.py',
                commit=head, seeds=SEEDS, random_starts=RANDOM_STARTS,
                one_copy_starts=ONE_COPY_STARTS, rows=rows, seconds=time.time() - t0)
    out = ROOT / 'runs/large-n-susy/massive_min.json'
    out.write_text(json.dumps(data, indent=1))
    print('wrote', out, 'in', round(data['seconds']), 's')


if __name__ == '__main__':
    main()
