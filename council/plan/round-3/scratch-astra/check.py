"""Finite qubit checks for the third Astra review."""

from fractions import Fraction
from itertools import combinations
from math import comb


# A14. On a symmetric occupation state all pairs have the same expectation.
# For beta = 3 log(9)/4 the unnormalised Gibbs weight is 9 ** (-E/4).
# Dividing every weight by the first one makes the computation rational.
energies = []
for down in range(4):
    z_eigenvalues = [-1] * down + [1] * (3 - down)
    energies.append(sum(a * b for a, b in combinations(z_eigenvalues, 2)))
ratios = []
for energy in energies:
    exponent = Fraction(energies[0] - energy, 4)
    assert exponent.denominator == 1
    ratios.append(Fraction(9) ** exponent.numerator)
zz = sum(weight * energy for weight, energy in zip(ratios, energies)) / (comb(3, 2) * sum(ratios))
print('A2   Dicke pair expectations at N=3:', ', '.join(str(Fraction(e, 3)) for e in energies))
print('A14  Gibbs weights:', ', '.join(str(w) for w in ratios), '  two-particle ZZ:', zz)
assert zz == Fraction(-1, 5)
