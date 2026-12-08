"""Example costs (src/co-grid/costs.py).

Command: bin/light -- .venv/bin/pytest test/co-grid/test_costs.py
"""
from fractions import Fraction

import numpy as np

import costs


def _rand_rays(rng, n, d):
    z = rng.standard_normal((n, d)) + 1j * rng.standard_normal((n, d))
    return z / np.linalg.norm(z, axis=1, keepdims=True)


def test_variance_kernel():
    rng = np.random.default_rng(0)
    A = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
    A = A + A.conj().T
    k, K = costs.variance_cost(A)
    for z in _rand_rays(rng, 20, 3):
        zz = np.kron(z, z)
        f = np.vdot(zz, K @ zz).real
        var = np.vdot(z, A @ A @ z).real - np.vdot(z, A @ z).real ** 2
        assert abs(f - var) < 1e-10


def test_entropy_enclosure_and_modulus():
    rng = np.random.default_rng(1)
    c = costs.qubit_entropy_cost(2)
    Z = _rand_rays(rng, 300, 4)
    for z in Z[:40]:
        v = [(Fraction(x.real), Fraction(x.imag)) for x in z]
        lo, hi = c["enclose"](v)
        assert lo <= Fraction(c["f"](z)) + Fraction(1, 10**12) and Fraction(c["f"](z)) - Fraction(1, 10**12) <= hi
        assert hi - lo < Fraction(1, 10**15)
    # modulus on random nearby pairs, including near-product rays
    prod = np.kron(_rand_rays(rng, 300, 2), _rand_rays(rng, 300, 2))[np.arange(300) * 301]
    for base in (Z, prod):
        W = base + 0.05 * _rand_rays(rng, 300, 4)
        W /= np.linalg.norm(W, axis=1, keepdims=True)
        for z, w in zip(base, W):
            dist = np.sqrt(max(1 - abs(np.vdot(z, w)) ** 2, 0))
            assert abs(c["f"](z) - c["f"](w)) <= c["modulus"](dist) + 1e-12
