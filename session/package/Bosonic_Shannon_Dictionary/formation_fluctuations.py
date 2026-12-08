"""Finite-N formation Hamiltonian. Run: python formation_fluctuations.py
Needs NumPy and SciPy. Outputs CSV to stdout, harmonic predictions to stderr.
All energies use log base two. A doublet centroid suppresses parity sensitivity.
"""
import argparse
import csv
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import entr


def entropy_bits(t):
    return (entr(t) + entr(1 - t)) / np.log(2.0)


def schur_diagonal(N):
    half = N // 2
    j = np.arange(1, half + 1, dtype=float)
    ratio = j / (N - j + 1)
    log_binomial = np.cumsum(-np.log2(ratio))
    log_multiplicity = log_binomial + np.log1p(-ratio) / np.log(2.0)
    cost = np.zeros(half + 1)
    for k, (r, log_f) in enumerate(zip(ratio, log_multiplicity), start=1):
        cost[k] = r * cost[k - 1] + (1 - r) * log_f
    n = np.arange(N + 1)
    return cost[np.minimum(n, N - n)]


def local_parameters(t):
    u = np.sqrt(t * (1 - t))
    log_odds = np.log2((1 - t) / t)
    b = u * log_odds / (1 - 2*t)
    a = -1 / (np.log(2.0) * u**2) + b / (2 * u**3)
    d = 2 * b * u
    frequency = np.sqrt(a * d)
    width = np.sqrt(d / a) / 2
    alpha = t / (1 - t)
    geom_entropy = -np.log2(1 - alpha) - alpha * np.log2(alpha) / (1-alpha)
    subprincipal = -0.5 * np.log2(2 * np.pi * u**2) - geom_entropy
    type_offset = b / (2 * u) - frequency / 2
    return b, frequency, width, type_offset - subprincipal, type_offset


def observables(N, t, b, schur=True):
    n = np.arange(N + 1, dtype=float)
    x = n / N
    diagonal = schur_diagonal(N) if schur else N * entropy_bits(x)
    offdiag = -b * np.sqrt((n[:-1] + 1) * (N - n[:-1]))
    energies, vectors = eigh_tridiagonal(diagonal, offdiag, select='i',
                                          select_range=(0, 3), lapack_driver='stebz')
    gap = energies[2:4].mean() - energies[:2].mean()
    well_distance = np.minimum(abs(x - t), abs(x - (1 - t)))
    weights = np.mean(vectors[:, :2]**2, axis=1)
    mean_square = N * np.dot(well_distance**2, weights)
    s = 2 * np.sqrt(t * (1 - t))
    bias = N * (entropy_bits(t) - b*s) - energies[0]
    offset = bias - 0.5*np.log2(N) if schur else bias
    return gap, mean_square, offset


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sizes', type=int, nargs='*',
                        default=[64, 128, 256, 512, 1024, 4096, 16384, 65536])
    args = parser.parse_args()
    t = 0.1
    b, frequency, width, offset, type_offset = local_parameters(t)
    print(f'b={b:.10f}, omega={frequency:.10f}, N*width^2={width:.10f}, '
          f'Schur offset={offset:.10f}, type offset={type_offset:.10f}', file=sys.stderr)
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['N', 'schur_gap', 'schur_N_mean_squared_distance',
                     'schur_centered_bias', 'type_gap', 'type_N_mean_squared_distance',
                     'type_bias'])
    for N in args.sizes:
        if N < 3:
            parser.error('Each size must be at least 3.')
        results = (*observables(N, t, b), *observables(N, t, b, False))
        writer.writerow([N, *(format(v, '.9f') for v in results)])
