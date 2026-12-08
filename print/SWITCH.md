# The switch: from `.tex` sources to house Markdown

Prepared by the typesetting lead on 2026-12-08 (`waves/typeset-01.md`, item 7). **Not run.** The
advisor runs it once, at the start of a session in which no worker is writing. It takes about ten
minutes. Every step is a command to paste from the repository root; nothing is edited by hand
except the three text changes of step 6, which are given in full.

DRAFT — the commands below are completed and tested on a copy before the stop; see the line
"Status" at the end.

## 0 Before

```sh
cd ~/Projects/convex-roofs
git status --short                     # no modified or untracked source (.tex / nodes/*.md) may remain
bin/roofs-pdf --all --strict           # converter, renderer, fidelity check and PDFs all pass today
git rev-parse --short HEAD             # write it down: the last commit with .tex sources
```

If the fidelity check fails on any document, stop: fix the converter (`print/convert/`) and rerun.
The converted Markdown is never corrected by hand before the switch; after the switch it is the
source and is edited like any other.

## 1–5 Convert, move, delete

(Filled in below once the converter's final layout is fixed.)

## 6 Text changes

(Filled in below.)

## 7 After

```sh
bin/roofs-pdf --all --strict           # now reads the Markdown sources
git add -A dictionary.md summary plan overview nodes explore print bin CLAUDE.md reviews/REVIEWER.md
git commit -m "Switch: sources are house Markdown; PDFs are built from HTML (print/)"
```

## Status
