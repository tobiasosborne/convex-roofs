"""Do finite qubit preparations and a two-site price search favour additivity?
From the repository root: bin/light -- .venv/bin/python -B src/mc-free/free.py
Bounds are numerical. No interval arithmetic. Independent Haar draws at each size.
"""
from pathlib import Path
import json
import subprocess
import numpy as np
from scipy.optimize import minimize
from scipy.special import xlogy

ROOT = Path(__file__).resolve().parents[2]
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
LN2 = np.log(2)
BOX = 5.
TARGET = .0008
STARTS = 12
PARAM = dict(ftol=1e-13, gtol=1e-8, maxiter=600, maxcor=12)
ISO_TOL = 1e-10
FLOOR = 1e-15


def haar(m, d, seed):
    if not all(type(a) is int for a in (m, d, seed)) or not (m > 0 and 1 <= d <= 2*m and seed >= 0):
        raise ValueError("positive environment, valid rank and nonnegative integer seed required")
    rng = np.random.default_rng(seed)
    z = (rng.standard_normal((2*m, d))+1j*rng.standard_normal((2*m, d)))/np.sqrt(2)
    q, r = np.linalg.qr(z)
    p = np.diag(r)
    return q*(p/np.abs(p))


def obs(w):
    if w.ndim != 2 or not w.size or w.shape[0] % 2 or not np.allclose(
            w.conj().T@w, np.eye(w.shape[1]), rtol=0, atol=ISO_TOL):
        raise ValueError("expected a qubit-output isometry")
    z = w.reshape(2, -1, w.shape[1])
    return np.einsum("abi,jac,cbh->jih", z.conj(), PAULI, z, optimize=True)


def herm(x):
    return (x + x.conj().T)/2


def polar(y):
    """Row polar factor v with y = (u diag(r) u*) v."""
    a, u = np.linalg.eigh(y@y.conj().T)
    if a.min() < FLOOR:
        raise ValueError("frame is rank deficient")
    r = np.sqrt(a)
    return (u/r)@(u.conj().T@y), r, u


def frame_value(v, x):
    """Entropy of each unnormalised column times its squared length, and half-gradient."""
    xv = x@v
    mass = np.sum(abs(v)**2, axis=0)
    b = np.einsum("ij,kij->kj", v.conj(), xv).real/np.maximum(mass, 1e-100)
    r = np.minimum(1., np.linalg.norm(b, axis=0))
    p = (1+r)/2
    s = -(xlogy(p, p)+xlogy(1-p, 1-p))/LN2
    f = -np.arctanh(np.minimum(1-FLOOR, r))/LN2/np.maximum(r, 1e-100)
    g = (s-f*r*r)*v+np.einsum("kj,kij->ij", b*f, xv)
    return float(mass@s / len(v)), g


def objective(flat, x):
    d = x.shape[1]
    y = flat.view(complex).reshape(d, -1)
    v, r, u = polar(y)
    value, g = frame_value(v, x)
    a = g@v.conj().T
    # The derivative along the row space solves a Sylvester equation.
    skew = (u.conj().T@(a-a.conj().T)@u)/(r[:, None]+r)
    grad = (u/r)@(u.conj().T@(g-a@v)) + u@skew@(u.conj().T@v)
    return value, np.ascontiguousarray(2*grad/d).view(float).ravel()


def fit(x, seed):
    d = x.shape[1]
    rng = np.random.default_rng(seed)
    s = d*d+2*d
    y, _, _ = polar(rng.normal(size=(d, s))+1j*rng.normal(size=(d, s)))
    res = minimize(objective, np.ascontiguousarray(y).view(float).ravel(), args=(x,),
                   method="L-BFGS-B", jac=True, options=PARAM)
    v, _, _ = polar(res.x.view(complex).reshape(d, s))
    cost, g = frame_value(v, x)
    h = herm(g@v.conj().T)
    return cost, h, v, dict(iterations=res.nit, status=int(res.status),
                             residual=float(np.linalg.norm(v@v.conj().T-np.eye(d), ord=2)),
                             tangent_error=float(np.linalg.norm(g-h@v)))


def prices(b, x, h):
    """A vector of smallest eigenvalues of qubit price defects, in bits."""
    u = np.linalg.norm(b, axis=1)
    c = (np.logaddexp(u, -u)/LN2)
    m = np.einsum("bi,ijk->bjk", b, -x/LN2)-h
    return np.linalg.eigvalsh(m)[:, 0]+c


SIGNS = np.array(list(np.ndindex(2, 2, 2)), dtype=float)*2-1


def boxes(x, h, target=TARGET, box=BOX, budget=350000):
    """Adaptive full 3D field cover. Even at budget exhaustion retain the lower bound."""
    if not (np.isfinite(box) and box > 0 and target > 0 and np.isfinite(target)
            and type(budget) is int and budget >= 1):
        raise ValueError("expected positive finite radius, target and positive integer budget")
    centres = np.zeros((1, 3))
    width = box
    best, count = 0., 0
    # best=0 is an upper bound on the defect infimum when tr(h)/d is a primal value.
    while True:
        count += len(centres)
        corners = centres[:, None, :]+width*SIGNS
        least = np.concatenate([prices(a.reshape(-1, 3), x, h).reshape(-1, 8).min(axis=1)
                                for a in np.array_split(corners, (len(centres)+127)//128)])
        dist = np.linalg.norm(np.maximum(abs(centres)-width, 0), axis=1)
        low = least-1.5*width**2/LN2/np.maximum(1., dist)
        best = min(best, float(least.min()))
        active = low < best-target
        bound = float(min(low.min(), best-target))
        if not active.any() or count+8*active.sum() > budget:
            break
        width *= .5
        centres = (centres[active, None, :]+width*SIGNS).reshape(-1, 3)
    return dict(shift=bound-float(np.log1p(np.exp(-2*box))/LN2), upper_shift=best,
                cubes=count, half_side=width, finished=not bool(active.any()))


def axis_norm(x):
    a, u = np.linalg.eigh(x)
    return float(np.linalg.eigvalsh(((u*abs(a[:, None, :]))@u.conj().transpose(0, 2, 1)).sum(axis=0))[-1])


def pair_operators(x, h):
    """Two identical copies, Pauli expansion including identity."""
    d = len(h)
    y = [np.eye(d), *x]
    z = [np.eye(2), *PAULI]
    tests = np.array([np.kron(a, b) for a in y for b in y])
    out = np.array([np.kron(a, b) for a in z for b in z])
    return tests, out, np.kron(h, y[0])+np.kron(y[0], h)


def pair_bill(flat, tests, out, h):
    v = flat.view(complex)
    length = np.linalg.norm(v)
    if length == 0:
        raise ValueError("pair ray cannot vanish")
    v = v/length
    tv = tests@v
    b = (tv@v.conj()).real
    rho = np.einsum("i,ijk->jk", b, out)/4
    a, u = np.linalg.eigh(rho)
    s = -np.sum(xlogy(a.clip(0), a.clip(0)))/LN2
    log = (u*(-np.log2(np.maximum(a, FLOOR))))@u.conj().T
    g = np.einsum("ij,kji->k", log, out).real@tv/4-h@v
    value = s-np.vdot(v, h@v).real
    return float(value), np.ascontiguousarray(2*(g-v*np.vdot(v, g).real)/length).view(float)


def search(x, h, v, seed):
    pars = pair_operators(x, h)
    d = len(h)
    rng = np.random.default_rng(seed)
    starts = [np.eye(d).ravel().astype(complex)]
    q = np.sum(abs(v)**2, axis=0)/d
    i, j = rng.choice(len(q), size=2, p=q)
    starts.append(np.kron(v[:, i], v[:, j]))
    starts += [rng.normal(size=d*d)+1j*rng.normal(size=d*d) for _ in range(STARTS)]
    results = []
    for z in starts:
        res = minimize(pair_bill, (z/np.linalg.norm(z)).view(float), args=pars,
                       method="L-BFGS-B", jac=True, options=PARAM)
        val = np.linalg.svd(res.x.view(complex).reshape(d, d), compute_uv=False)
        results.append(dict(bill=float(res.fun), impurity=float(1-val[0]**2/(val@val)),
                            iterations=res.nit, status=int(res.status)))
    return results


def unconditional(w):
    """Two per-site lower bounds valid on every tensor power."""
    x = obs(w)
    d = x.shape[1]
    m = w.shape[0]//2
    z = w.reshape(2, m, d).transpose(1, 0, 2).reshape(m, 2*d)
    ev = np.linalg.eigvalsh(z.conj().T@z if m > 2*d else z@z.conj().T).clip(0)
    coherent = -float(xlogy(ev, ev).sum())/(d*LN2)
    # mc-largen Statement 2, only needed at high fractions
    moment = 0.
    if d >= .5*m:
        pt = (w@w.conj().T).reshape(2, m, 2, m).transpose(2, 1, 0, 3).reshape(2*m, 2*m)
        neg = np.maximum(0., -np.linalg.eigvalsh(pt))
        b = 1.5*neg.max()
        if b > 1e-8:
            moment = float((neg@neg)/d*(b-np.log1p(b))/(b*b*LN2))
    return coherent, moment


def row(m, d, seed):
    w = haar(m, d, seed)
    x = obs(w)
    trials = []
    for j in range(4):
        cost, h, v, stats = fit(x, seed+1+100*j)
        bounds = boxes(x, h)
        tr = float(np.trace(h).real/d)
        lower = max(0., tr+bounds['shift'])
        stats.update(seed=seed+1+100*j, upper=cost, lower=lower)
        trials.append(stats)
        if j == 0 or cost-lower < best[0]:
            best = (cost-lower, cost, h, v, stats, bounds, tr, lower)
        if cost-lower < .001:
            break
    _, cost, h, v, stats, bounds, tr, lower = best
    ax = axis_norm(x)
    pair = search(x, h, v, seed+2)
    coherent, moment = unconditional(w)
    lb = max(coherent, moment, lower if ax <= 1 else 0.)
    return dict(m=m, D=d, t=d/(2*m), seed=seed, upper=cost, lower=lower, tr=tr,
                axis_norm=ax, frame=stats, trials=trials, boxes=bounds, pair_search=pair,
                coherent=coherent, moment=moment, lower_pair=2*lb, upper_pair=2*cost)


def main():
    rows = []
    for m, d in [(5, 5), (6, 6), (8, 8), (12, 6), (16, 8), (24, 12),
                 (30, 6), (60, 12), (50, 6), (100, 12), (100, 8), (150, 12), (200, 16)]:
        for j in [41, 42]:
            r = row(m, d, 1000*m+j+34)
            rows.append(r)
            print(m, d, j, r['lower'], r['upper'], r['axis_norm'], r['boxes']['cubes'],
                  min(a['bill'] for a in r['pair_search']), flush=True)
    data = dict(command='bin/light -- .venv/bin/python -B src/mc-free/free.py',
                commit=subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                               cwd=ROOT, text=True).strip(),
                optimiser=PARAM, log_floor=FLOOR, isometry_tolerance=ISO_TOL,
                target=TARGET, box=BOX, cube_budget=350000, random_starts=STARTS,
                seeds='draw=seed, frame=seed+1+100*j (0..3), pair=seed+2', rows=rows)
    (ROOT/'runs/mc-free/prices.json').write_text(json.dumps(data, indent=1)+'\n')


if __name__ == '__main__':
    main()
