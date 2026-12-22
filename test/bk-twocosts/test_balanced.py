import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "bk-twocosts"))
from balanced import balanced_mixture, block, failing_observables, gauss, mean  # noqa: E402


def state(rng, n, r, d):
    v = gauss(rng, n, r, d)
    rho = v @ v.conj().T
    return rho / (np.trace(rho).real / block(d))


def observable(rng, n, d):
    a = gauss(rng, n, n, d)
    return a + a.conj().T


@pytest.mark.parametrize("d", [1, 2, 4])
def test_r_states_with_d_equal_means(d):
    rng = np.random.default_rng(100 + d)
    for _ in range(15):
        n = int(rng.integers(3, 6))
        r = int(rng.integers(2, n + 1))
        rho = state(rng, n, r, d)
        obs = [observable(rng, n, d) for _ in range(d)]
        parts = balanced_mixture(rho, obs, d)
        assert len(parts) == r
        assert np.linalg.norm(sum(p * s for p, s in parts) - rho) < 1e-9
        for p, s in parts:
            assert p > 0 and np.linalg.norm(s @ s - s) < 1e-7
            for a in obs:
                assert abs(mean(a, s, d) - mean(a, rho, d)) < 1e-7


@pytest.mark.parametrize("d", [1, 2, 4])
def test_failing_observables(d):
    """All d+1 means vanish at rho; at a pure state the vector of means has length |phi|^2, phi = P rho^(-1/2) psi."""
    rng = np.random.default_rng(200 + d)
    b = block(d)
    for n in (2, 3, 4):
        rho = state(rng, n, n, d)
        obs, inv = failing_observables(rho, d)
        assert len(obs) == d + 1
        assert max(abs(mean(a, rho, d)) for a in obs) < 1e-9
        for _ in range(20):
            psi = gauss(rng, n, 1, d)
            means = [mean(a, psi @ psi.conj().T, d) for a in obs]
            phi = (inv @ psi)[: 2 * b]
            assert np.isclose(np.linalg.norm(means), np.trace(phi.conj().T @ phi).real / b, rtol=1e-8)


def test_circle_cos_two_theta():
    """The level set {cos 2 theta = c} has (a, b) in its hull exactly for 2a^2 - 1 <= c <= 1 - 2b^2."""
    from scipy.optimize import linprog

    rng = np.random.default_rng(7)
    for _ in range(200):
        a, b = rng.uniform(-1, 1, 2)
        if a * a + b * b >= 1:
            continue
        c = rng.uniform(-1, 1)
        x, y = np.sqrt((1 + c) / 2), np.sqrt((1 - c) / 2)
        pts = np.array([[x, y], [x, -y], [-x, y], [-x, -y]]).T
        res = linprog(np.zeros(4), A_eq=np.vstack([pts, np.ones(4)]), b_eq=[a, b, 1], bounds=[(0, None)] * 4)
        assert (res.status == 0) == (2 * a * a - 1 <= c <= 1 - 2 * b * b)


def test_refuses_an_undecided_rank():
    """The reviewer's example: rank two with an eigenvalue 2e-10."""
    with pytest.raises(ValueError):
        balanced_mixture(np.diag([1 - 2e-10, 2e-10]).astype(complex), [np.diag([1.0, -1.0]).astype(complex)], 1)


def test_small_observables_are_not_ignored():
    """The reviewer's example: rho = I/2 and 1e-11 diag(1, -1); both members must have mean value zero."""
    a = 1e-11 * np.diag([1.0, -1.0]).astype(complex)
    for _, s in balanced_mixture(np.eye(2, dtype=complex) / 2, [a], 1):
        assert abs(mean(a, s, 1)) < 1e-17


def test_refuses_too_many_observables():
    with pytest.raises(ValueError):
        balanced_mixture(np.eye(2, dtype=complex) / 2, [np.diag([1.0, -1.0]), np.array([[0, 1.0], [1, 0]])], 1)
