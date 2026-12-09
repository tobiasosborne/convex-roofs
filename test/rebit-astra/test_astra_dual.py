"""Do the dual planes, prices and contact ensembles survive hand-solvable and off-grid cases?
Run: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider -q test/rebit-astra
"""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/rebit-astra"))
from astra_dual import COSTS, GRID, TAU, HarmonicCost, circle_bound, directions, solve


def check(cost, m, expected=None):
    solution = solve(cost, m)
    assert np.all((0 <= solution.angles) & (solution.angles < TAU))
    assert np.all(solution.weights >= 1e-9)
    assert solution.weights.sum() == pytest.approx(1, abs=1e-14)
    assert abs(solution.weights @ np.exp(1j * solution.angles) - m) < 2e-9
    assert abs(solution.weights @ cost.value(solution.angles) - solution.value) < 5e-14
    assert solution.lower <= solution.upper
    assert solution.error < 1e-7
    # Off-grid sanity check of the returned, shifted plane.
    probe = TAU * (np.arange(4096) + 0.173) / 4096
    assert np.min(cost.value(probe) - directions(probe) @ solution.plane) >= -1e-13
    if expected is not None:
        assert solution.lower <= expected <= solution.upper
        assert abs(solution.value - expected) <= solution.error
    return solution


@pytest.mark.parametrize("m", [0j, -.24+.53j, .7-.36j, 1j])
def test_constant_and_affine(m):
    check(HarmonicCost(1, [], []), m, 1)
    check(HarmonicCost(-.8, [.21], [-.46]), m, -.8 + .21 * m.real - .46 * m.imag)


@pytest.mark.parametrize("m", [0j, .42-.17j, .99999j, (1 - 1e-8) * np.exp(.31873j),
                               (1 - 1e-15) * np.exp(.31873j)])
def test_squared_coordinate(m):
    check(COSTS["sq"], m, m.real ** 2)


def test_center_faces_and_polygon_edge():
    cubic = check(COSTS["c3"], 0j, -1)
    assert len(cubic.angles) == 3
    np.testing.assert_allclose(cubic.weights, 1 / 3, atol=1e-13)
    for m in [.5 + .21j, .5 + 0j]:
        check(COSTS["c3"], m, -1)
    quartic = check(COSTS["c4"], 0j, -1)
    np.testing.assert_allclose(np.cos(4 * quartic.angles), -1, atol=1e-12)


@pytest.mark.parametrize("m", [-.88, 1j, .8j, .4+.8j])
def test_entropy_including_singular_angles(m):
    # For |Im m| = 4/5, the two probabilities are 1/5 and 4/5.
    expected = 0 if np.imag(m) == 0 else (1 if np.imag(m) == 1 else np.log2(5) - 8/5)
    check(COSTS["ent"], m, expected)


def test_rotated_quadratic_and_vanishing_quadratic_term():
    alpha, m = .617, .314-.231j
    for amplitude in [1.0, 1e-12]:
        cost = HarmonicCost(.5 * amplitude, [.11, .5 * amplitude * np.cos(2 * alpha)],
                            [-.74, .5 * amplitude * np.sin(2 * alpha)])
        expected = .11 * m.real - .74 * m.imag + amplitude * (m * np.exp(-1j*alpha)).real ** 2
        check(cost, m, expected)


def test_quartic_order_contact_in_a_rotated_coordinate():
    alpha = .347
    # cos^4(theta-alpha) has quartic-order contact with zero at both minima.
    c = [0, .5 * np.cos(2 * alpha), 0, .125 * np.cos(4 * alpha)]
    s = [0, .5 * np.sin(2 * alpha), 0, .125 * np.sin(4 * alpha)]
    cost = HarmonicCost(.375, c, s)
    for m in [0j, .37j * np.exp(1j * alpha), .43-.28j]:
        check(cost, m, (m * np.exp(-1j * alpha)).real ** 4)


def test_entropy_derivative_at_a_pole():
    theta = np.array([0.0, 1e-200, -1e-200])
    assert np.isfinite(COSTS["ent"].derivative(theta)).all()
    assert abs(COSTS["ent"].derivative(theta)).max() < 1e-190


def test_interval_check_finds_violation_between_sampled_angles():
    alpha = np.pi / GRID
    # Positive on the initial grid yet negative at alpha. Input uses an actual circle cost.
    cost = HarmonicCost(1 - 1e-4, [-np.cos(alpha)], [-np.sin(alpha)])
    assert np.min(cost.value(TAU * np.arange(GRID) / GRID)) > 0
    plane = np.zeros(3)
    lower, cut = circle_bound(cost, plane, -5e-5)
    assert lower is None and cost.value(cut) < -5e-5


def test_random_quartics_rotate_and_add_affine():
    rng = np.random.default_rng(42)
    for _ in range(8):
        cosine, sine = rng.normal(size=(2, 4))
        cost = HarmonicCost(-.3, cosine, sine)
        phi = rng.uniform(-np.pi, np.pi)
        m = rng.uniform(.03, .99) * np.exp(1j * rng.uniform(0, TAU))
        first = check(cost, m)
        phase = np.arange(1, 5) * phi
        # The second cost at theta+phi is the first cost at theta, plus an affine term.
        c = cosine * np.cos(phase) - sine * np.sin(phase)
        s = cosine * np.sin(phase) + sine * np.cos(phase)
        c[0] += .2
        s[0] -= .7
        rotated = m * np.exp(1j * phi)
        offset = 1.1 + .2 * rotated.real - .7 * rotated.imag
        second = check(HarmonicCost(.8, c, s), rotated)
        assert abs(second.value - first.value - offset) <= first.error + second.error


@pytest.mark.parametrize("m", [1.00001, -1.2j, np.nan, np.inf])
def test_invalid_mean(m):
    with pytest.raises(ValueError, match="closed unit disc"):
        solve(COSTS["sq"], m)


def test_invalid_cost():
    with pytest.raises(ValueError):
        HarmonicCost(0, [1, 0], [1])
    with pytest.raises(ValueError):
        HarmonicCost(0, [np.inf], [1])
    with pytest.raises(ValueError):
        solve("missing", 0j)
