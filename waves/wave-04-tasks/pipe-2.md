# Task: typesetting pipeline, phase 2 — robust (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04.md` "Track 2: typesetting"
(binding: the definition of **robust** and the single-file contract), `print/REPORT-W4-1.md` (phase 1: what
works, the phase-2 list), `print/REPORT.md`, `print/PLAN.md`, `print/FORMAT.md`, `print/SWITCH.md`. If your
session lists a `design` skill, load it before changing anything visible.

**First, the faults the first real customer found** (`rebit/summary.md`, built by another delegate):
1. The single-file checker fails "5 `<title>` elements": inlined SVGs keep their own `<title>`. Strip or
   convert them in the renderer (keep an accessible name, e.g. `aria-label`), and make the checker count
   only the `<title>` in `<head>`.
2. A contents list appears whenever a document has ≥ 3 numbered sections; `toc: false` cannot turn it off.
   Make `toc:` in the front matter decide.
3. Figure width: the `width=` hook on a figure does nothing; make `{width=60%}` (or the syntax FORMAT.md
   documents) work in both media.
4. Keep-with-next: a paragraph ending in ":" directly before a display must not be split from it across a
   page; more generally no display starts a page alone after its lead-in line (rebit summary p. 3–4).
5. Stale `print/build/md` copies produce old warnings for other documents: the build must not read stale
   intermediate files (rebuild or clean what it uses).
Rebuild `bin/roofs-pdf rebit-summary` (and its single file) at the end and confirm no warning and the
single-file checker passes; do not edit `rebit/summary.md` (another delegate owns it; if a fault needs the
source changed, say so).

**Then robust, in this order:**
6. `nodes/an-curvature.tex:1` calls `\nodehead` with 3 arguments: fix the source (the one-line fix only;
   you may write that file for this purpose) so `print/tex2md --all` runs; then the stress test:
   `bin/roofs-pdf --all` builds every document (dictionary, summary, plan, overview, nodes collection,
   the rebit summary; the rebit paper when `rebit/paper.md` exists) with no warning, no fallback font, no
   unresolved reference, no display scaled without a report line. Fix the pipeline for what fails; list
   source faults you cannot fix in your paths.
7. Determinism: built twice, the pages are the same image for image (compare the proof PNGs).
8. `bin/roofs-check`: one command that runs 6, 7, the converter, renderer and fidelity tests (fidelity
   covering native Markdown), and the single-file checker on every file in `print/out/artifacts/`, and
   exits non-zero on any failure. Run it; it must pass, or say exactly what fails and why.
9. `print/README.md`: how to build everything, in ten lines.
10. `print/SWITCH.md` complete, and run on a **copy** of the repo (`git worktree add` or `cp -r` into
    `scratch/print-switch/`): never on the repo itself. Report what the run did.

**You may write:** `print/` (except `print/out/artifacts/rebit-roof.html`), `bin/roofs-pdf`,
`bin/roofs-check`, `design/DESIGN.md` §§6, 7, 9 and `design/specimens/OVERFLOW.md` (to state the new
wide-display rule), `nodes/an-curvature.tex` (the one-line fix only), `scratch/print/`,
`scratch/print-switch/`. Keep `print/REPORT-W4-2.md` current as you go (an "Unfinished" section if stopped).
