"""Verify the Gram obstruction and the Bloch quadratic roof formula.

Run from /home/tobias/Projects/convex-roofs:
bin/light -- .venv/bin/python scratch/measures-on-cpn/algebra-check.py
"""

from fractions import Fraction
from math import comb

import numpy as np


def check_gram_levels():
    """Compare direct integer polynomial multiplication with the eigenvalue formula."""
    for level in range(2, 65):
        coeff = [0] * (level + 1)
        for index in range(level - 1):
            term = comb(level - 2, index)
            for shift, factor in enumerate((1, -2, 1)):
                coeff[index + shift] += factor * term
        values = [Fraction(c, comb(level, j)) for j, c in enumerate(coeff)]
        for j, value in enumerate(values):
            assert value == Fraction((2*j - level)**2 - level, level*(level - 1))
        parity_bound = Fraction(-1, level if level % 2 else level - 1)
        assert min(values) == parity_bound
    print("All 63 Gram levels N=2,...,64 agree exactly (rational arithmetic).")


def check_qubit_chords():
    """Check that the two rays on the chord saturate the convex minorant."""
    rng = np.random.default_rng(20261208)
    for _ in range(100):
        raw = rng.standard_normal((3, 3))
        matrix = (raw + raw.T) / 2
        linear = rng.standard_normal(3)
        point = rng.standard_normal(3)
        point *= rng.uniform(0, 1) / np.linalg.norm(point)
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
        axis = eigenvectors[:, 0]
        projection = axis @ point
        half_length = np.sqrt(projection**2 + 1 - point @ point)
        low, high = -projection - half_length, -projection + half_length
        rays = np.array([point + low*axis, point + high*axis])
        weights = np.array([high, -low]) / (high - low)
        assert np.allclose(rays @ rays.T, [[1, rays[0] @ rays[1]],
                                          [rays[0] @ rays[1], 1]], rtol=0, atol=1e-12)
        assert np.allclose(weights @ rays, point, rtol=0, atol=1e-12)
        pure_values = rays @ linear + np.sum((rays @ matrix) * rays, axis=1)
        formula = (point @ linear + point @ matrix @ point
                   + eigenvalues[0]*(1 - point @ point))
        assert abs(weights @ pure_values - formula) < 1e-12
    print("100 Bloch chord evaluations agree (seed 20261208, absolute tolerance 1e-12).")


if __name__ == "__main__":
    check_gram_levels()
    check_qubit_chords()
