"""Tests of src/bk-density/check.py against exact values and against code that shares nothing with it.
Command: bin/light -- .venv/bin/pytest test/bk-density
"""
import importlib.util, itertools, pathlib
import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("bk_density_check", ROOT/"src/bk-density/check.py")
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)


def classical(p):
    """Two classical bits with joint law p, as a diagonal state of two qubits."""
    return np.diag(np.asarray(p, float).reshape(-1)).astype(complex)


def test_constant_c_exact():
    # Two bits that agree with probability (1+a)/2 and uniform marginals: Delta = a/4 diag(1,-1,-1,1), R = 1/4, so
    # c = tr(Delta^2) 4^3 = 4 (a/4)^2 64 = 16 a^2.
    a = 0.3
    x = C.extension(classical([[(1+a)/4, (1-a)/4], [(1-a)/4, (1+a)/4]]), 2, 2, 0.1)
    assert x["c"] == pytest.approx(16*a*a, rel=1e-12)
    assert x["eps"] == pytest.approx(16*a*a*0.01, rel=1e-12)


def brute_reduced(M, dims, keep):
    """Partial trace by an explicit sum over indices."""
    n = len(dims); idx = list(itertools.product(*[range(d) for d in dims])); pos = {w: i for i, w in enumerate(idx)}
    kept = list(itertools.product(*[range(dims[i]) for i in keep])); out = np.zeros((len(kept),)*2, complex)
    rest = [i for i in range(n) if i not in keep]
    for a, u in enumerate(kept):
        for b, v in enumerate(kept):
            for r in itertools.product(*[range(dims[i]) for i in rest]):
                w1, w2 = [0]*n, [0]*n
                for i, q in zip(keep, u): w1[i] = q
                for i, q in zip(keep, v): w2[i] = q
                for i, q in zip(rest, r): w1[i] = w2[i] = q
                out[a, b] += M[pos[tuple(w1)], pos[tuple(w2)]]
    return out


@pytest.mark.parametrize("frac", [0.5, 0.05, 1e-3])
def test_extension_identities_by_brute_force(frac):
    rng = np.random.default_rng(5)
    omega = C.random_state(4, rng, 2)
    c = C.extension(omega, 2, 2, 1e-6)["c"]; t = np.sqrt(frac/c)
    x = C.extension(omega, 2, 2, t); eps = c*t*t
    r = [brute_reduced(omega, [2, 2], [k]) for k in (0, 1)]
    target = (1+t)*np.kron(r[0], r[1]) - t*omega
    assert np.abs(brute_reduced(x["sig"], [2]*4, [0, 1]) - target).max() < 1e-12
    assert np.linalg.eigvalsh(x["sig"])[0] > -1e-12
    for k in (0, 1):
        w, U = np.linalg.eigh(r[k]); root = (U*np.sqrt(w)) @ U.conj().T; phi = root.reshape(-1)
        want = (1-eps)*np.outer(phi, phi.conj()) + eps*np.kron(r[k], r[k].conj())
        assert np.abs(brute_reduced(x["sig"], [2]*4, [k, 2+k]) - want).max() < 1e-12


def test_second_order_excess_is_not_first_order():
    # The excess over the formation is allowed to be h(eps) + 2 eps per pair.  It must fall faster than t = sqrt(eps/c).
    rng = np.random.default_rng(11)
    hi = max(C.check_second_order(rng, 1e-2)["over_formation"] for _ in range(4))
    lo = max(C.check_second_order(rng, 1e-6)["over_formation"] for _ in range(4))
    assert lo < hi*1e-2          # first order would give a factor 1e-2 at best; h(eps) + 2 eps gives about 2.8e-4
    r = C.check_second_order(rng, 0.2)
    assert r["slack"] > 0 and r["err_mix"] < 1e-12 and r["err_complete"] < 1e-10


def test_wootters_exact():
    # Mixture of the ends of a chord: p(1-p) coherence x/2, formation F(|x|).
    x, z = 0.6, 0.3
    rho = np.zeros((4, 4), complex); rho[0, 0], rho[3, 3], rho[0, 3], rho[3, 0] = (1+z)/2, (1-z)/2, x/2, x/2
    rho = 0.999999*rho + 1e-6*np.eye(4)/4
    ef, y = C.wootters(rho)
    assert ef == pytest.approx(C.h((1 + np.sqrt(1 - x*x))/2), abs=1e-4)
    assert np.abs(y @ y.conj().T - rho).max() < 1e-10
    mean = sum(np.linalg.norm(y[:, i])**2*C.pure_E(y[:, i], 2, 2) for i in range(4))
    assert mean == pytest.approx(ef, abs=1e-8)


def test_circle_exact_values():
    # uniform amplitudes: x = 1 and entropy n; one word: x = 0 and entropy 0; two pairs (00, 11): x = 0, entropy 1
    assert C.circle_gap(np.ones(8)) == pytest.approx(0, abs=1e-12)
    assert C.circle_gap(np.eye(8)[3]) == pytest.approx(0, abs=1e-12)
    assert C.circle_gap(np.array([1., 0, 0, 1.])) == pytest.approx(1, abs=1e-12)
    # words 00, 01, 10 with equal amplitude: log2 3 - 2 F(2/3)
    F = C.h((1 + np.sqrt(1 - 4/9))/2)
    assert C.circle_gap(np.array([1., 1, 1, 0])) == pytest.approx(np.log2(3) - 2*F, abs=1e-12)


def test_equality_only_at_products_of_chord_ends():
    # Statement 6: a product of one-pair vectors at different heights is not optimal; the two ends of one chord are.
    a, b = 0.4, 0.7
    ends = np.kron([np.cos(a), np.sin(a)], [np.sin(a), np.cos(a)])
    mixed = np.kron([np.cos(a), np.sin(a)], [np.cos(b), np.sin(b)])
    assert abs(C.circle_gap(ends)) < 1e-12
    assert C.circle_gap(mixed) > 1e-3


def test_refusals():
    rng = np.random.default_rng(1)
    omega = C.random_state(4, rng)
    c = C.extension(omega, 2, 2, 1e-6)["c"]
    with pytest.raises(ValueError):
        C.extension(omega, 2, 2, np.sqrt(0.6/c))             # step too long
    with pytest.raises(ValueError):
        C.extension(np.diag([.5, .5, 0, 0]).astype(complex), 2, 2, 0.1)   # a one-pair state without full rank
    with pytest.raises(ValueError):
        C.extension(omega, 2, 3, 0.1)                        # wrong size
    with pytest.raises(ValueError):
        C.extension(np.kron(*[C.random_state(2, rng) for _ in range(2)]), 2, 2, 0.0)   # t = 0
    with pytest.raises(ValueError):
        C.extension(omega, 2, 2, -0.1/np.sqrt(c))            # t negative
    for bad in (np.diag([.8, .2, .2, .8]), np.diag([.55, -.05, -.05, .55]), np.array([[.25, .1, 0, 0], [0, .25, 0, 0], [0, 0, .25, 0], [0, 0, 0, .25]])):
        with pytest.raises(ValueError):
            C.extension(bad.astype(complex), 2, 2, 0.1)      # trace two; not positive; not Hermitian
    for bad in (np.zeros(4), np.ones(3), np.ones(1), np.array([1j, 0])):
        with pytest.raises(ValueError):
            C.circle_gap(bad)
