"""Do the pieces of src/bk-onepure agree with exact values and with a direct partial trace of the whole vector?
Command (from the repository root): bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/bk-onepure
"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/bk-onepure"))
import onepure as op

BELL = np.eye(2) / np.sqrt(2)


def vn(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-14]
    return -(w * np.log2(w)).sum()


def trace_out(vector, dims, keep):
    """Reduced state on the axes `keep`, by einsum on the full vector; shares no code with op.density."""
    T = np.asarray(vector).reshape(dims)
    left = list(range(len(dims)))
    right = [i + 100 if i in keep else i for i in left]
    D = int(np.prod([dims[i] for i in keep]))
    names = {v: k for k, v in enumerate(sorted(set(left + right)))}
    return np.einsum(T, [names[i] for i in left], T.conj(), [names[i] for i in right],
                     [names[i] for i in keep] + [names[i + 100] for i in keep]).reshape(D, D)


def test_exact_values():
    assert op.cost(BELL) == pytest.approx(1, abs=1e-14)
    assert op.cost(3 * BELL) == pytest.approx(9, abs=1e-13)
    assert op.cost(np.diag([1., 0])) == 0
    assert op.cost(np.zeros((2, 3))) == 0
    np.testing.assert_allclose(op.gradient(BELL), 2 * BELL, atol=1e-14)       # -2 log2(1/2) = 2
    np.testing.assert_allclose(op.gradient(np.diag([1., 0])), 0, atol=1e-14)
    assert not op.gradient(np.zeros((2, 2))).any()


def test_euler_and_low_rank_slope():
    rng = np.random.default_rng(1)
    for k in (1, 2, 3):
        Z = op.rand_matrix(rng, 3, 4, k)
        assert np.vdot(Z, op.gradient(Z)).real == pytest.approx(2 * op.cost(Z), abs=1e-12)
    Z, V = np.diag([1., 0]), np.diag([0, 1.])       # leaves the rank-one set: the slope is zero, with a logarithm
    for h in (1e-3, 1e-5, 1e-7):
        assert 0 <= op.cost(Z + h * V) / h <= 4 * h * np.log2(1 / h)


def test_projection_is_needed():
    """grad F(psi) is not a multiple of psi for unequal Schmidt weights, although V = span psi."""
    psi = np.diag(np.sqrt([.8, .2]))
    g = op.gradient(psi)
    inner = np.vdot(psi, g).real
    assert inner == pytest.approx(2 * op.cost(psi), abs=1e-13)
    assert np.linalg.norm(g - inner * psi) > .5


def test_product_rule_and_run():
    z = op.check_gradient(np.random.default_rng(2), trials=200)
    assert z["product_rule_error"] < 1e-11 and z["finite_difference_error"] < 1e-6 and z["rank_deficient"] > 50


@pytest.mark.parametrize("r,s", [(1, 1), (2, 2), (2, 5), (3, 4)])
def test_unit_projectors(r, s):
    rng = np.random.default_rng(10 * r + s)
    X = op.rand_c(rng, 4, r)
    G = X @ X.conj().T
    G *= s / np.trace(G).real
    g = op.unit_projectors(G, s)
    assert g.shape == (4, s)
    np.testing.assert_allclose(g @ g.conj().T, G, atol=1e-12)
    np.testing.assert_allclose((abs(g) ** 2).sum(0), 1, atol=1e-12)


@pytest.mark.parametrize("m,N", [(1, 3), (2, 2)])
def test_whole_vector(m, N):
    """Build the full product vector of at most 2^12 components and trace it directly."""
    rng = np.random.default_rng(7 + m)
    V = np.linalg.qr(op.rand_c(rng, 4, 2))[0]
    W = V if m == 1 else np.kron(V, V)
    X = W @ op.rand_c(rng, 2 ** m, 2)
    chis = [x / np.linalg.norm(x) for x in X.T]
    z = op.one_pure_state([.55, .45], chis, 2, 2, m, N)
    whole = np.ones(1)
    for c, x in zip(z["counts"], chis):
        for _ in range(c):
            whole = np.kron(whole, x)
    for g in z["extra"].T:
        whole = np.kron(whole, g)
    n = z["pairs"]
    assert n == m * N + 2 and whole.size == 4 ** n and n <= 6
    dims = (2,) * (2 * n)
    ones = [trace_out(whole, dims, [2 * k, 2 * k + 1]) for k in range(n)]
    np.testing.assert_allclose(sum(ones) / n, z["rho"], atol=1e-12)
    assert vn(trace_out(whole, dims, list(range(0, 2 * n, 2)))) == pytest.approx(z["E"], abs=1e-9)
    assert z["E"] <= z["bound"] + 1e-12


def test_construction_random():
    z = op.check_construction(np.random.default_rng(3), trials=80)
    assert z["density_error"] < 1e-13 and z["unit_error"] < 1e-12 and z["outside_V"] < 1e-12
    assert z["wrong_count"] == z["t_above_bound"] == 0 and z["least_slack"] > -1e-10


def test_house_exact():
    e = op.house_terms(np.sqrt([.5, 0, 0, .5]))          # perfectly correlated words: one bit, no off-diagonal entry
    assert e[0] == pytest.approx(1) and e[3] == 0 and e[2] == 0
    up, down = np.sqrt([.9, .1]), np.sqrt([.1, .9])      # the two ends of the chord x = 0.6
    E, each, whole, s = op.house_terms(np.kron(up, np.kron(up, down)))
    assert s == pytest.approx(.6) and E == pytest.approx(whole, abs=1e-13) and each == pytest.approx(whole, abs=1e-13)


def test_house_random():
    z = op.check_house(np.random.default_rng(4), trials=2000)
    for row in z["by_pairs"].values():
        assert row["least_E_minus_sum"] > -1e-12 and row["least_sum_minus_nF"] > -1e-12


def test_refusals():
    G = np.eye(2)
    for bad, s in [(G, 3), (np.diag([2., -1]), 1), (np.diag([.5, .5]), 1), (np.array([[1., 1], [0, 1]]), 2), (G, 0)]:
        with pytest.raises(ValueError):
            op.unit_projectors(bad, s)
    psi = np.array([1., 0, 0, 0])
    phi = np.array([0., 0, 0, 1])
    for p, x, N, R in [([.5, .6], [psi, phi], 3, None), ([1., 0.], [psi, phi], 3, None),
                       ([.5, .5], [psi, 2 * phi], 3, None), ([.5, .5], [psi, phi], 0, None),
                       ([.5, .5], [psi, phi], 3, 1)]:
        with pytest.raises(ValueError):
            op.one_pure_state(p, x, 2, 2, 1, N, R)
    with pytest.raises(ValueError):
        op.house_terms(np.ones(3) / np.sqrt(3))
    with pytest.raises(ValueError):
        op.house_terms(np.ones(4))


def test_stored_run():
    z = json.loads((ROOT / "runs/bk-onepure/checks.json").read_text())
    assert z["construction"]["wrong_count"] == 0 and z["construction"]["density_error"] < 1e-13
    assert z["gradient"]["product_rule_error"] < 1e-11
    assert min(v["least_E_minus_sum"] for v in z["house"]["by_pairs"].values()) > -1e-12


def test_counts_are_exact_floors():
    # Found by the reviewer: a floor with an upward bias of 1e-12 returned [1, 1] here.
    x = [np.array([1., 0, 0, 0]), np.array([0., 0, 0, 1])]
    z = op.one_pure_state([0.5 - 2.0**-43, 0.5 + 2.0**-43], x, 2, 2, 1, 2)
    assert list(z["counts"]) == [0, 1] and z["t"] == 1 and z["pairs"] == 4
    np.testing.assert_allclose(z["density"], z["rho"], atol=1e-14)
    # three equal weights: exact normalisation gives one block each
    z = op.one_pure_state([1/3, 1/3, 1/3], [x[0], x[1], np.array([0., 1, 0, 0])], 2, 2, 1, 3)
    assert list(z["counts"]) == [1, 1, 1] and z["t"] == 0


def test_refuses_mismatch_and_unresolved_rank():
    x = [np.array([1., 0, 0, 0]), np.array([0., 0, 0, 1])]
    for p, N, m in (([1.], 2, 1), ([1 - 2.0**-32, 2.0**-32], 2, 1), ([.5, .5], 2.5, 1), ([np.nan, 1.], 2, 1)):
        with pytest.raises(ValueError):
            op.one_pure_state(p, x, 2, 2, m, N)
