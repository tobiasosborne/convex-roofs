"""Check the complete-graph pair energy and small hidden-entropy ladders using integers.
From /home/tobias/Projects/convex-roofs run:
bin/light -- .venv/bin/python -B src/mc-meanfield/check.py
Writes runs/mc-meanfield/checks.json. Deterministic, no floating-point tolerance.
"""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[2]


def pair_check(n):
    """Minimise the complete-graph ZZ energy over the n+1 magnetisations."""
    if type(n) is not int or n < 2:
        raise ValueError("the pair interaction needs an integer site count of at least two")
    eigenvalue = min(
        Fraction((n - 2 * down) ** 2 - n, n * (n - 1))
        for down in range(n + 1)
    )
    return {
        "sites": n,
        "ground_energy_density": str(eigenvalue),
        "product_minimum": "0",
        "full_trace_norm_bound": str(min(Fraction(2), Fraction(32, n))),
    }


def code_rows(m):
    """Generate the truth tables of all monomials up to the middle degree."""
    if type(m) is not int or m not in (3, 5):
        raise ValueError("this exhaustive check supports m=3 or m=5")
    rows = []
    for degree in range((m - 1) // 2 + 1):
        for variables in combinations(range(m), degree):
            mask = sum(1 << bit for bit in variables)
            rows.append(sum(1 << point for point in range(2**m) if point & mask == mask))
    return rows


def enumerate_code(m):
    words = [0]
    for row in code_rows(m):
        words.extend([word ^ row for word in words])
    return words


def code_check(m):
    words = enumerate_code(m)
    n = 2**m
    size = len(set(words))
    if size != len(words) or size & (size - 1):
        raise ValueError("the generator rows must be independent")
    dimension = size.bit_length() - 1
    minimum_weight = min(word.bit_count() for word in words if word)
    fair_sites = sum(
        2 * sum((word >> site) & 1 for word in words) == size for site in range(n)
    )
    rows = code_rows(m)
    self_dual = dimension * 2 == n and all(
        (a & b).bit_count() % 2 == 0 for a in rows for b in rows
    )
    if fair_sites != n or not self_dual:
        raise ValueError("the code must be self-dual with fair coordinates")
    return {
        "variables": m,
        "sites": n,
        "code_size": size,
        "minimum_nonzero_weight": minimum_weight,
        "largest_guaranteed_product_marginal": minimum_weight - 1,
        "alice_entropy_bits": dimension,
        "total_correlation_bits": fair_sites - dimension,
    }


def main():
    report = {
        "source": "src/mc-meanfield/check.py",
        "command": "bin/light -- .venv/bin/python -B src/mc-meanfield/check.py",
        "base_commit": subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True
        ).strip(),
        "arithmetic": "integers and rational fractions, deterministic exhaustive finite checks",
        "pair_ZZ": [pair_check(n) for n in (3, 4, 8, 16, 32, 63, 128, 256)],
        "binary_ladders": [code_check(m) for m in (3, 5)],
    }
    output = ROOT / "runs" / "mc-meanfield" / "checks.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
