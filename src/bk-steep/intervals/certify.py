"""Question: do (A), (B), (C) of src/bk-steep/SPEC.md hold? Certificate program 1, by interval arithmetic with outward rounding.
Commands (from the repo root, each under half a minute; at most two at once):
    P="bin/light -- .venv/bin/python src/bk-steep/intervals/certify.py"; O=scratch/bk-steep-1
    $P a --out $O/a.json ; $P tie --out $O/tie.json ; $P uniform --M1 1000 --out $O/uniform.json ; $P uniform --M1 200 --out $O/uniform200.json
    $P c --from 47 --to 400 --out $O/c1.json ; $P c --from 401 --to 1000 --out $O/c2.json
    $P merge --parts $O/a.json $O/tie.json $O/uniform.json $O/uniform200.json $O/c1.json $O/c2.json --out runs/bk-steep/intervals.json
The run with M1 = 200 is a second proof for m = 201..1000; the conclusion uses the larger M1. `merge` takes the conclusion only if the parts together cover m = 2..74 for (A), m = 3..46 for (B), and every m >= 47 for (C)."""
import argparse, json, subprocess, sys, time
from fractions import Fraction
from pathlib import Path
import mpmath
import iv_a, iv_c, iv_tie, iv_uniform
from iv_core import I, PREC, dec, log, lo, hi


def head():
    root = Path(__file__).resolve().parents[3]
    git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True).stdout.strip()
    tracked = git("ls-files", "src/bk-steep/intervals") != ""
    return dict(git=git("rev-parse", "--short", "HEAD"), code_in_that_commit=tracked and git("status", "--porcelain", "src/bk-steep/intervals") == "",
                command="python " + " ".join(sys.argv), mpmath=mpmath.__version__, precision_bits=PREC)


def part_a():
    rows = {}
    for m in range(2, 75):
        v, n, c = iv_a.first(m); rows[m] = dict(certified=v, cells=n, c=str(c))
    v, n = iv_a.second()
    return dict(per_m=rows, second=dict(certified=v, cells=n, left_end=str(Fraction(iv_a.LEFT)), M0="ln 150"))


def part_tie():
    rows = {}
    for m in range(2, 47):
        q, pi = iv_tie.spread(m); p = pi / log(I(2))
        rows[m] = dict(argmax=dec(q), pi_over_ln2=dec(p), minus_log2m=dec(p - log(I(m)) / log(I(2))))
        if m >= 3:
            r = iv_tie.record(m)
            rows[m].update(q=dec(r["q"]), c=dec(r["c"]), S_minus_c=dec(r["gap"]), B_certified=r["sign"] == 1)
    return dict(per_m=rows)


def part_c(a, b):
    rows = {}
    for m in range(a, b + 1):
        r = iv_tie.record(m); v, cells = iv_c.certify(m, r["q"])
        at1 = -iv_c.OneM(m, r["q"]).dD(I(1))
        rows[m] = dict(q=dec(r["q"]), c=dec(r["c"]), slope_over_ln2=dec(r["slope"]), S_minus_c=dec(r["gap"]), S_below_c=r["sign"] == -1,
                       minus_dD_at_1=dec(at1), verdict=v, cells=cells)
    return {"from": a, "to": b, "t0": iv_c.T0, "t1": iv_c.T1, "per_m": rows}


def merge(paths):
    got = {}
    for p in paths:
        d = json.loads(Path(p).read_text())
        if d["part"] in ("c", "uniform"): got.setdefault(d["part"], []).append(d)
        elif d["part"] in got: raise SystemExit(f"part {d['part']} given twice")
        else: got[d["part"]] = d
    uniforms = sorted(got["uniform"], key=lambda d: -d["result"]["M1"])
    a, t, u = got["a"], got["tie"], uniforms[0]["result"]
    rows = {}
    for d in got["c"]:
        for m, r in d["per_m"].items():
            if m in rows: raise SystemExit(f"m = {m} given twice")
            rows[m] = r
    rows = {m: rows[m] for m in sorted(rows, key=int)}
    M1 = u["M1"]
    miss = [m for m in range(47, M1 + 1) if str(m) not in rows]
    bad = [m for m, r in rows.items() if r["verdict"] != "certified"]
    A = [str(m) for m in range(2, 75)]; B = [str(m) for m in range(3, 47)]
    uni = u["verdict"] == "certified" and u["q_interval_proved"]
    least = min(rows, key=lambda m: Fraction(rows[m]["minus_dD_at_1"][0]))
    verdicts = {
        "A_first, m = 2..74": all(m in a["per_m"] and a["per_m"][m]["certified"] for m in A),
        "A_second, q in [0.0596, 1]": a["second"]["certified"],
        "B, S(q*) > c*, m = 3..46": all(m in t["per_m"] and t["per_m"][m].get("B_certified") is True for m in B),
        "B, S(q*) < c*, all m >= 47": uni and u["parts"]["gap"] and not miss and all(r["S_below_c"] for r in rows.values()),
        "C, all m >= 47": uni and not miss and not bad}
    return dict(verdicts=verdicts, M1=M1, one_by_one=[int(min(rows, key=int)), int(max(rows, key=int))], missing=miss, not_certified=bad,
                least_minus_dD_at_1=dict(m=int(least), value=rows[least]["minus_dD_at_1"]),
                cells=dict(A_first=sum(r["cells"] for r in a["per_m"].values()), A_second=a["second"]["cells"],
                           C_one_by_one=sum(sum(r["cells"].values()) for r in rows.values()), C_uniform=u["cells"]),
                parameters=dict(precision_bits=PREC, C_t0=iv_c.T0, C_t1=iv_c.T1, uniform={k: u[k] for k in ("t0", "t1", "slices", "q_interval")}),
                parts=[{k: d[k] for k in ("part", "git", "code_in_that_commit", "command", "seconds")} for d in [a, t, *uniforms, *got["c"]]],
                A=dict(per_m=a["per_m"], second=a["second"]), small_m=t["per_m"], uniform=u, uniform_second_proof=[d["result"] for d in uniforms[1:]], large_m=rows)


def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="part", required=True)
    for name in ("a", "tie", "c", "uniform", "merge"):
        q = s.add_parser(name); q.add_argument("--out", required=True)
        if name == "c": q.add_argument("--from", dest="a", type=int, required=True); q.add_argument("--to", dest="b", type=int, required=True)
        if name == "uniform": q.add_argument("--M1", type=int, required=True)
        if name == "merge": q.add_argument("--parts", nargs="+", required=True)
    o = p.parse_args(); start = time.time()
    r = (part_a() if o.part == "a" else part_tie() if o.part == "tie" else part_c(o.a, o.b) if o.part == "c"
         else dict(result=iv_uniform.certify(o.M1)) if o.part == "uniform" else merge(o.parts))
    r = {"part": o.part, **head(), "seconds": round(time.time() - start, 1), **r}
    text = json.dumps(r, indent=1)
    Path(o.out).write_text(text + "\n")
    if o.part == "merge": print(json.dumps({k: r[k] for k in ("verdicts", "M1", "not_certified", "missing", "cells", "least_minus_dD_at_1")}, indent=1))
    elif o.part == "uniform": print(r["result"])
    elif o.part == "c": print("not certified:", [m for m, v in r["per_m"].items() if v["verdict"] != "certified"], r["seconds"], "s")
    else: print(o.part, "done", r["seconds"], "s")


if __name__ == "__main__":
    main()
