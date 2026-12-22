"""Paste sections of runs/al-race/tables.md into nodes/al-race.md between paired markers
<!-- TABLES:key --> ... <!-- /TABLES:key -->. Rerunnable. Command: .venv/bin/python runs/al-race/fill_report.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
NODE = os.path.join(HERE, "..", "..", "nodes", "al-race.md")
T = open(os.path.join(HERE, "tables.md")).read()


def section(title, sub=None):
    """Text of the '## title' section of tables.md (optionally only its '### sub' part)."""
    m = re.search(r"^## " + re.escape(title) + r".*?$(.*?)(?=^## |\Z)", T, re.S | re.M)
    if not m:
        return "(not yet run)"
    body = m.group(1)
    if sub:
        m2 = re.search(r"^### " + re.escape(sub) + r"\s*$(.*?)(?=^### |\Z)", body, re.S | re.M)
        body = m2.group(1) if m2 else "(not yet run)"
    return body.strip()


def pareto(d):
    body = section("Pareto frontier per class and size").splitlines()
    head = [l for l in body if l.startswith("| Class") or l.startswith("|---")]
    keep = [l for l in body if l.startswith("| ") and f"| {d} |" in l]
    intro = [l for l in body if l and not l.startswith("|")]
    return "\n".join(intro + [""] + head + keep)


KEYS = {
    "pareto20": lambda: pareto(20),
    "counts": lambda: section("Gold and silver counts"),
    "rest": lambda: section("What the counts rest on"),
    "replay": lambda: section("Replay of the gold and silver rows"),
    "copiesrace": lambda: section("The al-copies members in the race"),
    "d20": lambda: section("Raced interval per instance", "d = 20"),
    "growth": lambda: section("Ray-chart branch and bound"),
    "chartlong": lambda: section("Long ray-chart runs"),
    "mtree": lambda: section("Tree on reduced matrices"),
    "moments": lambda: section("Polynomial floor (al-lower Statement 16) across the suite"),
    "rows": lambda: section("Upper endpoint against the initial number of atoms"),
    "logcap": lambda: section("Logarithmic product test against its ceiling"),
    "sweep": lambda: section("Near-symmetric states at d = 20"),
    "floors": lambda: section("Loss at the atoms (floors)"),
}
s = open(NODE).read()
for k, fn in KEYS.items():
    block = f"<!-- TABLES:{k} -->\n\n{fn()}\n\n<!-- /TABLES:{k} -->"
    pat = re.compile(rf"<!-- TABLES:{k} -->.*?<!-- /TABLES:{k} -->", re.S)
    if pat.search(s):
        s = pat.sub(lambda _: block, s)
    else:
        s = s.replace(f"<!-- TABLES:{k} -->", block)
open(NODE, "w").write(s)
print("filled", list(KEYS))
