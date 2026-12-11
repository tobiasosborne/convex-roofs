# Task: the many-copy account, "Many copies as a lattice" (Opus)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md` in full (the
picture and its notation are binding), `CLAUDE.md` ("The two standards"), `print/FORMAT.md` (the
house Markdown: structured proofs, named hypotheses, figures, `{.output src=…}`),
`print/README.md` (how to build), `rebit/summary.md` (the reference register: **every section
opens the way the summary does, picture and plain statement first, and only then the proof**),
`rebit/paper.md` (the model of a paper in this project). Then `dag.md` (section "Many copies as a
lattice" and the rows `sh-rates`, `sh-rates-2`, `sh-reference`, `bo-limits`, `bo-formation`,
`bo-lastparticle`: **the truth about status**), the nodes `nodes/mc-ladder.md`,
`nodes/mc-meanfield.md`, `nodes/mc-bosons.md`, `nodes/mc-infinite.md`, `nodes/mc-renyi.md`,
`nodes/mc-fluct.md`, `nodes/sh-rates.tex`, `nodes/sh-reference.md`, every review
`reviews/mc-*.md`, `reviews/sh-rates*.md` (they record what was corrected; the account states the
corrected forms and says which of the advisor's leads were false), and
`explore/two-qubit-cost/referee.md`.

**Goal.** `manycopy/paper.md` (document `manycopy-paper`, CR 10, page shape `journal`; already
registered in the pipeline): the comprehensive account of the many-copy results of this project,
self-contained, 25 to 40 pages. The user's words: "a comprensive account of the results".

Every statement is either proved on the page in the house format (a structured proof adapted from
the node, shorter where the node is long, never longer) or cited to its node by statement number.
A statement whose node is not **accepted** in `dag.md` when you write its section carries "not yet
reviewed" next to it. Every statement says what it becomes on the house example (real states on
span{00, 11}).

**Suggested order** (yours to improve):

1. *The picture.* Copies as sites of a two-leg ladder; the price of a block; identity (I)
   `F_n = min ∫ [Σ_j S_j − T] dμ`; the free part and its minimum `n·E_F`; product preparations as
   mean field; the binding energy `b_n`, `b`; "sites, not particles" (the swap sign). The user's
   two remarks that started the wave, quoted as theirs.
2. *Mean field and its exactness* (`mc-ladder`, `mc-meanfield`): the corrected mean-field theorem
   (mixtures of powers, error `O(1/n)`); additivity as exactness of mean field; the one-rung test
   (`mc-ladder` Statement 3a, with Pomeransky's part named); where binding is known to vanish, with
   who proved it; the two-qutrit example with its certified price and the open question.
3. *Where mean field fails* (`mc-meanfield` Statements 4 and 5): Hastings with Shor, the flag
   construction, `b_2 ≥ Δ/4`, the sizes; the explicit state conditional on the Shou–Gorshkov
   preprint, marked so.
4. *Is mean field stable?* (`mc-fluct`): the two-copy second variation, no soft mode for
   formation, the radius, the gap that remains. **In its final review round while you write:
   write this section second to last, from the node and `reviews/mc-fluct.md` as they stand then.**
5. *The laboratory* (`mc-renyi`): Rényi costs on the antisymmetric subspace; the jump at `p_T(d)`;
   stiffness at finite `p`, instability at `p = ∞`; what is proved, numerical, external. **Also in
   its final round: write this section last, from the node, `reviews/mc-renyi.md` and
   `runs/mc-renyi/` as they stand then.**
6. *Two large numbers* (`mc-bosons`, `sh-rates-2`, with `bo-limits`): bosons per site and sites;
   the joint yield against the sum of site yields; the rates of a source of boson blocks; the
   exponent needed for the infimum over sources and the source that needs two bosons.
7. *Infinite volume* (`mc-infinite`): the quasi-local picture in plain words; the least density
   over all decompositions is `E_C`; the almost-sure lower bound; the half-chain; the centred
   windows; what the factor type does and does not see.
8. *What is known, what is ours, what is open.* A table: each result, its strength (proved here /
   cited refereed / cited preprint, checked by us / cited preprint, not verified / numerical /
   open), its node. Then the open questions, each in one sentence, and the leads that failed.

**Rules of content.**
- Prior work is named at the place it is used, by equation or theorem number as the nodes cite it
  from local copies; nothing from memory. What is old is called old.
- The 2026 preprints are unrefereed and are called so. For two qubits use the sentence of
  `explore/two-qubit-cost/referee.md` ("checked except for named steps"). Nothing in the account
  rests on a preprint without saying so in the statement itself.
- Numbers: none typed by hand; each comes from a file in `runs/mc-*/` or `runs/sh-rates/` that you
  name. Figures: reuse `runs/mc-ladder/dial.svg` and `runs/mc-meanfield/eight-rung-window.svg`;
  make further figures only from data in `runs/`, with their scripts in `manycopy/figures/`,
  following `design/DESIGN.md` and the figure rules of `print/FORMAT.md`.
- The user's conjecture is stated at its true strength: additivity is equivalent to exactness of
  mean field in the volume; Hastings with Shor is strict failure for some states; what a field
  theory of the volume direction would be is not claimed.
- No jargon: every notion beyond linear algebra, probability, basic quantum mechanics and the idea
  of Fock space is defined in a sentence where first used; the literature's name once, in passing.

**Build.** `bin/light -- bin/roofs-pdf manycopy-paper --single --proof` →
`print/out/manycopy-paper.pdf` with **no warning**, and the single file
`print/out/artifacts/manycopy-paper.html` (it must pass `node print/check/single.mjs`). Render
every page to PNG and look at each yourself; fix what looks wrong in your source. If the pipeline
is at fault, write it down in your reply with page and fault (do not edit `print/`).

**You may write only:** `manycopy/paper.md`, `manycopy/figures/`, `scratch/manycopy-paper/`,
`print/out/manycopy-paper*`, `print/out/artifacts/manycopy-paper.html`.

**Order of work.** Front matter and all section headings first, so that the document builds
early. Then sections 1–3, 6, 7, then 4, then 5, then 8. If you run out of time, stop at a section
boundary with the remaining sections listed under "Unfinished" at the end, and build what you
have.

**When you stop:** reply in 5–15 lines: page count, which sections rest on nodes not yet accepted,
build result, anything in the nodes that looked wrong or inconsistent between nodes.
