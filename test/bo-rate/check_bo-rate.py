"""How fast does the Schur level approach formation at logical spin s=4/5?

From the repository root: bin/light -- .venv/bin/python test/bo-rate/check_bo-rate.py
No randomness. SciPy only proposes witnesses. verify_bounds.py reconstructs
both observables independently and accepts the bounds using integer arithmetic.
"""
import csv
from fractions import Fraction
from math import ceil, floor, isqrt, log, log2, sqrt
from pathlib import Path
import subprocess
import sys
import time

from matplotlib.figure import Figure
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import gammaln

sys.dont_write_bytecode = True
from verify_bounds import GRID, log2_bounds, verify

TARGET = Fraction(4, 5)
SIZES = [1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096,
         8192, 16384, 32768, 65536, 131072, 262144]
COMMAND = "bin/light -- .venv/bin/python test/bo-rate/check_bo-rate.py"
RUN = Path(__file__).resolve().parents[2] / "runs" / "bo-rate"


def propose(n):
    """Find a field and trial vector in the subspace even under i -> N-i."""
    if n <= 2:
        return Fraction(0), Fraction(-1, 2**40), [1] * (n+1)
    j = np.arange(n // 2 + 1)
    ratio = j / (n - j + 1)
    log_dim = gammaln(n + 1) - gammaln(j + 1) - gammaln(n - j + 1) + np.log1p(-ratio)
    diagonal = np.zeros(len(j))
    for k in range(1, len(j)):
        diagonal[k] = (ratio[k] * diagonal[k-1]
                       + (1 - ratio[k]) * log_dim[k] / (n * np.log(2)))

    edges = np.sqrt(j[1:] * (n - j[1:] + 1)) / n
    central = 0.0
    if n % 2:
        central = (n // 2 + 1) / n
    else:
        edges[-1] *= np.sqrt(2)

    def ground(field):
        diag = diagonal.copy()
        diag[-1] -= field * central
        vals, vecs = eigh_tridiagonal(diag, -field * edges, select="i",
                                      select_range=(0, 0), lapack_driver="stebz")
        vec = np.abs(vecs[:, 0])
        x = 2 * np.dot(edges * vec[:-1], vec[1:]) + central * vec[-1]**2
        return float(vals[0]), vec, x

    field = brentq(lambda b: ground(b)[2] - float(TARGET), 0.0, 8.0, xtol=2e-14)
    b = Fraction(round(field * 2**48), 2**48)
    energy, vec, _ = ground(float(b))
    e = Fraction(floor((energy - 2e-11) * 2**48), 2**48)
    if n % 2:
        full = np.r_[vec, vec[::-1]] / np.sqrt(2)
    else:
        full = np.r_[vec[:-1] / np.sqrt(2), vec[-1], vec[-2::-1] / np.sqrt(2)]
    return b, e, [int(round(float(x) * 2**52)) for x in full]


def decimal_endpoint(value, upper=False, places=12):
    scale = 10**places
    integer = -((-value * scale) // 1) if upper else (value * scale) // 1
    prefix = "-" if integer < 0 else ""
    whole, part = divmod(abs(integer), scale)
    return f"{prefix}{whole}.{part:0{places}d}"


def remainder_window(s):
    """Threshold on N and the two ends of the window of Statement 2 (floating point)."""
    def h2(p):
        return -p * log2(p) - (1 - p) * log2(1 - p)
    c = sqrt(1 - s*s)
    b = s * log2((1 + c) / (1 - c)) / (2 * c)       # F'(s) for F(x)=h2((1-sqrt(1-x^2))/2)
    t_star = (1 - c) / 2

    def g(t):
        return h2(t) - 2 * b * sqrt(t * (1 - t))
    t_minus, t_plus = t_star / 2, (t_star + 0.5) / 2
    gamma = t_plus / (1 - t_plus)
    h_gamma = -log2(1 - gamma) - gamma / (1 - gamma) * log2(gamma)
    kappa = min(g(t_minus), g(t_plus)) - g(t_star)
    assert kappa > 0
    threshold = ((1 / log(2) + sqrt(2) * b) / kappa)**2
    return (threshold, log2(2 * t_star) / 2,
            2 + h_gamma + b / (2 * sqrt(t_minus * (1 - t_minus))))


def main():
    start = time.monotonic()
    head = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    f_lo, f_hi = [Fraction(k, GRID) - Fraction(8, 5) for k in log2_bounds(5)]
    rows = []
    fit_x, fit_y = [], []
    for n in SIZES:
        field, intercept, vector = propose(n)
        lower, upper = verify(n, TARGET, field, intercept, vector)
        assert upper - lower < Fraction(1, 10**9)
        if n <= 2:
            assert lower == upper == 0
        if n == 3:
            # The positive root near the poles gives (9-sqrt(17))/60 exactly.
            root = isqrt(17 * GRID**2)
            exact_lo = Fraction(9 * GRID - root - 1, 60 * GRID)
            exact_hi = Fraction(9 * GRID - root, 60 * GRID)
            assert lower <= exact_lo <= exact_hi <= upper
        # The Bell projector witnesses trace distance s/2 to separability.
        loss_lo, loss_hi = f_lo - upper, f_hi - lower
        log_lo, log_hi = [Fraction(v, GRID) for v in log2_bounds(n)]
        _, log_np1_hi = log2_bounds(n + 1)
        assert loss_lo >= TARGET**2 * Fraction(log_np1_hi, GRID) / (8 * n)
        if n >= 2:
            logs = {k: Fraction(log2_bounds(k)[0], GRID) for k in (n+2, n+3)}
            theorem_upper_lo = (logs[n+3] - log_hi + 3 * log_lo / (n+3)
                                + 2 * logs[n+2] / n)
            assert loss_hi <= theorem_upper_lo
        ratio_lo = decimal_endpoint(n * loss_lo / log_hi) if n > 1 else ""
        ratio_hi = decimal_endpoint(n * loss_hi / log_lo, True) if n > 1 else ""
        rows.append((n, decimal_endpoint(lower), decimal_endpoint(upper, True),
                     decimal_endpoint(loss_lo), decimal_endpoint(loss_hi, True),
                     ratio_lo, ratio_hi))
        if n >= 256:
            fit_x.append(np.log2(n))
            fit_y.append(float(n * (loss_lo + loss_hi) / 2))

    slope, offset = np.polyfit(fit_x, fit_y, 1)
    RUN.mkdir(parents=True, exist_ok=True)
    with (RUN / "levels.csv").open("w") as out:
        out.write(f"# {COMMAND}\n# source_commit={head} s=4/5 seed=none\n")
        out.write("# integer log grid=2^80; proposal field root xtol=2e-14; dual padding=2e-11;"
                  " maximum accepted certificate width=1e-9; endpoints rounded outward\n")
        out.write(f"# Numerical fit N*gap=slope*log2(N)+intercept, N>=256:"
                  f" slope={slope:.10f} intercept={offset:.10f}\n")
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("N", "level_lo", "level_hi", "gap_lo", "gap_hi",
                         "N_gap_over_log2N_lo", "N_gap_over_log2N_hi"))
        writer.writerows(rows)
    figure = Figure(figsize=(7.1, 3.2), layout="constrained")
    ax = figure.subplots()
    occupations = np.array([row[0] for row in rows])
    block_loss = [row[0] * (float(row[3]) + float(row[4])) / 2 for row in rows]
    ax.plot(fit_x, slope * np.array(fit_x) + offset, color="#b35528", linewidth=1.6,
            label=f"Fit for N ≥ 256 (slope {slope:.6f})")
    ax.scatter(np.log2(occupations), block_loss, s=22, facecolor="white", edgecolor="#154875",
               linewidth=1.4, label="Certified level midpoints", zorder=3)
    exponents = np.arange(0, 19, 3)
    ax.set_xticks(exponents, [f"{2**int(e):,}" for e in exponents])
    ax.set_xlabel("Number of pairs N (logarithmic scale)")
    ax.set_ylabel("Formation loss per block (bits)")
    ax.set_title("Logical two-qubit state, s = 4/5", loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    figure.savefig(RUN / "rate.png", dpi=160)
    n, lo, hi, _, _, ratio_lo, ratio_hi = rows[-1]
    threshold, window_lo, window_hi = remainder_window(float(TARGET))
    remainder_lo = n * loss_lo - log_hi / 2
    remainder_hi = n * loss_hi - log_lo / 2
    in_range = [size for size in SIZES if size >= threshold]
    assert in_range == [n]
    assert window_lo <= remainder_lo <= remainder_hi <= window_hi
    with (RUN / "check.tex").open("w") as out:
        out.write(f"% Generated by {COMMAND} at {head}.\n")
        out.write(f"For $N={n}$ the certified level interval is $[{lo},{hi}]$ bits"
                  f" and $N(\\EF-L_N^S)/\\log_2N$ lies in $[{ratio_lo},{ratio_hi}]$.\n"
                  f"On the {len(fit_x)} powers of two from 256 to {n},"
                  f" fitting $N(\\EF-L_N^S)$ to a constant plus a multiple"
                  f" of $\\log_2 N$ gives numerical slope {slope:.6f}.\n"
                  f"In floating point, the threshold on $N$ in Statement~2 at $s=4/5$"
                  f" is ${threshold:.1f}$, so of the {len(SIZES)} tabulated sizes only"
                  f" $N={n}$ lies in the range where the upper half of"
                  f" \\eqref{{eq:bor-remainder}} is proved. The window there is"
                  f" $[{floor(window_lo*1000)/1000:.3f},{ceil(window_hi*1000)/1000:.3f}]$, and the certified"
                  f" $N(\\EF-L_N^S)-\\frac12\\log_2N$ lies in"
                  f" $[{decimal_endpoint(remainder_lo, places=6)},{decimal_endpoint(remainder_hi, True, 6)}]$.\n")
    print(f"{len(rows)} certified levels in {time.monotonic()-start:.1f} s; exact zero at N=1,2")
    print(f"N={n}: level [{lo},{hi}], normalized gap [{ratio_lo},{ratio_hi}]")
    print(f"Numerical fit: slope {slope:.10f}, intercept {offset:.10f}")


if __name__ == "__main__":
    main()
