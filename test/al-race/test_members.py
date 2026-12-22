"""Members and refusals that test_bounds.py does not reach: cubic_floor, filter_caf, prover_roof, the option m of
caf, explicit refusals, the record of a failing member, and the replay of stored rows.
Run: bin/light -- .venv/bin/python -B -m pytest test/al-race/test_members.py
"""
import os
import sys
import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import bounds as B, scalar as S, core as C, suite, race   # noqa: E402


def two_qubit(rng, r=4):
    return C.State(suite.ginibre(4, r, rng), (2, 2))


def wootters(st):
    return float(S.wootters_E(S.concurrence(st.rho)[0]))


# ---------------------------------------------------------------- caf with m

def test_caf_refuses_m_below_the_local_ranks():
    """The state of review r1: isotropic, 3 x 3. With m = 2 the old code returned 0.9049, above E_F <= 0.5557."""
    F = 0.6 + 0.4 / 9
    st = C.State(suite.iso(3, F), (3, 3))
    assert S.iso_lower(2, B.caf(st).record["Lambda"]) > 0.9 > S.iso_exact(3, F) + 0.3      # what m = 2 would give
    for m in (1, 2, 0, -1, 2.0, True):
        with pytest.raises(ValueError):
            B.caf(st, m=m)
    assert B.caf(st, m=3).value == B.caf(st).value <= S.iso_exact(3, F)


def test_caf_with_m_on_a_state_of_small_local_rank():
    """A rotated two-qubit isotropic state inside 4 x 4: m = 2 is allowed, valid, and better than m = 4."""
    rng = np.random.default_rng(2)
    q = suite.iso(2, 0.9)
    rho = np.zeros((16, 16), complex)
    ix = [0, 1, 4, 5]
    rho[np.ix_(ix, ix)] = q
    st = C.State(C.local(rho, C.haar_unitary(4, rng), C.haar_unitary(4, rng)), (4, 4))
    ex, v2, v4 = S.iso_exact(2, 0.9), B.caf(st, m=2).value, B.caf(st).value
    assert v2 <= ex + 1e-12 and v4 <= ex + 1e-12
    assert ex - v2 < 0.02 and v2 > v4


# ---------------------------------------------------------------- refusals

def test_state_refuses_nan_and_bad_dims():
    rho = np.eye(4) / 4 + 0j
    bad = rho.copy()
    bad[1, 1] = np.nan
    for r, dims in ((bad, (2, 2)), (rho * np.inf, (2, 2)), (rho, (2.0, 2.0)), (rho, (4,)), (rho, (-2, -2)), (rho, (True, 4))):
        with pytest.raises(C.DomainError):
            C.State(r, dims)


def test_continuity_refuses_rectangular():
    with pytest.raises(ValueError, match="dA == dB"):
        B.continuity(C.State(np.eye(6) / 6 + 0j, (2, 3)), V_iso=np.eye(2))


# ---------------------------------------------------------------- filter_caf, prover_roof

def test_filter_caf_below_wootters_and_equal_to_caf_for_the_trivial_filter():
    rng = np.random.default_rng(4)
    for k in range(6):
        st = two_qubit(rng, 2 + k % 3)
        ex = wootters(st)
        for side in "AB":
            Z = rng.standard_normal((2, 2)) + 1j * rng.standard_normal((2, 2))
            assert race.filter_caf(st, Z, side).value <= ex + 1e-6
            assert abs(race.filter_caf(st, np.eye(2), side).value - B.caf(st).value) < 1e-9


def test_filter_caf_exact_on_a_filtered_pure_state():
    """cos t|00> + sin t|11>: any filter diagonal in the Schmidt basis gives the average of the outcomes' entropies."""
    psi = np.array([np.cos(.4), 0, 0, np.sin(.4)])
    st = C.State(np.outer(psi, psi) + 0j, (2, 2))
    A = np.diag([1.0, 0.5])
    want = 0.0
    for K in (A, np.diag([0.0, np.sqrt(0.75)])):
        v = np.kron(K, np.eye(2)) @ psi
        p = v @ v
        want += p * C.entanglement(v / np.sqrt(p), 2, 2)
    got = race.filter_caf(st, A).value
    assert want - 5e-5 < got <= want + 1e-9 <= C.entanglement(psi, 2, 2)


def test_prover_roof_below_wootters():
    from alrace.external import prover_roof
    rng = np.random.default_rng(6)
    for r in (2, 4):
        st = two_qubit(rng, r)
        assert prover_roof(st).value <= wootters(st) + 1e-9


# ---------------------------------------------------------------- cubic_floor

def antisymmetric_ensemble(d):
    """The Werner state f = -1 (normalised projector on the antisymmetric space) and its ensemble of the pairs
    (|ij> - |ji>)/sqrt 2; every pure state of that space costs at least one bit, so E_F = 1."""
    V = []
    for i in range(d):
        for j in range(i):
            v = np.zeros((d, d), complex)
            v[i, j], v[j, i] = 2 ** -.5, -2 ** -.5
            V.append(v.ravel())
    V = np.array(V)
    w = np.full(len(V), 1 / len(V))
    return C.State((V.T * w) @ V.conj(), (d, d)), (w, V)


def test_cubic_floor_exact_on_the_antisymmetric_state():
    """d = 4, rank 6. All Schmidt probabilities in the support are at most 1/2 (the ceiling B); at the atoms they are
    1/2, 1/2, 0, 0, where the cubic meets the entropy. So the bound can reach E_F = 1 and must not pass it."""
    from alrace import copies
    st, ens = antisymmetric_ensemble(4)
    r = copies.cubic_floor(st, ens)
    assert abs(r.record["B"] - 0.5) < 1e-4
    assert r.value <= 1 + 1e-9
    assert r.value > 0.9


def test_cubic_floor_below_the_cost_of_an_ensemble():
    """Random states of rank 3 at d = 4, 5, 6: below the cost of the eigenvector ensemble, and positive somewhere."""
    from alrace import copies
    rng, top = np.random.default_rng(8), 0.0
    for d in (4, 5, 6):
        st = C.State(suite.ginibre(d * d, 3, rng), (d, d))
        w, V = np.linalg.eigh(st.rho)
        w, V = w[-3:], V[:, -3:].T
        r = copies.cubic_floor(st, (w, V))
        assert r.value <= float(w @ C.entanglement(V, d, d)) + 1e-9
        top = max(top, r.value)
    assert top > 0


# ---------------------------------------------------------------- a member that fails leaves a trace

def test_failed_member_is_recorded(monkeypatch):
    def broken(state, **kw):
        raise ArithmeticError("planted")
    monkeypatch.setattr(B, "caf", broken)
    st = C.State(suite.iso(3, 0.75), (3, 3))
    r = race.race(st, time_limit=3, use_optimised=False)
    assert dict(member="caf", error="ArithmeticError('planted')") in r["errors"]
    assert "caf" not in r["members"] and r["L"] <= S.iso_exact(3, 0.75) + 1e-9


def test_rankone_survives_a_refused_field(monkeypatch):
    """One field refused by the scalar ceiling with an ArithmeticError must not lose the member."""
    from alrace import rankone
    ln = rankone._prover()[0]
    true, calls = ln.ceiling, []

    def flaky(b, c, *grid):
        calls.append(1)
        if len(calls) == 1:
            raise ArithmeticError("tangent outside validated range")
        return true(b, c, *grid)
    monkeypatch.setattr(ln, "ceiling", flaky)
    psi = np.array([1, 0, 0, 1]) / np.sqrt(2)
    st = C.State(0.8 * np.outer(psi, psi) + 0.2 * np.eye(4) / 4 + 0j, (2, 2))
    r = rankone.rankone_lower(st, None, fit_iters=0)
    assert r.record["fields_refused"] == 1 and 0.3 < r.value <= wootters(st) + 1e-9


# ---------------------------------------------------------------- replay

def test_quantised_ensemble_has_the_exact_mean():
    from alrace.replayio import quantise, restore, ensemble
    rng = np.random.default_rng(1)
    rho = suite.ginibre(9, 5, rng)
    Y = rng.standard_normal((20, 9)) + 1j * rng.standard_normal((20, 9))
    q, s = quantise(Y, 10)
    Y2 = restore(q, s, 10, 9)
    assert np.abs(Y - Y2).max() <= 0.51 * np.sqrt(2) * s.max()       # half a step in each real part
    w, V = ensemble(rho, 5, Y2)
    assert np.abs((V.T * w) @ V.conj() - rho).max() < 1e-14


@pytest.mark.parametrize("name", ["random-d3-r4", "random-d20-r2", "random-d20-r4", "iso_rot-d20-t0.5", "iso_pert-d20-e0.01"])
def test_replay(name):
    import replay
    r = replay.replay(name)
    assert r["grade"] == "gold" and abs(r["L"] - r["node_L"]) < 2e-4
