"""Question: Do the flat entropy roof, Fourier tail and logical Schur levels agree with independent calculations?
Command (from the repository root): bin/light -- .venv/bin/python -I test/rebit/rb-formation/check_rb_formation.py
"""

import csv
import json
import math
import subprocess
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.integrate import quad
from scipy.special import entr
from scipy.stats import binom

ROOT = Path(__file__).resolve().parents[3]
RUNS = ROOT / "runs/rebit"
SCRIPT = "test/rebit/rb-formation/check_rb_formation.py"
DEGREES = (1, 2, 3, 4, 8, 16, 32, 48, 64, 128)
LN2 = math.log(2)
SEED = 41037
FORMULA_TOL = 1e-12
LEVEL_TOL = 1e-7


def entropy(probabilities):
    return np.sum(entr(probabilities)) / LN2


def rim_cost(theta):
    # Evaluate each probability directly, including close to either pole.
    return (entr(np.sin(theta / 2) ** 2) + entr(np.cos(theta / 2) ** 2)) / LN2


def formation(s):
    if not 0 <= s <= 1:
        raise ValueError("the transverse radius must lie in [0,1]")
    t = s * s / (2 * (1 + math.sqrt((1 - s) * (1 + s))))
    return entropy([t, 1 - t])


def check_roof():
    rows = 0
    mean_error = cost_error = roof_error = 0.
    with (RUNS / "core/roof.csv").open() as source:
        for row in csv.DictReader(source):
            if row["cost"] != "ent":
                continue
            rows += 1
            m = complex(float(row["re_m"]), float(row["im_m"]))
            atoms = [tuple(map(float, s.split(":"))) for s in row["atoms"].split(";")]
            mean = sum(w * np.exp(1j * a) for a, w in atoms)
            value = sum(w * rim_cost(a) for a, w in atoms)
            mean_error = max(mean_error, abs(mean - m), abs(sum(w for _, w in atoms) - 1))
            cost_error = max(cost_error, abs(value - formation(abs(m.imag))))
            roof_error = max(roof_error, abs(formation(abs(m.imag)) - float(row["roof"])))
    assert rows and max(mean_error, cost_error, roof_error) < FORMULA_TOL
    return dict(source="runs/rebit/core/roof.csv", rows=rows, mean_error=mean_error,
                atom_cost_error=cost_error, roof_error=roof_error)


def check_fourier():
    def coefficient(n):
        if n == 0:
            return 2 - 1 / LN2
        if n % 2:
            return 0.
        return -1 / (LN2 * n * (n * n - 1))

    max_coefficient_error = 0.
    for n in range(65):
        integral = quad(lambda t: rim_cost(t) * math.cos(n * t), 0, math.pi,
                        epsabs=2e-13, epsrel=2e-13, limit=200)[0] / math.pi
        max_coefficient_error = max(max_coefficient_error, abs(integral - coefficient(n)))
    assert max_coefficient_error < FORMULA_TOL
    theta = np.linspace(0, math.pi, 16385)
    exact = rim_cost(theta)
    tails = {}
    for k in DEGREES:
        degree = k - k % 2
        tail = quad(lambda t: t ** degree * (1 - t) / (1 + t), 0, 1,
                    epsabs=1e-15, epsrel=1e-13)[0] / LN2
        coefficients = [coefficient(0)] + [2 * coefficient(n) for n in range(1, k + 1)]
        sampled = np.polynomial.chebyshev.chebval(np.cos(theta), coefficients)
        discrepancy = np.max(abs(sampled - exact))
        base = 1 / (2 * LN2 * (degree + 1) * (degree + 2))
        assert base <= tail <= base * (1 + 2 / (degree + 3))
        assert abs(discrepancy - tail) < FORMULA_TOL
        tails[k] = dict(tail=tail, sampled_max=discrepancy, scaled=k * k * tail)
    return dict(max_frequency=64, coefficient_error=max_coefficient_error,
                grid_points=len(theta), degrees=tails)


def occupations(N):
    if not isinstance(N, int) or N < 1:
        raise ValueError("N must be a positive integer")
    dims = np.array([math.comb(N, j) - (math.comb(N, j - 1) if j else 0)
                     for j in range(N // 2 + 1)])
    weights = []
    yield_per_pair = []
    for n in range(N + 1):
        block = dims[:min(n, N - n) + 1]
        conditional = block / math.comb(N, n)
        np.testing.assert_allclose(conditional.sum(), 1, atol=1e-15, rtol=0)
        weights.append(conditional)
        yield_per_pair.append(conditional @ np.log2(block) / N)
    return np.array(yield_per_pair), weights


def solve_level(N, z, x, yields):
    """Primal cone search over occupation probabilities and adjacent coherences."""
    if abs(complex(z, x)) > 1 + 4e-15:
        raise ValueError("the specified marginal lies outside the disc")
    if x == 0:
        return 0.
    if abs(complex(z, x)) >= 1 - 4e-15:
        weights = binom.pmf(np.arange(N + 1), N, (1 - z) / 2)
        return float(weights @ yields)
    p = cp.Variable(N + 1, nonneg=True)
    t = cp.Variable(N)
    n = np.arange(N)
    d = np.sqrt((n + 1) * (N - n)) / N
    cones = cp.SOC(p[:-1] + p[1:], cp.vstack([2 * t, p[:-1] - p[1:]]), axis=0)
    problem = cp.Problem(cp.Minimize(yields @ p),
                         [cp.sum(p) == 1, (1 - 2 * np.arange(N + 1) / N) @ p == z,
                          2 * d @ t >= abs(x), cones])
    problem.solve(solver="CLARABEL", tol_gap_abs=2e-9, tol_feas=2e-9, tol_gap_rel=2e-9)
    assert problem.status == cp.OPTIMAL, (N, z, x, problem.status)
    return float(problem.value)


def check_levels():
    source = json.loads((RUNS / "rb-bosons/levels.json").read_text())
    rows = [row for row in source["levels"] if row["cost"] == "ent"]
    selected = {(0.6, 5), (0.8, 12), (0.95, 17), (1., 5), (1., 12), (0., 0)}
    sample = {}
    cone_count = 0
    max_midpoint_error = max_outside = smallest_case_error = 0.
    for N in sorted({r["N"] for r in rows} | {1}):
        yields, conditionals = occupations(N)
        bell_p = binom.pmf(np.arange(N + 1), N, 0.5)
        bell = bell_p @ yields
        bell_labels = np.concatenate([p * q for p, q in zip(bell_p, conditionals)])
        assert abs(entropy(bell_labels) - N * (1 - bell)) < FORMULA_TOL
        assert N * (1 - bell) >= 0.5 * math.log2(N // 2 + 1) - FORMULA_TOL
        bound = math.log2((N // 2 + 1) * (N + 1 - N // 2)) / N
        sample[N] = dict(bell=bell, bound=bound)
        for row in (r for r in rows if r["N"] == N):
            # Check the proposed uniform inequality against every stored entropy level.
            assert -LEVEL_TOL <= row["gap"] <= bound + LEVEL_TOL
            if (row["r"], row["j"]) not in selected:
                continue
            theta = 2 * math.pi * row["j"] / 48
            z, x = row["r"] * math.cos(theta), row["r"] * math.sin(theta)
            value = solve_level(N, z, x, yields)
            cone_count += row["r"] < 1 and x != 0
            if (row["r"], row["j"]) == (0.8, 12):
                sample[N]["mixed"] = value
            if N == 2 or (N == 3 and abs(z) < 1e-15):
                s = abs(x)
                exact = 0 if N == 2 else (1 + s - math.sqrt((1 - s) * (1 + 3 * s))) / 12
                smallest_case_error = max(smallest_case_error, abs(exact - value))
            max_midpoint_error = max(max_midpoint_error, abs(value - row["level"]))
            max_outside = max(max_outside, row["low"] - value, value - row["high"])
    assert all("mixed" in sample[N] for N in (2, 3, 4, 8, 16, 32, 48))
    assert np.all(occupations(1)[0] == 0)
    assert max(max_outside, max_midpoint_error, smallest_case_error) < LEVEL_TOL
    return dict(source="runs/rebit/rb-bosons/levels.json", rows=len(rows),
                cone_programmes=cone_count, solver="CLARABEL",
                solver_gap_and_feasibility_tolerance=2e-9, selected=sorted(selected),
                max_midpoint_error=max_midpoint_error, max_outside_bracket=max_outside,
                smallest_case_error=smallest_case_error, mixed_roof=formation(0.8), levels=sample)


def check_entropy_accounting():
    rng = np.random.default_rng(SEED)
    gaps = []
    spinflip_error = 0.
    for N in range(1, 8):
        yields, conditionals = occupations(N)
        n = np.arange(N + 1)
        word_weight = np.array([w.bit_count() for w in range(2 ** N)])
        counts = np.bincount(word_weight)
        for rank in (1, N + 1):
            factors = rng.normal(size=(N + 1, rank)) + 1j * rng.normal(size=(N + 1, rank))
            factors /= np.linalg.norm(factors)
            gamma = factors @ factors.conj().T
            p = gamma.diagonal().real
            word_p = p[word_weight] / counts[word_weight]
            single_offdiag = np.sqrt((n[:-1] + 1) * (N - n[:-1])) @ gamma.diagonal(1) / N
            radius = 2 * abs(single_offdiag)
            h_words = entropy(word_p)
            gaps.append(h_words - N * formation(radius))
            h_labels = entropy(np.concatenate([t * q for t, q in zip(p, conditionals)]))
            assert abs(h_words - N * (p @ yields) - h_labels) < FORMULA_TOL
            # Wootters' spin flip restricted to the two logical basis vectors is -X.
            pop = (n / N) @ p
            rho = np.array([[1 - pop, single_offdiag], [single_offdiag.conjugate(), pop]])
            eigenvalues, vectors = np.linalg.eigh(rho)
            root = (vectors * np.sqrt(np.maximum(0, eigenvalues))) @ vectors.conj().T
            singular = np.linalg.svd(root @ root.conj()[::-1, :], compute_uv=False)
            spinflip_error = max(spinflip_error, abs(singular[0] - singular[1] - radius))
    assert min(gaps) >= -FORMULA_TOL and spinflip_error < FORMULA_TOL
    return dict(states=len(gaps), max_N=7, ranks="one and full",
                min_word_entropy_minus_N_formation=min(gaps), spinflip_error=spinflip_error)


def main():
    report = dict(script=SCRIPT, command="bin/light -- .venv/bin/python -I " + SCRIPT,
                  commit=subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                                 cwd=ROOT, text=True).strip(),
                  status="numerical", seed=SEED, formula_tolerance=FORMULA_TOL,
                  level_tolerance=LEVEL_TOL, roof=check_roof(), fourier=check_fourier(),
                  bosons=check_levels(), accounting=check_entropy_accounting())
    target = RUNS / "rb-formation/check.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
