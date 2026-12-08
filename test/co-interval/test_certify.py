"""Tests of src/co-interval/interval_certify.py, the independent checker of node co-interval.

Question: does the checker prove exactly the inequalities it claims, and refuse what is false?
Command: bin/light -- .venv/bin/pytest test/co-interval
Checks: exact results first (characters, bo-gap level values, bo-formation's Schur diagonal),
then an independent tensor-product construction of H_N and C_N (explicit permutation operators,
shares no code with the m-basis construction), then refusals.
"""
import itertools
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "co-interval"))
import interval_certify as C  # noqa: E402


def test_characters_orthogonality_and_hook_lengths():
    for N in range(1, 8):
        assert sum(C.character(l, (1,) * N) ** 2 for l in C.partitions(N)) == math.factorial(N)
    # hook-length formula for (3,2,1): 16; χ^(2,1)(3) = -1; χ^(2,1)(2,1) = 0
    assert C.character((3, 2, 1), (1,) * 6) == 16
    assert C.character((2, 1), (3,)) == -1
    assert C.character((2, 1), (2, 1)) == 0


@pytest.mark.parametrize("N", range(2, 9))
def test_bo_gap_levels_exact(N):
    """bo-gap: L_N^pol(y_Z^2; I/2) = (s_N - N)/(N(N-1)), attained with W = 0."""
    Z = np.diag([1.0, -1.0])
    out = C.level_lower(np.zeros((2, 2)), np.eye(2) / 2, N, cost=(2, np.kron(Z, Z)))
    exact = ((N % 2) - N) / (N * (N - 1))
    assert out["certified"]
    assert exact - 1e-9 <= out["lower"] <= exact


def test_level_cannot_certify_above_lambda_low():
    """Forcing c above the lowest eigenvalue must fail the positivity proof."""
    Z = np.diag([1.0, -1.0])
    out = C.level_lower(np.zeros((2, 2)), np.eye(2) / 2, 4, cost=(2, np.kron(Z, Z)),
                        margins=(-1e-6, -1e-9))
    assert not out["certified"]


def test_psd_certificate_accepts_and_refuses():
    A = np.diag(np.array([3, 1, 2], dtype=object))
    ok, _ = C.psd_certificate(A, np.zeros((3, 3), dtype=object))
    assert ok
    B = np.array([[1, 1], [1, 1]], dtype=object) * (10 ** 20) - np.diag(np.array([0, 1], dtype=object))
    ok, _ = C.psd_certificate(B, np.zeros((2, 2), dtype=object))
    assert not ok                       # determinant -10^20 < 0
    # a complex Hermitian PD matrix [[2, i], [-i, 2]]
    ok, _ = C.psd_certificate(np.array([[2, 0], [0, 2]], dtype=object), np.array([[0, 1], [-1, 0]], dtype=object))
    assert ok


def _logical_diag(N):
    """bo-formation, Two-qubit check: (M_N)_{nn} = Σ_j f_j log2 f_j / (N C(N,n))."""
    out = []
    for n in range(N + 1):
        fj = [math.comb(N, j) - (math.comb(N, j - 1) if j else 0) for j in range(min(n, N - n) + 1)]
        out.append(sum(f * math.log2(f) for f in fj if f > 0) / (N * math.comb(N, n)))
    return out


@pytest.mark.parametrize("N", range(1, 7))
def test_schur_diagonal_two_qubits(N):
    basis = [ms for ms in C.multisets(4, N) if all(x in (0, 3) for x in ms)]
    index = {ms: i for i, ms in enumerate(basis)}
    X = C.schur_m(2, 2, N, basis, index)
    gram = np.array([math.factorial(N) / C.occ_factorial(ms) for ms in basis])
    M = X.astype(float) / (math.factorial(N) * 2 ** C.LOG_DEN_BITS * N)
    Mn = M / np.sqrt(np.outer(gram, gram))
    pred = [_logical_diag(N)[ms.count(3)] for ms in basis]
    assert np.max(np.abs(Mn - np.diag(pred))) < 1e-14


# ---------------------------------------------------------------- independent tensor construction
def _perm_op(perm, dims):
    """Operator on ⊗_j C^{dims[j]} moving factor j to position perm[j] (all factors same dim)."""
    n = len(perm); d = dims
    D = d ** n
    P = np.zeros((D, D))
    for idx in itertools.product(range(d), repeat=n):
        new = [0] * n
        for j in range(n):
            new[perm[j]] = idx[j]
        P[np.ravel_multi_index(new, (d,) * n), np.ravel_multi_index(idx, (d,) * n)] = 1
    return P


def _sym_isometry(d, N):
    """Columns: normalised symmetric vectors |α> in (C^d)^{⊗N}, in C.multisets order."""
    cols = []
    for ms in C.multisets(d, N):
        v = np.zeros(d ** N)
        for s in set(itertools.permutations(ms)):
            v[np.ravel_multi_index(s, (d,) * N)] = 1
        cols.append(v / np.linalg.norm(v))
    return np.array(cols).T


def _normalised(X, Y, scale, N, d):
    basis = C.multisets(d, N)
    gram = np.array([math.factorial(N) / C.occ_factorial(ms) for ms in basis])
    M = (X.astype(float) + 1j * Y.astype(float)) * scale
    return M / np.sqrt(np.outer(gram, gram))


@pytest.mark.parametrize("d,N", [(2, 3), (3, 2), (3, 3)])
def test_kbody_against_tensor_construction(d, N):
    rng = np.random.default_rng(5)
    G = rng.normal(size=(d * d, d * d)) + 1j * rng.normal(size=(d * d, d * d))
    K = (G + G.conj().T) / 2
    Kr, Ki, e = C.dyadic_ints(K)
    basis = list(C.multisets(d, N)); index = {ms: i for i, ms in enumerate(basis)}
    X, Y = C.kbody_m(Kr, Ki, d, 2, N, basis, index)
    Mn = _normalised(X, Y, 2.0 ** -e, N, d)
    # H_N = average over pairs of K on that pair, compressed to Sym^N
    H = np.zeros((d ** N, d ** N), dtype=complex)
    pairs = list(itertools.combinations(range(N), 2))
    Kfull = np.kron(K, np.eye(d ** (N - 2)))
    for (a, b) in pairs:
        perm = list(range(N)); rest = [j for j in range(N) if j not in (a, b)]
        order = [a, b] + rest                      # bring a, b to the front
        P = _perm_op([order.index(j) for j in range(N)], d)
        H += P.T @ Kfull @ P
    H /= len(pairs)
    S = _sym_isometry(d, N)
    assert np.max(np.abs(S.T @ H @ S - Mn)) < 1e-12


@pytest.mark.parametrize("dA,dB,N", [(2, 2, 2), (2, 2, 3), (2, 3, 2), (3, 2, 3)])
def test_schur_against_tensor_construction(dA, dB, N):
    """C_N = Σ_λ log2 f^λ Π_λ^A ⊗ I_B with Π_λ = (f^λ/N!) Σ_π χ^λ(π) π_A, built with explicit
    permutation matrices on (A⊗B)^{⊗N}, compressed to Sym^N(A⊗B)."""
    d = dA * dB
    basis = list(C.multisets(d, N)); index = {ms: i for i, ms in enumerate(basis)}
    X = C.schur_m(dA, dB, N, basis, index)
    Mn = _normalised(X, np.zeros_like(X), 1 / (math.factorial(N) * 2 ** C.LOG_DEN_BITS), N, d)
    CN = np.zeros((d ** N, d ** N))
    for lam in C.partitions(N):
        if len(lam) > dA:
            continue
        f = C.character(lam, (1,) * N)
        if f == 1:
            continue
        Pi = np.zeros_like(CN)
        for p in itertools.permutations(range(N)):
            PA = _perm_op(list(p), dA)
            # act on A factors only: reorder (a1 b1 a2 b2 ...) -> (A^N) ⊗ (B^N)
            Pi += C.character(lam, C.cycle_type(p)) * _embed_A(PA, dA, dB, N)
        CN += math.log2(f) * f / math.factorial(N) * Pi
    S = _sym_isometry(d, N)
    assert np.max(np.abs(S.T @ CN @ S - Mn)) < 1e-9


def _embed_A(PA, dA, dB, N):
    """PA acting on A^{⊗N}, embedded in (A⊗B)^{⊗N} with factor order a1 b1 a2 b2 ..."""
    full = np.kron(PA, np.eye(dB ** N))        # order a1..aN b1..bN
    # permutation from (a1..aN b1..bN) to (a1 b1 a2 b2 ...)
    dims = [dA] * N + [dB] * N
    order = []
    for j in range(N):
        order += [j, N + j]
    D = int(np.prod(dims))
    T = np.zeros((D, D))
    for idx in itertools.product(*[range(x) for x in dims]):
        new = tuple(idx[o] for o in order)
        T[np.ravel_multi_index(new, [dims[o] for o in order]), np.ravel_multi_index(idx, dims)] = 1
    return T @ full @ T.T


# ---------------------------------------------------------------- upper-side pieces
def _S(z, dA, dB):
    s = np.linalg.svd(z.reshape(dA, dB), compute_uv=False) ** 2
    s = s[s > 1e-300] / s.sum()
    return float(-(s * np.log2(s)).sum())


@pytest.mark.parametrize("dA,dB", [(2, 2), (2, 3), (3, 3), (3, 2)])
def test_entropy_enclosure(dA, dB):
    rng = np.random.default_rng(11)
    f = C.entropy_ray_upper(dA, dB)
    for _ in range(5):
        z = rng.normal(size=dA * dB) + 1j * rng.normal(size=dA * dB)
        lo, hi = f(z, both=True)
        S = _S(z, dA, dB)
        assert float(lo) - 1e-13 <= S <= float(hi) + 1e-13
        assert float(hi - lo) < 1e-10
    prod = np.kron(rng.normal(size=dA) + 0j, rng.normal(size=dB) + 0j)
    lo, hi = f(prod, both=True)
    assert lo == 0 and float(hi) < 1e-12


def test_poly_ray_cost_exact_matches_float():
    rng = np.random.default_rng(3)
    d = 3
    G = rng.normal(size=(9, 9)) + 1j * rng.normal(size=(9, 9)); K = (G + G.conj().T) / 2
    f = C.poly_ray_cost_exact(2, K)
    z = rng.normal(size=3) + 1j * rng.normal(size=3)
    u = np.kron(z, z) / np.vdot(z, z).real
    assert abs(float(f(z)) - np.vdot(u, K @ u).real) < 1e-12
    assert float(C.poly_max_upper(2, K)) >= np.linalg.eigvalsh(K)[-1]


def test_ensemble_upper_spectral_and_refusals():
    rng = np.random.default_rng(2)
    G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    rho = G @ G.conj().T; rho /= np.trace(rho).real
    lam, V = np.linalg.eigh(rho)
    cost = lambda z: Fraction(float(abs(z[0]) ** 2 / np.vdot(z, z).real))   # noqa: E731  f = |z_0|^2
    out = C.ensemble_upper(lam, V.T, rho, cost, Fraction(1))
    assert out["t"] < 1e-10
    assert abs(out["upper"] - rho[0, 0].real) < 1e-9          # f linear: roof = Tr(ρ e_0 e_0†)
    with pytest.raises(ValueError):
        C.ensemble_upper([-0.1, 1.1, 0.0], V.T, rho, cost, Fraction(1))
    with pytest.raises(ValueError):
        C.ensemble_upper(lam[:2], V.T, rho, cost, Fraction(1))
    # an ensemble that leaks outside the coordinate support of ρ cannot certify anything
    rho2 = np.diag([0.5, 0.5, 0.0])
    leak = np.array([[1, 0, 1e-3], [0, 1, 0]], dtype=complex)
    out = C.ensemble_upper([0.5, 0.5], leak, rho2, cost, Fraction(1))
    assert out["upper"] == math.inf


def test_level_lower_refusals():
    Z = np.diag([1.0, -1.0])
    with pytest.raises(ValueError):
        C.level_lower(np.zeros((3, 3)), np.eye(2) / 2, 2, cost=(2, np.kron(Z, Z)))
    with pytest.raises(ValueError):          # ρ not vanishing outside the declared support
        C.level_lower(np.zeros((4, 4)), np.eye(4) / 4, 2, formation=(2, 2), support=[0, 3])
    with pytest.raises(ValueError):
        C.level_lower(np.zeros((4, 4)), np.eye(4) / 4, 2, formation=(2, 3))
