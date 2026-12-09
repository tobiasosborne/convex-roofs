"""Do the grid ensembles and affine lower bounds enclose the entropy roofs in the saved run?
Command from the repository root: bin/light -- .venv/bin/python -B src/qubit/formation/certificate.py
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, floor, isqrt
from pathlib import Path
import json


@lru_cache(maxsize=16384)
def _binary_entropy(p):
    """Bounds at an exactly representable dyadic p. Decimal.ln is correctly rounded."""
    if p == 0:
        return Q(0), Q(0)
    if p == Q(1, 2):
        return Q(1), Q(1)
    with localcontext() as ctx:
        ctx.prec = 80
        low = high = 0
        for weight in (p, 1-p):
            d = Decimal(weight.numerator)/Decimal(weight.denominator)
            assert Q(d) == weight
            log = d.ln()
            low -= weight*Q(log.next_plus())
            high -= weight*Q(log.next_minus())
        log2 = Decimal(2).ln()
        return low/Q(log2.next_plus()), high/Q(log2.next_minus())


def entropy_bounds(t):
    """Bound h2((1-sqrt(t))/2) with an integer square root and outward-rounded logarithms."""
    unit = 2**42
    k = isqrt(t.numerator*unit**2 // t.denominator)
    upper_k = k if Q(k*k, unit**2) == t else k+1
    low = _binary_entropy(Q(unit-upper_k, 2*unit))[0]
    high = _binary_entropy(Q(unit-k, 2*unit))[1]
    return Q(floor(low*10**12), 10**12), Q(ceil(high*10**12), 10**12)


def squared_length(case, z):
    if case == "ladder":
        return (1-z*z)/4
    if case == "flag":
        return (1+z)**2/4
    raise ValueError(f"unknown axial support {case}")


def verified(case, grid):
    """Rational roof bounds in bits. The solver contributes only a proposed slope and indices."""
    if case == "trine":
        # p_j=(1+v_j.n)/3 with a planar unit trine. Sum p_j^2 <= 1/2.
        # Jensen for -log2 bounds all costs below by one. The pole and its
        # two 120-degree rotations have probabilities (1/2,1/2,0), permuted.
        size = grid["size"]
        if size < 3 or size % 3 or grid["orbit_indices"] != [0, size//3, 2*size//3]:
            raise ValueError("the grid must include the complete pole orbit")
        return Q(1), Q(1)

    size = grid["size"]
    mean, slope = Q(grid["mean_z"]), Q(grid["slope"])
    if size < 2 or not -1 <= mean <= 1:
        raise ValueError("bad interval grid or target")
    zs = [Q(2*i, size)-1 for i in range(size+1)]
    intercepts = []
    for left, right in zip(zs, zs[1:]):
        maximum = max(squared_length(case, left), squared_length(case, right))
        if case == "ladder" and left <= 0 <= right:
            maximum = Q(1, 4)
        bound = entropy_bounds(maximum)[0] - max(slope*left, slope*right)
        if case == "flag":
            # H(t) >= 1-t. The flag's 1-t(z)-slope*z is concave, so
            # the lesser endpoint bounds the entire interval.
            polynomial = min(1-squared_length(case, z)-slope*z for z in (left, right))
            bound = max(bound, polynomial)
        intercepts.append(bound)
    lower = min(intercepts) + slope*mean
    ids = grid["latitude_indices"]
    if not ids or len(ids) > 2 or any(i < 0 or i > size for i in ids):
        raise ValueError("invalid grid ensemble")
    left, right = zs[min(ids)], zs[max(ids)]
    if not left <= mean <= right:
        raise ValueError("grid ensemble misses the requested mean")
    w = Q(1) if left == right else (right-mean)/(right-left)
    upper = sum(p*entropy_bounds(squared_length(case, z))[1]
                for p, z in ((w, left), (1-w, right)))
    return lower, upper


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3] / "runs/qubit/qb-formation/formation.json"
    for row in json.loads(path.read_text())["examples"]:
        pair = list(map(str, verified(row["case"], row["grid"])))
        assert pair == row["certified_bits"]
        print(row["case"], *pair)
