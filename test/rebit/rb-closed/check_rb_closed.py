"""Do the closed rebit roofs and their attaining chords agree with independent values?

From the repository root:
bin/light -- .venv/bin/python -B test/rebit/rb-closed/check_rb_closed.py
"""

import cmath
import csv
import hashlib
import json
import math
import subprocess
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import linprog


ROOT = Path(__file__).resolve().parents[3]
SCRIPT = Path(__file__).resolve().relative_to(ROOT)
COMMAND = f"bin/light -- .venv/bin/python -B {SCRIPT}"
SEED = 4204
GRID = 2048
TABLE_TOL = 1e-10
ROUNDING = 8 * math.ulp(1.0)
RADII = (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 1)
COSTS = ("sq", "c3", "c4", "ent")


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def disc_point(m):
    radius = abs(m)
    if not math.isfinite(radius) or radius > 1 + ROUNDING:
        raise ValueError(f"mean outside the closed disc: {m}")
    return m / radius if radius > 1 else m


def entropy(s):
    if not 0 <= s <= 1:
        raise ValueError(f"entropy argument outside [0,1]: {s}")
    p = s * s / (2 * (1 + math.sqrt((1 - s) * (1 + s))))
    if p == 0:
        return 0.0
    return -(p * math.log(p) + (1 - p) * math.log1p(-p)) / math.log(2)


def table_formula(cost, m):
    m = disc_point(m)
    z, x = m.real, m.imag
    if cost == "sq":
        return z**2
    if cost == "c3":
        t = max(0.5, z, (math.sqrt(3) * abs(x) - z) / 2)
        return 4 * t**3 - 3 * t
    if cost == "c4":
        t = max(math.sqrt(0.5), abs(z), abs(x))
        return 8 * t**4 - 8 * t**2 + 1
    if cost == "ent":
        return entropy(abs(x))
    raise ValueError(f"unknown closed roof: {cost}")


def quadratic(f0, f1, f2, m):
    m = disc_point(m)
    harmonic = f0 + 2 * (f1 * m + f2 * m**2).real
    return harmonic - 2 * abs(f2) * (1 - abs(m)**2)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare_table(source):
    path = ROOT / f"runs/rebit/{source}/roof.csv"
    keys = {(r, j) for r in RADII for j in range(1 if r == 0 else 48)}
    seen = {cost: set() for cost in COSTS}
    errors = dict.fromkeys(COSTS, 0.0)
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            cost = row["cost"]
            if cost == "q4":  # The nonsymmetric quartic is outside this node.
                continue
            r, j = float(row["r"]), int(row["j"])
            m = complex(float(row["re_m"]), float(row["im_m"]))
            value = table_formula(cost, m)
            require((r, j) not in seen[cost], (source, cost, r, j, "duplicate"))
            seen[cost].add((r, j))
            require(abs(m - r * cmath.exp(2j * math.pi * j / 48)) < 1e-14,
                    (source, cost, r, j, "grid point"))
            err = abs(value - float(row["roof"]))
            require(err < TABLE_TOL, (source, cost, m, value, row["roof"]))
            errors[cost] = max(errors[cost], err)
    require(all(points == keys for points in seen.values()), f"{source}: incomplete grid")
    return {"file": str(path.relative_to(ROOT)), "sha256": sha256(path),
            "states_per_cost": len(keys), "max_abs_error_by_cost": errors}


def check_quadratics(rng):
    # Optimise over circle-grid weights using the boundary cost directly.
    w = np.exp(2j * np.pi * np.arange(GRID) / GRID)
    constraints = np.stack((np.ones(GRID), w.real, w.imag))
    max_lp = 0.0
    max_chord = 0.0
    max_mean = 0.0
    scales = [0, 1e-12] + [1] * 16
    for scale in scales:
        f0, a, b, c, d = rng.normal(size=5)
        f1, f2 = complex(a, b), scale * complex(c, d)
        m = rng.uniform(0, 0.95) * cmath.exp(2j * np.pi * rng.random())
        direction = 1j * cmath.exp(-0.5j * cmath.phase(f2))
        value = quadratic(f0, f1, f2, m)
        boundary_cost = f0 + 2 * (f1 * w + f2 * w**2).real
        sol = linprog(boundary_cost, A_eq=constraints, b_eq=[1, m.real, m.imag],
                      bounds=(0, None), method="highs")
        require(sol.success, sol.message)
        excess = sol.fun - value
        require(-1e-9 < excess < 1e-4, ("grid LP", excess))
        max_lp = max(max_lp, abs(excess))

        along, across = (m * direction.conjugate()).real, (m * direction.conjugate()).imag
        half_width = math.sqrt(1 - across**2)
        ends = direction * np.array([-half_width + 1j * across, half_width + 1j * across])
        weights = (1 + np.array([-1, 1]) * along / half_width) / 2
        require(np.min(weights) >= 0 and np.max(abs(abs(ends) - 1)) < 1e-14, "chord geometry")
        max_mean = max(max_mean, abs(weights @ ends - m))
        endpoint_costs = f0 + 2 * (f1 * ends + f2 * ends**2).real
        max_chord = max(max_chord, abs(weights @ endpoint_costs - value))
    require(max(max_mean, max_chord) < 1e-12, "quadratic chords")
    return {"trials": len(scales), "circle_grid": GRID, "radius_range": [0, 0.95],
            "includes_second_harmonic_multipliers": [0, 1e-12, 1],
            "grid_excess_limits": [-1e-9, 1e-4], "max_abs_grid_discrepancy": max_lp,
            "chord_tolerance": 1e-12, "max_chord_mean_error": max_mean,
            "max_chord_cost_error": max_chord}


def check_fisher(rng):
    # Read the ambient eigenvalue formula in the eigenbasis of the actual matrix.
    # Retain transitions from an occupied eigenstate to a zero eigenvalue.
    states = [0j, 1j, 1 + 0j, 0.6 + 0.8j]
    states += [rng.uniform() * cmath.exp(2j * np.pi * rng.random()) for _ in range(24)]
    max_error = 0.0
    for index, m in enumerate(states):
        a0, az, ax = rng.normal(size=3)
        if index == 4:
            az = ax = 0
        rho = np.array([[1 + m.real, m.imag], [m.imag, 1 - m.real]]) / 2
        A = np.array([[a0 + az, ax], [ax, a0 - az]])
        s, U = np.linalg.eigh(rho)
        # Diagonal pairs contribute zero, and the two off-diagonal terms are equal.
        qfi_over_four = (s[1] - s[0])**2 / s.sum() * abs((U.T @ A @ U)[0, 1])**2
        value = (az * m.imag - ax * m.real)**2
        alpha = complex(az, ax)
        from_fourier = quadratic(abs(alpha)**2 / 2, 0, -alpha.conjugate()**2 / 4, m)
        max_error = max(max_error, abs(value - qfi_over_four), abs(value - from_fourier))
    require(max_error < 1e-12, "Fisher and quadratic variance")
    return {"trials": len(states), "tolerance": 1e-12, "max_abs_error": max_error}


def check_sides():
    max_error = 0.0
    count = 0
    for k in (3, 4):
        b = math.cos(math.pi / k)
        for j in range(k):
            axis = cmath.exp(2j * math.pi * j / k)
            for t in (b - 1e-4, b, b + 1e-4, (1 + b) / 2, 1.0):
                # Include both side vertices and cap endpoints on the rim.
                for fraction in ((0,) if t < b else (-1, -0.75, 0, 0.25, 1)):
                    m = axis * complex(t, fraction * math.sqrt(1 - t**2))
                    expected = -1 if t <= b else math.cos(k * math.acos(t))
                    max_error = max(max_error, abs(table_formula(f"c{k}", m) - expected))
                    count += 1
    require(max_error < 1e-13, "sides, cap chords and rim")
    return {"trials": count, "side_offset": 1e-4, "tolerance": 1e-13,
            "max_abs_error": max_error}


def check_derivatives():
    with mp.workdps(80):
        def raw_entropy(s):
            p = (1 - mp.sqrt(1 - s*s)) / 2
            return -(p * mp.log(p) + (1-p) * mp.log1p(-p)) / mp.log(2)

        probes = ["1e-10", "0.001", "0.23", "0.5", "0.93", "0.9999999999"]
        max_error = [mp.mpf(0), mp.mpf(0)]
        for s in map(mp.mpf, probes):
            q = mp.sqrt(1 - s*s)
            u = mp.atanh(q)
            formulas = (s*u / (q*mp.log(2)), (u-q) / (q**3*mp.log(2)))
            for order, formula in enumerate(formulas, start=1):
                require(formula > 0, ("entropy derivative sign", order, s))
                max_error[order-1] = max(max_error[order-1], abs(formula - mp.diff(raw_entropy, s, order)))
        require(max(max_error) < mp.mpf("1e-55"), "entropy derivative")
        return {"decimal_precision": 80, "arguments": probes, "tolerance": 1e-55,
                "max_abs_errors": [float(error) for error in max_error]}


def main():
    for key, m, expected in (("sq", 0j, 0), ("c3", 0j, -1), ("c4", 0j, -1),
                              ("ent", 1j, 1), ("ent", -0.7, 0)):
        require(abs(table_formula(key, m) - expected) < 1e-15, ("anchor", key, m))
    for f, args in ((table_formula, ("c3", 1.01)), (table_formula, ("sq", math.nan)),
                    (table_formula, ("q4", 0)), (entropy, (-0.01,)), (entropy, (1.01,))):
        try:
            f(*args)
        except ValueError:
            continue
        raise AssertionError(("should reject", args))

    rng = np.random.default_rng(SEED)
    report = {
        "command": COMMAND, "checker_sha256": sha256(ROOT / SCRIPT),
        "base_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "status": "numerical", "seed": SEED, "disc_roundoff_allowance": ROUNDING,
        "table_tolerance": TABLE_TOL, "quadratics": check_quadratics(rng),
        "fisher": check_fisher(rng), "polygon_sides": check_sides(),
        "entropy_derivatives": check_derivatives(),
        "tables": {name: compare_table(name) for name in ("astra", "neon")},
    }
    out = ROOT / "runs/rebit/rb-closed/check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
