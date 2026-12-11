"""Do the preparations and reported costs agree with direct partial traces?
From the repository root: bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-ladder
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/mc-ladder"))
import ladder


def ent(rho):
    eigenvalues = np.linalg.eigvalsh(rho)
    positive = eigenvalues[eigenvalues > 0]
    return -positive @ np.log2(positive)


@pytest.mark.parametrize("s", [0, .6, 1])
@pytest.mark.parametrize("n", [2, 3])
def test_house(s, n):
    rho = np.array([[1, s], [s, 1]]) / 2
    target = np.kron(rho, rho)
    if n == 3:
        target = np.kron(target, rho)
    p = (1 + np.sqrt(1 - s*s)) / 2
    minimum = n * ent(np.diag([p, 1-p]))
    for angle in (0, np.pi/7, np.pi/4) if n == 2 else (0,):
        cols = ladder.rotate_middle(s, angle) if n == 2 else ladder.product_columns(s, n)
        np.testing.assert_allclose(cols @ cols.T, target, atol=1e-13)
        obs = ladder.house_observables(cols)
        block = onsite = 0.0
        for col in cols.T:
            mass = col @ col
            if mass < 1e-25:
                continue
            # Explicit physical coefficient matrix, then trace all B's.
            matrix = np.diag(col) / np.sqrt(mass)
            reduced = matrix @ matrix.T
            block += mass * ent(reduced)
            tensor = reduced.reshape([2] * (2*n))
            for j in range(n):
                rest = [k for k in range(n) if k != j]
                order = [j, *rest, n+j, *(n+k for k in rest)]
                one = tensor.transpose(order).reshape(2, 2**(n-1), 2, 2**(n-1))
                onsite += mass * ent(one.trace(axis1=1, axis2=3))
        np.testing.assert_allclose([obs["cost"], obs["free"], obs["correlation"]],
                                   [block, onsite, onsite - block], atol=1e-12)
        assert block >= minimum - 1e-12
        if angle == 0:
            assert block == pytest.approx(minimum, abs=1e-12)
        if n == 2 and s == 0 and angle == np.pi/4:
            assert block == pytest.approx(.5)
        if 0 < angle <= np.pi/4 and s < 1:
            assert abs(np.linalg.det(cols[:, 1].reshape(2, 2))) > 1e-6


def test_full_bell_orbit_and_gradient():
    angles = np.random.default_rng(42).normal(size=15)
    atom = ladder.phase_atom(angles)
    matrix = sum(a * b for a, b in zip(atom, ladder.BELL_PAIRS))
    cost, grad = ladder.phase_objective(angles)
    direct = ent(matrix @ matrix.conj().T)
    assert cost == pytest.approx(direct, abs=1e-12)
    for k in range(15):
        step = 1e-6 * np.eye(15)[k]
        approx = (ladder.phase_objective(angles+step)[0] - ladder.phase_objective(angles-step)[0]) / 2e-6
        assert grad[k] == pytest.approx(approx, abs=2e-8)
    basis = ladder.BELL_PAIRS.reshape(16, 16)
    target = (basis.T * np.outer(ladder.BELL_WEIGHTS, ladder.BELL_WEIGHTS).ravel()) @ basis.conj()
    orbit_mean = np.zeros_like(target)
    for a, b in itertools.product(ladder.PAULIS, repeat=2):
        ab = np.kron(a, b)
        member = ab @ matrix @ ab.conj().T
        assert ent(member @ member.conj().T) == pytest.approx(direct, abs=1e-12)
        orbit_mean += np.outer(member.ravel(), member.ravel().conj()) / 16
    np.testing.assert_allclose(orbit_mean, target, atol=1e-13)


def test_search_against_analytic_cost_and_record():
    record = json.loads((ROOT / "runs/mc-ladder/examples.json").read_text())
    actual = ladder.bell_search()
    # q=(1+sqrt(1-.8^2))/2=4/5 exactly for these rational Bell weights.
    exact_target = -2 * (.8 * np.log2(.8) + .2 * np.log2(.2))
    assert abs(actual["best"] - exact_target) < 1e-10
    assert all(abs(row["cost"] - exact_target) < 1e-10 for row in actual["runs"])
    for new, old in zip(actual["runs"], record["bell_diagonal"]["runs"], strict=True):
        assert abs(new["cost"] - old["cost"]) < 1e-10
        assert new["cost"] >= exact_target - 1e-10
    assert abs(record["house"]["three_copies"]["cost"] - 3 * ent(np.diag([.9, .1]))) < 1e-12
    np.testing.assert_allclose([record["fair_bit"]["swap"][key] for key in ("free", "correlation", "cost")],
                               [1, .5, .5], atol=1e-12)
    assert record["fair_bit"]["ordered"]["cost"] == 0
    for row in record["house"]["rows"]:
        angle = row["angle_over_pi"] * np.pi
        obs = ladder.house_observables(ladder.rotate_middle(record["house"]["s"], angle))
        for key in obs:
            assert abs(row[key] - obs[key]) < 1e-12


@pytest.mark.parametrize("call", [
    lambda: ladder.product_columns(np.nan, 2), lambda: ladder.product_columns(-.1, 2),
    lambda: ladder.product_columns(1.1, 3), lambda: ladder.product_columns(.5, 4),
    lambda: ladder.rotate_middle(.5, np.inf), lambda: ladder.rotate_middle(.5, np.pi/3),
    lambda: ladder.phase_atom([0]*14), lambda: ladder.phase_atom([np.inf]*15),
    lambda: ladder.house_observables(0), lambda: ladder.house_observables(np.eye(3)), lambda: ladder.house_observables(np.eye(4)),
])
def test_refusals(call):
    with pytest.raises(ValueError):
        call()
