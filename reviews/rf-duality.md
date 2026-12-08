# Review of rf-duality — round 1
Reviewer: Claude Opus 5.5
Verdict: FIX NEEDED

Every statement in the node is true as stated, and every step of both proofs checks. I found no
false claim and no gap. The verdict is FIX NEEDED for two major issues, both cheap to fix. First,
compactness carries the whole proof and is never explained (elementary standard). Second, the
prior-work remark is inaccurate: it understates what Carrijo et al. already prove, and it misses
that the node's own qubit example refutes an equation of Uhlmann that the node cites.

Answers to the brief's specific questions:
- **Is `r²` sharp in every rank?** Yes. The example in ⟨1⟩5 is correct for every `r`. The `r²` rays
  `e_a`, `(e_a+e_b)/√2`, `(e_a+ie_b)/√2` form a real basis of the Hermitian matrices on `V`. Their
  mean is full rank. The cost `min_j dist(P,Q_j)` forces the unique optimal law to be uniform on
  all `r²` rays. I checked this on a qutrit: the 9 projectors have rank 9, the LP on these 9 rays
  plus 3000 random ones returns exactly 9 atoms of mass 1/9, and the mean has eigenvalues
  0.222, 0.293, 0.485.
- **Support versus ambient space.** The statement treats this correctly. On `V = supp ρ`, `ρ` has
  full rank, and the dual maximum is attained with `0 ≤ MI_V − H ≤ (osc f/λ_min)I_V`. With
  witnesses and `e(W)` taken on a larger space, the value is still the roof, but only as a
  supremum. The qubit example (`ρ = P_0`, `f = −√Tr(QP)`) is correct: averaging `y_H ≤ f` over the
  two rays `√(1−t)|0⟩ ± √t|1⟩` gives `tH_11 ≤ −√t`. Note that this `f` equals `−dist(P,P_0)`, which
  is 1-Lipschitz for the dictionary's distance, so the failure is not a pathology of irregular
  costs. Numerically: on finer and finer ambient grids, the grid dual value stays exactly 0 while the
  norm of the grid-optimal witness grows like the inverse grid spacing (see Checked).
- **The uniform bound** `sup_σ |R_f − R_g| = ‖f−g‖_∞` is proved in `rf-continuity` ⟨1⟩4, and it is
  correct (see that review).
- **Silent weakening relative to the task file.** I found none. All four task items are covered.
  "For ρ of full rank on V; say what happens otherwise" is answered by the ambient paragraph, since
  `ρ` always has full rank on `V = supp ρ`. "An vs every" is answered and proved correctly. Plan
  item A2 also lists continuity, which went to `rf-continuity` as the task said.

## Blockers
None.

## Major issues
1. **Compactness is used throughout and never explained (elementary standard).** Where it is used:
   the statement ("compact convex hull"); ⟨2⟩2 ("the graph is compact… this parameter set is
   compact… continuous image… closedness puts the integral in K"; the finite cover by
   `ε/2`-balls); ⟨2⟩1 of ⟨1⟩3 ("closed, since K is compact"; the nearest point "inside a
   sufficiently large closed ball"); ⟨2⟩2 ("a convergent subsequence"). Neither the node nor the
   dictionary defines the notion. The brief for this wave says it must be explained on the spot.
   *Fix:* one sentence after H2: "A set in a finite-dimensional real space is *compact* if it is
   closed and bounded. Then every sequence in it has a convergent subsequence with limit in the set,
   a continuous function on it attains its minimum and maximum, its image under a continuous map is
   again compact, and finitely many balls of any radius cover it." With that sentence every use above
   becomes elementary. Also give one line for "E is closed": a limit of points `(X_n,h_n)` of `E`
   lies above a limit point of `K`, along a subsequence.
2. **The prior-work remark is inaccurate in two places.**
   (a) *Carrijo et al.* do more than "give the finite-ensemble optimisation and its Hermitian dual".
   I read `refs/carrijo-2020-…/paper.txt`, p. 3, right after eq. (4). For a nonnegative continuous
   cost and `ρ` of full rank on its range, they state four things. There is no duality gap. An
   optimal dual solution `X*_ρ` exists and the set of such solutions is bounded (via Goberna–López
   Thm 8.1). There is an explicit bound `δ = (r−1)λ_max/λ_min` (App. B, Lemma 1). And the KKT
   condition is `ρ ∈ conv(E_ρ(X))`, which is the contact-set criterion for finite ensembles. A
   nonnegative cost is no restriction, because adding a constant to `f` adds it to the roof. So
   duality, attainment on the support, a `1/λ_min` bound and the contact criterion are all prior.
   The remark should say so. The honest differences are these: the node gives a self-contained
   elementary proof with no semi-infinite-programming theorem; it covers arbitrary Borel laws and
   proves "an ⇔ every"; its bound `‖MI−H‖ ≤ osc f/λ_min` does not depend on `r` (Carrijo's has a
   factor `r−1`); it proves the `r²` count sharp; and it gives the ambient failure of attainment.
   (b) *Uhlmann*, eq. (35), in the proof of Prop. 3.6, asserts for **every** `ω ∈ Ω` that there is an
   affine function `l` on the state space with `l ≤ g^∪` and `l(ω) = g^∪(ω)`. The node's own example
   in ⟨1⟩6 (`ω = P_0`, `g = −√Tr(QP)`) shows that this fails at rank-deficient `ω`: such an `l` would
   be exactly an attaining ambient witness. The node cites eqs. (31)–(36) without noting this. The
   remark should say that eq. (35) holds at full-rank `ω`, and on the face of `ω` in general, but not
   as stated. This is a genuine point the node contributes, and it now goes unmentioned. (Uhlmann's
   proof of Prop. 3.5, just before Definition 3.2, also already contains the `d²` count, by
   Carathéodory on a boundary face. The remark does credit this.)

## Minor issues and nits
- ⟨2⟩2 of ⟨1⟩3 concludes `Tr(Hρ) = R_f(ρ)`, but only `≥` follows from the limit. The `≤` comes from
  weak duality in ⟨1⟩4 (`y_H ≤ f` integrated against an optimal law). Either say "≥" there or move
  the sentence.
- Statement, first paragraph: for a state `σ` of `V` with smaller support, the dictionary defines
  `R_f(σ)` with laws on rays of `supp σ`, while the node uses laws on rays of `V`. The kernel
  argument in ⟨1⟩2 shows that the two agree. State that in the statement, in one clause, because
  `rf-continuity` and later nodes rely on it.
- ⟨1⟩4, the remark on `f = 1`: it is correct, but it is a comment on council item A11 and not part
  of the proof. Move it after the proof.
- The bound `0 ≤ MI_V − H ≤ (osc f/λ_min)I_V` is a useful explicit constant, so state it in the
  statement. Downstream algorithm nodes (`al-grid`) will want it. Numerically it holds with wide
  slack: in the qubit family `ρ_t = diag(1−t,t)` with the cost above, the optimal `‖MI−H‖ = (1+t)/(2√t)`
  against the bound `1/t`. So the `λ_min` dependence is not sharp there. Do not claim that it is.
- ⟨1⟩2 of the extreme-point proof: "countable base" is topology jargon. The node's own gloss
  (rational balls) is enough, so drop the term.
- Check paragraph: the duality comparisons use only costs that depend on the height `z` alone, where
  the witness is just the tangent, so they do not test the theorem where the witness is not obvious.
  My qutrit test below fills this gap. The numbers are typed into the node by hand from the script
  output (rule 6 asks for `runs/` or the script). They match the output exactly.
- The remark "Is this the natural form?" explains the atom saving but proposes no alternative. See
  below.

## The two standards
**Elementary.** Notions used without definition on the spot or in the dictionary: *compact* (with
Bolzano–Weierstrass, attainment of extrema, continuous images, finite covers); that is major issue 1.
*Countable base* (nit). Everything else is defined on the spot or is basic: Carathéodory's
reduction is proved in ⟨2⟩1, the separating plane is built from a nearest point in ⟨2⟩1 of ⟨1⟩3,
and *support of a law* and *extreme* are defined in place. Weak convergence of measures is avoided
entirely, which is good.

**From the Book.** The statement is the natural one, and the proof is short for what it covers. I
would make one change to the duality step, so that it reads as the task asks ("the lower boundary of
a compact convex set is supported by planes") and *explains* the ambient failure instead of only
exhibiting it. Take a supporting plane of `K` at the boundary point `(ρ, R_f(ρ))`; it is the limit
of the nearest-point planes of ⟨2⟩1, normalised. Then show that it is not vertical. A vertical plane
would give a nonzero traceless `A` with `Tr(AP) ≥ Tr(Aρ)` for every ray `P` of `V`, so
`λ_low(A) ≥ Tr(Aρ)`. Since `ρ > 0` on `V`, that forces `A = λ_low(A)I_V`, hence `A = 0`. So:
*attainment ⇔ only non-vertical planes support at ρ*, and full rank is exactly what excludes vertical
ones. At a rank-deficient `ρ` in a larger space, vertical planes appear, and the qubit example is a
case where only those support. Keep the `osc f/λ_min` bound as a separate remark; it is the
quantitative form of "not vertical". The atom count could likewise be given as a corollary of the
extreme-point statement: the optimal laws are the laws in `𝓜(ρ)` carried by `C(W)`, a face of
`𝓜(ρ)`, whose extreme points are extreme in `𝓜(ρ)`. That makes A2 and A3 one picture. The present
proof of ⟨1⟩5 is fine, though, and avoids an extreme-point existence theorem, which the reader would
not know.

## Checked
- Read in order: `waves/wave-02-tasks/_reviewer-common.md`, `reviews/REVIEWER.md`, `CLAUDE.md`,
  `NORTHSTAR.md`, `dictionary.tex` (Ambient objects; Measures, ensembles and roofs), the `dag.md`
  rows, plan items A2–A3 (`plan/plan.tex`), `waves/wave-02-tasks/rf-duality.md`, and both nodes. I
  did not read `session/` or `plan/drafts/`.
- Step by step: ⟨2⟩1 (Carathéodory: the weight update keeps the weights nonnegative and drops at
  least one point); ⟨2⟩2 (`m = r²`; the `ε`-partition gives an error ≤ `ε`); ⟨1⟩2 (kernel argument;
  the interval; the largest convex minorant via a finite lowest law); ⟨2⟩1 of ⟨1⟩3 (the sign
  argument `ε·u_h > 0` is right); ⟨2⟩2 (`D = MI−H ⪰ 0` from `y_H ≤ f`;
  `λ_min Tr D ≤ Tr ρD < osc f + ε`; the bound `D ⪯ (Tr D)I`); ⟨1⟩4 (gap identity; `e(H) = 0`;
  both quantifiers: optimal μ ⇒ `μ(C(W)) = 1` for every optimal W, because the integrand is
  continuous and nonnegative and `C(W)` is closed; `μ(C(W)) = 1` for one optimal W ⇒ μ optimal);
  ⟨1⟩5 (affine independence on the trace-one plane ⇔ linear independence; sharpness: the
  off-diagonal entries `1/2` and `−i/2` separate the pair coefficients); ⟨1⟩6 (weak duality plus
  the ambient separating plane; the counterexample). Extreme laws: ⟨1⟩1 (densities `1 ± h` keep the
  mean, and the mass by its trace); ⟨1⟩2 (`r²+1` matrices in a real space of dimension `r²` are
  dependent; a finite support consists of atoms); ⟨1⟩3. The equator split
  `1 ± ½cos 2φ` is orthogonal to `1, cos φ, sin φ`. All correct.
- References read locally: Uhlmann (`refs/uhlmann-2011-…/paper.txt`) Props. 3.5–3.6, eqs. (31)–(36),
  and Example 3; Carrijo (`refs/carrijo-2020-…`) eqs. (2)–(4), the text after them, App. B Lemma 1;
  Pinelis (`refs/pinelis-2016-…`) Thm. 1, the definition of `Δ_f^{(k)}`, Cor. 11. The citation
  numbers in the node are right, and Pinelis Cor. 11 is exactly the extreme-law statement with
  `k = r²` moment functions (the trace among them fixing the mass).
- Ran `bin/light -- .venv/bin/python test/rf-duality/check_rf-duality.py` (0.9 s): "4034 rays, 8 LP/witness
  comparisons: max gap 6.62e-13, max active latitude error 0 / Off-grid quadratic excess
  0.000244140625, expected 0.000244140625 / Sharp example: 4 atoms at mass 0.250000. Pole rank 2;
  equator split moment residual 6.23e-17." This matches the node.
- My scripts, all numerical (float64, HiGHS), in `scratch/review-rf-duality/`:
  - `stress.py` (seed 7, 2 min 39 s). Part 1: qutrit sharpness, rank 9, 9 atoms at 1/9, LP value
    1.4e-8 (the rounding in `dist`). Part 2: three random qutrit states on 6000 random rays with a
    non-symmetric, non-smooth cost. The grid LP gives ≤ 9 atoms (exactly 9). The grid witness,
    re-evaluated with a global search for `e(W)`, gives a valid lower bound in every trial (weak
    duality), and `MI−H` has eigenvalues in [7.2, 18.7] against the bound `osc f/λ_min` ∈
    [163, 1072]. The raw gaps 0.2–0.46 only reflect the coarse grid. Part 3: ambient qubit at `P_0`
    on grids of n = 200, 2000, 20000 points. The grid dual value is 0 every time, and the witness
    norm is 127, 1273, 12732, growing ∝ n, as the non-attainment predicts. Part 4: see the
    `rf-continuity` review.
  - `qutrit_duality.py` (seed 11): a cutting-plane refinement to test *strong* duality on that
    qutrit cost, on three random full-rank states (`λ_min` = 0.179, 0.082, 0.094). After 15, 20 and 28
    rounds, the primal LP value `U` (an exact ensemble, so a true upper bound) and the dual value `L`
    of the LP witness (with `e(W)` from a global plus local search) agree to 3.0e-7, 6.3e-7 and
    8.3e-7, each with exactly 9 = `r²` atoms. So strong duality, with a witness on `V`, holds
    numerically on a genuinely asymmetric, non-smooth qutrit cost. Seed 11, 15 min. `L` is numerical
    and not certified, since `e(W)` comes from local searches.
  - Did not find any statement of the node that fails.

# Review of rf-duality — round 2
Reviewer: Claude Opus 5.5
Verdict: ACCEPT

Every statement in the revised node is true as stated, and the proofs given prove it. Both round-1
majors are fixed. The new vertical-plane step is correct and is the right explanation of where full
rank enters. The Uhlmann refutation is correct and stated fairly, and I checked it against the paper.
Only minor issues remain. They are listed below, to be fixed without another review.

## Round-1 issues, one by one
- **Major 1 (compactness unexplained): fixed.** The paragraph after H2 defines compact as closed and
  bounded in finite-dimensional coordinates. It lists the facts used: convergent subsequences, finite
  covers by balls, continuous images and attained extrema. ⟨2⟩1 of ⟨1⟩3 now proves that `E` is
  closed (lines 93–95). Every later use of compactness rests on that paragraph.
- **Major 2a (Carrijo et al. understated): fixed.** The remark now credits no duality gap,
  existence and boundedness of optimal dual solutions, and the contact (KKT) criterion. It notes the
  sign convention `X = −H`, which is right (their feasibility condition `E + Tr(ψX) ≥ 0` is
  `y_{−X} ≤ f`). It quotes App. B Lemma 1 correctly. The restriction "`r ≥ 2`" is a careful
  touch: at `r = 1` their `δ = 0`, but the optimal `X = −E(φ)` need not vanish, so their lemma is
  false there as stated. See minor 1 for one remaining imprecision.
- **Major 2b (Uhlmann eq. (35)): fixed.** See "Uhlmann" below.
- Minor, `Tr(Hρ) = R_f(ρ)` from a limit giving only `≥`: **fixed.** The new limiting plane passes
  through `(ρ, a)` itself (line 114), so the height at `ρ` is exactly `a`. `e(H) = 0` then follows
  by weak duality in ⟨1⟩4 (line 132).
- Minor, smaller supports in the statement: **fixed** (lines 25–27).
- Minor, the `f = 1` comment inside the proof: **fixed** (Remark "Scalar witnesses").
- Minor, state the witness bound: **fixed** (lines 35–39). It is now stated for *every* optimal
  `W`, and the proof covers every optimal `W` (lines 137–142).
- Minor, "countable base": **fixed** (rational balls, lines 207–212).
- Minor, Check only tests height-only costs; numbers typed by hand: **fixed.** The script now has an
  asymmetric qutrit test with a certified-in-principle lower bound (Lipschitz control of the symbol
  by its spectral spread; I checked the argument). The output is read in with `\InputIfFileExists`.
- Minor, "Is this the natural form?" proposes nothing: **partly fixed.** It now gives the face
  picture of the optimal laws. It does not say whether the atom count could be stated as a corollary
  of the extreme-law theorem. That is a nit.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
1. **Carrijo comparison, the witness bound.** Lines 246–250 say "our elementary plane argument gives
   a bound on `MI_V − H` with no explicit rank factor". The bound does not come from the plane
   argument. It comes from the trace estimate in ⟨1⟩4, which is Carrijo's own App. B argument:
   their `x_k ≥ −1` and `Tr(ρX) ≤ 0` are `D ⪰ 0` and `Tr(ρD) ≤ osc f` after shifting. The two bounds
   also bound different things (`MI − H` against `‖H‖`), and neither is uniformly smaller: at
   `r = 2`, `(r−1)λ_max/λ_min = (1−λ_min)/λ_min < 1/λ_min`. Say: "The same trace argument as their
   App. B gives `0 ≤ MI_V − H ≤ (osc f/λ_min)I_V` for every optimal witness, at every rank and for
   every continuous cost."
2. **The bound is attained; state it.** In round 1 I asked the node not to claim that the `λ_min`
   dependence is sharp. It is, in fact, sharp in every rank. Take `Q` the projector on the least
   eigenvector of a diagonal `ρ` with least eigenvalue `t₀`, and `f(P) = max(0, 1 − Tr(QP)/t₀)`.
   Then `osc f = 1`, `M = 1` and `R_f(ρ) = 0`. The ray mean can be kept at `Tr(QP) = t₀` exactly,
   using a basis in which a traceless matrix has zero diagonal; the same device appears in my check
   of `rf-continuity`. The witness `H = I − Q/t₀` has `y_H = 1 − Tr(QP)/t₀ ≤ f`, `e(H) = 0` and
   `Tr(Hρ) = 0`, so it is optimal, and `‖MI − H‖ = 1/t₀ = osc f/λ_min`. Verified numerically for
   `d = 2, 3, 4` and `t₀ = 0.3, 0.1, 0.01` (see Checked). This is a one-line addition to the
   statement: "the constant cannot be improved".
3. **Uhlmann, fairness.** The refutation is correct (see Checked). Add one clause so that no reader
   takes it as a refutation of Prop. 3.6 itself: "Prop. 3.6 is unaffected: applying (35) inside the
   face of `ω`, as in step ⟨1⟩3, gives a complete leaf, because optimal decompositions of a state of
   a face stay in that face." Also, "the dimension-squared count" is in the paragraph after the proof
   of Prop. 3.5, not in Prop. 3.5 or eqs. (31)–(34). Say "and, in the proof that follows, the
   dimension-squared count".
4. **The ambient example can show the supremum, not only non-attainment.** For
   `H_h = diag(0, h)` with `h ≤ −1/2`, `e(H_h) = min_q(−√q + |h|q) = −1/(4|h|)`. So the dual values
   `−1/(4|h|)` tend to the roof `0` only as `‖H_h‖ → ∞`. This one line makes the "supremum, not
   maximum" claim of the statement concrete. Checked numerically for `h = −1, …, −1000`.
5. ⟨2⟩2 of ⟨1⟩1: "diameter at most ε" should name the norm, the Euclidean norm of
   `(P, f(P))` with `Tr(AB)` on matrices, so that "the mean displacement, at most ε" bounds the norm
   of the change in the integral (nit).
6. Line 120: "This excludes every vertical supporting plane of `K` at this mean". The argument
   was run for `E`, but it applies verbatim to `K`, because only rays are used. Fine. Say "of `E`
   (equivalently of `K`)" (nit).
7. The node now depends on nothing in draft status, and `rf-continuity` cites only ⟨1⟩1–⟨1⟩2. Good.

## The two standards
**Elementary.** Every notion is defined on the spot, in the dictionary, or is basic: compact (on the
spot), Borel law (dictionary), support of a law (on the spot, ⟨1⟩2 of the second proof), extreme
(on the spot), supporting plane, Carathéodory reduction (proved), nearest point (constructed).
"Lipschitz" in ⟨1⟩6 is in the dictionary. No undefined notion is used, and no jargon (the remark avoids "KKT"). "Face" in the closing remark is in the dictionary for states; for
laws it is used loosely, which is acceptable in a remark.

**From the Book.** The statement is the natural one. The vertical-plane step (⟨2⟩2 of ⟨1⟩3) now says
exactly why full rank matters, and the ambient example is its converse. I would make two small
changes. First, state the witness bound with "attained" (minor 2): together with the ambient example,
it gives a complete picture, a witness of size about `1/λ_min` that blows up as the rank drops. Second,
in the ambient example give the family `H_h` (minor 4). Then the reader sees the supremum being
approached by witnesses whose size tends to infinity, which is the same phenomenon at `λ_min = 0`.

## Checked
- Read the task file, `_reviewer-common.md`, `REVIEWER.md`, `CLAUDE.md`, `dictionary.tex`, the
  `dag.md` rows, round 1, and the revised node, line by line. I did not read `session/` or
  `plan/drafts/`.
- Every step re-derived: Carathéodory (⟨2⟩1); compactness of `K` and the ε-partition (⟨2⟩2); the
  kernel argument and the interval (⟨1⟩2); the nearest-point plane, with `ε·u_h > 0` from
  `u·(x−q) ≥ 0` and `u·(b−q) = −‖u‖²` (⟨2⟩1 of ⟨1⟩3); the limit plane through `(ρ,a)`, and
  `s = 0 ⇒ m ≥ Tr Aρ ⇒ 0 ≥ Tr ρ(A−mI) ≥ λ_min Tr(A−mI) ⇒ A = mI = 0` (⟨2⟩2); the gap identity,
  `e(H) = 0`, both quantifiers, and `D = MI−H ⪰ 0` because `y_H ≤ f ≤ M` on every ray, so
  `λ_min Tr D ≤ Tr ρD = M − R_f(ρ) ≤ osc f` (⟨1⟩4); the `r²` reduction and sharpness (⟨1⟩5); the
  ambient supremum and the counterexample `tH₁₁ ≤ −√t` (⟨1⟩6); the extreme-law proof (densities
  `1 ± h`; `r²+1` disjoint balls; independence fixes the weights); the equator split. All correct.
- **Uhlmann** (`refs/uhlmann-2011-…/paper.txt`, lines 535–640). Prop. 3.5 assumes `Ω`, `Ω_pure`
  compact and `g` continuous. The proof of Prop. 3.6, under the same assumptions, asserts for "any
  `ω ∈ Ω`" an affine `l` with `l ≤ g^∪` and `l(ω) = g^∪(ω)` (eq. (35)), with no argument. With
  `Ω = Ω(C²)`, `ω = P_0`, `g = −dist(·,P_0)` (continuous, 1-Lipschitz): `g^∪(σ) = −√σ₁₁` (proved in
  `rf-continuity` ⟨1⟩6). An affine `l` on states is `Tr(Hσ)`, and `l ≤ g^∪` on the diagonal states
  forces `h₁₁q ≤ −√q` for all `q ∈ (0,1]`, which is impossible. So eq. (35) is false at this `ω`, as
  the node says. The node's wording ("refutes this ambient assertion"; "holds at full rank and … on
  its own support face") is accurate and does not overclaim. Minor 3 adds that Prop. 3.6 survives.
  The `d²` count is in the paragraph after the proof of Prop. 3.5 ("length `n+1`… achievable length
  `d²`").
- **Carrijo** (`refs/carrijo-2020-…/paper.txt`): eqs. (2)–(4); p. 3 (Slater ⇒ no gap; Goberna–López
  Thm 8.1 ⇒ an optimal `X*_ρ` exists and the optimal set is bounded; the KKT condition
  `ρ ∈ conv(E_ρ(X))`); App. B Lemma 1 (`δ = (r−1)λ_r/λ_1`, for `0 ≤ E ≤ 1`) and its proof. The node's
  account is correct.
- **Pinelis** Cor. 11: as in round 1, not re-read.
- Author's script: `bin/light -- .venv/bin/python test/rf-duality/check_rf-duality.py` (1.9 s)
  reproduces `test/rf-duality/rf-duality-output.txt` exactly: "4034 qubit rays, 8 LP/witness pairs,
  max gap 6.62e-13 … Asymmetric qutrit LPs gave 9, 9, 9 atoms, max gap 1.17e-15." I checked the
  validity argument of its qutrit lower bound. With spectral spread `≤ 20`, `|y_W(P) − y_W(Q)| ≤ 20
  dist(P,Q)`. Then site and cap feasibility imply feasibility on every ray for
  `f = min{4, min_j(c_j + 20 dist(P,Q_j))}`.
- My script `scratch/review-rf-duality-r2/stress_r2.py` (seed 2026, output in
  `stress_r2-output.txt`), parts A and B:
  - A (is the witness bound attained?). `f = max(0, 1 − Tr(QP)/t₀)`, `H = I − Q/t₀`, `ρ` diagonal with
    least eigenvalue `t₀` on `Q`. For `d = 2, 3, 4` and `t₀ = 0.3, 0.1, 0.01`: `max(y_H − f)` is at most
    8.9e-16 on 20000 random rays, `|Tr Hρ|` is at most 2.2e-16, and `‖MI − H‖ = 1/t₀`. It equals
    `osc f/λ_min` whenever `t₀ = λ_min` (3.33333, 10, 100). In the two rows where my random `ρ` had
    `λ_min < t₀` (d = 3, 4 at `t₀ = 0.3`), the bound is strict, as it should be.
  - B (ambient supremum). `e(diag(0,h))` on a grid of 2·10⁶ heights: −0.25, −0.025, −0.0025 for
    `h = −1, −10, −100`, equal to `−1/(4|h|)` to 8 digits. At `h = −1000` the grid is too coarse:
    the minimiser `q = 2.5·10⁻⁷` lies below the grid step, so the grid gives −0.000207 against
    −0.00025.
  - Strong duality on asymmetric qutrit costs was tested in round 1 (cutting planes, gaps ≤ 8.3e-7)
    and is now in the author's script. I did not repeat it.
- I found no statement of the node that fails.

# Check of the standards revision

Reviewer: GPT-6.2 Astra

Verdict: FIX NEEDED

The nearest-point lemma and the six numbered statements hold. One explicit family claimed to be feasible in the proof of Statement 6 violates the constraint. The correction is confined to that example.

## Blockers

None.

## Major issues

1. **Statement 6, proof step ⟨1⟩2, lines 460–462.** Write $W_h=\operatorname{diag}(0,h)$. For $h\le-1/2$, minimising $|h|x^2-x$ with $x=\sqrt q\in[0,1]$ gives $e(W_h)=-1/(4|h|)$ at $q=1/(4h^2)$. The printed definition $H_h=W_h+e(H_h)I$ sets the shift to $e(W_h)/2$, since $e(W_h+cI)=e(W_h)-c$. At $h=-1$ and $q=1/4$ this gives $y_{H_h}=-3/8$ while $f=-1/2$. It exceeds the cost by $1/8$. Use $H_h=W_h+e(W_h)I$ instead. Then $e(H_h)=0$ and $\operatorname{Tr}(H_h\rho)=-1/(4|h|)\uparrow0$. The separate proof of nonattainment, averaging the two signs to get $H_{11}\le-1/\sqrt t$, is valid for *all* Hermitian fields.

## Minor issues and nits

- In lines 466–470 specify a supporting plane **of the epigraph**. The graph hull itself also has the horizontal upper support $h=0$ at this state. The accepted proof explicitly named the epigraph.
- The accepted example also said that *every* approaching sequence escapes to infinity. Restore this quantifier if preserving the full content. A bounded subsequence would converge along a further subsequence to a feasible attaining matrix by closedness and continuity. For the unconstrained $W$ form the same argument applies after scalar normalisation, since $|e(W)-e(W')|\le\|W-W'\|_{\rm op}$. Statement 2(d) already supplies the ambient $W$ formula.
- Lines 486–491 retain an older imprecision in the comparison with Carrijo–Cardoso–Avelar. At $r=2$ their numerical constant is smaller if $\operatorname{osc}f=1$, or when comparing worst-case bounds for costs in $[0,1]$. It need not be smaller for the actual oscillation in 3(d). At $\rho=I/2$, $f=(1+y_Z)/8$ gives their constant $1$ and the node's $1/2$, for different bounded operators. Also specify *normalised* optimal witnesses there. Rank one in 3(d) is the trivial equality $0=0$.
- Uhlmann's complete leaf can be glossed as the convex hull of contact rays, with the roof affine there and all optimal decompositions of its points staying there. Holevo–Shirokov, Prop. 3, Eq. (13), already give ambient nonattainment for entanglement of formation at a rank-two state. Their Lemma 8 treats a bound on a support witness. Both are in the local copy. The node's one-qubit example is shorter.

## The two standards

**Elementary.** The opening explains why the affine function averages exactly. Weight reduction, a zero integral, and contact slopes are now worked out. The nearest-point inequality follows from the segment calculation alone. At first use, give the mixture rules for a convex set, an affine map and a convex function. The proofs use and display these rules, but an introductory reader meets the words earlier. “Complete leaf” occurs only in the literature remark. In Statement 4, call the stated regularity two-sided directional differentiability along the displayed curves. This is precisely what the proof needs.

**From the Book.** Keep the shared lemma, the normalised $H$ formulation, and the split into graph, witnesses, counting and boundary. The node grew from 324 to 563 source lines, partly from absorbing the general lemma and uniqueness from the boson node. The same gauge change is derived in 2(d) and twice in 3. Cite 2(d) once and apply the gap identity to $H=W+e(W)I$. In step 2⟨1⟩4, evaluating at $(\sigma,m(\sigma))$ already proves $s>0$. The separate upward-ray argument there is redundant. Keep the requested full-rank perturbation in the next step. Compactness and continuity supply closedness and attainment, so qualify “the only input beyond convexity”. Move the requested change log before “Is this the natural form?” so that the mathematical remark closes the node.

## Checked

- Compared the accepted text at `e522e87` with the revision (blob `1e02d6ad`). H1 retains finite rank, positive least eigenvalue on the support, and H2 retains continuity. The Borel condition moved into the definition of a law. Statement 1 preserves the entire vertical interval and both support and convex-extension conclusions. Real linear weight reduction uses the trace-one coordinate, giving $r^2+1$ for arbitrary graph points. Separating a purported integral from this compact hull gives the strict contradiction $\|u\|^2\le0$. Spectral decompositions make the slices nonempty. The finite minimiser suffices for the largest-convex-extension assertion.
- Statement 2 is a genuine generalisation to continuous convex energies, including non-affine ones. Surjectivity makes every fibre nonempty. A converging subsequence of configurations proves epigraph closedness. The nearest-point bound gives $s\varepsilon\ge\|u\|^2>0$. Normalising the normals and passing to a limit produces a plane at the required height. If $s=0$, unit length implies $B\ne0$, even before dividing by $\|B\|_{\rm op}$. Tracelessness and $\sigma\ge\lambda I$ make $\sigma-\lambda B/\|B\|_{\rm op}$ a state; substituting it gives a strictly negative horizontal pairing. This uses no commutation assumption. All contacts and the two forms of the supremum follow, with a maximum at full rank.
- Statement 3 specialises this result to the graph hull. Some/every, flatness on the contact hull and all scalar translates agree with the accepted proof. For $D=MI-H$, $\lambda_{\min}\operatorname{Tr}D\le M-R_f(\rho)$. In the Fourier ensemble all $r$ rays have $Q$ population $\lambda_{\min}$ and their uniform mean is $\rho$. For $r\ge2$ the range of $f$ is $[0,1]$, giving exactly $1/\lambda_{\min}$. In Statement 4 both directional derivatives at each contact vanish; the directions $u,iu$ give the real and imaginary parts of $\langle u|H-H'|z\rangle$. Contacts of one optimal ensemble span $V$. Both counterexamples and the constant-cost case check directly.
- Statement 5 preserves the accepted extreme-law classification and puts both sharp counts together. A dependence splits positive masses without changing the trace or the mean. More than $r^2$ support points give disjoint positive-mass events; the finite independent case fixes the weights. The $r+2\binom r2=r^2$ projectors have separate real and imaginary off-diagonal coordinates. In the qubit example the mean is $(1/4,1/4,0)$ and every weight is $1/4$. The equator splitting uses Fourier modes 0 and 1 against mode 2. In Statement 6, $-\sqrt{\operatorname{Tr}QP}$ is indeed minus trace distance to the chosen pole and is 1-Lipschitz. Uhlmann Prop. 3.5, (31)–(34), Prop. 3.6, (35), Carrijo et al. p. 3 and App. B Lemma 1, and Pinelis Cor. 11 were checked in their local copies.
- `bin/light -- .venv/bin/python -B test/rf-duality/check_rf-duality.py` reproduced all five lines of the tracked output. There were 4,034 rays and eight LP/witness pairs (maximum gap `6.62e-13`), zero contact-height error, off-grid excess `0.000244140625`, four atoms of mass `0.250000`, pole rank 2, equator split residual `6.23e-17` and three nine-atom qutrit optima (maximum gap `1.17e-15`). The excess is exactly the midpoint chord error $(1/32)^2/4=1/4096$. The seeded qutrit check uses 32 sites and 256 extra rays; subtracting the spectral midpoint gives the advertised Lipschitz bound in trace distance.
- Independent script `scratch/review-rf-duality-standards-check/check.py` under the same `bin/light` command checked the printed and corrected shifts with fractions, the Fourier ensembles in ranks 1–5, 100 full-rank perturbations, and 80 tests for a non-affine convex energy on the Bloch ball times an interval. The latter has energy $|v|^2+(t-a\cdot v)^2$, mean $v$, and an independently known supporting plane. All checks passed with the infeasibility above reproduced.

### Citation migration

The complete line-numbered search at review time is in `scratch/review-rf-duality-standards-check/citations.txt`. Every mathematical result used by these nodes still exists. Some citations now direct the reader to a different proof. The following entries use the line numbers in that snapshot because other authors are editing the callers.

| Caller | Replacement |
|---|---|
| `rf-continuity.tex` 2–3, 76–77, 111–112 | Statement 1(a,c,d); for weight reduction use its steps ⟨1⟩1–2 and for equality on rays use ⟨1⟩6. The literal first proof is now the nearest-point lemma. |
| `rf-ratio.tex` 158, `rf-flat.tex` 225, `bo-twobody.tex` 3, 152 | Statement 3(a,b) for contacts and 3(c) for an attaining $W_*$. |
| `rf-width.tex` 2, 194; `al-grid.tex` 3–4, 83 | Width header: Statements 1 and 5(b), with 5(b) for the $r^2$ count at 194. Grid header: 1(b,c), with 3(d) for the sharp witness bound at 83. Other graph/support uses remain in 1. |
| `an-equation.tex` 2–5, 144–145, 209 | Header: Statements 1, 3 and 5(b); 144 uses 5(b), 209 uses 3(c). Its other Statement 1 citations still apply. |
| `al-entropic.tex` 2–3, 296, 334, 422 | Header: 3(a,c) and 5(b); 296 uses 3(c), 334 and 422 use 3(a). Finite attainment alone at 237 is still 1(c). |
| `al-flow.tex` 4–5, 71, 228–229 | Statement 3(c,d) for dual value and bound, 3 proof ⟨1⟩5 for the trace estimate, and 3 proof ⟨1⟩2 with $H=W+e(W)I$ for the gap identity. Its uniqueness citations belong to 4. |
| `nv-novelty.md`, former first proof ⟨1⟩6 | Statement 6, proof ⟨1⟩2 (lines 189 and 207 at the time checked). |

The revised `an-curvature` header already identifies 1(c,d) for its finite-attainment and convexity uses. Dictionary entries “Witness” and “Extreme and flat laws” still point, respectively, to `bo-lift` and old Statement 2. Their destinations are now `rf-duality` Statements 4 and 5(a).

## Orchestrator's action on the check (wave 2, 11:50Z)

Astra's FIX NEEDED named each defect with its correction; the orchestrator applied exactly those
corrections and verified them (`test/bo-lift/check_boundary.py` under `bin/light`, covering both nodes; both node checks
rerun; the node compiles alone without warnings). The node stays **accepted** in its revised form.
Applied: Statement 6 family `H_h = W_h + e(W_h)I` (feasible, value −1/(4|h|) ↑ 0; contact at h = −1,
q = 1/4 shown); "every approaching sequence is unbounded" restored with its proof; "supporting plane
of the epigraph"; the Carrijo comparison qualified (normalised witnesses; which constant is smaller);
change log moved before the closing remark. Not applied (left for a later Book pass): removing the
repeated gauge-change derivations, the redundant upward-ray step in 2⟨1⟩4, the mixture-rule sentence
at first use, "two-sided directional differentiability" in Statement 4.
