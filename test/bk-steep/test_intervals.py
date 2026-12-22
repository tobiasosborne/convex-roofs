"""Question: does certificate program 1 (src/bk-steep/intervals) enclose what it says, refuse what is false, and refuse input outside its domain?
Command: bin/light -- .venv/bin/pytest -q test/bk-steep/test_intervals.py"""
import json, sys
from fractions import Fraction as Fr
from pathlib import Path
import pytest
from mpmath import mp, mpf

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/bk-steep/intervals"))
import iv_a, iv_c, iv_tie, iv_uniform as iu                          # noqa: E402
from iv_core import DomainError, I, dec, frac, hi, iv, lo, log, neg, pos, xlogx      # noqa: E402

DIG = 50


def spec_D(m, q, t):
    """D copied from SPEC.md, in 50-digit floating point, with none of the rewriting of the README."""
    u, K, ln = 1 - q, m - 2, mp.log
    a, b, g = (1 - t) / m, t * u / (m - 1), t * q
    s, P = 2 * a + g + b, (mp.sqrt(g * b) - a)**2
    d = mp.sqrt(s * s - 4 * P); x, y = (s + d) / 2, (s - d) / 2
    mu, nu = max(a, b), min(a, b)
    r = mp.pi**2 / 3 * mu * (nu / mu)**(mpf(K) / 2) / (K * (K - 1))
    f = lambda v: v * ln(v) if v > 0 else mpf(0)
    Sq = -q * ln(q) - u * ln(u / (m - 1))
    return -f(x) - f(y) - K * ((a + b) * ln(mu) + 2 * nu + r) - (1 - t) * ln(m) - t * Sq


def inside(v, x, slack=mpf(10)**-40): return lo(x) - slack <= v <= hi(x) + slack


# interval helpers -------------------------------------------------------------------------------------------------------------------------
def test_endpoints_are_exact_and_output_is_outward():
    x = I(1) / 3
    assert frac(lo(x)) < Fr(1, 3) < frac(hi(x)) and frac(hi(x)) - frac(lo(x)) < Fr(1, 2**85)
    a, b = dec(x, 6); assert (a, b) == ("0.333333", "0.333334")
    assert dec(-x, 6) == ["-0.333334", "-0.333333"]


def test_log_and_xlogx():
    with mp.workdps(DIG):
        for v in (Fr(1, 10**9), Fr(1, 7), Fr(1), Fr(355, 113)):
            assert inside(mp.log(mpf(v.numerator) / v.denominator), log(I(v)), 0)
        for a, b in ((0, .1), (0, .5), (.1, .3), (.3, .9), (0, 2)):
            X = xlogx(I(a, b))
            for k in range(41):
                v = mpf(a) + (mpf(b) - a) * k / 40
                assert inside(v * mp.log(v) if v else mpf(0), X, 0)


# tie, (B), pi_m ---------------------------------------------------------------------------------------------------------------------------
def test_tie_known_values_and_equations():
    for m, q0 in ((47, .71199), (100, .7281), (1000, .7553), (10**4, .7677)):          # SPEC.md
        q, c = iv_tie.tie(m)
        assert abs(float(q.mid) - q0) < 6e-5
        with mp.workdps(DIG):
            Q, u, N = mpf(lo(q)), 1 - mpf(lo(q)), m - 1
            C = mp.log(N / (Q * u)) / 2 - 1
            assert inside(C, c)
            V = Q * (-mp.log(Q) - C)**2 + u * (mp.log(N / u) - C)**2
            assert abs(V - (mp.log(m) - C)**2) < mpf(10)**-14
            assert inside(V - (mp.log(m) - C)**2, iv_tie.tie_function(m, iv.mpf(lo(q))), 0)


def test_B_changes_sign_between_46_and_47():
    assert [iv_tie.record(m)["sign"] for m in (3, 10, 45, 46, 47, 48, 100)] == [1, 1, 1, 1, -1, -1, -1]


def test_pi_m():
    q, p = iv_tie.spread(2)
    assert abs(float((p / log(I(2))).mid) - 1.912273288953) < 1e-11
    for m in (2, 3, 10, 46):
        _, p = iv_tie.spread(m)
        with mp.workdps(30):
            grid = max(2 * mp.sqrt(x * (1 - x)) * abs(mp.log(x * (m - 1) / (1 - x))) for x in (mpf(k) / 3000 for k in range(1, 3000)))
        assert hi(p) - mpf(10)**-5 < grid <= hi(p)


# (A) --------------------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("m", [2, 3, 4, 20, 74])
def test_A_first(m): assert iv_a.first(m)[0]


def test_A_first_controls():
    assert not iv_a.first(3, constant=Fr(93, 100))[0]
    assert iv_a.first(3, constant=Fr(95, 100))[0]
    assert not iv_a.first(3, c=Fr(8, 10))[0]                          # a bad centre
    assert not iv_a.first(74, c=0)[0]
    # log2(3) + 0.93 fails for every c, since V >= Var
    assert pos(iv_tie.spread(3)[1] / log(I(2)) - log(I(3)) / log(I(2)) - I(Fr(93, 100)))


def test_A_second():
    assert iv_a.second()[0]
    assert not iv_a.second(M0=100)[0]
    assert not iv_a.second(left=1 / 32)[0]


# (C), one m -------------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("m", [47, 48, 300])
def test_D_and_derivative_against_the_specification(m):
    q, _ = iv_tie.tie(m); f = iv_c.OneM(m, q)
    with mp.workdps(DIG):
        Q = lo(q)
        for t in (2**-20, .01, .1, .24, .3, .5, .75, .77, .79, .85, .95, 1 - 2**-20):
            D, d = f.D(I(t)), f.dD(I(t))
            assert inside(spec_D(m, Q, mpf(t)), D) and hi(D) - lo(D) < 1e-13
            assert inside(mp.diff(lambda s: spec_D(m, Q, s), mpf(t), h=mpf(10)**-15), d, mpf(10)**-13)
        assert abs(spec_D(m, Q, mpf(0))) < mpf(10)**-45 and abs(spec_D(m, Q, mpf(1))) < mpf(10)**-45


def test_derivative_on_cells_contains_samples():
    m = 60; q, _ = iv_tie.tie(m); f = iv_c.OneM(m, q); n = 0
    with mp.workdps(DIG):
        for k in range(64):
            g = f.dD(I(k / 64, (k + 1) / 64))
            if g is None: continue
            n += 1
            for j in (1, 7, 13):
                assert inside(mp.diff(lambda s: spec_D(m, lo(q), s), (k + mpf(j) / 14) / 64, h=mpf(10)**-15), g)
    assert n > 40


@pytest.mark.parametrize("m", [47, 48, 60, 100, 1000])
def test_C_certified(m): assert iv_c.certify(m)[0] == "certified"


def test_C_least_slope_at_47():
    assert abs(float(iv_c.OneM(47, iv_tie.tie(47)[0]).dD(I(1)).mid) + 0.0435444) < 1e-7


@pytest.mark.parametrize("shift", ["-0.02", "-0.05", "-0.1"])
def test_C_refuted_away_from_the_tie(shift):
    q = iv_tie.tie(47)[0] + I(shift)
    assert iv_c.certify(47, q)[0] == "refuted"
    with mp.workdps(DIG): assert spec_D(47, lo(q), 1 - mpf(10)**-3) < 0


def test_C_refuted_for_small_m():
    assert iv_c.certify(10)[0] == iv_c.certify(20)[0] == "refuted"


def test_a_wide_q_is_not_certified():
    assert iv_c.certify_curve(iv_c.OneM(47, I(Fr(6, 10), Fr(8, 10))), iv_c.T0, iv_c.T1)[0] == "undecided"


# (C), all m > M1 --------------------------------------------------------------------------------------------------------------------------
def at_m(m):
    """The uniform formulas at one m: the boxes for 1/m, ln m/m, 1/sqrt m shrunk to points."""
    U = iu.Uniform(max(100, m - 1)); U.e = 1 / I(m); U.re = iv.sqrt(U.e); U.l = log(I(m)) * U.e; U.zeta = I(m) / (m - 1)
    return U


@pytest.mark.parametrize("m", [101, 1001, 10**9])
def test_uniform_formula_is_D(m):
    U = at_m(m); q, _ = iv_tie.tie(m)
    with mp.workdps(DIG):
        for t in (1 / 16, .3, .6, .79, .9, .99):
            assert inside(spec_D(m, lo(q), mpf(t)), U.D(I(t), q))
            if t > .85: assert inside(mp.diff(lambda s: spec_D(m, lo(q), s), mpf(t), h=mpf(10)**-15), U.dD_right(I(t), q), mpf(10)**-13)


@pytest.mark.parametrize("M1", [200, 1000])
def test_uniform_certified(M1):
    r = iu.certify(M1); assert r["verdict"] == "certified" and r["q_interval_proved"]
    q1, q2 = map(Fr, r["q_interval"])
    for m in (M1 + 1, 10 * M1, 10**9, 10**30):
        q, _ = iv_tie.tie(m); assert q1 < frac(lo(q)) and frac(hi(q)) < q2


def test_small_t_bound_is_below_D():
    U = iu.Uniform(1000)
    with mp.workdps(DIG):
        for m in (1001, 10**5, 10**12):
            q = lo(iv_tie.tie(m)[0]); near, end1, end2 = U.small_t(iv.mpf(q), 1 / 16)
            for t in (mpf(1) / m / 100, mpf(1) / m, mpf(2) / m, mpf(10) / m, mpf(1) / 100, mpf(1) / 16):
                if t > mpf(1) / 16: continue
                assert spec_D(m, q, t) / t > (near if t * m <= 2 else min(end1, end2))


def test_uniform_controls():
    assert iu.certify(1000, qbox=(Fr(60, 100), Fr(61, 100)))["verdict"] != "certified"
    assert iu.certify(1000, qbox=(Fr(65, 100), Fr(797, 1000)))["verdict"] != "certified"
    assert iu.certify(100)["verdict"] != "certified"                   # the crude bounds are too weak there
    U = iu.Uniform(1000)
    assert U.tie_sign(Fr(7968, 10000)) != 1 and U.tie_sign(Fr(77, 100)) == 0 and U.tie_sign(Fr(7547, 10000)) == -1
    assert not iu.certify(1000, qbox=(Fr(7547, 10000), Fr(797, 1000)))["q_interval_proved"]


# refusals ---------------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("call", [
    lambda: iv_tie.tie(2), lambda: iv_tie.tie(47.0), lambda: iv_tie.tie(True), lambda: iv_tie.spread(1), lambda: iv_a.first(1),
    lambda: iv_a.second(left=0), lambda: iv_c.certify(3), lambda: iv_c.certify(47, I(Fr(1, 3))), lambda: iv_c.OneM(47, I(Fr(1, 2), 1)),
    lambda: iu.Uniform(99), lambda: iu.Uniform(1000).tie_sign(Fr(1, 2)), lambda: iu.Uniform(1000).small_t(I(Fr(3, 4)), 1 / 8), lambda: log(I(0, 1))])
def test_refusals(call):
    with pytest.raises(DomainError): call()


# the committed output ---------------------------------------------------------------------------------------------------------------------
def test_the_run_covers_everything():
    r = json.loads((ROOT / "runs/bk-steep/intervals.json").read_text())
    assert all(v is True for v in r["verdicts"].values()) and len(r["verdicts"]) == 5
    assert sorted(map(int, r["A"]["per_m"])) == list(range(2, 75)) and sorted(map(int, r["small_m"])) == list(range(2, 47))
    assert sorted(map(int, r["large_m"])) == list(range(47, r["M1"] + 1)) and r["uniform"]["M1"] == r["M1"]
    q, c = iv_tie.tie(47); assert r["large_m"]["47"]["q"] == dec(q) and r["large_m"]["47"]["c"] == dec(c)
