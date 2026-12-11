"""How large are the pair error, the hidden entropy and the Bell-insertion guarantee?
From /home/tobias/Projects/convex-roofs run:
bin/light -- .venv/bin/python -B src/mc-meanfield/check.py
Writes runs/mc-meanfield/checks.json and eight-rung-window.svg. No random sampling.
"""

from decimal import Decimal, localcontext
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
    with localcontext() as ctx:
        ctx.prec = 100
        sharp = min(Decimal(2), 6 * (2 + Decimal(2).sqrt()) / n)
    return {
        "sites": n,
        "ground_energy_density": str(eigenvalue),
        "product_minimum": "0",
        "ckmr_full_trace_norm_bound": str(min(Fraction(2), Fraction(32, n))),
        "sharp_full_trace_norm_bound": str(sharp),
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
        "flat_alice_entropy_bits": n,
        "total_correlation_bits": fair_sites - dimension,
    }


def bell_check():
    """Evaluate the bound in log space, without constructing its input dimension."""
    q = 2**32
    exponent = 3 * 272 * 350 * q * (q - 1) - 2
    with localcontext() as ctx:
        ctx.prec = 160  # guard digits for the subtraction 1 - 2^-128
        two = Decimal(2)
        ln2 = two.ln()
        eta = two ** -128
        g0 = 3 / (two**34 * ln2)
        L = 160
        h2 = -(eta * eta.ln() + (1 - eta) * (1 - eta).ln()) / ln2
        noise = 2 * h2 + 4 * eta * 32
        log_d = Decimal(3).ln() / ln2 + exponent
        log_b = 2 * (g0 / 2).ln() / ln2 - Decimal(4 * L).ln() / ln2 - 2 * log_d
        source_comparison = Decimal("0.99") * Decimal(q).ln() - 1 - (
            2 * (Decimal(25) / 8) ** 2 / (1 - 1 / Decimal(64)) ** 2
        )
        r = q * (q - 1)
        m_required = (
            r * Decimal(128 * q + 1).ln() + (2 / (1 - Decimal("0.99").sqrt())).ln()
        ) / (2 * (Decimal(25) / 24).ln())
        ctx.prec = 100
        return {
            "q": q, "input_dimension_power_of_two": exponent, "L": L,
            "source_eq_4_17_lower_estimate": str(+source_comparison),
            "source_eq_4_18_required_m_over_r": str(m_required / r),
            "noise_over_eta": str(noise / eta),
            "log2_formation_saving_lower_bound_bits": str(+log_b),
            "exact_dyadic_lower_bound_negative_exponent": 2 * exponent + 79,
        }


def ladder_figure(row):
    """Draw the same three-rung window and label each state's full Alice entropy."""
    n = row["sites"]
    window = row["largest_guaranteed_product_marginal"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="650" height="160" viewBox="0 0 650 160">',
             '<title>Eight-rung states with identical three-rung windows</title>',
             '<g font-family="League Spartan, sans-serif" font-size="15" fill="#161514">']
    for y, label, entropy in [(36, "Code", row["alice_entropy_bits"]),
                              (110, "After Hadamards", row["flat_alice_entropy_bits"])]:
        parts.append(f'<text x="6" y="{y + 6}">{label}</text>')
        parts.append(f'<rect x="151" y="{y - 19}" width="{(window - 1)*32 + 28}" height="54" rx="5" fill="#f9dccf" stroke="#b7401c"/>')
        for dy in (0, 17):
            parts.append(f'<path d="M165 {y+dy} h{(n-1)*32}" stroke="#45423d"/>')
        for i in range(n):
            x = 165 + i * 32
            parts.append(f'<path d="M{x} {y} v17" stroke="#45423d"/>')
            for dy in (0, 17):
                parts.append(f'<circle cx="{x}" cy="{y+dy}" r="3" fill="#161514"/>')
        parts.append(f'<text x="415" y="{y + 6}">All of Alice: {entropy} bits</text>')
    parts.append('</g></svg>')
    return '\n'.join(parts) + '\n'


def main():
    report = {
        "source": "src/mc-meanfield/check.py",
        "command": "bin/light -- .venv/bin/python -B src/mc-meanfield/check.py",
        "base_commit": subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True
        ).strip(),
        "arithmetic": "Exact integers and fractions for energies and codes. Decimal with 100 significant digits for sharp bounds and Bell logarithms. No sampling or solver tolerance.",
        "pair_ZZ": [pair_check(n) for n in (3, 4, 8, 16, 32, 63, 128, 256)],
        "binary_ladders": [code_check(m) for m in (3, 5)],
        "bell_insertion": bell_check(),
    }
    output = ROOT / "runs" / "mc-meanfield" / "checks.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    output.with_name("eight-rung-window.svg").write_text(
        ladder_figure(report["binary_ladders"][0]), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
