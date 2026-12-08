"""Test exact-mean rounding and Schur yields.
Run from the root with bin/light -- .venv/bin/python plan/scratch/astra-bosons/check.py
"""
from functools import cache
from math import comb, factorial, log2, prod

import numpy as np
from numpy.polynomial.legendre import leggauss

SEED = 260812
TOL = 1e-10


def split(coefficients, k):
    n = len(coefficients) - 1
    return np.array([[coefficients[i+j] * np.sqrt(comb(k, i)*comb(n-k, j)/comb(n, i+j))
                      for j in range(n-k+1)] for i in range(k+1)])


def ray_vector(a, b, k):
    return np.stack([np.sqrt(float(comb(k, j)))*a**(k-j)*b**j for j in range(k+1)], axis=-1)


def trace_norm(x):
    return sum(abs(np.linalg.eigvalsh((x+x.conj().T)/2)))


def rounded(coefficients, order, phases):
    n = len(coefficients)-1
    t, wt = leggauss(order)
    t = (1+t[:, None])/2
    phases_grid = np.exp(2j*np.pi*np.arange(phases)/phases)
    a = np.broadcast_to(np.sqrt(1-t), (order, phases))
    b = np.sqrt(t)*phases_grid
    z = np.stack((a, b), axis=-1)
    contraction = ray_vector(a, b, n-1).conj() @ split(coefficients, 1).T
    squared = np.sum(abs(contraction)**2, axis=-1)
    weights = n*squared*wt[:, None]/(2*phases)
    w = contraction/np.sqrt(squared)[:, :, None]
    loss = np.sum(weights*(1-abs(np.sum(z.conj()*w, axis=-1))**2))
    moments = []
    for k in (1, 2):
        v = ray_vector(w[:, :, 0], w[:, :, 1], k)
        moments.append(np.einsum("xy,xyi,xyj->ij", weights, v, v.conj()))
    return loss, moments


def check_rounding():
    rng = np.random.default_rng(SEED)
    for n in (4, 12, 32):
        coeff = rng.normal(size=n+1) + 1j*rng.normal(size=n+1)
        coeff /= np.linalg.norm(coeff)
        low_loss, low = rounded(coeff, 80, 192)
        loss, high = rounded(coeff, 160, 384)
        exact = [split(coeff, k) @ split(coeff, k).conj().T for k in (1, 2)]
        one_error = trace_norm(high[0]-exact[0])
        integration_change = trace_norm(high[1]-low[1])
        two_error = trace_norm(high[1]-exact[1])
        assert one_error < TOL and abs(loss-1/(n+1)) < TOL and abs(low_loss-loss) < TOL
        assert integration_change < 1e-5
        assert two_error <= 16/(n-1) + 4/(n+1)
        print(f"N={n:2d} mean_error={one_error:.3e} squared_distance={loss:.10f} "
              f"two_site_error={two_error:.8f} grid_change={integration_change:.3e}")


def partitions(n, cap):
    if n == 0:
        yield ()
    for first in range(1, min(n, cap)+1):
        for rest in partitions(n-first, first):
            yield (first, *rest)


@cache
def tableaux(shape):
    if not shape:
        return 1
    return sum(tableaux(tuple(x for x in (*shape[:i], v-1, *shape[i+1:]) if x))
               for i, v in enumerate(shape) if i+1 == len(shape) or v > shape[i+1])


def schur_yield(n, m):
    q = 2**m
    weights = []
    for shape in partitions(n, n):
        if len(shape) > q:
            continue
        multiplicity = tableaux(shape)
        content = prod(q+j-i for i, row in enumerate(shape) for j in range(row))
        dimension, remainder = divmod(content*multiplicity, factorial(n))
        assert remainder == 0
        weights.append((dimension*multiplicity, log2(multiplicity)))
    assert sum(count for count, _ in weights) == q**n
    return sum((count/q**n)*bits for count, bits in weights)/n


if __name__ == "__main__":
    check_rounding()
    for n in (2, 8, 24):
        for m in (1, 4, 8):
            value = schur_yield(n, m)
            cap = min(m, 0.5*log2(factorial(n))/n)
            assert m-0.5*log2(2*np.e*(1+4**m/n)) <= value + TOL and value <= cap + TOL
            print(f"N={n:2d} uses={m} Bell_yield_per_boson={value:.8f} cap={cap:.8f}")
