"""Is the yield of a condensate a concave function of Alice's reduced state?  (node bo-locc, open remark)

Question.  For a ray P with Alice's reduced state tau, y_N(tau) = tr(M_N P^(x)N)
  = (1/N) sum_lambda log2(f^lambda) f^lambda s_lambda(eigenvalues of tau)   (s_lambda: Schur polynomial).
  If y_N is concave in tau, Statements 2 and 3 of the node make the roof of y_N (the least yield over
  mixtures of condensates with a given mean) monotone on average, at that N.
  Qubit tau, eigenvalues p, 1-p: concave in tau iff concave in p (symmetric under p -> 1-p).  Scan of the
  second derivative y_N''(p), formed term by term, on p = 0, 1/1000, ..., 1.
  Three-dimensional tau: midpoint test in the eigenvalues (a symmetric concave function of the
  eigenvalues is concave in tau), random pairs, half of them near the edge of the simplex.
Numerical (float64), a scan and not a proof.

Command (from the repository root; under a minute):
  bin/light -- .venv/bin/python -B test/bo-locc/condensate_yield.py [--write]
Prints; with --write also writes runs/bo-locc/condensate_yield.txt.
"""
import argparse
import subprocess
from math import comb, factorial, log2

import numpy as np

OUT = []


def out(s=""):
    print(s, flush=True)
    OUT.append(s)


def y2(N, p):
    """Return y_N(p), y_N''(p) and the sum of the absolute values of the terms of y_N''."""
    q = 1 - p
    y, d2, size = np.zeros_like(p), np.zeros_like(p), np.zeros_like(p)

    def mono(a, b):
        return p ** a * q ** b if a >= 0 and b >= 0 else np.zeros_like(p)
    for j in range(1, N // 2 + 1):
        f = comb(N, j) - comb(N, j - 1)
        c = f * log2(f) / N
        for i in range(N - 2 * j + 1):
            a, b = N - j - i, j + i
            y += c * mono(a, b)
            for cc, m in ((a * (a - 1), mono(a - 2, b)), (-2 * a * b, mono(a - 1, b - 1)),
                          (b * (b - 1), mono(a, b - 2))):
                d2 += c * cc * m
                size += abs(c * cc) * m
    return y, d2, size


def partitions3(N):
    return [(a, b, N - a - b) for a in range(N, -1, -1) for b in range(min(a, N - a), -1, -1) if N - a - b <= b]


def fdim(lam):
    l = [lam[i] + 2 - i for i in range(3)]
    return factorial(sum(lam)) * (l[0] - l[1]) * (l[0] - l[2]) * (l[1] - l[2]) // (
        factorial(l[0]) * factorial(l[1]) * factorial(l[2]))


def y3(N, x):
    """y_N at eigenvalue triples x (shape (n,3)); Schur polynomials from Jacobi-Trudi."""
    h = {k: 0.0 for k in range(-3, 0)}
    for k in range(N + 3):
        h[k] = sum(x[:, 0] ** a * x[:, 1] ** b * x[:, 2] ** (k - a - b) for a in range(k + 1) for b in range(k - a + 1))
    r, tot = 0.0, 0.0
    for lam in partitions3(N):
        m = [[h[lam[i] - i + j] for j in range(3)] for i in range(3)]
        s = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
             + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        f = fdim(lam)
        r, tot = r + f * log2(f) * s / N, tot + f * s
    assert np.abs(tot - 1).max() < 1e-9       # the types' probabilities sum to one
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="also write runs/bo-locc/condensate_yield.txt")
    args = ap.parse_args()
    com = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    out("# condensate_yield.py: node bo-locc, concavity of y_N(tau) = tr(M_N P^N) (numerical scan)")
    out(f"# command: bin/light -- .venv/bin/python -B test/bo-locc/condensate_yield.py --write ; commit {com}")
    p = np.linspace(0, 1, 1001)
    y, _, _ = y2(3, p)
    out(f"[qubit] N = 3: max |y_3(p) - (2/3) p(1-p)| = {np.abs(y - 2 / 3 * p * (1 - p)).max():.1e}")
    worst, rows = -np.inf, []
    for N in range(3, 61):
        y, d2, size = y2(N, p)
        k = int(np.argmax(d2))
        worst = max(worst, d2[k])
        rows.append((N, d2[k], p[k], 1e-15 * N * size.max()))
    out("[qubit] N, largest y_N''(p) on 1001 points, where, scale of rounding error")
    for r in rows:
        if r[0] in (3, 4, 5, 6, 8, 12, 20, 40, 60):
            out(f"    {r[0]:3d}  {r[1]:+.4e}  p = {r[2]:.3f}  {r[3]:.0e}")
    out(f"[qubit] N = 3..60: values of N with largest y_N'' > 0: {[r[0] for r in rows if r[1] > 0]}; "
        f"largest over all N: {worst:+.3e}")
    rng = np.random.default_rng(20261222)
    n = 20000
    A, B = rng.dirichlet(np.ones(3), n), rng.dirichlet(np.ones(3), n)
    A[::2] = rng.dirichlet(0.2 * np.ones(3), len(A[::2]))
    out(f"[d = 3] seed 20261222, {n} pairs of eigenvalue triples: least y((x+x')/2) - (y(x)+y(x'))/2")
    for N in (3, 4, 5, 6, 8, 12):
        d = y3(N, (A + B) / 2) - (y3(N, A) + y3(N, B)) / 2
        out(f"    N = {N:2d}: {d.min():+.3e}")
    if args.write:
        with open("runs/bo-locc/condensate_yield.txt", "w") as fh:
            fh.write("\n".join(OUT) + "\n")
