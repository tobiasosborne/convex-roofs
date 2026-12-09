# Task: the rebit paper, v1, "Convex roofs on a circle" (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph: the summary is the house
reference for how a section opens). Then `waves/wave-04.md` in full (the table "What exists at the end", "Super
solid", "What the advisor does not want", the amendment "What generalises"), `CLAUDE.md` "The two standards",
`print/FORMAT.md` (the house Markdown: structured proofs, named hypotheses, figures, `{.output src=…}`),
`print/README.md` (how to build), `rebit/summary.md` (the reference register: **every section of the paper opens
the way the summary does, picture and plain statement first, and only then the proof**), `waves/wave-04-tasks/summary-1.md`
(its honesty and orientation rules hold here, word for word), `dictionary.tex` § "The rebit", `dag.md` (rebit
rows: the truth about status), every rebit node in `nodes/rb-*.md`, the figures in `rebit/figures/` (README,
`CAPTIONS.md`, eight SVGs), `runs/rebit/core/FINDINGS.md`, and the reviews in `reviews/rb-*.md` (they record what
was corrected; the paper states the corrected forms).

**Goal.** `rebit/paper.md` (document `rebit-paper`, CR 7, page shape `journal`, as `print/FORMAT.md` says): the whole
project on the rebit, self-contained, 20 to 35 pages. Every statement either proved on the page in the house format
(a structured proof, adapted from the node, shorter where the node is long, never longer) or cited to its node by
statement number; a statement whose node is not **accepted** in `dag.md` carries the words "not yet reviewed" next
to it. Suggested order (yours to improve): the setup (`rb-setup`); the roof as the lower hull and the cut of the disc
(`rb-shape`); one small positive Toeplitz programme and its certificate (`rb-toeplitz`); closed forms (`rb-closed`);
all ensembles as a product of discs (`rb-schur`); real against complex (`rb-real`); bosons (`rb-bosons`); the
entropy cost and formation (`rb-formation`); smoothing and cooling (`rb-analysis`); the disc's symmetry
(`rb-symplectic`); the same statement four times (`rb-table`); and last, "What generalises" (`rb-beyond`, under
revision now: write this section last, from the node as it stands when you reach it, and mark it not yet reviewed
unless `dag.md` says accepted). All eight figures, each where its idea is first needed, with its caption from
`CAPTIONS.md` (shortened if needed). Numbers: none typed by hand; each comes from a file in `runs/rebit/` that you
name. Prior work: say plainly what is classical moment theory (Carathéodory–Toeplitz, Fejér–Riesz, Verblunsky)
and what the roof reading adds; cite only what a node cites from a local copy (by number), else "classical" without
a citation. No jargon: Toeplitz, Verblunsky, Fejér–Riesz, Monge–Ampère are names given once, in passing.

**Build.** `bin/light -- bin/roofs-pdf rebit-paper --single --proof` → `print/out/rebit-paper.pdf` with **no warning**,
and the single file `print/out/artifacts/rebit-paper.html` (it must pass `node print/check/single.mjs`; links
must point inside the file). Render every page to PNG and look at each yourself; fix what looks wrong in your
source; if the pipeline is at fault, write it down in your reply with page and fault (do not edit `print/`).

**You may write only:** `rebit/paper.md`, `scratch/rebit-paper/`, `print/out/rebit-paper*`,
`print/out/artifacts/rebit-paper.html`. Time: about 2½ hours; if you run out, stop at a section boundary with
the remaining sections listed under "Unfinished" at the end of the paper, and build what you have.
