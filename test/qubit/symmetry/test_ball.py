"""Do the push, the chart, the quadratic roof and the domain checks of src/qubit/symmetry/ball.py hold?
Command from the repository root:
  bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/symmetry
"""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src/qubit/symmetry"))
import ball  # noqa: E402

rng = np.random.default_rng(3)


def unit(v):
    return v / np.linalg.norm(v)


def test_refusals():
    with pytest.raises(ValueError):
        ball.push(np.array([[1, 2], [2, 4]]), np.zeros(3))  # singular
    with pytest.raises(ValueError):
        ball.state(np.array([0.9, 0.9, 0.0]))  # outside the ball
    with pytest.raises(ValueError):
        ball.vector(np.array([0.5, 0.0, 0.0]))  # not on the sphere
    with pytest.raises(ValueError):
        ball.to_poles(np.array([0, 0, 1.0]), np.array([0, 0, 1.0]))  # equal points
    with pytest.raises(ValueError):
        ball.boost(np.array([0, 0, 1.0]))  # boundary


def test_exact_small_cases():
    # X swaps the poles; diag(2, 1) slides the centre to z = 3/5
    assert np.allclose(ball.push(ball.X, np.array([0, 0, 1.0])), [0, 0, -1])
    assert np.allclose(ball.push(np.diag([2.0, 1.0]), np.zeros(3)), [0, 0, 3 / 5])
    assert np.isclose(ball.trace_factor(np.diag([2.0, 1.0]), np.zeros(3)), 5 / 2)
    # the chart: north pole 0, equator point (1,0,0) -> 1, and the Moebius map of diag(1, 2) doubles it
    assert ball.chart(np.array([0, 0, 1.0])) == 0
    assert np.isclose(ball.chart(np.array([1.0, 0, 0])), 1)
    assert np.isclose(ball.mobius(np.diag([1.0, 2.0]), 1.0), 2.0)


def test_quadratic_roof_law():
    for _ in range(20):
        a, b, Q = rng.normal(), rng.normal(size=3), rng.normal(size=(3, 3))
        r = unit(rng.normal(size=3)) * rng.uniform(0, 0.9)
        val, pts, wts = ball.quadratic_roof(a, b, Q, r)
        f = ball.quadratic_cost(a, b, Q)
        assert np.allclose(np.linalg.norm(pts, axis=1), 1)
        assert np.allclose(wts @ pts, r)
        assert np.isclose(wts @ f(pts), val)


def test_covariance_on_a_small_grid():
    grid = ball.fibonacci_sphere(600)
    A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    a, b, Q = 0.3, rng.normal(size=3), rng.normal(size=(3, 3))
    f = ball.quadratic_cost(a, b, Q)
    r = np.array([0.2, -0.1, 0.3])
    s = ball.push(A, r)
    Rf, pts, wts = ball.quadratic_roof(a, b, Q, s)
    g = ball.transformed_cost(A, f)
    bp, bw = ball.pull_back_law(A, pts, wts, s)
    allp = np.vstack([grid, bp / np.linalg.norm(bp, axis=1, keepdims=True)])
    lp, _ = ball.lp_roof(allp, g(allp), r)
    assert abs(lp - ball.trace_factor(A, r) * Rf) < 1e-8


def test_vdd_concurrence_law():
    U, _ = np.linalg.qr(rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2)))
    rho = U @ ball.state(np.array([0.1, 0.4, -0.2])) @ U.conj().T
    A, B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)), rng.normal(size=(2, 2))
    K = np.kron(A, B)
    t = np.trace(K.conj().T @ K @ rho).real
    lhs = ball.wootters_concurrence(K @ rho @ K.conj().T / t)
    rhs = abs(np.linalg.det(A) * np.linalg.det(B)) * ball.wootters_concurrence(rho) / t
    assert abs(lhs - rhs) < 1e-6
