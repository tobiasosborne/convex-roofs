"""Check the Hermitian Gaussian projective covariance kernel and directional jet.

From the repository root:
    bin/light -- .venv/bin/python explore/measures-on-cpn-2/checks/projective_jet.py

Numerical comparison on ranks two to four, degrees one to four, seed 20261208.
"""

from collections import Counter
from itertools import combinations_with_replacement
from math import comb, factorial, prod, sqrt

import numpy as np
from scipy.integrate import quad


def symmetric_power(vector, degree, basis):
    return np.array([
        sqrt(factorial(degree) / prod(factorial(count) for count in Counter(word).values()))
        * prod(vector[index] for index in word)
        for word in basis
    ])


def complex_noise(rng, shape):
    return (rng.normal(size=shape) + 1j * rng.normal(size=shape)) / sqrt(2)


def check_qubit_count():
    # Independently integrate in polar coordinates for the three real Gaussian
    # entries of the Hessian. E(radius**2) = 3 and the direction cosine is uniform.
    for degree in (1, 2, 3, 10, 100):
        turning_point = sqrt((degree - 1) / (3*degree - 1))
        angular_integral, _ = quad(
            lambda u: abs((3*degree - 1)*u*u - (degree - 1)),
            0, 1, points=[turning_point],
        )
        expected = 2 + 4*(degree - 1)*turning_point
        assert abs(3*angular_integral - expected) < 1e-12
    print("Qubit critical counts passed angular quadrature at five degrees.")


def main():
    check_qubit_count()
    rng = np.random.default_rng(20261208)
    errors = []
    step = 1e-4

    for rank in (2, 3, 4):
        transverse_quadratics = tuple(combinations_with_replacement(range(rank - 1), 2))
        for degree in (1, 2, 3, 4):
            basis = tuple(combinations_with_replacement(range(rank), degree))
            dimension = len(basis)
            transverse_counts = np.array([sum(index != 0 for index in word) for word in basis])
            linear = np.flatnonzero(transverse_counts == 1)
            quadratic = np.flatnonzero(transverse_counts == 2)
            matrix_noise = complex_noise(rng, (dimension, dimension))
            operator = (matrix_noise + matrix_noise.conj().T) / sqrt(2)

            direction = complex_noise(rng, rank - 1)
            direction /= np.linalg.norm(direction)
            other_ray = complex_noise(rng, rank)
            other_ray /= np.linalg.norm(other_ray)
            point = np.r_[1, direction]
            point /= np.linalg.norm(point)
            left = symmetric_power(point, degree, basis)
            right = symmetric_power(other_ray, degree, basis)
            kernel_error = abs(abs(np.vdot(left, right))**2 - abs(np.vdot(point, other_ray))**(2 * degree))

            values = []
            for parameter in (-step, 0, step):
                point = np.r_[1, parameter * direction]
                point /= np.linalg.norm(point)
                feature = symmetric_power(point, degree, basis)
                values.append(np.vdot(feature, operator @ feature).real)
            backward, center, forward = values
            finite_gradient = (forward - backward) / (2 * step)
            finite_hessian = (forward + backward - 2 * center) / step**2

            gradient = 2 * sqrt(degree) * np.vdot(operator[linear, 0], direction).real
            block = operator[np.ix_(linear, linear)]
            hessian = 2 * degree * (np.vdot(direction, block @ direction).real - operator[0, 0].real)
            if degree >= 2:
                second_feature = symmetric_power(direction, 2, transverse_quadratics)
                hessian += 4 * sqrt(comb(degree, 2)) * np.vdot(operator[quadratic, 0], second_feature).real

            errors.append((kernel_error, abs(finite_gradient - gradient), abs(finite_hessian - hessian)))

    maximum_errors = np.max(errors, axis=0)
    print(f"rank-degree pairs: {len(errors)}")
    print(f"maximum kernel, first derivative, second derivative errors: {maximum_errors}")
    assert np.all(maximum_errors < np.array([1e-12, 1e-6, 1e-5]))


if __name__ == '__main__':
    main()
