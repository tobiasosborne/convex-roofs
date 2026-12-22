"""Do the warm price, the bound and the cold limits of node qb-cooling hold? Closed forms first.
Command from the repository root (under a minute):
  nice -n 10 bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/cooling
"""
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erf, iv, ive

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src/qubit/cooling"))
import cooling as c  # noqa: E402

rng = np.random.default_rng(20261222)


def ball(n):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None] * (0.9 * rng.random(n) ** (1 / 3))[:, None]


# ------------------------------------------------------------ closed forms (Statement 1)
def test_hot_end():
    for r in ball(6):
        rho = np.linalg.norm(r)
        k = brentq(lambda k: 1 / np.tanh(k) - 1 / k - rho, 1e-6, 1e3)
        d = np.array([0.3, -0.2, 0.5])
        for tau in (0.5, 3.0):
            s = c.warm(lambda n: 0.7 + n @ d, r, tau, 120, 240)  # affine cost: same law, shifted price
            assert np.allclose(s["slope"], d + tau * k * r / rho, rtol=0, atol=1e-9)
            assert abs(s["price"] - (0.7 + d @ r + tau * (k * rho - np.log(np.sinh(k) / k)))) < 1e-10


def test_height_squared_centre():
    for tau in (2.0, 0.3, 0.01, 0.001):
        s = c.warm(lambda n: n[:, 2] ** 2, np.zeros(3), tau)
        assert abs(s["price"] + tau * np.log(np.sqrt(np.pi * tau) / 2 * erf(1 / np.sqrt(tau)))) < 1e-12
        assert np.abs(s["slope"]).max() < 1e-10


def test_height_costs_on_the_axis():
    phi = lambda z: z**4 - 0.7 * z**3 + 0.2 * z  # noqa: E731
    for s0, tau in ((0.3, 0.2), (-0.6, 0.05)):
        Z = lambda b, m=0: quad(lambda z: z**m * np.exp((b * z - phi(z)) / tau) / 2, -1, 1, epsabs=1e-14, epsrel=1e-12, limit=200)[0]  # noqa: E731
        b = brentq(lambda b: Z(b, 1) / Z(b) - s0, -6, 6, xtol=1e-14)
        s = c.warm(lambda n: phi(n[:, 2]), np.array([0, 0, s0]), tau)
        assert abs(s["price"] - (b * s0 - tau * np.log(Z(b)))) < 1e-10 and abs(s["slope"][2] - b) < 1e-8


def test_height_costs_off_the_axis():
    """Z = (1/2) int exp((b_z z - z^2)/tau) I_0(b_x sqrt(1-z^2)/tau) dz."""
    tau, r = 0.02, np.array([0.5, 0, 0.5])
    s = c.warm(lambda n: n[:, 2] ** 2, r, tau)
    bx, _, bz = s["slope"]
    a = lambda z: abs(bx) * np.sqrt(1 - z * z) / tau  # noqa: E731
    Z = quad(lambda z: np.exp((bz * z - z * z) / tau + a(z)) * ive(0, a(z)) / 2, -1, 1, epsabs=0, epsrel=1e-12, points=[0.5], limit=400)[0]
    assert abs(s["price"] - (bx * 0.5 + bz * 0.5 - tau * np.log(Z))) < 1e-10


def quartic(n):
    return n[:, 0] * n[:, 1] + 0.5 * n[:, 2] ** 3 - n[:, 0] ** 4 + 0.3 * n[:, 1] ** 2 * n[:, 2]


def test_gradient_and_hessian():
    r, tau, e = np.array([0.2, -0.3, 0.4]), 0.1, 1e-4
    s = c.warm(quartic, r, tau, 200, 400)
    P, p = s["points"], s["prob"]
    cov = ((P - r) * p[:, None]).T @ (P - r)
    for i in range(3):
        d = e * np.eye(3)[i]
        a, b = (c.warm(quartic, r + t * d, tau, 200, 400, start=s["slope"] / tau) for t in (1, -1))
        assert abs((a["price"] - b["price"]) / (2 * e) - s["slope"][i]) < 1e-7
        assert np.allclose((a["slope"] - b["slope"]) / (2 * e), tau * np.linalg.inv(cov)[i], rtol=1e-5, atol=1e-6)


# ------------------------------------------------------------ the bound (Statement 2)
def test_bound():
    """Costs with a known roof; M bounds the second derivative along great circles."""
    six = lambda n: (n[:, 1] * n[:, 2]) ** 2 + 4 * (n[:, 2] * n[:, 0]) ** 2 + 9 * (n[:, 0] * n[:, 1]) ** 2  # noqa: E731
    P, _ = c.grid(60, 120)
    u = np.array([c.frame(q)[0] for q in P])
    w = np.cross(P, u)
    e, M = 1e-3, 0.0
    for t in np.linspace(0, np.pi, 12, endpoint=False):
        v = np.cos(t) * u + np.sin(t) * w
        M = max(M, np.abs(six(np.cos(e) * P + np.sin(e) * v) + six(np.cos(e) * P - np.sin(e) * v) - 2 * six(P)).max() / e**2)
    cases = [(lambda n: n[:, 2] ** 2, 2.0, 1.0, lambda r: r[2] ** 2, r) for r in ball(4)]
    cases += [(six, 1.05 * M, 2.25, lambda r: 0.0, r) for r in 0.5 * ball(4)]
    assert all(np.abs(r).sum() < 1 for *_, r in cases[4:])  # inside the octahedron the roof is zero
    assert abs(six(P).max() - 2.25) < 0.01
    for f, M, osc, roof, r in cases:
        R = np.linalg.norm(r)
        for tau in (0.3, 0.03, 0.003):
            if np.cos(np.sqrt(tau) / 2) ** 2 < R:
                continue
            s = c.warm(f, r, tau)
            top = tau * np.log(1 / tau) + tau * (1.5 + M / 4 + R * osc / (3 * (1 - R)))
            assert -1e-12 <= s["mean_cost"] - roof(r) <= s["price"] - roof(r) <= top


# ------------------------------------------------------------ the footprint (Statements 3 to 5)
A6 = np.array([1, 1, 2, 2, 3, 3]) / 24
SIX = np.kron(np.eye(3), np.array([[1.0], [-1.0]]))


def octa(n):
    return (n[:, 1] * n[:, 2]) ** 2 + 4 * (n[:, 2] * n[:, 0]) ** 2 + 9 * (n[:, 0] * n[:, 1]) ** 2


def test_hessians_of_the_octahedral_cost():
    e = 1e-4
    for q, A in zip(SIX, A6):
        u, w = c.frame(q)
        at = lambda s, t: octa((np.sqrt(1 - s * s - t * t) * q + s * u + t * w)[None])[0]  # noqa: E731
        H = np.array([[at(e, 0) + at(-e, 0), (at(e, e) - at(e, -e)) / 2], [(at(e, e) - at(e, -e)) / 2, at(0, e) + at(0, -e)]]) / e**2
        assert abs(c.laplace_weight(H) - A) < 1e-6


def test_selection_on_the_octahedron():
    w, H = c.select_points(SIX, A6, np.zeros(3))
    assert np.allclose(w, np.array([1, 1, 2, 2, 3, 3]) / 12, rtol=0, atol=1e-12) and abs(H - np.log(2)) < 1e-12
    w, _ = c.select_points(SIX, A6, np.array([0.2, 0.1, -0.3]))
    assert np.allclose(w, [7 / 32, 3 / 160, 3 / 16, 7 / 80, 3 / 32, 63 / 160], rtol=0, atol=1e-12)
    w, _ = c.select_points(SIX, A6, np.array([0.5, 0.5, 0]))
    assert np.allclose(w, [0.5, 0, 0.5, 0, 0, 0], rtol=0, atol=1e-12)


def test_two_solvers_agree():
    """Whole-sphere rule against patches, same cost, tau where both apply."""
    r, tau = np.array([0.2, 0.1, -0.3]), 5e-4
    a = c.warm(octa, r, tau)
    b = c.warm_patches(octa, r, tau, SIX, reach=12.0, n=321)
    assert abs(a["price"] / tau - b["excess"]) < 1e-6
    assert np.allclose(a["slope"] / tau, b["beta"], rtol=0, atol=1e-4)


@pytest.mark.parametrize("r", [(0, 0, 0), (0.2, 0.1, -0.3), (0.5, 0.5, 0), (0.2, 0.3, 0.5)])
def test_price_and_law_of_isolated_contacts(r):
    w, H = c.select_points(SIX, A6, np.array(r))
    s = c.warm_patches(octa, r, 1e-7, SIX)
    assert abs(s["excess"] - np.log(1e7) - H) < 1e-5
    assert np.abs(s["weights"] - w).max() < 1e-5 and abs(s["mean_gap"] - 1) < 1e-5


def test_contact_circle_is_a_hot_rebit():
    r, tau = np.array([0.5, 0, 0.5]), 1e-6
    x = r[0] / np.sqrt(0.75)
    k = brentq(lambda k: iv(1, k) / iv(0, k) - x, 1e-6, 50)
    s = c.warm_band(lambda n: (n[:, 2] - 0.5) ** 2, r, tau, [0.5])
    assert abs(s["excess"] - 0.5 * np.log(1 / tau) - (np.log(2 / np.sqrt(np.pi)) + k * x - np.log(iv(0, k)))) < 1e-5
    assert abs(s["mean_gap"] - 0.5) < 1e-5


def test_creased_costs():
    """al-entropic, Statement 5(b): k = (1, 1, 2, 2) at the centre selects 2/3 on the pair +-x; and a mean off the centre."""
    four = SIX[:4]
    for k, r in (([8, 8, 16, 16], (0, 0, 0)), ([8, 32, 4, 16], (0.2, -0.1, 0))):
        k = np.array(k, float)
        g = lambda n: (k * (1 - n @ four.T) / 2).min(1)  # noqa: E731
        u = 0.01  # k_j dist^2 at angle u is k_j u^2/4 to leading order, so G_j = (k_j/2) I and A_j = 1/k_j
        for q, kj in zip(four, k):
            t = c.frame(q)[0]
            assert abs(g((np.cos(u) * q + np.sin(u) * t)[None])[0] / (kj * u * u / 4) - 1) < 1e-4
            assert abs(c.laplace_weight(kj / 2 * np.eye(2)) - 1 / kj) < 1e-14
        w, H = c.select_points(four, 1 / k, np.array(r))
        if r == (0, 0, 0):
            assert abs(w[0] + w[1] - 2 / 3) < 1e-12
        s = c.warm_patches(g, r, 1e-6, four)
        assert abs(s["excess"] - np.log(1e6) - H) < 1e-5 and np.abs(s["weights"] - w).max() < 1e-5
        assert abs(s["mean_gap"] - 1) < 1e-5
    with pytest.raises(c.Unresolved):  # wells too wide for their patches
        c.warm_patches(lambda n: g(n) / 16, r, 1e-6, four)


def test_circle_on_the_open_side_of_a_triangle():
    """Statement 7: three unequal wells, mean on the side joining the first two."""
    a = np.array([0.3, 2.0, 4.1])
    g = lambda t: (1 + 0.3 * np.sin(t)) * np.prod([1 - np.cos(t - x) for x in a], axis=0)  # noqa: E731
    e, w = 1e-4, np.array([0.35, 0.65])
    gam = (g(a + e) + g(a - e) - 2 * g(a)) / e**2
    H = (w * np.log(w * np.sqrt(2 * np.pi * gam[:2]))).sum()
    n, tau = 2**17, 1e-5
    t = 2 * np.pi * np.arange(n) / n
    P = np.stack([np.cos(t), np.sin(t), 0 * t], 1)
    r = np.array([w @ np.cos(a[:2]), w @ np.sin(a[:2]), 0])
    _, F, p = c.newton(P, -np.log(n) - g(t) / tau, r)
    assert abs(-F - 0.5 * np.log(1 / tau) - H) < 2e-4
    third = p[np.argmin([np.abs(np.angle(np.exp(1j * (t - x)))) for x in a], 0) == 2].sum()
    assert third < 1e-4


# ------------------------------------------------------------ refusals
def test_refusals():
    f = lambda n: n[:, 2] ** 2  # noqa: E731
    for bad in (dict(r=[0, 0, 1.0], tau=0.1), dict(r=[0, 0, 0.0], tau=0.0), dict(r=[0, 0, 0.0], tau=-1.0), dict(r=[0, 0.0], tau=0.1)):
        with pytest.raises(ValueError):
            c.warm(f, bad["r"], bad["tau"])
    with pytest.raises(c.Unresolved):
        c.warm(lambda n: octa(n), [0.2, 0.1, -0.3], 1e-6, 100, 200)
    with pytest.raises(ValueError):
        c.warm(lambda n: n[:, 2] / 0, [0, 0, 0], 0.1, 20, 40)
    with pytest.raises(ValueError):
        c.warm_patches(octa, [0, 0, 0], 0.1, SIX)  # patches too wide
    with pytest.raises(ValueError):
        c.select_points(SIX, A6, np.array([0.6, 0.6, 0]))  # outside the octahedron
    with pytest.raises(ValueError):
        c.laplace_weight(np.diag([1.0, 0.0]))
    with pytest.raises(ValueError):
        c.laplace_weight(np.diag([-1.0, -1.0]))  # positive determinant, but a maximum
    with pytest.raises(ValueError):
        c.warm_band(f, [0, 0, 0], 1e-4, [1.2])
    with pytest.raises(ValueError):
        c.warm_patches(f, [0, 0, 0], 1e-4, [[0, 0, 0.5]])


# ------------------------------------------------------------ the domain of the cold solvers (review, round 3)
def test_overlapping_patches_are_refused():
    """Two pairs of contacts at distance 2e-5: the patches nearly coincide, and the sum over patches counted their mass twice."""
    a, tau = 1e-5, 1e-4
    q = np.array([[np.sin(a), 0, np.cos(a)], [-np.sin(a), 0, np.cos(a)]])
    with pytest.raises(c.Unresolved, match="overlap"):
        c.warm_patches(lambda n: 1 - (n @ np.vstack([q, -q]).T).max(1), [0, 0, 0], tau, np.vstack([q, -q]))
    # one contact per pole: allowed, and the price at the centre is exact, -log int_0^1 e^{(z-1)/tau} dz
    poles = np.array([[0, 0, 1.0], [0, 0, -1.0]])
    s = c.warm_patches(lambda n: 1 - np.abs(n[:, 2]), [0, 0, 0], tau, poles)
    assert abs(s["excess"] + np.log(tau)) < 1e-9
    # just beyond twice the angle of the bounding caps the pair is accepted, just below it is refused
    for factor, ok in ((1.01, True), (0.99, False)):
        h = factor * 9 * np.sqrt(2 * tau)
        pair = np.array([[np.sin(h), 0, np.cos(h)], [-np.sin(h), 0, np.cos(h)]])
        g = lambda n: 1 - (n @ pair.T).max(1)  # noqa: E731
        if ok:
            assert np.allclose(c.warm_patches(g, pair.mean(0), tau, pair)["weights"], 0.5)
        else:
            with pytest.raises(c.Unresolved, match="overlap"):
                c.warm_patches(g, pair.mean(0), tau, pair)


def test_patches_refuse_a_tilt_that_reaches_their_edge():
    two, g = SIX[:2], lambda n: n[:, 1] ** 2 + n[:, 2] ** 2
    s, tau = c.warm(g, [0, 0, 0.02], 1e-4, 1200, 1200, check=False), 1e-4
    assert abs(c.warm_patches(g, [0, 0, 0.02], tau, two)["excess"] - s["price"] / tau) < 1e-9
    with pytest.raises(c.Unresolved, match="edge"):
        c.warm_patches(g, [0, 0, 0.085], tau, two)


def test_band_keeps_the_tilted_law():
    """g = z^2 at mean height m: the height is Gaussian about m, and the price is m^2/tau - log(sqrt(pi tau)/2)."""
    f, tau = lambda n: n[:, 2] ** 2, 1e-4  # noqa: E731
    exact = lambda m: m * m / tau - np.log(np.sqrt(np.pi * tau) / 2)  # noqa: E731
    assert abs(exact(0.135) - 186.9759524236) < 1e-9
    for m, heights in ((0.135, [0]), (0.135, [0, 0.135]), (0.7, [0, 0.7])):
        s = c.warm_band(f, [0, 0, m], tau, heights)
        assert abs(s["excess"] - exact(m)) < 1e-9 and abs(tau * s["beta"][2] - 2 * m) < 1e-9
    with pytest.raises(c.Unresolved):  # the rule is refined at 0 only and the law sits at 0.7
        c.warm_band(f, [0, 0, 0.7], tau, [0])


@pytest.mark.parametrize("bad", [np.nan, np.inf])
def test_costs_that_are_not_finite_are_refused(bad):
    near = lambda n: np.where(np.abs(n[:, 2]) < 0.001, bad, n[:, 2] ** 2)  # noqa: E731
    cap = lambda n: np.where(np.abs(n[:, 2]) > 1 - 1e-7, bad, 1 - np.abs(n[:, 2]))  # noqa: E731
    with pytest.raises(ValueError, match="finite"):
        c.warm_band(near, [0, 0, 0], 1e-4, [0])
    with pytest.raises(ValueError, match="finite"):
        c.warm_patches(cap, [0, 0, 0], 1e-4, [[0, 0, 1], [0, 0, -1]])
    with pytest.raises(ValueError, match="finite"):
        c.warm(near, [0, 0, 0], 0.1)
    seen = []

    def second(n):  # finite on the first grid, not on the rotated one
        seen.append(1)
        return n[:, 2] if len(seen) == 1 else np.full(len(n), bad)

    with pytest.raises(ValueError, match="finite"):
        c.warm(second, [0, 0, 0], 0.5, 60, 120)


def test_patches_refuse_mass_elsewhere():
    """A low broad minimum on the equator carries 98 percent of the mass and touches no patch (review round 4)."""
    poles = [[0, 0, 1], [0, 0, -1]]
    with pytest.raises(c.Unresolved):
        c.warm_patches(lambda n: (1 - n[:, 2] ** 2) * (1e-4 + n[:, 2] ** 2), [0, 0, 0], 1e-4, poles)
    s = c.warm_patches(lambda n: (1 - n[:, 2] ** 2) * (1e-2 + n[:, 2] ** 2) * 100, [0, 0, 0], 1e-4, poles)
    x, w = np.polynomial.legendre.leggauss(4000)  # height (1+x)/2, one hemisphere
    z = (1 + x) / 2
    assert abs(s["excess"] + np.log((w / 2) @ np.exp(-(1 - z**2) * (1e-2 + z**2) * 1e6))) < 1e-6


def test_band_azimuths():
    """One meridian fits any mean on itself; a second rule must not repeat it (review round 4)."""
    with pytest.raises(ValueError):
        c.warm_band(lambda n: n[:, 2] ** 2, [-0.975, 0, 0], 0.1, [0], nphi=1)
    from scipy.special import ive
    x, w = np.polynomial.legendre.leggauss(200)
    z, s = (1 + x) / 2, np.sqrt(1 - ((1 + x) / 2) ** 2)

    def dual(b):  # log of the partition function, less b times the mean
        e = np.exp(b * s - b) * ive(0, b * s) * np.exp(-(z**2) / 0.1)
        return np.log(w @ e / 2) + b - 0.975 * b
    from scipy.optimize import minimize_scalar
    exact = -minimize_scalar(dual, bounds=(1, 200), method="bounded", options=dict(xatol=1e-9)).fun
    assert abs(c.warm_band(lambda n: n[:, 2] ** 2, [-0.975, 0, 0], 0.1, [0])["excess"] - exact) < 1e-8
    wavy = lambda n: n[:, 2] ** 2 * (1 + 0.9 * ((n[:, 0] + 1j * n[:, 1]) ** 24).imag)  # noqa: E731
    with pytest.raises(c.Unresolved):
        c.warm_band(wavy, [0, 0, 0], 1e-4, [0], nphi=16)
