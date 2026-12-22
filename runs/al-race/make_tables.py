"""Tables for nodes/al-race.md from the run records (no computation beyond summaries).
Command: .venv/bin/python runs/al-race/make_tables.py [TAG]   (TAG default -v1)
Reads runs/al-race/race<TAG>-d<d>.jsonl, floors-d<d>.jsonl, growth.jsonl, upper.jsonl.
Writes runs/al-race/tables.md.
"""
import json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = sys.argv[1] if len(sys.argv) > 1 else "-v2"
DS = (3, 5, 10, 20)


def rows(path):
    p = os.path.join(HERE, path)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


race = {d: rows(f"race{TAG}-d{d}.jsonl") for d in DS}
# merge long ray-chart runs (a larger proved L replaces the raced one, and is marked)
for c in rows("chart-long.jsonl"):
    for r in race.get(c["d"], []):
        if r["name"] == c["name"] and c["L"] > r.get("L", 0.0):
            r["L"], r["by"], r["gap"] = c["L"], f"chart_bnb ({c['time']:.0f} s)", c["U"] - c["L"]
            g = c["U"] - c["L"]
            r["gold"] = g <= 0.05 or g <= 0.02 * c["U"]
            r["silver"] = g <= 0.2 or g <= 0.1 * c["U"]
            r.setdefault("members", {})["chart_bnb (long)"] = c["L"]
            r.setdefault("times", {})["chart_bnb (long)"] = c["time"]
flo = {d: {r["name"]: r for r in rows(f"floors-d{d}.jsonl")} for d in DS}
# the optimised logarithmic product test, computed after the race (runs/al-race/logprod.jsonl)
for c in rows("logprod.jsonl"):
    for r in race.get(c["d"], []):
        if r["name"] == c["name"] and "members" in r:
            r["members"]["log_product"] = c["value"]
            r.setdefault("times", {})["log_product"] = c["time"]
            if c["value"] > r.get("L", 0.0):
                r["L"], r["by"] = c["value"], "log_product"
                if r.get("U") is not None:
                    g = r["U"] - r["L"]; r["gap"] = g
                    r["gold"] = g <= 0.05 or g <= 0.02 * r["U"]
                    r["silver"] = g <= 0.2 or g <= 0.1 * r["U"]
# the polynomial floor of al-lower Statement 16, run after the race (runs/al-race/moments.jsonl)
for c in rows("moments.jsonl"):
    if "L" not in c:
        continue
    for r in race.get(c["d"], []):
        if r["name"] == c["name"] and "members" in r:
            r["members"]["moment_floor"] = max(c["L"], r["members"].get("moment_floor", 0.0))
            r.setdefault("times", {})["moment_floor"] = r["times"].get("moment_floor", 0.0) + c["time"]
            if c["L"] > r.get("L", 0.0):
                r["L"], r["by"] = c["L"], f"moment_floor (degree {c['degree']})"
                if r.get("U") is not None:
                    g = r["U"] - r["L"]; r["gap"] = g
                    r["gold"] = g <= 0.05 or g <= 0.02 * r["U"]
                    r["silver"] = g <= 0.2 or g <= 0.1 * r["U"]
# the rank-16 plan of bound 11 at d = 5, 10, left out of round 2 (runs/al-race/run_rank16.py)
for c in rows("rank16.jsonl"):
    for r in race.get(c["d"], []):
        if r["name"] == c["name"]:
            r["members"]["copies_floor"] = max(c["L"], r["members"].get("copies_floor", 0.0))
            r["times"]["copies_floor"] = c["time"]
            r["heavy"] = dict(r.get("heavy") or {}, copies_floor=dict(c["record"], config=c["config"]))
            if c["L"] > r["L"]:
                r["L"], r["by"] = c["L"], "copies_floor"
# lower ends of the stored certificates (runs/al-race/replay/), where they improve the race by more than rounding
for c in rows("replay.jsonl"):
    for r in race[20]:
        if r["name"] == c["name"] and c["L"] > r["L"] + 1e-5:
            r["L"], r["by"] = c["L"], f"{c['by']} (stored)"
            r["members"][c["by"]] = max(c["L"], r["members"].get(c["by"], 0.0))
# reruns of the race with the polynomial floor per presolve block (race-v1b-d*.jsonl):
# a rerun record replaces the first-pass record when its L is higher
for d in DS:
    for c in rows(f"race-v1b-d{d}.jsonl"):
        if "L" not in c:
            continue
        for i, r in enumerate(race[d]):
            if r["name"] == c["name"] and c["L"] > r.get("L", 0.0):
                c["by"] = f"{c['by']} (rerun)"
                race[d][i] = c
# the lowest checked upper endpoint: larger al-fast runs (upper-rows.jsonl) replace the suite's U
best_up = {}
for r in rows("upper-rows.jsonl"):
    if "U" in r and r["U"] < best_up.get(r["name"], (float("inf"),))[0]:
        best_up[r["name"]] = (r["U"], f"al-fast m={r['m']}")
for r in rows("upper-adaptive.jsonl"):      # al-fast round 2, adaptive atoms, checked here
    if r.get("U") is not None and r["U"] < best_up.get(r["name"], (float("inf"),))[0]:
        best_up[r["name"]] = (r["U"], "al-fast round 2 (adaptive)")
for r in rows("transport.jsonl"):           # al-lower Statement 13, evaluated column by column
    if r["U_transport"] < best_up.get(r["name"], (float("inf"),))[0]:
        best_up[r["name"]] = (r["U_transport"], "transported preparation")
for r in rows("replay.jsonl"):              # ensembles kept in runs/al-race/replay/, rerun for the review
    if "atoms" in r["upper"] and r["U"] < best_up.get(r["name"], (float("inf"),))[0]:
        best_up[r["name"]] = (r["U"], "stored ensemble")
for c in rows("rank16.jsonl"):
    if c["U"] < best_up.get(c["name"], (float("inf"),))[0]:
        best_up[c["name"]] = (c["U"], "stored ensemble")
for d in DS:
    for r in race[d]:
        if r["name"] in best_up and r.get("U") is not None and best_up[r["name"]][0] < r["U"]:
            r["U_default"] = r["U"]
            r["U"], r["U_from"] = best_up[r["name"]][0], best_up[r["name"]][1]
            if "L" in r:
                g = r["U"] - r["L"]
                r["gap"] = g
                r["gold"] = g <= 0.05 or g <= 0.02 * r["U"]
                r["silver"] = g <= 0.2 or g <= 0.1 * r["U"]
        if "L" in r and r.get("U") is not None:      # the grade of the merged interval
            g = r["gap"] = r["U"] - r["L"]
            r["gold"], r["silver"] = g <= 0.05 or g <= 0.02 * r["U"], g <= 0.2 or g <= 0.1 * r["U"]
# validation after every merge: L never above the (lowest checked) U nor above a known exact value
for d in DS:
    for r in race[d]:
        if "L" in r and r.get("U") is not None and r["L"] > r["U"] + 1e-9:
            raise SystemExit(f"violation after merge: {r['name']} L {r['L']} > U {r['U']}")
        if "L" in r and r.get("exact") is not None and r["L"] > r["exact"] + 1e-9:
            raise SystemExit(f"violation after merge: {r['name']} L {r['L']} > exact {r['exact']}")
out = []
P = out.append


import math


def f(x, n=4):
    return "–" if x is None else f"{x:.{n}f}"


def fL(x, n=4):          # lower endpoints rounded down for display
    return "–" if x is None else f"{math.floor(x * 10**n) / 10**n:.{n}f}"


def fU(x, n=4):          # upper endpoints rounded up for display
    return "–" if x is None else f"{math.ceil(x * 10**n) / 10**n:.{n}f}"


# 1. per instance
P("## Raced interval per instance\n")
P("`U*`: a lower checked upper endpoint than the suite's default al-fast run: a larger al-fast run "
  "(runs/al-race/upper-rows.jsonl) or, for the perturbed symmetric states, the transported "
  "preparation of al-lower Statement 13 (runs/al-race/transport.jsonl). "
  "`U†`: from al-fast round 2 with the adaptive number of atoms, capped at 10 minutes "
  "(runs/al-race/upper-adaptive.jsonl). `U§`: from the ensemble rerun for the first review and kept in "
  "runs/al-race/replay/ (random-d5-r16 and random-d10-r16: rerun, not kept). `U‡`: the prover's twirled preparation for a pure state "
  "with white noise (nodes/al-copies.md, after Statement 9). shared-d20-r400 takes U from the "
  "coder's stored 59-minute run, checked here (runs/al-race/check_shared.py).\n")
for d in DS:
    if not race[d]:
        continue
    P(f"\n### d = {d}\n")
    P("| Instance | Rank | L | U | Exact | Gap | Grade | L from | Best floor (family) |")
    P("|---|---:|---:|---:|---:|---:|:-:|---|---|")
    for r in race[d]:
        if r.get("violations"):
            raise SystemExit(f"violation in {r['name']}: {r['violations']}")
        U, L = r.get("U"), r.get("L")
        grade = "gold" if r.get("gold") else ("silver" if r.get("silver") else "–")
        fl = flo[d].get(r["name"], {})
        fams = {k: v for k, v in fl.items() if k in ("neglog_q", "smin_q", "line_q", "tau_quad",
                                                     "topk_1", "topk_2", "topk_4")
                or k.startswith("tau_quad[")}
        bf = min(fams.items(), key=lambda kv: kv[1]) if fams else None
        src = r.get("U_source") or "upper"
        uf = r.get("U_from", "")
        mark = ("†" if uf.startswith("al-fast round 2") else "§" if uf == "stored ensemble" else "*") if uf else ("‡" if src.startswith("twirled") else "")
        P(f"| {r['name']} | {r.get('rank')} | {fL(L)} | {fU(U)}{mark} | {f(r.get('exact'))} | "
          f"{f(r.get('gap'))} | {grade} | {r.get('by')} | "
          + (f"{bf[1]:.4f} ({bf[0]})" if bf else "–") + " |")

# 1a. the al-copies members inside the race
P("\n## The al-copies members in the race (validated in double precision)\n")
P("Per instance where a member ran: its proved value and seconds; the copies floor's degree, copies, "
  "node rule and loss at the atoms. Members stop once the instance is gold. "
  "On random-d20-r8 and -r16 the value is that of the stored field, the other entries are those of the race.\n")
P("| Instance | Rank | U | copies_floor | degree / N / nodes | atom loss | s | cubic_floor | s | rankone | s |")
P("|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|")
for d in DS:
    for r in race[d]:
        m, t = r.get("members", {}), r.get("times", {})
        if not any(k in m for k in ("copies_floor", "cubic_floor", "rankone")):
            continue
        cf = (r.get("heavy") or {}).get("copies_floor") or \
            ((r.get("record") or {}) if str(r.get("by")).startswith("copies_floor") else {})
        cfg = cf.get("config") or {}
        cell = (f"{cfg.get('degree')} / {cf.get('best_level')} / {cfg.get('nodes')}" if cfg else "–")
        P(f"| {r['name']} | {r.get('rank')} | {fU(r.get('U'))} | {fL(m.get('copies_floor'))} | {cell} | "
          f"{f(cf.get('atom_loss'))} | {t.get('copies_floor', 0):.0f} | {fL(m.get('cubic_floor'))} | "
          f"{t.get('cubic_floor', 0):.0f} | {fL(m.get('rankone'))} | {t.get('rankone', 0):.0f} |")

# 1a'. upper endpoints recomputed with al-fast round 2
ua = rows("upper-adaptive.jsonl")
if ua:
    P("\n## Upper endpoints recomputed with al-fast round 2 (adaptive atoms, 10-minute cap)\n")
    P("| Instance | Rank | U before | U adaptive (checked) | Atoms | Seconds | Used |")
    P("|---|---:|---:|---:|---:|---:|:-:|")
    first = {}
    for r in rows("upper.jsonl"):
        if "U" in r:
            first[r["name"]] = r["U"]
    for r in ua:
        b0 = first.get(r["name"])
        P(f"| {r['name']} | {r.get('rank')} | {fU(b0)} | {fU(r.get('U'))} | {r.get('num_atoms', '–')} | "
          f"{r['wall_s']:.0f} | {'yes' if r.get('U') is not None and (b0 is None or r['U'] < b0) else 'no'} |")

# 1b. the logarithmic product test against its ceiling
caps = {r["name"]: r["cap"] for r in rows("caps.jsonl")}
P("\n## Logarithmic product test against its ceiling (random, noise, thermal)\n")
P("Ceiling: the prover's explicit D(rho || (1-p) rho + p I/n) >= the PPT relative entropy >= "
  "every value of the family T = I - Y^Gamma (reviews/al-lower-F.md).\n")
P("| Instance | log_product (ours, optimised Y) | prover_roof | Ceiling | U |")
P("|---|---:|---:|---:|---:|")
for d in DS:
    for r in race[d]:
        if r["cls"] in ("random", "noise", "thermal") and "members" in r:
            m = r["members"]
            P(f"| {r['name']} | {fL(m.get('log_product'))} | {fL(m.get('prover_roof'))} | "
              f"{fU(caps.get(r['name']))} | {fU(r.get('U'))} |")

# 2. gold / silver counts, and what they rest on
COPIES = ("copies_floor", "cubic_floor", "rankone")          # members from nodes/al-copies.md
v1 = {r["name"]: r.get("members", {}) for d in DS for tag in ("-v1", "-v1b") for r in rows(f"race{tag}-d{d}.jsonl")}
alone = {}                                                   # lowest U that does not use al-copies
for r in rows("upper.jsonl") + rows("upper-rows.jsonl") + rows("upper-adaptive.jsonl") + rows("rank16.jsonl"):
    if r.get("U") is not None:
        alone[r["name"]] = min(alone.get(r["name"], float("inf")), r["U"])
for r in rows("transport.jsonl"):
    alone[r["name"]] = min(alone.get(r["name"], float("inf")), r["U_transport"])
for r in rows("replay.jsonl"):
    alone[r["name"]] = min(alone.get(r["name"], float("inf")), r["U"])


def grades(L, U):
    g = U - L
    return g <= 0.05 or g <= 0.02 * U, g <= 0.2 or g <= 0.1 * U


P("\n## Gold and silver counts\n")
P("| d | Instances | Gold | Silver or better | Violations | Gold with `L = 0` | Silver or better with `L = 0` | "
  "Gold without al-copies | Silver or better without al-copies |")
P("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
lists = []
for d in DS:
    rr = race[d]
    if rr:
        zero = {r["name"]: grades(0.0, r["U"]) for r in rr}
        wo = {}
        for r in rr:
            ms = dict(v1.get(r["name"], {}))
            for k, v in r["members"].items():
                ms[k] = max(v, ms.get(k, 0.0))
            wo[r["name"]] = grades(max([0.0] + [v for k, v in ms.items() if k not in COPIES]),
                                   alone.get(r["name"], r["U"]))
        P(f"| {d} | {len(rr)} | {sum(bool(r.get('gold')) for r in rr)} | "
          f"{sum(bool(r.get('silver')) for r in rr)} | {sum(len(r.get('violations', [])) for r in rr)} | "
          f"{sum(g for g, _ in zero.values())} | {sum(q for _, q in zero.values())} | "
          f"{sum(g for g, _ in wo.values())} | {sum(q for _, q in wo.values())} |")
        lists.append(f"d = {d}. Gold with L = 0: {', '.join(n for n, (g, _) in zero.items() if g)}. Silver only, with L = 0: "
                     f"{', '.join(n for n, (g, q) in zero.items() if q and not g) or 'none'}. Grade lower without al-copies: "
                     f"{', '.join(r['name'] for r in rr if wo[r['name']] != (bool(r['gold']), bool(r['silver']))) or 'none'}.")
P("\n## What the counts rest on\n")
P("\n\n".join(lists))



def dif(x):
    return "0" if abs(x) < 5e-6 else f"{x:+.5f}"


# 2b. the replay of the stored rows
rp = rows("replay.jsonl")
if rp:
    P("\n## Replay of the gold and silver rows at d = 20\n")
    P("| Instance | Replayed L | Replayed U | Grade | Table L minus replayed L | Replayed U minus table U | Upper end | Certificate | Seconds | kB |")
    P("|---|---:|---:|:-:|---:|---:|---|---|---:|---:|")
    tab = {r["name"]: r for r in race[20]}
    small = [r["name"] for r in rp if r["name"] not in tab]      # the two files the tests use
    rp = [r for r in rp if r["name"] in tab]
    for n in [r["name"] for r in race[20]]:
        for r in rp:
            if r["name"] == n:
                P(f"| {n} | {fL(r['L'], 5)} | {fU(r['U'], 5)} | {r['grade']} | {dif(tab[n]['L'] - r['L'])} | {dif(r['U'] - tab[n]['U'])} | {r['upper']} | "
                  f"{r['by']} | {r['seconds_upper'] + r['seconds_lower']:.0f} | {r['bytes'] / 1e3:.0f} |")
    graded = [r["name"] for r in race[20] if r["silver"]]
    P(f"\n{len(rp)} rows, {sum(r['bytes'] for r in rp) / 1e6:.1f} MB. Graded rows without a stored file: "
      f"{', '.join(n for n in graded if n not in {r['name'] for r in rp}) or 'none'}. Rows whose replayed grade differs from "
      f"the table's: {', '.join(r['name'] for r in rp if (r['grade'] == 'gold') != bool(tab[r['name']]['gold'])) or 'none'}. "
      f"Also stored, for the tests: {', '.join(small) or 'none'}.")

# 3. per class: Pareto frontier of members (time, value), averaged over the class instances
P("\n## Pareto frontier per class and size\n")
P("Each entry: member, mean value over the class instances, mean seconds. A member is listed "
  "if no other member is both faster on average and higher on average.\n")
P("| Class | d | Frontier (member: mean L / mean s) |")
P("|---|---:|---|")
for d in DS:
    bycls = defaultdict(list)
    for r in race[d]:
        bycls[r["cls"]].append(r)
    for cls, rr in sorted(bycls.items()):
        names = set().union(*[r.get("members", {}).keys() for r in rr])
        stats = []
        for m in names:
            vals = [r["members"].get(m, 0.0) for r in rr]
            ts = [r.get("times", {}).get(m, 0.0) for r in rr]
            stats.append((m, sum(vals) / len(vals), sum(ts) / len(ts)))
        front = [s for s in stats if not any(o[1] > s[1] + 1e-9 and o[2] <= s[2] for o in stats)]
        front.sort(key=lambda s: s[2])
        P(f"| {cls} | {d} | " + "; ".join(f"{m}: {v:.3f} / {t:.2g}" for m, v, t in front) + " |")

# 4. floors by class (mean over instances)
P("\n## Loss at the atoms (floors), mean over each class\n")
fams = ["neglog_q", "line_q", "smin_q", "tau_quad", "tau_quad[16]", "tau_quad[64]",
        "topk_1", "topk_2", "topk_4"]
P("| Class | d | " + " | ".join(fams) + " |")
P("|---|---:|" + "---:|" * len(fams))
for d in DS:
    bycls = defaultdict(list)
    for r in flo[d].values():
        bycls[r["cls"]].append(r)
    for cls, rr in sorted(bycls.items()):
        cells = []
        for k in fams:
            v = [r[k] for r in rr if k in r]
            cells.append(f"{sum(v)/len(v):.3f}" if v else "–")
        P(f"| {cls} | {d} | " + " | ".join(cells) + " |")

# 5. upper check
P("\n## Upper endpoint check\n")
up = rows("upper.jsonl")
P("| d | Runs | Max trace distance of the rebuilt mean to the input | Max allowance added to U (bits) | Max U_recomputed - U_al-fast |")
P("|---:|---:|---:|---:|---:|")
for d in DS:
    u = [r for r in up if r.get("d") == d and "U" in r]
    if u:
        P(f"| {d} | {len(u)} | {max(r['mean_trace_distance'] for r in u):.1e} | "
          f"{max(r['winter_allowance'] for r in u):.1e} | "
          f"{max(abs(r['U_recomputed'] - r['U_alfast']) for r in u):.1e} |")

# 6. growth
g = rows("growth.jsonl")
if g:
    P("\n## Ray-chart branch and bound: boxes to silver and gold (random rank r, d x d)\n")
    P("| d | r | U | L at stop | Gap at stop | Boxes to silver | to gold | to gap 0.01 | to gap 0.001 | Seconds to gold | Seconds |")
    P("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    nr = lambda x: "not reached" if x is None else f"{x}"
    for r in sorted(g, key=lambda r: (r["r"], r["d"], r["time_limit"])):
        P(f"| {r['d']} | {r['r']} | {r['U']:.4f} | {r['L']:.4f} | {r['gap']:.4f} | "
          f"{nr(r['silver_at'])} | {nr(r['gold_at'])} | {nr(r.get('gap01_at'))} | "
          f"{nr(r.get('gap001_at'))} | {'–' if r['gold_t'] is None else format(r['gold_t'], '.1f')} | {r['time']:.0f} |")

# 6b. long ray-chart runs on suite instances
cl = rows("chart-long.jsonl")
if cl:
    P("\n## Long ray-chart runs on suite instances (final code)\n")
    P("| Instance | Rank | L | U | Gap | Grade | Boxes processed | Seconds |")
    P("|---|---:|---:|---:|---:|:-:|---:|---:|")
    for c in cl:
        P(f"| {c['name']} | {c['rank']} | {fL(c['L'])} | {fU(c['U'])} | {c['gap']:.4f} | "
          f"{'gold' if c['gold'] else ('silver' if c['silver'] else '–')} | {c['processed']} | {c['time']:.0f} |")

# 6c. the polynomial floor across the suite
mo = rows("moments.jsonl")
if mo:
    P("\n## Polynomial floor (al-lower Statement 16) across the suite\n")
    P("Per instance with numerical rank <= 32: every degree tried (highest first, stop at gold), "
      "its loss at the atoms (a floor on its gap), the lifted side, the proved L.\n")
    P("| Instance | Rank | Degree | Loss at atoms | Side | L | U | Gap | Grade | Seconds |")
    P("|---|---:|---:|---:|---:|---:|---:|---:|:-:|---:|")
    for c in mo:
        if "L" not in c:
            P(f"| {c['name']} | {c['rank']} | {c['degree']} | – | – | error | {fU(c['U'])} | – | – | {c['time']:.0f} |")
            continue
        grade = "gold" if c["gold"] else ("silver" if c["silver"] else "–")
        if c.get("screened_out"):
            grade = "screened out"
        P(f"| {c['name']} | {c['rank']} | {c['degree']} | {c['atom_loss']:.4f} | {c.get('side') or '–'} | "
          f"{fL(c['L'])} | {fU(c['U'])} | {c['gap']:.4f} | {grade} | {c['time']:.1f} |")

# 7. tree on reduced matrices
mt = rows("mtree.jsonl")
if mt:
    P("\n## Tree on reduced matrices (Statement 11 of al-lower): leaves to silver and gold\n")
    P("| d | r | U | L at stop | Gap at stop | Leaves to silver | to gold | to gap 0.01 | Leaves processed | Seconds |")
    P("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    nr = lambda x: "not reached" if x is None else f"{x}"
    for r in sorted(mt, key=lambda r: (r["d"], r["r"])):
        P(f"| {r['d']} | {r['r']} | {r['U']:.4f} | {r['L']:.4f} | {r['gap']:.4f} | {nr(r['silver_at'])} | "
          f"{nr(r['gold_at'])} | {nr(r['gap01_at'])} | {r['processed']} | {r['time']:.0f} |")

# 8. upper endpoint against the number of starting atoms
ur = rows("upper-rows.jsonl")
if ur:
    P("\n## Upper endpoint against the initial number of atoms (al-fast --m, 500 iterations)\n")
    by = defaultdict(list)
    for r in ur:
        if "U" in r:
            by[r["name"]].append(r)
    P("| Instance | U at default (suite run) | U by initial atoms m (atoms returned) |")
    P("|---|---:|---|")
    base = {r["name"]: r["U"] for r in rows("upper.jsonl") if "U" in r}
    for name, rr in by.items():
        rr.sort(key=lambda r: r["m"])
        P(f"| {name} | {f(base.get(name))} | " + "; ".join(
            f"m={r['m']}: {r['U']:.4f} ({r['num_atoms']}, {r['wall_s']:.0f} s)" for r in rr) + " |")

# 9. near-symmetric sweep
sw = rows("sweep.jsonl")
if sw:
    P("\n## Near-symmetric states at d = 20: interval against the distance eps\n")
    P("| Class | eps | L | U (transported, Statement 13) | U (al-fast) | Gap | Grade | L from |")
    P("|---|---:|---:|---:|---:|---:|:-:|---|")
    for r in sorted(sw, key=lambda r: (r["cls"], r["eps"])):
        P(f"| {r['cls']} | {r['eps']} | {fL(r['L'])} | {fU(r.get('U_transport'))} | {fU(r.get('U_alfast'))} | {r['gap']:.4f} | "
          f"{'gold' if r['gold'] else ('silver' if r['silver'] else '–')} | {r['by']} |")

open(os.path.join(HERE, "tables.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out)[:3000])
