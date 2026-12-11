# Review of mc-largen — round 1
Reviewer: Claude Opus 5.5 (`claude-opus-5-5`), other provider than the author (GPT-6.2 Astra)
Verdict: FIX NEEDED

No statement of the node is false. The headline (Statements 1–2) is true and proved. The two
majors are about what the node says around it: the comparison with prior lower bounds on the cost
is missing, so the novelty is not stated at its true strength (M1), and the large-N step is not
explained in elementary terms (M2). Both are repairs of text, not of mathematics.

## Answers to the four questions of the brief

**1. Is the headline true? Yes.** I rebuilt Statements 1 and 2 step by step.

- *Statement 2, the witness (proved for every number of copies, not asserted).* For any `Z > 0`
  whose partial transpose has operator norm at most one, every separable (indeed every PPT) state
  `σ` on `n` copies has `Tr σ Z^{⊗n} = Tr σ^Γ (Z^Γ)^{⊗n} ≤ ‖Z^Γ‖^n ≤ 1`. The multiplicative
  quantity is `‖Z^Γ‖_∞`; the additive one is `log Z^{⊗n} = Σ_j (log Z)_j`. For a pure block ray
  `v`, relative entropy to its Schmidt-diagonal separable state is `s(v)`; measuring in the
  eigenbasis of `Z^{⊗n}` and the Gibbs (log-sum) inequality give `s(v) ≥ ⟨v|Σ_j (log₂Z)_j|v⟩`;
  averaging over any ensemble of `ρ^{⊗n}` gives `E_F(ρ^{⊗n}) ≥ n Tr ρ log₂ Z` for **every** `n`,
  hence `E_C(ρ) ≥ Tr ρ log₂ Z`. The limit in `m` is taken afterwards, on a quantity that already
  bounds `E_C`; no uniformity in `n` is needed. Correct.
- *The two moment bounds.* `H = D^Γ ≤ 3/2` for `0 ≤ D ≤ I` on a qubit times `B` (a qubit ray's
  partially transposed projector has positive part of trace `1 + √(p(1−p)) ≤ 3/2`): correct and
  tight (my search reaches 1.5 exactly, `smallcases.json`, part c). The complementary-subspace
  second-moment bound (the author's named weak point): `Tr(I−P)H² ≥ (Tr(I−P)H)²/r` because
  `I−P` also has rank `r` at half rank, and `Tr(I−P)H = r(p+v)`; hence `Tr ρH² ≤ w`. Correct.
  The scalar inequality (ratio `[−ln(1−λh)−λh]/h²` increasing in `h` for all `h < 1/λ`,
  negative `h` included) and the optimal `λ = v/(w+Bv)` give exactly the displayed `c_f`. Correct.
- *Passage to the almost-sure law (the second named weak point).* Fukuda–Nechita Prop. 2.6 (local
  copy, p. 9; Collins–Male) gives **almost sure** convergence of normalised traces and norms of
  every polynomial in a Haar `U_N` and deterministic matrices converging strongly; the matrix
  units `|i⟩⟨j| ⊗ I_m` qualify trivially, and `P^Γ = Σ_ij e_ij P e_ij` is such a polynomial. Prop.
  6.5 (p. 30, Eqs. (6.24), (6.34)) is stated only **in moments, i.e. for expectations** — the node
  says so ("Equation (6.34) alone computes expected moments") and identifies the almost-sure limit
  with it by boundedness. That is valid: the a.s. limit from 2.6 is deterministic and bounded, so it
  equals the limit of the expectations. Hypotheses: FN's `d ∼ tkn` is here `d = m`, `k = 2`, `n = m`,
  `t = 1/2` exactly. At `k = 2`, (6.24) is `D_{1/2}[b^{⊞3} ⊟ b]`, i.e. `X = ½(p₁+p₂+p₃−p₄)` with
  free projections of trace ½; with `1−p₄` this is `(Y−1)/2`, `Y` a free sum of four, whose density
  is Prop. 2.9, Eq. (2.29) at `T = 4`, `s = ½` (no atoms since `1 − Ts < 0`): I checked the formula
  in the local PDF text. Only traces of functions of `P^Γ` alone enter `p, v, w`, so weak
  convergence of its spectral law suffices; the indicator needs no atom at `X = 0`, true. The norm
  (strong) convergence is used only in the corollary, for `‖(P^Γ)₋‖ → (√3−1)/2`.
- *Constants, recomputed by a different route* (`scratch/review-mc-largen/limits.py`: the density of
  `X` obtained by solving the R-transform equation of four free symmetric Bernoulli variables
  numerically, not from (2.29)): ramp `c = 0.0199528669617…`, indicator `0.0167899299667…`, first
  bound `c₀ = 0.00942300391950…`, upper `2 − 1/ln2 = 0.557304959111…`, moments of `X` equal to
  `1/2, 1/2, 1/2, 35/64, 79/128` to 12 digits, corollary at `t = 0.499`: `0.00783804141878` against
  the planar minimum `2.1374282821e−5`. All agree with `runs/mc-largen/checks.json` to 1e-12. A grid
  over all ramps `clip((x₀−x)/width, 0, 1)` finds at best `0.0199540`: the author's ramp is
  essentially the optimum of this moment method.
- *Finite draws* (`finite.py`, scipy's Haar sampler, seeds 101/202/303 offset by `1000m`,
  `m = 2…512`): the operator `Z = I − λ f(P^Γ)^Γ` is admissible at every draw (`min eig Z ≥ 0.70`,
  spectrum of `Z^Γ` in `[0.63, 1]`, `max eig H ≤ 1.1 < 3/2`); the **direct** value `Tr ρ log₂ Z`
  exceeds the moment formula at every draw (by a factor 1.41–1.44 for `m ≥ 8`); at `m = 256, 512`
  the formula is `0.0199–0.0200`, the direct value `0.0283–0.0285` at the node's `λ` and
  `0.048` at the best scalar `λ`; the first six spectral moments of `P^Γ` match
  `1/2, 1/2, 1/2, 35/64, 79/128, 0.7168` to about `1e−3`. Positive already at `m = 2`. At `m = 2` (two qubits) the bound is below Wootters' `E_F` of the
  same state on every draw (`compare.json`), as it must be. The two-copy inequality
  `s(v) ≥ ⟨v|log₂Z⊗I + I⊗log₂Z|v⟩` survived 2000 random vectors and 20 BFGS searches for a
  violation (worst value −0.075, `smallcases.json`, part a).
- *"Almost surely a basis of product vectors", for every `m`: proved.* The Haar `m`-space is the
  kernel of an `m × 2m` complex Gaussian `(G₀ G₁)` (unitary invariance, full rank a.s.); the
  eigenvectors of `−G₁⁻¹G₀` give product vectors `(|0⟩ + z_i|1⟩) ⊗ v_i` in the kernel, independent
  when the eigenvalues are distinct, which fails only on the zero set of a nonzero polynomial.
  Checked numerically for `m = 2, 3, 5, 8, 20` (residual ≤ 1.2e−14, full rank).
- *Upper bound:* the equal-weight eigenbasis of `PQP` on `ran P`, dephasing, and the arcsine law
  (Prop. 2.9, Eq. (2.27), `s = t = ½`, atom ½ at zero removed on `ran P`): correct; my draws give
  `0.5562–0.5591` at `m = 256, 512`.

**2. Is it new?** In one sentence: *what is new is a proof that the cost of this random family is
bounded below uniformly in the dimension, by an explicit constant, for a support spanned by product
vectors — where every published bound that depends only on the support (Fukuda–Nechita's additivity
rates, Montanaro, Wang–Duan's `E_η`, Lami–Regula's tempered negativity) is exactly zero; the
inequality that does the work (Statement 2) is a short instance of a standard method (relative
entropy to PPT states, regularised through a multiplicative norm), and the large-N theory enters
only to evaluate its constant.* The details, from the local copies:

- (a) *Fukuda–Nechita.* Their Prop. 4.4 (p. 16) bounds minimum output entropies of `L^{⊗r}` by
  `−r log‖C_L^Γ‖`, `−r log‖M_L^Γ‖`, etc.; Thm. 5.5 gives `‖C^Γ‖ → 1` at `k = 2, t = ½`
  (`t + s ≥ 1`), and `‖M^Γ‖ → (1+√3)/2 > 1`. Both bounds are **zero** here, as they must be when the
  support contains product vectors. The headline is not a corollary of anything they print; they do
  print the law (6.24) that the node evaluates. The node's Statement 4, last step (the flagged
  conjugate state, `liminf E_C ≥ −log₂ v_{k,t}`), **is** an immediate corollary of their Prop. 4.4
  and Thm. 5.5 (plus the trivial remark that `C_{L̄}^Γ` is the complex conjugate of `C_L^Γ`); the
  node cites them for it, which is right, but it should say "immediate corollary".
- (b) *Montanaro* (local copy, Thm. 3): requires `min{r, d_A, d_B} ≥ 2(log₂ max)^{3/2}`, which a
  qubit factor violates; and it bounds the largest output eigenvalue, which is 1 here. Not
  applicable.
- (c) *Partial-transpose and PPT-type lower bounds* (fetched this round; see the list at the end):
  - `−log₂‖P^Γ‖`: valid as a lower bound on the cost of every state supported on `ran P` (it is
    Fukuda–Nechita Prop. 4.4, Eq. (4.23), which they attribute to Montanaro, with `H ≥ H_∞`), so the
    advisor's memory is right in form; but `‖P^Γ‖ ≥ 1` whenever `ran P` contains a product vector
    (test on `ā⊗b`), so it is zero here.
  - **Wang–Duan** (arXiv:1606.09421, PRL 119, 180506): their `E_η(ρ) = max −log₂‖Y^Γ‖_∞` s.t.
    `−Y ≤ P^Γ ≤ Y`, Eq. (4), Prop. 1 (`E_C ≥ E_R^{PPT,∞} ≥ E_η`; the advisor's memory was right:
    it is a lower bound on the LOCC cost). It depends on the support projection only and is at most
    `−log₂ max_{σ PPT} Tr Pσ = 0` here. Computed: `|E_η| ≤ 5e−4` (solver noise; all but one draw
    below `1e−7`) at `m = 2…6`.
  - **Lami–Regula** (arXiv:2111.02438, Eqs. (11)–(13), Theorem S7 and Remark S8: `E_C ≥ E_N^τ`). For a
    flat state the constraint `‖X‖ = Tr Xρ` forces `X = ‖X‖` on the support; a product vector
    `a⊗b` in the support then gives `‖X^Γ‖ ≥ ⟨ā b|X^Γ|ā b⟩ = Tr Xρ`, so `N_τ ≤ 1` and `E_N^τ ≤ 0`, for
    `ρ^{⊗n}` too. Computed: `|E_N^τ| ≤ 3e−7` at `m = 2…6`. Zero. Their stronger regularised quantity
    `L^τ_K` (Eq. (S47)) is zero as well: by (S14) a product state `w` in the support is in `K`, so
    `‖X‖ = Tr Xw ≤ 1`, and the tempered robustness vanishes on every `ρ^{⊗n}`.
  - **Wang–Jing–Zhu** (already in `refs/`, Theorem 1, Eq. (1), SDP (S9)/(S14)): `E_N^{1/2,2}` is
    positive on every NPT state, so on `τ_m` at each `m`. **It is larger than the node's finite
    bound on every draw with `m ≥ 3`**: `0.017–0.067` against `0.0085–0.032` at `m = 3…6`, `0.033–0.056`
    against `0.016–0.021` at `m = 8, 10, 12`, with no visible decrease (`compare.json`,
    `compare_larger.json`; the `m = 16` SDP exceeded the 4 GB cap; at `m = 2` the two are comparable, `0.0009–0.0074` against `0.0010–0.0050`). Nobody, including this node, has a bound on
    it uniform in `m`. So the node's contribution over WJZ is the proof of uniformity, not a better
    number.
  - **The mechanism.** Statement 2's witness `sup{Tr ρ log₂Z : Z > 0, ‖Z^Γ‖_∞ ≤ 1}` is the
    measured-relative-entropy version (variational formula, Berta–Fawzi–Tomamichel, local copy
    `refs/berta-2017-variational-1512.02615`) of the same chain that gives `E_η` (min-relative
    entropy) and WJZ (`D_{1/2}`). Since `Tr σZ^{⊗n} ≤ ‖σ^Γ‖₁‖Z^Γ‖^n`, it is even a lower bound on the
    regularised **Rains** bound, hence also on the PPT-assisted cost. I did not find this exact
    functional printed in the sources read; it should be presented as "proved here by a standard
    argument", with these three named.
- (d) **Yang–Horodecki–Horodecki–Synak-Radtke** (quant-ph/0506138, Theorem 2): `E_C(ρ) ≥ G_HV(ρ) > 0`
  for every entangled state, with a one-shot bound that is not computed and has no dimension
  control. The node adds an explicit constant uniform in `m`. **Christandl–Schuch–Winter** (local copy
  `refs/christandl-2009-antisymmetric-0910.4151`, Theorem 2: `E_C(α_d) ≥ log₂(4/3)` for every `d`) is
  the closest precedent for *a dimension-free lower bound on the cost of a family of growing
  dimension*; the node does not cite it. The difference: a random family, and a method (PPT-based)
  that fails on `α_d`.

*Is "a nontrivial statement about `E_C` from rigorous large-N theory" fair?* Partly. It is a
rigorous large-N statement about `E_C` (an almost-sure, dimension-free lower bound) and it is not
a corollary of prior work. But it is a lower bound only, small (`0.02` against an upper `0.557`,
and WJZ numerically two to three times as large at `m ≤ 12`); it says nothing about additivity, binding
or the failure of mean field; and the large-N theory computes a spectral constant of an elementary
witness rather than revealing structure of `E_C`. "A first rigorous large-N lower bound on the cost,
modest in size" is fair; "meets the bar" in the sense the user meant is, in my judgment, generous.

**3. Statements 3–6.**

- *Statement 3: true and proved.* Upper bound by hiding finite blocks among repeated copies
  (collision probability `≤ C(k,2)(l−1)/(n−1)`, checked); attainment by a supporting affine
  functional of the convex function `G` at the relatively interior `ρ`, feasible on every pure block
  because randomising the rung order is a local unitary. `G` is exactly Piani et al.'s broadcast
  regularisation applied to `E_F` (local copy, note 24 gives only the generic definition; their
  theorems concern mutual information): the attribution is correct. Raggio–Werner Def. II.1 is
  quoted correctly (scalar additional algebra). The remark that Statement 2's `log₂Z` also bounds
  `G(τ_m)` is right (the pure-state inequality holds on every vector). The converse "`E_C = G` ⇒
  `b = 0`" is correctly marked open.
- *Statement 4: true; the author is right about the inference.* `G(ω) ≤ s(Ψ)/2` by the swapped Bell
  pair, `E_F(ω) = E_F(α) ≥ S_min`, BCN Thms. 5.2 and 6.2 (both **almost sure**, local copy p. 18–19),
  so `E_F − G ≥ g/2 − o(1)` a.s.; the disjunction follows. The pair conversion I re-derived
  term by term (constant `2C`, linear `−4hC/D²` from `⟨Ω|X⊗I|Ω⟩ = Tr X/D`, quadratic `≤ 2Lh²/D²`,
  Bell weight `(2h−h²)/D²`, `C ∈ [F, F − log₂(1−η)]`), and the flag identity is BHPV Eq. (13)
  (checked locally). **The channel deficit cannot be fed into `mc-meanfield` Statement 4**: there
  `Δ = E_F(α)+E_F(β)−E_F(α⊗β)` is a deficit of roofs, and the Bell ray can carry weight at most
  `1/D²` in an ensemble of `α⊗ᾱ`. This touches **only the advisor's lead A** (and the conditional
  "Consequence" of prediction 5); the accepted `mc-meanfield` node uses `Δ` as a formation deficit
  throughout, its "Which state" paragraph claims only `Δ > 0` (via Pomeransky), and its
  Statement 5 carries the `1/d²` loss explicitly. Nothing there needs changing.
- *Statement 5: true as far as checked.* The occupation-number upper bound (typical subspace,
  `C(N+M−1, N) ≤ [e(1+M/N)]^N`, `E j = Nε_n`) and the random-phase lower bound (orthogonal
  occupation sectors, count entropy `≥ nNS − log₂N!`) give `(S−γ)₊` exactly. The phase
  fourth-moment `E q² = 2p² − Σ|c|⁴` and `H(p) − E H(q) ≤ 1` are right, so Bob's entropy density
  is `S(ρ_B)` for every `N(n)`, and the phase source's rate is `d + min(γ, S)`. House numbers
  `[0.165857, 0.811278]` reproduced. One citation is missing (minor m4).
- *Statement 6: true; partly vacuous.* `TC_A(ψ) ≤ Σ_j S(τ_j)` by monotonicity of relative entropy to
  the product of rung marginals; the rest is concavity. The "exclusion radius exists exactly when
  `b = 0`" is right but one direction is empty (minor m5).

**4. The refuted prediction (candidate E): the refutation is right.** Prediction 5(c) of
`explore/large-n/predictions.md` (§3, item 5) says `E_F(P_V/dim V) → S(x_*)`. At `k = 2, t = ½`
the planar minimum is `0` (product vectors) while `E_F ≥ E_C ≥ 0.0199` a.s.; 5(a)–(b) fail there
because product rays beat the Bell ray. The node's corollary at `t = 0.499` makes this
non-degenerate: no product ray exists there (a random proper subspace of the product-spanned space
misses its `m` product rays), the planar minimum is `2.14e−5` and the cost is `≥ 0.0078`. I checked
the coupling (first `r` and first `m` columns of the same `U_m`; the coupled sequence has
independent Haar marginals, so the almost-sure statement is about the right law), the width bound
`log₂(1 + 4b/3) → log₂√3`, and the rational margins (`u > 1/250`, `c₀ > 9/5000`, loss
`< 4/2500`, entropy `< 42e−6`). The node fairly says the prediction's intended regime (large `k`,
Bell-violating) is untested.

**Where the node disagrees with the brief's leads, the node is right**: lead A (order-one binding
from the channel deficit) is an invalid inference as explained; the node proves only the
disjunction and a `1/(D² log D)` binding, and says so.

## Blockers

None.

## Major issues

**M1. Prior work and the strength of the novelty claim** (paragraph "Closest results" after
Statement 2; first paragraph; `dag.md` row). The node names only Fukuda–Nechita and Wang–Jing–Zhu.
Rule 7 requires the closest prior results, read locally, with the difference. Missing: Wang–Duan's
`E_η` and Lami–Regula's tempered negativity (both lower bounds on the LOCC cost, both **zero** on
this state — say why: the support contains product vectors); the fact that Statement 2's witness
is a measured-relative-entropy relaxation of the regularised PPT relative entropy / Rains bound, of
the same family as `E_η` and WJZ; that WJZ's bound is **numerically larger** than the node's on the
same draws at small `m` (give the numbers from a run); Yang et al. (positivity for every entangled
state, no constant); Christandl–Schuch–Winter (dimension-free constant for the antisymmetric
family); Montanaro (hypotheses exclude a qubit factor). *Repair:* a short paragraph with these, a
comparison table on `τ_m` at small `m` (my `compare.py` is a template), and the headline's added
claim stated as "the first lower bound on `E_C` of this family uniform in `m`; positivity at each `m`
was known (WJZ, Yang et al.)". Also mark the last step of Statement 4 as an immediate corollary of
Fukuda–Nechita.

**M2. The large-N step is not elementary** (steps `law` and `upper` of Statement 1). The reader is
told that "strong asymptotic freeness" and "free projections" do the work but is never told what
freeness is, why the four summands appear, or what "faithful limiting trace" means. There is a
two-line elementary route the node should use: the transpose of a 2×2 matrix is
`X^T = ½(X + σ_xXσ_x − σ_yXσ_y + σ_zXσ_z)`, so `P^Γ = ½ Σ_a c_a (σ_a⊗I) P (σ_a⊗I)` with
`c = (1, 1, −1, 1)`: **four copies of the same random half-rank projection, rotated by the four Pauli
matrices** (identity checked numerically to `6e−17`). Because the Paulis are trace-orthogonal, these
four rotated copies become free in the limit; replacing the subtracted copy `−p` by `(1−p) − 1`
gives `(Y−1)/2` at once, which is Fukuda–Nechita's (6.24) at `k = 2` in two lines. "Free" can then be defined on the spot as "independently rotated in the large-`m`
limit, in the sense that every alternating product of centred pieces has vanishing normalised
trace", with the smallest example (two independently rotated half-rank projections, whose product
has the arcsine spectrum used in the upper bound). The same paragraph explains the density of `Y`
(four such projections added) and why the trace on the limit is faithful. Elsewhere the following
are used without definition on the spot: "contact", "fair flag", "orthogonal flag identity",
"unlike-pair supporting-plane criterion", "roof deficit" (Statement 4); "strong superadditivity",
"hashing", "one-way distillation", "maximally correlated" is defined (Statement 5); "Pomeransky's
criterion", "Bell-violating regime" (Candidates). Each needs one plain sentence or a pointer to the
dictionary entry by name.

## Minor issues and nits

- **m1** (Statement 2, step `tensor-witness`). The hypothesis `0 ≤ Z^Γ` is not used; `‖Z^Γ‖_∞ ≤ 1`
  suffices and is what makes the bound multiplicative. State the lemma in this natural form
  (`E_C(ρ) ≥ sup{Tr ρ log₂Z : Z > 0, ‖Z^Γ‖_∞ ≤ 1}`), and say that it also bounds the PPT-assisted
  cost and the regularised Rains bound (every separable state is PPT; `Tr σZ ≤ ‖σ^Γ‖₁‖Z^Γ‖`).
  Also say once that `Γ` on `n` copies transposes all of Alice's factors, so
  `(Z^{⊗n})^Γ = (Z^Γ)^{⊗n}`.
- **m2** (Statement 1, the constant). The moment relaxation loses about a factor 2.4: on my draws at
  `m = 256, 512` the same ramp witness has direct value `≈ 0.028` at the node's `λ` and `≈ 0.048` at
  the best `λ`, against the formula's `0.020` (`finite.json`). The limit of the direct value exists
  almost surely by the same Prop. 2.6 (it is a trace of continuous functions of a polynomial in
  `U` and the matrix units, with spectra in fixed intervals), but has no closed form. Worth one
  sentence: `0.02` is a feature of the relaxation, not of the method.
- **m3** (Statement 1, step `law`). "Uniform polynomial approximation ... including the negative
  part" is fine for continuous `f`; for the indicator the node uses the absence of an atom at zero in
  step `lower`. Say in step `law` that the a.s. convergence is weak convergence of the spectral law
  and that the indicator is handled by the no-atom remark.
- **m4** (Statement 5, step `gas-word`). "the exact correlated-support distillation formula" needs
  its converse (`D ≤ S(B) − S(AB)` on maximally correlated supports) cited by number, or pointed to
  `sh-rates-2` Statement 6(vi) if that is where it lives.
- **m5** (Statement 6). "An exclusion radius for any strict violation exists exactly when `b = 0`":
  when `b = 0` there is no violation, so the radius is vacuous. Say instead: when `b > 0`, strict
  violations exist at mean one-rung distance `l/n` from products of contacts, for every `n`.
- **m6** (first paragraph). "approximately 0.019953 and 0.557305" — add "the lower constant is a
  bound from two spectral moments, not an estimate of the cost". The `dag.md` row should carry the
  same qualifier.
- **m7** (Candidates A). "Pomeransky's criterion does give strict binding for each sufficiently
  large finite violating draw" — "violating" means "with a strict Bell-input violation at that
  finite `m`"; say so, since BCN's violation is a statement about the limit.
- **m8** (Statement 4, last step). `v_{k,t} < 1` requires `t < (k−1)/(2k)`; at `k = 2` this is
  `t < 1/4`, so the tensor-uniform bound says nothing about the headline state. One clause would
  prevent a reader from thinking Statement 4 re-proves Statement 1.

## The two standards

*Elementary.* Not met in the large-N step (M2); the witness inequality itself (Statement 2) is
elementary and well explained. The node is dense: Statements 4 and 5 are readable only with
`mc-meanfield`, `mc-fluct`, `mc-ladder` and `sh-rates-2` open. The register is far from
`rebit/summary.md`: there is no picture. One figure would carry the headline: the limiting density
of the eigenvalues of `P^Γ` with its negative tail shaded, and the ramp `f` drawn on it.

*From the Book.* The natural statement is two lines: (i) for every state, `E_C(ρ) ≥ Tr ρ log₂Z`
whenever `Z > 0` and `‖Z^Γ‖_∞ ≤ 1` (multiplicative norm, additive logarithm); (ii) for the flat
state on a Haar half-dimensional subspace of `C² ⊗ C^m`, the choice `Z = I − λ f(P^Γ)^Γ` and two
spectral moments of `P^Γ`, whose law is the free sum of four rotated copies of a half-rank
projection, give a constant independent of `m`. The node has exactly this content but buries (i)
inside Statement 2's proof and states (ii) through an opaque `c_f`. I would lead with (i) as the
theorem, then (ii), then the corollary. The proof is already short; the Pauli decomposition would
make the law of `P^Γ` a one-paragraph derivation instead of a citation.

## Checked (what I verified and how)

All code in `scratch/review-mc-largen/`, shares nothing with `src/mc-largen/`; each script header
gives its question and command; outputs `*.json` beside it.

- **Author's tests:** `bin/light -- .venv/bin/python -B -m pytest -q test/mc-largen` → 8 passed
  (`author_tests.log`).
- **`limits.py`:** limiting law of `P^Γ` by a different route (R-transform equation solved
  numerically), all constants of Statement 1, the corollary, Fukuda–Nechita's norm limits at
  `k = 2, t = ½`, the house interval of Statement 5; a search over ramps.
- **`finite.py`:** fresh Haar draws `m = 2…512`, three seeds each: admissibility of `Z`, the direct
  value against the formula, best scalar `λ`, first bound, upper bound, spectral moments.
- **`smallcases.py`:** two-copy pure-state inequality (random and BFGS-searched), product basis by
  the pencil, the `3/2` bound and its tightness.
- **`compare.py`, `compare_larger.py`:** Wang–Duan `E_η`, Lami–Regula `E_N^τ`, WJZ `E_N^{1/2,2}`, log
  negativity and the node's finite bound on the same draws, `m = 2…6` and `8, 10, 12` (`m = 16` killed by the 4 GB cap); Wootters'
  `E_F` at `m = 2`.
- **Spot-checks against `runs/mc-largen/checks.json`** (my value, then the run's): ramp lower
  `0.019952866961782 / 0.019952866961852`; indicator `0.016789929966761 / 0.016789929966813`; first
  `0.009423003919505 / 0.009423003919523`; `u = 0.017673364721449 / 0.017673364721482`; upper
  `0.5573049591110365 / 0.5573049591110366`; ramp `p = 0.43011393437594 / 0.43011393437638`; ramp
  `v = 0.06777369448977 / 0.06777369448988`; `t = 0.499`: `0.007838041418784 / 0.007838041418802`,
  `2.137428282056e−5 / 2.137428282048e−5`; house `0.165857027124403 / 0.165857027124403`,
  `0.811278124459133 / 0.811278124459133`. All agree to quadrature accuracy.
- **Sources read locally, by number:** Fukuda–Nechita Def. 2.5, Props. 2.6, 2.9 (Eqs. (2.27)–(2.29)),
  4.4 (Eq. (4.25)), 6.5 (Eqs. (6.24), (6.34)), Thm. 5.5 (Eqs. (5.24)–(5.25)); Belinschi–Collins–Nechita
  Thms. 5.2, 6.2, 6.3, Eq. (58); Montanaro Thm. 3; Piani et al. note 24 and Theorem 3; Raggio–Werner
  Def. II.1; BHPV Eq. (13); `mc-meanfield` Statements 4–5 and "Which state"; prediction 5; and the
  four papers fetched below.

**Not checked:** Statement 5's appeal to `sh-rates-2` Statement 6(vi) (read only as cited);
the strict sign in Statement 4's step `independent-flags` through `mc-fluct` Statement 1 (the pair
conversion gives it independently, which I did check); the author's numerical claims about BCN
thresholds 182/183 (tests pass). Statement 1's remark that every `0 ≤ f ≤ 1` continuous off a
null set of the limit law works is right by the same argument (finite bound for any `0 ≤ D ≤ I`,
then the portmanteau theorem); I tested only the two functions used. Whether the functional of m1
is printed somewhere I did not read (e.g. work on measured Rains quantities) is open.

## References fetched (by this reviewer, into `refs/`, not yet in `refs/README.md`)

- `refs/wang-2016-ppt-irreversibility-1606.09421/` — X. Wang, R. Duan, "Irreversibility of asymptotic
  entanglement manipulation under quantum operations completely preserving positivity of partial
  transpose", arXiv:1606.09421 (PRL 119, 180506 (2017)). Eq. (4), Prop. 1.
- `refs/lami-2021-no-second-law-2111.02438/` — L. Lami, B. Regula, "No second law of entanglement
  manipulation after all", arXiv:2111.02438. Eqs. (11)–(15), Prop. S5, Theorem S7, Remark S8.
- `refs/yang-2005-irreversibility-bound-quant-ph-0506138/` — D. Yang, M. Horodecki, R. Horodecki,
  B. Synak-Radtke, "Irreversibility for all bound entangled states", quant-ph/0506138
  (PRL 95, 190501 (2005)). Theorem 2.
- `refs/lami-2024-ppt-cost-2405.09613/` — L. Lami, F. A. Mele, B. Regula, "Computable entanglement
  cost under positive partial transpose operations", arXiv:2405.09613. Read for scope only: it
  concerns the zero-error PPT cost, which is not a lower bound on the LOCC cost (it equals the log
  negativity on pure states), so it does not bear on the headline.
