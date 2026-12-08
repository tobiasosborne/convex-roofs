"""Which reference measurements attain formation on one and two qubit pairs?
Run from the repository root:
bin/light -- .venv/bin/python test/sh-reference/check_sh-reference.py
It writes its output, with parameters and commit, to runs/sh-reference/check.txt (quoted by the node and the note).
"""

from math import comb

import numpy as np
from scipy.special import entr, xlogy

SEED = 20040310
TOL = 1e-8
LN2 = np.log(2.0)


def source(s, copies):
    """Coefficient matrix of a purification in the |a>_A |a>_B string basis."""
    if copies not in (1, 2) or not np.isfinite(s) or not 0 <= s < 1:
        raise ValueError("the check supports one or two copies and 0 <= s < 1")
    values, vectors = np.linalg.eigh(np.array([[1.0, s], [s, 1.0]]) / 2)
    root = (vectors * np.sqrt(values)) @ vectors.T
    return root if copies == 1 else np.kron(root, root)


def check_measurement(bras, dim):
    if (bras.ndim != 2 or bras.shape[1] != dim
            or not np.allclose(bras.conj().T @ bras, np.eye(dim), rtol=0, atol=1e-11)):
        raise ValueError("the rows must give a complete rank-one measurement")


def entropy_and_gradient(bras, root):
    # Row x is the unnormalised conditional vector on the correlated strings.
    states = bras @ root.T
    masses = np.abs(states) ** 2
    totals = masses.sum(axis=1, keepdims=True)
    conditional = np.divide(masses, totals, out=np.zeros_like(masses), where=totals > 0)
    logs = np.log2(conditional, where=conditional > 0, out=np.zeros_like(masses))
    cost = -np.sum(masses * logs)
    gradient = (-2 * states * logs) @ root.conj()
    return cost, gradient


def isometry(matrix):
    left, _, right = np.linalg.svd(matrix, full_matrices=False)
    return left @ right


def minimise(rng, root, basis):
    """Optimise arbitrary complex rows within this reference subspace."""
    dim = basis.shape[1]
    shape = (2 * dim, dim)
    frame = isometry(rng.normal(size=shape) + 1j * rng.normal(size=shape))
    partial = root @ basis.conj()
    for _ in range(1600):
        cost, grad = entropy_and_gradient(frame, partial)
        normal = frame.conj().T @ grad
        tangent = grad - frame @ ((normal + normal.conj().T) / 2)
        norm2 = np.vdot(tangent, tangent).real
        if norm2 < 1e-16:
            break
        step = 1.0
        while step > 1e-10:
            candidate = isometry(frame - step * tangent)
            new_cost, _ = entropy_and_gradient(candidate, partial)
            if new_cost <= cost - 1e-4 * step * norm2:
                break
            step *= 0.5
        else:
            break
        frame = candidate
    return frame @ basis.conj().T


def independent_check(bras, root):
    """Check the barycentre, partial-trace entropy, and complementary information."""
    dim = root.shape[0]
    check_measurement(bras, dim)
    psi = np.zeros((dim, dim, dim), dtype=complex)
    psi[np.arange(dim), np.arange(dim), :] = root
    # Trace out B before measuring R, separately from forming the conditional AB vectors.
    state_ar = np.einsum("abr,cbs->arcs", psi, psi.conj())
    joint = np.einsum("xr,aras,xs->xa", bras, state_ar, bras.conj()).real
    independent = joint.sum(axis=1, keepdims=True) * joint.sum(axis=0)
    ratio = np.divide(joint, independent, out=np.ones_like(joint), where=joint > 0)
    info = xlogy(joint, ratio).sum() / LN2
    post = np.einsum("xr,abr->xab", bras, psi)
    vectors = post.reshape(len(bras), -1)
    target = psi.reshape(dim ** 2, dim)
    np.testing.assert_allclose(vectors.T @ vectors.conj(), target @ target.conj().T, atol=1e-12)
    cost = 0.0
    for vector in post:
        marginal = vector @ vector.conj().T
        p = marginal.trace().real
        if p > 0:
            cost += p * entr(np.maximum(0, np.linalg.eigvalsh(marginal) / p)).sum() / LN2
    np.testing.assert_allclose(cost, entropy_and_gradient(bras, root)[0], rtol=0, atol=1e-12)
    # cost + info = n S(rho_A); this equals log2(dim) only because S(rho_A) = 1 bit for this family.
    np.testing.assert_allclose(cost + info, np.log2(dim), rtol=0, atol=1e-12)
    return cost, info


def check_rejections():
    for s, copies in [(-0.2, 1), (1.0, 2), (np.nan, 1), (0.5, 3)]:
        try:
            source(s, copies)
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")
    try:
        check_measurement(np.ones((4, 2)), 2)
    except ValueError:
        return
    raise AssertionError("incomplete measurement accepted")


def check_orbit_dimension(swap):
    """Count the real constraints on twirled two-copy Hermitian matrices."""
    columns = []
    for i in range(len(swap)):
        for j in range(i + 1):
            unit = np.zeros_like(swap)
            unit[i, j] = 1
            matrices = [unit + unit.T] if i == j else [unit + unit.T, 1j * (unit - unit.T)]
            for matrix in matrices:
                average = (matrix + swap @ matrix @ swap) / 2
                columns.append(np.concatenate([average.real.ravel(), average.imag.ravel()]))
    rank = np.linalg.matrix_rank(columns, tol=1e-10)
    assert rank == comb(2 + 4 - 1, 4 - 1)
    return rank


def main():
    check_rejections()
    rng = np.random.default_rng(SEED)
    swap = np.eye(4)[[0, 2, 1, 3]]
    signs, basis = np.linalg.eigh(swap)
    print(f"seed={SEED}  starts=4  tolerance={TOL:g} bits")
    print(f"two-copy dimension of permutation-invariant Hermitian matrices={check_orbit_dimension(swap)}")
    for s, copies in [(0.0, 2), (0.6, 1), (0.6, 2)]:
        root = source(s, copies)
        dim = len(root)
        t = (1 - np.sqrt(1 - s * s)) / 2
        expected = copies * entr([t, 1 - t]).sum() / LN2
        # The computational measurement attains Wootters' value for this purification.
        np.testing.assert_allclose(independent_check(np.eye(dim), root)[0], expected, atol=1e-12)
        trials = [minimise(rng, root, np.eye(dim)) for _ in range(4)]
        costs = [independent_check(frame, root)[0] for frame in trials]
        best = trials[np.argmin(costs)]
        cost, info = independent_check(best, root)
        np.testing.assert_allclose(cost, expected, rtol=0, atol=TOL)
        print(f"s={s:.1f} n={copies}  search={cost:.10f}  exact target={expected:.10f}  J={info:.10f}")
        if copies == 2:
            for frame in [best, isometry(rng.normal(size=(8, 4)) + 1j * rng.normal(size=(8, 4)))]:
                enlarged = np.vstack((frame, frame @ swap)) / np.sqrt(2)
                np.testing.assert_allclose(enlarged @ swap, np.roll(enlarged, len(frame), axis=0))
                before = independent_check(frame, root)[0]
                after = independent_check(enlarged, root)[0]
                np.testing.assert_allclose(after, before, rtol=0, atol=1e-12)
            print(f"  random frame before/after recording swap: {before:.10f} / {after:.10f}")
        if s == 0:
            trials = [np.vstack([minimise(rng, root, basis[:, signs == sign])
                                 for sign in (-1, 1)]) for _ in range(4)]
            sect, sect_info = min(independent_check(frame, root) for frame in trials)
            np.testing.assert_allclose(sect, 0.5, rtol=0, atol=TOL)
            print(f"  swap sector first={sect:.10f}  exact target=0.5000000000  J at sector optimum={sect_info:.10f}")


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/sh-reference/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/sh-reference/check_sh-reference.py"
RUN_PARAMETERS = "seed 20040310; four starts per optimisation; source rho_s=(I+sX)/2 on span{|00>,|11>} with s=0 (fair classical source) and s=0.6; n=1,2 copies; tolerances 1e-8 bits (minima against analytic values) and 1e-12 (exact identities); singular-value threshold 1e-10"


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
