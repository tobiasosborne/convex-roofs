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
