"""Pytest suite for the independent geometric rebit convex-roof solver (Neon).

Question:
    Verify input validation, derivative/curvature bounds, closed-form matches,
    geometric invariants (rotation, affine shift, convexity), self-healing
    certification on coarse grids, absence of forbidden libraries, and the
    exact output contract of runs/rebit/neon/roof.csv.

Command:
    bin/light -- .venv/bin/pytest test/rebit-neon
"""

from __future__ import annotations

import ast
import csv
import math
from pathlib import Path
import sys

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SRC_DIR = REPO_ROOT / "src" / "rebit-neon"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from analyze_table import CLOSED_FORMULAS  # noqa: E402
from costs import (  # noqa: E402
    BENCHMARK_COSTS,
    TWO_PI,
    _ent_interval_dist_bounds,
    make_trig_poly_cost,
)
from solver import solve_rebit_roof  # noqa: E402
from verify import Plane, verify_supporting_plane  # noqa: E402


# ---------------------------------------------------------------------------
# 1. Independence & dependency hygiene
# ---------------------------------------------------------------------------


def test_no_forbidden_imports() -> None:
    """Ensure src/rebit-neon uses no convex-hull library, LP/SDP solver, or other repo code."""
    forbidden_modules = {
        "scipy.spatial",
        "cvxpy",
        "pulp",
        "ortools",
        "rebit",
        "rebit_astra",
    }
    forbidden_scipy_opt = {"linprog", "minimize", "milp", "least_squares", "differential_evolution"}

    for py_file in sorted(SRC_DIR.glob("*.py")):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    for bad in forbidden_modules:
                        assert not (alias.name == bad or alias.name.startswith(bad + ".")), (
                            f"Forbidden import {alias.name!r} in {py_file.name}"
                        )
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                for bad in forbidden_modules:
                    assert not (mod == bad or mod.startswith(bad + ".")), (
                        f"Forbidden import from {mod!r} in {py_file.name}"
                    )
                if mod == "scipy.optimize":
                    for alias in node.names:
                        assert alias.name not in forbidden_scipy_opt, (
                            f"Forbidden scipy.optimize.{alias.name} in {py_file.name}"
                        )


# ---------------------------------------------------------------------------
# 2. Domain of validity & input refusal
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "bad_m",
    [
        1.0001 + 0.0j,
        -1.5 + 0.0j,
        0.8 + 0.8j,
        complex(math.nan, 0.0),
        complex(0.0, math.nan),
        complex(math.inf, 0.0),
        complex(0.0, -math.inf),
    ],
)
def test_refuses_invalid_bloch_number(bad_m: complex) -> None:
    with pytest.raises(ValueError):
        solve_rebit_roof(BENCHMARK_COSTS["sq"], bad_m)


def test_refuses_non_numeric_m() -> None:
    with pytest.raises(TypeError):
        solve_rebit_roof(BENCHMARK_COSTS["sq"], "0.5")  # type: ignore[arg-type]


def test_refuses_invalid_cost_and_interval_inputs() -> None:
    with pytest.raises(ValueError):
        make_trig_poly_cost("bad", "bad", 0.0, {0: 1.0}, {})
    with pytest.raises(ValueError):
        make_trig_poly_cost("bad", "bad", 0.0, {-2: 1.0}, {})
    with pytest.raises(ValueError):
        _ent_interval_dist_bounds(np.array([1.0]), np.array([0.5]))
    with pytest.raises(ValueError):
        verify_supporting_plane(BENCHMARK_COSTS["sq"], Plane(0.0, 0.0, 0.0), n_init=4)
    with pytest.raises(ValueError):
        verify_supporting_plane(BENCHMARK_COSTS["sq"], Plane(0.0, 0.0, 0.0), cert_tol=0.0)


# ---------------------------------------------------------------------------
# 3. Derivative & curvature interval bound checks
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("key", ["sq", "c3", "c4", "q4", "ent"])
def test_derivatives_match_finite_differences(key: str) -> None:
    cost = BENCHMARK_COSTS[key]
    # Stay slightly away from 0 and pi for 2nd finite difference on ent.
    th = np.linspace(0.15, math.pi - 0.15, 25)
    th = np.concatenate([th, th + math.pi])
    h = 1e-6
    df_num = (cost.f(th + h) - cost.f(th - h)) / (2.0 * h)
    d2f_num = (cost.df(th + h) - cost.df(th - h)) / (2.0 * h)
    assert np.max(np.abs(cost.df(th) - df_num)) < 1e-8
    assert np.max(np.abs(cost.d2f(th) - d2f_num)) < 1e-7


def test_ent_derivative_continuous_at_cusps() -> None:
    ent = BENCHMARK_COSTS["ent"]
    assert abs(float(ent.f(np.array(0.0)))) < 1e-15
    assert abs(float(ent.f(np.array(math.pi)))) < 1e-15
    assert abs(float(ent.df(np.array(0.0)))) < 1e-14
    assert abs(float(ent.df(np.array(math.pi)))) < 1e-14
    # Check small angles around 0
    eps = 1e-7
    assert abs(float(ent.df(np.array(eps)))) < 1e-5
    assert float(ent.df(np.array(eps))) > 0.0
    assert float(ent.df(np.array(-eps))) < 0.0


@pytest.mark.parametrize("key", ["sq", "c3", "c4", "q4", "ent"])
def test_d2f_interval_bounds_sound(key: str) -> None:
    cost = BENCHMARK_COSTS[key]
    rng = np.random.default_rng(42)
    a = rng.uniform(0.0, TWO_PI, size=60)
    b = a + rng.uniform(1e-3, 0.5, size=60)
    lo = cost.d2f_lower_on_interval(a, b)
    hi = cost.d2f_upper_on_interval(a, b)
    for ai, bi, loi, hii in zip(a, b, lo, hi):
        pts = np.linspace(ai, bi, 21)
        vals = cost.d2f(pts)
        finite = np.isfinite(vals)
        if np.any(finite):
            assert np.all(vals[finite] >= loi - 1e-12)
            assert np.all(vals[finite] <= hii + 1e-12)


# ---------------------------------------------------------------------------
# 4. Exact closed-form verification (post-hoc check only)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("key", ["sq", "c3", "c4", "ent"])
def test_matches_closed_formulas_on_diverse_points(key: str) -> None:
    cost = BENCHMARK_COSTS[key]
    ref_fn = CLOSED_FORMULAS[key]
    rng = np.random.default_rng(123)
    # Include origin, axes, diagonals, flat-face edges, r=0.999, boundary r=1, random interior.
    special = [
        0.0 + 0.0j,
        0.5 + 0.0j,
        -0.5 + 0.0j,
        0.0 + 0.5j,
        0.5 * math.sqrt(0.5) * (1.0 + 1.0j),
        math.sqrt(0.5) + 0.0j,
        0.999 + 0.0j,
        0.0 + 0.999j,
        0.999 * complex(math.cos(0.7), math.sin(0.7)),
        1.0 + 0.0j,
        complex(math.cos(1.23), math.sin(1.23)),
    ]
    radii = np.sqrt(rng.uniform(0.0, 0.98, size=30))
    angles = rng.uniform(0.0, TWO_PI, size=30)
    pts = special + [complex(r * math.cos(t), r * math.sin(t)) for r, t in zip(radii, angles)]

    for m in pts:
        sol = solve_rebit_roof(cost, m)
        expected = ref_fn(m.real, m.imag)
        assert abs(sol.roof - expected) < 1e-11, f"{key} at {m}: {sol.roof} vs {expected}"
        assert sol.err_est < 1e-11


def test_general_rotated_quadratic_closed_formula() -> None:
    """Check R_f(m) = u_f(m) - 2 |f_hat_2| (1 - |m|^2) for an arbitrary degree-2 cost."""
    a0 = 0.7
    a1, b1 = -0.4, 0.9
    a2, b2 = 0.6, -0.5
    cost = make_trig_poly_cost("quad_rot", "generic quadratic", a0, {1: a1, 2: a2}, {1: b1, 2: b2})
    fhat1 = 0.5 * complex(a1, -b1)
    fhat2 = 0.5 * complex(a2, -b2)

    rng = np.random.default_rng(7)
    for _ in range(25):
        r = math.sqrt(rng.uniform(0.0, 0.98))
        phi = rng.uniform(0.0, TWO_PI)
        m = complex(r * math.cos(phi), r * math.sin(phi))
        sol = solve_rebit_roof(cost, m)
        u_f = a0 + 2.0 * (fhat1 * m + fhat2 * m * m).real
        expected = u_f - 2.0 * abs(fhat2) * (1.0 - abs(m) ** 2)
        assert abs(sol.roof - expected) < 1e-11
        assert len(sol.atoms) == 2


# ---------------------------------------------------------------------------
# 5. Geometric invariants, coarse-grid self-healing, and degenerate cases
# ---------------------------------------------------------------------------


def test_rotation_equivariance_on_q4() -> None:
    """Rotating f by an irrational angle rotates the roof identically (no grid-alignment luck)."""
    shift = 1.23456789
    # Construct f_rot(theta) = q4(theta - shift)
    cos_c = {1: 0.1, 2: 0.4, 3: 0.5, 4: 0.6}
    sin_c = {2: 0.3, 3: -0.2, 4: 0.25}
    rot_cos: dict[int, float] = {}
    rot_sin: dict[int, float] = {}
    for n in range(1, 5):
        an = cos_c.get(n, 0.0)
        bn = sin_c.get(n, 0.0)
        cs = math.cos(n * shift)
        sn = math.sin(n * shift)
        # an cos(n(t-s)) + bn sin(n(t-s)) = (an cos + bn sin) cos(nt) + (an sin - bn cos?)
        # Wait: cos(nt - ns) = cos(nt)cos(ns) + sin(nt)sin(ns)
        #       sin(nt - ns) = sin(nt)cos(ns) - cos(nt)sin(ns)
        rot_cos[n] = an * cs - bn * sn
        rot_sin[n] = an * sn + bn * cs

    q4_rot = make_trig_poly_cost("q4_rot", "rotated q4", 0.0, rot_cos, rot_sin)
    q4 = BENCHMARK_COSTS["q4"]
    rot_factor = complex(math.cos(shift), math.sin(shift))

    for m in [0.0 + 0.0j, 0.3 + 0.2j, -0.5 - 0.3j, 0.7 - 0.1j, 0.9 * complex(math.cos(2.1), math.sin(2.1))]:
        s1 = solve_rebit_roof(q4, m)
        s2 = solve_rebit_roof(q4_rot, m * rot_factor)
        assert abs(s1.roof - s2.roof) < 1e-11


def test_affine_invariance_on_q4() -> None:
    """Adding an affine term a + b_z cos(t) + b_x sin(t) shifts R_f by a + b_z z + b_x x."""
    da, dbz, dbx = 1.7, -0.8, 1.3
    q4_shifted = make_trig_poly_cost(
        "q4_aff",
        "q4 + affine",
        da,
        {1: 0.1 + dbz, 2: 0.4, 3: 0.5, 4: 0.6},
        {1: dbx, 2: 0.3, 3: -0.2, 4: 0.25},
    )
    q4 = BENCHMARK_COSTS["q4"]
    for m in [0.0 + 0.0j, 0.3 + 0.2j, -0.4 + 0.5j, 0.85 - 0.2j]:
        s1 = solve_rebit_roof(q4, m)
        s2 = solve_rebit_roof(q4_shifted, m)
        expected_shift = da + dbz * m.real + dbx * m.imag
        assert abs((s2.roof - s1.roof) - expected_shift) < 1e-11


def test_convexity_and_self_healing_on_high_degree_cost() -> None:
    """Test Jensen convexity and verify self-healing works even from a very coarse grid."""
    rng = np.random.default_rng(999)
    cos_c = {n: float(rng.normal(0.0, 1.0 / n)) for n in range(1, 7)}
    sin_c = {n: float(rng.normal(0.0, 1.0 / n)) for n in range(1, 7)}
    cost = make_trig_poly_cost("deg6", "random degree-6", 0.0, cos_c, sin_c)

    # Check convexity along segments
    for _ in range(10):
        m1 = complex(*rng.uniform(-0.6, 0.6, size=2))
        m2 = complex(*rng.uniform(-0.6, 0.6, size=2))
        t = float(rng.uniform(0.1, 0.9))
        s1 = solve_rebit_roof(cost, m1)
        s2 = solve_rebit_roof(cost, m2)
        sm = solve_rebit_roof(cost, t * m1 + (1.0 - t) * m2)
        assert sm.roof <= t * s1.roof + (1.0 - t) * s2.roof + 1e-11
        assert sm.err_est < 1e-11

    # Self-healing from deliberately coarse grid (n_alpha=17, n_grid=19) must agree with default!
    for m in [0.0 + 0.0j, 0.25 - 0.35j, -0.5 + 0.4j]:
        s_fine = solve_rebit_roof(cost, m)
        s_coarse = solve_rebit_roof(cost, m, n_alpha=17, n_grid=19)
        assert abs(s_fine.roof - s_coarse.roof) < 1e-11
        assert s_coarse.err_est < 1e-11


def test_degenerate_quartic_flat_minimum() -> None:
    """f(theta) = (1 - cos theta)^2 = 3/2 - 2 cos(t) + (1/2) cos(2t) has a 4th-order zero at 0."""
    cost = make_trig_poly_cost("quartic_zero", "(1 - cos t)^2", 1.5, {1: -2.0, 2: 0.5}, {})
    for m in [0.0 + 0.0j, 0.5 + 0.0j, 0.99 + 0.0j, 0.3 + 0.4j]:
        sol = solve_rebit_roof(cost, m)
        expected = (1.0 - m.real) ** 2
        assert abs(sol.roof - expected) < 1e-11
        assert sol.err_est < 1e-11


# ---------------------------------------------------------------------------
# 6. Output contract check on runs/rebit/neon/roof.csv
# ---------------------------------------------------------------------------


def test_roof_csv_contract() -> None:
    csv_path = REPO_ROOT / "runs" / "rebit" / "neon" / "roof.csv"
    assert csv_path.exists(), f"Missing {csv_path}"

    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        lines = fh.read().splitlines()

    assert lines[0] == "cost,r,j,re_m,im_m,roof,err_est,atoms"
    assert len(lines) == 1 + 5 * 577

    seen_keys: set[tuple[str, str, int]] = set()
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            key = (row["cost"], row["r"], int(row["j"]))
            assert key not in seen_keys
            seen_keys.add(key)

            cost = BENCHMARK_COSTS[row["cost"]]
            z = float(row["re_m"])
            x = float(row["im_m"])
            roof = float(row["roof"])
            err_est = float(row["err_est"])

            assert math.isfinite(roof)
            assert 0.0 <= err_est <= 1e-11

            # Check >= 12 significant digits in formatted roof string (scientific notation 16 sig figs)
            mantissa = row["roof"].split("e")[0].lstrip("+-").replace(".", "")
            assert len(mantissa) >= 12

            atoms = [tuple(map(float, p.split(":"))) for p in row["atoms"].split(";")]
            assert 1 <= len(atoms) <= 3
            for th, w in atoms:
                assert 0.0 <= th < TWO_PI
                assert w >= 1e-9

            assert abs(sum(w for _, w in atoms) - 1.0) < 1e-12
            m_re = sum(w * math.cos(th) for th, w in atoms)
            m_im = sum(w * math.sin(th) for th, w in atoms)
            assert math.hypot(m_re - z, m_im - x) < 1e-12
            val = sum(w * float(cost.f(np.array(th))) for th, w in atoms)
            assert abs(val - roof) < 1e-12
