"""Check transport, the trace-norm modulus, the sharp exponent and the uniform cost bound.
Run: bin/light -- .venv/bin/python test/rf-continuity/check_rf-continuity.py
It writes its output, with parameters and commit, to runs/rf-continuity/check.txt (quoted by the node).
Deterministic qubit examples, seeded frames across ranks. Absolute tolerance 1e-12.
"""

import numpy as np

TOL = 1e-12
DELTA = 1 / 8
X = np.array([[0, 1], [1, 0]])
Q = np.diag([0, 1])


def projector(vector):
    return np.outer(vector, vector.conj())


def cost(ray):
    return -np.sqrt(ray[1, 1].real)


def column_cost(vector):
    weight = np.vdot(vector, vector).real
    return weight * cost(projector(vector) / weight) if weight else 0.0


def check_modulus():
    rng = np.random.default_rng(42)

    def isometry(rows, cols):
        samples = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
        return np.linalg.qr(samples)[0]

    def random_root(d, rank):
        basis = isometry(d, rank)
        spectrum = rng.dirichlet(np.ones(rank))
        return (basis * np.sqrt(spectrum)) @ basis.conj().T

    def list_cost(columns):
        # f(P) = -dist(P, |0>), so the weighted ray cost is -||x|| ||x_perp||.
        return -np.dot(np.linalg.norm(columns, axis=0), np.linalg.norm(columns[1:], axis=0))

    column_ratios, root_ratios = [], []
    for d in (2, 3, 5):
        for rank_a in range(1, d + 1):
            for rank_b in range(1, d + 1):
                a, b = random_root(d, rank_a), random_root(d, rank_b)
                frame = isometry(d * d + d, d).conj().T
                trace_norm = np.abs(np.linalg.eigvalsh(a @ a - b @ b)).sum()
                root_norm = np.linalg.norm(a - b)
                change = abs(list_cost(a @ frame) - list_cost(b @ frame))
                assert change <= 2 * root_norm + TOL and root_norm**2 <= trace_norm + TOL
                column_ratios.append(change / (2 * root_norm))
                root_ratios.append(root_norm**2 / trace_norm)

    exponent_ratios = []
    for k in range(1, 11):
        t = 4.0 ** (-k)
        rho = np.diag([1 - t, t])
        distance = np.abs(np.linalg.eigvalsh(rho - np.diag([1.0, 0.0]))).sum()
        # Antipodal rays are optimal at this diagonal state by the tangent bound.
        ray = projector(np.array([np.sqrt(1 - t), np.sqrt(t)]))
        exponent_ratios.append(abs(cost(ray)) / np.sqrt(distance))
    np.testing.assert_allclose(exponent_ratios, 1 / np.sqrt(2), atol=TOL, rtol=0)
    return len(root_ratios), max(column_ratios), max(root_ratios), exponent_ratios[-1]


def main():
    largest_gap = 0.0
    largest_mean_error = 0.0
    boundary_errors = []
    transported_errors = []
    perturbations = []
    for k in range(1, 11):
        t = 4.0 ** (-k)
        phase = np.exp(0.37j * k)
        rho = np.array([[1 - t, np.sqrt(t * (1 - t)) * phase.conjugate() / 2],
                        [np.sqrt(t * (1 - t)) * phase / 2, t]])
        eigenvalues, basis = np.linalg.eigh(rho)
        assert eigenvalues.min() > 0
        rays = [projector(np.array([np.sqrt(1 - t), sign * phase * np.sqrt(t)])) for sign in (1, -1)]
        weights = [0.75, 0.25]
        mean = sum(p * ray for p, ray in zip(weights, rays))
        largest_mean_error = max(largest_mean_error, np.max(np.abs(mean - rho)))

        # The tangent to -sqrt(q) at t lies below it for every q in [0,1].
        # Adding the affine perturbation to both sides preserves that lower bound.
        tangent = -(Q + t * np.eye(2)) / (2 * np.sqrt(t))
        prices = []
        for field in (np.zeros_like(X), DELTA * X):
            upper = sum(p * (cost(ray) + np.trace(field @ ray).real) for p, ray in zip(weights, rays))
            lower = np.trace((tangent + field) @ rho).real
            largest_gap = max(largest_gap, abs(upper - lower))
            prices.append(upper)
        assert abs(prices[0] + np.sqrt(t)) <= TOL
        boundary_errors.append(abs(prices[0]))  # f(|0>) = 0
        perturbations.append(abs(prices[1] - prices[0]))

        # At |0> the list is the computational basis. Use this same list at rho.
        root = (basis * np.sqrt(eigenvalues)) @ basis.conj().T
        largest_mean_error = max(largest_mean_error, np.max(np.abs(root @ root.conj().T - rho)))
        transported = sum(column_cost(column) for column in root.T)
        assert prices[0] - TOL <= transported <= TOL
        assert abs(np.linalg.norm(root[:, 1])**2 - t) <= TOL
        transported_errors.append(abs(transported))

    north = np.array([1.0, 0.0])
    assert np.linalg.matrix_rank(projector(north)) == 1
    assert column_cost(north) + column_cost(np.zeros(2)) == 0
    assert all(later < earlier for earlier, later in zip(boundary_errors, boundary_errors[1:]))
    assert transported_errors[-1] < transported_errors[0]

    # At |+> there is only one ray in the ensemble. The perturbation reaches its norm.
    plus = projector(np.ones(2) / np.sqrt(2))
    shifted_price = cost(plus) + np.trace(DELTA * X @ plus).real
    perturbations.append(abs(shifted_price - cost(plus)))
    assert abs(max(perturbations) - DELTA) <= TOL
    assert largest_gap <= TOL and largest_mean_error <= TOL
    pairs, column_ratio, root_ratio, boundary_ratio = check_modulus()
    print(f"10 full-rank qubits, roof error {boundary_errors[0]:.10g} to {boundary_errors[-1]:.10g}.")
    print(f"Max primal/dual gap {largest_gap:.3g}, max mean residual {largest_mean_error:.3g}.")
    print(f"Final fixed-list cost magnitude {transported_errors[-1]:.6g}, endpoint 0.")
    print(f"Max perturbation {max(perturbations):.10g}, uniform norm {DELTA:.10g}.")
    print(f"{pairs} frame pairs, max column ratio {column_ratio:.6g}, max square-root ratio {root_ratio:.6g}.")
    print(f"Diagonal qubit boundary ratio {boundary_ratio:.12g}.")


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/rf-continuity/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/rf-continuity/check_rf-continuity.py"
RUN_PARAMETERS = "qubit cost f=-dist(P,|0>), perturbation g=f+y_X/8, t=4^-k and phase 0.37k for k=1..10; random frames in dimensions 2,3,5 for every rank pair, seed 42; absolute tolerance 1e-12"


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
