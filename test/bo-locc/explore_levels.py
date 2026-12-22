"""Exploration for node bo-locc (the open finite-N question of its first remark).

Question. Is the Schur level minimum monotone on average under local Kraus maps at fixed N, i.e.
    sum_x p_x L_N^S(rho_x) <= L_N^S(rho)        (two qubits, N = 3, 4)?
Statement 6 of the node proves this only up to the error eps_N of node bo-formation. Here the exact
finite-N inequality is tested numerically (floating point SDP, not certified): L_N^S is solved with
cvxpy + SCS (eps 1e-9) over states on Sym^N(C^4) with one-particle marginal rho; a subset is
re-solved with Clarabel as a cross-check. States: rho = (1-e) P_z + e sigma with z Haar-random,
e uniform in [0, 0.4], sigma a random full-rank state. Maps: random isometry blocks (2 or 3
outcomes), or weak two-outcome measurements K_{0,1} = sqrt((I +- t H)/2) followed by random
unitaries, H a random Hermitian matrix of operator norm 1, t uniform in [0.1, 0.5]; party uniform.
Sanity check: local unitaries leave L_N^S unchanged.

Command (from the repository root; a run of several minutes, not part of the 2-minute check):
  bin/light -- .venv/bin/python -B test/bo-locc/explore_levels.py [--write]
Prints; with --write also writes runs/bo-locc/levels.txt and the instances violation_N*_trial*.npz there.
"""
import argparse
import os
import subprocess
import sys
import time
import warnings

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from levels import (SchurLevel, apply_alice, apply_bob, formation, level_lower_bound,  # noqa: E402
                    level_upper_bound, random_instrument, random_state)

warnings.filterwarnings("ignore")
OUT = []


def out(s=""):
    print(s, flush=True)
    OUT.append(s)


def sqrtm_h(m):
    w, U = np.linalg.eigh(m)
    return (U * np.sqrt(np.clip(w, 0, None))) @ U.conj().T


def haar_u(rng, d=2):
    G = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    Q, R = np.linalg.qr(G)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


def weak_map(rng):
    Hm = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Hm = Hm + Hm.conj().T
    Hm /= np.abs(np.linalg.eigvalsh(Hm)).max()
    t = rng.uniform(0.1, 0.5)
    return [haar_u(rng) @ sqrtm_h((np.eye(2) + s * t * Hm) / 2) for s in (1, -1)]


def run(N, ntrials, seed, solver_kw):
    rng = np.random.default_rng(seed)
    L = SchurLevel(N)
    rows = []
    for trial in range(ntrials):
        z = rng.normal(size=4) + 1j * rng.normal(size=4)
        z /= np.linalg.norm(z)
        e = rng.uniform(0, 0.4)
        rho = (1 - e) * np.outer(z, z.conj()) + e * random_state(rng)
        kind = "weak" if trial % 2 else "random"
        K = weak_map(rng) if kind == "weak" else random_instrument(rng, int(rng.integers(2, 4)))
        side = int(rng.integers(0, 2))
        app = apply_alice if side == 0 else apply_bob
        v, st = L.value(rho, **solver_kw)
        statuses = [st]
        tot = 0.0
        for Kx in K:
            r = app(Kx, rho)
            p = np.trace(r).real
            vx, stx = L.value(r / p, **solver_kw)
            statuses.append(stx)
            tot += p * vx
        rows.append((trial, kind, "AB"[side], len(K), v, tot, v - tot, formation(rho),
                     ",".join(sorted(set(statuses))), rho, K, side))
    return L, rows


def certify(L, row):
    """Floating-point duality check of a candidate violation: an explicit state with marginal
    exactly rho gives an upper bound on L(rho); dual matrices give lower bounds on each L(rho_x)."""
    rho, K, side = row[9], row[10], row[11]
    app = apply_alice if side == 0 else apply_bob
    up, t = level_upper_bound(L, rho)
    low = 0.0
    for Kx in K:
        r = app(Kx, rho)
        p = np.trace(r).real
        lb, _ = level_lower_bound(L, r / p)
        low += p * lb
    return up, low, t


def main(write=False):
    t0 = time.time()
    if write:
        os.makedirs("runs/bo-locc", exist_ok=True)
    try:
        com = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        com = "unknown"
    out("# explore_levels.py: finite-N monotonicity of L_N^S under one local Kraus map (two qubits)")
    out(f"# command: bin/light -- .venv/bin/python -B test/bo-locc/explore_levels.py --write ; commit {com}")
    out("# numerical (SDP, floating point, not certified); solver SCS eps=1e-9 unless stated")
    out("# columns: N, trial, map kind, party, outcomes, L(rho), sum_x p_x L(rho_x), difference, "
        "E_F(rho), solver statuses")
    scs = dict(solver="SCS")
    for N, ntr, seed in ((3, 40, 31), (4, 6, 41)):
        L, rows = run(N, ntr, seed, scs)
        for r in rows:
            out(f"{N} {r[0]:2d} {r[1]:6s} {r[2]} {r[3]} {r[4]:.8f} {r[5]:.8f} {r[6]:+.3e} {r[7]:.4f} {r[8]}")
        diffs = np.array([r[6] for r in rows])
        order = np.argsort(diffs)
        for i in order[:3]:
            if diffs[i] < -1e-6:
                up, low, t = certify(L, rows[i])
                out(f"# N={N} trial {rows[i][0]}: duality check: L(rho) <= {up:.8f} (mixing weight "
                    f"t = {t:.1e}); sum_x p_x L(rho_x) >= {low:.8f}; violation margin "
                    f"{low - up:+.3e}")
                if write:
                    np.savez(f"runs/bo-locc/violation_N{N}_trial{rows[i][0]}.npz", rho=rows[i][9],
                             kraus=np.array(rows[i][10]), party=rows[i][11])
        weak = np.array([r[6] for r in rows if r[1] == "weak"])
        out(f"# N={N}: trials={len(rows)}, min difference = {diffs.min():+.3e}, "
            f"min over weak maps = {weak.min():+.3e}, trials with difference < -1e-6: "
            f"{int((diffs < -1e-6).sum())}")
        # cross-check with Clarabel on the first three trials' input states, and local-unitary sanity
        rng = np.random.default_rng(seed + 1000)
        worst_cross = 0.0
        worst_lu = 0.0
        for _ in range(3):
            rho = random_state(rng)
            z = rng.normal(size=4) + 1j * rng.normal(size=4)
            z /= np.linalg.norm(z)
            rho = 0.7 * np.outer(z, z.conj()) + 0.3 * rho
            a, _ = L.value(rho, solver="SCS")
            b, _ = L.value(rho, solver="CLARABEL")
            U = np.kron(haar_u(rng), haar_u(rng))
            c, _ = L.value(U @ rho @ U.conj().T, solver="SCS")
            worst_cross = max(worst_cross, abs(a - b))
            worst_lu = max(worst_lu, abs(a - c))
        out(f"# N={N}: SCS vs Clarabel max |difference| on 3 states = {worst_cross:.2e}; "
            f"local-unitary invariance max |difference| = {worst_lu:.2e}")
    out(f"# runtime {time.time() - t0:.1f} s")
    if write:
        with open("runs/bo-locc/levels.txt", "w") as fh:
            fh.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="also write the output files in runs/bo-locc/")
    main(ap.parse_args().write)
