"""One copy: does the Legendre form of the minimum (lead L1) reproduce Belinschi-Collins-Nechita,
does the saddle point of the superintegral give the density of states and lower edge of
T_K = W^dag (K (x) 1) W, and how fast do finite sizes approach the limits?

From the repository root:
    bin/light -- .venv/bin/python -B src/large-n-susy/one_copy.py
Writes runs/large-n-susy/one_copy.json.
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
import free  # noqa: E402

SEEDS = [11, 12, 13]


def calibration():
    rows = []
    for k in [2, 3, 4, 6]:
        for t in [0.1, 0.25, 0.4, 0.55, 0.7]:
            a = core.bcn_edge(k, t)
            if a >= 1:
                continue
            val, kap = free.legendre_min(k, t, starts=4, rng=np.random.default_rng(5))
            gap_pred = math.log2(a * (k - 1) / (1 - a))     # K* = -log2 sigma*, shifted to kappa_0 = 0
            rows.append(dict(k=k, t=t, a=a, legendre_min=val, bcn=core.bcn_min_entropy(k, t),
                             kappa_opt=[float(x) for x in kap], kappa_gap_pred=gap_pred))
    return rows


def dos_check():
    """Histogram of eig(T_K) against the saddle-point density; lower edge against z_-(K)."""
    k, t = 3, 0.4
    kappa = np.array([0.0, 1.0, 3.0])
    K = np.diag(kappa)
    out = dict(k=k, t=t, kappa=kappa.tolist(), edge_pred=free.lower_edge(kappa, t))
    hist = []
    m = 400
    rng = np.random.default_rng(SEEDS[0])
    D = int(round(t * k * m))
    W = core.haar_isometry(k, m, D, rng)
    T = core.tmats(W, k)
    TK = np.einsum('ac,acij->ij', K, T)
    ev = np.linalg.eigvalsh(TK)
    edges = np.linspace(ev.min() - 0.05, ev.max() + 0.05, 41)
    counts, _ = np.histogram(ev, bins=edges)
    for i in range(len(counts)):
        lo, hi = edges[i], edges[i + 1]
        xs = np.linspace(lo, hi, 21)
        pred = np.trapezoid([free.density(x, kappa, t) for x in xs], xs)
        hist.append(dict(lo=float(lo), hi=float(hi), empirical=float(counts[i] / D),
                         predicted=float(pred)))
    out['histogram'] = dict(m=m, D=D, seed=SEEDS[0], bins=hist,
                            l1_distance=float(sum(abs(h['empirical'] - h['predicted']) for h in hist)))
    edge_rows = []
    for m in [50, 100, 200, 400, 800]:
        D = int(round(t * k * m))
        for s in SEEDS:
            W = core.haar_isometry(k, m, D, np.random.default_rng(1000 * m + s))
            T = core.tmats(W, k)
            lam = float(np.linalg.eigvalsh(np.einsum('ac,acij->ij', K, T))[0])
            edge_rows.append(dict(m=m, D=D, seed=s, lambda_min=lam,
                                  diff=lam - out['edge_pred']))
    out['edges'] = edge_rows
    return out


def minimum_scaling():
    """m_1(V) by local search against L_k(a); the minimiser is the ground state of T_{K*}."""
    rows = []
    for k, t in [(2, 0.25), (3, 0.3)]:
        for m in [8, 16, 32, 64, 128]:
            D = int(round(t * k * m))
            for s in SEEDS:
                rng = np.random.default_rng(10_000 * k + 100 * m + s)
                W = core.haar_isometry(k, m, D, rng)
                amap = core.OneCopy(W, k)
                val, f, vals = core.min_entropy(amap, rng, starts=12)
                sig = core.alice_state(f, amap)
                lam, U = np.linalg.eigh(sig)
                Kstar = -(U * np.log2(np.clip(lam, 1e-300, None))) @ U.conj().T
                T = core.tmats(W, k)
                TK = np.einsum('ac,acij->ij', Kstar, T)       # <f|T_K|f> = Tr K sigma
                e, V = np.linalg.eigh(TK)
                logZ = math.log2(np.trace(np.diag(lam)).real)  # Tr 2^{-K*} = Tr sigma = 1
                rows.append(dict(k=k, t=t, m=m, D=D, seed=s, m1=val, limit=core.bcn_min_entropy(k, t),
                                 legendre_value=float(e[0] + logZ),
                                 ground_overlap=float(abs(np.vdot(V[:, 0], f)) ** 2),
                                 spread_of_local_minima=float(np.max(vals) - np.min(vals))))
    return rows


def main():
    t0 = time.time()
    head = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()
    data = dict(question=__doc__.strip().splitlines()[0], command=
                'bin/light -- .venv/bin/python -B src/large-n-susy/one_copy.py', commit=head,
                seeds=SEEDS, calibration=calibration(), dos=dos_check(), minimum=minimum_scaling())
    data['seconds'] = time.time() - t0
    out = ROOT / 'runs/large-n-susy/one_copy.json'
    out.write_text(json.dumps(data, indent=1))
    print('wrote', out, 'in', round(data['seconds']), 's')


if __name__ == '__main__':
    main()
