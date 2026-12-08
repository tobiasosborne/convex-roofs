"""Check the qubit Husimi benchmark and the Schur dimension formulas.

From the repository root:
    bin/light -- .venv/bin/python explore/measures-on-cpn-2/checks/schur_husimi.py

The hook and finite-level comparisons use exact arithmetic. Coherent entropy is
also checked by independent beta integration. No report or solver code is imported.
The final table reports numerical diagnostics using floating-point logarithms.
"""

from fractions import Fraction
from math import comb, factorial, log, log2, prod

from scipy.integrate import quad


def partitions(total, length, maximum):
    if length == 0:
        if total == 0:
            yield ()
        return
    for part in range(min(total, maximum), (total + length - 1) // length - 1, -1):
        for remainder in partitions(total - part, length - 1, part):
            yield (part, *remainder)


def dimension_from_cells(partition):
    hook_lengths = []
    for i, length in enumerate(partition):
        for j in range(length):
            cells_below = sum(row > j for row in partition[i + 1 :])
            hook_lengths.append(length - j + cells_below)
    return Fraction(factorial(sum(partition)), prod(hook_lengths))


def dimension_from_rows(partition):
    d = len(partition)
    shifted = [row + d - i - 1 for i, row in enumerate(partition)]
    vandermonde = prod(x - y for i, x in enumerate(shifted) for y in shifted[i + 1 :])
    return Fraction(
        factorial(sum(partition)) * vandermonde,
        prod(factorial(row) for row in shifted),
    )


def integral_from_polynomial(left_power, right_power):
    return sum(
        Fraction((-1) ** power * comb(right_power, power), left_power + power + 1)
        for power in range(right_power + 1)
    )


def check_husimi():
    for number in range(1, 21):
        eigenvalues = []
        for occupation in range(number + 1):
            weight = (number + 1) * comb(number, occupation)
            assert weight * integral_from_polynomial(occupation, number - occupation) == 1
            integrated = 4 * weight * integral_from_polynomial(
                occupation + 1, number - occupation + 1
            )
            expected = Fraction(
                4 * (occupation + 1) * (number - occupation + 1),
                (number + 2) * (number + 3),
            )
            assert integrated == expected
            eigenvalues.append(integrated)
        assert min(eigenvalues) == Fraction(4 * (number + 1), (number + 2) * (number + 3))


def check_coherent_entropy():
    for rank in (2, 3, 5):
        for number in (1, 4, 12):
            dimension = comb(number + rank - 1, rank - 1)
            def integrand(u):
                overlap = dimension * u**number
                return -(rank-1)*(1-u)**(rank-2)*overlap*log(overlap)
            integral, _ = quad(integrand, 0, 1, epsabs=1e-12, epsrel=1e-12)
            formula = -log(dimension) + number*sum(1/(number+j) for j in range(1,rank))
            assert abs(integral-formula) < 1e-11


def check_dimensions():
    tested = 0
    for d in range(2, 6):
        for number in range(1, 29):
            for partition in partitions(number, d, number):
                by_cells = dimension_from_cells(partition)
                assert by_cells.denominator == 1
                assert by_cells == dimension_from_rows(partition)
                tested += 1
    return tested


def show_bell_diagnostics():
    print("N  N*max_dimension/2**N [numerical]  E_F-L_N^S [bits, numerical]")
    for number in (16, 64, 256, 1024):
        dimensions = [comb(number, 0)]
        dimensions.extend(comb(number, j) - comb(number, j - 1) for j in range(1, number // 2 + 1))
        weights = [
            Fraction((number - 2 * j + 1) * dimension, 2**number)
            for j, dimension in enumerate(dimensions)
        ]
        assert sum(weights) == 1
        ratio = float(Fraction(number * max(dimensions), 2**number))
        weighted_gap = sum(
            float(weight) * (number - log2(dimension))
            for weight, dimension in zip(weights, dimensions)
        ) / number
        print(f"{number:<5d} {ratio:>17.9f} {weighted_gap:>30.9f}")


if __name__ == "__main__":
    check_husimi()
    check_coherent_entropy()
    count = check_dimensions()
    print(f"Exact checks passed for qubit N=1..20 and {count} Young diagrams.")
    show_bell_diagnostics()
