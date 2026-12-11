"""Compare the saved numbers with independent exact finite calculations.
From /home/tobias/Projects/convex-roofs run:
bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-meanfield
"""

from fractions import Fraction
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
REPORT = json.loads((ROOT / "runs/mc-meanfield/checks.json").read_text())


def test_complete_graph_spectrum():
    for row in REPORT["pair_ZZ"]:
        n = row["sites"]
        measured = Fraction(row["ground_energy_density"])
        assert measured == -Fraction(1, n - 1 if n % 2 == 0 else n)
        assert 0 < Fraction(row["product_minimum"]) - measured <= Fraction(row["full_trace_norm_bound"])
        if n <= 8:
            edge_sums = [
                sum(a * b for a, b in combinations(spins, 2))
                for spins in product((-1, 1), repeat=n)
            ]
            assert Fraction(min(edge_sums), n * (n - 1) // 2) == measured


def test_code_parameters():
    for row in REPORT["binary_ladders"]:
        m, n = row["variables"], row["sites"]
        assert n == 2**m
        assert row["code_size"] == 2 ** (n // 2)
        assert row["minimum_nonzero_weight"] == 2 ** ((m + 1) // 2)
        assert row["largest_guaranteed_product_marginal"] == row["minimum_nonzero_weight"] - 1
        assert row["alice_entropy_bits"] == row["total_correlation_bits"] == n // 2


def test_all_small_marginals_and_both_alice_entropies():
    # Build the eight-letter code independently as evaluations of affine functions.
    n = 8
    code = {
        sum(((offset + (slope & site).bit_count()) % 2) << site for site in range(n))
        for slope in range(n) for offset in (0, 1)
    }
    # Values at zero and the three single-coordinate points specify an affine function.
    parity_mask = sum(1 << j for j in (3, 5, 6, 7))
    code_signs = [int(x in code) for x in range(2**n)]
    flat_signs = [
        sum(
            (-1) ** ((x & y & parity_mask).bit_count())
            for y in code if (x ^ y) & ~parity_mask == 0
        )
        for x in range(2**n)
    ]
    assert {abs(a) for a in flat_signs} == {1}
    for amplitudes, entropy in [(code_signs, 4), (flat_signs, 8)]:
        norm_squared = sum(a * a for a in amplitudes)
        assert norm_squared == 2**entropy
        # The full logical reduced matrix, including off-diagonals, from integer amplitudes.
        for k in (1, 2, 3):
            for sites in combinations(range(n), k):
                mask = sum(1 << s for s in sites)
                outside = [i for i in range(2**n) if i & mask == 0]
                inside = [i for i in range(2**n) if i & ~mask == 0]
                for i, j in product(inside, repeat=2):
                    entry = sum(amplitudes[b | i] * amplitudes[b | j] for b in outside)
                    assert 2**k * entry == (norm_squared if i == j else 0)


def test_solver_domain():
    spec = importlib.util.spec_from_file_location("mc_checks", ROOT / "src/mc-meanfield/check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for invalid in (1, 2.5, True):
        with pytest.raises(ValueError):
            mod.pair_check(invalid)
    for invalid in (2, 7, 3.0):
        with pytest.raises(ValueError):
            mod.code_check(invalid)


def test_bell_insertion_and_conversion_constants():
    # Normalised Bell projector on two qubits. Use exact arithmetic independently
    # of the solver to test the filter signs, the missing mass and the contact term.
    from sympy import Matrix, Rational, eye, kronecker_product, zeros

    bell = Matrix([1, 0, 0, 1])
    projector = bell * bell.T / 2
    contact = Matrix([[2, 1], [1, 3]])
    basis = [eye(2)[:, j] for j in range(2)]
    planes = [contact + eye(2) - v * v.T for v in basis]
    a = Rational(1, 3)
    K = eye(4) - a * projector
    recovered = zeros(4)
    cross = 0
    for i, j in product(range(2), repeat=2):
        u = kronecker_product(basis[i], basis[j])
        Q = kronecker_product(planes[i], eye(2)) + kronecker_product(eye(2), planes[j])
        recovered += (K * u) * (K * u).T / 4
        cross += (u.T * Q * projector * u)[0] / 4
    recovered += (2 * a - a**2) * projector / 4
    assert recovered == eye(4) / 4
    assert cross == contact.trace() / 4

    # Equation (4.19) of Shou--Gorshkov, and a rational lower comparison for g0/2.
    q = 2**32
    assert 3 * 272 * 350 * q * (q - 1) - 2 == 5268390106224805281791998
    assert Rational(388, 2**128) < Rational(3, 2**35)
