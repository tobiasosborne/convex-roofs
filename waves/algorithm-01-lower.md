# Algorithm 1, the lower bounds: a raced portfolio, aimed at d = 20

Advisor's brief (Claude Fable 5.2), 2026-12-10. The user:

> definitely prioritise the lower bounds: I want to hit my north star for the EofF alg: d = 20
> with good certificate intervals. Use a suite/ensemble of bounds, pareto them, race them
> MIP-solver style, be creative!

**North star of the algorithm work.** For a state `ρ` of two 20-level systems, return `[L, U]`
with `E_F(ρ)` inside, `L` proved, `U` the cost of an explicit ensemble, and `U − L` small.
"Good" is fixed here so that it can be measured: gold, `U − L ≤ 0.05` bit or 2 % of `U`; silver,
`≤ 0.2` bit or 10 %. Where things stand (`nodes/al-fast.md`, the coder's ladder): `U` is within
`10⁻²` to `10⁻³` bit of the exact value at `d = 20` full rank on the states with known answers;
`L` is close only for states with known structure. So the upper side is nearly there and the
lower side is the whole problem.

Three delegates work on this at once, each with its own files:

| Who | Does | Writes |
|---|---|---|
| Prover (GPT-6.2 Astra) | proves bounds, invents new families, small reference checks | `nodes/al-lower.md`, `src/al-lower/`, `test/al-lower/`, `runs/al-lower/` |
| Lab (Claude Opus 5.5) | implements the catalogue, the racing harness, the benchmark suite, the Pareto report | `nodes/al-race.md`, `src/al-race/`, `test/al-race/`, `runs/al-race/` |
| A different take (Muse) | independent ideas for bounds, with proofs or sketches | `explore/lower-bounds/muse.md` |

The lab does not wait for the prover: it starts with the bounds below that are already in the
literature (read the source locally, cite the theorem), and adds the prover's and Muse's as they
appear (`nodes/al-lower.md`, `explore/lower-bounds/muse.md`: look again before you finish).

## The design: a solver in the manner of a mixed-integer solver

- **Presolve.** Compress each party to its local support. Detect exact or near block structure
  (locally orthogonal sectors: there the formation is the weighted sum of the blocks). Detect
  symmetry (local unitaries commuting with `ρ`). Find good local bases.
- **Primal heuristics** give `U` (the coder's isometry descent; `src/al-fast/`).
- **A portfolio of dual bounds** gives `L`: every member is a proved inequality; members differ in
  cost and in the states they are good for.
- **Race.** Run the cheap bounds first; give the remaining time to the bounds that are improving
  fastest on this instance; share what is learned (an ensemble found by the primal side seeds
  witnesses; a good local basis found by one bound is reused by the others); stop when
  `U − L` is below the tolerance or the time is up; always report the interval, which bound
  produced `L`, and the time each took.
- **Branch.** Where a bound can be refined by splitting (local projections into sectors; a cover
  of the rays at very small rank), refine the piece with the largest contribution to the gap.
- **Pareto.** For each class of states, which bounds are on the frontier of (time, tightness), at
  `d = 3, 5, 10, 20`.

The principle that makes heuristics safe: **a search whose every outcome is a proof.** If a bound
holds for every choice of some parameter (a local unitary, a local filter, a target state, a
field `W` with exactly solvable pricing), then any search over that parameter, however crude,
returns a valid bound.

## The catalogue to start from (each: prove or cite, implement, validate, time)

Cheap, closed form (one or two eigendecompositions of a `d² × d²` matrix):

1. `E_F ≥ max(S(ρ_A) − S(ρ), S(ρ_B) − S(ρ), 0)` (in the solver already).
2. **The bound of Chen, Albeverio and Fei** (Phys. Rev. Lett. 95, 210501 (2005)): with
   `Λ = max(‖ρ^Γ‖₁, ‖R(ρ)‖₁)` (trace norms of the partial transpose and of the realigned matrix),
   `E_F(ρ) ≥ co[φ](Λ)` with `φ` the function that gives the isotropic states' formation. It is
   invariant under local unitaries, so it needs no alignment, and it should be exact on every
   locally rotated isotropic state (the advisor's rotated state at `d = 10`: the solver's proved
   `L` fell to 0.194 where this bound should give 2.001). It dominates every twirl-after-alignment
   bound, because `d` times the overlap with any maximally entangled state is at most `‖ρ^Γ‖₁`.
   Check all of this against the source.
3. **Subspace bounds.** Every pure state of the support `V` has largest Schmidt coefficient at
   most `h(V) = max over product vectors of ⟨ab|Π_V|ab⟩`, and `h(V) ≤ λ_max(Π_V^Γ)` and similar
   relaxations; so `E_F(ρ) ≥` the least entropy of a probability vector with largest entry
   `≤ h`. Likewise with sums of the `k` largest Schmidt coefficients. Good for low rank at large `d`.

Medium (optimisation, each step a proof):

4. **The mechanism behind item 2, generalised.** If `f(ψ) ≥ φ(c(ψ))` on pure states with `φ`
   convex and increasing, and `c̃` is a convex function of mixed states with `c̃ ≤ c` on pure
   states, then `R_f(ρ) ≥ φ(c̃(ρ))`. Candidates for `c̃`: `sup` of `tr(Xρ)` over families of
   operators `X` with a known pure-state bound (norms after positive maps other than the
   transpose; overlaps with non-maximally entangled targets `ξ`, where
   `abs⟨ξ|ψ⟩² ≤ (Σ_i √(μ_i ν_i))²` in terms of the two Schmidt vectors). Optimise the family.
5. **Fields with exactly solvable pricing.** `W = λ|ξ⟩⟨ξ|`, or `W` supported on a maximally
   correlated subspace `span{|a_i b_i⟩}` in arbitrary local bases: there the minimum of
   `S − ⟨ψ|W|ψ⟩` reduces to a problem in the `d` Schmidt coefficients alone. Then
   `L = tr(Wρ) + e(W)` is proved for every such `W`, and one optimises over `ξ`, the bases, the
   coefficients (start from the atoms of the ensemble the primal side found).
6. **Two-boson pricing.** With the minorants `S ≥ −log₂ tr ρ_A² ≥ a − b·tr ρ_A²` (every tangent of
   the convex function `−log₂`), `e(W)` is bounded below by the lowest eigenvalue of an operator on
   the symmetric square of the support (dimension `r(r+1)/2`, about 80 000 at `r = 400`:
   matrix-free Lanczos). Maximise over `W` and over the tangent point. Say how the rigour of a
   Lanczos eigenvalue is secured (a residual bound gives an interval; a shift and a Cholesky
   factorisation gives a proof at small size).
7. **Local operations.** `E_F` does not increase on average under local operations and classical
   communication. So for any local measurement with outcomes `k`: `E_F(ρ) ≥ Σ_k p_k L(ρ_k)` with
   `L` any bound of the portfolio. Members: projections onto two-dimensional sectors on each side,
   each block by Wootters' formula; local filters followed by item 2; splitting into sectors and
   recursing (this is the branching).
8. **Continuity.** `E_F(ρ) ≥ E_F(σ) − (continuity bound)` for a nearby `σ` with known value (Winter's
   bound is the sharp one; `rf-continuity` has ours).

Expensive, small sizes only: the chart cover (rank two and three); symmetric extensions.

## What this becomes: a package

The user, 2026-12-10: "Ultimately I want a package people can download, which is super user
friendly, parallelisable (GPU and CPU alike), which can calculate roofs screamingly fast."

Nobody builds the package in this round, but everything written now must be able to move into it
without being rewritten. So:

- **One call.** The shape of the interface is `roof(ρ, dims, f = entropy)` returning the interval
  `[L, U]`, the ensemble that gives `U`, the name of the bound that gives `L` with what is needed
  to check it again, and the time. A user who knows nothing of the method gets a correct interval;
  options (tolerance, time limit, threads, device) are optional.
- **Every bound is a pure function** `(ρ, dims, options) → (value, proof record)`, with no global
  state, so that the race can run bounds in parallel on processor cores and so that many states
  can be handled in a batch.
- **Kernels are batched dense linear algebra**: eigenvalues of many small Hermitian matrices
  (one `d × d` reduced state per atom), products of `m × r` matrices, trace norms, a matrix-free
  Lanczos. These are exactly the operations a graphics processor does well. Write them through a
  thin layer over the array library (NumPy now), so that a graphics-processor array library can be
  put underneath later; do not scatter Python loops over atoms through the code.
- **Roofs, not only the formation.** The cost function `f` is a parameter wherever the argument
  allows it (the isometry descent and the pricing need only `f` and its gradient; say for each
  bound which costs `f` it holds for).
- **Record where a proved number rests on floating point** (an eigenvalue from an iterative
  method, a trace norm): a package that promises intervals must say how each is rounded outward.

## The benchmark suite (fixed, so that results can be compared)

At `d = 3, 5, 10, 20`, each with the coder's `U` (run `src/al-fast/target/release/al-fast`, one
run at a time, at most 8 threads and 12 GB via
`systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- …`):

- isotropic and Werner states **rotated by random local unitaries** (exact answers known);
- the same with a small random perturbation of the state (trace distance `10⁻³`, `10⁻²`, `10⁻¹`);
- random states of rank 2, 4, 8, 16, 32, 64 and full rank (Ginibre);
- planted block states with the blocks hidden by local unitaries; states made by applying a
  random local filter to a state with known answer;
- a bound-entangled state with positive partial transpose (item 2 gives nothing there);
- mixtures of a random pure state with white noise, across the entangled range;
- thermal states of a random two-body Hamiltonian at a few temperatures.

For every bound and instance: the value, the time, whether it was validated (never above the exact
value or above `U`). The report: the Pareto frontier per class and size; the raced portfolio's
`[L, U]` and gap per instance; how many instances reach gold and silver at `d = 20`; which classes
remain open and what kind of bound they would need.
