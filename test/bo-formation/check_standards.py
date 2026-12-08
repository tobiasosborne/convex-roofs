"""Are the numbers that bo-formation quotes in its opening and closing remark right?

Questions:
 1. Bell condensate (rank one, so the condensate is the only feasible state): its yield per
    pair at N = 1, 2, 3, 8, 32, 128, 512, 2048, computed two ways (from Alice's maximally mixed
    halves by type, and from the logical occupations with the diagonal of M_N), and
    gap * N / log2 N at N = 2048.
 2. N = 3 at rho_s: is M_3 = (2/9) x (projector on n = 1, 2); does the symmetric real vector
    with weights a, b, b, a give b = (3/16)(1+s-sqrt((1-s)(1+3s))) and yield 4b/9 =
    (1+s-sqrt((1-s)(1+3s)))/12, equal to 0 at s = 0 and 1/6 at s = 1?  (Exact, sympy.)
 3. rho_{4/5}: the block bound (last-particle route) and the Husimi-route bound of the remark,
    each minimised over k, at N = 512, 2048, 8192, 32768; the first N at which the block bound
    and the rate (bof-rate) drop below E_F(rho_{4/5}).

Floating point for 1 and 3 (mpmath with 50 digits for 1); exact for 2.

From the repository root:
bin/light -- .venv/bin/python test/bo-formation/check_standards.py
"""

from math import comb, log2, sqrt

import mpmath as mp
import sympy as sp

mp.mp.dps = 50


# ---------------------------------------------------------------- 1. Bell condensate
def f(N, j):
    return comb(N, j) - (comb(N, j - 1) if j else 0)


def bell_yield_by_type(N):
    """Alice's N halves are maximally mixed: type (N-j,j) has weight f_j (N-2j+1) / 2^N."""
    total = mp.mpf(0)
    for j in range(N // 2 + 1):
        fj = f(N, j)
        if fj > 1:
            total += mp.mpf(fj * (N - 2 * j + 1)) / mp.mpf(2) ** N * mp.log(fj, 2)
    return total / N


def bell_yield_by_occupation(N):
    """Logical ray (1,1)/sqrt2: occupation n has weight C(N,n)/2^N; (M_N)_nn = P(min(n,N-n))/(N C(N,n))."""
    prefix, acc = [], mp.mpf(0)
    for j in range(N // 2 + 1):
        fj = f(N, j)
        acc += mp.mpf(fj) * mp.log(fj, 2) if fj > 1 else 0
        prefix.append(acc)
    diag_times_weight = sum(prefix[min(n, N - n)] for n in range(N + 1))
    return diag_times_weight / (N * mp.mpf(2) ** N)


def bell():
    print("1. Bell condensate: yield per pair (E_F = 1)")
    for N in (1, 2, 3, 8, 32, 128, 512, 2048):
        a, b = bell_yield_by_type(N), bell_yield_by_occupation(N)
        assert abs(a - b) < mp.mpf(10) ** -40
        line = f"   N={N:5d}: yield {float(a):.6f}, gap {float(1 - a):.6f}"
        if N > 1:
            line += f", gap*N/log2N {float((1 - a) * N / mp.log(N, 2)):.4f}"
        print(line)
    assert bell_yield_by_type(3) == mp.mpf(1) / 6


# ---------------------------------------------------------------- 2. N = 3 closed form
def three():
    s, b = sp.symbols("s b", nonnegative=True)
    N = 3
    diag = [sp.Rational(1, N * comb(N, n)) * sum(f(N, j) * sp.log(f(N, j), 2)
                                                  for j in range(min(n, N - n) + 1)) for n in range(N + 1)]
    assert [sp.nsimplify(d) for d in diag] == [0, sp.Rational(2, 9), sp.Rational(2, 9), 0]
    a = sp.Rational(1, 2) - b                       # normalisation 2a + 2b = 1
    hop = [sp.sqrt((n + 1) * (N - n)) for n in range(N)]
    amps = [sp.sqrt(a), sp.sqrt(b), sp.sqrt(b), sp.sqrt(a)]
    xmean = 2 * sum(hop[n] * amps[n] * amps[n + 1] for n in range(N)) / N
    assert sp.simplify(xmean - (sp.Rational(4, 3) * sp.sqrt(3) * sp.sqrt(a * b) + sp.Rational(4, 3) * b)) == 0
    b_minus = sp.Rational(3, 16) * (1 + s - sp.sqrt((1 - s) * (1 + 3 * s)))
    # b_minus solves 16 b^2 - 6(1+s) b + 9 s^2/4 = 0, the square of 2 sqrt3 sqrt(ab) = 3s/2 - 2b.
    assert sp.expand(16 * b_minus ** 2 - 6 * (1 + s) * b_minus + sp.Rational(9, 4) * s ** 2) == 0
    for sv in [sp.Rational(i, 20) for i in range(21)]:
        bv = b_minus.subs(s, sv)
        assert sp.Rational(3, 2) * sv - 2 * bv >= 0 and 0 <= bv <= sp.Rational(1, 2)
        assert abs(sp.N(xmean.subs(b, bv) - sv, 30)) < 1e-25
    y = sp.simplify(sp.Rational(4, 9) * b_minus)
    assert sp.simplify(y - (1 + s - sp.sqrt((1 - s) * (1 + 3 * s))) / 12) == 0
    assert y.subs(s, 0) == 0 and y.subs(s, 1) == sp.Rational(1, 6)
    print("2. N=3: M_3 = (2/9) proj{n=1,2}; yield (1+s-sqrt((1-s)(1+3s)))/12:",
          "s=0 ->", y.subs(s, 0), ", s=1 ->", y.subs(s, 1), ", s=4/5 ->", sp.N(y.subs(s, sp.Rational(4, 5)), 9))


# ---------------------------------------------------------------- 3. two routes at rho_{4/5}
S, R, DA = 0.8, 2, 2
LAM = (1 - S) / 2                                   # eigenvalues (1 +- s)/2
T = (1 - sqrt(1 - S * S)) / 2
EF = -T * log2(T) - (1 - T) * log2(1 - T)


def delta(k):
    """delta_k^S for a qubit Alice: (1/k) log2 sum_j dim U_(k-j,j), dim = k-2j+1."""
    rows = k // 2 + 1                                # arithmetic series, checked below
    return log2(rows * (k + 2 - rows)) / k


def last_particle(N):
    theta = (R - 1) / (N + R - 1)
    return min(delta(k) + (min(1, R * (k - 1) / (N - 1) + sqrt((k - 1) * theta)) + (N % k) / N) * log2(DA)
               for k in range(1, N))


def husimi(N):
    eta = (1 - R * LAM) / (1 + N * LAM)
    return min(delta(k) + (min(1, 2 * k * R / N) + eta + (N % k) / N) * log2(DA) for k in range(1, N))


def rate(N):
    u = (log2(N) / (N - 1)) ** (1 / 3)
    return (DA ** 2 - 1 + sqrt(R - 1) * log2(DA)) * u + (R + 1) * log2(DA) * u * u


def routes():
    assert all(rows * (k + 2 - rows) == sum(k - 2 * j + 1 for j in range(k // 2 + 1))
               for k in range(1, 300) for rows in [k // 2 + 1])
    print(f"3. rho_4/5 (E_F = {EF:.8f}, lambda_min = {LAM}): best bound over k")
    values = {}
    for N in (128, 512, 2048, 8192, 32768):
        values[N] = (last_particle(N), husimi(N))
        print(f"   N={N:6d}: last particle {values[N][0]:.4f}, Husimi route {values[N][1]:.4f}")
    assert round(values[512][0], 3) == 0.622 and round(values[512][1], 3) == 0.520
    block_first = next(N for N in range(2, 2000) if last_particle(N) < EF)
    rate_first = next(N for N in range(2, 10000) if rate(N) < EF)
    print(f"   block bound < E_F first at N={block_first}; rate (bof-rate) < E_F first at N={rate_first}")


if __name__ == "__main__":
    bell()
    three()
    routes()
