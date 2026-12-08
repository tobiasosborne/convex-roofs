"""Small independent checks for the frozen round-2 plan, using the standard library."""
from fractions import Fraction
from math import erf, exp, log, pi, prod, sinh, sqrt


def pair_energy(number, down):
    return Fraction((number - 2 * down) ** 2 - number, number * (number - 1))


def sector_dimension(rows, dimension):
    rows = rows + (0,) * (dimension - len(rows))
    return prod(
        Fraction(rows[i] - rows[j] + j - i, j - i)
        for i in range(dimension)
        for j in range(i + 1, dimension)
    )


def nonlinear_energy(number):
    energies = [float(pair_energy(number, j)) for j in range(number + 1)]
    weights = [exp(-energy) for energy in energies]
    return sum(weight * energy for weight, energy in zip(weights, energies)) / sum(weights)


print("A2 odd energies:", [str(pair_energy(3, j)) for j in range(4)])
print("A10 cooling, entropy lower bound and printed upper bound:",
      f"{0.5 - log(sinh(1)):.6f}", f"{2 * log(1 / 0.9):.6f}")

dimensions = [sector_dimension(rows, 2) * sector_dimension(rows, 3) for rows in [(2,), (1, 1)]]
print("A13 2 by 3, N=2, true weights:", [str(value / sum(dimensions)) for value in dimensions])
wrong_counts = []
for row1, row2 in [(2, 0), (1, 1)]:
    x1, x2 = row1 + 1, row2
    wrong_counts.append((x1 - x2) ** 2 * x1 * x2)
print("A13 printed weights:", [str(Fraction(count, sum(wrong_counts))) for count in wrong_counts])

for number in [8, 64, 512]:
    print(f"A14 N={number} pair energy {nonlinear_energy(number):.6f}")
print("A14 continuous Gibbs energy:", f"{0.5 - exp(-1)/(sqrt(pi)*erf(1)):.6f}")
