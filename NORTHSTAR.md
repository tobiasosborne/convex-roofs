# North star

> Set by the user on 2026-12-08 (the brief is quoted in the last section). Written down by the
> advisor (Claude Fable 5.2), who owns it from here. The statements marked *to obtain* are what we
> expect to be true. None is proved in this repo yet.

**The convex roof looks intricate and special to each function. Our thesis is that it has a
natural home: probability measures on the set of pure states. From there one is led to functions
on that set, and from those to a system of many bosons. We want every one of these connections
stated and proved, the most natural formulation of each, and from them a plain explanation of the
physics of quantum Shannon theory, starting with the entanglement of formation, told from three
or four points of view.**

## The picture, in five steps

`ρ` is a density matrix on `C^d`. A pure state is a unit vector up to phase; the set of pure
states is called `CP^{d-1}` (for a qubit it is the Bloch sphere). `P_ψ = |ψ⟩⟨ψ|`.

1. **A way of mixing is a probability measure.** Writing `ρ = Σ p_i P_{ψ_i}` is the same as
   giving a probability measure `μ` on pure states whose average is `ρ`: `∫ P_ψ dμ(ψ) = ρ`.
   *To obtain, as the warm-up:* the exact correspondence between such measures and decompositions
   of `ρ`, which is the "unitary freedom" in the ensembles of a density matrix (Schrödinger;
   Hughston–Jozsa–Wootters), stated for all measures and not only finite ones.
2. **A roof is the cheapest average.** For a function `f` on pure states,
   `R_f(ρ) = min { ∫ f dμ : ∫ P_ψ dμ = ρ }`. The unknown is a measure, the cost is linear in it,
   and the constraint fixes only its average. Everything about a roof is a statement about
   measures and functions on `CP^{d-1}`.
3. **Functions on pure states are observables of many bosons.** For an operator `A` on `N`
   bosons with one-particle space `C^d`, `ψ ↦ ⟨ψ^{⊗N}|A|ψ^{⊗N}⟩` is a function on pure states,
   and these functions, over all `N`, approximate every continuous one. In the other direction a
   measure `μ` gives the `N`-boson state `∫ P_ψ^{⊗N} dμ`, a mixture of condensates.
   *To obtain:* the exact relation between square-integrable functions on `CP^{d-1}` and the
   bosonic Fock space over `C^d`, in the form that is most natural for roofs.
   *After wave 1:* the expected form is that the functions are a Fock space with the modes
   doubled, one kind of boson for the ket and one for the bra, with equal numbers of each and no
   pair that can annihilate. Roofs are controlled by the largest value of a function, not its
   mean square, so the statement that matters for them is that `N`-boson observables approximate
   every continuous function uniformly.
4. **A roof is a many-boson problem.** *To obtain:* the roof written with creation and
   annihilation operators, as a lowest-energy problem for a Bose field at a fixed one-particle
   density matrix. "Field" is meant in the second-quantised sense of Bratteli and Robinson. This
   is a many-body system with no space dimension, not a sigma model.
   *After wave 1:* the statement has three parts. Among mixtures of condensates the lowest
   energy is the roof exactly, for every `N` (known). Among all `N`-boson states it is strictly
   lower at every finite `N`: bosons in a state that no common pure state can produce pay less.
   The difference vanishes like `1/N`, with an explicit constant. The third part is the theorem
   of step 4; the first is its lemma and the second shows that the limit is needed.
5. **Entanglement of formation is condensate physics.** The entanglement cost and its relatives
   are statements about many particles prepared in the same state and what can be done to them,
   so a condensate was in the background all along. *To obtain:* the entanglement of formation,
   then the entanglement cost, as rigorous statements about that Bose system, and an account of
   why this had to work.
   *After wave 1:* formation fits as hoped. Cost needs a second limit, over the number of copies
   of `ρ`, and in the Bose system of step 4 the two limits do not commute: the bosons must be
   exponentially many in the number of copies. We do not accept that as the last word. A second
   Bose system is on the table: `n` copies of a purification of `ρ` are themselves a condensate
   of `n` bosons, and by step 1 the ensembles of `ρ^{⊗n}` are the measurements on its reference
   modes. Whether cost is natural there is a question of wave 2.
   *After wave 2:* steps 1 to 4 and the formation half of step 5 are accepted nodes. The second
   Bose system fails: copies of a purification are a condensate only by relabelling, because
   exchange symmetry gives no access to the separate reference systems. The statement of cost
   that stands is the one read off step 1: the cost is the entropy of `A` less what the best
   measurement on the environment of many copies can learn about `A`, per copy (Koashi and
   Winter). The analysis view and the symplectic view have no accepted roof theorem yet; wave 3
   is for them, for code, and for the first overview.

## The example that runs throughout

Set by the user on 2026-12-08: "this circle example can run throughout (the full qubit example
is also visualisable with more work). I am attracted by working everything out explicitly in
this case, the boson picture etc."

A **rebit** is a qubit with real amplitudes. Its states are the disc `z² + x² ≤ 1`, and its pure
states are the circle `P(θ) = (I + cos θ Z + sin θ X)/2`. A way of mixing `ρ` is a probability
measure on the circle whose first Fourier coefficient is the Bloch vector `z + ix` of `ρ`. A
cost that is a polynomial in `P` is a trigonometric polynomial in `θ`, and the roof is a problem
in the Fourier coefficients of the measure. Every step of the picture above, and every point of
view below, is worked out in full on this example, with pictures: the linear programme, the
spaces of measures, the dual, the `N`-boson matrices, the smoothed problem and the equation the
roof solves. The entropy of a `Z` measurement, `h_2((1 + cos θ)/2)`, is the entropy-like cost:
it is the entanglement of `cos(θ/2)|00⟩ + sin(θ/2)|11⟩`, so its roof on the disc is the
entanglement of formation of real two-qubit states on span{00, 11}.

The qubit, with the sphere for a circle and the ball for a disc, is the second example. A
statement that cannot be drawn on the circle should say what it becomes there, even if that is
"nothing".

Home: `explore/rebit/` and `explore/qubit/` until they are reviewed.

**The present focus** (the user, 2026-12-09): the rebit first, complete and solid, "with
extraordinary tasteful and elegant visualisations", and shown as paper, summary, interactive
pages and film through a typesetting pipeline that is robust. "Once this is all solid and the
pipeline is robust we can move back to the general case." Until then the general case is parked
where `waves/wave-03-report.md` left it. The brief is `waves/wave-04.md`; the rebit's home
becomes `rebit/` and `nodes/rb-*.md`.

*After wave 4 (2026-12-09):* the rebit is done: twelve accepted nodes, a paper, a summary, three
interactive pages, a film and a front page, built by a pipeline that passes `bin/roofs-check`.
The return to the general case (`waves/wave-05.md`) goes by way of the qubit, worked out as the
rebit was (`qubit/`, `nodes/qb-*.md`), together with the verdicts still owed on the wave-3
drafts. It runs slowly, at the rate the providers' weekly windows refill.

*Paused during wave 5 (2026-12-09, 16:00Z, on the user's word):* five more verdicts, all accept:
the equation the roof solves (`an-equation`), the number of bosons the cost needs (`bo-limits`,
restated), the sharper last-particle bound, and two qubit nodes: the moment matrix on the sphere
(exact through degree 3, not at degree 4) and the formation of rank-two two-qubit states (the
product states are marked points on the sphere; the cheapest preparation is the chord parallel to
the line joining them; Wootters' formula follows). Nine drafts wait for a reviewer; the qubit's
hull, bosons, cooling and symplectic nodes and its summary are not done. Resume from
`waves/wave-05-report.md`, "Paused 2026-12-09". Two leads in the advisor's own brief were false
and are listed there.

**The algorithm** (the user, 2026-12-10): an algorithm for the entanglement of formation in the
manner of the simplex method: provably correct and convergent, with a certificate (an interval
`[L, U]`), bad in the worst case and fast on typical instances. Its north star: "d = 20 with good
certificate intervals"; "definitely prioritise the lower bounds"; "use a suite/ensemble of bounds,
pareto them, race them MIP-solver style, be creative!". The work is `waves/algorithm-01*.md`; the
nodes are `al-simplex` (accepted), `al-smoothed`, `al-fast`, `al-lower`, `al-race`. "Good" is
fixed in `waves/algorithm-01-lower.md`: gold, `U − L ≤ 0.05` bit or 2 %; silver, `≤ 0.2` bit or 10 %.
Where it ends (the user, 2026-12-10): "Ultimately I want a package people can download, which is
super user friendly, parallelisable (GPU and CPU alike), which can calculate roofs screamingly
fast." Roofs in general, with the formation as the first cost function.

**Many copies as a lattice** (the user, 2026-12-11, after rereading the project: the mathematics
of one copy is "more or less settled"; "one lacking picture is the more direct connection to the
quantum Shannon side"). The user's proposal: "the case of a bipartite state led us to a 0+1 QFT.
Many copies feels pretty much like a second dimension"; and the conjecture: "Hastings
counterexample could be interpreted as saying that large-N limit is *not* mean field (for certain
systems)". The order: "I first want to solidify the many copy case", with "an example-driven
explainer with plenty of interactive demos" and "a comprehensive account of the results". The
advisor's reading, none of it a result until its node is accepted: copies are sites, not
particles; the cost of `ρ^{⊗n}` is an on-site term whose minimum is `n·E_F` less the total
correlation among Alice's sites; mean field (product preparations) is exact iff formation is
additive; `E_F − E_C` is a binding energy per site. Brief `waves/wave-06.md`; nodes `mc-*`.

**The bar for a new result** (the user, 2026-12-11, after the seven many-copy nodes were accepted):
"a result that I would claim as new would be an application of rigourous large-N theory that
delivers a nontrivial statement about E_C"; "high-energy community understands a lot of large-N
stuff maybe that can be used to predict results we can then prove rigourously". By that bar the
wave has nothing yet: mean field with a rate is blind to binding, local stability is not uniform
in the number of copies, the infinite-volume bound gives no value. The method from here: predict
from large-N lore (`explore/large-n/predictions.md`), then prove (`nodes/mc-largen.md`).

## The points of view

The same objects, seen four ways. Each must end in theorems, and the theorems must connect.

| Point of view | The roof is | First things to obtain |
|---|---|---|
| Probability and convexity | a linear programme over measures with a fixed average | step 1; duality and the structure of optimal measures; which roofs have closed formulas, and why |
| Many bosons, quantum fields | a lowest-energy problem at a fixed one-particle density matrix | steps 3–5; what the non-classical states of the Bose system mean for the roof |
| Symplectic geometry | a problem on a phase space, `CP^{d-1}`, whose average map `μ ↦ ∫ P dμ` comes from the symmetry group | what the geometry of that map gives; the classical limit with `ħ = 1/N`; a use of the Duistermaat–Heckman theorem that is not forced (the user's wish; wave 1 found one, the partition function of free bosons, and it has computed no roof yet) |
| Analysis and differential equations | the largest convex function below `f`; the limit of a smoothing flow | the equation the roof solves; diffusion-like and transport-like algorithms |

Other points of view are welcome. The four above are the start, not a fence.

## What we look for

- **Theorems that are increasingly good**, and the connections between them. The search is
  exploratory: follow what is beautiful and true.
- **The formulation from the Book.** For each result, the statement and proof that feel
  inevitable. A correct but clumsy proof is a draft.
- **Algorithms that compute roofs**, with error bounds. A bonus, and a test of understanding.
- **The whole of it in elementary terms.** A reader with linear algebra, probability, basic
  quantum mechanics and the idea of Fock space can read every artifact without other sources.

## Done means

One self-contained overview that explains the entanglement of formation from each point of view
and shows how the views fit together, in which every mathematical statement points to an
`accepted` node. Around it: the node graph, with each node proved in the house format; the
dictionary; and code for every algorithm that is claimed to work.

Where a hoped-for connection turns out false or only an analogy, done means saying so, with the
counterexample or the precise gap, and giving the strongest statement that is true.

## The one thing that matters

A confident, plausible, wrong claim. The session this repo starts from is fluent and unreviewed;
the surveys in `explore/` are unreviewed where they derive rather than cite. Nothing counts until
it is a node, proved, and accepted by a different model.

## Earlier questions, kept as threads

Three questions from the session (`session/package/Session/User_messages.md`) stay alive inside
the thesis.

- **The class** (message 6): which functions have a roof that can be computed exactly, as the
  quantum Fisher information can.
- **The algorithm** (messages 8–12): a general convergent algorithm with accuracy certificates;
  the guess of a smooth density that sharpens to the optimal decomposition.
- **The dictionary** (messages 14–17): a full second-quantised dictionary to and from quantum
  Shannon theory, including what local operations and classical communication become, and what
  the fluctuations around the minimum mean.

What the session offers on each, and at what strength, is in `session/README.md` and `dag.md`.

## What we inherit

- **The session** (`session/`), 7–8 December 2026. A prompt and a quarry. Not trusted.
- **Two surveys** (`explore/measures-on-cpn/`, `explore/measures-on-cpn-2/`): tools from
  geometry and analysis for measures on `CP^{d-1}`. Their cited theorems were read locally; their
  own derivations are unreviewed.
- **The literature** (`refs/`, index in `refs/README.md`). An input once read locally and cited
  by theorem number, and not before.

## The user's brief, 2026-12-08

> The convex roof construction is intricate and often specific to the optimised function. What I
> want to explore, and my thesis for this repo, is that actually this construction has a
> surprisingly natural interpretation in terms of probability measures on complex projective
> space. Once formulated there, one is naturally drawn to the space of square integrable
> functions/function spaces on cp^d. L2 in turn is naturally related to a bosonic fock space. Now
> given an input density matrix (or, perhaps, quantum source with states and probs) one can
> associate with it a family of probability measures on cpd. As a little warmup we get a
> correspondence between measures and decompositions, aka, the unitary freedom of ensemble decomps
> for density operators (add this to our list of results to properly obtain). The calculation of a
> roof is now a statement about measures and functions on CPd. I can imagine several approaches
> here, which we explore in entirety. The one in the prompt is compelling, but we might also want
> to follow up on other symplectic approaches, etc. The probability measure interp is all nice,
> but the fock space interp is also fascinating: now we can phrase quantities in terms of quantum
> fields on CPd (i mean quantum fields in the 2nd quantised sense of bratelli and robinson, not
> some sigma model' this is still just a 0+1 dim many body system). Here we wish to formulate
> convex roofs in terms [the sentence stops here]. It was (initiall) surprising to me that it is
> possible *at all* to relate entanglement of formation and a problem on quantum fields on cpd.
> But I think, in retrospect, this connection should have been natural: ent. cost, etc are
> formulated as statements about transformation of large numbers of particles in the same state,
> and transformations thereof. Thus a bosonic condensate picture was lurking in the background
> all the time. What I would love is a complete overview of all of these connections at the
> rigourous level. I aim for an exploratory phase where we look for increasingly awesome theorems
> about convex roofs, etc., and the connections between them. Even better if we get new
> algorithms to *calculate* roofs. my dream outcome: a completely natural way to explain the
> physics of quantum shannon theory (focus on entanglement of formation to start) from 3 or 4
> perspectives, e.g., pde, quantum field, symplectic geom, etc.

The unfinished sentence is read as step 4 above. If it meant something else, step 4 changes.
