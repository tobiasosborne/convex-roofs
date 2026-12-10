# Algorithm 1: a simplex method for convex roofs, proved, then built for speed

Advisor's brief (Claude Fable 5.2), 2026-12-10, on the user's instruction. Two jobs in sequence:
a prover (GPT-6.2 Astra, effort `xhigh`), then a coder (Gemini 4 Neon). This file is the prover's
task. The coder's task is written when the prover has delivered. Wave 5 stays paused; this job
is separate from it and touches none of its drafts.

## What the user asked for

An algorithm that computes a convex roof `R_f(ρ)` (the entanglement of formation first) and that
is, in the user's words, like the simplex method: no polynomial-time algorithm can exist for
mixed-state entanglement, so the interest is in "algorithms which are guaranteed to converge,
with a certificate of optimality, but whose performance is often good in practice yet whose
complexity is potentially exponential". The user's idea: "use the density-functional type
formulation via hartree equation as a (nonlinear) primal, and work out a dual then look at
primal-dual algorithms. Maybe IPM?"

**The binding specification.**

- (a) The algorithm is provably correct and provably convergent.
- (b) It returns a certificate, most likely a duality gap: an interval `[L, U]` that provably
  contains `R_f(ρ)`, with `U − L` below a requested tolerance.
- (c) Bad worst-case behaviour is allowed. Exponential cost in the rank `r` is allowed.
- (d) It should be fast on typical instances.
- (e) Bonus: a proof of good typical behaviour, for instance by smoothed analysis (a bound on the
  expected work when the instance is perturbed by small random noise), or by a genericity
  theorem with explicit consequences for the iteration count.

**You are also asked to propose a better algorithm if you can think of one.** The sketch below is
the advisor's, written in conversation and reviewed by nobody. If a different method meets (a)–(e)
better, say so, prove what you can about it, and say plainly why it is better. If the sketch is
wrong somewhere, say where, with the counterexample, and give the strongest true statement.

## Read first

1. `CLAUDE.md` (binding rules), `NORTHSTAR.md`, `nodes/WORKER.md`.
2. `waves/wave-05-tasks/_common.md`: its rules bind you too, with two changes: the brief you read
   first is this file, not `waves/wave-05.md`; and there is no orchestrator, the advisor commits.
3. `dictionary.tex`: the entries Witness, contact set, laws, and the sections "The rebit" and
   "The qubit". Use its letters: witness `W`, symbol `y_W`, adjusted cost `g_W = f − y_W`,
   `e(W) = min g_W`, contact set `C(W)`.
4. Accepted nodes you build on: `nodes/rf-duality.tex` (the dual, the `r²` atoms, extreme laws
   have linearly independent projectors), `nodes/rf-continuity.tex`, `nodes/bo-lift.tex` and
   `nodes/bo-hbar.tex` (bo-hbar is a draft under review: check what you use), `nodes/rf-flat.tex`,
   `nodes/rb-toeplitz.md`, `nodes/rb-closed.md`, `nodes/rb-cooling.md`, `nodes/rb-beyond.md`,
   `nodes/qb-formation.md`, `nodes/qb-moments.md`, `nodes/an-equation.tex`.
5. Drafts, not accepted, to be used only after your own check: `nodes/al-grid.tex` (a grid bound
   with an explicit error), `nodes/al-entropic.tex` and `nodes/al-flow.tex` (cooling in general).
6. `print/FORMAT.md` (the house Markdown your node is written in; model: `nodes/qb-formation.md`).

## The advisor's sketch (unreviewed; every line is a claim to prove, sharpen or refute)

Setting: `ρ` has rank `r` and support `V`; pure states are the rays of `V`, a manifold of real
dimension `2(r−1)`; `f` is a continuous cost on them, differentiable where the statement needs it.
Flagship costs: a polynomial cost `f(ψ) = ⟨ψ^{⊗k}|F|ψ^{⊗k}⟩`, and the entropy of entanglement
`f(ψ) = S(tr_B |ψ⟩⟨ψ|)`.

1. **The finite problem and its dual.** Minimise `Σ p_i f(ψ_i)` over `m` atoms with
   `Σ p_i |ψ_i⟩⟨ψ_i| = ρ`. The multiplier of the constraint is a witness `W`. The Lagrangian dual
   of this non-convex problem is the concave problem `max_W [tr(Wρ) + e(W)]`, and there is no gap
   once `m ≥ r²` (this should be `rf-duality` restated).
2. **Stationarity: a Hartree equation with one shared multiplier.** At an optimal pair, every atom
   has `g_W(ψ_i) = e(W)` and `∇g_W(ψ_i) = 0`, with non-negative second derivative. For a
   polynomial cost the gradient condition reads `H(ψ_i)ψ_i = (W + e)ψ_i` on `V`, where `H(ψ)` is
   `F` contracted with `k − 1` copies of `ψ`. For the entropy it should read
   `(K_A(ψ_i) ⊗ 1 − W − e)|ψ_i⟩ = 0` on `V`, with `K_A(ψ) = −log tr_B|ψ⟩⟨ψ|` the atom's own
   entanglement Hamiltonian. State exactly what happens at an atom whose reduced state is not of
   full rank, where the entropy is not differentiable.
3. **The system is square.** Unknowns: `W` (`r²` real numbers), `m` positions (`2(r−1)` each), `m`
   weights. Equations: value and gradient at each atom (`2r − 1` each) and the average (`r²`).
   Give the exact condition under which the Jacobian is invertible at a solution, and the local
   convergence of Newton's method under it.
4. **A certified gap at every step.** For every `W` and every ensemble of `ρ`:
   `tr(Wρ) + e(W) ≤ R_f(ρ) ≤ Σ p_i f(ψ_i)`. When `W` is the multiplier of the ensemble the gap is
   `−e(W)` after normalisation, the most negative "reduced cost".
5. **The simplex dictionary.** Column = pure state. Basic feasible solution = an ensemble with
   linearly independent projectors. Simplex multipliers = `W`. Reduced cost of a column =
   `g_W(ψ)`. Pricing = the global minimum of `g_W`, a Hartree ground-state problem. Pivot = add
   the minimiser, solve the weights again (a finite linear programme), drop atoms of weight zero.
   Extra step because the columns form a manifold: slide the atoms by Newton on the square system
   of item 3. Note that at the optimum fewer than `r²` atoms usually carry weight, so the value
   conditions alone do not fix `W`; the gradient conditions must. Make the notion of "basis"
   precise for this degenerate, typical case (on the circle it is the double zeros of
   `f − y = abs(q)²` in `rb-toeplitz`).
6. **Convergence.** With a pricing oracle that returns a point within `δ` of the global minimum of
   `g_W`, the gap falls below any `ε > δ` in finitely many steps, and every limit of the ensembles
   is optimal. Give a rate. Say what stabilisation the dual iterates need (a bound on `W` in terms
   of the oscillation of `f` and `λ_min(ρ)` is the natural one) and whether the plain exchange
   method can cycle or stall.
7. **A certified pricing oracle.** Three candidates, each to be made a theorem with an explicit
   error: (i) for a polynomial cost, the lowest eigenvalue of the `N`-boson operator of `g_W` on
   the symmetric subspace is a lower bound on `e(W)` and the Hartree minimum an upper bound, with
   a gap of order `1/N` and an explicit constant (`bo-lift`, `bo-hbar`); (ii) for a cost with a
   known modulus of continuity, a covering of the rays (`al-grid`); (iii) near a contact with
   positive-definite second derivative, a curvature bound that certifies a whole neighbourhood, so
   that covering is needed only away from the atoms. The entropy is not Lipschitz: say what
   modulus you use.
8. **The interior-point reading.** Replace `e(W)` by the soft minimum
   `e_τ(W) = −τ log ∫ exp(−g_W/τ) dν` (`ν` the uniform measure on rays). Then
   `tr(Wρ) + e_τ(W)` is smooth and strictly concave in `W`, its gradient is `ρ` minus the average
   of the Gibbs ensemble, its second derivative is minus the covariance over `τ`. The path
   `τ → 0` plays the part of a central path; the limit selects one optimal ensemble (on the
   circle, `rb-cooling`). Prove what is true of this, including a bound on the gap along the
   path, and say whether a path-following method with a proved step rule exists or why not. The
   advisor's guess at the best practical method: cool to moderate `τ` to find the right atoms
   without local traps, then switch to items 5–7 to finish with a certificate.
9. **Typical behaviour (bonus).** For generic `(f, ρ)`, or after a small random perturbation: the
   optimal ensemble is unique, its atoms are finitely many, the second derivative at each is
   positive definite, and strict complementarity holds. Then the exchange method identifies the
   atoms after finitely many pivots and Newton finishes quadratically. Prove as much of this as is
   true, with any bound on the expected number of pivots you can get; label the rest conjecture.

## Addendum, 2026-12-10: which barrier? (the user: "i am not sure the cooling alg is the best barrier function, we should contemplate other ones, self concordance")

Item 8 is widened. Treat the choice of barrier as a question to settle, with self-concordance as the
test: a barrier `B` with `abs(D³B[h,h,h]) ≤ 2 (D²B[h,h])^{3/2}` and parameter `ϑ` gives a path-following
method with a proved step rule and about `√ϑ log(1/ε)` Newton steps. The advisor's unreviewed notes,
each a claim to prove or refute:

1. **Existence.** The feasible witnesses form a convex set in `r²` real dimensions, so a
   self-concordant barrier with `ϑ = O(r²)` exists (the universal barrier; the entropic barrier of
   Bubeck and Eldan). Evaluating either needs volumes of, or samples from, the convex hull of the
   graph of `f`, which is the roof itself. Say whether this is circular in a useful or a useless way.
2. **Cooling is a barrier method, but not a self-concordant one.** In the primal, cooling minimises
   `c + τ I(ρ, c)` over the hull of the graph of `f`, where `I` is the least relative entropy to the
   uniform measure among ensembles with average `ρ` and cost `c` (the large-deviation rate function).
   `I` blows up at the boundary of the hull. Its conjugate is the log-partition function, whose
   self-concordance is a bound on the skewness of every Gibbs ensemble. That bound fails at low
   temperature when the ensemble sits in two wells of unequal weight. Prove or refute; if true it
   explains the gap `τ log(1/τ)` in place of `ϑτ`.
3. **The log barrier and the other entropy.** `−∫ log(g_W − e) dν` is dual to regularising with
   `−∫ log(dμ/dν) dν` (Burg's entropy) in place of the relative entropy; the ensemble on its path
   has density `τ/(g_W − e)` in place of `exp(−g_W/τ)`. On the circle, for a trigonometric
   polynomial cost, this density is `τ/abs(q_τ)²` with `q_τ` the Fejér–Riesz factor (Burg's
   maximum-entropy spectrum), and the atoms are where the zeros of `q_τ` reach the circle as
   `τ → 0`. But the integral is finite at the boundary (a quadratic zero has an integrable
   logarithm), so by itself it is not a barrier.
4. **Log-determinants of boson operators are self-concordant by construction.** Two candidates, both
   `−log det` of a matrix affine in `(W, e)`, parameter `ϑ = dim Sym^N(C^r)`:
   (i) the `N`-boson operator whose expectation in `ψ^{⊗N}` is `g_W − e` (polynomial costs; its
   domain lies inside the feasible set, so its path gives certified lower bounds; this is the
   barrier of the `bo-lift` programme);
   (ii) the Toeplitz operator `T_N(g) = ∫ g(ψ) (|ψ⟩⟨ψ|)^{⊗N} dν` of `g = g_W − e` (any continuous
   cost, the entropy included, by quadrature; its domain contains the feasible set). The two differ
   by order `1/N` (`bo-toeplitz`). By a Szegő-type limit `(1/dim) log det T_N(g) → ∫ log g dν`, so
   item 3 is the limit of (ii) and finite `N` is what makes it a barrier. On the circle `T_N(g)` is
   the Toeplitz matrix of `g`.
   State and prove what is true, with the parameter, the gap along the path as a function of `τ`
   and `N`, and how `N` should grow as `τ` falls.
5. **Verdict wanted.** Which barrier, if any, gives a path-following method with a proved iteration
   bound and a certified gap, and how it should be combined with the exchange method of items 5–7.

## Addendum 2, 2026-12-10: the scale that decides (the user: "we will know if we have a good algorithm if we can solve entanglent of formation for largish systems, e.g., qudits with d=20-100")

The target is the entanglement of formation of two qudits of local dimension `d = 20` to `100`. The
design is judged at that scale. Settle the following, with proofs where a statement is made:

1. **A cost model.** For each step of the algorithm, its cost in `d`, the rank `r`, the number of
   atoms `m` and the tolerance. Say which steps depend on `d` only through one singular value
   decomposition of a `d × d` matrix per atom, and which depend on `r`. Nothing in the method meant
   for this scale may need an object of size `r⁴`, or a symmetric power of `C^r`, when `r` is in the
   hundreds.
2. **The primal at scale.** Ensembles of `m` atoms are the `m × r` matrices `U` with `U†U = 1`
   (atom `i` is `Σ_k U_ik √λ_k v_k`), so the average constraint holds automatically. The multiplier
   of `U†U = 1` at a stationary point is a Hermitian `r × r` matrix. Prove that it is the witness
   `W` in the frame of `√ρ`, so that a first-order method on `U` hands back the witness for free,
   and relate this to the square system of item 3 of the sketch.
3. **Pricing at scale.** By the Gibbs variational principle,
   `e(W) = min_σ λ_min(Π(−log σ ⊗ 1)Π − W)` over states `σ` of one party (`Π` the projector on the
   support). Alternating the two minimisations is the Hartree iteration and decreases monotonically.
   Prove, including the full dual `R(ρ) = max_W min_σ [tr(Wρ) + λ_min(…)]`.
4. **The certificate at scale: be exact about what is rigorous.** A covering of the rays has `2(r−1)`
   dimensions and is out of reach when `r` is in the hundreds. Say which lower bounds on `e(W)` are
   computable at that size, and for which classes of states they close the gap (low rank at any
   `d`; symmetric states; states near a family with known answer; generic states?). The output must
   distinguish a **proved** interval from an interval that is proved only on the upper side, with
   the lower side resting on a search that found no better column. State the largest `(d, r)` at
   which you expect a proved gap, and why.
5. **A ladder of tests with exact answers at large `d`**, for the coder: isotropic states and Werner
   states at `d` up to 100 (closed formulas; read the sources locally), low-rank states at large
   `d`, and instances planted with an ensemble that is optimal by construction (give the
   construction and its proof). Formula values go into `runs/al-simplex/` like the rest.

## What you deliver

1. **`nodes/al-simplex.md`**: the node. It opens with the algorithm in plain words and as
   numbered pseudocode precise enough that a programmer who has not read the proofs can implement
   it; then the statements, each with a structured proof (CLAUDE.md rule 5) or the label open,
   sketch or false; then "On the circle" and "On the sphere" (what the algorithm does there, tied
   to `rb-toeplitz` and `qb-formation`); then "Prior work", read locally (fetch what is missing
   into `refs/` and list it in `refs/NEW-algorithm.md`: exchange methods for semi-infinite
   programmes, column generation, Frank–Wolfe and Gilbert methods for separability, sliding
   Frank–Wolfe for measures, the variational formula of Audenaert, Verstraete and De Moor, and
   whatever you find closer); then "Is this the natural form?".
2. **If you propose a better algorithm**, the same node carries it as a second part, with the same
   standard, and a first paragraph saying which of the two the coder should build and why.
3. **A reference implementation**, small, slow and obviously correct: `src/al-simplex/` with tests
   in `test/al-simplex/` (Python, the repo's `.venv`; under two minutes on two threads). It
   returns `[L, U]`, the ensemble and the witness.
4. **A test bed with exact answers**, as plain data in `runs/al-simplex/` (JSON, with the script
   and command that wrote it), for the coder to be measured against:
   - rebit closed forms (`rb-closed`, `rb-toeplitz`);
   - quadratic costs on the Bloch ball (`rb-beyond`, Statement 1);
   - two-qubit entanglement of formation at ranks 2, 3 and 4 against Wootters' formula
     (`qb-formation`, `rf-flat`);
   - a set of harder instances without closed form (two qutrits, `2×4`, ranks up to the largest
     your reference implementation certifies), each with the certified interval it found, the
     tolerance and the time taken.
5. **Your closing reply** (5–15 lines): which algorithm, which statements are proved, which are
   open, anything in the sketch that was false, the files written.

Write only: `nodes/al-simplex.md`, `src/al-simplex/`, `test/al-simplex/`, `runs/al-simplex/`,
`scratch/al-simplex/`, new folders under `refs/`, `refs/NEW-algorithm.md`. No commits. Nothing is
"proved" because you wrote it: another provider reviews the node afterwards.
