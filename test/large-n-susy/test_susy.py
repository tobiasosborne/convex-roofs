"""Run: bin/light -- .venv/bin/python -B -m pytest -q test/large-n-susy"""
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

SRC = Path(__file__).resolve().parents[2] / 'src/large-n-susy'


def _load(name):
    spec = importlib.util.spec_from_file_location(f'lns_{name}', SRC / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    import sys
    sys.path.insert(0, str(SRC))
    spec.loader.exec_module(mod)
    return mod


core = _load('core')
free = _load('free')
ef_bounds = _load('ef_bounds')


def test_refusals():
    rng = np.random.default_rng(0)
    with pytest.raises(ValueError):
        core.haar_isometry(1, 4, 2, rng)
    with pytest.raises(ValueError):
        core.haar_isometry(2, 2, 5, rng)
    with pytest.raises(ValueError):
        core.bcn_edge(2, 1.0)
    with pytest.raises(ValueError):
        free.lower_edge([0.0, 1.0], 0.0)
    with pytest.raises(ValueError):
        core.L_k(1.5, 3)


def test_isometry_and_ward_identity():
    rng = np.random.default_rng(1)
    k, m, D = 3, 5, 7
    W = core.haar_isometry(k, m, D, rng)
    np.testing.assert_allclose(W.conj().T @ W, np.eye(D), atol=1e-12)
    T = core.tmats(W, k)
    # sum_a W_a^dag W_a = W^dag W = 1 (the exact "Ward identity")
    np.testing.assert_allclose(sum(T[a, a] for a in range(k)), np.eye(D), atol=1e-12)


def test_gradients_match_finite_differences():
    rng = np.random.default_rng(2)
    k, m, D = 2, 5, 4
    W = core.haar_isometry(k, m, D, rng)
    for amap, shape in [(core.OneCopy(W, k), (D,)), (core.TwoCopy(W, W, k, True), (D, D)),
                        (core.TwoCopy(W, W, k, False), (D, D))]:
        f = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
        S, G = core.entropy_and_grad(f, amap)
        df = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
        h = 1e-6
        Sp = core.entropy_and_grad(f + h * df, amap)[0]
        Sm = core.entropy_and_grad(f - h * df, amap)[0]
        assert abs((Sp - Sm) / (2 * h) - np.vdot(G, df).real) < 1e-6


def test_adjoint_and_two_copy_operator():
    rng = np.random.default_rng(3)
    k, m, D = 2, 4, 3
    W = core.haar_isometry(k, m, D, rng)
    T = core.tmats(W, k)
    K = rng.standard_normal((k * k, k * k)) + 1j * rng.standard_normal((k * k, k * k))
    K = K + K.conj().T
    P = rng.standard_normal((D, D)) + 1j * rng.standard_normal((D, D))
    for conj in [True, False]:
        amap = core.TwoCopy(W, W, k, conj)
        Gm = rng.standard_normal((k * k, m * m)) + 1j * rng.standard_normal((k * k, m * m))
        assert abs(np.vdot(Gm, amap.fwd(P)) - np.vdot(amap.adj(Gm), P)) < 1e-12
        M = amap.fwd(P)
        lhs = np.vdot(P.reshape(-1), core.two_copy_TK(T, T, K, k, conj) @ P.reshape(-1)).real
        assert abs(lhs - np.trace(K @ M @ M.conj().T).real) < 1e-10


def test_bell_vector_weight_t_on_identity():
    rng = np.random.default_rng(4)
    k, m, D = 3, 6, 9
    W = core.haar_isometry(k, m, D, rng)
    P = W @ W.conj().T
    overlap = np.trace(P).real / math.sqrt(k * m * D)
    assert abs(overlap ** 2 - D / (k * m)) < 1e-12


def test_bell_in_zero_mode_sector_and_projector():
    rng = np.random.default_rng(5)
    k, m, D = 2, 6, 5
    W = core.haar_isometry(k, m, D, rng)
    Z = core.zero_mode_basis(core.tmats(W, k))
    assert Z.shape[0] == k * k
    bell = np.eye(D).reshape(-1) / math.sqrt(D)
    assert abs(np.linalg.norm(Z.conj() @ bell) - 1) < 1e-12
    P = core.projector_off(Z)
    X = rng.standard_normal((D, D)) + 1j * rng.standard_normal((D, D))
    np.testing.assert_allclose(P(P(X)), P(X), atol=1e-12)
    assert np.linalg.norm(Z.conj() @ P(X).reshape(-1)) < 1e-12


def test_product_vector_entropy_is_additive():
    rng = np.random.default_rng(6)
    k, m, D = 3, 4, 5
    W = core.haar_isometry(k, m, D, rng)
    u = rng.standard_normal(D) + 1j * rng.standard_normal(D)
    v = rng.standard_normal(D) + 1j * rng.standard_normal(D)
    s1 = core.entropy_and_grad(u, core.OneCopy(W, k))[0]
    s2 = core.entropy_and_grad(v, core.OneCopy(W, k))[0]
    for conj, Phi in [(True, np.outer(u, v.conj())), (False, np.outer(u, v))]:
        s12 = core.entropy_and_grad(Phi, core.TwoCopy(W, W, k, conj))[0]
        assert abs(s12 - s1 - s2) < 1e-10


def test_saddle_point_edges_and_scalar_case():
    for k, t in [(2, 0.3), (3, 0.3), (4, 0.5)]:
        kap = np.zeros(k)
        kap[0] = -1.0
        assert abs(free.lower_edge(kap, t) + core.bcn_edge(k, t)) < 1e-10
    # scalar K: T_K = kappa exactly
    assert abs(free.lower_edge([0.7, 0.7], 0.4) - 0.7) < 1e-12
    # density integrates to one (absolutely continuous case)
    xs = np.linspace(-0.2, 3.2, 6001)
    dens = [free.density(x, [0.0, 1.0, 3.0], 0.4) for x in xs]
    assert abs(np.trapezoid(dens, xs) - 1) < 2e-3


def test_house_example_minimum_zero():
    # span{00, 11}: k = m = 2, D = 2, W the inclusion; m_1 = 0 (|00> is in V)
    W = np.zeros((4, 2), dtype=complex)
    W[0, 0] = 1
    W[3, 1] = 1
    val, f, _ = core.min_entropy(core.OneCopy(W, 2), np.random.default_rng(7), starts=4)
    assert val < 1e-6


def test_legendre_minimum_matches_bcn():
    for k, t in [(2, 0.25), (3, 0.4)]:
        v, _ = free.legendre_min(k, t, starts=3, rng=np.random.default_rng(8))
        assert abs(v - core.bcn_min_entropy(k, t)) < 1e-9


def test_minimiser_is_ground_state_of_its_tilt():
    rng = np.random.default_rng(9)
    k, m, D = 2, 8, 4
    W = core.haar_isometry(k, m, D, rng)
    amap = core.OneCopy(W, k)
    val, f, _ = core.min_entropy(amap, rng, starts=8)
    sig = core.alice_state(f, amap)
    lam, U = np.linalg.eigh(sig)
    K = -(U * np.log2(lam)) @ U.conj().T
    TK = np.einsum('ac,acij->ij', K, core.tmats(W, k))
    e, V = np.linalg.eigh(TK)
    assert abs(e[0] - val) < 1e-7
    assert abs(abs(np.vdot(V[:, 0], f)) - 1) < 1e-6


def test_ef_bounds_sandwich_tiny():
    rng = np.random.default_rng(10)
    W = core.haar_isometry(2, 2, 2, rng)
    r = ef_bounds.bounds(W, 2, rng, rounds=15, oracle_starts=6, add=6)
    assert r['m1'] - 1e-9 <= r['lower'] <= r['upper'] + 1e-6
    assert r['upper'] <= math.log2(2) + 1e-9
