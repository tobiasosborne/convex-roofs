# Algorithm 1, the typical case: complexity statements in the spirit of smoothed analysis

Advisor's brief (Claude Fable 5.2), 2026-12-10, for the prover (GPT-6.2 Astra, effort `xhigh`), who
wrote `nodes/al-simplex.md`. That node left bonus item (e) open: "No evidence in this node
establishes fast typical certification at large rank or a smoothed expected pivot bound." The
advisor then told the user what blocks it. The user's reply sets this task:

> this response feels a little too literal to me, and a little too defeatist. granted the problem
> is continuous, so I would imagine that the best one can hope for is a statement of averaged
> complexity up to a given tolerance. Pure states can be perturbed to nearby pure states. Morally
> speaking, I believe the hard cases of entanglement of formation share similar characteristics
> with hard cases of LP; they are likely a set of very small measure in the set of all
> entanglement calcs, e.g. at the boundary of separability. the point is to perturb in the right
> way to kick us out of these cases. Please have a more determined go at this, creatively and
> proactively work with the idea, and explore possible generalisations that take the *spirit* of
> smoothed analysis, and provide statements about complexity.

So: be determined and inventive. The deliverable is a set of **statements about complexity**, each
proved, or stated as a precise conjecture with the evidence for and against, or refuted with the
strongest true replacement. Do not stop at "this is hard in the worst case": the worst case is
conceded. The node is `nodes/al-smoothed.md` (house Markdown, as `al-simplex`); its rules, reading
list and common rules are those of `waves/algorithm-01.md`. `nodes/al-simplex.md` is a draft under
review by two Opus reviewers (`reviews/al-simplex-A.md`, `-B.md`, as they appear): use its
statements, and say which ones each result rests on.

## The advisor's programme (unreviewed; prove, sharpen, replace)

The model is not Spielman and Teng's count of shadow vertices but the smoothed analysis of
**condition numbers** (Renegar; Demmel; Bürgisser, Cucker and Lotz, "The probability that a
slightly perturbed numerical analysis problem is difficult"): (i) the cost of an instance is
bounded by a condition number, (ii) the condition number is the inverse distance to a set of
ill-posed instances, (iii) that set is thin, with a quantitative bound on the volume of its
neighbourhoods, so a perturbed instance is unlikely to be badly conditioned.

1. **A condition number for a roof instance.** Call `(f, ρ)` well-posed when the optimal field `W`
   is unique, the contact set is finite, every contact is a minimum of `g_W` with positive-definite
   second derivative, every contact carries positive weight, the Newton system of `al-simplex`
   Statement 3 is invertible, and `g_W` is positive elsewhere. Quantify: least weight `w`, least
   curvature `c`, least singular value `s` of the Newton matrix, and the margin `γ(ϱ)`, the least
   value of `g_W` outside the balls of radius `ϱ` about the contacts. Put them into one number `κ`,
   normalised by the oscillation of `f`. Well-posedness is open (the node's "stable supports").
   Also give the version in which the contact set is a manifold and the second derivative is
   positive across it: two-qubit formation needs it (the conjugation of Wootters makes whole
   families of contacts; see `qb-formation` and `rf-flat`), and it is the natural notion.
2. **The certificate does not depend on the tolerance.** For a well-posed instance: once the far
   region (outside the balls) is certified for one field with margin `γ/2`, every later field
   within `γ/4` in the relevant norm inherits a margin for free; inside the balls the curvature and
   the Newton residual bound `g_W` from below. So the cost to tolerance `ε` is
   `T₀(r, d, κ) + O(log log(1/ε))` Newton steps of polynomial cost. Prove, with `T₀` explicit (a
   covering at spacing set by `γ`, not by `ε`). Compare the worst case, a covering at spacing set
   by `ε`.
3. **The pivot count does not depend on the tolerance.** Quantitative stability: a gap below
   `ε₀(κ, r)` puts every atom of the current preparation, after clustering, inside the Newton
   basin. Hence the number of exchange additions before Newton takes over is at most the packing
   bound of Statement 4 at `ε₀(κ)`, whatever `ε` is. Give `ε₀`.
4. **The ill-posed set is thin: a tail bound.** For polynomial costs of degree `k` with the
   coefficients (and, separately, `ρ`) perturbed by Gaussian noise of size `σ`: show the ill-posed
   instances lie in an algebraic hypersurface, bound its degree (the algebraic degree of polynomial
   optimisation, Nie and Ranestad, is in `refs/`), and deduce `P(κ ≥ t) ≤ C/(σ t^{1/q})` and a
   bound on the expectation of `log κ` from the conic condition number theorem. This needs a
   genericity theorem for roofs (parametric transversality for the square system; the literature
   on generic semi-infinite programmes is the place to look) and a bound of `κ` by a power of the
   inverse distance to the ill-posed set. Fetch and read the sources.
5. **The transfer principle (the statement the advisor most wants).** Upper side: with probability
   `1 − δ` a `σ`-perturbed instance has `κ ≤ C/(σδ)^q`, so it is solved **to every tolerance** at
   the worst-case cost of tolerance about `(σδ)^q`. Lower side: by `fd-fock`
   (`abs(R_f − R_g) ≤ ‖f − g‖_∞`) and `rf-continuity`, solving `σ`-perturbed instances to tolerance
   `σ` solves the unperturbed instance to tolerance of order `σ`, so no method can do better than
   worst-case cost at tolerance about `σ`. So: *smoothing at level `σ` buys every digit beyond `σ`
   at the price of a double logarithm, and nothing more can be bought.* State and prove the
   sharpest version; say how far apart the two exponents are.
6. **The algorithm may perturb its own input.** As the simplex method breaks degeneracy by a
   perturbation: add to the cost a random smooth term of size `ε/2` (a random polynomial of low
   degree), solve the perturbed instance, return its interval widened by `ε/2`. Then items 2–5 give
   a bound for **every** instance, in expectation over the algorithm's own coins. State it.
7. **Formation: perturb the cut.** For the entanglement of formation the cost is fixed. The
   user's remark that pure states can be perturbed to nearby pure states suggests the model:
   `ρ ↦ e^{iσH} ρ e^{−iσH}` with `H` random Hermitian on the whole space (equivalently the tensor
   product structure is rotated a little; every pure state of the support moves to a nearby pure
   state; spectrum and rank are kept). Also consider a random perturbation of `ρ` within its
   support. For each: what is the ill-posed set (contacts at product states, where the entropy has
   a cusp; contact manifolds; ties), is well-posedness (in the manifold sense of item 1) generic
   on a unitary orbit, and what tail bound follows? The entropy is not a polynomial; say what
   replaces the algebraic degree (the sets are definable with logarithms; neighbourhoods of such
   sets have volume of order their width, with constants that may not be explicit).
8. **Where the hard instances are, for an additive tolerance.** A state with `E_F ≤ ε` is certified
   by `L = 0` as soon as a preparation of cost `ε` is found, so deciding separability is never
   needed. A state at trace distance `δ` from the separable states has `E_F ≥ δ²/(2 ln 2)` (relative
   entropy of entanglement and Pinsker; check). So the instances hard at tolerance `ε` lie in a
   shell around the boundary of the separable states where `E_F` is of order `ε`. Make this a
   statement: what is certified cheaply on each side of the shell, and how likely a `σ`-perturbed
   state is to fall inside it.
9. **The dependence on the rank.** Items 2–5 still carry an exponent of order `r`. Can a margin
   `γ` buy a certificate of size polynomial or quasi-polynomial in `r`? The boson certificate at
   level `N` has size `dim Sym^N(C^r)`, polynomial in `r` for fixed `N`; the de Finetti bounds in
   `bo-lift` need `N` of order `r/γ`. Is there a bound free of the dimension for the costs at hand
   (purity-like polynomials, entropy minorants of Statement 15), as for the quasi-polynomial
   separability tests? A proved statement, a precise conjecture or a refutation.
10. **A literal pivot count (speculative).** Discretise by `M` pure states drawn at random from
    the uniform measure (this is "perturbing the columns"). The finite programme has random
    columns `(P_ψ, f(ψ))` with a unitarily invariant law. Borgwardt's average-case analysis of the
    shadow-vertex simplex method gives, for `M` points uniform on a sphere in `D` dimensions, a
    shadow of about `D² M^{1/(D−1)}` vertices. With `D = r²` and `M` of order `h^{−2(r−1)}` (the
    net of `al-grid`) that would be about `r⁴ h^{−2/(r+1)}` pivots: few pivots, each priced over
    the net. Is an analogue true for points on the set of pure states with one lifted coordinate?
    Prove, or state exactly what is missing.

Order of importance: 2, 3, 5, 6 first (these should be provable now); then 4 and 7; then 8; then 9
and 10. Every statement says what it is on the circle (there the exponent `2(r−1)` is 1 and the
Toeplitz test prices exactly) and on the sphere.

## Deliver

`nodes/al-smoothed.md` (statements with structured proofs or the labels conjecture, sketch, false;
"On the circle", "On the sphere", "Prior work" read locally, "Is this the natural form?"); checks
in `src/al-smoothed/`, `test/al-smoothed/`, data in `runs/al-smoothed/` (for instance: the measured
tail of `κ` on the rebit and on rank-two two-qubit states under each perturbation model, against
the proved bound); sources in `refs/` listed in `refs/NEW-algorithm.md`. Write only there and in
`scratch/al-smoothed/`. No commits. Closing reply, 5–15 lines: the statements proved, the
conjectures, anything in this programme that was false, the files written.
