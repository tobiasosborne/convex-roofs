"""Check of node bo-limits, check (f): the counted fillings are the projector weights, one by one.

Question. The circle script (circle_bo-limits.py) computes the yield from the numbers
    K(lambda, t) = number of fillings of the diagram lambda with letters of {0,1}^n (ordered as
    binary numbers), weakly increasing along rows, strictly increasing down columns, letter u
    used t_u times,
and uses K(lambda, t) = Tr(Pi_lambda P_t) / f^lambda, where P_t projects onto the span of the
words of occupation t. The node proves this equality from Christandl-Koenig-Mitchison-Renner,
Lemma III.1 and Eq. (16). Is it also true when Tr(Pi_lambda P_t) is computed directly, for every
(lambda, t) separately, at every size the circle script solves?

Method. Fix an occupation t. Slot permutations map the words of occupation t to each other, so
they act on the span of these words (dimension |T_t|) by permutation matrices. Two sums of them,
over all transpositions (T2) and over all 3-cycles (T3), commute with every permutation; by the
argument of Statement 1, step <1>1, each is a scalar on every [lambda], namely
|class| * chi^lambda(class) / f^lambda, where chi^lambda(pi) is the trace of the matrix by which pi
acts on [lambda] (computed by the Murnaghan-Nakayama rule of check_bo-limits.py and, for T2,
compared with the sum of the contents j - i of the boxes of lambda). So Pi_lambda P_t is the
eigenspace of T2 + alpha T3 (alpha = sqrt(2)/7) on span(T_t) for the eigenvalue of lambda, and
Tr(Pi_lambda P_t) is that eigenvalue's multiplicity. The script diagonalises T2 + alpha T3 on
span(T_t) in floating point, counts multiplicities (eigenvalues grouped within 1e-6), and
compares them with f^lambda K(lambda, t) from the circle script's counter. When two diagrams have
the same pair of scalars only their sum is checked; the output says how often that happens.
Deterministic, no random numbers; status numerical (floating-point eigenvalues, integer counts).

Command (from the repository root):
    bin/light -- .venv/bin/python test/bo-limits/weights_bo-limits.py
Output: runs/bo-limits/weights_bo-limits.json and runs/bo-limits/weights_bo-limits.txt.
"""

import importlib.util
import itertools
import json
import os
import subprocess
from math import comb, sqrt

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "runs", "bo-limits")
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = sqrt(2) / 7
GROUP_TOL = 1e-6


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


circle = load("circle_bo-limits")     # kostka (the counted fillings), partitions, f_dim, occupations
check = load("check_bo-limits")       # mn_character (Murnaghan-Nakayama)


def content_sum(lam):
    return sum(j - i for i, row in enumerate(lam) for j in range(row))


def class_scalars(lam):
    """Scalars of T2 and T3 on [lambda]: |class| chi(class) / f."""
    N = sum(lam)
    f = circle.f_dim(lam)
    c2 = c3 = 0.0
    if N >= 2:
        chi2 = check.mn_character(lam, (2,) + (1,) * (N - 2))
        c2 = comb(N, 2) * chi2 / f
        assert abs(c2 - content_sum(lam)) < 1e-9, (lam, c2)
    if N >= 3:
        chi3 = check.mn_character(lam, (3,) + (1,) * (N - 3))
        c3 = (N * (N - 1) * (N - 2) // 3) * chi3 / f
    return c2, c3


def words_of(t):
    letters = [u for u, c in enumerate(t) for _ in range(c)]
    return sorted(set(itertools.permutations(letters)))


def class_sum_matrix(words, index, perms):
    D = len(words)
    M = np.zeros((D, D))
    for j, w in enumerate(words):
        for p in perms:
            w2 = tuple(w[p[k]] for k in range(len(w)))
            M[index[w2], j] += 1
    return M


def perms_of_class(N, k):
    """All k-cycles on N slots, as slot maps."""
    out = []
    for subset in itertools.combinations(range(N), k):
        first, rest = subset[0], subset[1:]
        for order in itertools.permutations(rest):
            cyc = (first,) + order
            p = list(range(N))
            for a, b in zip(cyc, cyc[1:] + cyc[:1]):
                p[a] = b
            out.append(tuple(p))
    return out


def check_size(q, N):
    lams = list(circle.partitions(N, q))
    scal = {lam: class_scalars(lam) for lam in lams}
    T2p = perms_of_class(N, 2) if N >= 2 else []
    T3p = perms_of_class(N, 3) if N >= 3 else []
    individual = grouped = mismatches = 0
    for t in circle.occupations(q, N):
        words = words_of(t)
        index = {w: i for i, w in enumerate(words)}
        M = class_sum_matrix(words, index, T2p) + ALPHA * class_sum_matrix(words, index, T3p)
        ev = np.linalg.eigvalsh((M + M.T) / 2)
        predicted = {}
        for lam in lams:
            K = circle.kostka(lam, tuple(t))
            if K == 0:
                continue
            key = scal[lam][0] + ALPHA * scal[lam][1]
            match = next((k for k in predicted if abs(k - key) < GROUP_TOL), None)
            if match is None:
                predicted[key] = [circle.f_dim(lam) * K, 1]
            else:
                predicted[match][0] += circle.f_dim(lam) * K
                predicted[match][1] += 1
        seen = 0
        for key, (mult, members) in predicted.items():
            count = int(np.sum(np.abs(ev - key) < GROUP_TOL))
            seen += count
            if count != mult:
                mismatches += 1
            if members == 1:
                individual += 1
            else:
                grouped += members
        if seen != len(words):
            mismatches += 1
    return {"q": q, "N": N, "pairs_checked_individually": individual,
            "pairs_checked_only_in_groups": grouped, "mismatches": mismatches}


def main():
    os.makedirs(OUT, exist_ok=True)
    try:
        git = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
    except OSError:
        git = "unknown"
    sizes = [(2, N) for N in range(1, 13)] + [(4, N) for N in range(1, 8)] + [(8, N) for N in range(1, 4)]
    rows = []
    for q, N in sizes:
        row = check_size(q, N)
        print(row, flush=True)
        rows.append(row)
    ind = sum(r["pairs_checked_individually"] for r in rows)
    grp = sum(r["pairs_checked_only_in_groups"] for r in rows)
    bad = sum(r["mismatches"] for r in rows)
    res = {"command": "bin/light -- .venv/bin/python test/bo-limits/weights_bo-limits.py", "git": git,
           "status": "numerical", "alpha": ALPHA, "group_tolerance": GROUP_TOL, "rows": rows,
           "pairs_checked_individually": ind, "pairs_checked_only_in_groups": grp, "mismatches": bad}
    lines = [f"# {res['command']}", f"# git {git}, numerical (floating eigenvalues), grouping tolerance {GROUP_TOL}",
             "Tr(Pi_lambda P_t) as the multiplicity of the eigenvalue of T2 + alpha T3 on span(T_t), against "
             "f^lambda times the counted fillings, at the circle script's sizes "
             "(q=2: N=1..12; q=4: N=1..7; q=8: N=1..3):",
             f"  pairs (lambda, t) with K > 0 checked one by one: {ind}; checked only as part of a group "
             f"with equal scalars: {grp}; mismatches: {bad}",
             "ALL CHECKS PASSED" if bad == 0 else "FAILED"]
    with open(os.path.join(OUT, "weights_bo-limits.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    with open(os.path.join(OUT, "weights_bo-limits.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
