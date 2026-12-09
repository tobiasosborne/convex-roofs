# Task: author the node rb-formation (Astra) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it (note its last paragraph: the register of
`rebit/summary.md`). Then: `nodes/WORKER.md` (`rb-*` nodes are house Markdown, `print/FORMAT.md`, not LaTeX),
`print/FORMAT.md`, `dictionary.tex` (§ "The rebit", § "Entanglement"), the nodes you will cite —
`nodes/rb-toeplitz.md` (accepted), `nodes/rf-flat.tex`, `nodes/bo-formation.tex` (accepted; cite by
statement number), and the rows `in-ecost`, `in-wootters` of `dag.md` with the local sources they name —
and the drafts `nodes/rb-shape.md` and `nodes/rb-bosons.md` (under review: cite as "not yet reviewed",
or prove what you need). Seed: `explore/rebit/rebit.md` §5 "The entropy of a Z measurement" (unchecked).
Data: `runs/rebit/core/roof.csv` (`ent` rows) and `runs/rebit/rb-bosons/levels.json`.

**The node** `nodes/rb-formation.md` (front matter `id`, `title`, `status: "draft"`, `depends`):
*The entanglement of formation on a circle.* (1) The entropy cost `h₂((1 + cos θ)/2)` is the entanglement
of `cos(θ/2)|00⟩ + sin(θ/2)|11⟩`; its rebit roof is `F(|x|)` and equals the entanglement of formation of the
real states on span{|00⟩, |11⟩}; the complex roof is the same (say why, from `rf-flat` and the concurrence).
(2) The boson levels `L_N^S` here (what `bo-formation` gives on this family, its constant), with numbers.
(3) How fast polynomial truncation of the cost converges (the seed guesses `|f̂_ℓ| ~ ℓ^{-3}` and an error
`~ log k / k²`: prove, measure or leave open) against how fast the levels do (`(log N)/N`, `rb-bosons`),
and what that comparison means. (4) Cost: by `in-ecost` formation is additive on this span; say exactly
what that gives for the entanglement cost `E_C` of these states, and what it does not.

**Standards.** Elementary and self-contained; picture and plain statement first, then the proof;
names given once in passing. Hypotheses named H1, H2, …; structured Lamport-style proofs; constants explicit
with their dependence on `N` and `k`. End with "What the qubit adds" and "Is this the natural form?". Cite
only what you read locally in `refs/` by number; fetch a missing source into `refs/<firstauthor>-<year>-<short>/`
and list it in `refs/NEW-wave04.md`.

**Check.** `test/rebit/rb-formation/check_rb_formation.py` (header: question, exact command; `bin/light`;
under two minutes; your own code, no import from `src/`), writing `runs/rebit/rb-formation/*.json`.

**You may write only:** `nodes/rb-formation.md`, `test/rebit/rb-formation/`, `runs/rebit/rb-formation/`,
`scratch/rb-formation/`, new folders under `refs/`, and `refs/NEW-wave04.md`.
