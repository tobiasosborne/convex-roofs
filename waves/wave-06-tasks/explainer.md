# Task: the many-copy explainer, "Copies are sites" (Opus)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md` in full (the
picture and its notation are binding), `CLAUDE.md` ("The two standards"), `rebit/summary.md` (the
reference register: the user called it "exactly the kind of artifact i was hoping for"; right
ratio of pictures and intuition to equations), `design/DESIGN.md` (the house look: tokens, fonts,
palette, light and dark), `rebit/web/README.md` and the three pages `rebit/web/{roof,bosons,cooling}.html`
with `rebit/web/js/` and `rebit/web/build.mjs` (how an interactive page of this project is built,
tested, photographed and turned into one self-contained file). Then the mathematics: `dag.md`
(section "Many copies as a lattice" and the row `sh-rates-2`: **the truth about status**), the
nodes `nodes/mc-ladder.md`, `nodes/mc-meanfield.md`, `nodes/mc-bosons.md`, `nodes/mc-infinite.md`,
`nodes/mc-renyi.md`, `nodes/mc-fluct.md`, `nodes/sh-rates.tex`, `nodes/sh-reference.md`, the
reviews `reviews/mc-*.md` and `reviews/sh-rates-2.md` (they record what was corrected, and which
of the advisor's leads were false), `explore/two-qubit-cost/referee.md` (the first two pages), and
the data in `runs/mc-*/` (with `runs/mc-renyi/README.md`).

## Who it is for and what it must do

The user asked for "an example-driven explainer with plenty of interactive demos". The reader is
a physicist or mathematician who knows one-copy entanglement of formation and nothing of this
project. After the page they should be able to say, in their own words:

1. Many copies of a state are the **sites of a lattice** (rungs of a two-leg ladder), not
   particles. The price of a block is the entropy of one leg. It splits into an on-site part and a
   correlation part, `Σ_j S_j − T`.
2. Preparing the copies independently is **mean field**. Its price is `n·E_F`. The saving per copy
   of the best joint preparation is the **binding energy** `b = E_F − E_C ≥ 0`.
3. Additivity of formation is the statement that mean field is exact. It is exact on many
   supports (named, with who proved it), and it **fails** for some states: Hastings with Shor.
4. There is a one-rung **test**: binding is zero at block length `n` exactly when the summed
   one-rung supporting plane stays below the cost on every block vector.
5. When binding comes, it comes **by a jump**, not by a soft mode (what is proved: two copies; the
   laboratory with Rényi entropies shows the jump in full, and shows where the product goes soft).
6. There are two large numbers, bosons per site `N` and sites `n`. In `N` mean field is exact; in
   `n` it is not; the limits do not commute.
7. The infinite chain: the least entanglement density over all preparations is `E_C`, and almost
   every draw of every preparation has density at least `E_C`.

## The page

One page, `manycopy/web/index.html`, built by `manycopy/web/build.mjs` into the single
self-contained file `print/out/artifacts/manycopy-explainer.html` (the contract of
`rebit/web/build.mjs`: scripts and fonts inlined, no outside request; it must pass
`node print/check/single.mjs`). A second or third page is allowed if one page becomes too heavy,
built the same way into `print/out/artifacts/manycopy-<name>.html`; say so in the README.

Each section: a plain statement and a picture first; then a **demo the reader can move**; then
one or two sentences saying exactly what is proved, where (node and statement number), and what is
cited or open. Few displayed equations. No jargon: every notion beyond linear algebra, probability
and basic quantum mechanics is defined in a sentence where first used. Do not copy the look or
text of the rebit pages; use the house tokens and make this page its own.

**Demos** (at least seven; in this order of priority; improve the list where you see better):

1. **The ladder.** Two copies of the house state (real states on span{00, 11}; one parameter).
   A dial entangles the two rungs. Three bars move: on-site entropy `S_1 + S_2`, total correlation
   `T`, and their difference, the price. The reader sees that correlation is bought with on-site
   entropy and that the product wins here (`mc-ladder`; additivity on this support is
   Vidal–Dür–Cirac). Compute in the browser; check against `runs/mc-ladder/examples.json`.
2. **Sites, not particles.** The swap sign: symmetrising or antisymmetrising two rungs costs half
   a bit (`mc-ladder`, `sh-reference`). The reader toggles the sign and sees the price.
3. **Mean field on a complete graph.** A pair interaction on `n` sites with a prescribed one-site
   state: the best single product power against the best mixture of powers against the exact
   minimum, with the `1/n` error (`mc-meanfield`, Statement 1; the advisor's lead with a single
   power was false: `−Z⊗Z` at `I/2` gives 0 against −1). Slider for `n`.
4. **Same marginals, different correlation.** The two eight-rung states equal on every
   three-rung window, with `T` = 4 bits against 0 (`mc-meanfield`; `runs/mc-meanfield/`). The
   reader moves a window and sees no difference, then widens it. Mark the four rungs that carry
   the Hadamards (the reviewer's suggestion).
5. **The one-rung test.** The supporting plane, on the two-qutrit isotropic example of `mc-ladder`
   Statement 12: the inequality `H(μ) ≥ (Σ√μᵢ)² + log₂3 − 3` over the triangle of probability
   triples, with the two kinds of contact points (the centre and the permutations of
   `(2/3, 1/6, 1/6)`). The reader drags a point in the triangle and reads the gap.
6. **The laboratory.** Rényi entropy of order `p` on the antisymmetric subspace of `C^d ⊗ C^d`:
   the product against the paired trial vector as `p` and `d` move; the two-copy binding `b_2`
   appears by a jump at `p_T(d)` (4.7823 at `d = 3`); the product stays a strict local minimum at
   every finite `p > 1` and is unstable at `p = ∞`. **Build this one last**: `mc-renyi` is in its
   final review round while you work, and its node, its statements and the format of
   `runs/mc-renyi/*.json` are changing. When you reach it, read the node, `reviews/mc-renyi.md`
   and `runs/mc-renyi/README.md` as they stand then, and mark what `dag.md` does not call
   accepted as "not yet reviewed". Closed forms may be computed in the browser; search results
   and intervals come from the data files, embedded at build time, with proved, numerical and
   external claims told apart in the picture.
7. **Soft or stiff?** The cost along a direction away from a product of optimal one-copy states:
   a direction that opens a new Schmidt component at first order costs `t² log(1/t²)`; the others
   cost a non-negative `t²` (`mc-fluct`, also in its final round: read it as it stands when you
   reach it and mark its status). The rank-two Rényi example that goes soft above `p ≈ 1.835`
   beside the antisymmetric support that never does at finite `p`.
8. **Two large numbers.** Bosons per site `N` against sites `n` (`mc-bosons`: the joint yield is
   at most the sum of the site yields; 5/24 and 1/3 bit at two Bell sites, `N = 3`; `sh-rates-2`:
   the minimum over sources needs exponentially many bosons, a chosen source needs two; `bo-limits`
   for the crossover).
9. **The infinite chain.** Reflected Bell pairs and the shell pairing: Alice's entropy density on
   centred windows swings between 0 and 1/2 as the window grows (`mc-infinite`). The reader grows
   the window.
10. **Where mean field fails.** No demo can compute Hastings' example. Say so, and show the
    construction instead: two states, flags, identical copies, `b_2 ≥ Δ/4`, with the sizes known
    (`mc-meanfield` Statements 4 and 5; Statement 5 is conditional on an unrefereed preprint and
    must say so).

**Honesty rules** (binding):
- Every demo computes what it shows, in a module with no drawing code, tested with `node --test`
  against the data in `runs/` or against exact values. Nothing is typed by hand.
- Every claim carries its strength in plain words: proved here (node, statement), cited (source),
  numerical, external claim not verified, open. Nothing is "proved" unless its node is
  **accepted** in `dag.md`.
- The 2026 preprints (Dong et al., Fang, Shou–Gorshkov, the Wang manuscripts) are cited as
  unrefereed. For two qubits use the sentence of `explore/two-qubit-cost/referee.md`.
- The page says what was false among the advisor's leads where that teaches something.
- The user's conjecture is quoted as theirs and stated at its true strength: Hastings' example
  read as "the large-volume limit is not mean field"; what is proved is the equivalence of
  additivity with exactness of mean field, and strict failure for some states.

**Look and check.** Light and dark; desk (1280×800) and phone (390×844); keyboard and touch for
every control; no sideways scroll; no console error; no outside request. Photograph the built page
with Playwright (as `scratch/rebit-web/shoot2.py` does) into `manycopy/web/shots/` and **look at
every picture yourself**; fix what looks wrong. Write `manycopy/web/README.md`: what each demo
computes and how, the tests, how to build.

**You may write only:** `manycopy/web/`, `test/manycopy/`, `scratch/manycopy-web/`,
`print/out/artifacts/manycopy-*.html`. Do not edit `print/`, `design/`, `nodes/`, `runs/`.

**Order of work.** Skeleton with all section headings and the build first, so that a page exists
early. Then the demos in the order above, the build passing after each. If you run out of time,
stop at a section boundary, list what is missing under "Unfinished" in the README, and build what
you have.

**When you stop:** reply in 5–15 lines: the files, which demos exist, what each test checks, what
you could not do, anything in the nodes that looked wrong to you.
