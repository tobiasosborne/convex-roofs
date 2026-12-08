# Task: research node `sh-reference` (the advisor's question (j)) — wave 2, batch 2, exploratory

You are a research author in a mathematical research project on convex roofs. Your node is
`sh-reference`. It is exploratory: a research note `nodes/sh-reference.md` (format: "Code,
numerical and research node format" in `nodes/WORKER.md`), **unless a clean theorem appears**, in
which case write that theorem as a theory node `nodes/sh-reference.tex` as well (house format).

**The advisor's question (j), verbatim from `waves/wave-02.md`:**
"Let `ψ` on `A ⊗ B ⊗ R` purify `ρ`. Then `ψ^{⊗n}` is a condensate of `n` bosons, and by
`fd-ensembles` the ensembles of `ρ^{⊗n}` are exactly the rank-one measurements on the `n` reference
halves. So `E_F(ρ^{⊗n})` is the least average entanglement between the `A` and `B` modes that a
measurement of the `R` modes of this condensate can leave, and the entanglement cost is that
quantity per boson as `n → ∞`. Here the number of bosons is the number of copies, and nothing is
exponential. From memory, to be read locally before any citation: Koashi and Winter (2004) relate
`E_F(ρ_AB)` to the entropy of `A` minus the classical correlation that a measurement on `R` shares
with `A`, and Devetak and Winter (2004) identify the regularised form as distillable common
randomness. Is this the natural Bose system for cost? What is the statement, in elementary terms,
and what does the symmetry of the condensate under exchange of bosons give (which measurements
suffice)? How does it meet the system of step 4?"

**What to deliver.**
1. Fetch and read the two papers into `refs/` (arXiv: Koashi–Winter, "Monogamy of quantum
   entanglement and other correlations", quant-ph/0310037; Devetak–Winter, "Distilling common
   randomness from bipartite quantum states", quant-ph/0304196 — verify these identifiers yourself),
   with `pdftotext` output; cite only by theorem/equation number after reading.
2. State precisely, in elementary terms, the reformulation: `\EF(\rho^{\otimes n})` as a minimum over
   rank-one measurements on `R^{\otimes n}` of a purified condensate `\psi^{\otimes n}`, with the exact
   correspondence (cite node `fd-ensembles`, draft, by statement number). Check carefully whether
   the "condensate of `n` bosons" reading is right: `\psi^{\otimes n}` is a product state of `n`
   distinguishable copies; it lies in the symmetric subspace of `(A\otimes B\otimes R)^{\otimes n}`;
   but a measurement on the `R` halves need not respect the symmetry. Say exactly what is a
   theorem and what is a reading.
3. The Koashi–Winter identity and its regularisation: what is the exact statement (with `E_F`, the
   classical correlation `J`, entropies), what is `E_C` in these terms, and the Devetak–Winter
   identification. Write the elementary version.
4. **Symmetry:** does the exchange symmetry of `\psi^{\otimes n}` let one restrict the measurement
   on `R^{\otimes n}` (e.g. to measurements covariant under permutations, or to a Schur-type
   measurement followed by something) without changing the minimum? Prove what you can; give
   counterexamples or numerics (smallest case: two qubits, `n=1,2`) for what fails. Note: by
   non-additivity of the minimum output entropy (Hastings 2008, `refs/hastings-2008-superadditivity-0809.3972/`)
   and its relation to `\EF` (Shor 2003), product measurements do not suffice in general; say how
   that constrains the answer.
5. **How it meets step 4** (nodes `bo-lift`, `bo-lastparticle`: `N` bosons with one-particle space
   `V\subseteq A\otimes B`, fixed one-body density): what is the relation between the two Bose
   systems (here: `n` copies of `A\otimes B\otimes R`, bosons = copies; there: `N` bosons in orbitals
   of `A\otimes B`, then `n` copies make one boson carry `\rho^{\otimes n}` and need `N` exponential in `n`,
   plan C6). Is there a single statement that contains both? An honest answer may be "they are
   different, and here is the precise difference".
6. A verdict for the advisor: is this the natural Bose system for cost? What would the wave-3 node
   be? Every claim tagged: proved here / cited (read locally) / numerical / guess.

**Context to read:** `plan/plan.tex` §1 item 5 and Line C (C5–C7, C9); `plan/drafts/astra-formation.md`
statements 9–12 (unreviewed); `refs/hayden-2000-entanglement-cost-quant-ph-0008134/` (`\EC=\lim\EF(\rho^{\otimes n})/n`,
dag row `in-ecost`); `refs/devetak-2003-distillation-quant-ph-0306078/` (a different Devetak–Winter
paper; check what it is). Council: A8 (distillation from copies is not a roof; C9).

**Smallest-case check:** two qubits, `n=1` (and `n=2` if feasible under `bin/light`): numerically
minimise the average entanglement left by rank-one measurements on `R` (`R^{\otimes2}`), compare with
Wootters' `\EF`, and test whatever restriction of measurements item 4 proposes. Script in
`test/sh-reference/`.

**Paths you may write:** `nodes/sh-reference.md` (and `nodes/sh-reference.tex` if a theorem
appears), `test/sh-reference/`, `scratch/sh-reference/`, new folders under `refs/`.
