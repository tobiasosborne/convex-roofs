"""Do the fixed-ray sum, finite condensate law and whole-state bound agree with direct checks?

Run from the repository root:
bin/light -- .venv/bin/python test/bo-freebose/check_bo-freebose.py
"""

from math import comb, cos, exp, expm1, factorial, log1p, pi, prod, sin, sinh, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import quad


def fixed_ray_sum(eigenvalues):
    return factorial(len(eigenvalues) - 1) * sum(
        exp(k) / prod(k - other for j, other in enumerate(eigenvalues) if j != i)
        for i, k in enumerate(eigenvalues)
    )


def test_partitions():
    t = 1.25
    sphere, _ = quad(lambda angle: exp(t * cos(angle)) * sin(angle) / 2, 0, pi)
    qubit = sinh(t) / t
    assert max(abs(qubit - sphere), abs(qubit - fixed_ray_sum([-t, t]))) < 1e-12
    print(f"qubit Z={qubit:.10f}, Bloch quadrature error={abs(qubit - sphere):.2e}")

    # Integrate at a double eigenvalue, and independently take the limit of the vertex sum.
    h, x = sp.symbols("h x", real=True)
    split = 2 * (
        sp.exp(-h) / ((-2 * h) * (-h - 1)) + sp.exp(h) / (2 * h * (h - 1))
        + sp.E / ((1 + h) * (1 - h))
    )
    confluent = sp.integrate(2 * (1 - x) * sp.exp(x), (x, 0, 1))
    assert sp.simplify(sp.limit(split, h, 0) - confluent) == 0
    print(f"qutrit (0,0,1) confluent Z={confluent} (exact)")

    # The matrix exchanging e_1 and e_3 and killing e_2 has eigenvalues -1,0,1.
    seed, samples = 18473, 240_000
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((samples, 3)) + 1j * rng.standard_normal((samples, 3))
    z = g / np.linalg.norm(g, axis=1, keepdims=True)
    readings = np.exp(2 * (z[:, 0].conj() * z[:, 2]).real)
    predicted = fixed_ray_sum([-1, 0, 1])
    y = sp.symbols("y", real=True)
    simplex = sp.integrate(2 * sp.exp(y - x), (x, 0, 1 - y), (y, 0, 1))
    assert sp.simplify(simplex - (sp.E + 1 / sp.E - 2)) == 0
    assert abs(float(simplex) - predicted) < 1e-12
    mean = readings.mean()
    se = readings.std(ddof=1) / sqrt(samples)
    assert abs(mean - predicted) < 5 * se
    print(f"qutrit Z={predicted:.9f}, Gaussian MC={mean:.9f}, SE={se:.2e}, "
          f"z-score={(mean - predicted) / se:+.2f}, draws={samples}, seed={seed}")


def test_exact_qubit_states():
    x, phi = sp.symbols("x phi", real=True)
    b0, b1 = sp.Rational(2, 3), sp.Rational(1, 3)
    inverse_reading = (1 - x) / b0 + x / b1
    for n in (1, 2, 3):
        weights = [b0 ** (n - j) * b1**j for j in range(n + 1)]
        density = (n + 1) / (b0 * b1 * sum(weights) * inverse_reading ** (n + 2))
        diagonal = []
        for j in range(n + 1):
            term = comb(n, j) * (1 - x) ** (n - j) * x**j * density
            diagonal.append(sp.integrate(term, (x, 0, 1)))
        assert diagonal == [w / sum(weights) for w in weights]
        # Every off-diagonal entry carries one of these phases or its conjugate.
        for m in range(1, n + 1):
            assert sp.integrate(sp.exp(sp.I * m * phi), (phi, 0, 2 * sp.pi)) == 0
        print(f"N={n} qubit diagonal={diagonal}, all off-diagonals zero (exact)")
        if n == 1:
            mean_weight = b0 * (1 - x) + b1 * x
            moved_x = b1 * x / mean_weight
            scrooge = sp.integrate(2 * mean_weight * moved_x**2, (x, 0, 1))
            second_moment = sp.integrate(density * x**2, (x, 0, 1))
            assert sp.simplify(scrooge - second_moment) == 0
            print(f"Scrooge second population moment={sp.expand_log(scrooge, force=True)} (exact)")


def test_classical_limit():
    t = 1.25
    z_limit = sinh(t) / t
    width = 2 * t
    for n in (2, 4, 8, 16, 32, 64):
        thermal = np.exp(t * (1 - 2 * np.arange(n + 1) / n))
        trace = thermal.sum()
        thermal /= trace

        def limit_density(x):
            return exp(t * (1 - 2 * x)) / z_limit

        def finite_density(x):
            log_reading = log1p((1 - x) * expm1(-t / n) + x * expm1(t / n))
            return (n + 1) * exp(-(n + 2) * log_reading) / trace

        limit_diagonal = []
        for j in range(n + 1):
            def diagonal_integrand(x):
                return limit_density(x) * comb(n, j) * (1 - x) ** (n - j) * x**j

            entry, _ = quad(diagonal_integrand, 0, 1, epsabs=1e-13, epsrel=1e-13)
            limit_diagonal.append(entry)
        state_error = np.abs(thermal - limit_diagonal).sum()
        twice_tv, _ = quad(lambda x: abs(finite_density(x) - limit_density(x)),
                           0, 1, epsabs=1e-12, epsrel=1e-12)
        bound = (2 * width + width**2 / 8) / (2 * n)
        assert abs(sum(limit_diagonal) - 1) < 1e-12
        assert state_error <= twice_tv + 1e-11 and twice_tv <= bound + 1e-11
        print(f"N={n:2d} trace-norm={state_error:.8f}, 2TV={twice_tv:.8f}, bound={bound:.8f}")


if __name__ == "__main__":
    test_partitions()
    test_exact_qubit_states()
    test_classical_limit()
