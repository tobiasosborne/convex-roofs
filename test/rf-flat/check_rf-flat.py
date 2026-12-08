"""Do the spectral witness, its contact rays and direct minimisation give two-qubit formation?

From the repository root: bin/light -- .venv/bin/python test/rf-flat/check_rf-flat.py
It writes its output, with parameters and commit, to runs/rf-flat/check.txt (quoted by the node).
"""

import numpy as np
from scipy.linalg import expm, hadamard
from scipy.optimize import brentq, minimize
from scipy.special import entr


TOL_BITS = 5e-7
MEAN_TOL = 1e-11
STARTS = 3
FLIP = np.kron([[0, -1j], [1j, 0]], [[0, -1j], [1j, 0]])


def gaussian(rng, shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def entropy(probabilities):
    return np.sum(entr(probabilities), axis=-1) / np.log(2)


def formation_formula(factor):
    # rho = factor factor*. The singular values below square to the nonzero
    # eigenvalues of sqrt(rho) tilde(rho) sqrt(rho), by the polar decomposition.
    spin = factor.conj().T @ FLIP @ factor.conj()
    values = np.linalg.svd(spin, compute_uv=False)
    concurrence = np.clip(values[0] - np.sum(values[1:]), 0, 1)
    small = concurrence**2 / (2 * (1 + np.sqrt(1 - concurrence**2)))
    return concurrence, entropy(np.array([small, 1 - small]))


def ensemble_entropies(columns):
    states = columns.T.reshape(-1, 2, 2)
    weights = np.linalg.svd(states, compute_uv=False)**2
    p = weights.sum(axis=1)
    reduced = np.divide(weights, p[:, None], out=np.zeros_like(weights),
                        where=p[:, None] > 0)
    return p, entropy(reduced)


def equalise(frame, witness, target):
    """Fix one column at the target per real rotation."""
    pending = list(frame.T.copy())
    fixed = []

    def reading(vector):
        return np.vdot(vector, witness @ vector).real / np.vdot(vector, vector).real

    while len(pending) > 1:
        readings = np.array([reading(column) for column in pending])
        if np.max(np.abs(readings - target)) < 2e-14:
            break
        low, high = readings.argmin(), readings.argmax()
        u, v = pending[low], pending[high]
        angle = brentq(lambda t: reading(np.cos(t)*u + np.sin(t)*v) - target,
                       0., np.pi/2, xtol=1e-15)
        cosine, sine = np.cos(angle), np.sin(angle)
        fixed.append(cosine*u + sine*v)
        pending = [column for i, column in enumerate(pending) if i not in (low, high)]
        pending.append(-sine*u + cosine*v)
    return np.column_stack(fixed + pending)


def product_columns(frame, values):
    """Close two pairs of planar arrows, then take four equal-modulus mixtures."""
    lengths = np.zeros(4)
    lengths[:len(values)] = values
    upper = min(lengths[0] + lengths[1], lengths[2] + lengths[3])
    lower = max(lengths[0] - lengths[1], lengths[2] - lengths[3])
    diagonal = (lower + upper) / 2

    def phases(first, second):
        if diagonal < 1e-14:
            return np.array([1., -1.])
        if first < 1e-14 or second < 1e-14:
            return np.ones(2)
        cosine = np.clip((diagonal**2 + first**2 - second**2)/(2*diagonal*first), -1, 1)
        direction = cosine + 1j*np.sqrt(max(0., 1 - cosine**2))
        return np.array([direction, (diagonal - first*direction)/second])

    directions = np.r_[phases(*lengths[:2]), -phases(*lengths[2:])]
    changed = frame * np.exp(-0.5j*np.angle(directions[:len(values)]))
    return changed @ (hadamard(4)[:len(values)] / 2)


def check_constructed(factor, rng):
    """Compare two witnesses and test equality on the constructed rays."""
    spin = factor.conj().T @ FLIP @ factor.conj()
    # This real symmetric matrix acts on the real and imaginary parts of z as spin @ conj(z).
    real_form = np.block([[spin.real, spin.imag], [spin.imag, -spin.real]])
    spectrum, vectors = np.linalg.eigh(real_form)
    positive = np.flatnonzero(spectrum > 1e-13)[::-1]
    rank = factor.shape[1]
    fixed = vectors[:rank, positive] + 1j*vectors[rank:, positive]
    left = np.linalg.svd(spin)[0]
    frame = factor @ np.column_stack((fixed, left[:, len(positive):]))
    values = np.r_[spectrum[positive], np.zeros(rank - len(positive))]
    np.testing.assert_allclose(frame.conj().T @ FLIP @ frame.conj(), np.diag(values),
                               atol=MEAN_TOL, rtol=0)
    rho = factor @ factor.conj().T
    target, formation = formation_formula(factor)
    # Exact threshold fixtures can land on either side by one rounding unit.
    if target < 1e-13:
        target = 0.
    if target > 0:
        signs = values.copy()
        signs[1:] *= -1
        coordinates = np.linalg.pinv(frame)
        from_frame = (coordinates.conj().T * signs) @ coordinates
        masses, basis = np.linalg.eigh(rho)
        masses, basis = masses[-rank:], basis[:, -rank:]
        inverse = (basis / np.sqrt(masses)) @ basis.conj().T
        reduced = basis.conj().T @ (FLIP @ rho.conj() @ FLIP) @ basis
        squared = np.sqrt(masses)[:, None] * reduced * np.sqrt(masses)
        roots_sq, root_basis = np.linalg.eigh(squared)
        roots = np.sqrt(np.where(roots_sq > 1e-15, roots_sq, 0.))
        root_basis = basis @ root_basis
        root = (root_basis * roots) @ root_basis.conj().T
        top = root_basis[:, -1]
        witness = inverse @ (2*roots[-1]*np.outer(top, top.conj()) - root) @ inverse
        difference = np.linalg.norm(witness - from_frame)
        real_frame = frame.copy()
        real_frame[:, 1:] *= 1j
        flat = equalise(real_frame, witness, target)
        coefficients = rng.normal(size=(rank, 1024)).astype(complex)
        coefficients[values == 0] += 1j*rng.normal(size=(np.sum(values == 0), 1024))
        contact = real_frame @ coefficients
        contact /= np.linalg.norm(contact, axis=0)
        signed = np.sum(contact.conj() * (witness @ contact), axis=0).real
        conc = 2*np.abs(np.linalg.det(contact.T.reshape(-1, 2, 2)))
        assert np.any(signed >= 0)
        np.testing.assert_allclose(conc, np.abs(signed), atol=MEAN_TOL, rtol=0)
        if len(positive) > 1:
            off_contact = real_frame[:, 0] + 0.5j * real_frame[:, 1]
            slack = abs(np.vdot(off_contact, FLIP @ off_contact.conj())) - np.vdot(
                off_contact, witness @ off_contact).real
            assert slack > values[1] / 4
    else:
        witness = np.zeros_like(rho)
        difference = 0.
        flat = product_columns(frame, values)

    masses = np.sum(abs(flat)**2, axis=0)
    normed = flat[:, masses > 1e-14] / np.sqrt(masses[masses > 1e-14])
    costs = 2 * np.abs(np.linalg.det(normed.T.reshape(-1, 2, 2)))
    flat_error = np.max(abs(costs - target))
    bary_error = np.linalg.norm(flat @ flat.conj().T - rho)
    assert max(difference, flat_error, bary_error, abs(np.trace(witness @ rho) - target)) < MEAN_TOL
    rays = factor @ gaussian(rng, (rank, 4096))
    rays /= np.linalg.norm(rays, axis=0)
    readings = np.sum(rays.conj() * (witness @ rays), axis=0).real
    assert np.min(2*np.abs(np.linalg.det(rays.T.reshape(-1, 2, 2))) - readings) >= -MEAN_TOL
    q = np.sqrt(1 - target**2)
    if target == 0:
        slope = 0.
    elif q < 1e-7:
        slope = 1 / np.log(2)
    else:
        slope = target * np.log((1 + q) / target) / (q * np.log(2))
    _, pure_entropies = ensemble_entropies(rays)
    slack = pure_entropies - (formation + slope*(readings - target))
    assert np.min(slack) >= -MEAN_TOL
    flat_readings = np.sum(normed.conj() * (witness @ normed), axis=0).real
    _, flat_entropies = ensemble_entropies(normed)
    np.testing.assert_allclose(flat_readings, target, atol=MEAN_TOL, rtol=0)
    np.testing.assert_allclose(flat_entropies, formation + slope*(flat_readings - target),
                               atol=MEAN_TOL, rtol=0)
    return difference, flat_error, bary_error


def generator_basis():
    """A real basis for traceless Hermitian four-by-four matrices."""
    identity = np.eye(4, dtype=complex)
    basis = [np.diag(identity[k] - identity[3]) for k in range(3)]
    for j in range(4):
        for k in range(j):
            unit = np.outer(identity[j], identity[k])
            basis.extend([unit + unit.T, 1j*(unit - unit.T)])
    return np.array(basis)


def minimise_formation(factor, rng):
    # Right unitary mixing preserves the sum of outer products. Four labels
    # suffice for every two-qubit state, with zero columns allowed initially.
    padded = np.zeros((4, 4), dtype=complex)
    padded[:, :factor.shape[1]] = factor
    basis = generator_basis()
    results = []
    for _ in range(STARTS):
        unitary, _ = np.linalg.qr(gaussian(rng, (4, 4)))
        initial = padded @ unitary

        def columns(parameters):
            generator = np.tensordot(parameters, basis, axes=1)
            return initial @ expm(1j * generator)

        def objective(parameters):
            p, entropies = ensemble_entropies(columns(parameters))
            return p @ entropies

        result = minimize(objective, np.zeros(15), method="BFGS",
                          options={"gtol": 1e-7, "maxiter": 250})
        final = columns(result.x)
        p, entropies = ensemble_entropies(final)
        mean_error = np.linalg.norm(final @ final.conj().T - factor @ factor.conj().T)
        results.append((p @ entropies, mean_error, np.sqrt(p @ (entropies - p @ entropies)**2)))
    return min(results, key=lambda result: result[0])


def main():
    eye = np.eye(4)
    bell = (eye[:, 0] + eye[:, 3]) / np.sqrt(2)
    for factor, exact in ((bell[:, None], 1.), (eye[:, :1], 0.), (eye / 2, 0.)):
        assert abs(formation_formula(factor)[1] - exact) < 1e-12
        if factor.shape[1] == 1:
            assert abs(ensemble_entropies(factor)[1].item() - exact) < 1e-12

    fixtures = [bell[:, None], eye[:, :1], eye / 2,
                np.column_stack((np.sqrt(0.7)*bell, np.sqrt(0.3)*eye[:, 1]))]
    # The boundary state is Bell-diagonal with largest eigenvalue 1/2.
    bell_basis = np.column_stack((bell, (eye[:, 0]-eye[:, 3])/np.sqrt(2),
                                  (eye[:, 1]+eye[:, 2])/np.sqrt(2),
                                  (eye[:, 1]-eye[:, 2])/np.sqrt(2)))
    fixtures.append(bell_basis * np.sqrt([0.5, 0.25, 0.125, 0.125]))
    fixtures.append(bell_basis[:, :3] * np.sqrt([0.7, 0.15, 0.15]))
    for seed, kind in ((701, "rank two"), (702, "full rank"), (703, "product mixture")):
        rng = np.random.default_rng(seed)
        if kind == "product mixture":
            factor = np.column_stack([np.kron(gaussian(rng, 2), gaussian(rng, 2))
                                      for _ in range(4)])
        else:
            factor = gaussian(rng, (4, 2 if kind == "rank two" else 4))
            if kind == "full rank":
                factor[:, 0] += 6 * bell
        factor /= np.linalg.norm(factor)
        concurrence, formula = formation_formula(factor)
        observed, mean_error, spread = minimise_formation(factor, rng)
        fixtures.append(factor)
        print(f"{kind:15} seed={seed}  C={concurrence:.7f}  formula={formula:.9f}"
              f"  minimum={observed:.9f}  delta={observed-formula:+.2e}"
              f"  mean error={mean_error:.2e}  entropy SD={spread:.2e}")
        assert abs(observed - formula) < TOL_BITS
        assert mean_error < MEAN_TOL

    rng = np.random.default_rng(704)
    errors = np.array([check_constructed(factor, rng) for factor in fixtures])
    difference, flat, bary = errors.max(axis=0)
    print(f"{len(fixtures)} constructed ensembles, ranks 1-4: max witness difference {difference:.2e}, "
          f"flat concurrence error {flat:.2e}, barycentre error {bary:.2e}")


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/rf-flat/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/rf-flat/check_rf-flat.py"
RUN_PARAMETERS = "seeds 701, 702, 703 for the three random states (rank two, full rank, product mixture) and their minimisation starts; seed 704 for support and contact rays; 4096 support rays per state; tolerances 1e-11 (witness, means) and 5e-7 bits (formation)"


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
