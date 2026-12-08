"""Do the event identity, isometries, and both weights agree with the exact matrix identities?

From the repository root, run
bin/light -- .venv/bin/python test/fd-ensembles/check_fd-ensembles.py
It writes its output, with parameters and commit, to runs/fd-ensembles/check.txt.
"""

import numpy as np
from scipy.integrate import quad_vec

RNG = np.random.default_rng(14067)
TOLERANCE = 2e-12
errors = {}


def check(name, actual, expected):
    error = float(np.max(np.abs(actual - expected)))
    errors[name] = max(error, errors.get(name, 0.0))
    if not error <= TOLERANCE:
        raise AssertionError(f"{name}: {error}")


def outer(vector):
    return np.outer(vector, vector.conj())


def random_isometry(rows, columns):
    matrix = RNG.normal(size=(rows, columns)) + 1j * RNG.normal(size=(rows, columns))
    return np.linalg.qr(matrix)[0]


def complete_unitary(columns):
    basis, _ = np.linalg.qr(columns, mode="complete")
    return np.column_stack((columns, basis[:, columns.shape[1]:]))


def check_finite_case(rank, outcomes):
    # A non-diagonal state on a proper subspace of a larger ambient system.
    support = random_isometry(rank + 2, rank)
    eigenvalues = np.arange(1, rank + 1, dtype=float)
    eigenvalues /= eigenvalues.sum()
    root = (support * np.sqrt(eigenvalues)) @ support.conj().T
    invroot = (support / np.sqrt(eigenvalues)) @ support.conj().T
    rho = (support * eigenvalues) @ support.conj().T
    identity_on_support = support @ support.conj().T
    j = random_isometry(outcomes, rank) @ support.conj().T
    vectors = root @ j.conj().T
    check("support barycentre", vectors @ vectors.conj().T, rho)
    check("support isometry", j.conj().T @ j, identity_on_support)

    event = np.arange(outcomes) % 2 == 0
    chosen = vectors[:, event]
    effect = j[event].conj().T @ j[event]
    check("event effect", invroot @ chosen @ chosen.conj().T @ invroot, effect)
    check("event probability", np.trace(rho @ effect), np.sum(np.abs(chosen) ** 2))
    check("finite amplitude matrix", vectors.conj().T @ invroot, j)

    for i, vector in enumerate(vectors.T):
        mass = np.vdot(vector, vector).real
        ray = outer(vector) / mass
        row = j[i].conj()
        mixed_mass = np.vdot(row, row).real / rank
        mixed_ray = outer(row) / (rank * mixed_mass)
        forward_weight = rank * np.trace(rho @ mixed_ray).real
        inverse_weight = np.trace(invroot @ ray @ invroot).real / rank
        check("forward mass", mixed_mass * forward_weight, mass)
        check("inverse mass", mass * inverse_weight, mixed_mass)
        check("forward ray", root @ mixed_ray @ root / (forward_weight / rank), ray)
        check("inverse ray", invroot @ ray @ invroot / (rank * inverse_weight), mixed_ray)

    # Replacing a label by two copies of its ray preserves its event matrix.
    original = outer(vectors[:, 0])
    split_vectors = vectors[:, :1] * np.sqrt([0.3, 0.7])
    check("split label", split_vectors @ split_vectors.conj().T, original)

    second = random_isometry(outcomes + 1, rank) @ support.conj().T
    partial = second @ j.conj().T
    check("comparison on the range", partial @ j, second)
    check("comparison on the complement", partial @ (np.eye(outcomes) - j @ j.conj().T), 0.0)

    # Keep two distinct positive-mass labels for the same ray of the second list.
    split = np.vstack((np.sqrt(0.3) * second[0], np.sqrt(0.7) * second[0], second[1:]))
    weighted = root @ split.conj().T
    probs = np.sum(np.abs(weighted) ** 2, axis=0)
    representatives = weighted / np.sqrt(probs)
    check("repeated labelled ray", representatives[:, 0], representatives[:, 1])
    values = representatives.conj().T @ invroot @ support  # Jv in L^2(q)
    check("labelled isometry", values.conj().T @ (probs[:, None] * values), np.eye(rank))
    check("first label effect", probs[0] * outer(values[0].conj()),
          support.conj().T @ outer(split[0].conj()) @ support)

    # The zero rows live in Euclidean outcome coordinates, outside L^2(q).
    padded = np.pad(j, ((0, len(split) - len(j)), (0, 0)))
    first_unitary = complete_unitary(padded @ support)
    second_unitary = complete_unitary(split @ support)
    spectral = support * np.sqrt(eigenvalues)
    check("finite spectral formula", spectral @ second_unitary[:, :rank].conj().T, weighted)
    mix = second_unitary @ first_unitary.conj().T
    check("padded unitary", mix.conj().T @ mix, np.eye(len(split)))
    check("padded list mixing", (root @ padded.conj().T) @ mix.conj().T, weighted)


def check_continuous_qubit():
    # The upper half of the uniform equator has complex off-diagonal entries.
    root = np.diag(np.sqrt([0.75, 0.25]))
    pauli_y = np.array([[0, -1j], [1j, 0]])
    exact_effect = np.eye(2) / 2 + pauli_y / np.pi

    def equatorial_ray(phi):
        return outer(np.array([1.0, np.exp(1j * phi)])) / 2

    effect, _ = quad_vec(lambda phi: equatorial_ray(phi) / np.pi, 0, np.pi,
                         epsabs=1e-14, epsrel=1e-14)
    conditional_matrix, _ = quad_vec(lambda phi: root @ equatorial_ray(phi) @ root / np.pi,
                                     0, np.pi, epsabs=1e-14, epsrel=1e-14)
    check("equator half-circle", effect, exact_effect)
    check("filtered half-circle", conditional_matrix, root @ exact_effect @ root)
    check("half-circle probability", np.trace(conditional_matrix), 0.5)

    # Contract only the partner indices in the Born rule for |Psi><Psi|.
    psi = root.reshape(4)
    joint = outer(psi).reshape(2, 2, 2, 2)
    remote = np.einsum("aibj,ji->ab", joint, effect.T)
    check("remote preparation with transpose", remote, conditional_matrix)

    # Rotate both copies by a complex eigenbasis. The transpose is taken before rotation.
    basis = np.array([[1, 1], [1j, -1j]]) / np.sqrt(2)
    rotated_psi = sum(root[a, a] * np.kron(basis[:, a], basis[:, a]) for a in range(2))
    rotated_joint = outer(rotated_psi).reshape(2, 2, 2, 2)
    rotated_effect = basis @ effect @ basis.conj().T
    partner_effect = basis @ (basis.conj().T @ rotated_effect @ basis).T @ basis.conj().T
    event_state = np.einsum("aibj,ji->ab", rotated_joint, partner_effect)
    check("rotated event probability", np.trace(event_state), 0.5)
    check("rotated conditional state", event_state / np.trace(event_state),
          basis @ (conditional_matrix / 0.5) @ basis.conj().T)
    wrong_event = np.einsum("aibj,ji->ab", rotated_joint, rotated_effect.T)
    assert np.max(np.abs(wrong_event - event_state)) > 0.1


def main():
    for case in [(1, 3), (2, 5), (3, 7), (4, 9)]:
        check_finite_case(*case)
    check_continuous_qubit()
    print(f"Numerical checks. Seed 14067. Entrywise absolute tolerance {TOLERANCE:g}.")
    print("Four finite (rank, labels) cases: (1,3), (2,5), (3,7), (4,9).")
    print("One upper-semicircle quadrature at rho=diag(3/4,1/4).")
    for label, discrepancy in errors.items():
        print(f"{label}: {discrepancy:.3e}")
    print(f"Maximum absolute discrepancy: {max(errors.values()):.3e}")


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/fd-ensembles/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/fd-ensembles/check_fd-ensembles.py"
RUN_PARAMETERS = "seed 14067; entrywise absolute tolerance 2e-12; finite (rank, labels) cases (1,3), (2,5), (3,7), (4,9); one quadrature at rho=diag(3/4,1/4)"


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
