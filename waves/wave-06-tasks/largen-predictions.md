# Task: large-N predictions for the many-copy problem (Opus, exploration)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`, `dag.md`
(section "Many copies as a lattice" and rows `sh-rates-2`, `bo-limits`, `bo-formation`,
`bo-lastparticle`), the accepted nodes `nodes/mc-ladder.md`, `nodes/mc-meanfield.md`,
`nodes/mc-bosons.md`, `nodes/mc-infinite.md`, `nodes/mc-renyi.md`, `nodes/mc-fluct.md`,
`nodes/sh-rates.tex`, `nodes/bo-limits.tex`, and the data in `runs/mc-*/`.

## Why this task exists

The user, 2026-12-11, on what the many-copy wave has and has not delivered:

> a result that I would claim as new would be an application of rigourous large-N theory that
> delivers a nontrivial statement about E_C

> in particular, high-energy community understands a lot of large-N stuff maybe that can be used
> to predict results we can then prove rigourously

By that bar the wave has nothing yet. Its results are of three kinds: mean field (de Finetti with
a rate) is exact for every cost built from windows of a fixed number of rungs, and blind to
binding; local stability of the product at each fixed number of copies, with a radius that
shrinks with the number of copies; an almost-sure lower bound in infinite volume. None of them
gives a new value, inequality or structure theorem for `E_C`.

**Your job is the first half of the user's sentence: predict.** Write the dictionary between the
many-copy problem and the large-N models that high-energy physics understands, derive from it
concrete, falsifiable predictions about `E_C` (and, as a testing ground, about the Rényi
laboratory of `mc-renyi`), test each against data, and rank them by how provable they look. A
second delegate (GPT-6.2 Astra, the prover) works in parallel on `nodes/mc-largen.md`
(`waves/wave-06-tasks/mc-largen.md`); it will read your file as it grows. Do not edit its files.

Everything you write here is **heuristic unless proved**, and must be marked so: "prediction
(heuristic)", "tested numerically (sizes, seeds, tolerance)", "refuted", "proved (where)". A
prediction that fails its test is a result: record it with the numbers.

## What to deliver

`explore/large-n/predictions.md` (house Markdown, the register of `rebit/summary.md`: picture and
plain statement first), with code in `src/large-n/`, tests in `test/large-n/`, data in
`runs/large-n/`. Sections:

1. **Which large-N is which.** The problem has three large numbers: bosons per site `N` (the
   project's `ħ = 1/N`; mean field exact; this is a large-N limit of *vector* type, with
   coherent states on `CP(V)`, in the sense of Yaffe's "Large N limits as classical mechanics"),
   copies `n`, and local dimension `d`. For each, say which large-N structure of the physics
   literature it is, with the source read locally (fetch into `refs/`): vector models and the
   Hubbard–Stratonovich collective field; matrix models, the planar limit, factorisation of
   invariant observables and the master field; Yaffe's criteria for a classical limit (a
   coherence group, classical operators); double-scaling limits; large-N phase transitions
   (Gross–Witten–Wadia; the Hagedorn/deconfinement transition forced by a singlet constraint,
   Sundborg, Aharony et al.); the replica trick with sums over permutations (Page's curve, random
   tensor networks, replica wormholes). Every notion defined in a sentence with its smallest
   example: the reader knows no high-energy physics.
2. **The dictionary.** Leads from the advisor; each may be false, and you should say so with the
   counterexample if it is.
   - *The block vector is a matrix.* A vector `Ψ ∈ V^{⊗n}` is a `d_A^n × d_B^n` matrix; the cost
     is invariant under unitaries on each leg, so it is a function of the invariants
     `Tr (ΨΨ†)^p`, the single-trace observables of a matrix model whose size `d_A^n` is
     exponential in the volume; the cost `−Tr ΨΨ† log ΨΨ†` is itself single-trace. The matrix is
     constrained to a tensor-power subspace. What does the planar lore predict for the Schmidt
     spectrum of an optimal block vector, and of a typical one?
   - *Why the copy direction is not of vector type.* In Yaffe's terms the permutation-symmetric
     coherent states of `n` sites make every fixed-order observable classical
     (`mc-meanfield` Statements 1 and 3), and the block entropy is not a classical operator for
     that coherence group. Is there a coherence group for which it is? What would its classical
     phase space be, and what does the classical minimisation over it give?
   - *Replicas with a singlet constraint.* For integer `p`, `Tr σ^p = ⟨Ψ^{⊗p}| C^{⊗n} |Ψ^{⊗p}⟩`
     with `C` the cyclic shift of Alice's replicas compressed to `V^{⊗p}`: a product over sites.
     Decompose each site's replica space by the symmetric group of the replicas. The vector
     `Ψ^{⊗p}` is invariant only under the *global* replica permutations, so single sites may
     carry non-trivial replica symmetry types as long as the product contains the trivial one.
     Mean field is "every site replica-symmetric"; `mc-renyi` found at `p = 2`, `d ≥ 4` that a
     pair of replica-odd sites beats it in the relaxation. Is binding always a breaking of
     replica symmetry site by site under a global singlet constraint? This is the structure that
     gives first-order (Hagedorn-type) transitions in large-N gauge theories. Compare with the
     laboratory's facts: onset by a jump at `p_T(d)`, the product metastable at every finite `p`
     and unstable only at `p = ∞`, the paired vector's own stability crossing at
     `p_s(d) = 3, 2, 1.715, …`: two spinodals around a first-order line. What does the picture
     predict that we have not computed (the order of the transition in `d`; whether pairs,
     triples or larger clusters win as `p` and `d` vary; the value of the regularised quantity,
     "mean field of pairs is exact"; the limit `p → 1`)?
   - *Page's curve and the double scaling.* `bo-limits` Statement 3 has the crossover
     `min(S, γ/2)` in `γ = log₂N/n`, which is Page's curve. `sh-rates-2` Statement 6 leaves an
     exponent open: the infimum over sources of boson blocks reaches the cost for
     `log₂N/n ≥ 1` and cannot below `E_C − d(ρ)`. Prediction to test: the crossover is
     `min(E_C, d(ρ) + γ)`, so that `E_C − d(ρ)` is exactly the critical exponent. Derive what the
     replica/saddle-point lore predicts here, and test it on the house example by exact
     computation at small `n`, `N`.
   - *The planar limit in the local dimension.* Hastings' examples live at large `d`, where free
     probability (Belinschi–Collins–Nechita; Collins–Nechita) gives the one-copy minimum entropy
     of a random support exactly. What does the planar lore predict for two copies and for the
     regularised quantity of a random support and its conjugate (is the Bell input optimal; is
     "mean field of conjugate pairs" exact), and hence for `E_F − E_C` of the associated states
     (`mc-meanfield` Statement 4: `b_2 ≥ Δ/4`)? Say what is proved in the literature and what is
     conjecture there.
   - *Corrections.* Large-N lore predicts the form of finite-size corrections. What does it
     predict for `F_n − nE_C` (bounded? logarithmic? and when), and for the `1/N` corrections of
     `mc-bosons`?
3. **Predictions.** A numbered list. Each: the statement about `E_C` (or the laboratory) in plain
   words and one formula; the argument, marked heuristic; the test you ran and its outcome; what
   a proof would need; your estimate of difficulty. Order them by "value if proved" times
   "chance of a proof".
4. **Tests.** Each prediction tested where a test is possible with a laptop: against
   `runs/mc-renyi/`, `runs/mc-ladder/`, `runs/sh-rates/`, or by small new computations. Predictions
   about the laboratory are cheap to test and calibrate the method; predictions about `E_C`
   itself are the goal.
5. **What is known.** For each prediction, the closest statement in the literature, read
   locally.
6. "Unresolved / failed", "References fetched".

**You may write only:** `explore/large-n/`, `src/large-n/`, `test/large-n/`, `runs/large-n/`,
`scratch/large-n/`, and new folders under `refs/`.

Write the file early (sections and the list of predictions first) and extend it, so that the
prover can read it while you work. About three hours. **When you stop:** reply in 5–15 lines: the
predictions in order, which were tested and how they fared, which you would send to the prover
first, anything in the accepted nodes that the dictionary shows to be wrong or misdescribed.
