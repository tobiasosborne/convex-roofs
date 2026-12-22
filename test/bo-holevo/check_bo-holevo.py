"""Check of node bo-holevo (nodes/bo-holevo.tex).

Question.
  (A) Is the largest Holevo quantity at a fixed average input equal to the output entropy minus the
      entanglement of formation of the Stinespring image?  Random channels C^3 -> C^2 with a two-dimensional
      environment and average inputs of rank 1, 2, 3.  Left side: numerical search over pure ensembles of
      six members.  Right side: Wootters' closed formula.  The two sides share no code.
  (B) Does any random ensemble of MIXED signals with the same average exceed the right side?
  (C) The dephasing qubit channel, Stinespring image span{|00>,|11>}: the closed form
      h2((1+z)/2) - F(|x|) against (A)'s search, its value at (z,x) = (0,1/2), and the information of the
      two chord signals computed directly from the receiver's outcome probabilities.
  (D) The finite levels 1 - L_N^S(rho_s) at s = 1/2 and s = 1: N = 3 from the closed form of bo-formation and by
      duality in the field, larger N by duality.
Everything is floating point: numerical, not certified.  Seed 20261222.

Command (from the repository root):
  nice -n 10 bin/light -- .venv/bin/python -B test/bo-holevo/check_bo-holevo.py [--write]
Prints; with --write also writes runs/bo-holevo/check.txt.  Runtime: about a minute or less.
"""
import argparse
import subprocess
from math import comb, log2, sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize, minimize_scalar

SEED = 20261222
OUT = []


def say(s):
    print(s, flush=True)
    OUT.append(s)


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * log2(p) - (1 - p) * log2(1 - p)


def F(s):
    return h2((1 + sqrt(max(0.0, 1 - s * s))) / 2)


def entropy(m):
    w = np.linalg.eigvalsh(m)
    w = w[w > 1e-15]
    return float(-(w * np.log2(w)).sum())


def receiver(omega):
    return np.einsum("ikjk->ij", omega.reshape(2, 2, 2, 2))


def wootters(omega):
    y = np.array([[0, -1j], [1j, 0]])
    yy = np.kron(y, y)
    ev = np.linalg.eigvals(omega @ yy @ omega.conj() @ yy)
    lam = np.sort(np.sqrt(np.clip(ev.real, 0, None)))[::-1]
    return F(min(1.0, max(0.0, lam[0] - lam[1:].sum())))


def haar(rng, m, k):
    q, r = np.linalg.qr(rng.normal(size=(m, k)) + 1j * rng.normal(size=(m, k)))
    return q * (np.diag(r) / abs(np.diag(r)))


def mean_output_entropy(vecs):
    """Sum over rows v (unnormalised pure signals, already sent through J) of p S(receiver's state)."""
    z = vecs.reshape(-1, 2, 2)
    p = (abs(z) ** 2).sum((1, 2))
    det = abs(z[:, 0, 0] * z[:, 1, 1] - z[:, 0, 1] * z[:, 1, 0]) ** 2
    ok = p > 1e-14
    p, det = p[ok], det[ok]
    t = (1 - np.sqrt(np.clip(1 - 4 * det / p ** 2, 0, 1))) / 2
    t = np.clip(t, 1e-300, 1)
    return float((p * (-t * np.log2(t) - (1 - t) * np.log2(np.clip(1 - t, 1e-300, 1)))).sum())


def search(rng, J, rho, members=6, starts=8):
    """Least mean output entropy over pure ensembles of rho (numerical upper bound on the minimum)."""
    w, e = np.linalg.eigh(rho)
    keep = w > 1e-12
    root = e[:, keep] * np.sqrt(w[keep])          # columns sqrt(w_a) e_a
    r = root.shape[1]
    image = (J @ root).T                          # rows: weighted eigenvectors sent through J

    def cost(x):
        g = (x[: members * r] + 1j * x[members * r:]).reshape(members, r)
        u, _, vh = np.linalg.svd(g, full_matrices=False)
        return mean_output_entropy(u @ vh @ image)

    best = min((minimize(cost, rng.normal(size=2 * members * r), method="L-BFGS-B",
                         options={"maxiter": 600}).fun for _ in range(starts)))
    return best


def part_ab(rng):
    for rank in (1, 2, 3):
        gap, worst, info, tried = [], -9.0, [], 0
        for _ in range(6):
            J = haar(rng, 4, 3)
            g = rng.normal(size=(3, rank)) + 1j * rng.normal(size=(3, rank))
            rho = g @ g.conj().T
            rho /= np.trace(rho).real
            omega = J @ rho @ J.conj().T
            right = entropy(receiver(omega)) - wootters(omega)
            left = entropy(receiver(omega)) - search(rng, J, rho)
            gap.append(left - right)
            info.append(right)
            w, e = np.linalg.eigh(rho)
            root = (e * np.sqrt(np.clip(w, 0, None))) @ e.conj().T
            for _ in range(200):                  # mixed signals: root M_i root, M_i a random measurement
                k = rng.integers(2, 5)
                a = rng.normal(size=(k, 3, 3)) + 1j * rng.normal(size=(k, 3, 3))
                a[:, :, rng.integers(1, 4):] = 0
                pos = np.einsum("kia,kja->kij", a, a.conj())
                s = pos.sum(0)
                ws, es = np.linalg.eigh(s)
                if ws[0] < 1e-9:
                    continue
                inv = (es / np.sqrt(ws)) @ es.conj().T
                val = entropy(receiver(omega))
                for q in pos:
                    sig = root @ inv @ q @ inv @ root
                    p = np.trace(sig).real
                    if p > 1e-12:
                        val -= p * entropy(receiver(J @ sig @ J.conj().T) / p)
                worst = max(worst, val - right)
                tried += 1
        say(f"(A) rank {rank}: 6 channels, chi between {min(info):.6f} and {max(info):.6f}; "
            f"search minus formula between {min(gap):.2e} and {max(gap):.2e}")
        say(f"(B) rank {rank}: {tried} random mixed ensembles, largest excess over the formula {worst:.2e}")
        assert max(abs(g) for g in gap) < 1e-5 and worst < 1e-7


def part_c(rng):
    J = np.zeros((4, 2))
    J[0, 0] = J[3, 1] = 1
    err = 0.0
    for z, x in [(0, .5), (.3, .4), (-.6, .2), (0, 0), (.6, .8), (0, 1), (.2, -.7)]:
        rho = np.array([[1 + z, x], [x, 1 - z]]) / 2
        left = h2((1 + z) / 2) - search(rng, J, rho)
        err = max(err, abs(left - (h2((1 + z) / 2) - F(abs(x)))))
    say(f"(C) dephasing channel, seven real averages: largest |search - closed form| {err:.2e}")
    assert err < 1e-5
    s = 0.5
    a = sqrt(1 - s * s)
    pair = h2(.5) - .5 * h2((1 + a) / 2) - .5 * h2((1 - a) / 2)
    say(f"(C) at z=0, x=1/2: F = {F(s):.10f}, chi = 1 - F = {1 - F(s):.10f}, chord pair directly {pair:.10f}")
    assert abs(pair - 1 + F(s)) < 1e-12


def yields(N):
    """Mean yield per pair of the occupation vector with n ones (rb-formation, Statement 3)."""
    f = [comb(N, j) - (comb(N, j - 1) if j else 0) for j in range(N // 2 + 1)]
    b = np.zeros(N + 1)
    for n in range(N // 2 + 1):
        c = comb(N, n)
        b[n] = b[N - n] = sum((f[j] / c) * log2(f[j]) for j in range(n + 1)) / N
    return b


def level(N, s):
    d = yields(N)
    n = np.arange(N)
    hop = np.sqrt((n + 1) * (N - n)) / N
    low = lambda v: eigh_tridiagonal(d, -v * hop, eigvals_only=True, select="i", select_range=(0, 0))[0]
    res = minimize_scalar(lambda v: -(low(v) + v * s), bounds=(0, 3), method="bounded",
                          options={"xatol": 1e-12})
    return -res.fun


def part_d():
    for s in (0.5, 1.0):
        closed = (1 + s - sqrt((1 - s) * (1 + 3 * s))) / 12
        if s < 1:
            assert abs(level(3, s) - closed) < 1e-9
        say(f"(D) s={s}: 1 - L_3 = {1 - closed:.8f} (closed form), limit 1 - F = {1 - F(s):.8f}")
    for N in (8, 64, 512):
        say(f"(D) s=0.5: 1 - L_{N} = {1 - level(N, .5):.8f} (duality in the field)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    root = Path(__file__).resolve().parents[2]
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root, capture_output=True,
                            text=True).stdout.strip()
    say("bo-holevo check; numerical (floating point); bits")
    say(f"script test/bo-holevo/check_bo-holevo.py, seed {SEED}, tree at commit {commit}")
    rng = np.random.default_rng(SEED)
    part_ab(rng)
    part_c(rng)
    part_d()
    say("all assertions passed")
    if args.write:
        (root / "runs/bo-holevo/check.txt").write_text("\n".join(OUT) + "\n")
