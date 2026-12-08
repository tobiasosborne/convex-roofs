"""Check the Bloch midpoint algebra and fixed-field barrier Rayleigh quotient.

From the repository root run:
    bin/light -- .venv/bin/python explore/measures-on-cpn-2/checks/flow_qubit.py

The midpoint check is symbolic. The Rayleigh quotient is numerical and uses
256-point Gauss–Legendre quadrature on each smooth integration interval.
"""

import numpy as np
import sympy as sp
from scipy.special import roots_legendre


def check_midpoints() -> None:
    height = sp.symbols("m", positive=True)
    width = sp.sqrt(1 - height**2)
    first_pair = [sp.Matrix([sign * width, 0, height]) for sign in (-1, 1)]
    second_pair = [sp.Matrix([0, sign * width, height]) for sign in (-1, 1)]
    for first in first_pair:
        for second in second_pair:
            assert first.dot(second) == height**2
            vector_sum = first + second
            midpoint_height_squared = sp.simplify(vector_sum[2] ** 2 / vector_sum.dot(vector_sum))
            assert midpoint_height_squared == 2 * height**2 / (height**2 + 1)
    assert (first_pair[0] + first_pair[1]) / 2 == (second_pair[0] + second_pair[1]) / 2
    print("symbolic midpoint height squared: 2*m^2/(1+m^2)")


def check_barrier_quotient() -> None:
    nodes, weights = roots_legendre(256)
    cutoff = 0.25
    midpoints = cutoff * (nodes + 1) / 2
    upperpoints = cutoff + (1 - cutoff) * (nodes + 1) / 2
    midpoint_weights = cutoff * weights / 2
    upperpoint_weights = (1 - cutoff) * weights / 2
    scaled_rates = []
    for temperature in [0.05, 0.01, 0.005, 0.0025]:
        middle_density = np.exp(-(1 - midpoints**2) / temperature)
        upper_density = np.exp(-(1 - upperpoints**2) / temperature)
        variance = (midpoint_weights @ (middle_density * (midpoints / cutoff) ** 2)
                    + upperpoint_weights @ upper_density)
        energy = temperature * midpoint_weights @ (middle_density * 4 * (1 - midpoints**2) / cutoff**2)
        scaled_rates.append(-temperature * np.log(energy / variance))
    expected_exponent = 1 - cutoff**2
    assert abs(scaled_rates[-1] - expected_exponent) < 0.02
    print(f"numerical -tau*log(Rayleigh quotient): {np.array(scaled_rates)}")
    print(f"fixed-cutoff asymptotic exponent: {expected_exponent}")


if __name__ == "__main__":
    check_midpoints()
    check_barrier_quotient()
