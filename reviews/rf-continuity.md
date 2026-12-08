# Review of rf-continuity — round 1
Reviewer: Claude Opus 5.5
Verdict: FIX NEEDED

The mathematics is correct. Every step was checked and I found no false statement and no gap in the
proof. The verdict is FIX NEEDED for two reasons. The proof uses compactness and uniform continuity
without explaining them, and the house rules make that a major issue. The prior-work remark also
presents a cited theorem as established when the argument behind it is unsound. Both fixes are short.

## Blockers
None.

## Major issues
1. **Compactness and uniform continuity are used but never explained (elementary standard).** These
   notions are used in steps ⟨1⟩1 ("so U is compact"), ⟨1⟩3 ("bounded… every convergent
   subsequence… compactness in finite dimensions gives convergence of the whole sequence"; "jointly
   continuous on the compact product… hence uniformly continuous"). The whole proof rests on them,
   and neither the node nor `dictionary.tex` defines them (the dictionary only says that the pure
   states form "a closed bounded set of matrices"). *Fix:* add one sentence under H1, for example:
   "A set of matrices is *compact* if it is closed and bounded. Then every sequence in it has a
   convergent subsequence with limit in the set (Bolzano–Weierstrass). A continuous function on it
   attains its maximum and is uniformly continuous: for every ε there is δ with |C(a)−C(b)|<ε whenever
   |a−b|<δ." The bound `max_v |C(σ,v)−C(ρ,v)| → 0` then follows in one line.
2. **The prior-work remark presents Bucicovschi–Lebl Thm 6.1 as established, but its argument is
   unsound for every system that has entanglement.** I read `refs/bucicovschi-2013-…/paper.txt` §6.
   Theorem 6.1 has no proof of its own. It is called "a consequence of our results", and §6 prepares
   it with the sentence "Therefore the pure states are the relative boundary of the set of all
   states" (inferred from `Tr ρ² ≤ 1` with equality iff pure). That is true only for `d = 2`. For
   `d ≥ 3` the relative boundary is all rank-deficient states. Their Theorem 1.1 and Corollary 1.3
   need the cost to be given on the whole relative boundary, so they do not apply. Every bipartite
   system has `d ≥ 4`, so the cited argument does not cover a single case of entanglement. The
   conclusion is still true, and this node proves it. The remark should say plainly that this node
   gives the proof Thm 6.1 lacks, for any continuous cost. Two more prior results belong in the
   remark:
   - **Uhlmann 2010, Example 3, eqs. (18)–(20)** (`refs/uhlmann-2011-…`) uses the same device,
     `ω = Σ √ω|ψ_j⟩⟨ψ_j|√ω` over all bases, and the same compactness argument for attainment. It
     stops at bases (`d` columns), so its `G_1` is only a roof extension and not the convex roof. The
     node's lists of length `d²` summing to `I` are what turn Uhlmann's device into the roof itself.
     Name this as the closest prior construction.
   - **Shirokov** has studied continuity of convex roofs through the "stability" of the state space,
     that is, openness of the map from ensembles to their average: M. E. Shirokov, "On properties
     of the space of quantum states and their application to construction of entanglement
     monotones", arXiv:0804.1515, and math-ph/0607019. *I have not read these; they are not in
     `refs/`.* I know of them only from a web search, which says that stability of the state space
     was used to prove continuity of convex-roof entanglement monotones. They must be fetched and read
     before they are cited. If they confirm this, they are the true closest prior result, and step
     ⟨1⟩2–⟨1⟩3 is a short, self-contained proof of that stability: every ensemble of `ρ` moves
     continuously to an ensemble of each nearby `σ`, `x_i ↦ √σ ρ^{-1/2} x_i`.

## Minor issues and nits
- Step ⟨1⟩2 uses the `r²` bound of `rf-duality` only to fit the list into `L = d²` slots. Taking
  `L = d² + d` (or any `L ≥ r² + d − r`; Carathéodory's `r²+1` would also do with `L = d²+d`) makes
  this node independent of the sharp count and of the contact argument. The only fact it then needs
  from `rf-duality` is that the minimum is attained by a finite ensemble.
- Step ⟨1⟩1 should say in one clause that the rays of the columns `√σ v_i` lie in `supp σ`, so
  that the preparation counts for the dictionary's `𝓜(σ)`. This is the kernel argument of
  `rf-duality` ⟨1⟩2, used silently.
- Step ⟨1⟩4: equality in the supremum uses `R_f(P) = f(P)` at pure `P`, which is `rf-duality`
  ⟨1⟩2. Cite it.
- The example after the proof ("Any change of its ray has vanishing effect…") is right but vague.
  Better: the cost of the second column is at most `‖f‖_∞⟨1|σ|1⟩`.
- The Check paragraph numbers (0.5, 0.0009765625, 5.55e-17, 4.44e-16, 0.125) are typed by hand from
  the script output. Rule 6 asks for numbers from `runs/` or the script. I confirmed they match the
  script output exactly (see Checked).
- The Check's family shows something the node should state: here `f(P) = −√Tr(QP) = −dist(P,P_0)`
  is 1-Lipschitz for the dictionary's distance, yet `R_f(σ) = −√⟨1|σ|1⟩`. That is only
  ½-Hölder at the rank drop: `|ΔR| = √t` while `‖σ−P_0‖_1 = 2t`. So continuity cannot be upgraded
  to a Lipschitz bound in the trace norm, even for Lipschitz costs. One sentence would prevent a
  downstream node from assuming one.

## The two standards
**Elementary.** Notions used without definition on the spot or in the dictionary: *compact* (and
Bolzano–Weierstrass), *uniformly continuous*, *jointly continuous*. That is major issue 1. "Positive
square root", its uniqueness and "column" are linear algebra, so they are fine. No other jargon.

**From the Book.** The statement is the natural one, and the "list of columns" proof is short and
pleasant. The remark "Is this the natural form?" is present but could name the idea it uses: the
average map from ensembles to states is open, and that openness is exactly what continuity needs.
What I would change: make the statement quantitative. The same construction gives a modulus almost
for free. *This is my own sketch, unreviewed and checked only numerically:* if `f` is Lipschitz for
`dist` with constant `Lip f`, then for all states `σ, ρ` on `C^d`,
`|R_f(σ) − R_f(ρ)| ≤ (osc f + Lip f)·‖√σ − √ρ‖_2 ≤ (osc f + Lip f)·‖σ − ρ‖_1^{1/2}`.
The constant does not depend on `d` or `λ_min`. Sketch: compare `F_f(√σ v_i)` with
`F_f(√ρ v_i)`, shift `f` by a constant so that `‖f‖_∞ = osc f/2`, and use
`|y|·dist(x̂,ŷ) ≤ |x−y|` and Cauchy–Schwarz with `Σ|(√σ−√ρ)v_i|² = ‖√σ−√ρ‖_2²`. The last
inequality is Powers–Størmer. The Check's example shows that the exponent ½ cannot be improved.
`al-grid` and `an-ldp` will need such a modulus, so it is worth having here.

## Checked
- Read the node, the dictionary, the `dag.md` row, the task file (`waves/wave-02-tasks/rf-duality.md`
  item 4) and the plan item A2. The node's statement matches the task (continuity on all states of
  `C^d` across rank changes, and the uniform bound with equality in the supremum). Nothing was
  weakened.
- Step ⟨1⟩1: if `Σ v_iv_i† = I` then `Σ (√σv_i)(√σv_i)† = σ`, and the weights `|√σ v_i|²` sum to
  `Tr σ = 1`, so `C_f(σ,v) ≥ R_f(σ)`. Correct.
- Step ⟨1⟩2: `v_i = ρ^{-1/2}x_i` gives `Σ v_iv_i† = Π_V`. Completing with a basis of `V^⊥` gives `I`,
  and `√ρ` kills `V^⊥` and sends `v_i` back to `x_i`. The count `k + d − r ≤ r² + d − r ≤ d²` holds
  because `r² − r ≤ d² − d` for `r ≤ d`. Correct.
- Step ⟨1⟩3: `|F_f(x)| ≤ ‖f‖_∞|x|²` gives continuity at 0. The square root is continuous by the
  subsequence argument, and `|min_v A − min_v B| ≤ max_v|A − B|`. Correct.
- Step ⟨1⟩4: correct, and the equality at a pure maximiser of `|f − g|` is correct.
- Prior work: read `refs/bucicovschi-2013-convex-extensions-1012.5796/paper.txt` (Thm 1.1, Cor 1.3,
  §6, Thm 6.1; the misidentification of the boundary is in §6, before eq. (34)) and
  `refs/uhlmann-2011-roofs-convexity-1108.3218/paper.txt` Example 3, eqs. (18)–(21). Shirokov: web
  search only (arXiv:0804.1515, math-ph/0607019), not read.
- Ran `bin/light -- .venv/bin/python test/rf-continuity/check_rf-continuity.py` (0.16 s): "10 full-rank
  states approach |0>: roof error 0.5 to 0.0009765625; endpoint 0. Max primal/dual gap 5.55e-17, max
  mean residual 4.44e-16 … Max perturbation 0.125, uniform norm 0.125." This matches the node. I checked
  the closed form `R_f(σ) = −√⟨1|σ|1⟩` by hand: the tangent `−(q+t)/(2√t) ≤ −√q` by the AM–GM
  inequality, with equality at `q = t`. Every coherence allowed by positivity is reached by mixing
  rays with `q = t`.
- My scratch file `scratch/review-rf-duality/stress.py`, part 4: the suggested modulus with
  `osc f + Lip f = 2` on the closed form, over 20000 random qubit pairs (seed 7, 30% with one
  endpoint at `P_0`). The largest ratio of left side to right side was 0.495 (it must be ≤ 1).
  Also `|ΔR| = √t` against `‖σ − P_0‖_1 = 2t` for
  `t = 10^{-2}, 10^{-4}, 10^{-6}`.

# Review of rf-continuity — round 2
Reviewer: Claude Opus 5.5
Verdict: ACCEPT

Every statement in the revised node is true as stated, and it is proved by the proof given. That
includes the new quantitative estimate `|R_f(σ) − R_f(ρ)| ≤ (osc f + Lip f)‖√σ − √ρ‖₂ ≤
(osc f + Lip f)‖σ − ρ‖₁^{1/2}` and the claim that the exponent ½ is optimal. I checked every
constant. I also tested the estimate against exact roofs in dimensions 2–4, including an adversarial
search, and it held with room to spare. The reading of Bucicovschi–Lebl is correct, and so is the
account of Shirokov's Cor. 2. Only minor issues remain.

## Round-1 issues, one by one
- **Major 1 (compactness, uniform continuity unexplained): fixed.** Lines 11–19 define both notions
  and prove uniform continuity on the spot by the subsequence argument. Step ⟨1⟩3 now says why the
  square root is continuous at singular states (lines 79–83).
- **Major 2 (prior work): fixed.** Bucicovschi–Lebl: the node now says what is wrong (pure states
  taken to be the whole relative boundary, which is true only for `d = 2`) and gives the
  counterexample `diag(1/2,1/2,0,…)`. Uhlmann's Example 3 is named as the closest prior construction,
  with the precise difference (bases against lists of length `d² + d`). Shirokov was fetched, read
  and cited by section, equation, proposition and corollary. I checked all three (see Checked).
- Minor, `L = d² + d` and independence from the sharp count: **fixed.** ⟨1⟩2 now uses only the
  `r² + 1` points of Carathéodory, and the count `r² + 1 + d − r ≤ d² + d` holds for `1 ≤ r ≤ d`.
- Minor, columns lie in `supp σ`: **fixed** (lines 55–57).
- Minor, cite `R_f(P) = f(P)` in ⟨1⟩4: **fixed** (line 97).
- Minor, the vague example: **fixed** (lines 152–155, the bound `‖f‖_∞⟨1|σ|1⟩`).
- Minor, numbers typed by hand: **fixed** (`\InputIfFileExists`).
- Minor, state the ½-Hölder behaviour: **fixed, and more.** The node now proves the modulus and its
  optimality (⟨1⟩5–⟨1⟩6).

## Blockers
None.

## Major issues
None.

## Minor issues and nits
1. **The estimate is really a Lipschitz bound in the Bures distance; say so (From the Book).** The
   proof of ⟨2⟩1 works unchanged with the list `Uv` in place of `v` for any unitary `U`, since
   `Σ Uv_i(Uv_i)† = I`. That compares the columns `√σ U v_i` with `√ρ v_i` and gives
   `|R_f(σ) − R_f(ρ)| ≤ K_f min_U ‖√σU − √ρ‖₂ = K_f d_B(σ,ρ)`, where
   `d_B = √(2 − 2‖√σ√ρ‖₁)` is the Bures distance (the least distance between purifications;
   purification is in the dictionary). Then `d_B ≤ ‖√σ−√ρ‖₂ ≤ ‖σ−ρ‖₁^{1/2}` recovers the node's
   chain. So the roof is `K_f`-Lipschitz for the purification distance, and the exponent ½ is only
   the price of converting to the trace norm. The node's own example shows this: there
   `|ΔR| = √t` and `d_B ≈ √t`. Checked on exact roofs (see Checked). This is a suggestion, not a
   defect. It is one more sentence in ⟨2⟩1 and would make the statement read as inevitable.
2. **Name the inequality of ⟨2⟩2 once.** It is the Powers–Størmer inequality. House rule: give the
   literature's name once, in passing.
3. **"Supply the missing finite-dimensional proof" (line 182) overstates the gap.** The conclusion
   of BL Thm 6.1 was already proved, before BL, by Shirokov's Cor. 2 (arXiv 2008, which the node
   cites in the paragraph above). In finite dimension it also follows from stability of the state
   space, which Shirokov's §2.4 recalls. Say "give an elementary proof of the conclusion of Thm 6.1,
   already known from Shirokov's Cor. 2". BL's own §1 also says that the theorem cannot in general
   be weakened to data on the extreme points. That makes their §6 slip more conspicuous and is worth
   a clause.
4. **Prior quantitative bounds not checked.** The node does not call the estimate new, but the
   remark contrasts it only with Shirokov's qualitative theorem. Continuity bounds for convex roofs
   through fidelity and purifications are standard for the entanglement of formation (Nielsen,
   PRA 61, 064301 (2000)), and Shirokov has later papers on continuity bounds for convex roofs.
   *I have not read these, and they are not in `refs/`.* Before any downstream text calls the
   Bures or trace-norm estimate new, fetch them and compare. Until then the remark should say
   "closest *qualitative* prior result".
5. Lines 28–29: "The constant 1 is independent of the dimension and of the least positive
   eigenvalue" is true but trivial for a bound with constant 1. Drop it or move it to the quantitative
   estimate, where "no dimension factor" is the real content (nit).
6. Step ⟨1⟩6 shows that no bound `C‖σ−ρ‖₁^α` with `α > 1/2` can hold. The statement says "the
   exponent ½ is optimal". Add "(for the trace norm)", since in `d_B` the same example is Lipschitz
   (minor 1) (nit).
7. The Check paragraph describes "the column ratio … divided by `2‖D‖₂`". The `2` is `K_f = 1 + 1`
   for that cost. Say so (nit).

## The two standards
**Elementary.** Defined on the spot: compact, uniformly continuous, the trace and Hilbert–Schmidt
norms, `|T|`, the column cost. From the dictionary: dist, Lip, osc, support, rays, law. "Positive
square root" and its uniqueness are linear algebra. "Separable Hilbert space" and "Borel" appear only
in the prior-work remark, describing Shirokov's setting, which is fine. No undefined notion is used in
the argument, and there is no jargon in the proof.

**From the Book.** The lists `v` with `Σ v_iv_i† = I`, read through `√σ`, are a clean device: one
compact parameter set serves every state, the rank drop costs nothing, and the same device gives
both continuity and the modulus. The "Is this the natural form?" remark now names openness of the
average map, as asked. The one change I would make is minor 1: state the estimate for the Bures
distance, with the trace-norm form as a corollary. That is the natural metric for this device (a
list is a purification in disguise), and it separates the true regularity (Lipschitz) from the
conversion loss (exponent ½).

## Checked
- Read the revised node line by line, the round-1 review, the dictionary entries "Distance" and
  "Oscillation, modulus" (`Lip(f)` is a Lipschitz constant for `dist(P,Q) = ½‖P−Q‖₁ = √(1−Tr PQ)`,
  as H3 says, and `dist` is a metric since it is half a norm distance), and the `dag.md` row.
- Steps re-derived: `Σ(√σv_i)(√σv_i)† = σ`, and the columns lie in `supp σ` (⟨1⟩1); the slot count
  `r² + 1 + d − r ≤ d² + d` (⟨1⟩2); continuity of `F_f` at 0 and of the square root, and
  `|min A − min B| ≤ max|A−B|` (⟨1⟩3); ⟨1⟩4. Then ⟨2⟩1, constant by constant. The shift by
  `(max f + min f)/2` changes every list cost by the same constant, because `Σ‖x_i‖² = Tr σ = 1`.
  `b·dist(P_x,P_y) = ‖(I−P_x)y‖ = ‖(I−P_x)(y−x)‖ ≤ ‖x−y‖`. Splitting
  `a²f(x̂) − b²f(ŷ) = (a²−b²)f(x̂) + b²(f(x̂)−f(ŷ))` gives the slot bound. A vanishing column is
  covered by the weight term. Cauchy–Schwarz with `‖a‖ = ‖b‖ = 1` gives
  `(osc/2)·2‖D‖₂ + Lip·‖D‖₂`. The identity `Σ‖x_i−y_i‖² = ‖√σ−√ρ‖₂²` uses `Σ v_iv_i† = I`. In ⟨2⟩2,
  `(σ−ρ)_ii = s_i(A_ii + B_ii)` in an eigenbasis of `A − B`, with `A_ii + B_ii ≥ |s_i|`, gives
  `s_i² ≤ |(σ−ρ)_ii| ≤ (|σ−ρ|)_ii`. ⟨1⟩6: Jensen for `−√q`, and the circle of rays at fixed
  `q = t` fills the disk of admissible coherences, so `R_f(σ) = −√σ₁₁`. With `‖σ−P_0‖₁ = 2t`, the
  ratio `√t/(2t)^α` diverges for `α > 1/2`. All correct. `K_f = 2` for this cost, and the bound
  `√t ≤ 2√(2t)` holds.
- **Bucicovschi–Lebl** (`refs/bucicovschi-2013-…/paper.txt`): Thm 1.1 requires `bd(K) ⊂ C` and `f`
  convex on `C`; Cor. 1.3 requires `K` strictly convex. §6 (lines 538–541): "Therefore the pure states
  are the relative boundary of the set of all states", inferred from `Tr ρ² ≤ 1`. Thm 6.1 is stated
  as "a consequence of our results", with no other proof. For `d ≥ 3` the relative boundary contains
  every rank-deficient state, and the state space is not strictly convex (its boundary contains the
  segment between two orthogonal pure states). Neither Thm 1.1 nor Cor. 1.3 applies to a cost given
  only on pure states. The node's statement of this is accurate. The argument is incomplete, while
  the theorem is true; the node says both.
- **Shirokov** (`refs/shirokov-2010-…/paper.txt`): `H` separable (line 98); §2.3, eqs. (9)–(10)
  define the σ- and μ-convex roofs; Prop. 3 (lower semicontinuous, lower bounded `f`: the infimum in
  (10) is attained); Prop. 4 (via openness of the barycentre map, from stability); Cor. 2 (continuous
  bounded `f`: the σ- and μ-roofs coincide and are continuous on `S(H)`). The node's summary
  ("countable ensembles equal Borel laws, minimum attained, continuity, μ-compactness and openness")
  is accurate.
- **Uhlmann** Example 3, eqs. (18)–(20): bases, `G₁` a roof extension, as the node says.
- Author's script: `bin/light -- .venv/bin/python test/rf-continuity/check_rf-continuity.py` (0.55 s)
  reproduces `test/rf-continuity/rf-continuity-output.txt` exactly ("38 frame pairs, max column ratio
  0.315752, max square-root ratio 0.996378. Diagonal qubit boundary ratio 0.707106781187."). 38 =
  4 + 9 + 25 rank pairs in `d = 2, 3, 5`. Its list cost `−‖x‖‖x_{1:}‖` is the right `F_f` for
  `f = −dist(·,|0⟩)` in every `d`.
- My script `scratch/review-rf-duality-r2/stress_r2.py` (seed 2026), parts C–E:
  - E: a traceless Hermitian matrix has an orthonormal basis with zero diagonal (constructive
    2×2 rotations). 800 random cases, `d = 2, 3, 4, 6`: error 3.4e-15. This is the device behind the
    exact roofs in C.
  - C (exact roofs in every dimension). For `Q = I − |0⟩⟨0|` and `f(P) = −Tr(QP)^{α/2}`,
    `α ∈ [1,2]`: `f = −dist(P,|0⟩)^α`, with `osc f = 1` and `Lip f = α`. By Jensen and a flat
    decomposition (columns `√σ U e_i` with `U` a zero-diagonal basis of `√σ(Q − tI)√σ`),
    `R_f(σ) = −(Tr Qσ)^{α/2}` exactly. The flat decomposition reproduces this to 2.9e-15.
    Over 3000 random pairs per `(d, α)`, `d = 2, 3, 4`, `α = 1, 1.5, 2`, all ranks, and a third of the
    pairs with one endpoint within `10⁻⁸…10⁻¹` of `|0⟩⟨0|`, the largest ratio `|ΔR|/(K_f·distance)`
    (it must be ≤ 1) is 0.498 for Bures, 0.492 for `‖√σ−√ρ‖₂` and 0.354 for `‖σ−ρ‖₁^{1/2}`. Along the
    way: `d_B ≤ ‖√σ−√ρ‖₂` and `‖√σ−√ρ‖₂² ≤ ‖σ−ρ‖₁` in every pair. An adversarial Nelder–Mead search
    on the qubit (`α = 1`, 200 starts) gives a trace-norm ratio of at most 0.3533.
  - The same search on the Bures ratio first returned 3.4e7. That is cancellation in `2 − 2F` at
    nearly equal states, where the computed `d_B` is 0 while `|ΔR| ≈ 10⁻⁷`. I re-ran it with the
    cancellation-free `d_B = ‖√σU − √ρ‖₂` (`U` the polar factor) for `d_B ≥ 10⁻⁶`: max 0.499995.
    I also used 50-digit arithmetic on 2000 nearly equal pairs (offsets `10⁻⁹…10⁻³`): max 0.489.
    Along `diag(1−t, t)` against `P_0`, `|ΔR|/d_B → 1` (0.99875 at `t = 10⁻²`, 1.0 at `10⁻¹²`).
    So the Bures form of minor 1 holds with `K_f = 2`, and with that cost the best possible
    constant is at least 1. Script: `scratch/review-rf-duality-r2/bures_adversarial.py`.
  - D (the slot inequality ⟨2⟩1 on non-symmetric costs). `f = min_j(c_j + 3 dist(P,Q_j))`, 12 random
    sites, `d = 3, 4`. Random lists of length `d² + d`, 400 pairs of states, half of them close.
    `osc f` is estimated from 20000 rays, which underestimates it and so makes the test stricter. Max
    `|C(σ,v) − C(ρ,v)|/(K_f‖√σ−√ρ‖₂)` = 0.248 (`d = 3`) and 0.207 (`d = 4`).
  - Run time 21 min (the adversarial searches dominate). Output:
    `scratch/review-rf-duality-r2/stress_r2-output.txt` and `bures_adversarial-output.txt`.
- I found no statement of the node that fails.
