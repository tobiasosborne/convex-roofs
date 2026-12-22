"""How many tetrahedra does the hull of a polynomial cost have, and do the one-point curves pair the ends?

Command (one part; the parts are independent, then merge):
  nice -n 10 bin/light -- .venv/bin/python -B src/qubit/hull/survey.py PART
  PART: named | cubic:FROM:TO | quartic:FROM:TO | merge
Writes runs/qubit/hull/PART.json (floating point: numerical). merge collects them in survey.json.
"Ends" are the ends of the curves of triangles that the code found. A curve that touches no tetrahedron is found only
from the end of a curve of one-point contacts, and most such curves are missed (reviews/qb-hull.md, round 1, Major 3).
"""
import glob
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from hull import anatomy, named, random_cost

OUT = Path("runs/qubit/hull")


def record(label, cost, singletons):
    t = time.time()
    r = anatomy(cost, singletons=singletons)
    vol = sum(abs(np.linalg.det(s["pts"][1:4] - s["pts"][0])) / 6 for s in r["solids"] if len(s["pts"]) == 4)
    n, e = len(r["solids"]), len(r["ends"])
    out = {"cost": label, "tetrahedra": n, "corners": [len(s["pts"]) for s in r["solids"]],
           "families_found_from_loose_ends": r["loose"], "ends": e, "triple_ends": sum(x[3] for x in r["ends"]),
           "share_of_ball": vol / (4 * np.pi / 3), "trouble": [list(map(str, x)) for x in r["trouble"]],
           "links_seen_from_both_sides": sorted((a, b) for a, _, b in r["links"] if a >= 0) == sorted((b, a) for a, _, b in r["links"] if a >= 0),
           "seconds": round(time.time() - t, 1)}
    if singletons:
        p = r["partner"]
        out["ends_paired"] = all(j is not None and j != i and p[j] == i for i, j in enumerate(p))
        out["partner"] = p
    print(out, flush=True)
    return out


def main(part):
    OUT.mkdir(parents=True, exist_ok=True)
    if part == "merge":
        rows = [x for f in sorted(glob.glob(str(OUT / "part-*.json"))) for x in json.loads(Path(f).read_text())]
        head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
        summary = {}
        for kind in ("cubic", "quartic"):
            r = [x for x in rows if x["cost"].startswith(kind)]
            good = [x for x in r if not x["trouble"] and x["links_seen_from_both_sides"]]
            if r:
                n = [x["tetrahedra"] for x in good]
                summary[kind] = {"costs": len(r), "without_trouble": len(good),
                                 "histogram": {str(k): n.count(k) for k in sorted(set(n))},
                                 "ends_found_joined_in_pairs": sum(bool(x.get("ends_paired")) for x in good),
                                 "costs_with_no_end_found": sum(x["ends"] == 0 for x in good),
                                 "largest_share_of_ball": max(x["share_of_ball"] for x in good)}
        (OUT / "survey.json").write_text(json.dumps({
            "status": "numerical", "code": "src/qubit/hull/survey.py", "base_commit": head, "grid": 2000,
            "random_costs": "independent standard normal coefficients on x^i y^j z^k, k<=1, i+j+k<=degree; seed as named",
            "summary": summary, "note_on_ends": "only the ends found; most curves of triangles that touch no tetrahedron are missed",
            "rows": rows}, indent=1))
        print(json.dumps(summary, indent=1))
        return
    kind, *arg = part.split(":")
    rows = []
    if kind == "named":
        rows = [record(n, named(n), False) for n in ("wall:0", "wall:0.9", "wall:1.1", "xyz")]
    elif kind in ("cubic", "quartic"):
        d = {"cubic": 3, "quartic": 4}[kind]
        rows = [record(f"{kind} seed {s}", random_cost(d, s), True) for s in range(int(arg[0]), int(arg[1]))]
    (OUT / f"part-{part.replace(':', '-')}.json").write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
