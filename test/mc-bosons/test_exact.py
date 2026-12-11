"""Independently verify the stored two-site levels, ranks, and mixed-state certificate.
Run in the repository:
  bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-bosons
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product, combinations
from math import comb, factorial, prod
from pathlib import Path
import json

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
REPORT = json.loads((ROOT / "runs/mc-bosons/exact.json").read_text())


def parts(n, largest=None):
    if n == 0:
        yield ()
        return
    for i in range(1, min(n, largest or n)+1):
        for rest in parts(n-i, i):
            yield (i, *rest)


def cycles(p):
    groups = []
    remaining = set(range(len(p)))
    while remaining:
        group = [remaining.pop()]
        j = p[group[0]]
        while j in remaining:
            remaining.remove(j)
            group.append(j)
            j = p[j]
        groups.append(len(group))
    return tuple(sorted(groups))


@cache
def trace_irrep(shape, sizes):
    # Coefficient in Vandermonde times the product of power sums.
    # This extracts the character from Christandl--Mitchison (15), (18).
    d = len(shape)
    target = tuple(a+d-1-i for i, a in enumerate(shape))
    trace = 0
    for powers in permutations(range(d-1, -1, -1)):
        sign = (-1)**sum(powers[i]<powers[j] for i,j in combinations(range(d),2))
        for letters in product(range(d), repeat=len(sizes)):
            result = list(powers)
            for letter, length in zip(letters, sizes):
                result[letter] += length
            if tuple(result) == target:
                trace += sign
    return trace


def orbit_dimension(n, d):
    return sum(d**len(cycles(p)) for p in permutations(range(n))) // factorial(n)


@pytest.mark.parametrize("n", range(1, 5))
def test_dimensions_and_active_blocks(n):
    data = REPORT["particle_counts"][str(n)]
    perms = list(permutations(range(n)))
    for field, d in (("house_ambient_dimensions", 2), ("pure_support_dimensions", 1),
                     ("wedge8_dimensions", 28)):
        assert data[field] == [orbit_dimension(n, d*d), orbit_dimension(n, d)**2]

    # Count the actual joint projector rank on (qubit x qubit)^N by tracing
    # local type projectors against a simultaneous permutation on both sites.
    seen = []
    shapes = list(parts(n))
    types = {p: cycles(p) for p in perms}
    dim = {s: trace_irrep(s, (1,)*n) for s in shapes}
    site = {}
    for shape in shapes:
        if len(shape) > 2:
            continue
        def local_trace(p):
            ans = sum(trace_irrep(shape, types[h]) *
                      2**len(cycles(tuple(h[j] for j in p))) for h in perms)
            return Q(dim[shape]*ans, factorial(n))
        site[shape] = {p: local_trace(p) for p in perms}
    identity = tuple(range(n))
    for a,b in product(site, repeat=2):
        for joint in shapes:
            rank = sum(site[a][p]*site[b][p]*trace_irrep(joint, types[p]) for p in perms)
            rank *= Q(dim[joint], factorial(n))
            assert rank.denominator == 1
            if not rank:
                continue
            mult = rank * dim[a]*dim[b] / (site[a][identity]*site[b][identity]*dim[joint])
            ratio = Q(dim[a]*dim[b], dim[joint])
            assert mult.denominator == 1 and ratio >= 1
            names = ["".join(map(str, s)) for s in (a,b,joint)]
            seen.append([*names, int(mult), str(ratio)])
    assert sorted(seen) == sorted(data["operator_blocks_a_b_joint_g_dimension_ratio"])


def word_yield(n, spectrum):
    perms = list(permutations(range(n)))
    # Diagonal entries on labelled words. Only permutations fixing the
    # particular word contribute to the projector trace against that word.
    types = {p:cycles(p) for p in perms}
    answer = Counter()
    for word in product(range(len(spectrum)), repeat=n):
        weight = prod(spectrum[i] for i in word)
        fixes = [p for p in perms if tuple(word[j] for j in p) == word]
        for s in parts(n):
            f = trace_irrep(s, (1,)*n)
            answer[f] += weight*Q(f*sum(trace_irrep(s, types[p]) for p in fixes),
                                  n*factorial(n))
    assert sum(answer.values()) == Q(1,n)
    return [answer[2], answer[3]]


@pytest.mark.parametrize("n", range(1, 5))
def test_circle_and_antisymmetric_levels(n):
    data = REPORT["particle_counts"][str(n)]
    for name, levels in data["house_pure_schmidt_weight"].items():
        t = Q(name)
        local = [t, 1-t]
        joint = word_yield(n, [u*v for u,v in product(local, repeat=2)])
        assert list(map(Q,levels["whole"])) == list(map(Q,levels["columns"])) == joint
        assert list(map(Q,levels["sum"])) == [2*v for v in word_yield(n,local)]

    diag = word_yield(n, [Q(1)])
    assert all(list(map(Q,v)) == diag == [0,0] for v in data["house_x_zero_all_z"].values())
    wedge = data["wedge8"]
    # Partial trace of the uniform projector on normalized alternating words:
    # each m-1 subset comes from d-m+1 extensions, each contributing 1/m.
    weight = Q(1, comb(8, 2*n))
    for m in range(2*n, 2, -1):
        weight *= Q(8-m+1, m)
    assert Q(wedge["rung_weight_per_antisymmetric_pair"]) == weight == Q(1,28)
    for p in permutations(range(n)):
        single_slots = tuple(it for i in range(n) for it in (2*p[i], 2*i+1))
        pair_slots = tuple(it for i in p for it in (2*i, 2*i+1))
        odd = lambda pi: (len(pi)-len(cycles(pi))) % 2
        assert odd(pair_slots) == 0 and odd(single_slots) == odd(p)
    # Sign at one column, sign squared on simultaneous permutations, both rank one.
    assert trace_irrep((1,)*n, (1,)*n) == trace_irrep((n,), (1,)*n) == 1
    assert Q(wedge["reader_ratio_site_over_joint"]) == 1
    for key in ("whole", "columns", "sum"):
        assert list(map(Q,wedge[key])) == [0,0]


@pytest.mark.parametrize("n", range(1,5))
def test_occupation_costs_by_labelled_words(n):
    matrices = REPORT["particle_counts"][str(n)]["house_joint_diagonal_in_occupation_bases"]
    full = {tuple(key):list(map(Q, costs)) for key,costs in matrices["whole_counts_00_01_10_11"]}
    columns = {tuple(key):list(map(Q,costs)) for key,costs in matrices["column_counts_of_ones"]}
    labelled = defaultdict(list)
    labels = list(parts(n))
    for word in product(range(4), repeat=n):
        fixed = [cycles(p) for p in permutations(range(n)) if tuple(word[i] for i in p)==word]
        reading = Counter()
        for label in labels:
            f = trace_irrep(label, (1,)*n)
            reading[f] += Q(f*sum(trace_irrep(label,c) for c in fixed), n*factorial(n))
        value = [reading[2],reading[3]]
        assert value == full[tuple(word.count(a) for a in range(4))]
        labelled[sum(a//2 for a in word),sum(a%2 for a in word)].append(value)
    for key, values in labelled.items():
        assert columns[key] == [Q(sum(items),len(values)) for items in zip(*values)]


def sqrt_lower(x):
    """Dyadic outward rounding by rational bisection, independent of generator."""
    a,b = Q(0), Q(1)
    assert a <= x <= b
    for _ in range(75):
        c = (a+b)/2
        if c*c <= x:
            a = c
        else:
            b = c
    return a


@pytest.mark.parametrize("space", ("whole", "columns"))
def test_mixed_primal_dual(space):
    # Build the X words themselves, with exact quantum-number expectation
    # under the relevant row/column permutations. Direct dual feasible vector
    # and direct primal state bound the true optimum from opposite sides.
    data = REPORT["mixed_house_example"]
    target = (Q(1,2), Q(1,16))
    groups = defaultdict(list)
    for w in product((0,1), repeat=6):
        i,j = w[:3],w[3:]
        u,v = sum(i),sum(j)
        two = Q(sum(a*b for a,b in zip(i,j)),3) if space=="whole" else Q(u*v,9)
        groups[u%2,v%2].append((Q(u+v,3), two))

    # The scale is determined by the worst of all four parity blocks.
    raw = (33931114,66552292,102972269) if space=="whole" else (34270509,63541019,117811545)
    a,b,c = [Q(k,10**8) for k in raw]
    diagonal = lambda point: a+b*point[0]+c*point[1]
    normalise = max(sum(1/diagonal(pt) for pt in wordgroup)/16 for wordgroup in groups.values())
    cost_lower = Q(2,9)*(1-normalise*diagonal(target))

    counts = Counter(groups[0,0])
    points = sorted(counts)
    # Linear constraints on the pure state's squared amplitudes. Fix the one
    # free population at a rational value close to the exact full-space root.
    equations = [[1]*len(points), [u for u,v in points], [v for u,v in points]]
    rhs = [1, *target]
    if space == "whole":
        equations.append([1,0,0,0])
        rhs.append(Q(1,4)+Q(149774777,10**9))
    weights = [Q(p) for p in sp.Matrix(equations).inv()*sp.Matrix(rhs)]
    assert min(weights) > 0
    overlap = sum(sqrt_lower(p*Q(counts[pt],16)) for p,pt in zip(weights,points))
    cost_upper = Q(2,9)*(1-overlap**2)
    lo,hi = map(Q,data[space+"_level_bracket"])
    assert lo <= cost_lower <= cost_upper <= hi
    assert Q(data["whole_level_bracket"][1]) < Q(data["columns_level_bracket"][0])
    boundary = 3-12*Q(data["columns_level_bracket"][1])
    assert boundary > 0 and 5 < boundary**2
    assert data["sum_exact"] == "(3-sqrt(5))/12"


def test_last_particles_and_product_mean():
    # Two equal letters per column. Contract the discarded row either
    # against each computational basis vector (partial trace) or against ++.
    coefficients = sp.diag(1,1,1,-1)/2
    kept = coefficients * coefficients.T
    assert kept == sp.kronecker_product(sp.eye(2)/2, sp.eye(2)/2)
    amplitudes = (coefficients * sp.ones(4,1)/2).reshape(2,2)
    assert amplitudes.det() != 0


def test_full_root_isolation():
    # Bound the sign of the algebraic equation at the reported rational
    # endpoints, using dyadic bisection independent of the integer-sqrt run.
    def sign_at(y):
        population = [Q(1,4)+y, Q(3,4)-2*y, 2*y-Q(3,16), Q(3,16)-y]
        slopes = [1,-2,2,-1]
        weights = [Q(1,16), Q(6,16), Q(6,16), Q(3,16)]
        lower = upper = 0
        for w,p,slope in zip(weights,population,slopes):
            floor = 4*sqrt_lower(w/(16*p))
            lo,hi = sorted([slope*floor, slope*(floor+Q(4,2**75))])
            lower += lo
            upper += hi
        assert lower*upper > 0
        return lower > 0
    left,right = map(Q, REPORT["mixed_house_example"]["full_root_bracket"])
    assert left < right and sign_at(left) and not sign_at(right)


def test_rejected_domains():
    # Only this contract test loads the generator. The independent checks above
    # take the persisted result as their sole input from it.
    spec = spec_from_file_location("small_yields", ROOT/"src/mc-bosons/check.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    for call,args in ((module.characters,((0,0),)), (module.characters,(tuple(range(5)),)),
                      (module.wedge,(4,7)), (module.small_level,(3,[Q(-1),Q(2)])),
                      (module.dimensions,(0,3))):
        with pytest.raises(ValueError):
            call(*args)
