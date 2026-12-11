# Task: author `mc-ladder` (wave 6, vital)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`.

You are the author (GPT-6.2 Astra). Node: `nodes/mc-ladder.md`. It is the foundation of the
family: three other authors are writing `mc-meanfield`, `mc-bosons` and `mc-infinite` at the same
time, using the brief's notation; do not change that notation, add to it.

What is wanted, as numbered statements with structured proofs:

1. **Setup and identity (I).** Sites, rungs, the ladder, preparations of `ρ^{⊗n}`, product
   preparations, `S_j`, `T`. Identity (I). Say plainly that it is a rewriting; the content is in
   what follows. Note the choice of leg: Bob's leg gives a second decomposition with the same
   total; say when the two differ.
2. **The free part.** `min_μ ∫ Σ_j S_j dμ = n·E_F(ρ)` (check the advisor's argument in the brief;
   repair or refute it), and the equality cases: which preparations attain it; must they be
   product preparations?
3. **Mean field.** Product preparations, with arbitrarily correlated labels, cost at least
   `n·E_F(ρ)`, with equality attained (`nodes/sh-reference.md` has the argument; reprove it here in
   the brief's notation). Hence `n·b_n(ρ) = max_μ ∫ [T − (Σ_j S_j − n·E_F)] dμ ≥ 0`: binding is
   total correlation in excess of the on-site penalty. Any atom of a preparation that beats mean
   field has `T > 0`: quantify (a lower bound on the mean of `T` in terms of `n·b_n`, and the
   converse failure: `T` large without binding).
4. **The binding energy.** `0 ≤ b_n ≤ b ≤ E_F`; `m·b_m ≤ n·b_n`-type monotonicity along multiples
   and what subadditivity gives; `b = lim b_n`; behaviour under local unitaries, under adding a
   product ancilla, under mixing with flags (the construction of `sh-reference`); continuity of
   `E_F`, `E_C`, `b` in `ρ` (read `refs/nielsen-1999-continuity-entanglement-quant-ph-9908086`,
   `refs/winter-2015-tight-continuity-1507.07775`, `refs/synak-2005-asymptotic-continuity-quant-ph-0507126`
   and say exactly what each proves); the set `{b = 0}`: pure states, separable states, the
   families where additivity is a theorem (`refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131`
   and what else is local or can be fetched). Is `{b > 0}` open? Is `b` zero on an open set? Say
   what is known and what is open.
5. **Symmetric preparations.** An optimal preparation of `ρ^{⊗n}` can be taken to be carried into
   itself by every permutation of the sites (the labelled construction of `sh-reference`, companion
   Statement 1); individual atoms need not be symmetric. What this gives for `T` and `S_j` (all
   sites alike on average).
6. **Three legs.** With a purification of `ρ` on `A B R` per rung: `F_n` is the least mean
   entanglement between Alice's and Bob's legs that a rank-one measurement of the third leg can
   leave; `E_C` per rung in the limit (Koashi–Winter, read
   `refs/koashi-2004-monogamy-quant-ph-0310037`). Relate, with sources read locally, to the
   largest such quantity (entanglement of assistance; localisable entanglement in spin chains):
   fetch DiVincenzo et al. quant-ph/9803033 and Verstraete–Popp–Cirac quant-ph/0307009, and say
   exactly how ours differs (least, not largest; joint measurements, not site by site).
7. **Worked examples**, each computed (code `src/mc-ladder/`, tests `test/mc-ladder/`, data
   `runs/mc-ladder/`): (a) the house family `ρ_s = (I + sX)/2` on span{00, 11} at two and three
   copies: `b_n = 0` by Vidal–Dür–Cirac; exhibit a one-parameter family of two-copy preparations
   that entangles the rungs and tabulate `Σ S_j`, `T` and the mean cost along it, so that a reader
   sees `T` never outrun the penalty; (b) the fair classical bit of `sh-reference` and the swap
   sign; (c) one two-copy example on a larger support where a numerical search is run for binding
   (say what was searched, with what method and seeds, and what was found: an upper bound on
   `F_2` from the search, the mean-field value, and whether any proof of `b_2 = 0` or a lower
   bound on `F_2` is available; the certified solvers of `src/al-*` may be used).
8. "On the circle", "Is this the natural form?", and the other closing sections.

Read: `nodes/sh-reference.md`, `nodes/sh-reference.tex`, `nodes/fd-ensembles.tex`,
`nodes/rf-duality.tex` (statements), `nodes/bo-limits.tex` (statements), `nodes/rb-formation.md`,
`nodes/qb-formation.md`, `dag.md` rows `in-ecost`, `sh-reference`.

May write: `nodes/mc-ladder.md`, `src/mc-ladder/`, `test/mc-ladder/`, `runs/mc-ladder/`,
`scratch/mc-ladder/`, new folders under `refs/`. Nothing else.

Reply as `_common.md` says.
