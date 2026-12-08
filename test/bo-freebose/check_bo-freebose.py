"""Do the fixed-ray sum, finite condensate law and whole-state bound agree with direct checks?

Run from the repository root:
bin/light -- .venv/bin/python test/bo-freebose/check_bo-freebose.py
It writes its output, with parameters and commit, to runs/bo-freebose/check.txt (quoted by the node).
"""

from fractions import Fraction
from math import comb, cos, exp, expm1, factorial, log1p, pi, prod, sin, sinh, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import roots_legendre


def fixed_ray_sum(eigenvalues):
    return factorial(len(eigenvalues) - 1) * sum(
        exp(k) / prod(k - other for j, other in enumerate(eigenvalues) if j != i)
        for i, k in enumerate(eigenvalues)
    )


def test_partitions():
    t = 1.25
    sphere, _ = quad(lambda angle: exp(t * cos(angle)) * sin(angle) / 2, 0, pi)
    qubit = sinh(t) / t
    assert max(abs(qubit - sphere), abs(qubit - fixed_ray_sum([-t, t]))) < 1e-12
    print(f"qubit t={t}, Z={qubit:.10f}, Bloch quadrature error={abs(qubit - sphere):.2e}, "
          "tol=1e-12")

    # Integrate at a double eigenvalue, and independently take the limit of the vertex sum.
    h, x = sp.symbols("h x", real=True)
    split = 2 * (
        sp.exp(-h) / ((-2 * h) * (-h - 1)) + sp.exp(h) / (2 * h * (h - 1))
        + sp.E / ((1 + h) * (1 - h))
    )
    confluent = sp.integrate(2 * (1 - x) * sp.exp(x), (x, 0, 1))
    assert sp.simplify(sp.limit(split, h, 0) - confluent) == 0
    print(f"qutrit (0,0,1) confluent Z={confluent} (exact)")

    # The matrix exchanging e_1 and e_3 and killing e_2 has eigenvalues -1,0,1.
    seed, samples = 18473, 240_000
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((samples, 3)) + 1j * rng.standard_normal((samples, 3))
    z = g / np.linalg.norm(g, axis=1, keepdims=True)
    readings = np.exp(2 * (z[:, 0].conj() * z[:, 2]).real)
    predicted = fixed_ray_sum([-1, 0, 1])
    y = sp.symbols("y", real=True)
    simplex = sp.integrate(2 * sp.exp(y - x), (x, 0, 1 - y), (y, 0, 1))
    assert sp.simplify(simplex - (sp.E + 1 / sp.E - 2)) == 0
    assert abs(float(simplex) - predicted) < 1e-12
    mean = readings.mean()
    se = readings.std(ddof=1) / sqrt(samples)
    assert abs(mean - predicted) < 5 * se
    print(f"qutrit Z={predicted:.9f}, Gaussian MC={mean:.9f}, SE={se:.2e}, "
          f"z-score={(mean - predicted) / se:+.2f}, draws={samples}, seed={seed}, cutoff=5 SE")


def qutrit_occupations(n):
    return [(i, j, n - i - j) for i in range(n + 1) for j in range(n - i + 1)]


def test_finite_trace():
    b = (Fraction(3, 5), Fraction(5, 4), Fraction(7, 3))
    for n in (1, 2, 5, 20):
        trace = sum(prod(w**a for w, a in zip(b, alpha)) for alpha in qutrit_occupations(n))
        ray_sum = sum(w**(n + 2) / prod(w - v for v in b if v != w) for w in b)
        assert trace == ray_sum
    print(f"qutrit b={tuple(map(str, b))}, N=1,2,5,20: trace minus fixed-ray sum = 0 (exact)")

    k = (-1, 0, 1)
    target = float(sp.E + 1 / sp.E - 2)  # Independent simplex integral in test_partitions.
    classical_terms = [2 * exp(ki) / prod(ki - kj for kj in k if kj != ki) for ki in k]
    previous_gap = float("inf")
    for n in (1, 8, 64, 512, 4096):
        dim = comb(n + 2, 2)
        # Cancel b_i from each difference b_i-b_j, then evaluate 1-exp((k_j-k_i)/N).
        ray_terms = [exp(ki) / prod(-expm1((kj - ki) / n) for kj in k if kj != ki) / dim
                     for ki in k]
        value = sum(ray_terms)
        if n <= 64:
            lattice = sum(exp(sum(ki * a for ki, a in zip(k, alpha)) / n)
                          for alpha in qutrit_occupations(n)) / dim
            assert abs(lattice - value) < 1e-12
        gap = abs(value - target)
        assert gap < previous_gap
        previous_gap = gap
        print(f"N={n:4d} trace/D_N={value:.9f}, simplex Z={target:.9f}, gap={gap:.2e}")
    term_error = max(abs(a - b) for a, b in zip(ray_terms, classical_terms))
    assert gap < 1e-4 and term_error < 2e-3
    print(f"qutrit k={k}, N={n}: max individual ray error={term_error:.2e}, "
          "tolerances: lattice=1e-12, limiting sum=1e-4, limiting ray=2e-3")

    # For k=(0,0,1), N-j+1 occupations have exactly j particles in the last mode.
    n = 8192
    repeated = sum((n - j + 1) * exp(j / n) for j in range(n + 1)) / comb(n + 2, 2)
    repeated_limit = float(2 * sp.E - 4)
    assert abs(repeated - repeated_limit) < 1e-4
    print(f"qutrit k=(0,0,1), N={n}: trace/D_N={repeated:.9f}, "
          f"simplex Z={repeated_limit:.9f}, tol=1e-4")


def test_exact_qubit_states():
    x = sp.symbols("x", real=True)
    b0, b1 = sp.Rational(2, 3), sp.Rational(1, 3)
    inverse_reading = (1 - x) / b0 + x / b1
    for n in (1, 2, 3):
        weights = [b0 ** (n - j) * b1**j for j in range(n + 1)]
        density = (n + 1) / (b0 * b1 * sum(weights) * inverse_reading ** (n + 2))
        diagonal = []
        for j in range(n + 1):
            term = comb(n, j) * (1 - x) ** (n - j) * x**j * density
            diagonal.append(sp.integrate(term, (x, 0, 1)))
        assert diagonal == [w / sum(weights) for w in weights]
        print(f"N={n} qubit diagonal={diagonal} (exact)")
        if n == 1:
            mean_weight = b0 * (1 - x) + b1 * x
            moved_x = b1 * x / mean_weight
            scrooge = sp.integrate(2 * mean_weight * moved_x**2, (x, 0, 1))
            second_moment = sp.integrate(density * x**2, (x, 0, 1))
            assert sp.simplify(scrooge - second_moment) == 0
            print(f"Scrooge second population moment={sp.expand_log(scrooge, force=True)} (exact)")


def test_rotated_qubit_state():
    # The same complex B is used for the density and for a direct projection onto Sym^2.
    b = np.array([[3, 1 + 1j], [1 - 1j, 2]])
    swap = np.eye(4)[[0, 2, 1, 3]]
    target = np.kron(b, b) @ ((np.eye(4) + swap) / 2)
    trace = target.trace().real
    target /= trace
    assert abs(target[0, 1].imag) > 0.05

    nodes, weights = roots_legendre(64)
    phases = np.exp(2j * pi * np.arange(128) / 128)
    inverse = np.linalg.inv(b)
    det = np.linalg.det(b).real
    result = np.zeros_like(target)
    for x, weight in zip((nodes + 1) / 2, weights / 2):
        z = np.column_stack((np.full(len(phases), sqrt(1 - x)), sqrt(x) * phases))
        reading = np.einsum("pi,ij,pj->p", z.conj(), inverse, z).real
        density = 3 / (det * trace * reading**4)
        condensates = (z[:, :, None] * z[:, None, :]).reshape(len(phases), 4)
        result += weight * condensates.T @ (density[:, None] * condensates.conj()) / len(phases)
    error = np.max(np.abs(result - target))
    assert error < 1e-12
    print(f"rotated qubit N=2, x/phase nodes=64/128, max matrix-entry error={error:.2e}, "
          f"entry (0,1)={result[0, 1]:.6f}, tol=1e-12")


def test_qubit_bound():
    t = 1.25
    z_limit = sinh(t) / t
    width = 2 * t
    print(f"qubit K={t}Z, trace-norm/2TV/bound comparison tol=1e-11")
    for n in (2, 4, 8, 16, 32, 64):
        thermal = np.exp(t * (1 - 2 * np.arange(n + 1) / n))
        trace = thermal.sum()
        thermal /= trace

        def limit_density(x):
            return exp(t * (1 - 2 * x)) / z_limit

        def finite_density(x):
            log_reading = log1p((1 - x) * expm1(-t / n) + x * expm1(t / n))
            return (n + 1) * exp(-(n + 2) * log_reading) / trace

        limit_diagonal = []
        for j in range(n + 1):
            def diagonal_integrand(x):
                return limit_density(x) * comb(n, j) * (1 - x) ** (n - j) * x**j

            entry, _ = quad(diagonal_integrand, 0, 1, epsabs=1e-13, epsrel=1e-13)
            limit_diagonal.append(entry)
        state_error = np.abs(thermal - limit_diagonal).sum()
        twice_tv, _ = quad(lambda x: abs(finite_density(x) - limit_density(x)),
                           0, 1, epsabs=1e-12, epsrel=1e-12)
        bound = (2 * width + width**2 / 8) / (2 * n)
        assert abs(sum(limit_diagonal) - 1) < 1e-12
        assert state_error <= twice_tv + 1e-11 and twice_tv <= bound + 1e-11
        print(f"N={n:2d} trace-norm={state_error:.8f}, 2TV={twice_tv:.8f}, bound={bound:.8f}")


def simplex_quadrature(order):
    # x=(u,(1-u)v,(1-u)(1-v)); the uniform triangle density in (u,v) is 2(1-u).
    nodes, weights = roots_legendre(order)
    u, v = np.meshgrid((nodes + 1) / 2, (nodes + 1) / 2, indexing="ij")
    mass = np.outer(weights, weights) * (1 - u) / 2
    x = np.stack((u, (1 - u) * v, (1 - u) * (1 - v)))
    return x.reshape(3, -1), mass.ravel()


def test_qutrit_bound():
    k = np.array([-0.7, 0.2, 1.4])  # Nonzero trace exercises the determinant factor.
    width = np.ptp(k)
    normalizer = fixed_ray_sum(k)
    quadratures = [simplex_quadrature(order) for order in (96, 192)]
    print(f"qutrit k={tuple(k.tolist())}, triangle orders 96,192, 2TV refinement tol=3e-5")
    for n in (2, 8, 16):
        occupations = qutrit_occupations(n)
        weights = np.exp(np.array(occupations) @ k / n)
        trace = weights.sum()
        thermal = weights / trace
        tv_estimates = []
        for x, mass in quadratures:
            limiting = np.exp(k @ x) / normalizer
            reading = np.exp(-k / n) @ x
            finite = len(occupations) / (exp(k.sum() / n) * trace * reading**(n + 3))
            assert abs(mass @ finite - 1) < 1e-12
            tv_estimates.append(mass @ np.abs(finite - limiting))

        # In this eigenbasis phases make the state diagonal. Integrate each occupation
        # probability of the limiting condensate mixture over the entire triangle.
        x, mass = quadratures[0]
        limit_mass = mass * np.exp(k @ x) / normalizer
        diagonal = []
        for a, b, c in occupations:
            multiplicity = comb(n, a) * comb(n - a, b)
            diagonal.append(multiplicity * (limit_mass @ (x[0]**a * x[1]**b * x[2]**c)))
        assert abs(sum(diagonal) - 1) < 1e-12
        state_error = np.abs(thermal - diagonal).sum()
        twice_tv = tv_estimates[1]
        refinement = abs(twice_tv - tv_estimates[0])
        bound = (3 * width + width**2 / 8) / (2 * n)
        assert refinement < 3e-5
        assert state_error < twice_tv - 3e-5 and twice_tv + 3e-5 < bound
        print(f"N={n:2d} trace-norm={state_error:.8f}, 2TV={twice_tv:.8f}, "
              f"bound={bound:.8f}, 2TV refinement={refinement:.2e}")


def main():
    test_partitions()
    test_finite_trace()
    test_exact_qubit_states()
    test_rotated_qubit_state()
    test_qubit_bound()
    test_qutrit_bound()


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/bo-freebose/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/bo-freebose/check_bo-freebose.py"
RUN_PARAMETERS = "seed 18473 with 240,000 Gaussian draws (cutoff 5 standard errors) for the sampling comparison; all other checks exact or by deterministic quadrature, with the tolerances printed in the output"


def write_run(run):
    """Call run(), echo what it prints, and write it with its provenance to RUN_FILE."""
    import contextlib
    import io
    import platform
    import subprocess
    import sys
    from datetime import datetime, timezone
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]

    def git(*args):
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True).stdout.strip()

    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer):
            run()
    finally:
        sys.stdout.write(buffer.getvalue())
    script = Path(__file__).resolve().relative_to(root)
    modified = " (this script differs from that commit)" if git("status", "--porcelain", "--", str(script)) else ""
    versions = ", ".join(f"{name} {sys.modules[name].__version__}"
                         for name in ("numpy", "scipy", "sympy") if name in sys.modules)
    header = [
        f"# question: {__doc__.strip().splitlines()[0]}",
        f"# command (from the repository root): {RUN_COMMAND}",
        f"# parameters: {RUN_PARAMETERS}",
        f"# commit: {git('rev-parse', '--short', 'HEAD')}{modified}",
        f"# written: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%MZ')}, "
        f"python {platform.python_version()}" + (f", {versions}" if versions else ""),
        "# the script ran to completion (every assertion in it passed); its output follows",
    ]
    path = root / RUN_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(header) + "\n" + buffer.getvalue())


if __name__ == "__main__":
    write_run(main)
