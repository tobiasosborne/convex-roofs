"""Exact checks for bo-toeplitz, Statement 5 (a kink at a full-rank state) and "On the circle".

Questions (exact rational arithmetic, no floating point except the printed decimals):
 1. One qubit, f = |y_Z|, Dicke energies c_j = E|2t - 1| with t ~ Beta(N-j+1, j+1)
    (the diagonal of T_N(|y_Z|) in the Dicke basis).  For N = 1..60: is c_j nonincreasing for
    j <= (N-1)/2 and symmetric (so smallest at the middle), as Statement 5 proves?  Is
    c_{N/2} = C(N+1, N/2)/2^(N+1) for even N, and do the bounds
    (N+1)/((N+2) sqrt(2N)) <= c_{N/2} <= sqrt(N+1)/(N+2) hold (checked squared, exactly)?
    For odd N, is c_{(N-1)/2} equal to the even value at N-1 (Statement 5, step <1>3)?
 2. On the circle: is the integral of the real condensates |theta;N><theta;N| d theta/(2 pi) equal
    to diag(b_{N,j}), b_{N,j} = C(N,j)/2^N, in the circular occupation basis of rb-bosons
    (components a_{N,j} e^{-i(j-N/2) theta}), so not a multiple of I for N >= 2?  Exact: the
    (j,l) entry is a_j a_l times the average of e^{-i(j-l) theta}, which is 1 if j = l else 0;
    the check is that the diagonal b_{N,j} is not constant (N = 2..12).

Command (from the repository root):
    bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz_exact.py [--write-runs]
Output: scratch/bo-toeplitz/check-exact.txt; with --write-runs, runs/bo-toeplitz/check-exact.txt.
"""
import os
import subprocess
import sys
from fractions import Fraction
from math import comb

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTDIR = os.path.join(ROOT, "runs" if "--write-runs" in sys.argv[1:] else "scratch", "bo-toeplitz")
lines = []


def out(s=""):
    lines.append(s)
    print(s)


def integrate(poly, lo, hi):
    """poly = list of Fractions, coefficient of t^k at index k."""
    return sum(c * (hi ** (k + 1) - lo ** (k + 1)) / (k + 1) for k, c in enumerate(poly))


def mul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def c_j(N, j):
    # density (N+1) C(N,j) t^(N-j) (1-t)^j
    w = [Fraction(0)] * (N - j) + [Fraction(1)]
    for _ in range(j):
        w = mul(w, [Fraction(1), Fraction(-1)])
    w = [x * (N + 1) * comb(N, j) for x in w]
    g = mul(w, [Fraction(-1), Fraction(2)])  # (2t - 1) * density
    half = Fraction(1, 2)
    return integrate(g, half, Fraction(1)) - integrate(g, Fraction(0), half)


def main():
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                         capture_output=True, text=True).stdout.strip()
    out("# bo-toeplitz exact checks")
    out(f"# command: bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz_exact.py "
        f"{' '.join(sys.argv[1:])}  (git {rev})")
    ok = True
    out("\n[1] |y_Z| at I/2: c_j = E|2t-1|, t ~ Beta(N-j+1, j+1)")
    even_vals = {}
    mono_all = closed_all = bounds_all = True
    odd_eq = []
    for N in range(1, 61):
        c = [c_j(N, j) for j in range(N + 1)]
        sym = all(c[j] == c[N - j] for j in range(N + 1))
        mono = all(c[j] >= c[j + 1] for j in range(0, (N - 1) // 2 + 1) if j + 1 <= N)
        mono_all &= sym and mono
        m = N // 2
        if N % 2 == 0:
            closed = c[m] == Fraction(comb(N + 1, m), 2 ** (N + 1))
            lo2 = Fraction((N + 1) ** 2, (N + 2) ** 2 * 2 * N)      # lower bound, squared
            hi2 = Fraction(N + 1, (N + 2) ** 2)                     # upper bound, squared
            bnd = lo2 <= c[m] ** 2 <= hi2
            # the weaker displayed form of Statement 5, 3/(8 sqrt m) <= c_m <= 1/sqrt(2m), squared
            bnd &= Fraction(9, 64 * m) <= c[m] ** 2 <= Fraction(1, 2 * m)
            closed_all &= closed
            bounds_all &= bnd
            even_vals[N] = c[m]
        else:
            if N - 1 in even_vals:
                odd_eq.append(c[(N - 1) // 2] == even_vals[N - 1])
            elif N == 1:
                odd_eq.append(c[0] == Fraction(1, 2))  # N - 1 = 0: the even value C(1,0)/2 = 1/2
        if N in (2, 3, 4, 10, 11, 30, 31, 60):
            out(f"  N={N:2d}: smallest c_j at j={min(range(N + 1), key=lambda j: c[j])}, "
                f"value {float(min(c)):.10f}, symmetric {sym}, nonincreasing to the middle {mono}")
    ok &= mono_all and closed_all and bounds_all and all(odd_eq)
    out(f"  N = 1..60: symmetric and nonincreasing to the middle: {mono_all}")
    out(f"  even N <= 60: c_(N/2) = C(N+1,N/2)/2^(N+1): {closed_all}; "
        f"(N+1)/((N+2)sqrt(2N)) <= c_(N/2) <= sqrt(N+1)/(N+2) and 3/(8 sqrt m) <= c_m <= 1/sqrt(2m): {bounds_all}")
    out(f"  odd N <= 59: c_((N-1)/2) equals the even value at N-1 (Statement 5, step <1>3): {all(odd_eq)}")

    out("\n[2] circle: average of real condensates = diag(b_(N,j)), constant only for N <= 1")
    nonconst = all(len(set(Fraction(comb(N, j), 2 ** N) for j in range(N + 1))) > 1 for N in range(2, 13))
    ok &= nonconst
    out(f"  N = 2..12: diagonal b_(N,j) = C(N,j)/2^N not constant: {nonconst};  N = 1: "
        f"{[str(Fraction(comb(1, j), 2)) for j in range(2)]}")
    out(f"\nALL CHECKS PASSED: {bool(ok)}")
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "check-exact.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
