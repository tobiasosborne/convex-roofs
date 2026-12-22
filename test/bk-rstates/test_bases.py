import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "bk-rstates"))
from bases import configuration_to_basis, configuration_to_vectors, equal_basis, field, fock  # noqa: E402


@pytest.mark.parametrize("p", [2, 3, 5, 7])
def test_fermions_give_the_traces(p):
    """c(z)^2 = |z|^2, c exchanges parity, Gamma c(z) Gamma^-1 = c(tau z); traces of C^p + even and C^p_0 + odd agree."""
    a, parity, gamma = fock(p)
    rng = np.random.default_rng(p)
    z = rng.normal(size=p - 1) + 1j * rng.normal(size=p - 1)
    z /= np.linalg.norm(z)
    c = field(a, z)
    assert np.allclose(c @ c, np.eye(len(c)))
    assert np.allclose(parity[:, None] * c, -c * parity[None, :])
    tau = np.exp(2j * np.pi * np.arange(1, p) / p)
    assert np.allclose(gamma[:, None] * c * gamma.conj()[None, :], field(a, tau * z))
    for k in range(p):
        even = np.sum(gamma ** k * (parity > 0))
        odd = np.sum(gamma ** k * (parity < 0))
        assert np.isclose((p if k == 0 else 0) + even, p + odd)


@pytest.mark.parametrize("r", [2, 3, 4, 5, 6, 7])
def test_points_to_bases(r):
    """Independent vectors for random and degenerate configurations; relabelling; small change under small moves."""
    rng = np.random.default_rng(r)
    for trial in range(300):
        x = rng.normal(size=(r, 3))
        if trial % 4 == 1:
            x /= np.linalg.norm(x, axis=1)[:, None]                      # one sphere
        if trial % 4 == 2:
            x = np.outer(rng.permutation(r) + 1.0, x[0])                 # one ray
        if trial % 4 == 3:
            x[0] = 0
            x[1:] = x[1:] / np.linalg.norm(x[1:], axis=1)[:, None] * rng.integers(1, 3, size=(r - 1, 1))
        assert np.linalg.svd(configuration_to_vectors(x), compute_uv=False)[-1] > 1e-6
        proj = lambda u: np.einsum("ai,bi->iab", u, u.conj())
        u = proj(configuration_to_basis(x))
        perm = rng.permutation(r)
        assert np.allclose(proj(configuration_to_basis(x[perm])), u[perm], atol=1e-8)
        if trial % 4 != 2 and np.min([np.linalg.norm(x[i] - x[j]) for i in range(r) for j in range(i)]) > 0.1:
            y = x + 1e-8 * rng.normal(size=x.shape)
            assert np.linalg.norm(proj(configuration_to_basis(y)) - u) < 1e-3


@pytest.mark.parametrize("r", [4, 6])
def test_zero_diagonal_and_one_equal_function(r):
    """Statement 2 at composite dimension: a Hermitian matrix of trace zero and one random polynomial."""
    rng = np.random.default_rng(40 + r)
    m = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
    m = m + m.conj().T
    m -= np.trace(m).real / r * np.eye(r)
    b = [x + x.conj().T for x in rng.normal(size=(2, r, r)) + 1j * rng.normal(size=(2, r, r))]
    g = lambda e: (e.conj() @ b[0] @ e).real * (e.conj() @ b[1] @ e).real
    u, err, _ = equal_basis(r, [lambda e: (e.conj() @ m @ e).real, g], seed=5)
    assert u is not None and np.allclose(u.conj().T @ u, np.eye(r))
    assert np.max(np.abs([(u[:, i].conj() @ m @ u[:, i]).real for i in range(r)])) < 1e-8
    vals = [g(u[:, i]) for i in range(r)]
    assert max(vals) - min(vals) < 1e-8
