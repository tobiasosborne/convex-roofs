# Review of al-smoothed (part D: genericity, tails, formation, pivots) — round 1
Reviewer: Claude Opus 5.5 (reviewer D). Part: Statements 4, 5, 7, 8, 9, 10, 11 and their "On the
circle" / "On the sphere" lines.
Verdict: FIX NEEDED

## Findings first

No statement of my part is false as written, and I found no broken proof. Three findings change
what the node can honestly conclude. They are majors 1–3 below:

- **Statement 10, qubit half: the linear count comes from a degenerate cost.** On the sphere,
  `f = n_x²` at the mean `(x,0,0)` has the whole circle `n_x = x` as its contact set, so `κ = ∞`
  at every point of the path. Smoothed analysis sets exactly these instances aside. Under a generic
  quadratic my simulation gives `Θ(√M)` basis changes, which is sublinear. With fixed contacts it
  gives `O(1)`. The literal Borgwardt exponent `M^{1/(D−1)} = M^{1/3}` is still refuted, but
  "sublinear random-column pivot counts are refuted on the sphere" (the `dag.md` row) is not
  supported.
- **Statement 7, "every rank would be false": failure is generic at rank three and four, not
  only at the maximally mixed orbit.** Every two-qubit state of rank 3 or 4 with `C > 0` has a
  continuum of formation-optimal preparations: Wootters' real orthogonal freedom, his Eqs.
  (17)–(18). So the contact set is infinite and `κ = ∞` on an open set of states. I checked 8
  random states: 32–176 distinct optimal atoms each.
- **Statement 8, inner side.** "Known product preparations close the zero side at once" assumes
  the preparation is known. For separable states near the boundary, finding one is weak
  membership in the separable set. Gharibian, Theorem 1 (local copy), shows that problem is
  NP-hard at precision `1/poly`. The probability bound covers only the outer shell.

## Blockers

None.

## Major issues

1. **Statement 10 and its reading (lines 423–466, 583, 587; `dag.md` "Refuted: … sublinear
   random-column pivot counts (Θ(M) on circle and sphere)").**
   - *What is wrong.* The proofs are right for `f = n_x²`, and I reproduce the node's numbers.
     But the cost is ill-posed on the sphere at every mean of the path: `E n_x² ≥ x²`, with
     equality on every law carried by the latitude circle `n_x = x`. As the mean moves, that
     whole circle sweeps the sphere and passes every sample point, hence `Θ(M)`. For a
     well-posed cost the two contacts sweep a curve. Only about `M^{1/2}` points lie within
     sample spacing of that curve, and the count falls accordingly:

     | cost on the qubit, path `(x,0,0)`, `|x|<1/2` | M=128 | 512 | 2048 | log-log slope |
     |---|---:|---:|---:|---:|
     | `n_x²` (node's; contact circle) | 64.5 | 257.7 | 1034.7 | 0.999 |
     | `n_x² + n_y²/2` (two moving contacts) | 14.3 | 29.3 | 56.9 | 0.495 |
     | `n_y²/2 + n_z²` (contacts fixed at `±e_x`) | 1.5 | 1.5 | 1.2 | ≈0 |

     These are means of 24 draws. The rebit `n_x²` row (41.5, 171.2, 687.1; slope 1.01) is
     well-posed: on the circle `n = 1` and `M^{1/n} = M`.
   - *Is the count a fair test of item 10?* Partly.
     - It does count Borgwardt's object: shadow-vertex (right-hand-side) pivots of the master
       between two objectives. Means on a segment are exactly objectives on a segment of the
       dual. So the rebit row is a fair refutation of the `M^{1/(D−1)}` analogue on the circle,
       and the generic-qubit row (slope ½ against ⅓) refutes it on the sphere.
     - But the count depends on the path and the cost: a path along which the contacts do not
       move costs `O(1)`.
     - It says nothing about the cold start or the pivot rule of exchange, which is what
       `al-simplex` runs. The node says so in one sentence (line 446). That sentence belongs in
       the statement.
   - *Fix.*
     - Say in the statement that `n_x²` on the sphere has a contact circle (`κ = ∞`) along the
       whole path.
     - Replace "disprove the proposed sublinear bound" by "disprove the exponent
       `1/(D−1)`".
     - Change the `dag.md` row.
     - Add the natural conjecture with this evidence: for a well-posed path of means, the
       expected number of basis changes is of order `M^{1/n}` times the length of the path
       traced by the contacts. With `M ≍ h^{−n}` this is of order `1/h`: one pivot per mesh
       cell the contacts cross, with no exponent that grows with the rank. That reading suits
       the smoothed spirit better than a linear count, and the rebit case `n = 1` is its proved
       instance.

2. **Statement 7, last sentence, and the qed step (lines 303, 351, 634).**
   - *What is wrong.* "A claim covering every rank and every unitary orbit would be false" is
     justified only by the maximally mixed orbit, which is one null orbit. A reader concludes
     that finite contacts may still be generic at higher rank. For two qubits that is false.
     - For a state of rank `n ≥ 3` with `C > 0`, Wootters' states `y_j` have a diagonal real
       pairing `μ = (λ₁, −λ₂, …)`.
     - Every real orthogonal mixture keeps the average preconcurrence (his Eq. (18)).
     - The equal-concurrence ensembles therefore form a family: in `SO(3)`, three parameters
       against two independent equations at rank 3.
     - Every atom of every optimal law is a zero of every optimal field's slack, by
       complementary slackness. So the contact set is infinite and H2 fails, on an open set of
       states, not on a null one.
   - *My check.* `scratch/review-al-smoothed-D/rank3.py`. For four random states of rank 3 and
     four of rank 4, I solved for equal-concurrence orthogonal mixtures from random starts. Each
     solution is checked to prepare `ρ` to 1e-10 and to attain `E_F = F(C)` to 1e-9.
     - Rank 3: 32–64 optimal ensembles with 91–176 distinct atoms per state.
     - Rank 4: 8–19 ensembles with 32–76 distinct atoms.
   - Rank two is the exception because there the orthogonal freedom is `SO(2)` with one
     equation, and `qb-formation` proves the chord unique. This is also what the brief's item 1
     anticipated ("the conjugation of Wootters makes whole families of contacts").
   - *Fix.*
     - State the dichotomy in Statement 7: finite contacts almost surely at rank two, and
       contact families on an open set at ranks three and four.
     - Replace "Generic regularity … on arbitrary high-dimensional formation orbits remains
       open" by "the finite-contact condition fails generically from rank three. The open
       question is the quotient/manifold condition of Statement 1."
   - Two qubits is the case where that question can be settled: the families are explicit
     orbits of real orthogonal mixing.

3. **Statement 8, the zero side (lines 357–389).**
   - *What is wrong.* The bound
     `Pr(0 < E_F ≤ ε | physical) ≤ 2L√(2 ln2 ε)/(σ√(2π) Pr(physical))` is correct; I re-derived
     the slice-thickening argument. But at an additive tolerance, hardness is not confined to
     `0 < E_F ≤ ε`.
     - A separable state close to the boundary certifies `[0, ε]` only after one finds a
       preparation of cost `≤ ε`.
     - By `E_F ≥ Δ²/(2 ln 2)` and the continuity of `rf-continuity`, deciding `E_F ≤ ε`
       against `E_F ≥ 2ε` decides weak membership in the separable set at a precision
       polynomial in `ε`.
     - That is NP-hard at precision `1/poly` (Gharibian, Theorem 1, local copy).
   - "Known product preparations close the zero side at once" (line 388) is therefore true only
     when the preparation is handed to us.
   - *Fix.*
     - (i) Add the inner shell: the separable states within Hilbert–Schmidt distance `t` of the
       boundary. The same slice argument bounds them, since each section of a convex body loses
       at most `2t` when it is eroded.
     - (ii) Cite Gharibian, Theorem 1, for "the two-sided shell contains worst-case hard
       instances".
     - (iii) Qualify line 388.

4. **The Elementary standard.** These notions are used without being defined on the spot. The
   brief makes each undefined one a major issue; I list them together.
   - Proper real algebraic cone.
   - Semialgebraic set and quantifier elimination (Statements 4, 5, 7).
   - Regular level set, strata and their images (4).
   - The "univariate argument", a Łojasiewicz-type growth bound, never named (4, 7).
   - Projective sine distance (4, 5).
   - Haar measure, Cayley chart, Lie-algebra coordinates, Weyl's eigenvalue density for the
     unitary group (7).
   - Real analytic function with null zero set (7).
   - Relative entropy, joint convexity and Pinsker's inequality (8).
   - Minkowski thickening (8).
   - Sum-of-squares certificate and Gram positivity (9).
   - Lower convex hull, triangulation, shadow vertex, parametric simplex pivot (10).
   - Rayleigh law (11, implicit).

   *Fix.* Statements 8, 10 and 11 can be made self-contained in a few lines each. For 4, 5 and
   7, put a short "what semialgebraic means and the one fact we use" box at the start of the
   section, with the qubit as its example.

## Minor issues and nits

- Statement 5 cites Bürgisser–Cucker–Lotz **Theorem 1.1**, which is about conic condition
  numbers `C(a) = ‖a‖/dist(a,Σ)`. The cap tube bound actually used, with no constant term in
  `ε/σ` and caps of radius `arcsin σ`, is their **Theorem 1.2**. Equivalently, Theorem 1.1
  applied to the conic number `1/d_Z`. Say this; the node's `κ` is not conic, and the bridge is
  the power bound of Statement 4. The application is otherwise correct, and I checked the
  offset-Gaussian cap mixture and the `E csc φ` bound line by line.
- Statement 5: give the exponent of the state-only tail explicitly (`1/(qe)` from the slicing
  bound with `e = deg H`).
- Statement 4: say plainly that properness is proved by a dimension count, not by an example.
  An explicit well-posed instance exists at every rank, at degree two:
  `f(P) = −Σ_j ⟨e_j|P|e_j⟩²` with `e_j` an eigenbasis of `ρ`.
  - Its slack `1 − Σ_j |z_j|⁴` vanishes exactly at the `e_j`, with chart Hessian `4I`.
  - The weights are the eigenvalues, the columns are independent, and the field is `−I`.
  - Here is the smallest example, and it covers ranks where intuition is poor.
- Statement 7, Gaussian rotation: the wrapped eigenphase density of a 4×4 Hermitian Gaussian of
  scale `σ` is `O(σ^{−4})`, not just `O(σ^{−16})`. The Vandermonde factor contributes `σ^{12}`.
  The final tail `σ^{−16} t^{−β/13}` improves accordingly.
- Statement 7: notation clashes. `v` is the chord direction here but a different vector in
  `qb-formation`. `C` is both the concurrence and a generic constant (lines 319, 331, 333, 341).
  `k` is both the degree in H3 and the root scale.
- Statement 8: Ruskai's Theorem 6 is stated for `ρ₁₂, γ₁₂ > 0`, but the node applies it to pure
  atoms and dephased (singular) states. Add the one-line limit (mix with `εI`, then use joint
  convexity and lower semicontinuity).
- Statement 8: the factor `L = (d_A d_B)² − 1` can be replaced by `O(L^{1/4})` using the Gaussian
  surface area of convex bodies (Ball; Nazarov). That source is not in `refs/`, so I offer this
  as a pointer only. In large dimension it changes the bound qualitatively.
- Statement 10, line 446: "Even for Haar rays, the added coordinate `n_x²` fixes a preferred axis."
  The real issue is the contact circle (major 1), not the axis.
- Statement 11 proves the gap tail on the circle only. The title of my part mentions the sphere,
  but the statement claims only the eigensolve there. On the sphere the gap of a 3×3 real
  symmetric matrix has a `u²` tail as well; one sentence would complete it.
- Line 11 ("a power tail on every rank-two two-qubit orbit") is right. Add "and only there"
  (major 2).

## The two standards

**Elementary.** See major 4.

**From the Book.**
- *Statement 7.* The natural form is short and is exactly the user's picture: on a rank-two
  support, `κ = ∞` exactly on the separable part of the support (`C = 0`, the product chord) and
  on double-root supports. Away from them `κ` is bounded by a power of `1/C`, `1/d` and the
  fixed spectrum. The concurrence itself is the distance-like quantity. Lead with this; the
  Cayley charts and the torus wrapping are bookkeeping.
- *Statement 10.* Restate it as a count of sample points swept by the contacts, as in major 1.
- *Statement 8.* Make the shell two-sided.
- *Statements 4–5.* The dimension count with degree-five jets is clean. The exponent `q` from
  quantifier elimination is unavoidable at this generality, and the node says so honestly.
- *Statement 9.* It is fine as stated. The antisymmetric example is the standard one and is
  short.

## How far the node supports the user's belief

The user's belief: hard instances of `E_F` are a thin set near the boundary of the separable
states, and the right perturbation removes them.

**Where the node supports it.**
- At **rank two** (Statement 7) the support is precise. The ill-posed states are exactly the
  separable part of the support (the product chord) and the double-root supports. A small random
  global unitary moves a state off the chord by an amount proportional to `σ`: from a start on
  the chord I measure median `C/σ ≈ 0.35` at `σ = 0.02, 0.08, 0.2`. A thin bad set lying on the
  separable boundary, removed by perturbing the cut, is the user's picture realised.
- For **polynomial costs** with full coefficient noise (Statements 4–5) the ill-posed costs are a
  proper algebraic cone with a power tail.
- At an additive tolerance (Statement 8) the states of small positive `E_F` lie in a shell of
  probability `O(√ε/σ)`.

**Where the node contradicts it.**
- From **rank three on, even for two qubits**, the finite-contact well-posedness fails on an
  open set (major 2). The "hard" set in the node's sense is then not thin, and a different
  condition (contact families modulo symmetry) is needed.
- Smoothing buys **accuracy, not dimension**. The coarse certificate stays exponential in the
  rank (Statement 9: exponentially many price queries even with a margin), and the shell bound
  grows with the dimension.
- Near the separable boundary the worst case is genuinely NP-hard (Gharibian, Theorem 1). That
  is consistent with the belief, but nothing proves the instances away from the shell are easy.

**What remains open.**
- The quotient condition at rank ≥ 3.
- Any explicit exponent `q`.
- Typical cost at large local dimension.

## Checked (what I verified and how)

All runs: `bin/light -- .venv/bin/python scratch/review-al-smoothed-D/<script>`, from the repo
root. The code is my own and imports nothing from `src/al-smoothed`. Outputs are in
`scratch/review-al-smoothed-D/*.out` and `*.json`.

- **`rank2.py` (Statement 7).**
  - Method:
    - Wootters' concurrence at rank two from the singular values of `Bᵀ(Y⊗Y)B`, with
      `ρ = BB†`.
    - The field from a central-difference gradient of `E_F` in the logical ball.
    - The slack minimised on a 181×360 sphere grid, then refined from 10 separated starts.
    - Hessians in an exponential chart.
    - The 10×10 contact system by finite differences.
  - 300 Haar-random rank-two frames at spectrum (0.65, 0.35):
    - Exactly 2 contacts in 300/300.
    - The contacts match the `qb-formation` chord ends to 5e-8.
    - The least slack is ≥ −2e-10.
    - The contact Hessian is at least the node's bound `k²d²a²/(3 ln 2)` in 300/300 (smallest
      ratio 2.47).
    - The contact system is invertible: smallest singular value at least 0.014, median 0.34.
  - Rotated cut from `span{00,11}` on the product chord, σ ∈ {0.02, 0.08, 0.2}, 100 draws each:
    - 2 contacts always.
    - Median `C` = 0.0069, 0.028, 0.076.
    - The median smallest singular value of the contact system is 0.014, 0.057, 0.124, which
      scales like `C`.
  - Also checked by hand:
    - The strong-convexity constants `F'(s)/s = atanh t/(t ln2)` and `F'' ≥ 1/(3 ln 2)`.
    - The transverse projection length `≥ a`.
    - The longitudinal bound `2|x−x̄|/a`.
    - The Bell/`|01⟩` and `{00,11}` witnesses of non-identical vanishing.
    - The null-set argument through the exponential map.
    - The cylinder bounds `3s²/(2σ²)` and `s²/(2σ²)`.
    - `F'(C) ≤ 1/ln 2`.
- **`rank3.py`** (major 2). See above: 8 states, all with infinitely many optimal atoms.
- **`pivots.py` (Statement 10).**
  - Method: exact lower facets of the lifted hull (`scipy.spatial.ConvexHull` in 3D and 4D),
    with the segment intervals obtained from barycentric coordinates that are affine in `x`.
    M from 32 to 2048, 24 draws each.
  - The node's table is reproduced:
    - Rebit 11.2 / 20.7 / 41.5 / 83.9 against the node's 10.0 / 21.0 / 43.7 / 84.3.
    - Qubit 15.9 / 32.1 / 64.5 / 131.8 against 16.5 / 34.4 / 65.0 / 126.8.
  - The generic and fixed-contact costs give the slopes 0.495 and ≈0 shown in major 1.
  - I re-checked the block/breakpoint argument of step 1 (Jensen floor `x²`, midpoint gap
    `h²/4` against `h²/16`).
- **`pinsker.py` (Statement 8).**
  - Two qubits: `Δ` is computed by an SDP over PPT states (= separable).
  - Over 120 random states mixed toward a Bell state, the minimum of
    `E_F/(Δ²/(2 ln 2))` is 1.39, so the bound is never violated.
  - Isotropic line: the PPT distance equals `2(F − 1/d)` to 1e-6 for d = 2, 3 at three values of
    `F`.
  - By hand:
    - The binary relative entropy has second derivative `1/(p(1−p)) ≥ 4`, giving
      `D ≥ ‖ρ−η‖₁²/(2 ln 2)` bits with the **full** trace norm, which is the `dictionary.tex`
      convention.
    - With a halved trace distance `δ` the bound would read `2δ²/ln 2`. The brief's
      `δ²/(2 ln 2)` is true but weaker by 4.
    - The slice-thickening estimate.
- **`small.py` (Statements 11 and 9).**
  - At the centre, Monte Carlo gives `P(gap ≤ u)` = 0.0310 / 0.1169 / 0.6743 against the exact
    1 − e^{−u²/8σ²} = 0.0308 / 0.1175 / 0.6753 (σ = 0.1, 4·10⁵ draws). Off centre the value
    0.091 is below the bound 0.125.
  - The antisymmetric state for `s = N = 3` is symmetric under simultaneous permutations, with
    `⟨Swap_A⟩ = −1` and `⟨G⟩ = −3/4`.
- **Statement 4 by hand.**
  - The degree-five interpolation (`L_i³` times a truncated jet; `B = L_iL_j` with `B²·linear`
    at an extra point, the coefficient argument via traces).
  - Ontoness of the mean derivative.
  - The submersion onto Hessians.
  - The covering of all `κ = ∞` costs by the two incidences, including uniqueness of the field
    from value and gradient rows at contacts that span the support.
  - The cone/homogeneous-component step.
  - The growth bound `κ ≤ C d_Z^{−q}` with `q`, `C` existential (from the semialgebraic
    description of `κ`, no value). It is quoted correctly as such.
- **Citations against local copies.**
  - BCL Theorems 1.1–1.2 and the caps `B_P(a,σ)` of radius `arcsin σ`.
  - Basu Theorem 2.27 (output bounds; the node's product bound is a safe overestimate for one
    quantifier block).
  - Wootters Eqs. (9)–(10), (14)–(18).
  - Ruskai Theorems 6–7 (with the positivity hypothesis noted above).
  - Gharibian Theorem 1 (used in major 3).
- **Not checked.**
  - Statements 1–3, 6, 12, 13 (other reviewers' parts).
  - The numerical tail table of "What was measured". Its rotated-cut medians depend on the
    covariance convention for `H`, which I did not match.
