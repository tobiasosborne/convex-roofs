"""Which numbers does nodes/qb-bosons.md quote, and does the node still quote them?

Reads runs/qubit/qb-bosons/levels.json and rounding.json, forms the two Markdown tables and every
sentence of the node that holds a number from the runs, and compares the data with the proved
formulas of qb-bosons, Statements 3-5. It stops with an error if a proved relation fails.
Command from the repository root:
    nice -n 10 bin/light -- .venv/bin/python -B src/qubit/bosons/tables.py          (writes tables.md)
    nice -n 10 bin/light -- .venv/bin/python -B src/qubit/bosons/tables.py --check  (node quotes it all?)
Output: runs/qubit/qb-bosons/tables.md
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/qubit/qb-bosons"
NODE = ROOT / "nodes/qb-bosons.md"
SHOWN = [2, 3, 4, 8, 16, 32, 48]
LEVEL_ROWS = [("sq", [0, 0, 0]), ("sq", [0, 0, 0.5]), ("sq", [0.6, 0, 0]), ("sq", [0.3, 0.4, 0.2]),
              ("perp", [0, 0, 0.5]), ("perp", [0.3, 0, 0]), ("perp", [0.3, 0, 0.4]),
              ("perp", [0.6, 0, 0]), ("perp", [0.9, 0, 0]),
              ("cube", [0, 0, 0]), ("cube", [0, 0, -0.5]), ("cube", [0, 0, 0.5]), ("cube", [0.4, 0, 0]),
              ("cube", [0.3, 0.3, -0.2])]
TEX = {"sq": "$n_z^2$", "perp": "$n_x^2+n_y^2$", "cube": "$n_z^3$"}


def limit(cost, r):
    """Limit of N(roof - level): sq and cube proved (Statement 4(a), (c)), perp a sketch."""
    rho2 = r[0] ** 2 + r[1] ** 2
    if cost == "sq":
        return 1 - r[2] ** 2
    if cost == "perp":
        return (1 - np.sqrt(1 - rho2)) ** 2
    return 0.75 * (1 + r[2])


def power(x):
    """x rounded up to two digits, as TeX."""
    if x <= 0:
        return "$0$"
    e = int(np.floor(np.log10(x)))
    m = np.ceil(x / 10.0 ** e * 10) / 10
    if m >= 10:
        m, e = 1.0, e + 1
    return f"${m:.1f}\\times10^{{{e}}}$"


def vec(r):
    return "$(" + ",".join(f"{x:g}" for x in r) + ")$"


def need(ok, what):
    if not ok:
        raise RuntimeError("a proved relation fails in the data: " + what)


def levels_part(data):
    rows = {(name, tuple(r["target"]), r["N"]): r for name, c in data["costs"].items() for r in c["rows"]}
    need(len(rows) == data["brackets"] == 279, "number of brackets")
    table = ["| Cost | $\\mathbf r$ | " + " | ".join(f"$N={n}$" for n in SHOWN) + " | limit |",
             "|---|---|" + "---:|" * (len(SHOWN) + 1)]
    for cost, r in LEVEL_ROWS:
        cells = []
        for n in SHOWN:
            row = rows.get((cost, tuple(r), n))
            if row is None:
                cells.append("–")
                continue
            a, b = n * row["gap_lower"], n * row["gap_upper"]
            need(b - a < 1e-4, "a table entry is not resolved to four decimals")
            cells.append(f"{abs((a + b) / 2):.4f}")
        table.append(f"| {TEX[cost]} | {vec(r)} | " + " | ".join(cells) + f" | {limit(cost, r):.4f} |")

    tol = 1e-8  # floating-point slack for a comparison with a proved bound
    exact = turned = closed = 0.0
    exact_count = 0
    ratio, ratio_at, off = 0.0, None, []
    for (cost, r, n), row in rows.items():
        rho2 = r[0] ** 2 + r[1] ** 2
        need(row["gap_upper"] >= -tol, "level above roof")
        if "exact_float" in row:
            exact_count += 1
            exact = max(exact, row["lower"] - row["exact_float"], row["exact_float"] - row["upper"])
        if cost in ("sq", "perp"):  # spread one
            need(row["gap_lower"] <= 1 / (n - 1) + tol, "Statement 3(c)")
        if cost == "sq":
            need(row["gap_lower"] <= (1 - r[2] ** 2) / (n - 1) + tol, "Statement 4(a)")
        if cost == "cube":
            need(row["gap_lower"] <= (3 * n - 2) * (1 + r[2]) / (4 * (n - 1) * (n - 2)) + tol,
                 "Statement 4(c)")
        if cost == "perp" and rho2 == 0:
            need(row["gap_lower"] <= tol, "Statement 4(b) on the axis")
        if cost == "perp" and rho2 > 0:
            off.append((row["gap_lower"], r, n))
            if n == 2:
                want = rho2 / (1 + np.sqrt(1 - rho2 - r[2] ** 2))
                closed = max(closed, row["lower"] - want, want - row["upper"])
    need(exact <= 1e-9 and closed <= tol, "closed forms")
    need(min(off)[0] > 0, "Statement 4(b) off the axis")
    ns = data["N"]
    for n in ns:
        a, b = rows[("perp", (0.3, 0, 0.4), n)], rows[("perp", (0.18, 0.24, 0.4), n)]
        turned = max(turned, abs(a["lower"] - b["lower"]), abs(a["upper"] - b["upper"]))
    inaccurate = sum(r["sdp_status"] != "optimal" for r in rows.values())
    far = {c: max(abs(ns[-1] * (r["gap_lower"] + r["gap_upper"]) / 2 - limit(c, t))
                  for (cc, t, n), r in rows.items() if cc == c and n == ns[-1]) for c in TEX}
    smallest = min(off)
    wider = [c for (c, _, _), r in rows.items() if r["upper"] - r["lower"] > 1e-6]
    need(set(wider) <= {"perp"}, "which brackets are wide")
    wide = len(wider)
    text = [
        f"All {data['brackets']} brackets are **numerical**, of width at most {power(data['widest_bracket'])};"
        f" {wide} are wider than $10^{{-6}}$, all for $n_x^2+n_y^2$.",
        f"On the $z$-axis {exact_count} of them have an exact rational value beside them, from the convex hull"
        " of Statement 4(c) and its analogue for the two quadratics, and contain it to within $10^{-9}$.",
        f"Clarabel called {inaccurate} of the optimisers `optimal_inaccurate`; the brackets do not rely on its verdict.",
        f"At the two targets of $n_x^2+n_y^2$ that differ by a turn about $z$ the ends of the brackets agree to {power(turned)}.",
        f"Off the axis every bracket of $n_x^2+n_y^2$ lies strictly below the roof; the smallest gap is"
        f" at least {np.floor(smallest[0] * 1e6) / 1e6:.6f}, at $\\mathbf r={vec(smallest[1])[1:-1]}$, $N={smallest[2]}$.",
        f"At $N={ns[-1]}$ the largest distance of $N(R_f-L_N)$ from the last column, over all targets of the run, is"
        f" {far['sq']:.3f} for $n_z^2$, {far['perp']:.3f} for $n_x^2+n_y^2$ and {far['cube']:.3f} for $n_z^3$.",
    ]
    return table, text


def rounding_part(data):
    table = ["| State, $N$ | $e_2$ | $d_2$ | $e_3$ | $d_3$ | bound on $e_2$ | rounded cost | roof |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    refine = mean = mass = exact = closest = 0.0
    names = {"bo-gap minimiser": "[bo-gap]{.node} minimiser"}
    for case in data["cases"]:
        by = {e["k"]: e for e in case["errors"]}
        n = case["N"]
        for e in case["errors"]:
            need(e["e_k"] <= e["sharp"] + 1e-9, "Statement 5(a), sharp")
            need(e["e_k"] <= e["growing"] + 1e-9, "Statement 5(a), growing")
            need(e["fixed"] is None or e["e_k"] <= e["fixed"] + 1e-9, "Statement 5(a), fixed")
            if "closest_mixture" in e:
                need(e["closest_mixture"] <= e["e_k"] + 1e-6, "closest law further than the rounded one")
            refine = max(refine, e["refine_change"])
        refine = max(refine, case["rounded_cost_refine_change"])
        mean, mass = max(mean, case["mean_error"]), max(mass, abs(case["mass"] - 1))
        if case.get("roof") is not None:
            need(case["rounded_cost"] >= case["roof"] - 1e-9, "rounded cost below the roof")
        if "e2_exact" in case:
            exact = max(exact, abs(by[2]["e_k"] - case["e2_exact"]),
                        abs(case["rounded_cost"] - case["rounded_cost_exact"]))
            closest = max(closest, abs(by[2]["closest_mixture"] - 1 / (n - 1)))
        label = case["label"]
        if label == "bo-gap minimiser":
            if n not in (2, 3, 4, 7, 8, 15, 16):
                continue
            name = names[label]
        elif label.startswith("level state"):
            name = f"level state of {TEX[case['cost']]} at {vec(case['target'])}"
        else:
            name = "circular pair, split into " + ("condensates" if "condensates" in label.split("split")[1] else "cats")

        def cell(k, key):
            return f"{abs(by[k][key]):.4f}" if k in by else "–"
        roof = "–" if case.get("roof") is None else f"{case['roof']:.4f}"
        table.append(f"| {name}, {n} | {cell(2, 'e_k')} | {cell(2, 'closest_mixture')} | {cell(3, 'e_k')} |"
                     f" {cell(3, 'closest_mixture')} | {by[2]['sharp']:.4f} | {case['rounded_cost']:.4f} | {roof} |")
    need(exact < 1e-9 and closest < 1e-6, "closed forms of Statement 5(b)")
    text = [
        "integration by Gauss–Legendre nodes in the height, 96 of them, times equally spaced phases, repeated"
        f" with 160; no error or cost moved by more than {power(refine)}",
        f"The law has mass one to {power(mass)} and the prescribed mean to {power(mean)} in all {len(data['cases'])} cases.",
        f"For even $N$ up to 16 the values of $e_2$ and of the rounded cost agree with Statement 5(b) to {power(exact)},"
        f" and $d_2$ with $1/(N-1)$ to {power(closest)}.",
    ]
    return table, text


def main():
    lt, ln = levels_part(json.loads((RUN / "levels.json").read_text()))
    rt, rn = rounding_part(json.loads((RUN / "rounding.json").read_text()))
    if "--check" in sys.argv[1:]:
        node = NODE.read_text()
        missing = [x for x in lt + ln + rt + rn if x not in node]
        for x in missing:
            print("NOT IN THE NODE:", x)
        if "{{" in node:
            missing.append("placeholder")
            print("a placeholder is left")
        print("checked", len(lt + ln + rt + rn), "fragments, missing", len(missing))
        sys.exit(bool(missing))
    out = ["<!-- written by src/qubit/bosons/tables.py from levels.json and rounding.json -->", ""]
    out += lt + [""] + ln + [""] + rt + [""] + rn + [""]
    (RUN / "tables.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
