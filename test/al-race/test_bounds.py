"""Tests of every bound of src/al-race on instances with known answers, and of the refusals.
Run: bin/light -- .venv/bin/pytest test/al-race
"""
import os
import sys
import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import bounds as B, scalar as S, core as C, suite, race, presolve  # noqa: E402

RNG = np.random.default_rng(7)


def rot(rho, d):
    return C.local(rho, C.haar_unitary(d, RNG), C.haar_unitary(d, RNG))


# ---------------------------------------------------------------- scalar functions

@pytest.mark.parametrize("d", [2, 3, 5, 10, 20])
def test_iso_envelope_below_and_close_to_exact(d):
    for F in np.linspace(1 / d, 1, 23):
        lo = S.iso_lower(d, d * F)
        ex = S.iso_exact(d, F)
        assert lo <= ex + 1e-12
        assert ex - lo < 5e-5


def test_iso_envelope_monotone_and_convex():
    hx, hy = S.iso_envelope(7)
    assert np.all(np.diff(hy) >= -1e-15)
    sl = np.diff(hy) / np.diff(hx)
    assert np.all(np.diff(sl) >= -1e-9)


def test_R_is_nondecreasing_on_a_fine_grid():
    # the monotonicity used by the envelope (proof in nodes/al-race.md)
    for m in (3, 6, 11):
        g = np.linspace(1, m, 3001)
        R = S._candidates(m, g)
        assert np.all(np.diff(R) >= -1e-12)


def test_R_below_entropy_of_random_schmidt_vectors():
    for m in (3, 5, 8):
        for _ in range(200):
            mu = RNG.dirichlet(np.ones(m) * RNG.uniform(0.1, 2))
            lam = np.sqrt(mu).sum() ** 2
            assert S._candidates(m, np.array([lam]))[0] <= C.entropy_bits(mu) + 1e-12
            assert S.iso_lower(m, lam) <= C.entropy_bits(mu) + 1e-12


def test_werner_function_pure_state_inequality():
    # S(psi_A) >= eps2(-<psi|F|psi>) on random pure states (VW Eq. (56) pure-state step)
    for d in (2, 3, 4):
        Fm = suite.swap(d)
        for _ in range(300):
            k = RNG.integers(1, d * d + 1)
            psi = RNG.standard_normal(d * d) + 1j * RNG.standard_normal(d * d)
            psi[k:] = 0 if RNG.random() < 0.3 else psi[k:]
            psi /= np.linalg.norm(psi)
            f = np.real(psi.conj() @ Fm @ psi)
            assert C.entanglement(psi, d, d) >= float(S.eps2(max(0, -f))) - 1e-12


def test_wootters_against_formula_on_werner_qubits():
    for f in (-1, -0.6, -0.2):
        rho = suite.werner(2, f)
        C_, err = S.concurrence(rho[None])
        assert abs(float(S.wootters_E(C_[0])) - S.werner_exact(f)) < 1e-10


# ---------------------------------------------------------------- bounds with exact answers

@pytest.mark.parametrize("d,F", [(10, 2 / 3), (5, 0.9), (3, 0.5), (20, 0.5)])
def test_caf_exact_on_rotated_isotropic(d, F):
    st = C.State(rot(suite.iso(d, F), d), (d, d))
    ex = S.iso_exact(d, F)
    v = B.caf(st).value
    assert v <= ex + 1e-12 and ex - v < 5e-5
    if (d, F) == (10, 2 / 3):
        assert abs(v - 2.001126) < 2e-5
        assert B.cond(st).value < 0.2   # the conditional bound fails here (0.1938)


@pytest.mark.parametrize("d,f", [(3, -1.0), (5, -0.6), (10, -0.2)])
def test_frame_werner_exact_and_caf_not_on_rotated_werner(d, f):
    st = C.State(rot(suite.werner(d, f), d), (d, d))
    ex = S.werner_exact(f)
    v = B.frame_werner(st).value
    assert v <= ex + 1e-12 and ex - v < 1e-8
    assert B.caf(st).value < ex - 0.05     # CAF is not tight on Werner states


def test_frame_iso_dominated_by_caf():
    for _ in range(3):
        st = C.State(suite.ginibre(25, 6, RNG), (5, 5))
        assert B.frame_iso(st).value <= B.caf(st).value + 1e-9


def test_cond_exact_on_pure_states_and_valid():
    for d in (2, 3, 5):
        psi = RNG.standard_normal(d * d) + 1j * RNG.standard_normal(d * d)
        psi /= np.linalg.norm(psi)
        st = C.State(np.outer(psi, psi.conj()), (d, d))
        ex = C.entanglement(psi, d, d)
        v = B.cond(st).value
        assert v <= ex + 1e-12 and ex - v < 1e-6


def test_subspace_and_purity_on_pure_and_maximally_entangled_support():
    d = 4
    v = np.eye(d).reshape(-1) / 2
    st = C.State(np.outer(v, v).astype(complex), (d, d))
    assert abs(B.purity2(st, rank=1).value - 2) < 1e-4
    assert abs(B.subspace_overlap(st, rank=1).value - 2) < 1e-4


def test_subspace_bounds_valid_on_random_low_rank():
    # E_F <= sum p_i S(eigvec_i) (an ensemble); every lower bound must be below it
    for d, r in ((3, 2), (4, 3), (5, 4)):
        rho = suite.ginibre(d * d, r, RNG)
        st = C.State(rho, (d, d))
        w, V = np.linalg.eigh(rho)
        up = float((w * C.entanglement(V.T, d, d)).sum())
        for b in (B.subspace_overlap, B.purity2):
            assert b(st, rank=r).value <= up + 1e-9


def test_wootters_pairs_exact_on_two_qubits():
    for _ in range(5):
        rho = suite.ginibre(4, 4, RNG)
        st = C.State(rho, (2, 2))
        Cc, _ = S.concurrence(rho[None])
        assert abs(B.wootters_pairs(st).value - float(S.wootters_E(Cc[0]))) < 1e-6


def test_planted_blocks_exact_through_presolve():
    spec = dict(cls="blocks", name="blocks-d6-test", d=6, kind="b")
    st, ex = suite.build(spec)
    r = race.race(st, time_limit=5, use_optimised=False)
    assert r["presolve"]["n_blocks"] == 3
    assert r["L"] <= ex + 1e-9 and ex - r["L"] < 1e-4


def test_continuity_valid_on_perturbed_isotropic():
    d = 5
    rho = suite.perturb(rot(suite.iso(d, 0.7), d), 1e-3, RNG)
    st = C.State(rho, (d, d))
    fi = B.frame_iso(st)
    r = B.continuity(st, V_iso=fi.payload["V"])
    assert r.value <= S.iso_exact(d, 0.7) + 0.01   # E_F(rho) <= E_F(iso) + Winter
    assert r.value > 0


def test_race_never_above_exact_on_suite_d3():
    for spec in suite.instances(3):
        st, ex = suite.build(spec)
        r = race.race(st, time_limit=2)
        if ex is not None:
            assert r["L"] <= ex + 1e-9, spec["name"]
        for v in r["members"].values():
            if ex is not None:
                assert v <= ex + 1e-9


# ---------------------------------------------------------------- refusals

def test_state_refuses_bad_input():
    with pytest.raises(C.DomainError):
        C.State(np.eye(4) * 0.3, (2, 2))                       # trace
    with pytest.raises(C.DomainError):
        C.State(np.diag([1.2, -0.2, 0, 0]).astype(complex), (2, 2))   # not positive
    with pytest.raises(C.DomainError):
        m = np.eye(4) / 4 + 0j
        m[0, 1] = 0.1
        C.State(m, (2, 2))                                     # not Hermitian
    with pytest.raises(C.DomainError):
        C.State(np.eye(6) / 6, (2, 2))                         # shape


def test_frames_refuse_rectangular():
    st = C.State(np.eye(6) / 6 + 0j, (2, 3))
    with pytest.raises(ValueError):
        B.frame_iso(st)
    with pytest.raises(ValueError):
        B.frame_werner(st)


def test_purity2_refuses_large_symmetric_space():
    st = C.State(suite.ginibre(25, 25, RNG), (5, 5))
    with pytest.raises(ValueError):
        B.purity2(st, rank=25, max_sym=100)


# ---- ray-chart branch and bound (alrace.chart) ----

def test_chart_w0_two_qubits_below_exact():
    """W = 0: the bound is the least entanglement of a ray of the support, which is <= E_F."""
    from alrace import chart
    rng = np.random.default_rng(11)
    G = rng.standard_normal((4, 2)) + 1j * rng.standard_normal((4, 2))
    rho = G @ G.conj().T; rho /= np.trace(rho).real
    st = C.State(rho, (2, 2), "q2-r2")
    r = chart.chart_bnb(st, W=np.zeros((2, 2)), time_limit=20, tol=1e-6)
    ex = float(S.wootters_E(S.concurrence(rho)[0]))
    assert r.value <= ex + 1e-9
    # least entanglement in the support by dense sampling (an upper estimate of e(0))
    B = chart.RayBnB(st, W=np.zeros((2, 2)))
    z = rng.standard_normal((200000, 2)) + 1j * rng.standard_normal((200000, 2))
    assert r.record["e_low"] <= B.g_at(z).min() + 1e-9
    assert r.record["e_up"] - r.record["e_low"] <= 1e-5


def test_chart_rank2_gold_with_upper_witness():
    """Against the upper endpoint of the suite (skipped if the al-fast run is absent)."""
    import os
    from alrace import chart, suite, upper
    wd = os.path.join(upper.ROOT, "scratch", "al-race", "upper", "random-d3-r2")
    up = upper.load(wd) if os.path.exists(wd) else None
    if up is None:
        pytest.skip("no upper run for random-d3-r2")
    spec = [s for s in suite.instances(3) if s["name"] == "random-d3-r2"][0]
    st, _ = suite.build(spec)
    r = chart.chart_bnb(st, ensemble=(up[1], up[2]), time_limit=30, tol=1e-4)
    assert r.value <= up[0]["U"] + 1e-9
    assert up[0]["U"] - r.value <= 2e-3


def test_log_product_below_wootters_and_positive_on_npt():
    """Statement 3 of al-lower with an optimised Y: below the exact value on two qubits, > 0 on NPT."""
    from alrace import logtest
    rng = np.random.default_rng(5)
    for _ in range(3):
        G = rng.standard_normal((4, 3)) + 1j * rng.standard_normal((4, 3))
        rho = G @ G.conj().T; rho /= np.trace(rho).real
        st = C.State(rho, (2, 2), "q2")
        ex = float(S.wootters_E(S.concurrence(rho)[0]))
        r = logtest.log_product(st, iters=100, time_limit=10)
        assert r.value <= ex + 1e-9
        npt = np.linalg.eigvalsh(C.ptrans_B(rho, 2, 2))[0] < -1e-6
        if npt:
            assert r.record["search_value"] > 0


def test_mtree_below_exact_two_qubits():
    """The reduced-matrix tree (al-lower Statement 11) gives a valid floor: L <= E_F (Wootters)."""
    from alrace import mtree
    rng = np.random.default_rng(9)
    G = rng.standard_normal((4, 2)) + 1j * rng.standard_normal((4, 2))
    rho = G @ G.conj().T; rho /= np.trace(rho).real
    st = C.State(rho, (2, 2), "q2-r2")
    ex = float(S.wootters_E(S.concurrence(rho)[0]))
    T = mtree.MarginalTree(st, W=np.zeros((2, 2)))
    L, info = T.run(time_limit=5)
    assert L <= ex + 1e-9


def test_phi_eta_extension_is_concave_minorant():
    """The function used by chart.py: concave on R, below -y log2 y and >= 0 on [0, 1]."""
    from alrace.chart import _ent_F
    y = np.linspace(0, 1, 20001)
    for eta in (1e-2, 1e-5):
        X = np.zeros((len(y), 2, 2)); X[:, 0, 0] = y; X[:, 1, 1] = 1 - y
        F, t = _ent_F(X, 2, etas=(eta,))
        with np.errstate(divide='ignore', invalid='ignore'):
            H = -np.where(y > 0, y * np.log2(np.where(y > 0, y, 1)), 0) \
                - np.where(y < 1, (1 - y) * np.log2(np.where(y < 1, 1 - y, 1)), 0)
        assert (F[0] <= H + 1e-12).all() and (F[0] >= -1e-12).all()
        # concavity along a line through matrices with a negative eigenvalue
        Z = np.zeros((101, 2, 2)); s = np.linspace(-0.3, 1.3, 101); Z[:, 0, 0] = s; Z[:, 1, 1] = 1 - s
        Fz = _ent_F(Z, 2, etas=(eta,))[0][0]
        assert (np.diff(Fz, 2) <= 1e-9).all()


def test_moment_floor_rank4_gold_and_valid():
    """al-lower Statement 16 through alrace.moments: below U and gold on random-d3-r4 (skipped
    if the al-fast run is absent)."""
    from alrace import moments, upper
    wd = os.path.join(upper.ROOT, "scratch", "al-race", "upper", "random-d3-r4")
    up = upper.load(wd) if os.path.exists(wd) else None
    if up is None:
        pytest.skip("no upper run for random-d3-r4")
    spec = [s for s in suite.instances(3) if s["name"] == "random-d3-r4"][0]
    st, _ = suite.build(spec)
    r = moments.moment_floor(st, (up[1], up[2]), degree=8, max_side=1500)
    assert r.value <= up[0]["U"] + 1e-9
    assert race.gold(r.value, up[0]["U"])
    assert r.record["atom_loss"] <= up[0]["U"] - r.value + 1e-6   # the screen is a floor on the gap


def test_moment_atom_loss_zero_for_exact_entropy_like_minorant():
    """The polynomial is below -x log2 x, so its loss at any atoms is >= 0."""
    from alrace import moments
    import alrace.external as E
    E._roof()
    from moment_caps import entropy_coeff
    c = entropy_coeff([0.1, 0.4, 0.8])
    x = np.linspace(0, 1, 5001)
    p = sum(ci * x ** (n + 1) for n, ci in enumerate(c))
    with np.errstate(divide='ignore', invalid='ignore'):
        f = -np.where(x > 0, x * np.log2(np.where(x > 0, x, 1)), 0)
    assert (p <= f + 1e-12).all()


def test_rankone_below_wootters_on_two_qubits():
    """al-copies Statement 9 with two local penalties, through alrace.rankone: never above the
    exact value on random two-qubit states of full rank (Wootters), and positive on a noisy
    Bell state."""
    from alrace import rankone
    rng = np.random.default_rng(7)
    for k in range(4):
        G = rng.standard_normal((4, 4)) + 1j * rng.standard_normal((4, 4))
        psi = np.array([1, 0, 0, 1]) / np.sqrt(2) if k == 0 else None
        rho = G @ G.conj().T
        rho /= np.trace(rho).real
        if psi is not None:
            rho = 0.8 * np.outer(psi, psi) + 0.2 * np.eye(4) / 4
        st = C.State(rho, (2, 2))
        ex = float(S.wootters_E(S.concurrence(rho)[0]))
        r = rankone.rankone_lower(st, None, fit_iters=4)
        assert r.value <= ex + 1e-9
        if k == 0:
            assert r.value > 0.3


def test_white_noise_upper_above_rankone_lower():
    """On a pure state with white noise the prover's twirled preparation (upper) is above the
    rank-one certificate (lower), and the form is detected only for that class."""
    from alrace import rankone
    for name in ("noise-d3-p0.9", "random-d3-r4"):
        spec = [s for s in suite.instances(3) if s["name"] == name][0]
        st, _ = suite.build(spec)
        up = rankone.white_noise_upper(st)
        if name.startswith("random"):
            assert up is None
            continue
        lo = rankone.rankone_lower(st, None, fit_iters=4)
        assert lo.value <= up["U"]
        assert up["U"] - lo.value < 0.2


def test_copies_floor_rank4_matches_moment_floor_and_below_U():
    """al-copies through alrace.copies on random-d3-r4: below U, and with al-lower's nodes and
    the witness at the same copy number equal to bound 10 (two implementations of one bound)."""
    from alrace import copies, moments, upper
    wd = os.path.join(upper.ROOT, "scratch", "al-race", "upper", "random-d3-r4")
    up = upper.load(wd) if os.path.exists(wd) else None
    if up is None:
        pytest.skip("no upper run for random-d3-r4")
    spec = [s for s in suite.instances(3) if s["name"] == "random-d3-r4"][0]
    st, _ = suite.build(spec)
    ens = (up[1], up[2])
    S = moments.setup(st, ens)
    a = copies.copies_floor(st, ens, 8, 12, S=S, node_rule="propose")
    b = moments.moment_floor(st, ens, degree=8, orders=[12], S=S)
    # same eigenvalue problem; the two codes charge different (both valid) error terms, of the
    # size of al-lower's symbol error (about 8e-6 here)
    assert abs(a.record["levels"][0]["L"] - S["allowance"] - b.value) < 2e-5
    c = copies.copies_floor(st, ens, 8, 12, refit_iters=8, S=S, node_rule="quadrature")
    for r in (a, c):
        assert r.value <= up[0]["U"] + 1e-9
