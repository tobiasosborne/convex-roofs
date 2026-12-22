"""Tests of src/bk-steep/exact (certificate program 2).
Question: are the enclosures right against known digits, do the certificates hold on a sample, do false statements fail?
Command: bin/light -- .venv/bin/pytest -q test/bk-steep/test_exact.py
In two independent parts at the same time: the same with -k "enclosure or refus" and with -k "not enclosure and not refus".
The reference values of D are computed here from the formula of the SPEC in 60-digit decimal arithmetic, without the module's code."""
import json
import os
import random
import sys
from decimal import Decimal as Dec, getcontext
from fractions import Fraction as Fr

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "src", "bk-steep", "exact"))
import enclose as en                                                        # noqa: E402
import pairs as pr                                                          # noqa: E402
import partc as pc                                                          # noqa: E402

getcontext().prec = 60
I = en.I
DIGITS = {                                              # 40 digits, from tables
    "ln2": "0.6931471805599453094172321214581765680755",
    "ln3": "1.0986122886681096913952452369225257046475",
    "ln10": "2.3025850929940456840179914546843642076011",
    "e": "2.7182818284590452353602874713526624977572",
    "1/e": "0.3678794411714423215955237701614608674458",
    "sqrt2": "1.4142135623730950488016887242096980785697",
    "sqrt3": "1.7320508075688772935274463415058723669428",
    "pi": "3.1415926535897932384626433832795028841972",
}


def holds(iv, x, width=1 << 14):
    """The enclosure contains x (known to 40 digits) and is narrow."""
    x = Fr(x)
    s = Fr(1, 10 ** 38)
    lo, hi = iv.fr()
    return lo <= x + s and x - s <= hi and iv.hi - iv.lo < width


def D_ref(m, q, t):
    """D(t) from the SPEC, in Decimal."""
    m, q, t = Dec(m), Dec(q.numerator) / Dec(q.denominator), Dec(t.numerator) / Dec(t.denominator)
    u, K = 1 - q, m - 2
    al, be, g = (1 - t) / m, t * u / (m - 1), t * q
    s, P = 2 * al + g + be, ((g * be).sqrt() - al) ** 2
    x = (s + (s * s - 4 * P).sqrt()) / 2
    y = P / x
    mu, nu = max(al, be), min(al, be)
    pi = Dec(DIGITS["pi"])
    r = pi * pi / 3 * mu * ((nu / mu).ln() * K / 2).exp() / (K * (K - 1))
    S = -q * q.ln() - u * (u / (m - 1)).ln()
    return (-x * x.ln() - (y * y.ln() if y else 0) - K * ((al + be) * mu.ln() + 2 * nu + r) - (1 - t) * m.ln() - t * S)


def fr(d):
    return Fr(d)


# ---- enclosures ------------------------------------------------------------------------------------------------------
def test_enclosure_known_digits():
    assert holds(en.ln(2), DIGITS["ln2"]) and holds(en.LN2, DIGITS["ln2"])
    assert holds(en.ln(3), DIGITS["ln3"]) and holds(en.ln(10), DIGITS["ln10"])
    assert holds(en.ln(Fr(1, 10)), "-" + DIGITS["ln10"])
    assert holds(en.exp(1), DIGITS["e"]) and holds(en.exp(-1), DIGITS["1/e"])
    assert holds(en.sqrt(2), DIGITS["sqrt2"]) and holds(en.sqrt(3), DIGITS["sqrt3"])
    assert holds(en.PI, DIGITS["pi"])
    assert not holds(en.ln(2), "0.69314718055994530942")    # wrong in the 20th digit: the test can fail


def test_enclosure_random_against_decimal():
    rnd = random.Random(1)
    for _ in range(1500):
        x = Fr(rnd.randrange(1, 10 ** 12), rnd.randrange(1, 10 ** rnd.randrange(1, 12)))
        d = Dec(x.numerator) / Dec(x.denominator)
        assert holds(en.ln(x), d.ln())
        y = Fr(rnd.randrange(-40 * 10 ** 9, 5 * 10 ** 9), 10 ** 9)
        assert holds(en.exp(y), (Dec(y.numerator) / Dec(y.denominator)).exp(), 1 << 20)
        assert holds(en.sqrt(I.of(x)), d.sqrt(), 1 << 62)
    for j in range(128):                                # both ends of every table cell
        for x in (Fr(128 + j, 128), Fr(128 + j + 1, 128) - Fr(1, 10 ** 15)):
            assert holds(en.ln(x), (Dec(x.numerator) / Dec(x.denominator)).ln())


def test_enclosure_interval_operations():
    rnd = random.Random(2)
    for _ in range(1500):
        a, b, c, d = (Fr(rnd.randrange(-10 ** 6, 10 ** 6), 10 ** 5) for _ in range(4))
        a, b, c, d = min(a, b), max(a, b), min(c, d), max(c, d)
        X, Y = I.of(a, b), I.of(c, d)
        x, y = a + (b - a) * Fr(rnd.random()), c + (d - c) * Fr(rnd.random())
        assert (X + Y).contains(x + y) and (X - Y).contains(x - y) and (X * Y).contains(x * y) and X.sq().contains(x * x)
        assert (X * 7).contains(7 * x) and (X * -7).contains(-7 * x) and (1 - X).contains(1 - x)
        if c > 0:
            assert (X / Y).contains(x / y)
        lo, hi = X.dec(5)
        assert Fr(lo) <= a and Fr(hi) >= b
    for a, b in ((0, 1), (Fr(1, 5), Fr(1, 2)), (0, Fr(1, 9)), (Fr(1, 2), 3)):
        J = en.xlnx(I.of(a, b))
        for i in range(1, 50):
            z = Fr(a) + (Fr(b) - a) * Fr(i, 50)
            dz = Dec(z.numerator) / Dec(z.denominator)
            assert J.contains(fr(dz * dz.ln()))


def test_refusals():
    for bad in (lambda: en.ln(0), lambda: en.ln(-1), lambda: en.ln(0.5), lambda: en.ln(I(-1, 5)), lambda: en.sqrt(-1),
                lambda: en.exp(1.0), lambda: I(2, 1), lambda: I.of(1) / I(0, 1), lambda: en.xlnx(I(-1, 1)),
                lambda: pr.part_a(1), lambda: pr.part_a(75), lambda: pr.part_a(3.0), lambda: pr.tie(2), lambda: pr.part_b(2),
                lambda: pc.one_m(46), lambda: pc.one_m(47.0), lambda: pc.one_m(True), lambda: pc.uniform(46),
                lambda: pc.uniform(47)):
        with pytest.raises(en.Domain):
            bad()


# ---- (A) ----------------------------------------------------------------------------------------------------------------
def test_A_and_its_controls():
    for m in (2, 3, 10, 74):
        assert pr.part_a(m)["ok"]
    c, l3 = pr.propose_c(3), en.ln(3)
    assert pr.variance_bound(3, c, (l3 + en.LN2 * Fr(94, 100)).sq() / 4)[0]
    assert not pr.variance_bound(3, c, (l3 + en.LN2 * Fr(93, 100)).sq() / 4, 5000)[0]
    # for every c, not only this one: V(q,c) >= Var(q), and max 2 sqrt(Var) exceeds ln 3 + 0.93 ln 2 at m = 3
    assert (pr.variance_max(3)[2] - l3 - en.LN2 * Fr(93, 100)).pos()
    assert pr.part_a2()["ok"]
    assert not pr.part_a2(Fr(5, 100))["ok"] and not pr.part_a2(Fr(596, 10000), 100)["ok"]


# ---- (B) and the tie ----------------------------------------------------------------------------------------------------
def test_B_changes_sign_between_46_and_47():
    for m in (3, 10, 46, 47, 48, 100):
        assert pr.part_b(m)["ok"]
    a, b, _ = pr.tie(46)
    assert pr.crit(b, 46).neg()
    a, b, _ = pr.tie(47)
    assert pr.crit(a, 47).pos()


def test_tie_against_spec_and_closed_form():
    for m, q in ((47, "0.71199"), (100, "0.7281"), (1000, "0.7553"), (10 ** 4, "0.7677"), (10 ** 30, "0.7935")):
        assert abs(pr.tie(m)[0] - Fr(q)) < Fr(1, 10 ** len(q[2:]))
    rnd = random.Random(3)
    for _ in range(100):                                # README (4): the closed form of F
        m, q = rnd.randrange(3, 10 ** 6), Fr(rnd.randrange(5001, 9999), 10 ** 4)
        u, om = 1 - q, en.ln(Fr(m - 1, m))
        h = -en.xlnx(I.of(q)) - en.xlnx(I.of(u))
        G = en.ln(m) * (om - en.ln(u) - 2 * q) + om * (2 * u + en.ln(q)) + 2 * h - en.ln(q) * en.ln(u)
        d = G - pr.F(q, m)
        assert d.lo <= 0 <= d.hi and d.hi - d.lo < 1 << 24


# ---- (C) ----------------------------------------------------------------------------------------------------------------
def test_C_enclosure_of_D_contains_the_reference():
    rnd = random.Random(4)
    for m in (47, 60, 401):
        q = pr.tie(m)[0]
        cell = pc.Cell(m, I.of(q))
        for _ in range(150):
            t = Fr(rnd.randrange(1, 999), 1000)
            for half in (Fr(0), Fr(1, 5000)):
                a, b = I.of(t - half).lo, I.of(t + half).hi
                v = cell.D(a, b)
                assert v.contains(fr(D_ref(m, q, t)))
                if not half:
                    assert v.hi - v.lo < 1 << 40


def test_C_lemmas_are_lower_bounds_of_D():
    """Lemmas 3, 4, 5 against the reference at single points; this checks the hand steps of README.md numerically."""
    for m in (47, 80, 401, 10 ** 5):
        q = pr.tie(m)[0]
        p = pc.Par.one(m, I.of(q))
        T, Z = pc.lemma_tail(p), pc.lemma_zero(p, pc.C0)
        tk = 1 / (1 + (1 - q) * Fr(m, m - 1))           # alpha2 = beta2
        n = 0
        for i in range(1, 400):
            t = Fr(i, 400)
            D = fr(D_ref(m, q, t))
            if t >= tk:
                assert D >= (1 - t) * T.fr()[0]
                n += 1
            else:
                for w1 in pc.TANG:
                    assert D >= pc.lemma_mid(p, I.of(t), w1).fr()[0]
            s = t * pc.C0 / m
            Ds = fr(D_ref(m, q, s))
            assert Ds >= s * Z.fr()[0]
        s = pc.C0 / m
        low, E = pc.lemma_mid_low(p, pc.C0).fr()[0], pc.lemma_mid(p, I.of(s), Fr(1)).fr()
        assert low / m <= E[1] and n > 50


def test_C_single_m():
    for m in (47, 48, 100):
        assert pc.one_m(m)["ok"]


def test_C_fails_away_from_the_tie():
    """D is really negative near t = 1 for these q, and the certificate does not go through."""
    for q in (Fr(66, 100), Fr(69, 100)):
        t = I.of(Fr(999, 1000))
        assert pc.Cell(47, I.of(q)).D(t.lo, t.lo).neg()
        assert not pc.one_m(47, q)["ok"]


def test_C_uniform_and_its_controls():
    u = pc.uniform(401, 40)
    assert u["ok"] and u["S<c"]
    assert not pc.uniform(60, 40)["ok"]                 # the uniform argument is too weak there; one_m covers it
    # for large m the slope at t = 1 is ln(1/u) - 1 + O(ln m/m): it changes sign at q = 1 - 1/e = 0.632, far from the tie pair
    q, t = Fr(63, 100), I.of(Fr(999, 1000))
    assert not pc.lemma_tail(pc.Par.beyond(401, I.of(q))).pos()
    assert pc.Cell(401, I.of(q)).D(t.lo, t.lo).neg() and pc.Cell(10 ** 4, I.of(q)).D(t.lo, t.lo).neg()


def test_C_q_range_contains_the_tie_pairs():
    p0 = pc.q_range(401)
    for m in (401, 402, 1000, 10 ** 6, 10 ** 30):
        a, b, _ = pr.tie(m)
        assert p0 < a and b < pc.Q_HI


# ---- the stored run -----------------------------------------------------------------------------------------------------
def test_stored_run_is_complete():
    path = os.path.join(ROOT, "runs", "bk-steep", "exact.json")
    d = json.load(open(path))
    M1 = d["parameters"]["M1"]
    assert d["all_certified"] and all(d["verdict"].values())
    assert [int(k) for k in d["C"]] == list(range(47, M1 + 1)) and all(v["ok"] for v in d["C"].values())
    assert [int(k) for k in d["A"]] == list(range(2, 75)) and [int(k) for k in d["B"]] == list(range(3, M1 + 1))
    assert d["uniform"]["M"] == M1 + 1
    assert Fr(d["C"]["47"]["q*"][0]) <= pr.tie(47)[0]
