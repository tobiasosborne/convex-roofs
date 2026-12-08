#!/usr/bin/env python3
"""Typeset the project's real documents with the roofs class, from copies, for every direction.

Question: what do the dictionary, the summary, the node collection and the research report look
like in each design direction?

Command (from the repo root):
    bin/light -- .venv/bin/python design/specimens/build_print.py [--direction journal] [--doc dictionary]
Outputs: design/specimens/<direction>/<doc>.pdf, with first-page PNGs in design/specimens/<direction>/png/.
The originals are never edited: each is copied to scratch/design/build/<direction>/<doc>/ and only
its preamble is changed (`adopt` below says exactly how). The same change adopts a document for real.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DESIGN = REPO / "design"
BUILD = REPO / "scratch" / "design" / "build"
LATEX = DESIGN / "bin" / "roofs-latex"
DIRECTIONS = ["journal", "series", "layers"]
OVERFLOW: dict = {}

# Preamble lines that the class supersedes: they are removed. Everything else is kept.
DROP = [
    r"^\\usepackage\[T1\]\{fontenc\}\s*$",
    r"^\\usepackage\[[^]]*\]\{geometry\}\s*$",
    r"^\\usepackage\[[^]]*\]\{hyperref\}\s*$",
    r"^\\definecolor\{inkblue\}.*$",
    r"^\\definecolor\{rust\}.*$",
]


def adopt(src: str, direction: str, page: str, extra: str = "") -> str:
    """Replace the \\documentclass line, drop the superseded packages, add `extra` after the class."""
    head, sep, body = src.partition("\\begin{document}")
    lines = []
    for line in head.splitlines():
        if line.startswith("\\documentclass"):
            lines.append(f"\\documentclass[{page},direction={direction}]{{roofs}}")
            if extra:
                lines.append(extra)
            continue
        if any(re.match(p, line) for p in DROP):
            continue
        lines.append(line)
    head = "\n".join(lines) + "\n"
    # the survey report colours its links: keep its colour names alive in the class's inks
    if "inkblue" in src:
        head += "\\colorlet{inkblue}{roofsCatA}\\colorlet{rust}{roofsCatB}\n"
    return head + sep + body


DOCS = {
    # doc: (source path, files to copy beside it, page, extra preamble, relative macro path fix)
    "dictionary": ("dictionary.tex", ["nodes/macros.tex"], "journal",
                   "\\shorttitle{Dictionary}\\docnumber{CR\\,1}\\volumeline{Version 0}"),
    "summary": ("summary/summary.tex", [], "working",
                "\\shorttitle{Summary of the current state}\\docnumber{CR\\,2}\\volumeline{Version 0}"),
    "nodes": ("nodes/main.tex", ["nodes/macros.tex"], "journal",
              "\\shorttitle{Theory nodes}\\docnumber{CR\\,3}\\volumeline{Specimen}"),
    "report": ("explore/measures-on-cpn/report.tex", [], "working",
               "\\shorttitle{Measures on complex projective space}\\docnumber{CR\\,4}\\volumeline{Survey}"),
}


def build(direction: str, doc: str) -> Path | None:
    src_rel, extras, page, extra = DOCS[doc]
    src = REPO / src_rel
    if not src.exists():
        print(f"skip {doc}: {src_rel} not present")
        return None
    work = BUILD / direction / doc
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    text = src.read_text()
    if doc == "dictionary":
        text = text.replace("\\input{nodes/macros}", "\\input{macros}")
    if doc == "nodes":
        # the node collection has no nodes yet: the typographic specimen node is put in
        text = text.replace("\\bigskip\\noindent No theory node has been written yet.\n", "")
        text = text.replace("% NODES-BEGIN", "% NODES-BEGIN\n\\input{spec-convex}")
        shutil.copy(DESIGN / "specimens" / "src" / "spec-convex.tex", work / "spec-convex.tex")
    for e in extras:
        shutil.copy(REPO / e, work / Path(e).name)
    if doc == "nodes":
        # every node file the collection inputs is staged beside it (read-only copies)
        for f in (REPO / "nodes").glob("*.tex"):
            if f.name not in ("main.tex",) and not (work / f.name).exists():
                shutil.copy(f, work / f.name)
    m = re.search(r"\\title\{[^}]*[Vv]ersion\s*(\d+)", text)
    if m:  # the masthead's version line follows the document, not a fixed string
        extra = re.sub(r"\\volumeline\{[^}]*\}", lambda _: f"\\volumeline{{Version {m.group(1)}}}", extra)
    (work / Path(src_rel).name).write_text(adopt(text, direction, page, extra))
    name = Path(src_rel).name
    log = work / "build.log"
    with log.open("w") as fh:
        r = subprocess.run([str(LATEX), name], cwd=work, stdout=fh, stderr=subprocess.STDOUT)
    pdf = work / (Path(src_rel).stem + ".pdf")
    if r.returncode != 0 or not pdf.exists():
        print(f"FAILED {direction}/{doc}: see {log}")
        return None
    over = [float(m) for m in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", (work / (Path(src_rel).stem + ".log")).read_text(errors="replace"))]
    wide = [w for w in over if w > 2]
    if wide:
        print(f"  {direction}/{doc}: {len(wide)} lines wider than the measure (largest {max(wide):.0f} pt); see OVERFLOW.md")
    OVERFLOW[(direction, doc)] = wide
    out = DESIGN / "specimens" / direction
    (out / "png").mkdir(parents=True, exist_ok=True)
    shutil.copy(pdf, out / f"{doc}.pdf")
    subprocess.run(["pdftoppm", "-r", "110", "-png", "-f", "1", "-l", "3", str(pdf), str(out / "png" / doc)], check=True)
    print(f"ok {direction}/{doc}")
    return out / f"{doc}.pdf"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--direction", action="append")
    ap.add_argument("--doc", action="append")
    a = ap.parse_args()
    fails = 0
    for d in a.direction or DIRECTIONS:
        for doc in a.doc or list(DOCS):
            if build(d, doc) is None and (REPO / DOCS[doc][0]).exists():
                fails += 1
    lines = ["# Lines wider than the measure in the specimens\n",
             "Written by build_print.py. Each number is how far a line or display runs past the text block",
             "(TeX's overfull boxes over 2 pt). These are in the source documents, which were written for a",
             "wider page; the class does not reflow mathematics. To adopt a document for the 4.30 in journal",
             "page, break these displays in the source (DESIGN §12).\n",
             "| direction | document | count | widest (pt) |", "|---|---|---|---|"]
    for (d, doc), w in sorted(OVERFLOW.items()):
        lines.append(f"| {d} | {doc} | {len(w)} | {max(w):.0f} |" if w else f"| {d} | {doc} | 0 | — |")
    (DESIGN / "specimens" / "OVERFLOW.md").write_text("\n".join(lines) + "\n")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
