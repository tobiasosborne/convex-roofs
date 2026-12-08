"""Does the ratio witness agree with grid roofs, its eigenbasis ensemble and SLD variance?

From the repository root: bin/light -- .venv/bin/python test/rf-ratio/check_rf-ratio.py
It writes its output, with parameters and commit, to runs/rf-ratio/check.txt (quoted by the node).
"""

import numpy as np
from scipy.optimize import linprog


MATRIX_TOL = 1e-10
GRID_TOL = 8e-4
GRID_SIZE = 20000
RAY_COUNT = 8192
SEEDS = (205, 206, 207)


def gaussian(rng, shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def hermitian_sample(rng, dim):
    factor = gaussian(rng, (dim, dim))
    matrix = factor + factor.conj().T
    return matrix / np.linalg.norm(matrix, 2)


def density_sample(rng, dim):
    factor = gaussian(rng, (dim, dim))
    matrix = factor @ factor.conj().T + np.eye(dim)
    return matrix / matrix.trace().real


def readings(matrix, rays):
    """The columns of rays are unit vectors."""
    return np.sum(rays.conj() * (matrix @ rays), axis=0).real


def cost(a, b, c, rays):
    return readings(b, rays) - readings(a, rays)**2 / readings(c, rays)


def ratio_on_support(rho, a, b, c):
    values, basis = np.linalg.eigh(rho)
    root = (basis * np.sqrt(values)) @ basis.conj().T
    inverse = (basis / np.sqrt(values)) @ basis.conj().T
    d = root @ c @ root
    e = root @ a @ root
    weights, axes = np.linalg.eigh(d)
    denominators = weights[:, None] + weights[None, :]
    x = axes @ (2 * (axes.conj().T @ e @ axes) / denominators) @ axes.conj().T
    w = b - inverse @ x @ d @ x @ inverse
    value = np.trace(rho @ b - d @ x @ x).real
    assert np.linalg.norm(d @ x + x @ d - 2 * e) < MATRIX_TOL
    return value, w, root, x


def grid_roof(rho, a, b, c):
    # Fibonacci points on the Bloch sphere, independent of the contact construction.
    indices = np.arange(GRID_SIZE)
    height = 1 - 2 * (indices + 0.5) / GRID_SIZE
    angle = np.pi * (3 - np.sqrt(5)) * indices
    rays = np.array([np.sqrt((1 + height) / 2),
                     np.sqrt((1 - height) / 2) * np.exp(1j * angle)])
    equator = np.sqrt(1 - height**2)
    constraints = np.array([np.ones(GRID_SIZE), equator * np.cos(angle),
                            equator * np.sin(angle), height])
    target = np.array([1, 2*rho[1, 0].real, 2*rho[1, 0].imag,
                       rho[0, 0].real - rho[1, 1].real])
    result = linprog(cost(a, b, c, rays), A_eq=constraints, b_eq=target,
                     bounds=(0, None), method="highs-ds",
                     options={"primal_feasibility_tolerance": 1e-9,
                              "dual_feasibility_tolerance": 1e-9})
    assert result.success, result.message
    assert np.max(np.abs(constraints @ result.x - target)) < 1e-8
    return result.fun


def sld_quarter(rho, a):
    """Solve the ambient SLD by least squares, allowing a singular density."""
    identity = np.eye(len(rho))
    system = (np.kron(identity, rho) + np.kron(rho.T, identity)) / 2
    rhs = -1j * (a @ rho - rho @ a)
    vector = np.linalg.lstsq(system, rhs.ravel(order="F"), rcond=1e-13)[0]
    ell = vector.reshape(rho.shape, order="F")
    assert np.linalg.norm((rho @ ell + ell @ rho)/2 - rhs) < MATRIX_TOL
    return np.trace(rho @ ell @ ell).real / 4


def check_variance(rho, a, support):
    compressed = support.conj().T @ a @ support
    square = support.conj().T @ a @ a @ support
    state = support.conj().T @ rho @ support
    value, _, _, _ = ratio_on_support(state, compressed, square, np.eye(len(state)))
    return abs(value - sld_quarter(rho, a))


def main():
    pauli_x = np.array([[0, 1], [1, 0]])
    for height in (0, 0.6):
        rho = np.diag([(1 + height)/2, (1 - height)/2])
        value, _, _, _ = ratio_on_support(rho, pauli_x, np.eye(2), np.eye(2))
        assert abs(value - height**2) < MATRIX_TOL
    north = np.array([[1], [0]])
    assert abs(sld_quarter(north @ north.T, pauli_x) - 1) < MATRIX_TOL

    sld_errors = [check_variance(north @ north.T, pauli_x, north)]
    for dim in (2, 3):
        gaps, mean_errors, cost_errors, contact_errors, slacks = [], [], [], [], []
        for seed in SEEDS:
            rng = np.random.default_rng([dim, seed])
            rho = density_sample(rng, dim)
            a, b = [hermitian_sample(rng, dim) for _ in range(2)]
            c = 0.35*np.eye(dim) + density_sample(rng, dim)
            value, w, root, x = ratio_on_support(rho, a, b, c)
            _, eigenbasis = np.linalg.eigh(x)
            weighted = root @ eigenbasis
            p = np.sum(abs(weighted)**2, axis=0)
            rays = weighted / np.sqrt(p)
            costs = cost(a, b, c, rays)
            mean_errors.append(np.linalg.norm((rays*p) @ rays.conj().T - rho))
            cost_errors.append(abs(p @ costs - value))
            contact_errors.append(np.max(abs(costs - readings(w, rays))))
            random_rays = gaussian(rng, (dim, RAY_COUNT))
            random_rays /= np.linalg.norm(random_rays, axis=0)
            slacks.append(np.min(cost(a, b, c, random_rays) - readings(w, random_rays)))
            sld_errors.append(check_variance(rho, a, np.eye(dim)))
            if dim == 2:
                gaps.append(grid_roof(rho, a, b, c) - value)
            else:
                support, _ = np.linalg.qr(gaussian(rng, (3, 2)))
                singular = support @ density_sample(rng, 2) @ support.conj().T
                sld_errors.append(check_variance(singular, a, support))
        print(f"r={dim}  max mean {max(mean_errors):.3e}  max cost {max(cost_errors):.3e}"
              f"  max contact {max(contact_errors):.3e}  min sampled slack {min(slacks):.3e}")
        assert max(mean_errors + cost_errors + contact_errors) < MATRIX_TOL
        assert min(slacks) >= -MATRIX_TOL
        if gaps:
            print("qubit grid excesses:", " ".join(f"{gap:.3e}" for gap in gaps))
            assert min(gaps) >= -1e-8 and max(gaps) < GRID_TOL
    print(f"max |variance roof - SLD/4| {max(sld_errors):.3e} ({len(sld_errors)} cases)")
    assert max(sld_errors) < MATRIX_TOL


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/rf-ratio/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/rf-ratio/check_rf-ratio.py"
RUN_PARAMETERS = "seeds 205-207 for each rank r=2,3; grid LP on 20,000 qubit rays (allowed excess range [-1e-8, 8e-4]); 8,192 extra rays per state; matrix and variance tolerance 1e-10"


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
