"""Question: do the three computations of nodes/bk-onepure.md hold in floating point?
  (a) the gradient of F(Z) = |Z|^2 E(Z/|Z|) and its rule for products, low Schmidt rank included;
  (b) the pure state of mN+R pairs built from a preparation: density, number of pairs, support, entanglement;
  (c) on span{|00>,|11>}: E(chi) >= sum_k F(s_k) >= n F(s) for pure states of 2 to 5 pairs.
Command (from the repository root): bin/light -- .venv/bin/python -B src/bk-onepure/onepure.py
Output: runs/bk-onepure/checks.json. Everything here is numerical (double precision), nothing is certified.
Vectors of n pairs have axes A1 B1 A2 B2 ... ; a coefficient matrix has Alice's index first.
"""
import json
import subprocess
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TOL = 1e-9        # tolerance for traces, norms and positivity
ZERO = 1e-13      # eigenvalues below this (relative to the trace) count as zero; between ZERO and TOL a rank is refused


def entropy(p):
    p = np.asarray(p, float)
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def cost(Z):
    """F(Z) = |Z|^2 E(Z/|Z|), with F(0) = 0."""
    w = np.linalg.svd(Z, compute_uv=False) ** 2
    t = w.sum()
    return 0.0 if t == 0 else t * entropy(w / t)


def gradient(Z):
    """grad F(Z) = -2 log2(Z Z^dagger/|Z|^2) Z for the inner product Re tr X^dagger Y; zero at Z = 0."""
    u, s, vh = np.linalg.svd(Z, full_matrices=False)
    t = (s ** 2).sum()
    if t == 0:
        return np.zeros_like(Z)
    x = s ** 2 / t
    g = np.where(x > 0, -2 * s * np.log2(np.where(x > 0, x, 1)), 0)
    return (u * g) @ vh


def coefficient_matrix(chi, a, b, n):
    """Alice's n halves against Bob's n halves."""
    T = np.asarray(chi).reshape((a, b) * n)
    return T.transpose(list(range(0, 2 * n, 2)) + list(range(1, 2 * n, 2))).reshape(a ** n, b ** n)


def density(chi, D, n):
    """Average of the n one-pair reduced states of a vector of n pairs, D = dim of one pair."""
    T = np.asarray(chi).reshape((D,) * n)
    out = np.zeros((D, D), complex)
    for k in range(n):
        M = np.moveaxis(T, k, 0).reshape(D, -1)
        out += M @ M.conj().T
    return out / n


def unit_projectors(G, s):
    """Unit vectors g_1..g_s (columns) in the range of G with sum of projectors G.
    Needs G >= 0, trace G = s an integer and rank G <= s."""
    G = np.asarray(G, complex)
    if not (isinstance(s, (int, np.integer)) and s >= 1):
        raise ValueError("the number of projectors must be a positive integer")
    if abs(G - G.conj().T).max() > TOL * s:
        raise ValueError("matrix not Hermitian")
    if abs(np.trace(G).real - s) > TOL * s:
        raise ValueError("trace differs from the number of projectors")
    mu, e = np.linalg.eigh((G + G.conj().T) / 2)
    if mu[0] < -TOL * s:
        raise ValueError("matrix not positive")
    keep = mu > ZERO * s
    if keep.sum() > s:
        raise ValueError("rank exceeds the number of projectors")
    mu, e = mu[keep], e[:, keep]
    phase = np.exp(2j * np.pi * np.outer(np.arange(len(mu)), np.arange(s)) / s) / np.sqrt(s)
    return (e * np.sqrt(mu)) @ phase


def one_pure_state(p, chis, a, b, m, N, R=None):
    """The product state of Statement 2. chis: unit vectors of m pairs, weights p > 0.
    Returns the counts of the blocks, the extra one-pair vectors (columns) and the bookkeeping.
    The weights are divided by their sum and the counts floor(p_i N) are taken in exact rational arithmetic.
    Refused: a density with an eigenvalue between ZERO and TOL, whose rank double precision does not settle."""
    p = np.asarray(p, float)
    D = a * b
    if p.ndim != 1 or len(p) != len(chis) or not np.isfinite(p).all():
        raise ValueError("needs one finite weight for each member")
    if not all(isinstance(k, (int, np.integer)) for k in (m, N)) or not (R is None or isinstance(R, (int, np.integer))):
        raise ValueError("m, N and R must be integers")
    if (p <= 0).any() or abs(p.sum() - 1) > TOL:
        raise ValueError("weights must be positive with sum one")
    if any(abs(np.vdot(x, x).real - 1) > TOL for x in chis):
        raise ValueError("members must be unit vectors")
    if N < 1 or m < 1:
        raise ValueError("N and m must be at least one")
    rhos = [density(x, D, m) for x in chis]
    rho = sum(q * x for q, x in zip(p, rhos))
    lam = np.linalg.eigvalsh(rho)
    if ((lam > ZERO) & (lam < TOL)).any():
        raise ValueError("rank of the density not resolved")
    r = int((lam > TOL).sum())
    R = r if R is None else R
    if R < r:
        raise ValueError("R must be at least the rank of the density")
    exact = [Fraction(float(q)) for q in p]
    exact = [q * int(N) / sum(exact) for q in exact]
    counts = np.array([q.numerator // q.denominator for q in exact])
    t = m * (N - int(counts.sum()))
    rem = m * sum(float(q - int(c)) * x for q, c, x in zip(exact, counts, rhos))
    extra = unit_projectors(rem + R * rho, t + R)
    cost_mean = sum(q * cost(coefficient_matrix(x, a, b, m)) for q, x in zip(p, chis))
    E = sum(c * cost(coefficient_matrix(x, a, b, m)) for c, x in zip(counts, chis))
    E += sum(cost(g.reshape(a, b)) for g in extra.T)
    total = m * sum(c * x for c, x in zip(counts, rhos)) + extra @ extra.conj().T
    pairs = m * int(counts.sum()) + extra.shape[1]
    return dict(counts=counts, extra=extra, t=t, r=r, R=R, pairs=pairs, rho=rho, density=total / pairs,
                E=float(E), bound=float(N * cost_mean + (t + R) * np.log2(min(a, b))), mean_cost=float(cost_mean))


def house_F(s):
    x = (1 + np.sqrt(max(0.0, 1 - min(1.0, s) ** 2))) / 2
    return entropy([x, 1 - x])


def house_terms(amp):
    """amp: amplitudes on the 2^n words of span{|00>,|11>}^n. Returns E, sum F(s_k), n F(s), s."""
    amp = np.asarray(amp)
    n = int(round(np.log2(amp.size)))
    if amp.size != 2 ** n or n < 1:
        raise ValueError("needs 2^n amplitudes")
    if abs(np.vdot(amp, amp).real - 1) > TOL:
        raise ValueError("needs a unit vector")
    T = amp.reshape((2,) * n)
    off = [np.vdot(np.moveaxis(T, k, 0)[1], np.moveaxis(T, k, 0)[0]) for k in range(n)]
    s = 2 * abs(np.mean(off))
    E = entropy(abs(amp) ** 2)
    return E, sum(house_F(2 * abs(c)) for c in off), n * house_F(s), float(s)


def rand_c(rng, *shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def rand_matrix(rng, a, b, k):
    """A random a x b matrix of rank k and norm one."""
    M = rand_c(rng, a, k) @ rand_c(rng, k, b)
    return M / np.linalg.norm(M)


def check_gradient(rng, trials=2000):
    rule = slope = 0.0
    deficient = 0
    for _ in range(trials):
        a, b, c, e = rng.integers(2, 5, size=4)
        k, l = rng.integers(1, min(a, b) + 1), rng.integers(1, min(c, e) + 1)
        deficient += int(k < min(a, b) or l < min(c, e))
        X = rand_matrix(rng, a, b, k) * rng.uniform(.3, 3)
        Y = rand_matrix(rng, c, e, l) * rng.uniform(.3, 3)
        G = gradient(np.kron(X, Y))
        rule = max(rule, abs(G - np.kron(gradient(X), Y) - np.kron(X, gradient(Y))).max())
        V = rand_matrix(rng, a, b, min(a, b))
        h = 1e-5
        # central difference across a point of low Schmidt rank; the error there is of order h log(1/h)
        slope = max(slope, abs((cost(X + h * V) - cost(X - h * V)) / (2 * h) - np.vdot(gradient(X), V).real))
    return dict(trials=trials, rank_deficient=deficient, product_rule_error=float(rule),
                finite_difference_error=float(slope), step=1e-5)


def random_preparation(rng):
    """Random members in V^{⊗m} for a random V of dimension r in C^a⊗C^b; half of them prepare rho^{⊗m}."""
    a, b = rng.integers(2, 4, size=2)
    m = int(rng.integers(1, 3))
    r = int(rng.integers(1, 4))
    V = np.linalg.qr(rand_c(rng, a * b, r))[0]
    W = V if m == 1 else np.kron(V, V)
    if rng.random() < .5:
        lam = rng.dirichlet(np.ones(r))
        K = r ** m + int(rng.integers(0, 4))
        iso = np.linalg.qr(rand_c(rng, K, r ** m))[0]
        X = W * np.sqrt(lam if m == 1 else np.kron(lam, lam)) @ iso.T
        p = (abs(X) ** 2).sum(0)
        copies = True
    else:
        K = int(rng.integers(1, 7))
        X = W @ rand_c(rng, r ** m, K)
        p = rng.dirichlet(np.ones(K))
        copies = False
    return int(a), int(b), m, p / p.sum(), [x / np.linalg.norm(x) for x in X.T], V, copies


def check_construction(rng, trials=600):
    out = dict(trials=trials, of_copies=0, density_error=0.0, unit_error=0.0, outside_V=0.0, wrong_count=0,
               t_above_bound=0, least_slack=np.inf, largest_t=0, largest_pairs=0)
    for _ in range(trials):
        a, b, m, p, chis, V, copies = random_preparation(rng)
        N = int(rng.integers(1, 200))
        probe = int((np.linalg.eigvalsh(sum(q * density(x, a * b, m) for q, x in zip(p, chis))) > TOL).sum())
        z = one_pure_state(p, chis, a, b, m, N, R=probe + int(rng.integers(0, m)))
        out["of_copies"] += int(copies)
        out["density_error"] = max(out["density_error"], float(abs(z["density"] - z["rho"]).max()))
        g = z["extra"]
        out["unit_error"] = max(out["unit_error"], float(abs((abs(g) ** 2).sum(0) - 1).max()))
        out["outside_V"] = max(out["outside_V"], float(abs(g - V @ (V.conj().T @ g)).max()))
        out["wrong_count"] += int(z["pairs"] != m * N + z["R"])
        out["t_above_bound"] += int(z["t"] > m * (len(p) - 1))
        out["least_slack"] = min(out["least_slack"], z["bound"] - z["E"])
        out["largest_t"] = max(out["largest_t"], z["t"])
        out["largest_pairs"] = max(out["largest_pairs"], z["pairs"])
    return out


def random_word_state(rng, n):
    kind = rng.integers(4)
    if kind == 0:
        amp = rand_c(rng, 2 ** n)
    elif kind == 1:
        amp = rng.normal(size=2 ** n) * rng.random(2 ** n) ** rng.choice([0, 3, 10])
    else:                       # near products of the two ends of one chord, where the bound is attained
        s, amp = rng.random(), np.ones(1)
        q = (1 + np.sqrt(1 - s * s)) / 2
        for _ in range(n):
            v = np.sqrt([q, 1 - q]) if rng.random() < .5 else np.sqrt([1 - q, q])
            amp = np.kron(amp, v)
        amp = amp + rng.choice([0, 1e-3, .03, .3]) * rand_c(rng, 2 ** n) / 2 ** (n / 2)
    return amp / np.linalg.norm(amp)


def check_house(rng, trials=20000):
    rows = {}
    for n in range(2, 6):
        first = second = np.inf
        for _ in range(trials // 4):
            E, each, whole, _ = house_terms(random_word_state(rng, n))
            first, second = min(first, E - each), min(second, each - whole)
        rows[str(n)] = dict(trials=trials // 4, least_E_minus_sum=float(first), least_sum_minus_nF=float(second))
    three = np.sqrt([1, 1, 1, 0]) / np.sqrt(3)
    E, each, whole, s = house_terms(three)
    return dict(by_pairs=rows, example=dict(amplitudes="|00>,|01>,|10> each 1/sqrt3", E=E, s=s, nF=whole))


def main():
    rng = np.random.default_rng(20261222)
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    result = dict(command="bin/light -- .venv/bin/python -B src/bk-onepure/onepure.py", seed=20261222, commit=commit,
                  status="numerical, double precision", gradient=check_gradient(rng),
                  construction=check_construction(rng), house=check_house(rng))
    path = ROOT / "runs/bk-onepure/checks.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(path.read_text())


if __name__ == "__main__":
    main()
