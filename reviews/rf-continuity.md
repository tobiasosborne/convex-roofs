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
