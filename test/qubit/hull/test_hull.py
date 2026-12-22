"""Does the hull code reproduce the closed forms of qb-hull, and does it refuse what it cannot treat?

Command: nice -n 10 bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/qubit/hull
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src/qubit/hull"))
from hull import (Cost, anatomy, fibonacci, minima, named, random_cost, reduced, roof, sampled_hull,  # noqa: E402
                  singleton_plane, singletons_on_circle, softest, solve_contacts, tetrahedra)

GRID = fibonacci(2000) @ np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3)))[0]


def height(a):
    """t_a of Statement 4(b) by bisection."""
    lo, hi = 0.0, 0.5
    for _ in range(60):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if np.sqrt(1 - t * t) * (1 - 2 * t) / (1 - t) > a else (lo, t)
    return (lo + hi) / 2


def test_derivatives_against_differences():
    c, rng = random_cost(4, 7), np.random.default_rng(0)
    p, h = rng.normal(size=(5, 3)), 1e-5
    for a in range(3):
        e = h * np.eye(3)[a]
        assert np.allclose((c(p + e) - c(p - e)) / (2 * h), c.grad(p)[:, a], atol=1e-7)
        assert np.allclose((c.grad(p + e) - c.grad(p - e)) / (2 * h), c.hess(p)[:, a], atol=1e-6)


@pytest.mark.parametrize("a", [0.0, 0.5, 0.9])
def test_two_tetrahedra_below_the_wall(a):
    c = named(f"wall:{a}")
    s = tetrahedra(c, GRID, c(GRID))
    assert len(s) == 2
    for t in s:
        z = np.sort(np.abs(t["pts"][:, 2]))
        assert np.allclose(z, [height(a)] * 3 + [1], atol=1e-9)


def test_wall_and_beyond():
    c = named("wall:1")
    m = [p for p, v in minima(c, np.zeros(3), GRID, c(GRID)) if v < 1e-10]
    assert len(m) == 5
    c = named("wall:1.1")
    assert len(tetrahedra(c, GRID, c(GRID))) == 3
    assert len([1 for p, v in minima(c, np.zeros(3), GRID, c(GRID)) if v < 1e-10]) == 2


def test_minus_xyz_has_the_five_tetrahedra_and_four_links():
    r = anatomy(named("xyz"), singletons=False)
    assert len(r["solids"]) == 5 and not r["trouble"] and len(r["links"]) == 8 and len(r["ends"]) == 12
    outer = [s for s in r["solids"] if np.linalg.norm(s["b"]) > 1e-6]
    for s in outer:
        far = s["pts"][np.argmin(s["pts"] @ s["pts"].sum(0))]
        q = [np.sort(s["pts"] @ s["pts"][i]) for i in range(4)]
        assert any(np.allclose(x[:3], (1 + 2 * 6**.5) / 6, atol=1e-8) for x in q), far


@pytest.mark.parametrize("name,count", [("octahedron", 6), ("cube", 8), ("ten", 10)])
def test_many_contacts(name, count):
    c, low = named(name), {"octahedron": -1, "cube": 1 / 3, "ten": 0}[name]
    fine = fibonacci(60000)
    m = [p for p, v in minima(c, np.zeros(3), fine, c(fine)) if v < low + 1e-9]
    assert len(m) == count and c(fine).min() > low - 1e-12


def test_roof_values():
    for r in ([0.1, 0.05, 0.3], [0.2, -0.1, -0.4], [0, 0, 0.7]):
        r = np.array(r)
        lo, hi, _, _ = roof(named("wall:0"), r)
        z, t = abs(r[2]), 0.5
        exact = -(1 - z * z)**1.5 if z < t else -(1 - t * t)**1.5 * (1 - z) / (1 - t)
        assert lo <= hi + 1e-9 and abs(lo - exact) < 1e-7 and abs(hi - exact) < 1e-7
    q = Cost({(2, 0, 0): 1.0, (0, 2, 0): 2.0, (0, 0, 2): -0.5, (1, 0, 0): 0.3})
    r = np.array([0.2, 0.3, -0.4])
    exact = 0.3 * r[0] + r[0]**2 + 2 * r[1]**2 - 0.5 * r[2]**2 - 0.5 * (1 - r @ r)
    lo, hi, _, _ = roof(q, r)
    assert abs(lo - exact) < 1e-7 and abs(hi - exact) < 1e-7


@pytest.mark.parametrize("r", [[0, 0, 0.998], [0, 0, -0.99999], [0.7, -0.5, 0.509]])
def test_roof_near_the_rim(r):
    """States outside the hull of the 200 starting points. The first with the cube is the second reader's input."""
    r = np.array(r)
    assert np.linalg.norm(r) < 1
    lo, hi, pts, w = roof(named("cube"), r)
    assert np.allclose(w @ pts, r, atol=1e-7) and abs(w.sum() - 1) < 1e-7
    assert lo <= hi + 1e-9 and hi - lo < 1e-7 and hi <= 1 + 1e-9
    lo, hi, _, _ = roof(Cost({(0, 0, 2): 1.0}), r)
    assert abs(lo - r[2]**2) < 1e-7 and abs(hi - r[2]**2) < 1e-7
    if r[0] == 0:                                            # on the axis of f_0, above the tetrahedron's base
        exact = -(3 / 4)**1.5 * (1 - abs(r[2])) / (1 / 2)
        lo, hi, _, _ = roof(named("wall:0"), r)
        assert abs(lo - exact) < 1e-7 and abs(hi - exact) < 1e-7


def test_roof_at_the_centre():
    lo, hi, _, _ = roof(named("cube"), [0, 0, 0])
    assert abs(lo - 1 / 3) < 1e-7 and abs(hi - 1 / 3) < 1e-7


@pytest.mark.parametrize("name", ["wall:0", "wall:0.9", "wall:1.1"])
def test_four_curves_of_triangles_end_at_a_tetrahedron(name):
    """Open one contact of a tetrahedron: the plane then touches at exactly the other three."""
    c = named(name)
    v = c(GRID)
    for t in tetrahedra(c, GRID, v):
        for s in range(4):
            open_at_s = np.linalg.solve(np.c_[np.ones(4), t["pts"]], -1e-3 * np.eye(4)[s])
            _, a, b, res = solve_contacts(c, np.delete(t["pts"], s, 0), t["b"] + open_at_s[1:])
            low = [x - a for _, x in minima(c, b, GRID, v)]
            assert res < 1e-11 and low[0] > -1e-11 and sum(x < 1e-9 for x in low) == 3


def test_one_point_contacts_without_following_a_curve():
    """-z^2: by Statement 7 the planes with one contact are those of the equator."""
    c = Cost({(0, 0, 2): -1.0})
    e = np.linalg.qr(np.random.default_rng(4).normal(size=(3, 3)))[0]
    found = singletons_on_circle(c, e, GRID, c(GRID))
    assert len(found) == 2 and all(abs(p[2]) < 1e-8 for p, _, _, _ in found)


@pytest.mark.parametrize("r", [[0.1, 0.05, 0.3], [0.6, 0.1, 0.3]])
def test_a_latitude_becomes_a_rebit(r):
    """Statement 6(b) with a change v without the symmetry of the latitude; error of order eps."""
    r = np.array(r)
    v = {(3, 0, 0): 1.0, (1, 2, 0): -3.0, (2, 0, 1): 1.0, (1, 0, 1): 0.7, (0, 1, 2): -0.8}
    s, rad = r[2], np.sqrt(1 - r[2]**2)
    th = 2 * np.pi * np.arange(4000) / 4000
    vs = sum(c * (rad * np.cos(th))**i * (rad * np.sin(th))**j * s**k for (i, j, k), c in v.items())
    from scipy.optimize import linprog
    rebit = linprog(vs, A_eq=np.array([np.ones(4000), np.cos(th), np.sin(th)]),
                    b_eq=[1, r[0] / rad, r[1] / rad], method="highs").fun
    err = []
    for eps in (0.04, 0.01):
        lo, hi, _, _ = roof(Cost({(0, 0, 2): 1.0} | {e: eps * c for e, c in v.items()}), r)
        assert hi - lo < 1e-6 * eps + 1e-8
        err.append(abs((hi - s * s) / eps - rebit))
    assert err[0] < 0.2 and err[1] < 0.45 * err[0] + 1e-5


def test_one_point_contacts_satisfy_the_rebit_equation():
    c = named("wall:0")                                      # meridian through a maximum of the cost
    p = np.array([-1.0, 0, 0])
    curvature, _, third = softest(c, p)
    b = singleton_plane(c, p)
    assert abs(third) < 1e-10
    assert (c(GRID) - GRID @ b).min() > c(p)[0] - p @ b - 1e-12


def test_random_cubic_curves_pair_up():
    r = anatomy(random_cost(3, 0))
    p = r["partner"]
    assert len(r["solids"]) == 1 and all(p[j] == i and i != j for i, j in enumerate(p)) and not r["trouble"]


def test_sampled_hull_is_a_lower_bound_partition():
    sim, b = sampled_hull(named("cube"), GRID[:300])
    v, g = named("cube")(GRID[:300]), GRID[:300]
    for s, slope in list(zip(sim, b))[:50]:
        assert (v - g @ slope - (v[s[0]] - g[s[0]] @ slope)).min() > -1e-9


@pytest.mark.parametrize("bad", [{(1, 0, 0): 1.0}, {(2, 0, 0): 1.0, (0, 2, 0): 1.0, (0, 0, 2): 1.0}, {},
                                 {(9, 0, 0): 1.0}, {(2, 0, 0): float("nan")}, {(-1, 0, 2): 1.0},
                                 {(2.5, 0, 0): 1.0}, {(2, 0): 1.0}, {(2, 0, float("nan")): 1.0},
                                 {(2, 0, 1): 0.1, (0, 2, 1): 0.1, (0, 0, 3): 0.1, (0, 1, 0): 3.0}])
def test_refuses(bad):
    with pytest.raises(ValueError):
        Cost(bad)


def test_roof_refuses_a_pure_state():
    with pytest.raises(ValueError):
        roof(named("cube"), [0, 0, 1])


def test_a_small_cost_is_not_affine():
    c = Cost({(0, 0, 2): 1e-10})
    assert c.size == 1e-10 and c([0, 0, 1])[0] == 1e-10
    assert Cost({(0, 0, 2): 1e-10, (0, 0, 1): 1.0, (0, 0, 0): 5.0}).size == 1e-10
    assert Cost({(2.0, 0, 0): 1.0}).exps.tolist() == [[2, 0, 0]]


def test_reduction_modulo_the_sphere():
    items = [((1, 2, 5), 0.3), ((0, 0, 4), -1.0), ((2, 0, 3), 0.7)]
    low = reduced(items)
    assert all(e[2] <= 1 for e in low)
    a = sum(c * np.prod(GRID**np.array(e), axis=1) for e, c in items)
    b = sum(float(c) * np.prod(GRID**np.array(e), axis=1) for e, c in low.items())
    assert np.allclose(a, b, atol=1e-13)


@pytest.mark.parametrize("scale", [1e-10, 1e6])
def test_searches_refuse_a_cost_out_of_scale(scale):
    c = Cost({(0, 0, 2): scale})
    for search in (lambda: roof(c, [0, 0, 0.5]), lambda: tetrahedra(c, GRID, c(GRID)), lambda: anatomy(c)):
        with pytest.raises(ValueError, match="rescale"):
            search()
