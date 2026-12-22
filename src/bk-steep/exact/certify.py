"""Certificate program 2 for nodes/bk-steep.md: (A), (B), (C) of src/bk-steep/SPEC.md in exact integer arithmetic.

Question. (A) Is V(q,c) <= (ln 2m)^2/4 on [0,1] for a rational c, m = 2..74, and does the inequality with M0 = ln 150 hold on
[0.0596,1]?  (B) Is S(q*) > c* for m = 3..46 and S(q*) < c* for all m >= 47?  (C) Is D >= 0 on [0,1] at the tie pair for every
integer m >= 47?  One by one for 47 <= m <= M1 = 400, by one uniform argument (README.md) for all m >= 401.
An undecided comparison counts as not certified.

Commands (repo root; the two halves of c may run at the same time; under a minute each):
  bin/light -- .venv/bin/python src/bk-steep/exact/certify.py ab
  bin/light -- .venv/bin/python src/bk-steep/exact/certify.py c 47 190
  bin/light -- .venv/bin/python src/bk-steep/exact/certify.py c 191 400
  bin/light -- .venv/bin/python src/bk-steep/exact/certify.py merge
The parts go to scratch/bk-steep-2/, the merged result to runs/bk-steep/exact.json.
"""
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enclose import I, LN2, S, ln                                           # noqa: E402
from pairs import part_a, part_a2, part_b, tie, variance_max               # noqa: E402
import partc                                                               # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
SCR = os.path.join(ROOT, "scratch", "bk-steep-2")
M1 = 400


def tie_row(m):
    a, b, c = tie(m)
    return {"q*": I.of(a, b).dec(12), "c*": c.dec(12)}


def value_row(m):
    r = tie_row(m)
    r["2(ln m-c*)/ln2"] = (2 * (ln(m) - tie(m)[2]) / LN2).dec(12)
    return r


def run_ab():
    out = {"A": {m: part_a(m) for m in range(2, 75)}, "A_M0": part_a2(), "B": {}, "pi_m/ln2 (m<=46)": {}, "tie (m<=46)": {}}
    for m in range(2, 47):
        a, b, v = variance_max(m)
        out["pi_m/ln2 (m<=46)"][m] = {"q_max": I.of(a, b).dec(12), "value": (v / LN2).dec(12)}
    for m in range(3, 47):
        out["tie (m<=46)"][m] = tie_row(m)
    for m in range(3, M1 + 1):
        out["B"][m] = part_b(m)
    out["uniform"] = partc.uniform(M1 + 1)
    # not needed for the certificate: from which M on the uniform argument already works, as an overlap with the single m
    M = M1
    while M > 47:
        try:
            if not partc.uniform(M - 1)["ok"]:
                break
        except partc.Domain:
            break
        M -= 1
    out["uniform_overlap"] = partc.uniform(M)
    out["samples beyond M1"] = {str(m): value_row(m) for m in (1000, 10 ** 4, 10 ** 30)}
    return out


def run_c(lo, hi):
    out = {}
    for m in range(lo, hi + 1):
        out[m] = {**value_row(m), **partc.one_m(m)}
    return out


def merge():
    parts = [json.load(open(os.path.join(SCR, f))) for f in sorted(os.listdir(SCR)) if f.startswith("part-c-")]
    ab = json.load(open(os.path.join(SCR, "part-ab.json")))
    C = {}
    for p in parts:
        C.update(p["result"])
    r = ab["result"]
    B = r["B"]
    missing = [m for m in range(47, M1 + 1) if str(m) not in C]
    verdict = {
        "A (m=2..74)": all(r["A"][str(m)]["ok"] for m in range(2, 75)),
        "A (M0=ln150, q in [0.0596,1])": r["A_M0"]["ok"],
        "B S(q*)>c* (m=3..46)": all(B[str(m)]["ok"] for m in range(3, 47)),
        "B S(q*)<c* (m=47..%d)" % M1: all(B[str(m)]["ok"] for m in range(47, M1 + 1)),
        "B S(q*)<c* (all m>%d)" % M1: r["uniform"]["S<c"],
        "C (m=47..%d)" % M1: not missing and all(C[str(m)]["ok"] for m in range(47, M1 + 1)),
        "C (all m>%d)" % M1: r["uniform"]["ok"] and r["uniform"]["M"] == M1 + 1,
    }
    git = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    doc = {
        "what": "certificate program 2 (exact integer arithmetic) for (A), (B), (C) of src/bk-steep/SPEC.md",
        "command": __doc__.split("Commands", 1)[1].strip().splitlines()[1:5],
        "git": git, "git_note": "HEAD at the time of the run; the program itself was not yet committed",
        "parameters": {"scale_bits": S, "M1": M1, "direct bisection of D on": "[%s/m, %s]" % (partc.TA, partc.TB),
                       "uniform: C, breaks, tangents": [str(partc.C0), list(map(str, partc.BREAKS)), list(map(str, partc.TANG))]},
        "seconds": {"ab": ab["seconds"], **{p["name"]: p["seconds"] for p in parts}},
        "verdict": verdict, "all_certified": all(verdict.values()),
        "cells": {"A": sum(v["cells"] for v in r["A"].values()), "A_M0": r["A_M0"]["cells"], "C": sum(v["cells"] for v in C.values())},
        "note": "intervals are decimal strings rounded outward; 'zero' and 'tail' are certified lower bounds of Z and T (README)",
        **{k: r[k] for k in ("A", "A_M0", "B", "pi_m/ln2 (m<=46)", "tie (m<=46)", "uniform", "uniform_overlap", "samples beyond M1")},
        "C": {str(m): C[str(m)] for m in range(47, M1 + 1) if str(m) in C},
    }
    path = os.path.join(ROOT, "runs", "bk-steep", "exact.json")
    with open(path, "w") as f:
        f.write("{\n")
        items = list(doc.items())
        for i, (k, v) in enumerate(items):              # one line per m
            if isinstance(v, dict) and len(v) > 12:
                body = "{\n" + ",\n".join("  %s: %s" % (json.dumps(a), json.dumps(b)) for a, b in v.items()) + "\n }"
            else:
                body = json.dumps(v)
            f.write(" %s: %s%s\n" % (json.dumps(k), body, "," if i + 1 < len(items) else ""))
        f.write("}\n")
    print(json.dumps(verdict, indent=1))
    print("missing m:", missing, " cells:", doc["cells"], " seconds:", doc["seconds"])
    return doc["all_certified"]


def main(a):
    os.makedirs(SCR, exist_ok=True)
    t = time.time()
    if a == ["ab"]:
        name, res = "part-ab", run_ab()
    elif len(a) == 3 and a[0] == "c":
        name, res = "part-c-%04d-%04d" % (int(a[1]), int(a[2])), run_c(int(a[1]), int(a[2]))
        print("not certified:", [m for m, v in res.items() if not v["ok"]])
    elif a == ["merge"]:
        return 0 if merge() else 1
    else:
        print(__doc__)
        return 2
    with open(os.path.join(SCR, name + ".json"), "w") as f:
        json.dump({"name": name, "seconds": round(time.time() - t, 1), "result": res}, f)
    print(name, "done in %.1f s" % (time.time() - t))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
