"""Two copies: what does the spectrum of T_K look like on V (x) conj(V) and on V (x) V for
entangled K?  Is there an outlier, does it live in the k^2-dimensional sector
Z = span{W^dag (c (x) 1) W}, how close is it to the Bell vector, and does the rest of the spectrum
agree with the free proxies V1 (x) conj(V2), V1 (x) V2 built from independent Haar supports?

From the repository root:
    bin/light -- .venv/bin/python -B src/large-n-susy/two_copy_spectra.py
Writes runs/large-n-susy/two_copy_spectra.json.
"""
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

SEEDS = [21, 22, 23]
QUANTILES = [0.0, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 1.0]


def kernels(k):
    """Entangled Hermitian K on A (x) conj(A), unit operator norm, as (name, matrix)."""
    beta = core.bell_A(k)
    out = [('minus_bell', -np.outer(beta, beta))]
    p = np.array([0.6, 0.3, 0.1][:k] if k == 3 else ([0.8, 0.2] if k == 2 else
                  np.linspace(2, 1, k) / np.linspace(2, 1, k).sum()))
    phi = np.zeros(k * k)
    phi[[a * k + a for a in range(k)]] = np.sqrt(p)
    out.append(('minus_partial_bell', -np.outer(phi, phi)))
    g = np.random.default_rng(777 + k)
    G = g.standard_normal((k * k, k * k)) + 1j * g.standard_normal((k * k, k * k))
    G = (G + G.conj().T) / 2
    out.append(('random_gue', G / np.linalg.norm(G, 2)))
    return out


def summarise(ev):
    ev = np.sort(np.asarray(ev).real)
    return dict(low=ev[:6].tolist(), high=ev[-6:].tolist(),
                quantiles=np.quantile(ev, QUANTILES).tolist())


def one(k, t, m, seed):
    D = int(round(t * k * m))
    rng = np.random.default_rng(seed)
    W = core.haar_isometry(k, m, D, rng)
    W2 = core.haar_isometry(k, m, D, rng)
    T, T2 = core.tmats(W, k), core.tmats(W2, k)
    Z = core.zero_mode_basis(T)                       # rows: orthonormal vecs in C^{D^2}
    q, _ = np.linalg.qr(np.concatenate([Z.T, np.eye(D * D)], axis=1))
    Bperp = q[:, Z.shape[0]:]                          # orthonormal basis of Z-perp
    bell = np.eye(D).reshape(-1) / math.sqrt(D)
    rows = []
    for name, K in kernels(k):
        full = core.two_copy_TK(T, T, K, k, conj=True)
        e, U = np.linalg.eigh(full)
        perp = Bperp.conj().T @ full @ Bperp
        e_perp = np.linalg.eigvalsh(perp)
        e_vv = np.linalg.eigvalsh(core.two_copy_TK(T, T, K, k, conj=False))
        e_ind_c = np.linalg.eigvalsh(core.two_copy_TK(T, T2, K, k, conj=True))
        e_ind = np.linalg.eigvalsh(core.two_copy_TK(T, T2, K, k, conj=False))
        u0 = U[:, 0]
        rows.append(dict(
            k=k, t=t, m=m, D=D, seed=seed, K=name,
            VVbar=summarise(e), VVbar_perp=summarise(e_perp), VV=summarise(e_vv),
            V1V2bar=summarise(e_ind_c), V1V2=summarise(e_ind),
            ground_weight_in_Z=float(np.linalg.norm(Z.conj() @ u0) ** 2),
            ground_overlap_bell=float(abs(np.vdot(bell, u0)) ** 2),
            bell_rayleigh=float(np.vdot(bell, full @ bell).real),
            sector_eigs=np.linalg.eigvalsh(Z.conj() @ full @ Z.T).tolist()))
    return rows


def main():
    t0 = time.time()
    head = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()
    rows = []
    for k, t, ms in [(2, 0.25, [16, 32, 48, 64]), (3, 0.3, [9, 18, 27, 36])]:
        for m in ms:
            for s in SEEDS:
                rows += one(k, t, m, 1000 * m + s)
    limits = {f'{k},{t}': dict(bell_weight=t + (1 - t) / k ** 2) for k, t in [(2, 0.25), (3, 0.3)]}
    data = dict(question=__doc__.strip().splitlines()[0],
                command='bin/light -- .venv/bin/python -B src/large-n-susy/two_copy_spectra.py',
                commit=head, seeds=SEEDS, quantiles=QUANTILES, limits=limits, rows=rows,
                seconds=time.time() - t0)
    out = ROOT / 'runs/large-n-susy/two_copy_spectra.json'
    out.write_text(json.dumps(data, indent=1))
    print('wrote', out, 'in', round(data['seconds']), 's')


if __name__ == '__main__':
    main()
