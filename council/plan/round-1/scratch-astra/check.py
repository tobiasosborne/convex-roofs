"""Small qubit checks for the Astra review. Run from the repository root."""
from fractions import Fraction
from itertools import product
from math import log2, sqrt
from statistics import mean


def zmean(word):
    return sum(word) / len(word)


def zpair(word):
    return mean(a * b for i, a in enumerate(word) for j, b in enumerate(word) if i != j)


def entropy(t):
    return -t * log2(t) - (1 - t) * log2(1 - t)


# Measuring Z in either X eigenstate gives independent fair signs on its copies.
fair_words = list(product([1, -1], repeat=2))
noise = mean(zmean(w) ** 2 for w in fair_words)
contrast = mean((w[0] - w[1]) ** 2 / 2 for w in fair_words)
# The pair Hamiltonian is diagonal and constant on all words of a given occupation.
words3 = list(product([1, -1], repeat=3))
print(f"A2: mean variance={noise:g}, pair observable={contrast:g}, N=3 minimum={min(map(zpair, words3)):.6f}")

# Equal mixture of |00>, |11>, measuring one copy at the equatorial + outcome.
prior = [Fraction(1, 2), Fraction(1, 2)]
overlaps = [Fraction(1, 2), Fraction(1, 2)]
weights = [p * q for p, q in zip(prior, overlaps)]
spectrum = [w / sum(weights) for w in weights]
print("A4: conditional eigenvalues=" + ",".join(map(str, spectrum)))

radius = 1 / sqrt(2)
least_eigenvalue = 1 / 4
grid_lower = 1 - min(4 * radius, 1) - radius / (least_eigenvalue - radius**2)
print(f"A5: printed lower={grid_lower:.6f}, grid upper=1, roof=0.25")

s = 0.5
distillation = 1 - entropy((1 - s) / 2)
formation = entropy((1 - sqrt(1 - s**2)) / 2)
print(f"A8: distillation={distillation:.6f}, formation={formation:.6f}")

# After dephasing both copies of |+>, each computational word has probability 1/4.
# The odd permutation sector is spanned by (|01>-|10>)/sqrt(2).
odd_weight = sum(Fraction(1, 4) * Fraction(int(i != j), 2) for i, j in product(range(2), repeat=2))
print(f"A9: antisymmetric weight after dephasing={odd_weight}")
