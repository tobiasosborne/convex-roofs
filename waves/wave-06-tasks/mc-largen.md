# Task: author `mc-largen` (wave 6): a rigorous large-N statement about `E_C`

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`, `dag.md`
(section "Many copies as a lattice" and rows `sh-rates-2`, `bo-limits`, `bo-formation`,
`bo-lastparticle`), the accepted nodes `nodes/mc-ladder.md`, `nodes/mc-meanfield.md`,
`nodes/mc-bosons.md`, `nodes/mc-infinite.md`, `nodes/mc-renyi.md`, `nodes/mc-fluct.md`,
`nodes/sh-rates.tex`, `nodes/bo-limits.tex`, and their reviews.

You are the author and prover (GPT-6.2 Astra). Node: `nodes/mc-largen.md`, with
`src|test|runs/mc-largen`.

## Why this node exists

The user, 2026-12-11, on what the many-copy wave has and has not delivered:

> a result that I would claim as new would be an application of rigourous large-N theory that
> delivers a nontrivial statement about E_C

> in particular, high-energy community understands a lot of large-N stuff maybe that can be used
> to predict results we can then prove rigourously

By that bar the wave has nothing yet (the advisor's judgment): mean field with a rate is exact
for every cost built from windows of a fixed number of rungs and is blind to binding; the product
is locally stable at each fixed number of copies with a radius that shrinks with it; the
infinite-volume lower bound is almost sure. None is a new value, inequality or structure theorem
for `E_C`.

**Your job is the second half of the user's sentence: prove.** Find and prove the strongest
statement of this kind that can be proved now:

- it is a statement about the entanglement cost `E_C(ρ) = lim F_n/n` of states (a value, a
  two-sided bound, an additivity or non-additivity result with constants, a structure theorem for
  optimal block preparations, a rate), not only about the project's own constructions;
- its proof uses a theorem of rigorous large-N theory in an essential way. Candidates, to be read
  locally before use: finite de Finetti theorems and the project's sharp last-particle rounding
  (`bo-lastparticle`, `mc-meanfield` Statement 1); Raggio–Werner and Lewin–Nam–Rougerie mean-field
  limits; Bogoliubov theory (Nam–Seiringer); large deviations for symmetric sequences
  (Keyl–Werner for Young diagrams, Hiai–Petz); free probability for random subspaces at large
  local dimension (Belinschi–Collins–Nechita; Collins–Nechita); concentration of measure
  (Aubrun–Szarek–Werner's proof of Hastings' theorem);
- it is nontrivial: say plainly what the closest prior statement is and what is added. A
  corollary that restates a known theorem in our words does not count; say so if that is all a
  route gives.

A parallel delegate (Claude Opus) is writing predictions from the large-N lore of high-energy
physics in `explore/large-n/predictions.md` (`waves/wave-06-tasks/largen-predictions.md`). Read
that file when it exists and as it grows; a prediction there that you can prove is exactly what
is wanted. Do not edit it.

## Candidates from the advisor (leads; each may be false or already known: check first)

A. **An order-one binding energy from the planar limit.** For a random support
   `V ⊂ C^k ⊗ C^m` of relative dimension `t` and its conjugate, free probability gives the
   one-copy minimum entropy exactly in the limit `m → ∞` (Belinschi–Collins–Nechita, "almost one
   bit violation"), and the Bell vector on the pair has a Schmidt coefficient at least `t`.
   Combined with `mc-meanfield` Statement 4 (the flag construction, `b_2 ≥ Δ/4`): states `ω`
   with `E_F(ω) − E_C(ω) ≥ δ(k, t) − o(1)` almost surely, `δ` explicit, of order a quarter of a
   bit at best. Then a lower bound on `E_C(ω)` for the same states (what is known about tensor
   powers of random supports: Montanaro's weak multiplicativity; the partial-transpose bound
   `E_C ≥ −log₂‖P_V^Γ‖`; anything better), so that the statement is two-sided:
   `c₁ ≤ E_C/E_F ≤ 1 − c₂` with constants. Is an order-one gap between formation and cost stated
   anywhere in the literature? Hastings' own gap is about `10⁻⁵` bit at enormous dimension. If
   this is new and you can prove it with explicit constants and a stated probability, it meets
   the bar: a rigorous large-N (planar) theorem that says mean field fails by an order-one
   amount per site.
B. **The critical exponent of the double scaling.** `sh-rates-2` Statement 6: with `N = N(n)`
   bosons per block of `n` uses, the infimum over sources of the distillation rate lies between
   `d(ρ)` and `d(ρ) + log₂N/n`, reaches formation at `log₂N/n ≥ 1`, and cannot reach the cost
   unless `liminf log₂N/n ≥ E_C − d(ρ)`. Conjecture (Page's curve): the limit is
   `min(E_C, d(ρ) + γ)` at `γ = lim log₂N/n`, so that `E_C(ρ) − d(ρ)` is exactly the critical
   exponent. Prove or refute, first on the house example, where everything is computable. If
   true this is a new operational reading of `E_C`: the cost is the distillable rate plus the
   number of bits of boson number per copy needed to saturate it.
C. **Why mean-field theorems cannot see `E_C`: a no-go with content.** Make precise and prove:
   a sequence of permutation-invariant witnesses `H_n ≤ s_n` that is approximately symmetric in
   Raggio–Werner's sense certifies at most `E_F` when... (find the right statement: is
   `b(ρ) = 0` equivalent to the existence of an approximately symmetric optimal sequence? is
   `E_C` the supremum over a strictly larger, describable class of symmetric sequences, for
   instance those built from blocks, or those that are functions of Young-diagram labels?). The
   aim is a positive theorem: `E_C` as the mean-field limit of a different, explicit classical
   problem.
D. **Uniform stability.** `mc-fluct` proves an exclusion radius that shrinks with the number of
   copies. Is there a hypothesis on one rung (a gap of the one-rung second variation, square
   invertibility, a bound on the dimension) under which the radius, measured in a distance that
   is natural for many sites (per-site, or relative entropy density), is uniform in `n`? What
   would a uniform radius imply about `E_C`: an additivity criterion, or only a statement that
   binding preparations are far from product ones on a positive fraction of sites?
E. **Anything better you find**, including from the predictions file.

Work in this order: (1) one page per candidate: is it true, is it known, what would the theorem
be, what is the obstacle; write these first into the node under "Candidates"; (2) choose the one
or two with the best product of value and chance, say why, and prove them in full; (3) for the
others, record exactly where they stand (false with counterexample; known, with the reference;
open, with the obstacle).

## Rules specific to this node

- The headline statement must be about `E_C`, in the node's first paragraph, in plain words, at
  exactly the strength proved. If the honest outcome is "no statement meeting the bar could be
  proved; here is the strongest true thing and here is why each route stops", write that. It is
  an acceptable result; an inflated one is not.
- Random constructions: state the probability space, the sense of the limit, every constant, and
  which cited theorem (by number, from the local copy) supplies each step. Nothing from memory.
  The 2026 preprints (Shou–Gorshkov, Dong et al., Fang, Wang) are unrefereed: nothing may rest on
  them without saying so in the statement.
- Numerical support where a statement is asymptotic: the smallest sizes at which the effect is
  visible, with seeds and tolerances, in `runs/mc-largen/`.
- What each statement becomes on the house example, as always (for candidate A: nothing happens
  there, and say why).

Write the node file early (candidates and skeleton first) and extend it. When you stop: reply in
5–15 lines: the headline statement and its strength; which candidates are proved, known, false,
open; what was checked and how; what a reviewer should attack first.
