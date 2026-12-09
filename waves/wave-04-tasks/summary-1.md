# Task: the rebit summary, v1, through the pipeline (Opus) — wave 4, first showing

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04.md` (the table "What
exists at the end", "What the advisor does not want"), `CLAUDE.md` "The two standards",
`NORTHSTAR.md` "The example that runs throughout", `explore/rebit/rebit.md`, `print/FORMAT.md`
(the house Markdown, now with figures), `print/REPORT-W4-1.md` (how to build), `rebit/figures/`
(README, CAPTIONS.md, the SVGs and PNGs), `runs/rebit/core/FINDINGS.md`, `nodes/rb-toeplitz.md` if it
exists, and the rows `rb-*` of `dag.md`.

**Goal.** `rebit/summary.md` (front matter `doc: "summary"`-like as `print/FORMAT.md` says, docnumber
"CR 8", shape `working`): "Convex roofs on a circle", the whole project on the rebit in 3 to 4 pages
for an MSc physics student, **pictures first**: the figures carry the story and the text explains
them. Plain words; the four facts a reader should leave with (the roof is the lower hull of a curve;
the disc is cut into chords and flat polygons; one small semidefinite programme computes it and its
dual polynomial touches zero at the atoms; the entropy cost gives the entanglement of formation of
real two-qubit states), and a short last section "What is checked and what is not".

**Honesty.** Every statement that is not `accepted` in `dag.md` carries the words "not yet reviewed"
(right now that is all of them). Numbers: none typed by hand; if you quote one, it comes from a file in
`runs/rebit/` and you name it (the pipeline's `{.output src="…"}` or a sentence naming the file).
Say plainly that much of this is classical moment theory (Carathéodory–Toeplitz, Fejér–Riesz) and what
the roof reading adds; cite nothing you have not read locally (say "classical" without a citation
rather than cite from memory).

**Build.** `bin/roofs-pdf rebit-summary` (or what `print/REPORT-W4-1.md` says) → `print/out/rebit-summary.pdf`
with **no warning**, and the single file `print/out/artifacts/rebit-summary.html`. Render the PDF pages to
PNG and look at every page yourself; fix what looks wrong in your source (not in `print/`: if the
pipeline is at fault, write it down in your reply with the page and what is wrong).

**You may write only:** `rebit/summary.md`, `scratch/rebit-summary/`, and the build outputs
`print/out/rebit-summary*`, `print/out/artifacts/rebit-summary.html`. Time: about 60 minutes.

**Orientation (orchestrator's decision, 09:37Z, binding for every rebit picture and text).** The disc is
drawn as the complex plane of `m = z + i x`: `z` to the right, `x` up, as in `rebit/web` and
`rebit/figures`. Name chords by their equation (`z = const` for `cos²θ`, `x = const` for the entropy),
never as "vertical" or "horizontal".
