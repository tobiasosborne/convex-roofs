# North star

> **Draft.** Written by the advisor (Claude Fable 5.2) on 2026-12-08 from the session in
> `session/`. Not yet ratified by the user. Changed only by the user or the advisor.

**Understand the convex roof of a function on pure quantum states as a many-body problem: say
which roofs can be computed exactly, compute any roof with a certificate, and work out what the
bosonic ground-state reading of the problem means, with the entanglement of formation as the
test case.**

## Setting

`ρ` is a density matrix of rank `r` with support `V`. `f` is a real continuous function on the
pure states of `V`, that is, on the projective space `CP^{r-1}`. Its **convex roof** at `ρ` is

    R_f(ρ) = min { ∫ f dμ : μ a probability measure on CP^{r-1} with ∫ P dμ(P) = ρ },

the least average of `f` over all ways of writing `ρ` as a mixture of pure states. The
entanglement of formation is the roof of the entropy of entanglement. The model of an exactly
computable roof is the quantum Fisher information: `F_Q(ρ, A)/4` is the roof of the variance of
`A` (Yu 2013, an input). Notation is fixed in `dictionary.tex`.

## The three questions

They are the user's, quoted from `session/package/Session/User_messages.md`.

**A. The class.** "My north star atm is to understand the class of all functions on pure states
whose convex roof is calculable exactly like the fisher info." (message 6)

**B. The algorithm.** "I am super interested in algorithms to calculate the value of a roof at a
given point. I am happy with a convergence alg, with accuracy certs. I know worst case complexity
is bad, but maybe average case behaviour is good." (message 8) "I want a general alg." (message 9)
The guess to test: a density on `CP^{r-1}` that starts smooth and, "kind of like a diffusion
model", refines to delta measures on the pure states of an optimal decomposition (messages 10–12).

**C. The dictionary.** "The function space on cpn is basically indefinite fock space. What is the
2nd quantised interp of these algs" (message 14). "I would love to have a full 2nd quantised
dictionary back and from the quantum shannon theory side, i would love it if the convex hull calc
has a many body story, that fluctuations around the minima also have an interp via standard
large-N in QFT" (message 17). "Novel is how locc turns into the bosonic side" (message 16).

## What the session offers

The session's answers, at the strength they have today. Every row is an unreviewed draft; the
rows of `dag.md` carry the detail and the status.

| | Target | The session's answer | Strength as found |
|---|---|---|---|
| A1 | A structural criterion for an exact roof | A global affine minorant together with a feasible decomposition supported on its contact rays; the family `f = ⟨B⟩ − ⟨A⟩²/⟨C⟩` solved in closed form | Reconstructed notes only; the original derivations were lost |
| A2 | The rank-3 quadratic case in full | 36 real dimensions (9 affine, 27 nonlinear); two sub-families counted at 24 and 17 parameters | Counts stated; no proof text exists |
| B1 | A general convergent algorithm with certificates | Three: a covering grid for an interval oracle with a known modulus; a Gram-matrix certificate for polynomial costs; a hierarchy of positive densities with an explicit two-sided error | Proofs written; the hierarchy was run only on one qubit example; the grid's convergence is a sketch |
| B2 | The refining-density picture | Entropy-regularised Gibbs densities whose weak limits are optimal measures; peaks located by annealing, weights by basin mass | Zero-temperature bound proved in the notes; recovery tested on 4 instances, 4 seeds each |
| B3 | Average-case behaviour | 32 random qutrit quadratics, median certified width 0.0091 | A pilot. It supports no scaling claim |
| C1 | Roof = bosonic ground-state energy per particle at fixed one-body density | Ensemble `μ` ↔ mixture of condensates `∫ P^{⊗N} dμ`; degree-`k` polynomial cost ↔ `k`-body interaction; optimal witness ↔ one-body field | Written argument via de Finetti; close to Tóth–Moroder–Gühne 2015 |
| C2 | Entanglement of formation in second quantisation | Measure Alice's Schur sector `λ`, assign energy `log₂ dim[λ]`; the constrained minimum per boson converges to `E_F` | Proof written; rate proved only as `O(N^{-1/3} log N)`, observed near `log N / N` |
| C3 | LOCC on the bosonic side | Local instruments become flagged output modes with multinomial counts | Identities only. No theorem connects LOCC to the ground-state problem |
| C4 | Fluctuations as large-`N` theory | `ħ_eff = 1/N`; for `ρ_s = (I + sX)/2` on span{00, 11}: `ω(s)² = 4(1−s²) F′(s) F″(s) / s`, with `F` the entanglement cost | Formula re-derived independently on first read; spectral proof is a sketch for this one model; matches diagonalisation to `N = 65,536` |

## Done means

One statement per question, each at its true strength, each resting only on `accepted` nodes.

- **A.** A theorem that characterises a named class of functions with exactly computable roofs
  and contains the variance and the ratio family as instances; or a proved obstruction, together
  with the strongest classification that is true. The rank-3 quadratic case is either settled in
  full or labelled a partial result.
- **B.** One general algorithm with a proof that it converges, whose output on every instance is a
  two-sided interval that an independent exact-arithmetic checker validates. Average-case
  behaviour is reported for stated ensembles, sizes and seeds, and not extrapolated beyond them.
- **C.** A dictionary in which every row is marked as a theorem, an identity or an analogy. The
  formation row has a proved convergence statement and a rate. The LOCC row is a theorem, or it is
  called an analogy. The fluctuation row has the two-qubit formula with a complete spectral proof,
  and either a general statement or a precise account of what blocks one.
- **Novelty.** Each headline names the closest prior result and says what is new beyond it.

If a target is false, done means a proved counterexample or obstruction and the strongest
statement that is true. A restricted version is a partial result and is labelled as one.

## The one thing that matters

The session is fluent, and that is the risk. Its proofs were written by one model and checked by
none; messages 1–7 survive only as notes reconstructed afterwards; its "independent" verifier
imports the solver it verifies. Nothing in it counts until it has been restated as a node, proved
in the house format, and accepted by a different model.

## Constraints and licence to roam

- Find the true rates. Do not assume them: the proved `N^{-1/3}` and the observed `log N / N` for
  the formation hierarchy are both data, and neither is the answer yet.
- A certificate is exact arithmetic checked by code that shares nothing with the solver. A
  floating-point agreement is evidence and is called numerical.
- Every approach is allowed. The three questions are coupled, and a result on one may come from
  another: the many-body reading may be the right way to find the exact class.
- Scope is not reduced before there is evidence. If the LOCC row or the general fluctuation
  theorem turns out to be an analogy only, that is a finding and is written down as one.

## What we inherit

- **The session** (`session/`), 7–8 December 2026: four packaged projects and the conversation
  record. A prompt and a quarry. `session/README.md` says what was re-run here and what the first
  reading found wrong or loose.
- **The literature** (`refs/`): Yu 2013 and Tóth–Petz 2013 on the Fisher information as a roof;
  Wootters 1998; Matsumoto–Hayashi on universal entanglement concentration; the quantum de
  Finetti theorem in the form of Lewin–Nam–Rougerie 2014; Tóth–Moroder–Gühne 2015 and
  Carrijo–Cardoso–Avelar 2021 on computing roofs; Nam–Seiringer 2015 on Bogoliubov theory. These
  are inputs once read locally and cited by theorem number, and not before.
