"""Which Schur yields fit in two columns, for one through four particles?
Run from any directory:
  /home/tobias/Projects/convex-roofs/bin/light -- /home/tobias/Projects/convex-roofs/.venv/bin/python -B /home/tobias/Projects/convex-roofs/src/mc-bosons/check.py
All inputs are exact. Levels are coefficients of log2(2), log2(3), per row.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from math import comb, factorial, prod, isqrt
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def dimensions(modes, particles):
    if modes < 1 or particles < 1:
        raise ValueError("positive mode and particle counts required")
    return [comb(particles + modes**2 - 1, particles),
            comb(particles + modes - 1, particles)**2]


def cycle_lengths(perm):
    seen = set()
    parts = []
    for i in range(len(perm)):
        if i in seen:
            continue
        length = 0
        while i not in seen:
            seen.add(i)
            i = perm[i]
            length += 1
        parts.append(length)
    return parts


def characters(perm):
    """Traces on constants, the standard representation and small companions."""
    n = len(perm)
    if n not in range(1, 5) or sorted(perm) != list(range(n)):
        raise ValueError("expected a permutation on 1 to 4 letters")
    rows = {str(n): 1}
    if n == 1:
        return rows
    sign = (-1)**(n - len(cycle_lengths(perm)))
    rows["1"*n] = sign
    if n >= 3:
        standard = sum(i == j for i, j in enumerate(perm)) - 1
        rows[str(n-1) + "1"] = standard
    if n == 4:
        rows["211"] = sign * standard
        fixed = 0
        for other in (1, 2, 3):
            block = {0, other}
            image = {perm[i] for i in block}
            fixed += (image == block or not (image & block))
        rows["22"] = fixed - 1
    return rows


def small_level(n, weights):
    weights = tuple(map(Q, weights))
    if any(w < 0 for w in weights) or sum(weights) != 1:
        raise ValueError("a spectrum must be a probability vector")
    dims = characters(tuple(range(n)))
    masses = Counter()
    for perm in permutations(range(n)):
        trace = prod(sum(w**length for w in weights)
                     for length in cycle_lengths(perm))
        for label, char in characters(perm).items():
            f = dims[label]
            masses[f] += trace * char * f / factorial(n)
    return [str(Q(masses[f]) / n) for f in (2, 3)]


def blocks(n):
    dims = characters(tuple(range(n)))
    chars = [characters(perm) for perm in permutations(range(n))]
    blocks = []
    for a, b, joint in product(dims, repeat=3):
        if len(a) > 2 or len(b) > 2:
            continue
        total = sum(row[a]*row[b]*row[joint] for row in chars)
        g, rem = divmod(total, factorial(n))
        assert not rem and g >= 0
        if g:
            ratio = Q(dims[a]*dims[b], dims[joint])
            blocks.append([a, b, joint, g, str(ratio)])
    return blocks


def house_costs(n):
    """Exact diagonal costs in both occupation bases, for every house target."""
    dims = characters(tuple(range(n)))
    perms = list(permutations(range(n)))
    full = {}
    for counts in product(range(n+1), repeat=4):
        if sum(counts) != n:
            continue
        word = [a for a, count in enumerate(counts) for _ in range(count)]
        reading = Counter()
        for perm in perms:
            if any(word[i] != word[j] for i,j in enumerate(perm)):
                continue
            for label, char in characters(perm).items():
                f = dims[label]
                reading[f] += Q(f*char, n*factorial(n))
        full[counts] = [Q(reading[f]) for f in (2,3)]
    columns = []
    for u,v in product(range(n+1), repeat=2):
        total = [Q(0), Q(0)]
        for h in range(max(0,u+v-n), min(u,v)+1):
            weight = Q(comb(u,h)*comb(n-u,v-h), comb(n,v))
            entry = full[n-u-v+h, v-h, u-h, h]
            for k,value in enumerate(entry):
                total[k] += weight*value
        columns.append([[u,v], list(map(str,total))])
    return {"whole_counts_00_01_10_11": [[counts,list(map(str,vals))] for counts,vals in full.items()],
            "column_counts_of_ones": columns}


def wedge(n, d):
    if n not in range(1, 5) or d < 2*n:
        raise ValueError("the small alternating calculation needs 1 <= N <= 4 and d >= 2N")
    # Uniform mixture of alternating unit tensors on 2N-subsets.
    counts = Counter(pair for subset in combinations(range(d), 2*n)
                     for pair in combinations(subset, 2))
    masses = {Q(value, comb(d, 2*n)*comb(2*n, 2)) for value in counts.values()}
    assert len(masses) == 1 and len(counts) == comb(d, 2)
    dims = characters(tuple(range(n)))
    # Evaluate each type projector on the alternating tensor. Permuting
    # Alice's slots contributes sign once per column on which it acts.
    def detected_dimension(columns):
        hits = Counter()
        for perm in permutations(range(n)):
            sign = (-1)**(n-len(cycle_lengths(perm)))
            for label, char in characters(perm).items():
                hits[label] += dims[label]*char*sign**columns
        assert sorted(v for v in hits.values() if v) == [factorial(n)]
        return dims[next(label for label, count in hits.items() if count)]
    local = detected_dimension(1)
    joint = detected_dimension(2)
    level = [str(Q(int(joint == f), n)) for f in (2, 3)]
    return {"rung_weight_per_antisymmetric_pair": str(masses.pop()),
            "reader_ratio_site_over_joint": str(Q(local**2, joint)),
            "whole": level, "columns": level,
            "sum": [str(Q(2*int(local == f), n)) for f in (2, 3)]}


def root_bounds(x, scale=10**14):
    """Outward rational square root bounds (also work when x is a square)."""
    t = isqrt(x.numerator * scale**2 // x.denominator)
    return Q(t, scale), Q(t+1, scale)


FULL_WEIGHTS = [Q(1, 16), Q(3, 8), Q(3, 8), Q(3, 16)]
SITE_WEIGHTS = [Q(1, 16), Q(3, 8), Q(9, 16)]


def full_populations(y):
    return [Q(1, 4)+y, Q(3, 4)-2*y, 2*y-Q(3, 16), Q(3, 16)-y]


def derivative_sign(y):
    lower = upper = 0
    for slope, weight, population in zip((1, -2, 2, -1), FULL_WEIGHTS, full_populations(y)):
        lo, hi = root_bounds(weight/population)
        lo, hi = sorted((slope*lo, slope*hi))
        lower += lo
        upper += hi
    if lower > 0:
        return 1
    if upper < 0:
        return -1
    raise ArithmeticError("increase square-root precision to isolate the derivative")


def mixed():
    # Order: neither even count positive, only one positive, both positive
    # (split at one or two double minuses in the full space).
    lo, hi = Q(14977, 100000), Q(14978, 100000)
    assert derivative_sign(lo) == 1 and derivative_sign(hi) == -1
    for _ in range(20):
        mid = (lo+hi)/2
        if derivative_sign(mid) > 0:
            lo = mid
        else:
            hi = mid
    out = {"x": "1/2", "z": "0", "N": 3, "full_root_bracket": list(map(str, (lo, hi)))}
    site = [Q(25, 64), Q(30, 64), Q(9, 64)]
    for name, w, left, right in (
        ("whole", FULL_WEIGHTS, full_populations(lo), full_populations(hi)),
        ("columns", SITE_WEIGHTS, site, site),
    ):
        p_lo = list(map(min, left, right))
        p_hi = list(map(max, left, right))
        h_lo = sum(root_bounds(a*b)[0] for a, b in zip(w, p_lo))
        h_hi = sum(root_bounds(a*b)[1] for a, b in zip(w, p_hi))
        ratios_lo = [root_bounds(a/b)[0] for a, b in zip(w, p_hi)]
        ratios_hi = [root_bounds(a/b)[1] for a, b in zip(w, p_lo)]
        assert ratios_lo[1] > ratios_hi[0]
        assert ratios_lo[2]-2*ratios_hi[1]+ratios_lo[0] > 0
        scale = 10**8
        low = Q((Q(2, 9)*(1-h_hi**2)*scale).__floor__(), scale)
        high = Q((Q(2, 9)*(1-h_lo**2)*scale).__ceil__(), scale)
        out[name+"_level_bracket"] = list(map(str, (low, high)))
    # Twice the one-site formula in bo-formation at s=1/2.
    s = Q(out["x"])
    rational = 2*(1+s)
    radicand = 4*(1-s)*(1+3*s)
    out["sum_exact"] = f"({rational}-sqrt({radicand}))/12"
    return out


def main():
    report = {"question": __doc__.splitlines()[0], "command": __doc__.splitlines()[2].strip(),
              "commit": subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True).strip(),
              "arithmetic": "exact rational or stated algebraic root, deterministic, no seed or tolerance",
              "n": 2, "dimension_order": ["whole rows", "independent columns"],
              "coefficient_order": ["log2(2)", "log2(3)"], "particle_counts": {}}
    for n in range(1, 5):
        house = {}
        for t in (Q(1, 2), Q(1, 5)):
            weights = [t, 1-t]
            pair = small_level(n, [u*v for u,v in product(weights, repeat=2)])
            local_sum = [str(2*Q(v)) for v in small_level(n, weights)]
            house[str(t)] = {"whole": pair, "columns": pair, "sum": local_sum}
        diagonal = small_level(n, [1])
        report["particle_counts"][n] = {
            "house_ambient_dimensions": dimensions(2, n), "pure_support_dimensions": dimensions(1, n),
            "wedge8_dimensions": dimensions(comb(8, 2), n), "house_pure_schmidt_weight": house,
            "house_joint_diagonal_in_occupation_bases": house_costs(n),
            "house_x_zero_all_z": {"whole": diagonal, "columns": diagonal,
                                   "sum": [str(2*Q(v)) for v in diagonal]},
            "wedge8": wedge(n, 8), "operator_blocks_a_b_joint_g_dimension_ratio": blocks(n)}
    report["mixed_house_example"] = mixed()
    path = ROOT / "runs/mc-bosons/exact.json"
    path.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
