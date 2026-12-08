"""Does the Schur yield satisfy the condensate and block bounds for two qubits?

Run from the repository root:
    bin/light -- .venv/bin/python test/bo-schur/check_bo-schur.py
It writes its output, with parameters and commit, to runs/bo-schur/check.txt (quoted by the node).

All projectors are integer matrices divided by N!. Both endpoint orbitals and
all nine block inequalities are checked exactly. Dense yield expectations for
32 complex Gaussian orbitals (seed 20261208) use absolute tolerance 1e-10.
The largest matrix has 64 rows; no exact matrix entry exceeds int64 here.
"""

from dataclasses import dataclass
from itertools import permutations
from math import comb, factorial, log2, prod

import numpy as np


SEED = 20261208
TOL = 1e-10


@dataclass
class Sector:
    dimension: int                 # f^(N-j,j), coordinates mixed by permutations
    copies: int                    # dimension of the U factor
    projector_numerator: np.ndarray  # denominator N!


@dataclass
class Level:
    sectors: list[Sector]
    yield_matrix: np.ndarray       # C_N on Alice's labelled slots, in bits


def qubit_sectors(n):
    """Build the central Young projectors by summing explicit permutations.

    The character differences below are differences of traces of permutation
    actions. Their integer coefficients in irreducible characters have squared
    sum one (the Gram check) and their dimensions are positive. Thus each is
    one irreducible character. There are exactly as many as two-row-or-shorter
    diagrams. We also verify the resulting projectors and their weight slices.
    """
    words = np.arange(2**n)
    weights = np.array([int(word).bit_count() for word in words])
    j_values = range(n // 2 + 1)
    dimensions = [comb(n, j) - (comb(n, j - 1) if j else 0) for j in j_values]
    numerators = [np.zeros((2**n, 2**n), dtype=np.int64) for j in j_values]
    character_gram = np.zeros((len(j_values), len(j_values)), dtype=np.int64)
    for perm in permutations(range(n)):
        moved = np.zeros_like(words)
        for old, new in enumerate(perm):
            moved |= ((words >> old) & 1) << new
        # The permutation character on weight-j words counts fixed j-subsets.
        # Its difference with the previous weight is the two-row character.
        fixed = np.bincount(weights[moved == words], minlength=n + 1)
        character = np.diff(fixed[:len(j_values)], prepend=0)
        character_gram += np.outer(character, character)
        for j in j_values:
            numerators[j][moved, words] += dimensions[j] * character[j]

    scale = factorial(n)
    eye = np.eye(2**n, dtype=np.int64)
    assert np.array_equal(character_gram, scale * np.eye(len(j_values), dtype=int))
    assert np.array_equal(sum(numerators), scale * eye)
    sectors = []
    yield_matrix = np.zeros_like(eye, dtype=float)
    for j, p in enumerate(numerators):
        assert np.array_equal(p, p.T)
        assert np.array_equal(p @ p, scale * p)
        f = dimensions[j]
        copies = n - 2 * j + 1
        # Each allowed weight slice contains precisely one copy of this action.
        for weight in range(n + 1):
            trace = p.diagonal()[weights == weight].sum()
            assert trace == (scale * f if j <= weight <= n - j else 0)
        assert np.trace(p) == scale * copies * f
        sectors.append(Sector(f, copies, p))
        yield_matrix += log2(f) * (p / scale)
    return Level(sectors, yield_matrix)


def check_endpoints(n, level):
    """Exponentiate the Bell entropy bounds to inequalities between integers."""
    scale = factorial(n)
    word_count = 2**n
    bell_ranks = []
    for sector in level.sectors:
        p = sector.projector_numerator
        # Alice's state for |00> is concentrated on the all-zero word.
        assert p[0, 0] == (scale if sector is level.sectors[0] else 0)
        rank = int(np.trace(p)) // scale
        bell_ranks.append(rank)    # Bell^N gives exactly rank / 2^N.
    assert level.sectors[0].dimension == 1
    assert sum(bell_ranks) == word_count
    weighted_product = prod(s.dimension**rank for s, rank in zip(level.sectors, bell_ranks))
    copies = sum(s.copies for s in level.sectors)
    assert weighted_product <= 2**(n * word_count) <= weighted_product * copies**word_count
    assert copies <= comb(n + 3, n)
    bell_yield = sum(rank * log2(s.dimension) for s, rank in zip(level.sectors, bell_ranks))
    return bell_ranks, bell_yield / (n * word_count)


def check_orbitals(n, level, orbitals):
    worst_error = 0.0
    delta = log2(sum(s.copies for s in level.sectors)) / n
    for z in orbitals:
        sigma = z @ z.conj().T
        local = sigma
        for _ in range(1, n):
            local = np.kron(local, sigma)
        expectation = np.trace(level.yield_matrix @ local) / n
        assert abs(expectation.imag) < TOL
        a, b = np.linalg.eigvalsh(sigma)
        entropy = -sum(x * log2(x) for x in (a, b) if x > 0)
        gap = entropy - expectation.real
        assert -TOL <= gap <= delta + TOL

        # Independent scalar evaluation in a Schmidt basis. Every weight-w
        # word has eigenvalue a^(n-w)b^w. The slice counts were checked above.
        scalar = 0.0
        for j, s in enumerate(level.sectors):
            weight_sum = sum(a**(n-w) * b**w for w in range(j, n - j + 1))
            scalar += s.dimension * log2(s.dimension) * weight_sum / n
        worst_error = max(worst_error, abs(expectation - scalar))
    assert worst_error < TOL
    return worst_error


def check_split(k, l, levels):
    """Find the smallest log rank ratio on the nonempty joint sectors."""
    total_scale = factorial(k+l)
    block_scale = factorial(k) * factorial(l)
    dimension_sum = 0
    found_zero = False
    for a in levels[k].sectors:
        for b in levels[l].sectors:
            q = np.kron(a.projector_numerator, b.projector_numerator)
            for s in levels[k+l].sectors:
                pq = s.projector_numerator @ q
                assert np.array_equal(pq, pq.T)  # Hermitian projectors commute.
                rank, remainder = divmod(int(np.trace(pq)), total_scale * block_scale)
                assert remainder == 0 and rank >= 0
                dimension_sum += rank
                if rank:
                    assert s.dimension >= a.dimension * b.dimension
                    found_zero |= s.dimension == a.dimension * b.dimension
    assert dimension_sum == 2**(k+l) and found_zero
    difference = (levels[k+l].yield_matrix
                  - np.kron(levels[k].yield_matrix, np.eye(2**l))
                  - np.kron(np.eye(2**k), levels[l].yield_matrix))
    least = np.linalg.eigvalsh(difference)[0]
    assert abs(least) < TOL
    return least


def main():
    rng = np.random.default_rng(SEED)
    orbitals = []
    for _ in range(32):
        z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        orbitals.append(z / np.linalg.norm(z))
    levels = {n: qubit_sectors(n) for n in range(1, 7)}
    errors = []
    for n, level in levels.items():
        ranks, bell_yield = check_endpoints(n, level)
        errors.append(check_orbitals(n, level, orbitals))
        copies = sum(s.copies for s in level.sectors)
        print(f"N={n}: Bell weights {ranks}/{2**n}, yield per pair {bell_yield:.12f}, "
              f"delta = log2({copies})/{n}")
    print("Exact for N=1..6: Bell gap within delta; product gap = 0; delta within binomial.")
    print(f"Seed {SEED}, 192 condensate bounds passed; max yield discrepancy {max(errors):.3e}.")
    least = [check_split(k, l, levels) for k in range(1, 4) for l in range(1, 4)]
    print(f"All 9 block minima exactly 0; max absolute numerical minimum {max(map(abs, least)):.3e}.")


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/bo-schur/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/bo-schur/check_bo-schur.py"
RUN_PARAMETERS = "two qubits; exact integer arithmetic for N=1..6 and the nine block splits 1<=k,l<=3; 32 complex Gaussian orbitals with seed 20261208 at absolute tolerance 1e-10"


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
