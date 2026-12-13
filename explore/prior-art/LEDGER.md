# What of the synthesis is already known: ledger

Advisor, 2026-12-13. Consolidates six Sonnet readers (`measures.md`, `bosons.md`, `algorithm.md`,
`manycopy.md`, `views.md`, `synthesis.md`; brief in `BRIEF.md`). The readers' reports are
unreviewed. A row marked **checked** means the advisor found the quoted words in the fetched full
text under `refs/`; nothing else has been read a second time. Levels are those of the brief:
0 not found, 1 formally present but not stated, 2 stated, 3 stated and used. By the author's
ruling, Tóth-Moroder-Gühne Eq. (10) is level 1 for the density-functional reading.

"Not found" always means: not found in these searches. All six readers report that the arXiv API
and Semantic Scholar were rate-limited and Scite was behind a paywall, so forward-citation search
was partial. The one decisive hit (Tóth-Pitrik) was invisible to every keyword query and came
from a citation list. Absence here is weak evidence.

## 1. The six claims

| Claim | Highest level found | Where | Checked |
|---|---|---|---|
| S1 roof as a minimum over probability measures with fixed barycentre | 3 | Shirokov 2008 (arXiv:0804.1515), sec. 2, "the infimum is over all probability measures μ with the barycenter ρ"; Halvorson 2004, "we consider all measures with barycenter ρ, and not just those with finite support" | checked (both sentences) |
| S1 dual over operators `W` below `f` on pure states | 3 | Audenaert-Braunstein 2004, Eqs. (3) to (5), Prop. 1; then Eisert-Brandão-Audenaert 2007, Gühne-Reimpell-Werner 2007 | checked (AB Eqs. (3) to (5)) |
| S1 both sides as one linear programme with a duality theorem on `CP^{d-1}` | 2 at best | Carrijo-Cardoso-Avelar 2021 (primal over finitely supported ensembles); Borsoni 2025 (Choquet and optimal-transport language, dual left open) | not checked |
| S2 measures as mixtures of condensates; functions as `N`-boson operators | 3 at fixed `N`, one kind of boson | Lewin-Nam-Rougerie Eq. (1.5); Aschieri-Ruba-Solovej Eqs. (1.1) to (1.4); Doherty-Wehner 2012 Eq. (111) | not checked |
| S2 all degrees together as a two-species Fock space | 0 | (reader B) | |
| S3 roof = lowest energy at fixed one-particle density matrix, limit of many bosons, `1/N` | **general cost: 1. One cost: 3. One model: 2. Classical: 3** | see section 2 | checked |
| S4 the same for `E_F` | 1 | van Cleemput-Gühne-Rico 2026 (arXiv:2610.37785), Result 1 | checked (no "ground state", "energy", "Hamiltonian", "density functional", "mean field" anywhere in the text) |
| S4 `E_C` as a lattice or boson problem | 0 | nearest: Christandl-Schuch-Winter 2009, Lemma 8 (level 1) | not checked |
| S5 certified interval `[L, U]` for `E_F`, generic full rank | architecture 3, proof-valid interval 0, size 0 | van Cleemput-Gühne-Rico 2026: polynomial under the entropy, `k`-copy Bose-symmetric PPT programme, extracted upper bounds; solver tolerance, about 4 by 4 (reader C) | existence and wording checked; sizes and tolerance not checked |
| S6 the chain in one source | general: 0. One cost: 3 | Tóth-Pitrik 2026 | checked |

## 2. The density-functional reading (S3): who came how close

1. **Tóth and Pitrik, "Quantum Fisher Information and Separable Energy Minima in Spin Systems",
   arXiv:2605.03022 (v1 4 May 2026, v3 24 Nov 2026). Level 3, for one cost.** The cost is
   `-⟨h⟩²`, whose roof is the quantum Fisher information over four. Abstract: "We develop a
   general method to bound the minimum energy of spin Hamiltonians over separable states with
   fixed single-particle reduced density matrices." Supplement SM4: "ω_N minimizes the energy
   among states with the same single-particle marginal ϱ"; Eq. (S74), error at most
   `[λ_max(h_1) − λ_min(h_1)]²/N`; Eq. (S75), `lim F_Q^{(N)} = F_Q`. **Checked.** Reader F adds a
   monotone chain in `N` (S77) and, in v1, "lies in the symmetric (bosonic) subspace" (the v1
   line is in `scratch/prior-art-F/v1/p1.txt`, checked). Reader B grades it 2, noting that the
   marginals are those of ground states and the language is spins. The advisor's reading: stated
   and used (Thm 2 is an estimator built on it), for this one quadratic cost. It has no
   general cost, no "functional", no `E_F`, no `E_C`. It is prior art for the variance case of
   `bo-twobody` and `rf-fisher` and is cited nowhere in the repo.
2. **Benavides-Riveros, Wolff, Marques, Schilling 2020, App. B 2, Eqs. (B9) to (B11). Level 2,
   one model.** For the two-mode Bose-Hubbard dimer: "Due to the convexity of the ensemble
   functional this implies that F_N in the limit of large N is independent of γ_LR" and "the pure
   and ensemble functionals coincide in the limit N → ∞". **Checked.** The one-particle states
   are a disc and the condensates its rim, so this is the rebit; the paper does not say roof.
3. **Cotar, Friesecke, Pass 2013 (Calc. Var. PDE 54, 717 (2015)), Thms 1.2 and 2.6. Level 3,
   classical.** The `N`-body optimal-transport problem at fixed one-body marginal "is well
   approximated by the infinite-body problem", which is a minimum over mixtures of products with
   fixed barycentre; density functional theory is the stated motivation. **Checked** (abstract
   sentence). Commuting variables only.
4. **Tóth-Moroder-Gühne 2015 Eq. (10); van Cleemput-Gühne-Rico 2026. Level 1.** The same
   optimisation over symmetric states with one marginal fixed, with de Finetti convergence, and
   in the 2026 paper creation operators as bookkeeping. No physical reading.
5. **Schilling 2018 Eq. (7); Liebert et al. 2021 Thm 9. Level 1, and a different statement.**
   "the ensemble functional follows instead as the lower convex envelop of the pure functional"
   (**checked**). That is a hull of a function of the one-particle matrix, at fixed `N`. In S3
   the hull is over pure one-particle states and the cost is the condensate energy; the two
   agree only as `N → ∞`. Reader B: none of nine papers of that group contains the word "roof";
   Liebert's thesis (2022) says "In bosonic RDMFT even the analogue of the Hartree-Fock
   functional has not been established yet" (**checked**).

No source was found that states S3 for a general cost, or for `E_F`, at level 2 or above.

## 3. What is plainly not ours

- Ensembles as measures, the roof as a minimum over them, attainment, the `r²` bound on atoms
  (Uhlmann 1998 Lemma 1, per reader A), the roof as largest convex function: known.
- The witness dual: Audenaert-Braunstein 2004, three years before the introduction's [16, 17].
- The closed form for the running example: Caves-Fuchs-Rungta 2001, Eqs. (3.1) and (3.2),
  restricted to span{00, 11} (reader E's hand check; the advisor confirms that
  `tr(ρ σ_y⊗σ_y)` is minus the off-diagonal coordinate there). Not cited anywhere in `nodes/`,
  `rebit/`, `dag.md` or `NORTHSTAR.md`.
- Toeplitz description of moments on the circle: Carathéodory-Toeplitz; as convex geometry,
  Sanyal-Sottile-Sturmfels 2011, Cor. 5.3 (reader E, not checked). Applied to a roof: not found.
- "Exact up to degree three on the sphere": for separability this is Eckert et al. 2002, Tura et
  al. 2012 and Bohnet-Waldraff, Braun, Giraud 2016, 2017 ("Entanglement and the truncated moment
  problem", existence checked; contents per reader E). `qb-moments` does not cite them.
- The algorithm's lower-bound architecture: Tóth-Moroder-Gühne 2015 for polynomial costs, van
  Cleemput-Gühne-Rico 2026 for the entropy. The descent on the upper side: Audenaert-Verstraete-
  De Moor 2001, Röthlisberger-Lehmann-Loss, Zhu et al. 2025 (reader C, not checked). The `al-*`
  nodes cite none of these.
- `E_C` as regularised `E_F`, additivity and its failure, the conjugate-function dual for many
  copies (Pomeransky, Audenaert-Braunstein): known. Gour-Friedland 2011, Thm 5 (local additivity
  of minimum output entropy; Hastings' example "a global effect") is the nearest to `mc-fluct`
  and is not cited in `manycopy/paper.md` (reader D, not checked).
- The convex envelope as the equation `λ_1(D²u) = 0`: Oberman-Silvestre 2011.

## 4. What was not found at level 2 or above

- S3 and S4 for a general cost or for `E_F`; the two-species Fock space of all degrees; `E_C` or
  many copies as a lattice or as a boson problem; a binding energy between copies.
- The roof of a trigonometric cost as a Toeplitz programme; the rebit disc with measures on its
  rim as a picture of a roof.
- An interval for `E_F` of a generic full-rank state that is valid by proof, at any size beyond
  the analytic bounds (Chen-Albeverio-Fei and relatives).
- The chain S1, S2, S3 with S4 or S5 in one source.

## 5. Debts this creates in the repo (not paid here)

1. `nodes/nv-novelty.md`: add Tóth-Pitrik 2026, van Cleemput-Gühne-Rico 2026, Schilling 2018,
   Audenaert 2004 (monotone chain for relaxations), Bohnet-Waldraff et al., Caves-Fuchs-Rungta;
   regrade its `bo-lift` row on the scale above; it has no rows for the many-copy nodes.
2. `rb-formation`, `rebit/summary.md`: cite Caves-Fuchs-Rungta. `qb-moments`, `rb-beyond`: cite
   Eckert, Tura, Bohnet-Waldraff et al. `al-*` and `algorithm/summary.md`: cite
   Tóth-Moroder-Gühne, van Cleemput-Gühne-Rico and the descent papers. `manycopy/paper.md`:
   Gour-Friedland. `bo-twobody`, `rf-fisher`: Tóth-Pitrik.
3. Introduction: reference [20] has the arXiv title; the PRL title is "Evaluating Convex Roof
   Entanglement Measures" (Crossref, checked); corrected in `overview/introduction/revision.md`
   together with the apology paragraph. Point (9) credits [20] with "energy"; that word is
   Tóth-Pitrik's. Point (9) is left as the author wrote it.
4. About 160 new folders under `refs/` (untracked); `refs/README.md` does not yet index them.
   Reader F deleted eight duplicate folders of its own making.

## 6. What the author can say

No priority for any single piece. The measure picture, the dual, the symmetric-state
optimisation, the rebit formula, the moment-matrix facts on circle and sphere and the classical
version of the whole limit are all in print. The density-functional reading itself has appeared
for one cost (Tóth-Pitrik, May 2026) and one model (the bosonic dimer, 2020). What these searches
did not find is that reading stated for a general cost or for the entanglement of formation, the
chain from measures through bosons to the functional in one place, its use for an interval valid
by proof, and the lattice reading of many copies. "As far as I could find" is the strongest
honest wording.

## 7. Corrections from the workers who carried this into the documents (2026-12-13)

Found by the four Opus workers of `waves/introduction-01.md` while reading the sources again.

1. **Tóth-Pitrik's scope is narrower than "the variance cost" may suggest.** The `1/N` statement
   is for the ferromagnetic sign (cost `-⟨h⟩²`) and for one-particle states that arise from
   ground states. It does not cover a cost of the opposite sign, such as the `+Z⊗Z` example of
   `rb-bosons` Statement 6 (worker B).
2. **The entanglement of formation in van Cleemput-Gühne-Rico** is their Result 5; Result 1 is
   the convergence of the polynomial bound (worker A). Section 1 above cites only Result 1.
3. **Three "not cited" remarks of the readers were wrong.** Gour-Friedland was already cited in
   `manycopy/paper.md` and `mc-fluct` (worker C); Sanyal-Sottile-Sturmfels, Bohnet-Waldraff et
   al. (2016), Eckert et al. and Tura et al. were already among the sources of `rebit/paper.md`.
   What was missing there was the 2017 paper on the truncated moment problem and Caves-Fuchs-
   Rungta.
4. **"Liebert et al. 2021, Thm 9"** is Liebert, Castillo, Labbé and Schilling (arXiv:2106.03918),
   Thm 9, Eq. (32), not Liebert-Schilling (arXiv:2010.06634) (workers A and D).
5. **Not confirmed again, so not cited in the nodes:** the v1 wording "symmetric (bosonic)
   subspace" of Tóth-Pitrik (only the scratch copy has it); whether Borsoni leaves the dual open;
   the sentence from Liebert's thesis (worker D did not re-read it; the advisor's check in
   section 2 stands).
6. **A derivation, not a citation** (worker D, unreviewed): Tóth-Pitrik's argument (S67) to
   (S73) appears to need only a permutation-invariant state, which would give a bound
   `(1 − 1/N) F_Q/4` for every `ρ`, beside the constant of `rf-fisher`. Recorded in
   `nodes/nv-novelty.md` as the worker's own; no statement was changed.
7. **Local copies still missing:** 116 folders that `refs/README.md` lists are absent in this
   checkout, among them the introduction's [9] to [14] and Wootters 1998 [3].
8. **Christandl-Schuch-Winter, where the mixture form is.** Eq. (13) of their Lemma 8 is a sum
   over Young labels; the mixture `∫ μ(α)|α⟩⟨α|⊗|α⟩⟨α| dα`, and "every separable state on
   Sym² takes this form", are at the end of the proof of that lemma (checked by the advisor in
   the local copy after the second citation check questioned it). Reader D's quotation is right;
   its location is the proof, not the equation.

## 8. A second, independent hunt (Muse, 2026-12-13): `muse.md`

A model of another provider was told to assume the density-functional statement is in print and
to find it where the six readers had not looked: forward-citation lists read by abstract
(OpenAlex, INSPIRE, Semantic Scholar), the optimal-transport, functional-theory, mean-field and
polynomial-optimisation dialects, the many-copy side, and work after 2024. **It found no
statement at level 2 or above for S3, S4 or S6 that this ledger lacks, and does not disagree with
any headline grade.** Its three smaller points, none checked by the advisor:

1. Wang 2025 (thesis, arXiv:2511.14822), Definition 2.6 and Proposition 2.13, states the pure
   against ensemble envelope for every generalised functional theory, at fixed particle number.
   It belongs beside Schilling 2018 in section 2, point 5, and is the same different statement.
2. Borsoni 2025, Proposition 1.4, is a stated identity between a roof and a quotient of a
   Kantorovich cost: level 3 for the primal side of S1 in optimal-transport words. On the dual,
   one case (Frobenius, order two) is settled by Miller; the others are open.
3. Tóth and Pitrik 2022 (arXiv:2209.09925) already state the variance roof as a problem over
   separable couplings with fixed marginals. It is the direct predecessor of their 2026 paper:
   level 2 in optimal-transport words for that one cost, level 1 for the energy reading.

Still weak evidence, and still one lead unread in full by anyone here: Raggio-Werner 1989.
