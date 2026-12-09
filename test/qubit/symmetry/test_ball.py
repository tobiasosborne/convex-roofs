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


# ---------------------------------------------------------------- round-2 regressions (review of qb-symmetry, major 3-4)
def test_scalar_matrices_of_any_scale():
    r = np.array([0.25, -0.2, 0.3])
    for lam in (1e-200, 1e-100, 1.0, 1e100, 1e200):
        assert np.allclose(ball.push(lam * np.eye(2), r), r, atol=1e-15)
        assert np.isclose(ball.mobius(lam * np.eye(2), 0.3 + 0.4j), 0.3 + 0.4j)
    assert np.isclose(ball.trace_factor(1e100 * np.eye(2), r), 1e200)
    with pytest.raises(ValueError):
        ball.trace_factor(1e200 * np.eye(2), r)  # t_A = 1e400 overflows
    with pytest.raises(ValueError):
        ball.trace_factor(1e-200 * np.eye(2), r)  # t_A = 1e-400 underflows


def test_chart_is_finite_near_the_south_pole():
    n = np.array([1e-7, 0.0, -np.sqrt(1 - 1e-14)])
    zeta = ball.chart(n)
    assert np.isfinite(zeta) and abs(zeta - 2e7) / 2e7 < 1e-12
    assert ball.chart(np.array([0, 0, -1.0])) == np.inf
    # the two forms agree on the equator and both halves
    for _ in range(50):
        n = unit(rng.normal(size=3))
        psi = ball.vector(n)
        assert abs(ball.chart(n) - psi[1] / psi[0]) < 1e-12 * max(1, abs(psi[1] / psi[0]))


def test_refusals_round_2():
    north = np.array([0, 0, 1.0])
    with pytest.raises(ValueError):
        ball.check_ball(np.array([0, 0, np.nan]))
    with pytest.raises(ValueError):
        ball.state(np.array([np.inf, 0, 0]))
    with pytest.raises(ValueError):
        ball.push(np.array([[np.nan, 0], [0, 1]]), np.zeros(3))
    with pytest.raises(ValueError):
        ball.hyperbolic_cosh(north, north)  # on the sphere
    with pytest.raises(ValueError):
        ball.hyperbolic_cosh(np.zeros(3), (1 - 1e-10) * north)  # 1 - |r|^2 below 1e-8
    assert np.isclose(ball.hyperbolic_cosh(np.zeros(3), 0.6 * north), 1.25)
    with pytest.raises(ValueError):
        ball.product_rays(np.ones((4, 2)))  # dependent columns


def test_small_form_against_all_product_plane():
    k00, k01, k10, k11 = np.eye(4)
    # a tiny but resolved form: one product ray |00>, a double root
    eps = 1e-13
    U = np.column_stack([k00, (k01 + eps * k10) / np.sqrt(1 + eps**2)]).astype(complex)
    roots = ball.product_rays(U)
    for v in roots:
        assert abs(abs(v[0]) - 1) < 1e-15
        assert ball.nonproduct_weight(U @ v, 2, 2) < 1e-15
    # an all-product plane with every term exactly zero
    with pytest.raises(ball.AllProducts):
        ball.product_rays(np.column_stack([k00, k01]).astype(complex))
    # the same plane after a random local unitary: q_V is zero in exact arithmetic, roundoff only
    from scipy.stats import unitary_group
    W = np.kron(unitary_group.rvs(2, random_state=5), unitary_group.rvs(2, random_state=6))
    with pytest.raises(ball.Undecided):
        ball.product_rays(W @ np.column_stack([k00, k01]).astype(complex))
    # two distinct product rays: the poles of span{00, 11}
    r2 = ball.product_rays(np.column_stack([k00, k11]).astype(complex))
    assert sorted(abs(v[0]) for v in r2) == pytest.approx([0, 1], abs=1e-15)
    # a random plane: two roots, both product rays
    for _ in range(20):
        U, _ = np.linalg.qr(rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2)))
        for v in ball.product_rays(U):
            assert ball.nonproduct_weight(U @ v, 2, 2) < 1e-12
