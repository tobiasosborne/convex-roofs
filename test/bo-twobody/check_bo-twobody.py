"""Does the fixed-density two-body gap obey the double-excitation bound?

Run from the repository root:
bin/light -- .venv/bin/python test/bo-twobody/check_bo-twobody.py
It writes its output, with parameters and commit, to runs/bo-twobody/check.txt (quoted by the node).

Numerical checks. The grid roof is an upper bound, each spectral dual value is a
lower bound on the bosonic minimum, and sampling directions underestimates t.
The comparison therefore uses the conservative side of all three approximations.
"""

from itertools import combinations, combinations_with_replacement
from math import comb, prod

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog


SEED = 26081207
DUAL_TOL = 2e-6
LP_OPTIONS = {"primal_feasibility_tolerance": 1e-9,
              "dual_feasibility_tolerance": 1e-9}


def occupations(r, n):
    return [tuple(word.count(i) for i in range(r))
            for word in combinations_with_replacement(range(r), n)]


def lift(matrix, r, k, n):
    """Split an n-boson occupation into k labelled slots and n-k spectators."""
    small = occupations(r, k)
    whole = occupations(r, n)
    spectator = {occ: i for i, occ in enumerate(occupations(r, n-k))}
    split = np.zeros((len(spectator), len(small), len(whole)))
    for j, a in enumerate(whole):
        for i, b in enumerate(small):
            rest = tuple(ai-bi for ai, bi in zip(a, b))
            if min(rest) >= 0:
                ways = prod(comb(ai, bi) for ai, bi in zip(a, b))
                split[spectator[rest], i, j] = np.sqrt(ways / comb(n, k))
    return (split.transpose(0, 2, 1) @ matrix @ split).sum(axis=0)


def pair_embedding(r):
    eye = np.eye(r)
    columns = []
    for i, j in combinations_with_replacement(range(r), 2):
        pair = np.kron(eye[i], eye[j]) + np.kron(eye[j], eye[i])
        columns.append(pair / np.linalg.norm(pair))
    return np.column_stack(columns)


def pair_data(matrix, rays):
    """Cost and double-excitation sum at every sampled ray, in labelled slots."""
    r = rays.shape[1]
    embed = pair_embedding(r)
    full = embed @ matrix @ embed.T
    squares = (rays[:, :, None] * rays[:, None, :]).reshape(-1, r*r)
    acted = squares @ full.T
    costs = (squares.conj() * acted).sum(axis=1).real
    perpendicular = np.eye(r) - rays[:, :, None] * rays[:, None, :].conj()
    double = perpendicular @ acted.reshape(-1, r, r) @ perpendicular.transpose(0, 2, 1)
    sizes = np.linalg.svd(double, compute_uv=False).sum(axis=1)
    return costs, sizes


def fields(r):
    units = np.eye(r)
    diagonal = [np.diag(units[i] - units[-1]) for i in range(r-1)]
    off_diagonal = []
    for i, j in combinations(range(r), 2):
        eij = np.outer(units[i], units[j])
        off_diagonal.extend([eij + eij.T, 1j*(eij.T - eij)])
    return np.array(diagonal + off_diagonal)


def expectations(rays, matrices):
    return np.einsum("bi,fij,bj->bf", rays.conj(), matrices, rays).real


def spanning_rays(rho):
    """Finite set whose convex hull contains rho in its interior.

    Before applying sqrt(rho), each pair of coordinate vectors and its real
    and imaginary superpositions give bases. Their projectors span all
    Hermitian matrices and average (with positive weights) to I/r.
    """
    r = len(rho)
    eye = np.eye(r)
    raw = list(eye)
    for i, j in combinations(range(r), 2):
        raw.extend(eye[i] + phase*eye[j] for phase in [1, -1, 1j, -1j])
    values, vectors = np.linalg.eigh(rho)
    root = (vectors * np.sqrt(values)) @ vectors.conj().T
    rays = np.array(raw) @ root.T
    return rays / np.linalg.norm(rays, axis=1, keepdims=True)


def dual_interval(matrix, rho, n):
    """Bracket the level by diagonalisation and linear optimisation over fields."""
    r = len(rho)
    basis = fields(r)
    target = np.einsum("ij,fji->f", rho, basis).real
    ham = lift(matrix, r, 2, n)
    shifts = np.array([lift(b, r, 1, n) - mean*np.eye(len(ham))
                       for b, mean in zip(basis, target)])
    anchors = spanning_rays(rho)
    moments = expectations(anchors, basis) - target
    energies, _ = pair_data(matrix, anchors)
    free_energies, free_states = eigh(ham)
    moments = np.vstack((moments, expectations(free_states.T, shifts)))
    energies = np.r_[energies, free_energies]
    # Maximising v over these constraints tests only known states, giving an
    # upper bound on the true dual maximum. Each new ground state adds a cut.
    objective = np.r_[np.zeros(len(basis)), -1.]
    lower = free_energies[0]  # The zero field is always admissible.
    for _ in range(1200):
        cuts = np.column_stack((moments, np.ones(len(energies))))
        lp = linprog(objective, A_ub=cuts, b_ub=energies,
                     bounds=(None, None), method="highs", options=LP_OPTIONS)
        assert lp.success, lp.message
        witness = lp.x[:-1]
        upper = lp.x[-1]
        adjusted = ham - np.einsum("f,fij->ij", witness, shifts)
        eigenvalues, vectors = eigh(adjusted, subset_by_index=[0, 0])
        lower = max(lower, eigenvalues[0])
        if upper-lower <= DUAL_TOL:
            assert upper >= lower-2e-8
            return lower, upper
        state = vectors[:, 0]
        moments = np.vstack((moments, expectations(state[None, :], shifts)))
        energies = np.append(energies, np.vdot(state, ham @ state).real)
    raise AssertionError("field optimisation did not bracket the level")


def grid(rng, r, size):
    if r == 2:
        i = np.arange(size)
        p = (i + 0.5)/size
        phase = np.pi*(3-np.sqrt(5))*i
        return np.column_stack((np.sqrt(1-p), np.sqrt(p)*np.exp(1j*phase)))
    rays = rng.normal(size=(size, r)) + 1j*rng.normal(size=(size, r))
    return rays / np.linalg.norm(rays, axis=1, keepdims=True)


def grid_roof(rays, costs, rho):
    basis = fields(len(rho))
    target = np.r_[1, np.einsum("ij,fji->f", rho, basis).real]
    moments = np.vstack((np.ones(len(rays)), expectations(rays, basis).T))
    lp = linprog(costs, A_eq=moments, b_eq=target, method="highs", options=LP_OPTIONS)
    assert lp.success, lp.message
    assert np.max(np.abs(moments @ lp.x - target)) < 1e-8
    return lp.fun


def qubit_roof(matrix, rho):
    """For f(n)=a+b.n+n.Q.n, the minimum variance cost is
    lambda_low(Q)*(1-|mean n|^2). The chord through the mean parallel to a
    lowest eigenvector attains it. This independently checks the grid LP.
    """
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
             np.diag([1., -1.])]
    embed = pair_embedding(2)
    full = embed @ matrix @ embed.T
    quadratic = np.array([[np.trace(full @ np.kron(a, b)).real/4 for b in pauli]
                          for a in pauli])
    mean = np.array([np.trace(rho @ a).real for a in pauli])
    return (np.trace(full @ np.kron(rho, rho)).real
            + np.linalg.eigvalsh(quadratic)[0] * (1 - mean @ mean))


def small_examples():
    matrix = np.diag([1., -1., 1.])
    rho = np.eye(2)/2
    equator = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
    costs, sizes = pair_data(matrix, equator)
    assert np.max(abs(costs)) < 1e-14 and np.max(abs(sizes-1)) < 1e-14
    error = 0.
    even_gaps = []
    for n in range(2, 9):
        lower, upper = dual_interval(matrix, rho, n)
        exact = -1/(n-1) if n % 2 == 0 else -1/n
        error = max(error, abs(lower-exact), abs(upper-exact))
        if n % 2 == 0:
            even_gaps.append(-lower)
    assert error <= 1e-12
    print("Z tensor Z, even gaps:", ", ".join(f"{g:.9f}" for g in even_gaps))
    print(f"both parities N=2..8, largest endpoint error {error:.2e}")

    # |00> maps to (|12>+|21>)/sqrt(2): two labelled coefficients.
    pair = np.zeros((6, 6))
    pair[0, 4] = pair[4, 0] = 1
    _, sizes = pair_data(pair, np.eye(3)[:1])
    assert abs(sizes[0]-np.sqrt(2)) < 1e-14
    print(f"labelled qutrit pair at |0>: {sizes[0]:.9f}")


def random_examples():
    rng = np.random.default_rng(SEED)
    for r, size in [(2, 6000), (3, 8000)]:
        ratios = []
        widths = []
        grid_errors = []
        for _ in range(2):
            d = r*(r+1)//2
            raw = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
            matrix = raw + raw.conj().T
            matrix /= np.max(abs(np.linalg.eigvalsh(matrix)))
            raw = rng.normal(size=(r, r)) + 1j*rng.normal(size=(r, r))
            rho = raw @ raw.conj().T + r*np.eye(r)
            rho /= np.trace(rho).real
            rays = np.vstack((grid(rng, r, size), spanning_rays(rho)))
            costs, sizes = pair_data(matrix, rays)
            grid_upper = grid_roof(rays, costs, rho)
            if r == 2:
                exact_roof = qubit_roof(matrix, rho)
                diff = grid_upper - exact_roof
                assert -1e-8 <= diff <= 2e-3
                grid_errors.append(diff)
            # Subtract a genuine, complex one-body field and compare pointwise.
            field = sum((j+1)*b for j, b in enumerate(fields(r))) / r
            _, shifted_sizes = pair_data(matrix-lift(field, r, 1, 2), rays)
            assert np.max(abs(shifted_sizes-sizes)) < 1e-12
            for n in (2, 4, 8):
                lower, upper = dual_interval(matrix, rho, n)
                if r == 2:
                    assert upper <= exact_roof + DUAL_TOL
                ratio = (grid_upper-lower)*(n-1)/sizes.max()
                assert -1e-8 <= ratio <= 1+1e-8
                widths.append(upper-lower)
                ratios.append(ratio)
        print(f"r={r}, six levels: max conservative ratio {max(ratios):.6f}, "
              f"max dual interval width {max(widths):.2e}")
        if grid_errors:
            print(f"qubit LP: max excess over analytic roof {max(grid_errors):.2e}")


def main():
    small_examples()
    random_examples()


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/bo-twobody/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/bo-twobody/check_bo-twobody.py"
RUN_PARAMETERS = "seed 26081207; two Hermitian costs of operator norm one and two full-rank means per dimension r=2,3; N=2,4,8; 6000 Bloch directions or 8000 qutrit rays in the grid LP; stopping width 2e-6; LP feasibility tolerance 1e-9"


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
