# Task: revise the accepted nodes `rf-duality` and `bo-lift` to meet the two standards — wave 2

The two nodes are revised together by one author because their standards readers ask for the
same thing from two sides: one fixed-average duality lemma, proved once in `rf-duality` and used in
`bo-lift`. Part A is `rf-duality`, part B is `bo-lift`.

## Part A: `rf-duality`

Read `waves/wave-02-tasks/_author-common.md` first and follow it (you are the author for this
revision, a fresh Claude Opus 5.5; the node was written by GPT-6.2 Astra).

`nodes/rf-duality.tex` was **accepted** (`reviews/rf-duality.md`, two rounds); its mathematics is not
in question. Because it is on the main line, a further reader who had not seen it read it for the two
standards only: `reviews/rf-duality-standards.md` — **Standards: FIXES NEEDED**. Act on that review.

**What to do.**
1. **Book shape.** State the dual in the reader's natural form: the roof is the best linear lower
   bound, `R_f(ρ) = max{Tr(Hρ) : Tr(HP) ≤ f(P) for every ray P}`, attained, the optimal laws being
   exactly those carried by the contact set of `H`; the present `W, e(W)` form becomes a one-line
   corollary. **Keep every hypothesis**: the accepted node distinguishes witnesses on the support of ρ
   from ambient witnesses, and the ambient statement is false at rank-deficient states (the qubit
   example; Uhlmann's Eq. (35)). Whatever form you choose must say exactly where H lives and where it
   is attained. Split the long first statement as the review proposes, if the split reads better.
   Make the qubit opening the smallest case of the theorem (`H = 2sZ − s²I`), with its key step
   (affine in the Bloch vector) said.
2. **Shorter proofs.** Use the review's two proposals (the full-rank step via `X = ρ − λ_min A/‖A‖_op`
   being a state; one nearest-point separation lemma used twice) where you have checked that they are
   correct and complete. Write each proof out fully; do not leave a step to the reader.
3. **Closing remark.** Rewrite "Is this the natural form?" so that it answers its question, as the
   review suggests; do not call a set of laws a "face" unless that word is defined for it.
4. **Elementary items.** Apply the review's repairs where they are right, but keep the node lean: a
   definition is one or two sentences where it is used. Remove the remarks about the review process
   from the reader's text (they belong in `reviews/`). Use `λ_low`/notation as in `dictionary.tex`.
   Items you decline: say which and why in a closing "Changes after the standards reading" remark.
5. Do not weaken or change any statement's truth: every claim of the accepted version must still be
   there (stated and proved), including the sharp witness bound with its attaining example, the r²
   bound and its sharpness, extreme laws, and the prior-work remark crediting Carrijo et al.
   Keep `test/rf-duality/` passing under `bin/light`.

6. **The shared lemma.** Both readers propose one nearest-point separation argument. Make it a
   lemma general enough for part B: a compact convex set of "configurations", an affine map onto
   the states of V, an affine (or continuous convex) energy; minimum energy at fixed average equals
   the best linear lower bound, attained, with the contact characterisation. The roof is the case
   "laws on rays"; `bo-lift`'s level is the case "N-boson states". If the uniqueness of the optimal
   witness for a differentiable cost (now `bo-lift`, step ⟨1⟩4) is a fact about roofs alone, move it
   here with its hypotheses and counterexamples (f = |n_z| at I/2; ambient witnesses) intact.

## Part B: `bo-lift`

`nodes/bo-lift.tex` was **accepted** (`reviews/bo-lift.md`); its mathematics is not in question. Its
standards reader: `reviews/bo-lift-standards.md` — **Standards: FIXES NEEDED**. Act on it:

1. **Statements in the form of the closing remark:** `G_N(W)` (the one N-boson operator whose value on
   a condensate is f − y_W, unique by `fd-fock`; cite it); the two duals differing in "min over
   condensates" vs `λ_low(G_N(W))`; then the gap bound `0 ≤ R_f − L_N ≤ e(W*) − λ_low(G_N(W*))` for
   every optimal witness, first, and the exactness test after it, with its hypotheses exactly as
   accepted. Say the physics reading (mean-field exact in the optimal field) in one sentence.
2. **Proofs:** use part A's lemma instead of repeating the Carathéodory and supporting-plane
   arguments.
3. **Smallest example**, worked: qubit, ρ = I/2, f = Tr(ZP)², N = 2 (as in the review; check every
   number yourself and in the test script).
4. **Prior work:** define PPT, relaxation and linear entropy in a sentence each, or drop them; name
   bosonic extensions / quantum de Finetti. The claim "New here" stays only in the form "not found
   in the sources we read (list them, all in `refs/`)", unless you read a local source that settles
   it. Never cite what is not in `refs/`.
5. Remove the stale "Proposed dictionary entries" remark (already in `dictionary.tex` v3); apply
   the 18 line-level repairs where right; keep it lean; declined items in a closing "Changes after
   the standards reading" remark.
6. Keep the labels `eq:bo-lift-field`, `eq:bo-lift-test`, `eq:bo-lift-gap` (cited by `bo-gap`,
   `bo-twobody`, `bo-lastparticle`) and the statement numbering those nodes cite, or tell me
   exactly which citing lines must change. Keep `test/bo-lift/` passing.

## Both parts

The accepted versions: `git show HEAD:nodes/rf-duality.tex`, `git show HEAD:nodes/bo-lift.tex`.
Write only `nodes/rf-duality.tex`, `nodes/bo-lift.tex`, `test/rf-duality/`, `test/bo-lift/`,
`scratch/rf-duality/`, `scratch/bo-lift/`. Compile each node alone without warnings, and compile
`nodes/main.tex` (in a scratch copy) with no undefined references. No commits. Reply in 10–20 lines:
the new structure of each node, the shared lemma, review items applied or declined, check output,
any citing line in another node that must change.
