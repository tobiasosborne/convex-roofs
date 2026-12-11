"""Does the positive measurement on adjacent word lengths reproduce free compression?
From repo root: bin/light -- .venv/bin/python -B src/mc-free/words.py
All traces on the letter space use Tr/k. Matrix tests use floating point arithmetic.
"""
import json
from itertools import product
from pathlib import Path
import subprocess
import numpy as np
from scipy.special import roots_jacobi

ROOT = Path(__file__).resolve().parents[2]


def check(k, t):
    if type(k) is not int or k < 2 or not (np.isfinite(t) and 0 < t < 1):
        raise ValueError("integer k >= 2 and interior rank fraction required")


def thresholds(k):
    check(k, .5)
    spatial = .5/(k*k*(1+np.sqrt(1-1/k**2)))
    linear = 1/(k*(k+1)*(np.sqrt(k)+np.sqrt(k-1))**2)
    return dict(k=k, spatial=spatial, linear=linear,
                axes=(3-np.sqrt(6))/12 if k == 2 else None)


def letters(k):
    check(k, .5)
    e = np.eye(k, dtype=complex)
    b = []
    for j in range(1, k):
        a = np.diag([1]*j+[-j]+[0]*(k-j-1))
        b.append(a*np.sqrt(k/(j*(j+1))))
        for i in range(j):
            a = np.outer(e[i], e[j])
            b.extend([(a+a.T)*np.sqrt(k/2), 1j*(a-a.T)*np.sqrt(k/2)])
    return np.array(b)


def cubature(k):
    """Haar polynomial expectations of order <= 3 in each spinor and its conjugate."""
    if type(k) is not int or not 2 <= k <= 4:
        raise ValueError("cubature only for k=2,3,4")
    factors = []
    for i in range(1, k):
        z, w = roots_jacobi(2, k-i-1, 0)
        factors.append(list(zip((1+z)/2, w/w.sum())))
    for coords in product(*factors):
        r, w = np.array(coords).T
        p = np.r_[r, 1]*np.r_[1, np.cumprod(1-r)]
        for phases in product([1., -1., 1j, -1j], repeat=k-1):
            v = np.r_[1, phases]*np.sqrt(p)
            yield w.prod()/4**(k-1), np.outer(v, v.conj())


def left(a, b):
    return np.einsum("ihj,hj->i", b.conj(), a)/a.shape[0]


def mul(a, b, side='left'):
    if side not in ('left', 'right'):
        raise ValueError("unknown side")
    xb = a@b if side == 'left' else b@a
    return np.einsum("ihj,lhj->il", b.conj(), xb)/a.shape[0]


def block(p, b, t, root=False):
    """Positive input effect density on the parent and its immediate children."""
    k = len(p)
    check(k, t)
    if p.shape != (k, k) or not np.isfinite(p).all() or max(
            np.linalg.norm(p-p.conj().T), abs(np.trace(p)-1), np.linalg.norm(p@p-p)) > 1e-10:
        raise ValueError("P must be a rank-one projector")
    s = left(k*p, b)/np.sqrt(k-1)
    alpha, beta = .5-t, .5+t
    q = np.eye(k*k-1)-mul(p, b)-mul(p, b, 'right') + (k-1)*(k+2)/k*np.outer(s, s.conj())
    coeff = (beta-(k+1)*t)*(k+1)/k
    edge = (k+1)*np.sqrt((k-1)*t*(1 if root else (1-t)))
    f = np.empty((k*k, k*k), complex)
    f[0, 0] = 1 if root else alpha
    f[1:, 0] = edge*s
    f[0, 1:] = edge*s.conj()
    f[1:, 1:] = k*(k+1)*t*mul(p, b)+coeff*q
    return f


def verify(k, t, root=False):
    check(k, t)
    if k > 4:
        raise ValueError("verification only for k=2,3,4")
    b = letters(k)
    mats = np.zeros((k*k, k*k, k*k), complex)
    least = np.inf
    for w, p in cubature(k):
        f = block(p, b, t, root)
        moments = np.r_[1, np.einsum('ij,lji->l', p, b)]
        mats += (w*moments)[:, None, None]*f
        least = min(least, np.linalg.eigvalsh(f)[0])
    want = np.zeros_like(mats)
    want[0] = np.diag([1 if root else .5-t]+[.5+t]*(k*k-1))
    edge = np.sqrt(t*(1 if root else (1-t)))
    for i, a in enumerate(b):
        want[i+1, 1:, 1:] = t*mul(a, b)
        want[i+1, 0, i+1] = want[i+1, i+1, 0] = edge
    return dict(k=k, t=t, root=root, min_eigenvalue=float(least),
                max_moment_error=float(abs(mats-want).max()))


def main():
    rows = []
    for k in (2, 3, 4):
        t = thresholds(k)['spatial']
        for scale in (.8, 1., 1.2):
            for root in (False, True):
                rows.append(verify(k, scale*t, root))
    data = dict(command='bin/light -- .venv/bin/python -B src/mc-free/words.py',
                commit=subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                               cwd=ROOT, text=True).strip(),
                moment_tolerance=1e-11, thresholds=[thresholds(k) for k in (2, 3, 4, 183)],
                checks=rows)
    (ROOT/'runs/mc-free/words.json').write_text(json.dumps(data, indent=1)+'\n')


if __name__ == '__main__':
    main()
