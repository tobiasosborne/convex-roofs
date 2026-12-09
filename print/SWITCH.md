# The switch: from `.tex` sources to house Markdown

Prepared by the typesetting lead on 2026-12-08 (`waves/typeset-01.md`, item 7), completed on
2026-12-09 (`waves/wave-04-tasks/pipe-2.md`, item 10). **Not run on the repository.** The advisor
runs it once, at the start of a session in which no worker is writing. It takes about ten minutes.
Every step is a command to paste from the repository root; one script, `print/switch.py`, does
steps 1–6, and nothing is edited by hand.

## 0 Before

```sh
cd ~/Projects/convex-roofs
git status --short                     # nothing modified or untracked in the sources (switch.py refuses otherwise)
bin/roofs-check --quick                # the converter, renderer and fidelity tests pass
bin/roofs-pdf --all                    # read its failures: each must be a fault of a source (below)
git rev-parse --short HEAD             # write it down: the last commit with .tex sources
```

`bin/roofs-pdf --all` need not pass: the switch carries every source over unchanged, so a fault
of a source (a display too wide even at 85 %, a status that differs from `dag.md`, a hypothesis
cited but not stated) is the same fault before and after, and is mended afterwards in the
Markdown. What must hold is that **the converter gives 0 errors**; `print/switch.py` checks this
first. If it fails, fix the converter (`print/convert/`) and rerun. The converted Markdown is never
corrected by hand before the switch; after it, it is the source and is edited like any other.

## 1–6 Convert, write, remove, change the briefs, check

```sh
.venv/bin/python print/switch.py       # the list of what it will do; changes nothing
.venv/bin/python print/switch.py --go  # does it (about a minute)
```

What `--go` does, in order (the docstring of `print/switch.py` says the same):

1. **Converts** every source (`print/tex2md --all`; 0 errors, or it stops).
2. **Writes** each converted file where its `.tex` was: `dictionary.md`, `summary/summary.md`,
   `plan/plan.md`, `overview/overview.md`, `nodes/<id>.md`. The companion note
   `nodes/sh-reference.md` becomes `nodes/sh-reference-note.md` (its front matter says
   `companion: "sh-reference"`). `source:` in each front matter names the new file.
3. **Removes** (`git rm`) the `.tex` written in 2, `nodes/main.tex`, `nodes/macros.tex` (the
   macros are `print/macros.js`) and the PDFs LaTeX made (`dictionary.pdf`, `nodes/main.pdf`,
   `summary/summary.pdf`, `plan/plan.pdf`, `overview/overview.pdf`): the PDFs are `print/out/`
   now. Kept: the two survey reports `explore/measures-on-cpn*/report.tex` and their PDFs (not
   edited any more, and not part of the printed set), `overview/example-numbers.tex` (see 8).
4. **Changes the text** of `CLAUDE.md` (the table rows of the dictionary, nodes, summary, plan and
   `print/`, and the housekeeping line on PDFs), `nodes/WORKER.md` (the node file is
   `nodes/<id>.md`; the theory-node format becomes the house Markdown skeleton; the PDF is
   `bin/roofs-pdf nodes`) and `reviews/REVIEWER.md` (the node file). Each passage must be found
   exactly as written, or nothing is changed and the script names the passage; then adjust `TEXT`
   in `print/switch.py` and rerun.
5. **Stages** the new Markdown (`git add`).
6. **Checks**: converts again, now from the Markdown, and compares `print/build/md/` with step 1
   file for file, the `source:` lines aside. They must be the same, or it names the files.

## 7 After

```sh
bin/roofs-pdf --all --proof            # reads the Markdown now; the same failures as in step 0, no new one
bin/roofs-check                        # the full check
git add -A dictionary.md summary plan overview nodes print bin CLAUDE.md reviews/REVIEWER.md
git commit -m "Switch: sources are house Markdown; PDFs are built from HTML (print/)"
```

## 8 What stays to do after the switch

- `overview/example.py` writes `overview/example-numbers.tex`, which nothing reads any more: its
  numbers are now the `macros:` block in the front matter of `overview/overview.md`. When the
  example is rerun, the script should write that block instead (a change to `overview/example.py`).
- The converter keeps its name, `print/tex2md`; after the switch it takes the Markdown sources as
  they are (setting `source:`), normalises the plain `.md` nodes of code and research, and still
  converts the two survey reports.
- The council's archived `.tex` files under `council/` and `runs/bo-rate/check.tex` (written by a
  test) are not sources and are left alone.

## Status

2026-12-09: run on a copy of the repository (`scratch/print-switch/repo`, made with `rsync` from
the working tree, the copy's own `.git`; never on the repository). The result is in
`print/REPORT-W4-2.md`, item 10.
