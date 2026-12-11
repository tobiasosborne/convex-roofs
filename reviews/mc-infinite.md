# Review of mc-infinite — round 1
Reviewer: Claude Opus 5.5
Verdict: FIX NEEDED

No statement of the node was found false. Every numbered statement (1–8), the two remarks
after Statement 2, the boundary example and the circle section were checked step by step, and
every cited theorem was opened in the local copy. Nothing in the proofs needs a new idea. The
verdict is FIX NEEDED for three major issues of presentation. They are about whether the reader
can follow the node and whether each statement says how strong it is. None of them is about
correctness.

Statements of `mc-ladder` assumed: **none**. The node cites no statement of `mc-ladder`. It uses
only the brief's notation `b`, `b_n` and proves for itself the one fact it needs about them,
`b = sup_n b_n` (subadditivity of `F_n`, step `density-fixed`). It re-derives two things that
`mc-ladder` states: the Koashi–Winter identity on `m` copies (`mc-ladder` Statement 8) and the
fact that `b > 0` survives small perturbations (`mc-ladder` Statement 6, used here through
continuity of `E_F`). See minor 12.

## Blockers

None.

## Major issues

**1. Notions used without an elementary definition (Statements 5 and 6, the type table).** The
brief requires every notion beyond linear algebra, probability, basic quantum mechanics and Fock
space to be defined on the spot, with its smallest example.
- *Maximal abelian* (Statement 6, QED step) is never defined. Yet it carries the only test of
  purity the node gives for a sharp record. Fix: "a commuting family in `M'` that no further
  element of `M'` commuting with all of it can enlarge". Smallest example: the diagonal 2×2
  matrices inside `M_2`, which is the two-pole record on one rung.
- *Asymptotic ratio set.* This is the object Araki–Woods Lemma 9.2 computes and the whole table
  rests on. It appears only as "the limiting ratios of weights of configurations differing on
  finite sets arbitrarily far away". Fix: two sentences, as in Araki–Woods Definition 3.2. A
  number `x ≥ 0` is in the set if there are infinitely many disjoint finite blocks, each carrying
  two disjoint sets of configurations that are matched one to one, such that matched weights
  have ratio close to `x` and the first sets have weights summing to infinity. Example: one qubit
  with weights `(1, t)/(1+t)`, where single flips give `t` and `1/t` and words give every power.
- *Type definitions.* They are present but too compressed for this reader. "Isometry from its
  range onto a proper subprojection" is a partial isometry, and the node never shows one. Fix:
  one smallest example of an infinite projection (the identity on `ℓ²`, moved by the one-sided
  shift onto a proper subspace), and one example of why a row of the table holds. The best
  candidate is the most surprising row, `II_∞` for a flat rung of rank `1 < r < d` (the
  physical rung at the disc centre). It has a three-line elementary proof that needs no
  Lemma 9.3. Let `E` be the limit of `P_V ⊗ … ⊗ P_V` on the first `n` rungs. Then `EΩ = Ω`, so
  `E ≠ 0`. If `M` had a faithful normal normalised trace, its restriction to the first `n` rungs
  would be the normalised matrix trace, so the trace of `E` would be `lim (r/d)^n = 0`, which is
  impossible. Hence `M` is not `II_1`. Since `EME` is the `II_1` support ladder, `M` is `II_∞`.
- *"Spin-factor classification"* (opening paragraph) is the wrong term: spin factors are Jordan
  algebras. Write "the Araki–Woods classification of infinite tensor products of matrix
  algebras".
- *Tomita's "distribution" and `M(μ)`* (Statement 6, cited for "maximal abelian ⇔ pure almost
  surely"). The node does not say what Tomita's hypothesis is, so the reader cannot check that
  it matches an orthogonal (sharp) decomposition. One sentence: "Tomita's distributions are the
  orthogonal measures, and `M(μ)` is the algebra of the record". I could not find Tomita's
  definition in the scan (pp. 88–93 read; see "Not checked").

**2. The headline is stated below its natural form, and one half of it is empty (Statement 2).**
- *The second formula carries no content beyond Hayden–Horodecki–Terhal.* Its lower bound
  `∫ e_m dμ ≥ F_m` is Jensen's inequality for the convex function `E_F`, and it holds for
  **every** decomposition of `ω`. The trivial decomposition `δ_ω` attains it, since
  `e_m(ω) = F_m` exactly. Restricting to pure preparations is therefore not what makes the
  formula true. As written, two formulas side by side suggest two characterisations; the second
  is `E_C = lim F_m/m` restated.
- *The first formula holds over all decompositions too.* The step `density-window` never uses
  purity: `E_F(σ) ≤ S(σ_A)` holds for mixed `σ`, as the node itself says ("Even for mixed
  conditional states …"). So the true statement is: **over all decompositions of `ω`, the least
  mean upper density of Alice's window entropy is `E_C`, and a decomposition into pure states
  with ordinary limits almost surely attains it.** Purity costs nothing. That is worth saying,
  and it is the precise sense in which "preparations" give `E_C` a home.
- *Say what kind of result it is.* It is a reformulation of the regularisation of
  Hayden–Horodecki–Terhal (Theorem 1, Eq. (7)) by Jensen's inequality plus a hand-made strong
  law of large numbers. What is new is the single law on the infinite chain that attains the
  bound with ordinary limits. The closing sentence of "References fetched" says this; it belongs
  in the statement.
- Fix: restate Statement 2 as above, and move the window-formation formula to a remark
  ("trivially attained by `δ_ω`").

**3. Strength markers, and what is old.**
- *Statement 6 is wrongly marked as a literature input.* The opening paragraph calls "the
  measurement correspondence" a literature input, but Statement 6 proves almost all of it here:
  decompositions ↔ effect families in `M'`, orthogonal ↔ projection-valued, and recovery of the
  label from the conditional state. Only "maximal abelian ⇔ pure almost surely" is cited
  (Tomita).
- *Statements proved here but old.* Each should be called old, with its source:
  - The step `stationary-event` (`τ = ω`) is the standard proof that a product state is
    extremal among translation-invariant states.
  - The commutant step follows Araki–Woods Lemma 6.10 step for step. The node says "the present
    case of"; fine.
  - The first half of Statement 6 is Halvorson Lemma 1 and Theorem 1 (themselves Tomita 1956;
    Bratteli–Robinson Lemma 4.1.21, as Halvorson says).
  - `J_m = mS(ρ_A) − F_m` is Koashi–Winter on `m` copies, which is `mc-ladder` Statement 8. It
    is also Benatti–Narnhofer–Uhlmann Eq. (5) in subalgebra language.
  - Statement 8 is an instance of the information-spectrum formula: the source is non-ergodic,
    and Matsumoto 2007 Theorem 2 gives the general rate. The node proves the rate directly,
    which is good, but should say so.
- *Statement 7's title overstates.* "The leg inclusion detects a saving invisible to the
  factor" promises more than `b = sup_m (J_m/m − J_1)`, which is `b_m = E_F − F_m/m` rewritten
  through Koashi–Winter, so it is true by definition. Say so, and keep the honest part: the
  factor, even together with its product state, cannot see `b`; adding Alice's local algebras
  gives back exactly the finite data `F_m`.
- *The first half of Statement 7.* Its content is: every spectrum is the spectrum of a
  separable state, which is diagonal in a product basis and so has `b = 0`. Hence `b` is not a
  function of the spectrum as soon as one state with `b > 0` exists. Say it in that one line;
  the construction of `ζ_t` only makes both members full rank.
- Fix: give each numbered statement one marker: *proved here (draft)*, *cited*, or *standard,
  proved here for completeness*, with the source.

## Minor issues and nits

1. **The boundary example depends on the window convention (after Statement 2).** On the
   one-sided window `[1, m]` the reflected Bell pairs give `a_m = m`, `e_m = 0`. This is
   verified (check 2 below). On the centred window `[1−m, m]`, which the node also uses, the
   same draws have **every pair inside**, so the window entropy is `0`. Say so. If an example
   for centred windows is wanted: pair radius `r` with `r + 3^k` inside each shell
   `3^k ≤ r < 3^{k+1}`, on each side of the origin. At `m = 2·3^k − 1` half the window is cut,
   so the upper density of Alice's entropy is at least `1/2` while the window formation stays 0
   (check 9: cut fraction 0.6000, 0.5294, …, 0.5000 for `k = 1, …, 8`).
2. **Formatting of Statement 7's proof.** The step `factor-pair` breaks in the middle of a
   citation: the claim ends at "(Hastings, Theorem 1, Eq." and the `pf` block begins "(8), and
   Shor, …". Move the citation into the `pf` block.
3. **Araki–Woods Lemma 9.2 and the pure rung.** Read literally (`i = j` allowed in its condition
   (ii)), Lemma 9.2 gives the ratio set `S_01 = {0,1}` for a pure rung. Araki–Woods themselves
   give `r_∞(R_0) = S_0 = {0}` and type `I_∞` (Definition 3.10, via Lemma 2.14). The node
   rightly treats `r = 1` by a direct argument (`M' = ℂ`, so `M = B(H)`). Add one sentence
   saying why Lemma 9.2 is not used there, so that nobody "simplifies" it later.
4. **Connes.** Theorem 3.6.1 and Corollary 3.6.3 are quoted correctly. Theorem 3.6.1: for
   `λ ∈ (0,1)` and an Araki–Woods factor, `λ ∈ r_∞ ⇔ λ ∈ S(M)`; Corollary 3.6.3: if
   `S(M) = {λ^n}⁻` then `M ≅ R_λ`. Two additions:
   - Cite also Connes's definition of `III_λ`, the opening paragraph of his Chapter IV: `M` is
     of type `III_λ` if `S(M) = {λ^n : n ∈ ℤ}⁻`, and of type `III_1` if `S(M) = [0, ∞)`.
   - Spell out the `III_1` row: if `r_∞ = [0, ∞)` then every `λ ∈ (0,1)` lies in `S(M)` by
     3.6.1, so `S(M) = [0, ∞)`.
5. **Steele.** The theorem (p. 94, Eq. (1.1)) gives only almost-sure convergence to an invariant
   limit. The mean formula is Fekete's lemma (stationarity makes `m ↦ ∫ a_m` subadditive) plus
   bounded convergence. "Division with remainder" is not needed; say "Fekete".
6. **"Infinite factors need no trace density of rank one for this test"** (end of Statement 6)
   is unclear. Replace it with the true and useful sentence: "For `r > 1` the reference algebra
   `M'` is of type `II_1` or `III` and has no minimal projections, so no effect is 'rank one'.
   Purity of a preparation cannot be read off its effects, as it can in finite volume
   (`fd-ensembles`); only the conditional states, or for sharp records maximal abelianness,
   decide it."
7. **Statement 1: why "probability one on the pure states" is the right notion.** The task asked
   for this, and the node answers only "meaningful even when limits of pure states are mixed".
   Add two reasons:
   - The windows of a pure infinite state are usually mixed, so purity can only be asked of the
     whole infinite state.
   - Here the state space is compact and metrizable and the pure states are a countable
     intersection of open sets (the node proves this). For such spaces the measures carried by
     the pure states are exactly the ones that admit no further refinement (Choquet's
     "maximal" measures). This is standard; mark it as such or cite it. With Statement 6 it is
     what makes "preparation" the same thing as "measurement of the purifying leg with
     unrefinable outcomes".
8. **Statement 8.**
   - "Whenever such laws exist": for a general stationary source, existence of a stationary
     pure preparation is not known here. Averaging the shifts of a pure preparation loses
     purity in the limit, as the node's own Bell-block example shows. List it under
     Unresolved.
   - Say also whether the mean density equals the operational rate for an **ergodic** source.
     The example is non-ergodic, which is exactly where information-spectrum rates and means
     differ. The ergodic case is the real open question.
9. **Matsumoto citation.** Give the paper: Matsumoto 2007, arXiv:0708.3129, Theorem 2; the local
   folder has no `abstract.txt`. Say that the proof of Statement 8 does not use it.
10. **Statement 4 deserves its one-line reason in the statement.** On the half-chain the "shift"
    is restriction to the rungs `2, 3, …`. A stationary law must give the restriction the same
    law as the whole state, so the restriction must be pure almost surely. A pure state whose
    restriction is pure splits off its first rung. That is the whole mechanism, and the reader
    should see it before the proof.
11. **Table caption.** "The algebras have the same ensemble data on the supported face" is
    unclear; delete it or say "preparations of `ω` on the physical ladder and on the support
    ladder are the same laws, since every window lies in `V^{⊗I}` almost surely (Statement 1)".
12. **Cross-references to `mc-ladder`.** Once that node is accepted, cite its Statement 8 for
    `J_m` and its Statement 6 for the stability of `b > 0` under the perturbation `ζ_t`, instead
    of re-deriving them.
13. **"Why a stationary minimum needs another argument."** Say what "converge in finite
    experiments" means: every function of finitely many window matrices has converging means,
    i.e. weak convergence of laws on `K`. One sentence explains why that suffices: such
    functions are dense in the continuous functions on `K`.
14. **Variance constant (step `density-growing`).** `Σ_{i≤k} i²/t_k² ≤ 2/k` is correct; the
    sharp constant is `4/3` asymptotically (check 7). Nit.
15. **`depends`.** Add `in-halvorson` (Halvorson is used) and drop nothing. `dag.md` has no row for
    `mc-infinite` yet (the advisor's).
16. **Unresolved, liminf.** The example of alternating intervals is at the disc centre, where
    `E_C = 0`. There the lower-limit problem is trivially solved, so the example shows only
    that ordinary limits can fail. Say this, so the reader does not take it as evidence about
    the lower-limit minimum.

## The two standards

**Elementary.** Defined well, from matrices:
- the quasi-local algebra, states as consistent density matrices, pure states, preparations;
- the purification picture of the cyclic representation, which is a good choice;
- weak closure, commutant (with the two-qubit example), centre and factor;
- orthogonal functionals, stationary and ergodic laws, entanglement-breaking maps.

Missing or too compressed: maximal abelian, asymptotic ratio set, the type classes (no smallest
example of an infinite projection), "spin factor", Tomita's "distribution" (major 1). Acceptable
with the examples given: "standard Borel space", "hyperfinite", the names
Gelfand–Naimark–Segal and Kingman.

**From the Book.**
- The natural headline is the one in major 2: one minimum over *all* decompositions of `ω`,
  attained by pure states, with ordinary limits.
- The short proof is already there. It is about ten lines: Jensen plus Fatou for the lower bound
  (step `density-window`) and the growing blocks for the upper bound.
- The most informative results of the node are not the headline but these three:
  - the stationary picture: two-sided gives infimum `E_C`, attained when some `F_k/k = E_C`;
    one-sided forces product rungs and gives `E_F`;
  - the boundary counterexample;
  - the distinction between mean density and operational rate for sources with memory.

  I would order the node so that these carry the story. The type table belongs in a short
  section titled by its conclusion: "the factor sees only the spectrum, so it cannot see `b`".
- "Is this the natural form?" should say plainly that the variational formula is
  Hayden–Horodecki–Terhal in infinite-volume language, and that its value is the explicit law
  and the stationary rigidity.

## Answers to the advisor's six points

1. **Headline.**
   - *Definition.* A preparation is a Borel probability measure on the state space `K` (weak
     topology: convergence of every window density matrix; compact and metrizable). Its mean is
     `ρ^{⊗I}` on every finite window, and it gives probability one to the set of pure states.
     That set is a countable intersection of open sets, so it is an event; the proof in
     Statement 1 is correct.
   - *The density* `limsup_m a_m/m` is an upper limit of continuous functions, hence Borel.
   - *(≥)* `F_m ≤ ∫ e_m ≤ ∫ a_m ≤ mL`: Jensen for the convex, closed epigraph of `E_F`
     (`rf-duality` Statement 1(a)), then `E_F(σ) ≤ S(σ_A)` by concavity. Reverse Fatou
     (functions bounded by `L`) and Hayden–Horodecki–Terhal Theorem 1, Eq. (7) finish it. This
     direction holds for every decomposition, pure or not.
   - *(≤) and attainment.* The measure is independent optimal finite ensembles of `ρ^{⊗k}` on
     consecutive blocks of length `k = 1, 2, 3, …` to the right of the origin, with
     single-rung ensembles on the left. These ensembles have finitely many atoms by
     `rf-duality` Statement 1(a). The convergence theorem is hand-made: Chebyshev along
     `k = j²`, the first Borel–Cantelli lemma, then squeezing between squares. Every hypothesis
     is met:
     - blocks independent by construction;
     - `0 ≤ X_i ≤ iL`;
     - `Y_k` nondecreasing because `X_i ≥ 0`;
     - `t_{(j+1)²}/t_{j²} → 1`;
     - `F_i/i → E_C` (Hayden–Horodecki–Terhal and Fekete).

     Partial blocks add at most `(k+1)L = O(√m)`. The window formation of
     (pure) ⊗ (mixed) is the pure part's entropy plus the formation of the mixed part,
     because every ray in the support of the product carries the pure factor. So both
     densities have ordinary limits `E_C` almost surely. Correct.
2. **Stationary statements.**
   - *Two-sided.* Kingman applies (Steele p. 94, Eq. (1.1): measure-preserving `θ`, integrable
     `g_n = a_n`, subadditivity holds); the mean formula is Fekete plus bounded convergence.
     `s_A ≥ E_C` almost surely follows by conditioning on the invariant event
     `{s_A < E_C}`. The conditional mean `τ` satisfies `qτ ≤ ω`, and `τ = ω` by
     averaging disjoint translates in the product state. Then Statement 2 gives the
     contradiction. Ergodicity of the random-offset block law holds (a tower of height `k`
     over an independent shift). Correct.
   - *Half-chain, reconstructed independently.*
     - Stationarity under "drop the first rung" gives, almost surely, that `η` and every tail
       `θ^jη` are pure.
     - If `η` and `θη` are pure, then for every effect `C` on rung 1 the functional
       `Y ↦ η(C ⊗ Y)` is positive and below the pure tail state, hence a multiple of it. So
       `η(X ⊗ Y) = η(X ⊗ I) η(I ⊗ Y)`, `η` splits off rung 1, and that rung is pure.
     - Iterating, `η` is a product of pure rungs. Their common one-rung law has mean `ρ`, so
       the density is at least `E_F(ρ)` (Birkhoff/Kingman plus convexity of the roof).
     - I tried to break it with random-offset Bell pairings and pure matrix-product-type
       states. Each fails at the first step: its tail is mixed with positive probability, and
       its law would have to give the tail the law of a pure state.

     The statement is true. What is surprising is the definition, not the physics: restriction
     does not preserve purity.
3. **Reflected Bell pairs.** Verified exactly for `m = 1, 2, 3` (check 2): `a_m = m`, window
   state a product across the legs (`e_m = 0`), and the uniform Bell mixture has product mean.
   The caveat: on centred windows `a = 0` (minor 1).
4. **Representation.**
   - *Factor.* Proved here, elementarily, and correctly: compression to finite windows, as in
     Araki–Woods Lemma 6.10, whose proof the node follows.
   - *Types.* Checked against the scans:
     - Araki–Woods Lemma 9.2 (constant eigenvalue lists, ratio set = smallest standard set
       containing the ratios);
     - Lemma 9.3 (with `Δ = 0` and ratio set `S_01` gives `R_0 ⊗ R_1`);
     - Theorem 9.1 with the remark for `x = 1` (`R_1` = hyperfinite `II_1`);
     - Theorem 7.6 and Definition 7.7 (`R_∞`);
     - Definition 3.10 (`R_x`; `R_0` type `I_∞`);
     - Connes 3.6.1 and 3.6.3, as in minor 4.
   - *Every row of the table is right:* pure gives `I_∞` (direct); flat full rank gives `II_1`;
     flat with zeros gives `II_∞` on the physical ladder and `II_1` on the support ladder;
     unequal weights give `III_{e^{-h}}` or `III_1`. For the `II_∞` row I also have the
     independent argument in major 1.
   - *The correspondence.*
     - Proved here: decompositions ↔ effect families in `M'`, one to one up to null sets
       (forward direction = Halvorson Lemma 1 and Theorem 1, Eq. (6), quoted correctly);
       orthogonal ↔ projection-valued with abelian record; label recovered from the
       conditional state.
     - Cited: maximal abelian ⇔ pure almost surely. Tomita p. 93, Corollary 1 says exactly
       this, for separable C*-algebras.
     - Not claimed, and false: every pure preparation is sharp. The node's trine shows this.
   - Bratteli–Robinson was not used. Nothing in the node depends on it.
5. **The pair.**
   - `σ` (diagonal in a product basis) has `b = 0`, **proved** (separable, so every `F_m = 0`).
   - `ζ_t` has `b ≥ Δ/8 > 0`, **proved**, conditional on the accepted `sh-reference`
     (Hastings–Shor existence). The bound chain checks: flags give
     `2E_F(ζ) − E_F(ζ^{⊗2}) ≥ Δ/2`, continuity keeps it `≥ Δ/4` for small `t`, so
     `b ≥ b_2 ≥ Δ/8`.
   - Both are known, not merely "not known". The positive one is non-constructive (dimension
     and spectrum unknown), which the node says.
   - The sentence is at its true strength and even stronger than asked: the representations
     *with* their product states are unitarily equivalent. As major 3 says, it is a one-line
     fact once any `b > 0` state exists.
6. **Elementary definitions.** See major 1 and "The two standards".

## Where the node disagrees with the brief's leads, who is right

- **"Is the entanglement with the rest of the ladder a boundary term?"** For individual
  preparations, no: it can be extensive (reflected pairs; shell pairs for centred windows). For
  the minimum it does not matter. The node is right.
- **"Translation-covariant preparations: attained? density constant?"**
  - Two-sided: the infimum is `E_C`. The density is constant for ergodic laws only (the fair
    mixture of the two disc-centre preparations gives densities 0 and 1). Attainment is open
    when every `F_k/k > E_C`.
  - One-sided: the lead fails: stationary pure laws are products, and the minimum is `E_F`.

  The node is right on all three.
- **Type cannot detect `b`.** Agreed, and the node strengthens it. Its strength is discussed in
  major 3.
- **Stationary sources give "an entanglement cost density".** As an operational cost this is
  false for non-ergodic sources: mean density `p`, rate 1 (Statement 8, proved). The node is
  right. The ergodic case is open (minor 8).

## Checked

- **The author's tests:** `bin/light -- .venv/bin/python -I -B -m pytest -q -p no:cacheprovider
  test/mc-infinite` gives `3 passed in 1.40s`, matching `runs/mc-infinite/checks.txt` (commit
  `632a1e3`). The tests check three finite examples exactly (sympy): the transposed event
  identity, the reflected Bell words, and the cut-pair counts. They test the examples, not the
  theorems; the theorems have no finite check.
- **My independent checks** (`scratch/review-mc-infinite/checks.py`, output `checks.out`;
  numpy, seed 20261211, tolerance 1e-9, 1e-6 for Wootters on pure states; no code shared with
  the author). Command: `bin/light -- .venv/bin/python -I -B
  scratch/review-mc-infinite/checks.py`. All pass.
  1. Boundary inequality `0 ≤ S(A) − E_F ≤ S(AB)` on 2000 random two-qubit states, rank 1–4,
     with `E_F` from Wootters' formula. Smallest slacks: `9.2e-10` and `−3.4e-8`, the latter
     at pure states (Wootters round-off).
  2. Reflected pairs for `m = 1, 2, 3`: `a_m = m` on `[1, m]`, `a = 0` on `[1−m, m]`, mean
     product.
  3. Stationary `2k`-block Bell pairings from global pure state vectors, with random Bell
     labels, all offsets, windows up to 10, `k = 1, 2, 3`. Window entropy equals the number of
     cut pairs, which is at most `2k`; every interval of length `≤ k` has exactly the product
     marginal.
  4. Two-branch source, `p ∈ {0.25, 0.6}`, `m = 1, …, 5`: `S(ν_A) ≥ pm` and `S(ν) ≤ h_2(p)`.
     Exact `E_F(ν_1)` = 0.117619 and 0.468996, inside `[p − h_2(p), p]`.
  5. The circle, 200 random points of the open disc:
     - the chord rays `±w + ix` with weights `(1 ± z/w)/2` average to `ρ`;
     - each ray has Alice entropy `F(|x|) = E_F` (Wootters in 4 dimensions);
     - `J_1 = h_2((1+z)/2) − F(|x|)`;
     - the two transposed effects are complementary rank-one projections and reproduce the
       ensemble through the purification;
     - the eigenvalue ratio is `(1−u)/(1+u)`.
  6. Trine at the centre: effects `2P/3` sum to `I`, prepare `I/2`, commutator norm 0.2722.
  7. `k Σ_{i≤k} i²/t_k² ≤ 2` exactly for `k ≤ 10^5` (maximum 1.333327).
  8. Event identity for a full-rank three-outcome effect family on a reference qubit, for a
     rank-2 state on `ℂ³`: the conditional states are mixed and sum to `ρ`.
  9. Centred-window shell pairing: cut fraction 0.6000, 0.5294, 0.5094, 0.5031, 0.5010,
     0.5003, 0.5001, 0.5000 at `m = 2·3^k − 1`.
- **Numbers of the node, spot-checked.** The node has no floating-point numbers and
  `runs/mc-infinite/` holds only the test record. I checked seven exact constants and claims:
  - the variance constant `2L²/k` (check 7);
  - the trine effects `2P/3` (check 6);
  - the type subscript `(1−u)/(1+u)` (check 5);
  - `J_m` on the circle (check 5 at `m = 1`, with additivity from Vidal–Dür–Cirac);
  - the bounds `pm − h_2(p) ≤ E_F(ν_m) ≤ pm` (check 4);
  - `a_m ≤ 2k` for the block pairing (check 3);
  - the dense example `(1,2,3)/6`: ratios 2, 3, 3/2 generate a dense group, since
    `ln 2/ln 3` is irrational. Correct.
- **Every step of Statements 1–8 reconstructed by hand.** Points that needed care:
  - the set of pure states is an event (midpoints of pairs at distance `≥ 1/k` form a compact
    set);
  - block products of pure states are pure;
  - the formation of (pure) ⊗ (mixed);
  - `τ = ω` by disjoint translates in the product state;
  - the commutant and centre via compressions;
  - the order isomorphism, positive functionals below `ω` ↔ effects in `M'`, preserves
    orthogonality, which is equivalent to the effect being a projection;
  - the label is recovered because `Ω` separates `M'`;
  - the half-chain splitting lemma;
  - Koashi–Winter on `m` copies;
  - the Schmidt-rank bound in Statement 8.
- **Citations, opened in the local copies:**
  - Araki–Woods Lemma 6.10 (p. 94), Theorem 3.9, Definition 3.10 (p. 68), Theorem 7.6 and
    Definition 7.7, Theorem 9.1 with remark, Lemmas 9.2–9.3 (pp. 112–113), and the list of
    standard sets `S_0, S_1, S_x, S_01, S_∞` (p. 52);
  - Connes Theorem 3.6.1, Corollary 3.6.3, Definition 3.1.1, and the definition of `III_λ`
    (Chapter IV, opening);
  - Tomita Theorem 7 (p. 91) and Corollary 1 (p. 93);
  - Steele, the theorem and Eq. (1.1), pp. 93–94;
  - Halvorson Lemma 1, Theorem 1 Eq. (6), Theorem 3 Eq. (27);
  - Hayden–Horodecki–Terhal Theorem 1, Eqs. (7)–(8);
  - Koashi–Winter Theorem 1, Eqs. (2)–(5);
  - Vidal–Dür–Cirac, the unnumbered Theorem with Eq. (12), and Example 1 (tracing out one leg
    is entanglement-breaking; "either leg" is correct by symmetry);
  - Ruskai Eqs. (1)–(3);
  - Benatti–Narnhofer–Uhlmann Definition 2.1 and Eqs. (2), (5);
  - Matsumoto 2007 Theorem 2;
  - `fd-ensembles` Statement 1, `rf-duality` Statement 1, `rf-continuity` (Lipschitz
    statement), `sh-reference` "Derivation from the cited existence result".

  All are quoted correctly. The fetched files are the papers named.
- **Not checked:**
  - Tomita's definition of "distribution" (not located in pages 88–93 of the scan);
  - Araki–Woods Lemma 2.14 and the proofs of the cited classification theorems;
  - whether `rf-continuity`'s hypothesis H3 is met by the entanglement entropy (taken from the
    accepted node; only continuity is needed, which is classical);
  - prior literature outside `refs/` on entanglement and type in infinite chains, and on the
    Connes–Narnhofer–Thirring entropy, whose building block is the subalgebra entropy that
    `J_m` equals. These are leads for the author to fetch and read, not claims of mine;
  - the open lower-limit and stationary-attainment questions.

---

# Round 2

Reviewer: Claude Opus 5.5
Verdict: **ACCEPT WITH LISTED WORDING** (W1–W3 below, to be applied as written, without another round)

No statement is false. Every new proof was rebuilt by hand. Every new citation was checked against the
local scan, by page. The three wording changes below correct one citation that says slightly more than
its source, state the node's own new result in its introduction, and remove one claim of a check that has
no file behind it in the repository.

## Round-1 issues

| Round 1 | Status in the revision |
|---|---|
| M1 undefined notions | **Applied.** Defined where first used: maximal abelian (Statement 6, with the diagonal of `M_2`); minimal, finite and infinite projection, partial isometry (the shift on `ℓ²`); types I, II_1, II_∞, III, each with a smallest example; faithful normal trace; the ratio test on words (Statement 5, QED); Connes's `S(M)` (illustrated by `X ↦ HXH⁻¹`); Tomita's distribution, record algebra and pre-spectral condition. "Spin factor" is gone. The II_∞ row now has the elementary proof. |
| M2 headline | **Applied.** Statement 2 now minimises over all decompositions, with pure attainment. Window formation is a remark explained by `δ_ω`. The introduction calls the result a reformulation of Hayden–Horodecki–Terhal. |
| M3 strength and what is old | **Applied.** Every numbered statement opens with its strength and its source. Statement 7 is retitled, carries the one-line spectral argument, and marks `J_m` as Koashi–Winter. The `mc-ladder` cross-references are marked draft, and nothing depends on them. |
| minors 1–16 | **All applied**: centred windows (1), proof formatting (2), the pure rung (3), Connes definition and `III_1` (4), Fekete (5), no minimal projections in `M'` (6), refinement test (7), ergodic and existence questions under Unresolved (8), Matsumoto citation (9), the mechanism of Statement 4 stated first (10), table caption (11), `mc-ladder` cross-references (12), weak convergence (13), exact variance (14), `in-halvorson` (15), the liminf example's reach (16). |
| My suggested wording on Tomita | **Declined by the author, rightly.** See point 4 below. |

## Point 2: the new headline and "exactly when"

**The minimum over all decompositions.** Both bounds were reconstructed.
- *Lower bound.* `F_m ≤ ∫ e_m ≤ ∫ a_m`, by Jensen for `E_F` and `E_F(σ) ≤ S(σ_A)`, which holds for
  mixed `σ` too. Then reverse Fatou and Hayden–Horodecki–Terhal. Purity is never used.
- *Upper bound.* Unchanged from round 1 (correct): growing independent optimal blocks, Chebyshev along
  `k = j²`, Borel–Cantelli, squeezing.

**"A decomposition minimises exactly when `s̄_A = E_C` almost surely."**
- *(⇐)* Trivial.
- *(⇒)* This is the new content: **for every decomposition of `ω`, `s̄_A ≥ E_C` almost surely.**
  Reconstruction:
  1. Condition on an event `C` with `q = μ(C) > 0`. By Statement 6 (whose proof does not use
     Statement 2), the conditional mean is the vector state of `ξ = Q(C)^{1/2}Ω/√q` in the product
     space. This uses `Q(C) ∈ M'`.
  2. Choose a unit vector `v`, changed from `Ω` only on `[−k, k]`, with `‖v − ξ‖ ≤ ε`. On every
     interval `J` outside `[−k, k]` the vector `v` has exactly the product marginal. Hence
     `½‖τ_J − ω_J‖₁ ≤ √(1 − |⟨v,ξ⟩|²) ≤ ‖v − ξ‖ ≤ ε`, uniformly in the length of `J`. (Here
     `2 − 2x ≥ 1 − x²`.)
  3. Take `J = [k+1, m]`. Then `𝔼[a_m | C] ≥ 𝔼[a_J | C] − kL` (Araki–Lieb and subadditivity) and
     `𝔼[a_J | C] ≥ E_F(τ_J)` (Jensen).
  4. Winter, Corollary 4 (checked in the local copy: `½‖ρ−σ‖₁ ≤ ε`, `δ = √(ε(2−ε))`,
     `|E_F(ρ)−E_F(σ)| ≤ δ log d + (1+δ)h(δ/(1+δ))`, with `d` the smaller local dimension, here at
     most `d_A^{m−k}`) gives `E_F(τ_J) ≥ F_{m−k} − δ(m−k)L − O(1)`.
  5. Divide by `m`, let `m → ∞` and then `ε → 0`: `liminf_m 𝔼[a_m/m | C] ≥ E_C`. Reverse Fatou
     (`a_m/m ≤ L`) gives `𝔼[s̄_A | C] ≥ E_C`. With `C = {s̄_A < E_C}` this forces `μ(C) = 0`.

  The proof is complete. The class is **all Borel probability measures on the state space with mean
  `ω`**: pure or mixed outcomes, stationary or not.
- *Convergence in mean for a minimiser.* The positive part of `a_m/m − E_C` tends to 0 almost surely
  and, by boundedness, in mean. The negative part has mean no larger, since `𝔼 a_m/m ≥ F_m/m ≥ E_C`.
  Correct.

**What the node claims beyond Hayden–Horodecki–Terhal, and whether that is fair.** The introduction
says the node "reformulates the known cost and gives an attaining preparation … neither a new
numerical value nor a new criterion for binding". This is fair but slightly undersold. The
almost-sure lower bound is a genuinely infinite-volume statement: it holds draw by draw, for every
decomposition, and its proof uses that conditional means look like the product state far from the
origin. Hayden–Horodecki–Terhal contains nothing like it. W2 adds one sentence.

## Point 3: half-chain, centred windows, constants

- **Half-chain.**
  - *Pure outcomes force `E_F`.* Unchanged and correct; reconstructed in round 1.
  - *Mixed outcomes restore `E_C`.* Restricting the two-sided random-offset `k`-block laws to `ℕ`
    works:
    - restriction commutes with the shifts (`R∘θ_ℤ = θ_ℕ∘R` with the node's convention);
    - it keeps the mean and every `[1, m]` marginal;
    - the inverse image of a `θ_ℕ`-invariant event is `θ_ℤ`-invariant, so ergodicity passes;
    - the rates are `F_k/k → E_C`, and the window bound gives the matching lower bound.

    "Purity changes the stationary half-chain answer exactly when `b > 0`" is correct.
- **Centred windows.** The reflected Bell pairs give `a = 0` on `[1−m, m]` (round-1 check 2). The
  shell pairing is the radius shells `[s, 3s−1]`, `s = 3^k`, with `s+i ↔ 2s+i`. Its per-side cut
  count `min(m−s+1, 3s−1−m)` was confirmed by enumeration for every `m` with `s ≤ m < 3s`,
  `k ≤ 6`. The peaks `s/(2s−1)` are 1, 3/5, 9/17, 27/53, 81/161, 243/485, 729/1457, tending to
  `1/2`, and there are no cuts at `m = 3s−1`. So the upper density is `1/2`, the lower density 0,
  and the window formation is 0. Correct.
- **Variance constant.** `Σ_{i≤k} i²/t_k² = 2(2k+1)/(3k(k+1)) ≤ 4/(3k)`, verified in exact
  rationals for `k ≤ 3000` and by algebra (`4k+2 ≤ 4k+4`). The summed bound `4L²/(3ε²) Σ j⁻²`
  follows. Correct.

## Point 4: Tomita's "distribution" — ruling

**The author is right and my round-1 suggestion was wrong.** Tomita p. 78 (PDF p. 17), "Terms and
notations 4", reads: "A regular measure μ on Ω with the total mass 1 is said to be a *distribution*."
Nothing there requires orthogonality.
- The orthogonal (sharp) measures correspond to Tomita's **pre-spectral** distributions, Definition
  1.7, p. 85. There the Fourier induction `x ↦ ∫ x_ω dμ` must be an isometry of `L²(μ)` onto
  `L²(m_μ)`.
- The record algebra `M(μ)` is the bounded measurable functions acting on `L²(μ)` (Corollary on
  p. 84, after Proposition 1.3).
- Corollary 1, p. 93, concerns maximal abelianness in the commutant **on the field space `L²(μ)`**.

The revised Statement 6 handles this correctly. For a sharp, state-labelled law it proves that the
map `J: π(O)Ω ↦ (η ↦ π_η(O)Ω_η)` is unitary onto the field space, and it transports Tomita's
`M(μ)` to the sharp record in `M'`. I checked the steps:
- `J` is isometric by the mean identity;
- `J*P_CJ = Q(C)`;
- `‖(I−JJ*)P_CJv‖² = ⟨v, (Q−Q²)v⟩ = 0` for a projection `Q`;
- density follows from a countable list of local matrices.

So the transfer to `M'` is proved. The trine is a Tomita distribution with pure outcomes that is not
pre-spectral. Check (c) below shows this on one qubit: `J` is an isometry of rank 4 into a field
space of dimension 6, while for the two poles the rank equals the field dimension, 4.

## Point 5: Mosonyi (2005)

The local PDF is the named thesis (Leuven 2005, promoters Fannes and Petz; title page viewed). Its
text layer is indeed defective; I read printed p. 61 (PDF p. 67) from the image.
- Theorem 5.1.2: a state is ergodic, i.e. extremal among translation-invariant states (defined in
  the paragraph above it), if and only if `lim (1/n) Σ_k φ(a γ^k(b)) = φ(a)φ(b)`, Eq. (5.9).
- Example 5.1.3: the product state `ρ^{⊗∞}` "is always ergodic, as easily seen from the
  characterization (5.9)".

The node uses this for: an invariant `τ` with `qτ ≤ ω` equals `ω`. That follows from extremality,
since `ω = qτ + (1−q)·(ω−qτ)/(1−q)` is a mixture of invariant states. The citation supports the use.
The node also keeps its own two-line proof.

## Point 6: definitions, strength markers, open items

- **Definitions.** Every operator-algebra notion is now defined in words, with an example, where it
  is first needed. One exception: the ratio set `r_∞` is named in step `representation-finite-types`
  a few lines before it is defined in the QED step. W1 adds the pointer.
- **Strength markers.** Every numbered statement carries one: proved here (draft); standard, proved
  here for completeness; or cited with theorem number.
- **Open items.** All are stated as open, and nothing leans on them:
  - stationary attainment when every `F_k/k > E_C`: Statement 3 claims only the infimum, and
    attainment only when some `F_k/k = E_C`;
  - the lower-limit problem for `E_C > 0`: Statement 2 uses upper limits only;
  - existence of stationary pure preparations, and the ergodic-source rate: Statement 8 says
    "whenever such laws exist" and proves only the non-ergodic example;
  - a one-rung characterisation of binding: not claimed.

## Listed wording (apply as written)

**W1** (Statement 5, step `representation-finite-types`, end of "One-dimensional support"). Definition
3.10 of Araki–Woods is the qubit case, so the citation as written says more than its source.
Replace

> The repeated-weight argument must treat this case separately because there is only one positive word on any block, so two disjoint positive words cannot realise the ratio $1$. Araki–Woods, Lemma 2.14 and Definition 3.10, give $r_\infty(R_0)=\{0\}$ for this physical ladder with $d>1$.

with

> The repeated-weight argument (the ratio test of the last step below) must treat this case separately because there is only one positive word on any block, so two disjoint positive words cannot realise the ratio $1$. Araki–Woods, Lemma 2.14 and Definition 3.10, give $r_\infty(R_0)=\{0\}$ and type $\mathrm I_\infty$ for the pure qubit ladder ($d=2$). For every $d>1$ the factor is the algebra of all bounded operators on an infinite-dimensional separable space, hence isomorphic to that one.

**W2** (opening, second paragraph). This states the almost-sure lower bound, the node's own new
result. Replace

> A single law on pure states attains it with an ordinary limit almost surely.

with

> A single law on pure states attains it with an ordinary limit almost surely. Conversely, in every decomposition almost every draw has upper density at least this number, because conditioning on an event changes the mean state only negligibly far from the origin.

and replace

> This reformulates the known cost and gives an attaining preparation.

with

> This reformulates the known cost, gives an attaining preparation and adds the almost-sure lower bound for every draw.

**W3** ("How it was checked"). The sentence claims checks that exist nowhere in `test/`, `runs/` or
`scratch/mc-infinite/` (that folder is empty). Replace

> The centred-shell cut formula was checked independently by enumerating cuts, and the variance constant by summing squares in exact rational arithmetic.

with

> The centred-shell cut formula and the variance constant are elementary counts proved in the text; review round 2 confirmed both by enumeration (`reviews/mc-infinite.md`).

## Checked (round 2)

- **Author's tests.** `bin/light -- .venv/bin/python -I -B -m pytest -q -p no:cacheprovider
  test/mc-infinite` gives `3 passed`. `test/` and `runs/` are unchanged since round 1.
- **New checks.** `scratch/review-mc-infinite/checks2.py`, output `checks2.out`, run with
  `bin/light -- .venv/bin/python -I -B scratch/review-mc-infinite/checks2.py`. No code is shared
  with the author or with round 1. All pass:
  - (a) the shell cut formula, peaks and zeros, by enumeration;
  - (b) the variance identity and bound, in exact rationals for `k ≤ 3000`;
  - (c) the field space against the cyclic space for two poles and for the trine (Tomita's
    pre-spectral condition);
  - (d) `|S(A_{1..m}) − S(A_{k+1..m})| ≤ k log₂ d_A` on 300 random states; the largest excess was
    −0.875.
- **Proofs rebuilt by hand.**
  - the refinement test of Statement 1, including the nested-cover measurable choice;
  - the almost-sure lower bound and the "exactly when" of Statement 2;
  - the half-chain mixed-outcome infimum;
  - the three elementary type rows: `r = 1` by compression; flat full rank by the extended trace
    identity, faithfulness through the reference matrices, and exclusion of types I and III; flat
    with kernel by the corner `EME` and `τ(E) ≤ (r/d)^{2n+1}`;
  - the absence of minimal projections in `M'` (Araki–Woods Eq. (2.10), checked: a factor cut down
    by a projection of its commutant is isomorphic to it);
  - the unitary `J` of Statement 6.
- **Citations opened.**
  - Winter Corollary 4;
  - Mosonyi Theorem 5.1.2, Eq. (5.9) and Example 5.1.3;
  - Tomita p. 78 (Terms and notations 4), p. 84 (Corollary), p. 85 (Definition 1.7), p. 93
    (Corollary 1);
  - Connes Corollary 3.2.3(a): `S(M) ∩ ℝ*₊` is a closed multiplicative subgroup;
  - Araki–Woods Definitions 2.4–2.6 and Eq. (2.10);
  - Halvorson Eq. (2), the barycentre.

  All are quoted correctly.
- **Not checked.**
  - the proofs inside the cited classification theorems;
  - Tomita's proof of Corollary 1;
  - the open questions the node lists.
