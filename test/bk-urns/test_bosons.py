"""Tests for src/bk-urns (nodes bk-urns, bk-chords). Run: bin/light -- .venv/bin/pytest -q test/bk-urns"""
import math, pathlib, sys
import numpy as np, pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "src" / "bk-urns"))
from bosons import Bosons, PAULI, herm_basis, random_hermitian, spin, funcm, mean
import nearest, costs, chords


def sym_brute(d, N):
    """Isometry from the occupation basis into (C^d)^{tensor N}, built from permutations of words, independent of Bosons."""
    import itertools
    B = Bosons(d, N); S = np.zeros((d ** N, B.dim))
    for w in itertools.product(range(d), repeat=N):
        o = tuple(w.count(i) for i in range(d)); k = 0
        for x in w: k = k * d + x
        S[k, B.index[o]] = 1
    return B, S / np.linalg.norm(S, axis=0)


@pytest.mark.parametrize("d,N", [(2, 1), (2, 4), (3, 3)])
def test_average_and_condensate_against_full_tensors(d, N):
    B, S = sym_brute(d, N); rng = np.random.default_rng(0); A = random_hermitian(d, rng); full = np.zeros((d ** N,) * 2, complex)
    for i in range(N): full += np.kron(np.kron(np.eye(d ** i), A), np.eye(d ** (N - 1 - i)))
    assert np.allclose(S.T @ full @ S / N, B.avg(A), atol=1e-12)
    u = rng.normal(size=d) + 1j * rng.normal(size=d); u /= np.linalg.norm(u); f = np.array([1.0])
    for _ in range(N): f = np.kron(f, u)
    assert np.allclose(S.T @ f, B.condensate(u)) and np.isclose(np.linalg.norm(B.condensate(u)), 1)


def test_spin_basis_agrees_with_averages():
    for N in (1, 3, 4):
        J = spin(N); assert np.allclose(J[0] @ J[1] - J[1] @ J[0], 1j * J[2]) and np.allclose(sum(a @ a for a in J), N / 2 * (N / 2 + 1) * np.eye(N + 1))
        B = Bosons(2, N); assert np.allclose(np.linalg.eigvalsh(B.avg(PAULI[0]) * N / 2), np.linalg.eigvalsh(J[0]), atol=1e-12)


def test_example_of_statement_1():
    B = Bosons(2, 2); Psi = (B.condensate([1, 0]) + B.condensate([0, 1])) / math.sqrt(2); Phi = math.sqrt(2) * Psi
    K = sum(np.outer(B.condensate(u), Phi.conj()) for u in ([1, 0], [0, 1])) / 2
    assert np.allclose(K, np.outer(Psi, Psi.conj()))
    u, P = B.nearest(Psi, np.random.default_rng(0)); assert np.isclose(abs(np.vdot(B.condensate(u), Psi)), 1 / math.sqrt(2)); assert np.isclose(np.vdot(P, B.condensate(u)), 1)


def test_nearest_against_grid_on_a_qubit():
    rng = np.random.default_rng(3); B = Bosons(2, 5); t, p = np.meshgrid(np.linspace(0, np.pi, 401), np.linspace(0, 2 * np.pi, 401))
    V = B.condensate(np.stack([np.cos(t / 2), np.exp(1j * p) * np.sin(t / 2)], -1))
    for _ in range(5):
        g = rng.normal(size=6) + 1j * rng.normal(size=6); g /= np.linalg.norm(g); u, _ = B.nearest(g, rng); got = abs(np.vdot(B.condensate(u), g)); grid = np.abs(V.conj() @ g).max()
        assert grid - 1e-9 <= got <= grid + 2e-4


def test_statements_1_to_3_small():
    rng = np.random.default_rng(5); B = Bosons(2, 3); G = B.random_pure(rng); P, p, err, res = nearest.pairs_for(B, G, rng, 40, budget=20)
    assert res < 1e-6 and all(e <= (math.sqrt(B.dim) + 1) / math.sqrt(k + 1) for k, e in enumerate(err))
    us = np.array([u for u, _ in P]); assert np.allclose(np.einsum('k,ki,kj->ij', p, us, us.conj()), B.density(G), atol=1e-5)
    w = nearest.window(B, G, us, p, [random_hermitian(2, rng) for _ in range(100)]); assert w.min() > -1e-4 and w.max() < 1 + 1e-4


def test_sharp_example_of_statement_3():
    for N in (4, 6):
        J = spin(N); j = N / 2; e = np.zeros(N + 1); e[N // 2] = 1; q = [float(np.real(e @ a @ a @ e)) / j ** 2 for a in J]
        assert np.allclose(q, [0, .5 + 1 / N, .5 + 1 / N])


def test_criterion_and_window_signs():
    assert np.isclose(costs.main.__globals__['K'](*costs.X4, math.sqrt((3 + 2 * math.sqrt(6)) / 30), 1.0), 4 * (math.sqrt(6) - 2) / 3)
    v, pred = costs.family6a(10, "x^4", math.sqrt((3 + 2 * math.sqrt(6)) / 30), 1.0, 1.0, 0.01, 400, 1e-6); assert v > 0 and abs(v - pred) < 1e-3
    v, pred = costs.window_family(4, 1.0, 1.6, 0.01, 1e-4); assert v > 0 and abs(v - pred) < 1e-3
    v, pred = costs.window_family(4, 1.0, 1.4, 0.01, 1e-4); assert v < 0


def test_chords_and_lune():
    rng = np.random.default_rng(7)
    for N in (2, 5):
        B = Bosons(2, N); G = B.random_pure(rng); pts, ps, r, C = chords.chord_ensemble(B, G); A = random_hermitian(2, rng); b = np.array([np.trace(A @ s).real / 2 for s in PAULI]); M = B.avg(A)
        assert np.isclose(mean(G, M @ M) - mean(G, M) ** 2, (1 + 2 / (N * (1 - r @ r))) * (ps @ (pts @ b) ** 2 - (ps @ pts @ b) ** 2)) and np.allclose((pts ** 2).sum(1), 1)
    for N in (3, 4, 9):
        q, low, _ = chords.lune_bound(N, 0.01); assert low > q + 0.05
    q, low, _ = chords.lune_bound(2, 0.01); assert low < q


def test_refusals():
    B = Bosons(2, 3); c = B.condensate([1, 0])
    for bad in (lambda: Bosons(1, 3), lambda: Bosons(2, 0), lambda: chords.chord_ensemble(B, np.outer(c, c)), lambda: chords.chord_ensemble(Bosons(3, 2), np.eye(6) / 6),
                lambda: chords.lune_state(3, 0.0), lambda: costs.family6a(5, "x^4", 1, 1, 1, 1, 1, .1), lambda: costs.window_family(3, 1, 2, .1, .1), lambda: costs.window_family(4, 2, 1, .1, .1)):
        with pytest.raises(ValueError): bad()
