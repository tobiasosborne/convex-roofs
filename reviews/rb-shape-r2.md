VERDICT: ACCEPT

# Review of rb-shape — round 2

Reviewer: Claude Opus 5.5 (fresh instance; author Astra, another provider).
Node: `nodes/rb-shape.md` at commit 146b0a1. Check: `test/rebit/rb-shape/check_rb_shape.py`. Data: `runs/rebit/rb-shape/tilings.json`. Round 1: `reviews/rb-shape.md` (FIX NEEDED, one major).

**Summary.** The round-1 major is resolved. Statements 7, 8 and 9 are new, and each is true and proved on the page. I checked every step by hand. I also attacked them with my own code, which imports nothing from `src/` or the author's check:
- **Statement 7:** 300 random cubics against my own lower hull, plus the deltoid's smooth boundary and a cusp.
- **Statement 8:** the degree-16 test as typed, on 240 random quartics and 12 hand-picked boundary cases.
- **Statement 9:** the singleton count on 160 random costs of degree 3 to 6 and 12 degenerate costs.

There are no disagreements. My first implementation of Statement 8 did miss cases. The causes were floating-point handling of the special branch `L = M = 0` and of multiple roots, both of which the statement treats correctly (finding 2 below). What remains is minor issues and nits. This is the vital node's round 2 with no blocker, so the verdict is ACCEPT, with the minor fixes made without another review (CLAUDE.md rule 9).

## Status of the round-1 findings

1. **(major) `k = 3, 4` "in full"; the low-degree paragraph outside the house format: resolved.**
   - Statement 7 is the cubic criterion, with a structured proof.
   - Statement 8 lists the quartic shapes. It proves that all four occur (Step 3; the single-triangle example `(1 − cos 3θ)(1 + ε cos θ)` is new and correct) and gives an exact finite test.
   - The introduction and the end of Statement 8 now say that the closed formulas off the flat pieces are only for the named costs, and that the chords otherwise come from Statement 3.
2. **(minor) Dependencies: resolved.** `rb-toeplitz` is in `depends`, and "(not yet reviewed)" is gone.
3. **(minor) Named hypotheses: resolved.** Statements 1–9 all open with H1, H2 and the degree or the fixed cost.
4. **(minor) Random instances in the check: resolved.** `random_count_check` covers 144 costs and `root_collision_fixtures` 6 cases. Residue (nit): a rerun still rewrites `git_head` in the tracked run file. I restored it with `git show HEAD:…`.
5. **(minor) Meaning of `f''' + f'`: resolved.** Statement 2 now uses the local minima of `f + f''`, says that an affine change only adds a constant, and gives the torsion.
6. **(minor) Prior work: resolved in substance.** *Orbitopes* Fig. 3 is cited, and Ghomi and Bakry–Zribi are added. The novelty status of Statements 2 and 9 is stated honestly. Residue: see new finding 1.
7. **(nit) Symbols and phrasing: resolved.**
   - The perturbation is renamed `v`.
   - "Contacts of order four or more" is in place.
   - The projection aside is removed.
   - The Hessian claim is now part of Statement 1.
8. **(nit) Range in Statement 5: resolved, and the author is right.** My proposed interval `[a, t/20]` was reversed. The ratio decreases from `a` (at `s = cos(η/2)`) to `t/20` (at `s = 1`), and `t/20 < a` because `12a² < 12a`.
9. **(nit) Source of `q4` and `A_n = 2f̂_n`: resolved.**

## Blockers

None.

## Major issues

None.

## New findings

**1. (minor) The two new citations are web links, not local copies.** Place: "Prior work and checks", paragraphs 2–3.
- *What is wrong.* Rule 8 asks for the local source in `refs/`, cited by number. Ghomi (arXiv 1501.07626) and Bakry–Zribi (AFST 2016) are not in `refs/` or `refs/README.md`.
- *Are the citations accurate?* Yes. I downloaded both, outside the repository, and read the cited places:
  - **Ghomi, Lemma 2.2:** `S ≥ T + 2` for a nested partition of the circle, with `T = Σ(rank − 2)` over triangular parts.
  - **Note 2.5:** Umehara's equality for closed, lower-semicontinuous nested partitions when `S < ∞`.
  - **Note 2.6:** the tree of centres of maximal circles, with leaves = singular parts and degree-`n` vertices = rank-`n` parts.
  - **Theorem 6.16:** `V ≥ 2S ≥ 2(T + 2)`.
  - **Bakry–Zribi:** (3.2) is the boundary `det Γ = 0` and (3.4) is `Z = (z₁ + z₂ + z₃)/3` with `|z_k| = 1`, `z₁z₂z₃ = 1`. With `A = 3Z`, I checked by hand that `D = −108 det Γ`, so the two curves are the same and the signs agree (inside: `D < 0`, `det Γ > 0`).
- *Fix.* Add both to `refs/` and the index, and cite the local paths. Optionally add that Statement 9 is exactly Umehara's equality case (Ghomi Note 2.5): the contact sets form a closed, nested, lower-semicontinuous partition of the circle. That gives a second proof and places the result precisely.

**2. (minor) Statement 8 is exact, but a floating-point reading of it fails on symmetric costs. Say so in one sentence.** Place: Statement 8, Step 2.
- *What I found.* My first implementation took the unit roots of `E` with a tolerance of `1e-6` and used `r = −M/L`. It missed:
  - both triangles of `−cos 4θ ± 0.001 cos 2θ`;
  - those of `−cos 4θ + 19.9 cos 2θ`;
  - the Step 3 example `(1 − cos 3θ)(1 + ε cos θ)`, for `ε = 0.05` and `0.3`;
  - the triangle with an order-four corner.
- *Why* (`debug8.py`, `out_debug8.txt`). In every symmetric case the true product `p` is a **double** root of `E` with `L(p) = M(p) = 0`. That is the node's own special branch, and at such a `p` the polynomial `3M² − aML + dL²` vanishes to second order. With the order-four corner, `p` is a triple root of `E`.
- *After correction.* I took near-unit roots loosely and refined `(r, arg p)` by Newton on the two real equations. The test then finds every polygon (`out_quartic8.txt`).
- At a chord with two order-four contacts, the strict sign test `D < 0` sits exactly on `D = 0`. In floating point it can admit a spurious "polygon" (my output shows this), while in exact arithmetic it correctly rejects it.
- The statement and proof are correct, and the check handles rational inputs by exact square-free reduction. But a reader who implements the test as written will hit this.
- *Fix.* Add one sentence: for costs with a reflection symmetry the triangle products are typically double roots of `E` with `L = M = 0`. In floating point, take near-unit roots loosely and refine, or reduce `E` square-free exactly, and decide `D < 0` with exact arithmetic or a stated margin.

**3. (nit) Statement 9, Step 2.** "It has a continuous inverse because its domain is compact and disjoint compact sets in the plane have positive distance" is an indirect reason. Say instead: a continuous bijection from a compact space onto a subset of the plane is a homeomorphism.

**4. (nit) Statement 7, Step 2.** The exterior contains points with `|A| < 3` (between cusps the deltoid comes to `|A| = 1`). The argument is right because the exterior is connected (`D` increases along each ray) and the number of unit roots is constant where `D ≠ 0`. Say "the exterior is connected" explicitly, as you do for the interior.

**5. (nit) Statement 8, paragraph 2.** "Rotate the angular origin by `φ`" fixes the direction only through "rotate the corners back by `e^{iφ}`". Write `g(θ) = f(θ + φ)/|f̂₄|`, so `ĝ_n = f̂_n e^{inφ}/|f̂₄|`. My implementation used this, and it matched the hull in the original angles on all 240 random quartics.

## The two standards

**Elementary.**
- Statement 7 uses the discriminant of a cubic. It is defined on the spot as the product of squared root differences, and the formula is derived.
- "Deltoid" is a picture word, and the curve is given by its parametrisation.
- Statement 8 uses only polynomial algebra.
- Statement 9 uses "tree", "leaf" and "homeomorphic image". These are proved or standard.

No undefined notion is used.

**From the Book.** See the last section.

## Checked (what I verified and how)

All scripts are in `scratch/rb-shape-review-r2/` (helpers in `lib.py`), with outputs in `out_*.txt`. Each script header gives its question and exact command. The lower hull is Qhull on 24,000 to 200,000 samples of `(cos θ, sin θ, f)`, with coplanar facets merged and the polygon vertices clustered. It is my own code.

- **Author's check rerun:**
  - `bin/light -- .venv/bin/python -B test/rebit/rb-shape/check_rb_shape.py`: 4 examples, 11 family members, 144 random costs, 6 collision fixtures; it passes in 4.6 s (`out_author_check.txt`);
  - the only change to the run file is `git_head`, restored with `git show HEAD:runs/rebit/rb-shape/tilings.json > …`.
- **By hand, Statement 7:**
  - `conj q = −P̄ w⁻³ q` on the circle for unit roots, the top coefficients `−P̄, 2P̄S` of `|q|²`, and the solved `S, P`;
  - the discriminant of `v³ − Av² + Āv − 1`, which equals `D`;
  - the radial derivative `4R((R − 3)² + 6R(1 − cos 3φ))`;
  - the cusp expansion `3 − 3t² + it³`;
  - the boundary cases: an order-four end of a chord on the smooth part, and a singleton at a cusp, via `u = B_α(0)`.
- **By hand, Statement 8:**
  - the quadrilateral case: `t = 1`, product 1, `B = b`, `H = (c − b²)/2`;
  - the residual factor `2r − pw − p̄w⁻¹` and `r ≥ 1`;
  - the third and second coefficients `−2S − 2rp̄` and `S² + 2pS̄ + 4rp̄S + p̄²`;
  - the substitution leading to `3r² + a r + d = 0` with the stated `a, d`;
  - `Lr + M = 0` on the circle;
  - the elimination to `E`, its end coefficients `−4`, and the star symmetry `(a, d, L, M) → (a − L, d − M, −L, −M)`.
- **By hand, Statement 9:**
  - `b(α) = p_α(max B_α + i f'(α))`;
  - equal slope gives the same plane and the same contact set;
  - the edge and degree bookkeeping;
  - the cut argument for the tree;
  - order `j ≥ 4` at a singleton, where `g''' + g'` changes sign from negative to positive;
  - `Re(b̄'(w₂ − w₁)) = 0`.
- **Statement 7, numerically** (`cubic7.py`):
  - 300 of 300 random cubics with `|D| ≥ 0.05` agree with the hull, 229 of them with a triangle;
  - the corners match the hull vertices to `1.2e-4` rad, the sampling scale;
  - `f − |f̂₃||q|²` has harmonics of order 2 or more below `1.8e-15`;
  - at the boundary (`P = e^{0.7i}`), the roots are unit and distinct just inside the curve and leave the circle just outside, for both the smooth point and the cusp;
  - on the curve the roots collide as stated: a double plus a simple root, or a triple root;
  - at the cusp, `sup B_α` away from `d = 0` equals `B_α(0)` only in the limit `d → 0`, so the point is a singleton.
  The hull misses triangles thinner than its sampling resolution (`D = −6e-3`), as expected. The algebraic certificate covers those cases.
- **Statement 8, numerically** (`quartic8.py`):
  - 240 of 240 random quartics agree with the hull, with shapes {two triangles: 117, one: 116, none: 7} and corners to `1.3e-4` rad;
  - `E` has degree exactly 16 with end coefficients `−4` in every case.
  Hand-picked cases (the test finds the polygons as stated):
  - the square at `t = 0`, from both the short test and the degree-16 test, with 8 double candidate roots;
  - `t = ±10⁻³` and `10⁻⁶`, two triangles at the predicted angles `0, ±η` (or turned by `π/2` for `t < 0`). The hull agrees except at `10⁻⁶`, where it cannot resolve them;
  - `t = 19.9` and `−19.99`, tiny triangles at the predicted `η`;
  - `t = 20` and `20.5`, nothing;
  - an asymmetric quadrilateral, found by both tests with all four triples at `r = 1`. Perturbing `f̂₂` by `±10⁻³ e^{0.8i}` splits it into two triangles along either diagonal, matching the hull;
  - a triangle with an order-four corner, one triangle (`p` a triple root of `E`);
  - a chord with two order-four contacts, no polygon in exact arithmetic (`D = 0`; see finding 2);
  - corners merging at separations 0.3, 0.03, 0.003: the triangle is found with `D = −1.35, −0.014, −1e-4`;
  - the Step 3 example for `ε = 0.05` and `0.3`: one triangle at the cube roots of unity, with `r = 1/ε`.
- **Statement 9, numerically** (`tree9.py`, `tree9_degenerate.py`). Singletons are found directly, as the zeros of `f''' + f'` at which the osculating plane, with radial slope `−f''(α)`, stays strictly below `f` away from `α`.
  - For 40 random costs at each degree 3, 4, 5, 6, `#singletons = 2 + Σ(r_j − 2)` in every case, with counts from 2 to 6. No case was numerically tight, and every singleton is a local minimum of `f + f''`.
  - The slope curve's tangent is perpendicular to the chord to `5e-9` (cosine) at 25 rim points.
  - The count also holds on degenerate costs: the cubic on the smooth deltoid (2, the order-four end is a tie, not a singleton); the cubic cusp (2, the cusp is a singleton); the quartic triangle with an order-four corner (3); the quartic chord with two order-four contacts (2); `cos kθ` for `k = 3..6` (`k`); `−cos 4θ + t cos 2θ` at `t = 0, 10, 20, 25` (4, 4, 2, 2).
- **Citations.** Ghomi and Bakry–Zribi are read as described in finding 1. `rb-toeplitz` Statement 1 is read: a nonnegative trigonometric polynomial of degree at most `k` is `|q|²` with `deg q ≤ k`, and has at most `k` circle zeros. It supplies exactly the factorisations used in Statements 7 and 8.
- **Tree state.** The only files written are this review and `scratch/rb-shape-review-r2/`. The run file is restored.

## Is this the natural form?

Statement 7 is now the most beautiful thing in the node: a cubic cost has a flat triangle exactly when one complex number lies inside a deltoid. It is the natural form. Two changes would make the rest more inevitable:

1. **Make Statement 2 a corollary of Statement 9.** Singletons are distinct local minima of `f + f''`. So `Σ(r_j − 2) = #singletons − 2 ≤ U − 2` is one line once the tree exists. The tree's leaf count is the same combinatorics as Statement 2, Step 2. Today the node proves the count twice. Statement 3 uses Statement 2, Step 1 (a zero of `f''' + f'` between contacts), which can stay as a lemma. Ordered this way, the picture reads: the supporting slopes form a tree, its leaves are the singletons, and the singletons sit at minima of `f + f''`. This is also the form in which it matches Umehara's equality (finding 1).
2. **Statement 8 by its residual factor.** The pair `(p, r)` is exactly the linear factor left after removing a triangle. Say so in the statement: "a polygon is a lower plane whose gap is `|Q|² · |w − λ|²` with `Q` a cubic with three distinct unit roots". The quadratic in `r` and the polynomial `E` are then just the elimination. This is how the proof already goes. The statement would read less like an algorithm and more like Statement 7.
