"""Node sh-series: second reading of the "Proposed addition" of reviews/sh-series.md (Claims A and B).

NOT part of the node: the claims are the reviewer's, and are not accepted. This script only tests them.
With n = L+1, H_m = sum_{i<=m} 1/i and, for counts alpha with sum n,
    g(alpha) = H_{n-1} - sum_{alpha_a>0} (alpha_a/n) H_{alpha_a-1}:
 Claim A. ln2 S_L(sigma) = E g(alpha), alpha the counts of n independent draws from the spectrum, and
          H(alpha/n) <= g(alpha) <= H(alpha/n) + (k-1)/n (nats; k = number of nonzero counts).
 Claim B. For lambda = (n-q,q), 1 <= q <= n/2,
          ln2 v_lambda = g(q) + q (H_{n-q} - H_{q-1} + [q=1]) / (n(n+1-2q)),
          so v_lambda >= 0, Delta_L(2) <= 1 + 5/(2(L+1)ln2) for L >= 2, and Delta_1(2) = 2/ln2.
Independent of the review's scripts, and of check_sh-series.py (nothing imported). The v_lambda here come
from explicit permutations of the copies: the trace of a cycle on the words with q ones, minus that with
q-1 ones, divided by the same difference for the identity.
Exact command (from the repository root):
    bin/light -- .venv/bin/python -B test/sh-series/check_addition.py
Output: runs/sh-series/check_addition.txt (exact rationals, and 50-digit arithmetic for the logarithms;
seed 20261222 for the rational spectra).
"""
import itertools
import os
import random
import subprocess
from fractions import Fraction as Fr
from math import comb, factorial

import mpmath as mp

mp.mp.dps = 50
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "runs", "sh-series", "check_addition.txt")
lines = []


def out(s):
    print(s)
    lines.append(s)


H = [Fr(0)]
for i in range(1, 200):
    H.append(H[-1] + Fr(1, i))


def g(al):
    n = sum(al)
    return H[n - 1] - sum(Fr(a, n) * H[a - 1] for a in al if a)


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for r in compositions(n - a, k - 1):
            yield (a,) + r


def partitions(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield ()
    for p in range(min(n, top), 0, -1):
        for r in partitions(n - p, p):
            yield (p,) + r


def claim_a():
    # A0: the summation identity sum_{j>=1} C(n-m,j)/(j C(n-1,j)) = H_{n-1} - H_{m-1}
    for n in range(2, 61):
        for m in range(1, n + 1):
            assert sum(Fr(comb(n - m, j), j * comb(n - 1, j)) for j in range(1, n)) == H[n - 1] - H[m - 1]
    out("A, the summation identity: exact, 2<=n<=60, 1<=m<=n")
    # A1: given the counts, the mean over orderings of sum_j (1/j)[draw 0 differs from draws 1..j]
    cnt = 0
    for n in range(2, 8):
        for al in partitions(n):
            letters = [a for a, m in enumerate(al) for _ in range(m)]
            words = set(itertools.permutations(letters))
            tot = Fr(0)
            for w in words:
                for j in range(1, n):
                    if w[j] == w[0]:
                        break
                    tot += Fr(1, j)
            assert tot / len(words) == g(al)
            cnt += 1
    out(f"A, g(alpha) = mean over all orderings: exact, all {cnt} partitions of n=2..7")
    # A2: the mean over alpha is ln2 S_L, at rational spectra
    rng = random.Random(20261222)
    cnt = 0
    for k in (1, 2, 3, 4):
        for L in range(1, 9 if k < 4 else 7):
            for _ in range(3):
                w = [rng.randint(0, 9) for _ in range(k - 1)] + [rng.randint(1, 9)]
                x = [Fr(a, sum(w)) for a in w]
                lhs = sum(xi * (1 - xi) ** j / j for xi in x for j in range(1, L + 1))
                rhs = Fr(0)
                for al in compositions(L + 1, k):
                    t = Fr(factorial(L + 1))
                    for a, xi in zip(al, x):
                        t *= xi ** a / factorial(a)
                    rhs += t * g(al)
                assert lhs == rhs
                cnt += 1
    out(f"A, ln2 S_L = E g(alpha): exact, {cnt} rational spectra with up to 4 eigenvalues, L<=8 (4 eigenvalues: L<=6)")
    # A3: the two inequalities
    lo = hi = None
    cnt = 0
    for n in range(2, 31):
        for al in partitions(n):
            sh = -sum(mp.mpf(a) / n * mp.log(mp.mpf(a) / n) for a in al)
            gg = g(al)
            d = mp.mpf(gg.numerator) / gg.denominator - sh
            u = mp.mpf(len(al) - 1) / n - d
            if len(al) > 1:
                lo = d if lo is None else min(lo, d)
                hi = u if hi is None else min(hi, u)
            else:
                assert gg == 0
            assert d > -mp.mpf(10) ** -40 and u > -mp.mpf(10) ** -40
            cnt += 1
    out(f"A, H <= g <= H+(k-1)/n: all {cnt} partitions of n=2..30; for k>=2 the smallest margins are "
        f"{mp.nstr(lo, 4)} below and {mp.nstr(hi, 4)} above")


def trace_words(n, q, l):
    """Trace of an l-cycle on the words of length n with q ones (words constant on the cycle), by counting."""
    if q < 0:
        return 0
    return sum(comb(n - l, q - c) for c in (0, l) if 0 <= q - c <= n - l) if l > 1 else comb(n, q)


def brute_trace(n, q, l):
    perm = [(i + 1) % l if i < l else i for i in range(n)]
    return sum(all(w[perm[i]] == w[i] for i in range(n)) for w in itertools.product((0, 1), repeat=n) if sum(w) == q)


def v_ln2(n, q):
    f = comb(n, q) - (comb(n, q - 1) if q else 0)
    ch = [None] + [Fr(trace_words(n, q, l) - trace_words(n, q - 1, l), f) for l in range(1, n + 1)]
    return sum(Fr(1, j) * sum((-1) ** i * comb(j, i) * ch[i + 1] for i in range(j + 1)) for j in range(1, n))


def claim_b():
    for n in range(2, 9):
        for q in range(n // 2 + 1):
            for l in range(1, n + 1):
                assert trace_words(n, q, l) == brute_trace(n, q, l)
    ln2 = mp.log(2)
    slack = None
    for n in range(2, 61):
        vals = [v_ln2(n, 0)]
        assert vals[0] == 0
        for q in range(1, n // 2 + 1):
            v = v_ln2(n, q)
            step = (H[n - q] - H[q - 1] + (q == 1)) / n
            assert step == g((n - q, q)) - (g((n - q + 1, q - 1)) if q > 1 else 0) and step > 0
            assert v == g((n - q, q)) + step * Fr(q, n + 1 - 2 * q) and v > 0
            vals.append(v)
        top = max(vals)
        if n == 2:
            assert top == 2
        else:
            s = ln2 + mp.mpf(5) / (2 * n) - mp.mpf(top.numerator) / top.denominator
            assert s > 0
            slack = s if slack is None else min(slack, s)
    out("B, closed form for lambda=(n-q,q), v>0 for q>=1, v=0 at q=0, spread <= 1+5/(2n ln2) for n>=3, "
        f"2/ln2 at n=2: exact for n=L+1<=60; smallest slack in the bound {mp.nstr(slack / ln2, 4)} bits")


def main():
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                         cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
    out("# second reading of the proposed addition in reviews/sh-series.md; the claims are not accepted")
    out(f"# bin/light -- .venv/bin/python -B test/sh-series/check_addition.py; git {rev}")
    claim_a()
    claim_b()
    out("ALL CHECKS PASSED")
    with open(OUT, "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
