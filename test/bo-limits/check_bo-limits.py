"""Check of node bo-limits on two qubits: the fixed-N cap and the pure crossover.

Question. For a pure two-qubit orbital psi with Schmidt weights (1-t, t), the n-use block
psi^{(x)n} has a single bosonic state at each N (its condensate), and its Schur level is
    L_N^S(P^{(x)n}) = (1/N) sum_lambda p_lambda log2 f^lambda,
    p_lambda = Tr(Pi_lambda sigma_n^{(x)N}) = f^lambda s_lambda(x),
where x lists the q = 2^n eigenvalues t^j (1-t)^(n-j) of Alice's state sigma_n and s_lambda is
the Schur polynomial. Do the exact numbers obey the statements of the node?
  St. 1(a): (f^lambda)^2 <= N!  (all diagrams, N <= 30).
  St. 1(b): N delta_N^S <= (N-1)/2 + (1/2) log2 binom(N+q^2-1, N) <= ... .
  St. 3   : min(nS, log2(N!)/(2N)) >= L_N^S(P^n) >= min(nS, log2(N)/2) - c0  (Bell, v_P = 0),
            and the general lower bound of eq. (bol-pure) for t = 1/5.
  St. 2   : at fixed N, L_N^S(P^n)/n <= log2(N!)/(2Nn) -> 0 (Bell, N = 8, 16; n = 1..8).
  St. 3   : how slowly the general pure lower bound becomes useful: for t = 1/5 at the crossover
            log2 N = 2 n S_P, the best value of the left side of (bol-pure) over epsilon at
            n = 10, 100, 1000, and the first n at which it is positive (wave 5, attack S1); and
            weights (0.501, 0.499) at n = 2, N = 16, where it is already positive (review round 1).
            The best epsilon is in closed form, eps = [v_P (S_P + 3 log2(e)/(2n)) / n]^(1/3).
  St. 4   : the error bound (bol-diag) for the two-qubit model rho_s along N = 1 + n^2 8^n,
            at n = 1, 5, 9, 10 (wave 5: the label n = 10 of wave 3 was the value at n = 9).
The sector weights are computed exactly (rational arithmetic) in two independent ways:
Jacobi-Trudi determinants of complete symmetric functions, and the Frobenius formula with
Murnaghan-Nakayama characters and power sums (the character chi^lambda(pi) is the trace of the
matrix by which the permutation pi acts on [lambda]); for the Bell block also by the hook-content
formula p_lambda = f^lambda dim U_lambda / q^N. Logarithms are then taken in floating point
(tolerance 1e-12 for every inequality). Deterministic: no random numbers.

Command (from the repository root):
    bin/light -- .venv/bin/python test/bo-limits/check_bo-limits.py
Output: runs/bo-limits/check_bo-limits.json (all numbers) and runs/bo-limits/check_bo-limits.txt.
"""

import json
import os
import subprocess
from fractions import Fraction
from functools import lru_cache
from math import comb, e, factorial, log2, prod

TOL = 1e-12
C0 = 1 + 0.5 * log2(e)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "runs", "bo-limits")


# ---------------------------------------------------------------- diagrams
def partitions(n, max_rows=None, max_part=None):
    """Young diagrams with n boxes, at most max_rows rows, as tuples of row lengths."""
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    if max_rows == 0:
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, None if max_rows is None else max_rows - 1, first):
            yield (first,) + rest


def hooks_contents(lam):
    conj = [sum(1 for row in lam if row > j) for j in range(lam[0])] if lam else []
    hooks, contents = [], []
    for i, row in enumerate(lam):
        for j in range(row):
            hooks.append(row - j + conj[j] - i - 1)
            contents.append(j - i)
    return hooks, contents


@lru_cache(maxsize=None)
def f_dim(lam):
    """f^lambda by the hook length formula."""
    n = sum(lam)
    hooks, _ = hooks_contents(lam)
    val, rem = divmod(factorial(n), prod(hooks))
    assert rem == 0
    return val


def u_dim(lam, q):
    """dim U_lambda for an Alice space of dimension q (hook-content formula)."""
    if len(lam) > q:
        return 0
    hooks, contents = hooks_contents(lam)
    val, rem = divmod(prod(q + c for c in contents), prod(hooks))
    assert rem == 0
    return val


# ------------------------------------------------- Schur polynomials, route 1
def complete_h(xs, kmax):
    """h_0..h_kmax of the variables xs (exact)."""
    h = [Fraction(1)] + [Fraction(0)] * kmax
    for x in xs:
        for k in range(1, kmax + 1):
            h[k] += x * h[k - 1]
    return h


def det(mat):
    m = [row[:] for row in mat]
    n = len(m)
    sign, d = 1, Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            sign = -sign
        d *= m[c][c]
        for r in range(c + 1, n):
            if m[r][c] != 0:
                fac = m[r][c] / m[c][c]
                for k in range(c, n):
                    m[r][k] -= fac * m[c][k]
    return sign * d


def schur_jt(lam, h):
    l = len(lam)
    if l == 0:
        return Fraction(1)
    def hk(k):
        return h[k] if 0 <= k < len(h) else Fraction(0)
    return det([[hk(lam[i] - i + j) for j in range(l)] for i in range(l)])


# ------------------------------------------------- Schur polynomials, route 2
def mn_character(lam, mu):
    """chi^lambda at cycle type mu (Murnaghan-Nakayama with beta-sets)."""
    @lru_cache(maxsize=None)
    def chi(beta, parts):
        if not parts:
            return 1
        k, rest = parts[0], parts[1:]
        bset = set(beta)
        total = 0
        for b in beta:
            if b - k >= 0 and (b - k) not in bset:
                height = sum(1 for c in beta if b - k < c < b)
                new = tuple(sorted((bset - {b}) | {b - k}, reverse=True))
                total += (-1) ** height * chi(new, rest)
        return total
    l = len(lam)
    beta = tuple(lam[i] + (l - 1 - i) for i in range(l))
    return chi(beta, tuple(mu))


def z_mu(mu):
    out = 1
    for part in set(mu):
        m = mu.count(part)
        out *= part ** m * factorial(m)
    return out


def schur_frobenius(lam, xs):
    n = sum(lam)
    power = {k: sum(x ** k for x in xs) for k in range(1, n + 1)}
    return sum(Fraction(mn_character(lam, mu)) * prod(power[k] for k in mu) / z_mu(mu)
               for mu in partitions(n))


# ----------------------------------------------------------------- the block
def block_eigenvalues(t, n):
    t = Fraction(t)
    return [t ** j * (1 - t) ** (n - j) for j in range(n + 1) for _ in range(comb(n, j))]


def type_law_jt(t, n, N):
    xs = block_eigenvalues(t, n)
    h = complete_h(xs, N + len(xs) + 1)
    return {lam: f_dim(lam) * schur_jt(lam, h) for lam in partitions(N, len(xs))}


def type_law_bell(n, N):
    q = 2 ** n
    qn = q ** N
    return {lam: Fraction(f_dim(lam) * u_dim(lam, q), qn) for lam in partitions(N, q)}


def level(law, N):
    return sum(float(p) * log2(f_dim(lam)) for lam, p in law.items() if p) / N


def h2(t):
    return -t * log2(t) - (1 - t) * log2(1 - t)


def best_eps(S, v, n):
    """The epsilon that maximises the left side of eq. (bol-pure) when v_P > 0:
    2 eps + A / eps^2 with A = v (S + 3 log2(e) / (2n)) / n is least at eps = A^(1/3), value 3 A^(1/3)."""
    return (v * (S + 1.5 * log2(e) / n) / n) ** (1 / 3)


def lower_pure_log(S, v, n, log2N):
    """Left side of eq. (bol-pure) at the best epsilon (closed form; v = 0 needs no epsilon)."""
    base = min(S, log2N / (2 * n)) - C0 / n
    if v == 0:
        return base
    return base - 3 * best_eps(S, v, n)


def lower_pure(S, v, n, N):
    return lower_pure_log(S, v, n, log2(N))


def main():
    os.makedirs(OUT, exist_ok=True)
    res = {"command": "bin/light -- .venv/bin/python test/bo-limits/check_bo-limits.py",
           "tolerance": TOL, "c0": C0}
    try:
        res["git"] = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                                    capture_output=True, text=True).stdout.strip()
    except OSError:
        res["git"] = "unknown"
    lines = []
    failures = []

    def check(ok, msg):
        if not ok:
            failures.append(msg)

    # St. 1(a): (f^lambda)^2 <= N!, and sum (f^lambda)^2 = N! (sanity of the hook formula)
    cap = []
    for N in range(1, 31):
        fs = [f_dim(lam) for lam in partitions(N)]
        check(sum(f * f for f in fs) == factorial(N), f"sum f^2 != N! at N={N}")
        check(max(fs) ** 2 <= factorial(N), f"f^2 > N! at N={N}")
        cap.append({"N": N, "max_log2_f": log2(max(fs)), "half_log2_Nfact": 0.5 * log2(factorial(N)),
                    "ratio": log2(max(fs)) / (0.5 * log2(factorial(N))) if N > 1 else None})
    res["cap_f"] = cap
    lines.append("St.1(a) (f^lambda)^2 <= N! for all diagrams, N=1..30 (exact integers): "
                 + ("ok" if not failures else "FAILED"))
    lines.append("  max log2 f / (1/2 log2 N!) at N=10,20,30: "
                 + ", ".join(f"{cap[N-1]['ratio']:.6f}" for N in (10, 20, 30)))

    # St. 1(b): counting and the bound on N delta_N^S
    count = []
    for q in (2, 3, 4, 8):
        for N in range(1, 13):
            us = [(lam, u_dim(lam, q)) for lam in partitions(N, q)]
            check(sum(u * u for _, u in us) == comb(N + q * q - 1, N), f"sum u^2 at q={q},N={N}")
            check(sum(u * f_dim(lam) for lam, u in us) == q ** N, f"sum u f at q={q},N={N}")
            lhs = log2(sum(u for _, u in us))
            mid = (N - 1) / 2 + 0.5 * log2(comb(N + q * q - 1, N))
            rhs = (N - 1) / 2 + N / 2 * log2(e * (1 + q * q / N))
            check(lhs <= mid + TOL and mid <= rhs + TOL, f"(bol-delta) at q={q},N={N}")
            count.append({"q": q, "N": N, "N_delta": lhs, "middle": mid, "right": rhs})
    res["delta_bound"] = count
    lines.append("St.1(b) sum dimU^2 = binom(N+q^2-1,N), sum dimU f = q^N (exact) and (bol-delta), "
                 "q=2,3,4,8, N=1..12: " + ("ok" if not failures else "FAILED"))

    # Two exact routes to the sector weights agree
    agree = 0
    for t in (Fraction(1, 5), Fraction(1, 2)):
        for n in (1, 2):
            xs = block_eigenvalues(t, n)
            for N in range(1, 8):
                jt = type_law_jt(t, n, N)
                for lam, p in jt.items():
                    fr = f_dim(lam) * schur_frobenius(lam, xs)
                    check(fr == p, f"JT != Frobenius at t={t},n={n},N={N},lam={lam}")
                    agree += 1
                check(sum(jt.values()) == 1, f"weights do not sum to one at t={t},n={n},N={N}")
    for n in (1, 2, 3):
        for N in range(1, 13):
            jt = type_law_jt(Fraction(1, 2), n, N)
            bell = type_law_bell(n, N)
            check(jt == bell, f"JT != hook-content (Bell) at n={n},N={N}")
            agree += len(bell)
    res["exact_agreements"] = agree
    lines.append(f"Sector weights: {agree} exact agreements (Jacobi-Trudi = Frobenius/Murnaghan-Nakayama; "
                 "Jacobi-Trudi = hook-content for Bell), weights sum to 1 exactly: "
                 + ("ok" if not failures else "FAILED"))

    # St. 3, Bell block (v_P = 0, S_P = 1)
    bell_rows = []
    for n in (1, 2, 3, 4):
        for N in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40):
            L = level(type_law_bell(n, N), N)
            up = min(n, log2(factorial(N)) / (2 * N))
            low = min(n, 0.5 * log2(N)) - C0
            check(low <= L + TOL and L <= up + TOL, f"Bell bounds at n={n},N={N}")
            bell_rows.append({"n": n, "N": N, "L_over_n": L / n, "upper_over_n": up / n,
                              "lower_over_n": low / n, "min_S_logN_over_2n": min(1, log2(N) / (2 * n))})
    res["bell"] = bell_rows
    lines.append("St.3 Bell block, n=1..4, N up to 40: min(n,1/2 log2 N)-c0 <= L_N^S <= "
                 "min(n, log2(N!)/(2N)): " + ("ok" if not failures else "FAILED"))
    for n in (1, 2, 3, 4):
        row = [r for r in bell_rows if r["n"] == n]
        lines.append(f"  n={n}: L/n at N=" + ", ".join(f"{r['N']}:{r['L_over_n']:.6f}" for r in row)
                     + f"; lower bound/n at N=40: {row[-1]['lower_over_n']:.6f}")

    # St. 3, generic pure block t = 1/5
    t = Fraction(1, 5)
    S = h2(0.2)
    v = 0.8 * log2(0.8) ** 2 + 0.2 * log2(0.2) ** 2 - S * S
    gen_rows = []
    for n in (1, 2, 3):
        for N in range(1, 17):
            law = type_law_jt(t, n, N)
            L = level(law, N)
            deficit = N * n * S - N * L
            q = 2 ** n
            Nd = log2(sum(u_dim(lam, q) for lam in partitions(N, q)))
            up = min(n * S, log2(factorial(N)) / (2 * N))
            low = n * lower_pure(S, v, n, N)
            check(-TOL <= deficit <= Nd + TOL, f"deficit outside [0, N delta] at n={n},N={N}")
            check(L <= up + TOL and low <= L + TOL, f"pure bounds at n={n},N={N}")
            gen_rows.append({"n": n, "N": N, "L_over_n": L / n, "upper_over_n": up / n,
                             "lower_over_n": low / n, "min_S_logN_over_2n": min(S, log2(N) / (2 * n))})
    res["pure_t_1_5"] = {"S_P": S, "v_P": v, "rows": gen_rows}
    lines.append(f"St.3 pure t=1/5 (S_P={S:.8f}, v_P={v:.8f}), n=1..3, N=1..16: "
                 "0 <= nN S_P - N L <= N delta_N^S, upper bound, lower bound (bol-pure): "
                 + ("ok" if not failures else "FAILED"))
    for n in (1, 2, 3):
        row = [r for r in gen_rows if r["n"] == n and r["N"] in (2, 4, 8, 16)]
        lines.append(f"  n={n}: L/n at N=" + ", ".join(f"{r['N']}:{r['L_over_n']:.6f}" for r in row)
                     + f"; best lower bound at N=16: {row[-1]['lower_over_n']:.4f}")

    # St. 2: fixed N, growing n (Bell)
    fixed = []
    for N in (8, 16):
        for n in range(1, 9):
            L = level(type_law_bell(n, N), N)
            capv = log2(factorial(N)) / (2 * N)
            check(L <= capv + TOL, f"fixed-N cap at N={N},n={n}")
            fixed.append({"N": N, "n": n, "L": L, "L_over_n": L / n, "cap_over_n": capv / n})
    res["fixed_N"] = fixed
    lines.append("St.2 fixed N, Bell block: L_N^S <= log2(N!)/(2N) for n=1..8 at N=8,16: "
                 + ("ok" if not failures else "FAILED"))
    for N in (8, 16):
        row = [r for r in fixed if r["N"] == N]
        # q -> infinity: the type law tends to the Plancherel law (f^lambda)^2/N!
        plancherel = sum(f_dim(lam) ** 2 / factorial(N) * log2(f_dim(lam)) for lam in partitions(N)) / N
        check(all(r["L"] <= plancherel + TOL for r in row), f"L above its n->infinity limit at N={N}")
        res[f"plancherel_limit_N{N}"] = plancherel
        lines.append(f"  N={N}: cap {row[0]['cap_over_n']:.6f}; L at n=1..8: "
                     + ", ".join(f"{r['L']:.6f}" for r in row)
                     + f"; n->inf limit (Plancherel mean of log2 f / N) {plancherel:.6f}")

    # St. 3, how slowly the general pure lower bound becomes useful (t = 1/5, at the crossover)
    slow = {n: lower_pure_log(S, v, n, 2 * n * S) for n in (10, 100, 1000)}
    first_pos = next(n for n in range(1, 10000) if lower_pure_log(S, v, n, 2 * n * S) > 0)
    res["pure_t_1_5_slow"] = {"best_lower_bound_at_crossover": {str(k): x for k, x in slow.items()},
                              "first_positive_n": first_pos,
                              "log2_N_at_first_positive": 2 * first_pos * S}
    lines.append("St.3 pure t=1/5 at the crossover log2 N = 2 n S_P, best lower bound of (bol-pure) "
                 "over epsilon (closed form, best_eps): " + ", ".join(f"n={k}: {x:.4f}" for k, x in slow.items())
                 + f"; first positive at n={first_pos}, log2 N = {2 * first_pos * S:.2f}")

    # St. 3, a nonuniform pure block where the bound is already positive at small size (review round 1,
    # minor "Finite usefulness"): weights (0.501, 0.499), n = 2, N = 16, best epsilon in closed form.
    sw = Fraction(499, 1000)
    Sw = h2(0.499)
    vw = 0.501 * log2(0.501) ** 2 + 0.499 * log2(0.499) ** 2 - Sw * Sw
    lw = lower_pure(Sw, vw, 2, 16)
    Lw = level(type_law_jt(sw, 2, 16), 16) / 2
    check(lw <= Lw + TOL, "near-uniform example: lower bound above the level")
    res["pure_near_uniform"] = {"weights": [0.501, 0.499], "n": 2, "N": 16, "S_P": Sw, "v_P": vw,
                                "best_eps": best_eps(Sw, vw, 2), "lower_bound_per_use": lw,
                                "level_per_use": Lw}
    lines.append(f"St.3 pure weights (0.501, 0.499), n=2, N=16: S_P={Sw:.8f}, v_P={vw:.3e}, best eps="
                 f"{best_eps(Sw, vw, 2):.5f}, lower bound per use {lw:.5f} <= level per use {Lw:.5f}: "
                 + ("ok" if lw <= Lw + TOL else "FAILED"))

    # St. 4: the explicit diagonal for the two-qubit model rho_s (r = 2, r_A = r_B = 2)
    r, rA = 2, 2
    diag = []
    for n in range(1, 11):
        N1 = n * n * (r * rA * rA) ** n            # N - 1
        bound = log2(2 * e * (1 + 2 * n * n * (r * rA * rA) ** n / N1)) / (2 * n) \
            + (1 / n + 2 / n ** 2) * log2(rA)
        diag.append({"n": n, "log2_N_over_n": log2(N1 + 1) / n, "error_bound": bound})
    res["diagonal_rho_s"] = {"threshold_bits_per_use": log2(r) + 2 * log2(rA),
                             "necessary_2EC_at_s_4_5": 2 * h2(0.2), "rows": diag}
    first_useful = next(d["n"] for d in diag if d["error_bound"] < log2(rA))
    res["diagonal_rho_s"]["first_n_below_trivial_bound_log2_rA"] = first_useful
    lines.append(f"St.4 rho_s: sufficient threshold log2 r + 2 log2 min(r_A,r_B) = {log2(r) + 2 * log2(rA):.1f}; "
                 f"necessary 2 E_C(rho_s) at s=4/5 = {2 * h2(0.2):.8f}; error bound (bol-diag) at "
                 f"N=1+n^2 8^n: " + ", ".join(f"n={d['n']}: {d['error_bound']:.6f}"
                                              for d in diag if d["n"] in (1, 5, 9, 10))
                 + f"; first n with bound below log2 r_A = 1: {first_useful}")

    res["failures"] = failures
    lines.append("ALL CHECKS PASSED" if not failures else f"FAILURES: {failures}")
    with open(os.path.join(OUT, "check_bo-limits.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    with open(os.path.join(OUT, "check_bo-limits.txt"), "w") as fh:
        fh.write(f"# {res['command']}\n# git {res['git']}, deterministic, tolerance {TOL}\n")
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
