"""Do the four columns cite real statements and do the example heights match the core run?
Run at the repo root: bin/light -- .venv/bin/python -I test/rebit/rb-table/check_rb_table.py
"""
import cmath
import csv
import json
import math
import re
import subprocess
from functools import cache
from hashlib import sha256
from itertools import pairwise
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
NODE = ROOT / "nodes/rb-table.md"
CORE = ROOT / "runs/rebit/core/roof.csv"
REPORT = ROOT / "runs/rebit/rb-table/check.json"
COMMAND = "bin/light -- .venv/bin/python -I test/rebit/rb-table/check_rb_table.py"

COLUMNS = ["Question", "Geometry", "Matrices", "Certificates", "Bosons"]
EXAMPLES = {
    r"$\cos^2\theta$": "sq",
    r"$\cos 3\theta$": "c3",
    r"$\cos 4\theta$": "c4",
    "Entropy of $Z$": "ent",
}
# (radius, angular index in the core run's 48-point circle, printed state)
POINTS = [
    (0.0, 0, "$m=0$"),
    (0.9, 4, r"$m=0.9e^{i\pi/6}$"),
    (1.0, 6, r"$m=e^{i\pi/4}$"),
]
FORMULA_TOL = 1e-12
PRINT_TOL = 0.5e-6
COORD_TOL = 1e-14


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cells(line):
    # A bar inside maths, a code span or a backslash escape is not a column break.
    tokens = re.finditer(r"\$[^$]*\$|`[^`]*`|\\.|(\|)", line)
    bars = [token.start() for token in tokens if token[1]]
    return [line[left + 1:right].strip() for left, right in pairwise(bars)]


@cache
def statement_ids(node):
    path = ROOT / "nodes" / f"{node}.md"
    require(path.is_file(), f"missing cited node {node}")
    result = set()
    for header in re.findall(r"^:::\s+\{\.statement\b([^\n]*)\}", path.read_text(), re.M):
        attrs = dict(re.findall(r'\b(number|title)="([^"]+)"', header))
        numbered_title = re.match(r"(\d+(?:\.\d+)*)\.\s", attrs.get("title", ""))
        if "number" in attrs:
            result.add(attrs["number"])
        elif numbered_title:
            result.add(numbered_title[1])
    return result


def review_statuses():
    result = {}
    for line in (ROOT / "dag.md").read_text().splitlines():
        if line.startswith("| rb-"):
            node, _, _, status, _, _ = cells(line)
            result[node] = status.lower().startswith("accepted") or "**accepted**" in status.lower()
    return result


def check_table(document):
    rows = [cells(line) for line in document.splitlines() if line.startswith("|")]
    require(rows and rows[0] == COLUMNS, "missing four-column table header")
    require(len(rows) >= 3 and all(re.fullmatch(r":?-+:?", s) for s in rows[1]),
            "missing table separator")
    status = review_statuses()
    count = 0
    open_cells = []
    pending = []
    examples = {}
    seen = set()
    for row in rows[2:]:
        require(len(row) == len(COLUMNS), f"wrong column count in {row[:1]}")
        label = row[0]
        require(label and label not in seen, f"repeated or blank row label {label!r}")
        seen.add(label)
        for column, cell in zip(COLUMNS[1:], row[1:], strict=True):
            where = f"{label} / {column}"
            if cell == "open":
                open_cells.append(where)
                continue
            refs = re.findall(
                r"\[([a-z0-9-]+)\]\{\.node\}, Statement (\d+(?:\.\d+)*)"
                r"(?=\.(?:\s|$)| \(not yet reviewed\)\.)", cell,
            )
            require(refs and len(refs) == cell.count("{.node}") == cell.count("Statement "),
                    f"{where}: every citation needs a node and a single statement number")
            drafts = set()
            for node, number in refs:
                require(number in statement_ids(node), f"{where}: missing {node}, Statement {number}")
                require(node in status, f"{where}: no DAG status for {node}")
                if not status[node]:
                    drafts.add(node)
            require(bool(drafts) == ("not yet reviewed" in cell), f"{where}: stale review label")
            if drafts:
                pending.append(where)
            count += len(refs)
        if label in EXAMPLES:
            match = re.search(r"Heights (\$-?[\d.]+\$(?:, \$-?[\d.]+\$){2})\.", row[1])
            require(match is not None, f"{label}: expected three printed heights in Geometry")
            examples[EXAMPLES[label]] = [float(s.strip("$")) for s in match[1].split(", ")]
    require(examples.keys() == set(EXAMPLES.values()), "missing example row")
    require({"What the roof is", "Where the weight sits", "On the sphere"} <= seen, "missing topic")
    point_names = [name for _, _, name in POINTS]
    require(f"at {point_names[0]}, {point_names[1]} and {point_names[2]}, in that order" in document,
            "printed sample points differ from the checked coordinates")
    return examples, {"rows": len(seen), "columns": COLUMNS[1:], "citations": count,
                      "open_cells": open_cells, "not_yet_reviewed_cells": pending}


def closed_roof(cost, mean):
    if cost == "sq":
        return mean.real ** 2
    if cost == "ent":
        x = mean.imag
        p = x * x / (2 * (1 + math.sqrt(1 - x * x)))
        return 0.0 if p == 0 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    k = {"c3": 3, "c4": 4}[cost]
    projections = [(mean * cmath.rect(1, -math.tau * j / k)).real for j in range(k)]
    t = max(math.cos(math.pi / k), *projections)
    return math.cos(k * math.acos(min(1.0, t)))


def check_heights(examples):
    with CORE.open(newline="") as stream:
        core = {}
        for row in csv.DictReader(stream):
            key = row["cost"], float(row["r"]), int(row["j"])
            require(key not in core, f"duplicate row in roof.csv: {key}")
            core[key] = row
    checks = []
    for cost, printed in examples.items():
        for (r, j, name), height in zip(POINTS, printed, strict=True):
            row = core[cost, r, j]
            mean = cmath.rect(r, math.tau * j / 48)
            stored_mean = complex(float(row["re_m"]), float(row["im_m"]))
            require(abs(stored_mean - mean) <= COORD_TOL, f"{cost}, {name}: wrong core coordinates")
            formula = closed_roof(cost, mean)
            value = float(row["roof"])
            formula_error = abs(formula - value)
            printed_error = abs(height - value)
            require(formula_error <= FORMULA_TOL, f"{cost}, {name}: closed roof differs by {formula_error}")
            require(printed_error <= PRINT_TOL, f"{cost}, {name}: printed roof differs by {printed_error}")
            checks.append({"cost": cost, "r": r, "j": j, "z": mean.real, "x": mean.imag,
                           "printed": height, "core": value, "formula": formula,
                           "formula_error": formula_error, "printed_error": printed_error})
    return checks


def main():
    examples, table = check_table(NODE.read_text())
    checks = check_heights(examples)
    largest = max(check["formula_error"] for check in checks)
    report = {
        "result": "pass", "command": COMMAND,
        "checkout_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "sha256": {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest()
                   for p in (NODE, Path(__file__).resolve(), CORE)},
        "table": table, "seed": None, "angular_grid_size": 48,
        "absolute_tolerance": {"coordinates": COORD_TOL, "formula": FORMULA_TOL, "printed": PRINT_TOL},
        "max_formula_error": largest,
        "max_printed_error": max(check["printed_error"] for check in checks),
        "comparisons": checks,
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(f"PASS: {table['rows']} rows, {table['citations']} citations, {len(checks)} roof values. "
          f"Largest unrounded difference {largest:.3g}.")


if __name__ == "__main__":
    main()
