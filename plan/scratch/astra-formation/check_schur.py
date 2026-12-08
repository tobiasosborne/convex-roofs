"""Check Schur weights for Bell blocks and the Haar two-qubit spectrum law.
Run at repo root: bin/light -- .venv/bin/python plan/scratch/astra-formation/check_schur.py
Deterministic. Quadrature uses epsabs=epsrel=1e-13, comparison tolerance 1e-11.
"""
from functools import cache
from math import comb, e, factorial, log2, prod

from scipy.integrate import quad


@cache
def diagrams(size, largest):
    if size == 0:
        return ((),)
    return tuple(
        (row, *tail)
        for row in range(min(size, largest), 0, -1)
        for tail in diagrams(size - row, row)
    )


def dimensions(shape, alphabet):
    boxes = [(i, j) for i, row in enumerate(shape) for j in range(row)]
    hook = prod(shape[i] - j + sum(length > j for length in shape[i + 1 :])
                for i, j in boxes)
    permutation, rem1 = divmod(factorial(len(boxes)), hook)
    local, rem2 = divmod(prod(alphabet + j - i for i, j in boxes), hook)
    assert rem1 == rem2 == 0
    return permutation, local


def bell_block(size, uses):
    alphabet = 2 ** uses
    ranks = [dimensions(shape, alphabet) for shape in diagrams(size, size)
             if len(shape) <= alphabet]
    normalizer = sum(f * u for f, u in ranks)
    assert normalizer == alphabet ** size
    per_use = sum((f * u / normalizer) * log2(f) for f, u in ranks) / (size * uses)
    envelope = min(1., log2(size) / (2 * uses))
    assert envelope - log2(4 * e) / (2 * uses) - 1e-11 <= per_use <= envelope + 1e-11
    return per_use


def haar_check(size):
    max_error = 0.
    weights = []
    for j in range(size // 2 + 1):
        f = comb(size, j) - (comb(size, j-1) if j else 0)
        mult = size - 2 * j + 1
        exact_weight = mult ** 2 / comb(size + 3, 3)

        def density(t):
            a = (1-t) ** (size-j+1) * t ** j
            b = t ** (size-j+1) * (1-t) ** j
            return 6 * (1-2*t) * f * (a-b)

        value, estimated_error = quad(density, 0., 0.5, epsabs=1e-13, epsrel=1e-13)
        assert estimated_error <= 1e-11
        max_error = max(max_error, abs(value-exact_weight))
        weights.append(exact_weight)
    assert max_error < 1e-11 and abs(sum(weights)-1) < 1e-11
    return max_error


if __name__ == "__main__":
    for size in (1, 2, 3, 6, 12, 24):
        print(f"N={size:2}  largest Haar weight discrepancy={haar_check(size):.3g}")
    for size in (4, 8, 16, 24):
        print(f"N={size:2}  per-use Bell yields for m=1,2,4,8:",
              " ".join(f"{bell_block(size, uses):.9f}" for uses in (1, 2, 4, 8)))
