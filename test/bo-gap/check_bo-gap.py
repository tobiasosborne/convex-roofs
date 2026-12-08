"""What is the exact qubit minimum at I/2 for each N from 2 through 12?
Run: bin/light -- .venv/bin/python test/bo-gap/check_bo-gap.py
It writes its output, with parameters and commit, to runs/bo-gap/check.txt (quoted by the node).
"""

from fractions import Fraction


HALF = Fraction(1, 2)


def occupation_data(n):
    # A Dicke vector gives equal probability to strings with the same population.
    counts = [0] * (n + 1)
    first_down = [0] * (n + 1)
    pair_product = [0] * (n + 1)
    for word in range(1 << n):
        j = word.bit_count()
        first = word & 1
        second = (word >> 1) & 1
        counts[j] += 1
        first_down[j] += first
        pair_product[j] += 1 if first == second else -1
    down = [Fraction(hits, size) for hits, size in zip(first_down, counts)]
    energy = [Fraction(total, size) for total, size in zip(pair_product, counts)]
    return down, energy


def candidate_mixtures(down):
    # Erasing coherences in the number basis keeps the pair energy and both
    # one-body populations. It sets the off-diagonal marginal to zero, as required.
    # With total mass and one population fixed, any three positive weights
    # admit a nonzero variation of either sign. A vertex has at most two weights.
    for j, population in enumerate(down):
        if population == HALF:
            yield ((j, Fraction(1)),)
        if population < HALF:
            for k, other in enumerate(down):
                if other > HALF:
                    weight = (other - HALF) / (other - population)
                    yield ((j, weight), (k, 1 - weight))


def check_level(n):
    down, energy = occupation_data(n)
    trials = {}
    for mixture in candidate_mixtures(down):
        assert sum(weight for _, weight in mixture) == 1
        assert sum(weight * down[j] for j, weight in mixture) == HALF
        trials[mixture] = sum(weight * energy[j] for j, weight in mixture)
    minimum = min(trials.values())
    optimisers = [mixture for mixture, cost in trials.items() if cost == minimum]
    middle = n // 2
    if n % 2:
        assert minimum == Fraction(-1, n)
        assert optimisers == [((middle, HALF), (middle + 1, HALF))]
    else:
        assert minimum == Fraction(-1, n - 1)
        assert optimisers == [((middle, Fraction(1)),)]
    return minimum


def main():
    minima = [check_level(n) for n in range(2, 13)]
    print("N=2..12, exact minima:", ", ".join(map(str, minima)))
    print("All 11 diagonal optimisers have the expected occupations, weights and marginal I/2.")


# Rule 6: the node's Check paragraph quotes RUN_FILE, which this block writes.
RUN_FILE = "runs/bo-gap/check.txt"
RUN_COMMAND = "bin/light -- .venv/bin/python test/bo-gap/check_bo-gap.py"
RUN_PARAMETERS = "exact rational arithmetic (no seeds, no tolerances); qubit at I/2, N=2..12"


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
