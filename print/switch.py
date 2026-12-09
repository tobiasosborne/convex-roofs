#!/usr/bin/env python3
"""The switch: the .tex sources become house Markdown (print/SWITCH.md says when and by whom).

    .venv/bin/python print/switch.py          what it would do; changes nothing in the sources
    .venv/bin/python print/switch.py --go     do it (in a clean checkout; nothing is committed)

1. Convert every source (print/tex2md --all, which must give 0 errors) and keep the result.
2. Write each converted file where its .tex was: dictionary.md, summary/summary.md, plan/plan.md,
   overview/overview.md, nodes/<id>.md; a companion note nodes/<id>.md (beside nodes/<id>.tex)
   becomes nodes/<id>-note.md. `source:` in each front matter names the new file.
3. Remove (git rm) the .tex sources written in 2, the LaTeX frame nodes/main.tex and
   nodes/macros.tex (the macros are print/macros.js), and the PDFs LaTeX made of them
   (dictionary.pdf, nodes/main.pdf, summary/summary.pdf, plan/plan.pdf, overview/overview.pdf);
   the PDFs are print/out/ now. The two survey reports in explore/ keep their .tex and PDF.
4. Change the text of CLAUDE.md, nodes/WORKER.md and reviews/REVIEWER.md (TEXT below; each
   passage must be found as written, or nothing is changed).
5. Convert again, now from the Markdown, and compare with step 1, file for file, with the
   `source:` lines left out: they must be the same.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BUILD = REPO / "print" / "build" / "md"

DOCS = {"dictionary.md": "dictionary.tex", "summary.md": "summary/summary.tex",
        "plan.md": "plan/plan.tex", "overview.md": "overview/overview.tex"}
LATEX_ONLY = ["nodes/main.tex", "nodes/macros.tex", "dictionary.pdf", "nodes/main.pdf",
              "summary/summary.pdf", "plan/plan.pdf", "overview/overview.pdf"]

WORKER_FORMAT = '''## Theory node format (`nodes/<id>.md`, the house Markdown of `print/FORMAT.md`)

```
---
id: "<id>"
title: "<title>"
status: "draft"
depends: "<node ids as [xx-id]{.node}, dictionary entries, refs with thm/eq numbers>"
---

::: {.hyp #H1}
<named assumption>
:::

::: {.statement title="<short title>"}
... precise statement, all constants and their dependences explicit ...
:::

::: proof
::: {.step #s1}
Claim.

::: pf
Justification naming earlier steps / nodes / dictionary entries / refs.
:::
:::

::: {.step .qed}
::: pf
...
:::
:::
:::

::: remark
What is NOT established; the closest prior result; where the session differs.
:::
```
Maths is TeX: `$...$` inline, `$$ ... $$` displayed, `$$ ... $$ {#eq-name}` numbered and cited as
`@eq-name`. The shared macros are `print/macros.js`; a macro you cannot avoid goes in your front
matter under `macros:`, its name prefixed by your node id letters. Test that it builds:
`bin/roofs-pdf nodes --tolerant` (each node is in `print/out/nodes-<family>.pdf`, by ID prefix).

'''

# (file, old, new): each old passage must occur exactly once; then the global renames
TEXT = [
    ("CLAUDE.md",
     "| `nodes/<id>.tex` | Theory nodes: statement and structured proof (macros in `nodes/macros.tex`, compiled by `nodes/main.tex`). |\n"
     "| `nodes/<id>.md` | Code, numerical and research nodes: what was built or found, how it was checked, the numbers, what is unresolved. |",
     "| `nodes/<id>.md` | Nodes. Theory nodes: statement and structured proof, in the house Markdown of `print/FORMAT.md` (maths macros in `print/macros.js`); a theory node's companion note is `nodes/<id>-note.md`. Code, numerical and research nodes: what was built or found, how it was checked, the numbers, what is unresolved. |"),
    ("CLAUDE.md",
     "Being built (`waves/typeset-01.md`); until the advisor makes the switch, the `.tex` files remain the sources and keep the plain style. |",
     "Since the switch (`print/SWITCH.md`) every source is house Markdown (`print/FORMAT.md`). `bin/roofs-pdf --all` builds the PDFs into `print/out/`; `bin/roofs-check` checks the pipeline (`print/README.md`). |"),
    ("CLAUDE.md",
     "PDFs of `dictionary.tex`,\n`nodes/main.tex` and `summary/summary.tex` are committed alongside their sources.",
     "The PDFs in\n`print/out/` (`bin/roofs-pdf --all`) are committed alongside their sources."),
    ("nodes/WORKER.md", "`dictionary.tex` (or `dictionary.pdf`)", "`dictionary.md` (or `print/out/dictionary.pdf`)"),
    ("nodes/WORKER.md", "`nodes/<id>.tex` or `nodes/<id>.md`, `src/<id>/`", "`nodes/<id>.md`, `src/<id>/`"),
    ("nodes/WORKER.md", "- **Theory nodes** (`nodes/<id>.tex`): hierarchical", "- **Theory nodes** (`nodes/<id>.md`): hierarchical"),
    ("nodes/WORKER.md", "hypothesis `\\hyp{H1}{...}`.", "hypothesis (`::: {.hyp #H1}`)."),
    ("nodes/WORKER.md", "- LaTeX: `pdflatex`. PDFs: `pdftotext`.",
     "- The PDF of the nodes: `bin/roofs-pdf nodes` (`print/README.md`). Reading PDFs: `pdftotext`."),
    ("nodes/WORKER.md", re.compile(r"## Theory node format \(`nodes/<id>\.tex`.*?(?=## Code, numerical)", re.S), WORKER_FORMAT),
    ("reviews/REVIEWER.md", "the node file (`nodes/<id>.tex` or\n`nodes/<id>.md`), its code", "the node file\n(`nodes/<id>.md`), its code"),
]
RENAMES = [("`dictionary.tex`", "`dictionary.md`"), ("`summary/summary.tex`", "`summary/summary.md`"),
           ("`plan/plan.tex`", "`plan/plan.md`")]
TEXT_FILES = ["CLAUDE.md", "nodes/WORKER.md", "reviews/REVIEWER.md"]


def sh(*cmd: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=REPO, text=True, capture_output=True, check=check)


def convert() -> dict[str, str]:
    r = sh(str(REPO / "print/tex2md"), "--all", check=False)
    if r.returncode:
        sys.exit(f"✗ print/tex2md --all failed:\n{r.stderr[-2000:]}")
    return {str(p.relative_to(BUILD)): p.read_text() for p in sorted(BUILD.rglob("*")) if p.is_file()}


def without_source(text: str) -> str:
    return re.sub(r'^source: .*\n', '', text, flags=re.M)


def set_source(text: str, rel: str) -> str:
    return re.sub(r'^source: .*$', f'source: "{rel}"', text, count=1, flags=re.M)


def plan(built: dict[str, str]) -> tuple[list[tuple[str, str]], list[str]]:
    """(build file, new source) pairs, and the files to remove."""
    writes, removes = [], []
    for out, tex in DOCS.items():
        if (REPO / tex).exists() and out in built:
            writes.append((out, tex[:-4] + ".md"))
            removes.append(tex)
    for tex in sorted((REPO / "nodes").glob("*.tex")):
        nid = tex.stem
        if tex.name in ("main.tex", "macros.tex"):
            continue
        if f"nodes/{nid}.md" not in built:
            sys.exit(f"✗ nodes/{tex.name} has no converted file in print/build/md/nodes/")
        if (REPO / "nodes" / f"{nid}.md").exists():
            # the companion note (print/FORMAT.md, deviation 7) moves aside first
            writes.append((f"nodes/{nid}-note.md", f"nodes/{nid}-note.md"))
            removes.append(f"nodes/{nid}.md")
        writes.append((f"nodes/{nid}.md", f"nodes/{nid}.md"))
        removes.append(f"nodes/{nid}.tex")
    removes += [f for f in LATEX_ONLY if (REPO / f).exists()]
    return writes, removes


def text_changes() -> dict[str, str]:
    """The new text of each file, or exit naming the passage not found."""
    new = {f: (REPO / f).read_text() for f in TEXT_FILES}
    missing = []
    for f, old, rep in TEXT:
        if isinstance(old, re.Pattern):
            n = len(old.findall(new[f]))
            if n == 1:
                new[f] = old.sub(lambda _m: rep, new[f])
        else:
            n = new[f].count(old)
            if n == 1:
                new[f] = new[f].replace(old, rep)
        if n != 1:
            missing.append(f"{f}: found {n} times (want 1): {getattr(old, 'pattern', old)[:90]!r}")
    if missing:
        sys.exit("✗ the text changes do not apply; adjust TEXT in print/switch.py:\n  " + "\n  ".join(missing))
    for f in TEXT_FILES:
        for a, b in RENAMES:
            new[f] = new[f].replace(a, b)
    return new


def main(argv: list[str]) -> int:
    go = "--go" in argv
    if go:
        dirty = sh("git", "status", "--porcelain", "--", "dictionary.tex", "summary", "plan", "overview",
                   "nodes", *TEXT_FILES).stdout.strip()
        if dirty:
            sys.exit(f"✗ uncommitted changes in the sources; commit or set them aside first:\n{dirty}")
    built = convert()
    writes, removes = plan(built)
    new_text = text_changes()
    print(f"switch: {len(writes)} Markdown sources to write, {len(removes)} files to remove, "
          f"{len(TEXT_FILES)} files of text to change")
    for b, dest in writes:
        print(f"  write  {dest}   (from print/build/md/{b})")
    for f in removes:
        print(f"  remove {f}")
    for f in TEXT_FILES:
        print(f"  text   {f}")
    if not go:
        print("(nothing changed; --go does it)")
        return 0
    for f in removes:
        sh("git", "rm", "-q", "--", f)
    for b, dest in writes:
        (REPO / dest).write_text(set_source(built[b], dest))
    for f, t in new_text.items():
        (REPO / f).write_text(t)
    sh("git", "add", "--", *[d for _, d in writes])
    # 5: the Markdown, converted again, gives what the .tex gave
    again = convert()
    diff = [k for k in sorted(set(built) | set(again))
            if without_source(built.get(k, "")) != without_source(again.get(k, ""))]
    if diff:
        print(f"✗ {len(diff)} file(s) of print/build/md/ differ after the switch: {', '.join(diff[:10])}")
        return 1
    print(f"switch: done. print/build/md/ is the same as before, {len(again)} files (source: lines aside). "
          "Next: print/SWITCH.md §7.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
