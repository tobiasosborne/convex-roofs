VERDICT: FIX NEEDED

# Review of rb-shape — round 1

Reviewer: Claude Opus 5.5 (fresh; author Astra, another provider)
Node: `nodes/rb-shape.md` at commit 1642017. Check: `test/rebit/rb-shape/check_rb_shape.py`. Data: `runs/rebit/rb-shape/tilings.json`.

**Summary.** I found no false statement. I checked Statements 1–6 line by line and found every step correct. Five independent scripts confirm the node, and so does the author's check, which I reran. The bound on polygon corners (Statement 2) and the way it is proved sharp are correct. So are the partner rule (Statement 3), the closed formulas (Statements 4 and 5) and the exact certificate for `q4` (Statement 6). There is one major issue, which is about scope and the house format, not truth. The node has to work out `k = 3` and `k = 4` "in full" (dag row; wave brief: "including how the picture changes as the cost changes"). For general cubics and quartics it only shows that each possible shape occurs. It does so in an unnumbered paragraph whose proofs are sketches. For cubics a short, exact criterion exists. I derived it and checked it (finding 1). The rest are minor issues and nits.

## Blockers

None.

## Major issues

**1. (major) The shapes for `k = 3, 4`: "in full" is not delivered, and the paragraph that does the work is outside the house format.** Place: the paragraph "Possible shapes in low degree" after Statement 4.

*What is wrong.*
- (a) The paragraph makes real claims outside any numbered statement and without a structured proof. The claims: a cubic has zero or one triangle; a quartic has none, one triangle, one quadrilateral or two triangles; all of these occur. One step is only a sketch: "Its triangle persists by the same value-and-slope argument as Statement 2, Step 3". Another, that the count of upward sign changes is preserved, is argued in two sentences of prose.
- (b) More important, nothing says *which* cubics or quartics have which shape. The node shows only that each shape occurs, plus one family (Statement 5). The dag row ("`k = 2, 3, 4` in full") and the brief ("how the picture changes as the cost changes") ask for more. Statement 2's count `U` does not decide it either. Among 150 random cubics, 20 have no triangle although `U = 3` (`scratch/rb-shape-review/cubic.py`, `out_cubic.txt`). So the bound of Statement 2 is not an equivalence, and the reader cannot tell from the node whether a given cubic has a triangle without running Statement 3 numerically.

*Fix (for cubics a short exact statement exists, in the node's own terms).* Let `f` have degree 3. A triangle with contacts `w₁, w₂, w₃` means `f − y ≥ 0` has three double zeros on the circle. Then `w³(f − y)` is a degree-6 polynomial with those double roots, so it equals `f̂₃ ∏(w − w_j)²`. On the circle `w⁻³ q(w)² = −e₃ |q(w)|²` for `q = ∏(w − w_j) = w³ − e₁w² + e₂w − e₃`, with all roots on the circle and so `e₂ = e₃ ē₁`. Matching the coefficients of `w³` and `w²` gives:

> **Cubic criterion.** Put `e₁ = −f̂₂/(2f̂₃)` and `e₃ = −conj(f̂₃)/|f̂₃|`, and `q(w) = w³ − e₁w² + e₃ē₁w − e₃`. The cubic cost has a triangle exactly when `q` has three distinct roots on the unit circle. The triangle's corners are then those roots, and its plane is `y = f − |f̂₃| |q(e^{iθ})|²`. Equivalently, `|e₁|⁴ − 8 Re(e₁³ ē₃) + 18|e₁|² − 27 < 0`: the point `e₁` lies strictly inside a three-cusped curve (a deltoid), rotated by a cube root of `e₃`.

The converse direction is immediate. If the roots lie on the circle, `y` is affine (its coefficients at `|ℓ| ≥ 2` vanish by construction), it lies below `f`, and it has three contacts. Checks (`cubic.py`, `out_cubic.txt`):
- the root test agrees with my own lower-hull face count on 150 of 150 random cubics, 113 of them with a triangle;
- the inequality agrees with the root test on 4000 of 4000 random `(e₁, e₃)`, 521 of them inside;
- `cos 3θ` gives `e₁ = 0`, the centre, with corners `π/3, π, 5π/3`;
- `cos 2θ + ε cos 3θ` gives `e₁ = −1/(2ε)`, far outside: no triangle, as the node says.

This settles `k = 3` in closed form: the triangle when there is one, and how the shape changes with the cost. It also makes the "cubic without a polygon" example a one-line corollary.

For `k = 4` the same factorisation works. A triangle is `f − y = |q|²` with `q` of degree 4 having three roots on the circle. A quadrilateral is the case where all four roots are on the circle, which is one real condition, and so is not seen in generic quartics: compare Statement 5 at `t = 0`. I do not ask for a closed phase diagram of quartics, which has 4 real parameters after rotation and scale. But the node should:
- (i) put the shape list in a numbered statement with a structured proof. The persistence of the triangle of `cos 3θ + ε cos 4θ` can cite Statement 2, Step 3 as a lemma, if that step is stated as one;
- (ii) state the factorisation test above as the rule that decides each shape;
- (iii) say plainly that closed formulas *off* the flat pieces exist only for the named costs (quadratics, `cos 3θ`, `cos 4θ`, the family `−cos 4θ + t cos 2θ`). For general cubics and quartics the chords come from Statement 3: the maximum of a trigonometric polynomial of degree `k − 1`, that is, the roots of a polynomial of degree `2k − 2`.

Alternatively the orchestrator rewords the dag row to what is proved. I recommend adding the cubic statement: it is short, exact, and the most beautiful thing in the low-degree picture.

## Minor issues and nits

2. **(minor) Dependencies are stale.** The front matter lists only `rf-duality`, but the node uses `rb-toeplitz` (Statement 1, Step 3, and the dag row lists it). The citation says "`rb-toeplitz`, Statement 1 (not yet reviewed)", but `rb-toeplitz` is accepted (dag, 2026-12-09). Fix: add it to `depends` and drop "(not yet reviewed)". The zero count used is exactly `rb-toeplitz` Statement 1, last sentence, which I checked.

3. **(minor) Named hypotheses.** Only Statement 1 says "Under [H1], [H2]". Statements 2–6 should name what they assume: H1, H2 and `k ≥ 2`; for Statement 2 also "at least one polygon"; Statements 5 and 6 fix `f`. Rule 5.

4. **(minor) The check has no random instances, and does not test Statement 2's inequality.** The run says "deterministic, no random input". The wave's "super solid" list asks for random instances. Fix: add random cubics, quartics and quintics, comparing `Σ(r_j − 2)` with `U − 2`. I did this for 180 costs, 60 each of `k = 3, 4, 5`, with 0 violations (`num.py`, `out_num.txt`). It found every value of the bound attained and also `U` strictly larger than needed. Running the check also rewrites `git_head` in the tracked run file and leaves the shared tree dirty. I restored the committed file after my rerun. It is harmless but worth knowing.

5. **(minor) Give `f''' + f'` a meaning where it is introduced (Statement 2).** It is the derivative of `f + f''`, so `U` is simply *the number of local minima of `f + f''`*. Adding an affine cost changes `f + f''` only by a constant. It is also exactly `det(γ', γ'', γ''')` for the space curve `γ(θ) = (cos θ, sin θ, f(θ))`, which I verified symbolically (`sym.py`). Up to a positive factor this is the curve's torsion, so the corners of flat faces are counted by how often the curve twists. One sentence of each makes the statement elementary and memorable. The proof is unchanged.

6. **(minor) Prior work (rule 7).** The Orbitopes citations check out against the local copy:
   - Theorem 5.2 (Toeplitz representation), Corollary 5.3 and Corollary 5.4 (faces ↔ at most `d` circle points) are stated as the node says, in §5.1 of `refs/sanyal-2011-orbitopes-0911.5436/paper.txt`;
   - their Fig. 3 (left) is exactly the hull of `(cos θ, sin θ, cos 2θ)`, the quadratic of Statement 4, and is worth citing;
   - the text by Fig. 3 discusses triangular faces of a trigonometric space curve.

   The node does not say whether Statement 2, the bound by sign changes, is believed new. Say so, and say what was searched. A lead to check before any claim of novelty, unverified and from memory only: bounds on vertices and flattenings of convex space curves, such as Sedykh's four-vertex theorem, where zeros of torsion play this role.

7. **(nit) Symbols and phrasing.**
   - Statement 2, Step 3 reuses `h` (Step 1's `h(t)`) for the perturbing polynomial; rename it.
   - Statement 3: "These three possibilities and the maximisation rule include multiple roots" is unclear. Say instead "this includes contacts of order four or more".
   - Statement 3: "Each lifted chord is straight, as is every affine projection of it (a projection can also be a point)" says nothing; drop it.
   - Statement 1, QED: the last two sentences (Hessian with a zero direction) prove something the statement does not claim. Either add it to the statement (it is what `rb-analysis` needs) or move it to a remark.

8. **(nit) Statement 5.** Add one line showing that `t/(24s² − 4) ∈ [a, t/20] ⊂ (0, 1)` on the range of `s`, so `β` is defined. At `s = cos(η/2)` this gives `β = δ = η/2`, the side itself. The proof uses this without saying it.

9. **(nit) Statement 6.** Say where `q4` is defined (`runs/rebit/core/pictures/q4.json`, key `cost`) and that `A_n = 2f̂_n`. I checked this: the Fourier list there is `[0, 0.05, 0.2−0.15i, 0.25+0.1i, 0.3−0.125i]`. The two triangles' angles in the node's run agree with the independent tiling in `runs/rebit/core/pictures/q4.json` (`tiling.faces`) to about `1e-14`.

## The two standards

**Elementary.** Everything is defined on the spot or is standard undergraduate analysis and geometry:
- Taylor expansion, Cauchy–Schwarz, the intermediate value theorem, affine dependence;
- a tree and its leaves: the leaf count is proved inline;
- the implicit-function step: proved inline by a contraction. Naming the implicit function theorem would shorten it.

"Radial slope", "contact", "contact hull", "partner" and "singleton" are defined locally. No undefined notion is used, and there is no jargon in the statements. Finding 5 would give `f''' + f'` a meaning a physicist can hold on to.

**From the Book.** See the last section.

## Checked (what I verified and how)

All scripts are in `scratch/rb-shape-review/`, with their outputs in `out_*.txt`. They share no code with `src/` or with the author's check; the LP is mine.

- **Author's check rerun.** `bin/light -- .venv/bin/python -B test/rebit/rb-shape/check_rb_shape.py` passes in about 2 s. The only change to the run file is `git_head`, which I restored. Read in full: it compares the partner rule with an independent Qhull lower hull. The `q4` certificate is in exact `QQ_I` arithmetic and independent of the hull.
- **By hand, every step of Statements 1–6.** Results:
  - lifting and compactness;
  - the rim modulus `L = 2Σ n|f̂_n|` and `∫|w − p|² dμ = 2(1 − Re(p̄m))`;
  - the supporting plane; even multiplicity giving at most `k` contacts;
  - the uniqueness of the plane with a second contact through `p_α` (monotone in `u`);
  - the tangent-half-angle argument (`h'' > 0` at both ends, `< 0` between);
  - the tree count `leaves = 2 + Σ(d − 2)`;
  - the sharpness by `cos kθ`. The Fejér-kernel perturbation is right: it is `−1` at `α` and `0` at the other minima. The Jacobian is block triangular with `k²` on the diagonal. The first-order lower faces are strict;
  - singletons are zeros of `f''' + f'` (contact of order at least four);
  - shrinking chords tend only to singletons;
  - the partner map is a continuous involution with no invariant arc, and its limits are polygon sides or singletons;
  - smooth motion at double contacts (`B'' = −(f − y)''/(1 − cos d)`);
  - the quadratic formula and the seed's harmonic-extension form;
  - the convex extension `H_n` for `cos 3θ`, `cos 4θ` (`T_n'(b_n) = 0`, `T_n'' > 0`);
  - the chord condition `(Δf) cos δ = (Σf') sin δ` and its reduction to `t = (24s² − 4) cos 2β`;
  - the cap argument via a singleton in the open arc;
  - the chord-moment recurrence `c_n = (m − v m̄)c_{n−1} + v c_{n−2}` and the polygon test built on it;
  - the strict-convexity argument for two distinct triangles.
- **Symbolic** (`sym.py`):
  - `h''' = 8(1 + t²)⁻² (f''' + f')(2 arctan t)` for `cos nθ`, `sin nθ`, `n ≤ 5`;
  - the identity `(2v(vⁿ − 1) − n(v² − 1))/(v − 1)² = n + 2Σ(n − j)v^j` for `n ≤ 7`;
  - `F_t − L = 8(1 − z)(z + 1 + 2a)(z − a)²` with `t = 8a + 12a²`;
  - `F_t''(a) = 16(1 − a)(1 + 3a)`;
  - the rim identity `f_t = F_t(cos θ)`;
  - the cap equation residual is at most `4e-15` at three random points;
  - `det(γ', γ'', γ''') = f' + f'''`.
- **Roof by linear programming** on 4000 atoms (`num.py`; grid error about `1e-5`):
  - Statement 4 for 5 random quadratics at 40 random means: maximum error `4.4e-6`;
  - `cos 3θ` at 42 means including `m = 0` and a mean near a corner: `2.8e-6`;
  - `cos 4θ`: `5.1e-6`;
  - Statement 5 at `t = 0.5, 3, 11, 19.9, 20, 27, −6` (strip, or whole disc for `t ≥ 20`, and the rotation for `t < 0`): at most `3.6e-5`;
  - the cap chords: on 8 values of `s` per `t`, the plane through the two ends matches values and slopes to `2.5e-14`, stays `≥ −1.1e-14` below the cost on the circle, and the LP price at the chord midpoint equals the chord price to `3.0e-6`. The ends lie in `[0, η]`.
- **Statement 2 on random costs** (`num.py`):
  - `cos kθ` for `k = 3..6` gives one `k`-gon and `U = k`;
  - 180 random costs (60 each of `k = 3, 4, 5`): 0 violations of `Σ(r_j − 2) ≤ U − 2`. Observed shapes include two triangles for quartics and three triangles for quintics.
- **Statement 3 on random quartics and quintics** (`partner.py`):
  - the node's polynomial `B_α` equals the quotient to `3.6e-11`;
  - the plane at the maximiser has gap `≥ 0` on the circle;
  - the LP roof at three mixtures of the two ends equals the chord price to `3.7e-5`, within LP grid error.
- **Statement 6, exact, own code** (`exact_q4.py`; Python `Fraction`, own Gaussian rationals, own recurrence):
  - the four grid-plus-slope lower bounds are `0.39404`, `0.00596`, `0.06860` and `0.03263`. These exceed `1/3`, `1/200`, `1/16` and `1/32` as stated; the true minima, computed numerically, are `0.3956`, `0.0129`, `0.0707` and `0.0413`;
  - the midpoint chord price is `−18701/18750` and the gap is `567/6250`, as stated;
  - the means are `(2/15, 1/5)` and `(−4/15, −1/3)`.
- **Degenerate cases.**
  - `|m| = 1`: the point mass, and the explicit rim modulus;
  - `m = 0`: `cos 4θ` gives `−1`;
  - affine `f`: treated separately, and correct;
  - repeated roots: order-four contacts at singletons, handled in Statement 3, Step 2, and seen at `t = 20` in Statement 5, where the triangles shrink to the rim points `±1`;
  - `f̂_k → 0`: `cos 2θ + ε cos 3θ` and `cos 3θ + ε cos 4θ`, the node's examples, agree with the cubic criterion of finding 1.
- **Citations.** `rf-duality` Statement 1, step ⟨1⟩1 (weight reduction), Statement 2, and Statement 3(a), (b) are used as stated. The `rb-toeplitz` Statement 1 zero count is checked. Orbitopes §5.1, Theorem 5.2 and Corollaries 5.3–5.4 are read locally.
- **Seed correction.** The node's note on `explore/rebit/rebit.md` §5 is right: "two atoms" holds only in the open disc, since a rim mean has one atom.

## Is this the natural form?

Mostly yes. Starting from a pure state and raising the radial slope until the plane first touches again (Statement 3) is the right picture for drawing the whole surface. The count of Statement 2 is a genuine theorem. Four changes would make it more inevitable:

1. **State Statement 2 with `f + f''`.** "The total `Σ(r_j − 2)` over the flat polygons is at most the number of local minima of `f + f''`, minus 2." Note that `f + f''` does not see the affine part of the cost, and that `f''' + f'` is the torsion of the lifted curve. The proof stays as it is.
2. **Polygons as factorisations.** By `rb-toeplitz`, a flat `r`-gon is exactly a lower plane with `f − y = |q|²` where `q` has `r` roots on the circle. For `k = 3` this gives the cubic criterion of finding 1 in three lines: the corners are the roots of an explicit cubic, and the shape is decided by a deltoid. This is shorter and more exact than the perturbation arguments, and it says how the picture changes as the cost changes. For `k = 4` it gives the equations of the triangles, which is the natural replacement for the rational certificate of Statement 6, though the certificate is correct and may stay as the check.
3. **Shorten Statement 1** by citing `rb-toeplitz` Statement 4 (contacts and optimal laws) instead of re-deriving the characterisation of optimal laws. Keep only what is new here: the open disc is covered by chords and polygons, exactly once each.
4. **The paragraph on low degree** becomes a corollary: Statement 2 + the cubic criterion + Statement 5.
