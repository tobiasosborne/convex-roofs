"""Agreement of the independent rebit implementations (waves/wave-04-tasks/_numerics-spec.md).

Question: do runs/rebit/{core,astra,neon}/roof.csv agree, row by row (cost, r, j), to
|difference| ≤ 1e-7 (sq, c3, c4, q4) and ≤ 1e-6 (ent)?  Reports the largest difference per cost
and pair; an implementation whose file is missing is skipped, with a message.  Reads only the
CSV files (no code of the implementations).

Command: bin/light -- .venv/bin/pytest test/rebit/test_agree.py -q -rs -s
"""
import csv
from itertools import combinations
from pathlib import Path

import pytest

RUNS = Path(__file__).resolve().parents[2] / "runs" / "rebit"
IMPLS = ("core", "astra", "neon")
TOL = {"sq": 1e-7, "c3": 1e-7, "c4": 1e-7, "q4": 1e-7, "ent": 1e-6}
HEADER = ["cost", "r", "j", "re_m", "im_m", "roof", "err_est", "atoms"]


def _load(impl):
    p = RUNS / impl / "roof.csv"
    if not p.exists():
        return None
    with open(p) as fh:
        rd = csv.reader(fh)
        assert next(rd) == HEADER, f"{p}: header differs from the spec"
        out = {}
        for row in rd:
            if not row:
                continue
            d = dict(zip(HEADER, row))
            out[(d["cost"], round(float(d["r"]), 6), int(d["j"]))] = float(d["roof"])
    return out


@pytest.mark.parametrize("a,b", list(combinations(IMPLS, 2)))
def test_pair(a, b):
    A, B = _load(a), _load(b)
    missing = [x for x, D in ((a, A), (b, B)) if D is None]
    if missing:
        pytest.skip(f"no runs/rebit/{'/roof.csv, runs/rebit/'.join(missing)}/roof.csv: skipped")
    common = sorted(set(A) & set(B))
    only = len(set(A) ^ set(B))
    worst, bad = {}, []
    for k in common:
        d = abs(A[k] - B[k])
        if d > worst.get(k[0], (0, None))[0]:
            worst[k[0]] = (d, k)
        if k[0] in TOL and d > TOL[k[0]]:
            bad.append((k, A[k], B[k], d))
    print(f"\n{a} vs {b}: {len(common)} common rows, {only} rows in only one file")
    for c, (d, k) in sorted(worst.items()):
        print(f"  {c:4s} largest |diff| = {d:.2e} at (r, j) = {k[1:]}")
    assert only == 0, f"{a} and {b} do not have the same rows ({only} differ)"
    assert not bad, f"{len(bad)} rows beyond tolerance, e.g. {bad[:5]}"
