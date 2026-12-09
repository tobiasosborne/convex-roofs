"""Every number quoted in rebit/paper.md, read from runs/rebit/ (nothing computed anew but maxima and roundings).

Question: which values does the rebit paper quote, and from which file?
Command (repo root): .venv/bin/python -I scratch/rebit-paper/numbers.py > scratch/rebit-paper/numbers.out
"""
import csv, json
import xml.etree.ElementTree as ET
from itertools import combinations
from pathlib import Path

R = Path(__file__).resolve().parents[2] / "runs" / "rebit"

def load(impl):
    with open(R / impl / "roof.csv") as fh:
        return {(r["cost"], r["r"], r["j"]): float(r["roof"]) for r in csv.DictReader(fh)}

print("## 1. Three implementations (runs/rebit/{core,astra,neon}/roof.csv)")
t = {i: load(i) for i in ("core", "astra", "neon")}
worst = 0.0
for a, b in combinations(t, 2):
    common = t[a].keys() & t[b].keys()
    d = max(abs(t[a][k] - t[b][k]) for k in common)
    print(f"  {a}-{b}: {len(common)} common rows, max |diff| = {d:.2g}")
    worst = max(worst, d)
print(f"  worst over pairs: {worst:.2g}")
rows = list(csv.DictReader(open(R / "core" / "roof.csv")))
costs = sorted({r["cost"] for r in rows})
import math
e = max(float(r['err_est']) for r in rows)
up = math.ceil(e / 10 ** math.floor(math.log10(e)) * 10) / 10 * 10 ** math.floor(math.log10(e))
print(f"  core rows: {len(rows)} ({len(rows)//len(costs)} states x {len(costs)} costs); max err_est (bracket): {e:.4g}, rounded up: {up:.2g}")
c = json.load(open(R / "core" / "checks.json"))
print(f"  closed forms: sq {c['closed_sq_max_abs_diff']:.2g}, ent {c['closed_ent_max_abs_diff']:.2g}")
print(f"  two atoms, c3 at 0.35+0.2i: V2 = {c['two_atoms']['c3 m=(0.35+0.2j)']['V2']:.4f}, roof {c['two_atoms']['c3 m=(0.35+0.2j)']['roof']}")

print("\n## 2. Boson gap roof - level (runs/rebit/rb-bosons/levels.json, example_gaps)")
L = json.load(open(R / "rb-bosons" / "levels.json"))
g = {(e["cost"], e["N"]): e["gap"] for e in L["example_gaps"]}
Ns = sorted({n for _, n in g})
print("| Cost | " + " | ".join(f"$N={n}$" for n in Ns) + " |")
print("|:--|" + "--:|" * len(Ns))
names = {"sq": r"$\cos^2\theta$", "c3": r"$\cos3\theta$", "c4": r"$\cos4\theta$", "q4": "quartic", "ent": "entropy"}
for k in ("sq", "c3", "c4", "q4", "ent"):
    print(f"| {names[k]} | " + " | ".join(f"{g[(k, n)]:.4f}" for n in Ns) + " |")
print(f"  widest bracket: {L['maximum_bracket_width']:.2g}; rows: {len(L['levels'])}")
sq0 = {e["N"]: e["level"] for e in L["levels"] if e["cost"] == "sq" and e["r"] == 0.0}
print("  sq level at m=0:", {n: round(v, 6) for n, v in sorted(sq0.items())})

print("\n## 3. Formation levels and Fourier error (runs/rebit/rb-formation/check.json)")
F = json.load(open(R / "rb-formation" / "check.json"))
lv = F["bosons"]["levels"]; tail = F["fourier"]["degrees"]
print(f"  mixed roof F(0.8) = {F['bosons']['mixed_roof']:.6f}")
print("| $N=k$ | $L_N^S$ at $0.8i$ | $L_N^S$ at $i$ | $T_k$ |")
print("|--:|--:|--:|--:|")
for n in ("2", "3", "4", "8", "16", "32", "48"):
    T = tail.get(n, {}).get("tail")
    print(f"| {n} | {lv[n]['mixed']:.5f} | {lv[n]['bell']:.5f} | " + (f"{T:.5f}" if T is not None else "—") + " |")

print("\n## 4. Fig. 3: chords drawn against chords sampled (rebit/figures/tilings.svg, runs/rebit/core/pictures/*.json)")
sampled = sum(len(json.load(open(f))["tiling"]["chords"]) for f in sorted((R / "core" / "pictures").glob("*.json")))
paths = ET.parse(R.parents[1] / "rebit" / "figures" / "tilings.svg").iter("{http://www.w3.org/2000/svg}path")
drawn = sum(q.get("stroke-width") == "0.45" and q.get("stroke-opacity") == "0.9" for q in paths)
print(f"  drawn {drawn} of {sampled} sampled chords: one in {sampled / drawn:.1f}")
