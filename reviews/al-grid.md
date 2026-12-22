# Review of al-grid — round 1
Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5; the node was judged before `reviews/al-grid-response.md` was opened)
Verdict: ACCEPT

No blocker and no major issue. Two sentences are false as written (minor 1 and 2); neither is used in a proof. The
repairs below are exact replacement texts. Apply minors 1–6 before the status changes.

All three items the node lists as "not established" have short answers. They are given at the end, with proofs, as
proposed additions. They are my own and have been read by nobody else, so they enter the node only after a check.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

1. **Statement 5, last paragraph: false in general.** "for h² > λ_min the denominator is negative and the 'lower end' is
   not a lower bound." It can still be one. The node's own run shows it: two-pole grid, `p = 0.10`, `f = y_Z²`,
   `M_G = U = 1`, so `b_* = 0` and the boxed lower end is `0 ≤ R = 0.64` (`runs/al-grid/al-grid-output.txt`, section
   [5], column `L_2c`). A constant cost is another example. Replace by:
   > What fails here is the formula, not a theorem: for $h^2>\lambda_{\min}$ the denominator is negative and the
   > ``lower end'' need not be a lower bound.

2. **Statement 4, last sentence: false for irrational δ.** The statement fixes any `δ > 0`. Replace by:
   > If $\delta$ is rational, the grid rays have Gaussian-rational vectors in the fixed basis, so their projectors have
   > Gaussian-rational entries in that basis.

   Add to the remark on states not of full rank, after "(exact kernel of a rational $\rho$)":
   > The basis in Statement~4 must be orthonormal, and an orthonormal basis of $V$ can need square roots even when
   > $\rho$ is rational (example: $V$ spanned by $(1,1,0)$ and $(0,0,1)$); the exact check must then carry them.

3. **"Computable form", last sentence: true only for one choice of `b` and of the cover.** `L` is within
   `m_f(h) + h b_*` of `U` when the cover is the grid itself and `b = osc y_H`. With the Hilbert–Schmidt bound offered
   above it, `b` can be larger by the factor `√(r/2)`, since `‖H − (Tr H/r)I‖₂² ≤ r (osc y_H)²/4`. Replace the last
   sentence by:
   > Statement~2 is only the guarantee that, when $h^2<\lambda_{\min}$, $H$ is the optimal dual, the cover is the grid
   > itself and $b=\osc y_H$, $L$ is within $m_f(h)+hb_*$ of $U$. With $b=\sqrt2\,\norm{H-(\Tr H/r)I_V}_2$, which is at
   > most $\sqrt{r/2}\,\osc y_H$, the term $hb_*$ is multiplied by at most $\sqrt{r/2}$.

4. **Grid size: the power is right, the lower half is not proved.** "The number of rays needed … grows like
   `h^{−(2r−2)}`": Statement 4 proves the upper bound only. The lower bound is one line. Replace that sentence by:
   > Every grid with covering radius $h\le1$ has at least $h^{-(2r-2)}$ rays: the rays within $h$ of a fixed one have
   > probability $h^{2r-2}$ under $\nu$ (for a uniformly random ray $\Tr(PP_i)\ge1-h^2$ has probability
   > $(h^2)^{r-1}$), and these sets must cover everything. Statement~4 gives, up to a factor depending on $r$, the same
   > power: $r(2\lceil h^{-1}\sqrt{(r-1)/2}\,\rceil+1)^{2r-2}$ rays suffice.

5. **Closest prior results: wrong pages.** In the local copy (`paper.pdf`) Eq. (4) is on p. 2, not p. 3; Eq. (5) is on
   p. 3 and Eq. (6) on p. 4, not both on p. 4. Replace "p.~3, Eq.~(4), and p.~4, Eqs.~(5)--(6)" by
   "p.~2, Eq.~(4), p.~3, Eq.~(5), and p.~4, Eq.~(6)". Finding 8 of the author's response introduced part of this.
   The other places are right: Sec. III.B on p. 3, Step 2 and GlobalSearch on p. 4, App. B, Lemma 1 on p. 6.
   "Linear semi-infinite programme" is used there undefined; add "(finitely many unknowns, infinitely many linear
   inequalities)".

6. **"for a cost that is twice differentiable along great circles", twice** (after Statement 2 and in the "Cheap
   improvements" remark): H4 also needs one bound `κ_f` for all circles. Write "for a cost satisfying H4".

7. Nits.
   - A modulus is defined on `[0,1]` only (dictionary), and `arcsin` needs the same. H3 allows larger covering radii, and
     Statement 4 gives one when `δ` is coarse. Add to H3: "Radii above 1 are replaced by 1, the largest distance."
   - Remark on rank: "so H3's condition fails". H3 has no condition; write "so $h^2<\lambda_{\min}$ fails".
   - "the width is `O(m_f(h))` for every continuous cost" uses `h = O(m_f(h))`. True for nonconstant `f`: a chain of
     `⌈(π/2)/arcsin h⌉` steps of size at most `h` joins any two rays, so `osc f` is at most that many times `m_f(h)`.
     Constant `f` has `b_* = 0`. Say it in a parenthesis.
   - "The fitted orders confirm the proved rates": a fit does not confirm a bound. Write "are consistent with".
   - Statement 5's title: the two-pole grid has the one radius `h = 1/√2`, where every qubit state violates the
     hypothesis. That is weak evidence for "cannot be dropped"; proposal (B) below gives it for every `h < 1`.

## The two standards
**Elementary.** Met. Support, distance, modulus, witness and symbol are dictionary entries. Great circle of rays, covering
radius and steepness are defined on the spot. The strong-duality step is proved by hand. The only undefined terms are
in remarks: "semi-infinite programme" (minor 5) and "branch-and-bound", which the text explains by what it does.

**From the Book.** The two facts (a dense grid sees the top up to `h²b`; a full-rank state sits `λ_min b` below it) are the
right core, and I see no shorter proof. I agree with the author that Statement 3(a) is the primary statement. What I
would change is Statement 5 and the list "Not established". All three items can be settled.

**Proposed additions (reviewer's proofs, not yet checked by anyone else).**

*Lemma (lifted grid).* Let `r ≥ 2`, `v` a unit vector of `V`, `Q = |v⟩⟨v|` and `0 < h₀ < h ≤ 1`. Some grid has covering
radius `h` and `Tr(QP_i) ≥ h₀²` on every grid ray.
Proof. Let `F` be the closed set of rays with `Tr(QP) ≥ h₀²`. A ray outside `F` is, after a phase, `cos ψ z + sin ψ v`
with `z ⊥ v` a unit vector and `0 ≤ ψ < φ = arcsin h₀`. Its distance from the ray of `cos φ z + sin φ v`, which is in
`F`, is `sin(φ − ψ) ≤ h₀`. Take finitely many rays of `F` such that each ray of `F` is within `h − h₀` of one of them, and
use the triangle inequality.

- **(A) Item (iii): in every rank the threshold `h²` of Statement 1 is the best possible constant.** On the lifted grid every
  mixture `σ` has `Tr(Qσ) ≥ h₀²`. So a state with eigenvector `v` of eigenvalue `λ < h₀²` is not a mixture of grid
  rays, and `h₀` can be as close to `h` as one likes. (This is about the best constant over all grids. A given grid
  with `r ≥ 3` may do better.)
- **(B) Item (ii): no for `r ≥ 3`.** Take `r = 3`, an orthonormal basis `e₀, e₁, v`, the lifted grid with the rays `E₀, E₁`
  and `Q` added, `f = (⟨e₀|P|e₀⟩ − ⟨e₁|P|e₁⟩)²` (so `osc f = 1`) and `ρ = ((1−λ)/2)(E₀+E₁) + λQ` with
  `0 < λ ≤ 1/3`. The programme is feasible. The weight off `E₀, E₁` is at most `λ/h₀²`, because `Tr(Qρ) = λ`. Hence
  `U ≥ 1 − λ/h₀²`. The roof is 0: average the rays of `√((1−λ)/2)(e₀ + e^{iα}e₁) + √λ e^{iβ}v` over the phases. So at
  every covering radius `h < 1`, however small, a feasible programme has a gap as close to `osc f` as one likes once
  `λ_min ≪ h²`. This is a much stronger reason for `h² < λ_min` than the two poles are. (For `r > 3` use
  `f = 1 − 4⟨e₀|P|e₀⟩⟨e₁|P|e₁⟩`, all basis rays, and equal eigenvalues `(1−λ)/(r−1)`: the gap is at least
  `4(1−λ)²/(r−1)² − λ/h₀²`.)
- **(C) Item (ii): yes for a qubit.** Let `e` be the top eigenvector of `ρ`. Every preparation `μ` of `ρ` has
  `∫dist(P,P_e)² dμ = 1 − ⟨e|ρ|e⟩ = λ_min`. For `f` with Lipschitz constant `K` both `U` and the roof are therefore
  within `K√λ_min` of `f(P_e)`, and `U − roof ≤ 2K√λ_min`. If `h ≤ 2^{−3/4}` and `λ_min ≥ h^{2/3}`, then
  `λ_min ≥ 2h²` and Statement 2(c) gives at most `K(h + 2h/λ_min) ≤ 3K h^{1/3}`. If `λ_min < h^{2/3}` the first bound is below
  `2K h^{1/3}`. If `h > 2^{−3/4}`, use `U − roof ≤ osc f ≤ K`. So `U − roof ≤ 3K h^{1/3}` for every feasible qubit
  programme, uniformly in `λ_min`. (The exponent is not claimed to be best.) The circle has the same proof.
- **(D) Item (i): no, for the steepness bound, in every rank.** Take the lifted grid, `h₀² < λ ≤ 1/r`, and `ρ` with least
  eigenvalue `λ` at `v`. Add rays with `Tr(QP) = λ` that prepare `ρ` (the rays of `√(rρ)u_k` in `rf-duality`, proof of
  Statement 3(d)). Let `f` be `1 − Tr(QP)` cut off below at `1 − λ` and above at `1 − h₀²`. Then `H = I − Q` is
  grid-feasible, `Tr(Hρ) = 1 − λ = min f = U`, `osc y_H = 1` and `osc f = λ − h₀²`. So
  `osc y_H = osc f/(λ_min − h₀²)`, and `h₀ → h` shows that `1/(λ_min − h²)` cannot become `C/λ_min`. For a qubit it is
  attained exactly, at any grid with its worst direction plus three rays (check Q2 below). This is about `b_*`. Whether
  the bracket itself can have a better constant stays open.

If these are not added now, the remark's "Not established" stays true of the node and nothing has to change.

## Checked
**Proof, step by step, re-derived.** ⟨1⟩1 (all three facts, constants 1); ⟨1⟩2–3; ⟨1⟩5 including the sign and the
strictness `sε > 0` that rules out a vertical separating plane; the bounded set used for attainment; ⟨1⟩6; ⟨1⟩7 (second
derivative at most `2 osc y_H`, Taylor with only twice differentiable `φ`, the sign of `κ_f + 2b`); ⟨1⟩8–11. All correct.

**The points I was asked to attack.**
- *Denominator near zero.* Correct up to the boundary. The bound blows up, as it must for the steepness (D).
- *`r = 1`.* Excluded by H1; one ray, nothing to prove. *`r = 2`.* The threshold is exact; the range `0 ≤ λ < h²`,
  `λ ≤ ½` is right also when `h² > ½` (no centred ball).
- *Edge of the state space.* Everything is on the support with its own `λ_min`; pure states are the case `r = 1`.
- *Does a grid preparation with mean exactly `ρ` always exist?* Yes when `h² < λ_min` (Statement 1), and by (A) no weaker
  condition of this form suffices.
- *Power of `h` in the count.* Right: `2r − 2` from above (Statement 4) and below (minor 4).
- *Scope against `dag.md`.* No weakening; Statement 2(c) contains the row's bound. The row says "can exceed", which is right.

**Citations opened.** `rf-duality` Statements 1(b),(c), 3(d); `rf-continuity` Statement, corollary and step ⟨1⟩6;
`rb-toeplitz` Statement 5 (grid row, irregular grid, sharp example) and H3; `rb-real` Statement 1 and opening example;
Audenaert–Braunstein Eq. (3) and Proposition 1, Eisert et al. Eq. (23), Gühne et al. Eqs. (5), (8) (equation numbers located
in the text copies, not the papers reread); Carrijo et al. pp. 2–4 and 6. The account of what Carrijo et al. do is fair: no
covering radius, no error bound for a fixed grid, and a global search is needed for feasibility. No priority is claimed for
the two-sided bound, and the general texts are named as not read. That is the right strength.

**On the circle.** Recomputed by hand: `h = sin(π/2G)`, `λ_min − h² = (r_G − |m|)/2`, `κ_f = 4B`; Statement 2(d) equals the
grid estimate of `rb-toeplitz`, Statement 5, constant included; sharp example and the factor `3/2`. Correct.

**Author's checks rerun** (`nice -n 10 bin/light -- .venv/bin/python -B test/al-grid/check_al-grid.py`, 31 s, and
`check_al-grid_circle.py`, 4 s): both `ALL CHECKS PASSED: True`; output identical to `runs/al-grid/` except the command line and
commit in the headers. They wrote to `scratch/al-grid/`, their default; `runs/` was not touched.

**Numbers recomputed from formulas** (all agree with `runs/al-grid/`): `λ_min(rho1) = 0.230742`; octahedron `d = 0.577350`,
`h = 0.459701`; rho2, `y_Z²`, fib8192, `L_2c = 0.24604`; Statement 5 at `p = 0.1`, `L_plan = 1.3213`; circle, `sq`, `m = 0`,
`G = 6`, `E_al = 0.3929`; qutrit roof `0.0081`.

**Own scripts** (numerical; import nothing from `src/` or `test/`; seeds 7 and 11):
- `scratch/review-al-grid/rev_check.py` → `rev_check.txt`. Q1: random grids, `r = 2, 3, 4`, 99 random states with
  `λ_min/h² − 1` between `10⁻³` and `0.32`: all feasible, steepness never above `b_*`. The covering radius there is a
  numerical estimate from below. Q2: `b_*` attained for a qubit (`osc y_H = 2.000000 = osc f/(λ_min − h²)`).
  Q3: lifted qutrit grids with `h₀ = 0.5` and `0.35`: infeasible at `0.99 h₀²`, feasible at `1.01 h₀²`; with the two poles added,
  `U = 0.9900` at `λ = 0.01 h₀²` where the roof is 0. Q5: Statement 5.
- `scratch/review-al-grid/rev_check2.py` → `rev_check2.txt`. Statement 3(a), both forms, 400 random `H` (near-optimal and
  arbitrary) on each of five chart grids, `r = 2, 3`: never above the exact roof. Statement 4: count attained, sampled
  covering radius below the bound.

**Not checked.** The LaTeX build; the general texts on semi-infinite programming (not in `refs/`); the heuristic remarks on
why `U` converges at order 3 to 4 on the sphere (marked as heuristic in the node); proposal (C) numerically.
