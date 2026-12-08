# Common brief for plan drafters

Repository: `/home/tobias/Projects/convex-roofs` (a shared checkout; other agents work here at the
same time).

## Goal

Propose the argument plan for one point of view on the thesis of `NORTHSTAR.md`: the chain of
statements, from elementary definitions to the best theorem you can see, that explains convex
roofs, and then the entanglement of formation, from that point of view. Your point of view and
your output file are given at the end of your task.

We are looking for the formulation "from the Book": statements that feel inevitable once written
down. We are in an exploratory phase. A beautiful true statement that nobody asked for is welcome.

## Read first

1. `NORTHSTAR.md` (the target) and `CLAUDE.md` (the rules; note "The two standards").
2. `dictionary.pdf` or `dictionary.tex`: the single database of notation and definitions. Use
   its symbols. If you need a new symbol or definition, or think an existing one is unnatural,
   list it in a section "Dictionary proposals" at the end of your draft; do not edit the file.
3. `dag.md` (the statements collected so far, with their strength) and `session/README.md` (what
   the starting session is and what a first reading found). The session itself is in
   `session/package/`. It is a quarry. Nothing in it is trusted.
4. `explore/measures-on-cpn/report.pdf` and, if it exists when you start,
   `explore/measures-on-cpn-2/report.pdf`: two surveys of tools. Their cited theorems were read
   locally; their own derivations are unreviewed.
5. `refs/README.md`: the local literature. Read a source before you cite it, and cite it by
   theorem or equation number. Fetch what is missing into `refs/<short-name>/` and say so in your
   draft. Never quote a theorem from memory as if verbatim.

## What the draft must contain

1. **The story in one page**, in elementary terms: what a roof is from your point of view, and why
   that is natural.
2. **The chain of statements**: each with a precise statement, what it depends on, and a tag
   (below). Aim for ten to twenty statements. Mark the two or three you think are the best.
3. **Real mathematics on the hard steps.** Attempt the proofs. Find the obstruction. Run small
   numerical experiments (Python 3.12 in `.venv/`, numpy and scipy; run under `bin/light --`).
4. **The entanglement of formation** from your point of view: what the general theory says when
   `f` is the entropy of entanglement, and what it says about the entanglement cost.
5. **Bridges**: at least three precise statements that connect your point of view to another one.
6. **Algorithms**: any way of computing a roof that your point of view suggests, with what could
   be proved about it.
7. **What is already known.** For each statement you mark as best, the closest prior result, read
   locally, and the difference.
8. A last section, **"Top risks and what I would do first"**.

Tag every claim, and never blur the tags:
**[PROVED]** you wrote a complete argument, included or in your scratch directory;
**[NUMERICS]** checked numerically, with sizes, seeds and tolerances;
**[CITED]** with source and theorem number, after reading it;
**[GUESS]** an expectation.

## Questions from the advisor

These are questions, not conclusions. Settle what you can, with evidence. Say where a question is
badly posed.

(a) *The warm-up.* What is the most natural exact statement of "measures with average `ρ`
    correspond to decompositions of `ρ`", valid for all probability measures? Two candidates: an
    ensemble for `ρ` is the same thing as a measurement with rank-one outcomes on the support of
    `ρ`, through `M(dψ) = ρ^{-1/2} P_ψ ρ^{-1/2} dμ(ψ)`; and: every ensemble of a full-rank `ρ` is
    the image, under `ψ ↦ ρ^{1/2}ψ`, of an ensemble of the maximally mixed state. Where does the
    unitary go when the measure is not finite?
(b) The constraint `∫ P dμ = ρ` fixes only the part of `μ` seen by functions `ψ ↦ ⟨ψ|W|ψ⟩`.
    Everything else about `μ` is free. Is "the roof is the constrained-search functional of a
    many-boson Hamiltonian at fixed one-particle density matrix" an exact statement, and for
    which `f`?
(c) What is the exact relation between `L²(CP^{d-1})` and the bosonic Fock space over `C^d`? There
    are at least two standard candidates (operators on the `N`-boson space through their
    expectation in condensates; holomorphic functions on `C^d`). Which one do roofs want?
(d) A decomposition of `ρ` gives, for each `N`, the state `∫ P^{⊗N} dμ`. Which `N`-boson states
    arise this way, what is the roof when all `N`-boson states are allowed, and what does the gap
    between the two mean?
(e) `ψ ↦ P_ψ` is the conserved quantity of the unitary group acting on pure states, and the
    constraint fixes its average. What does the geometry of this map give us (existence,
    uniqueness, convexity, a canonical ensemble for each `ρ`)?
(f) The roof is the largest convex function on density matrices that lies below `f` on pure
    states. Which equation does it solve, and is there a useful equation on `CP^{d-1}` itself?
    What is the right "temperature goes to zero" statement for the smoothed problem?
(g) Is the entropy of entanglement the energy per particle, in a condensate, of a natural
    `N`-boson operator? If so, what are the entanglement of formation and the entanglement cost as
    statements about that system, and what becomes of the failure of additivity?
(h) Why do the quantum Fisher information and the two-qubit entanglement of formation have closed
    formulas? What is the common reason, in your point of view?

(i) *Added 2026-12-08, at the user's wish: a natural place for the Duistermaat–Heckman theorem.*
    In elementary terms the theorem says: when a group of unitaries acts on a set of pure states
    and one records the expectation values of its generators, the uniform measure on the states
    is carried to a measure whose density is polynomial on each of finitely many regions; and
    integrals of `exp` of such an expectation value are finite sums over the eigenvectors. The
    advisor's candidates, all guesses unless marked:
    1. *Counting ensembles.* The ensembles of `ρ` with given weights `p_1,…,p_m` are, through
       their Gram matrix, the Hermitian `m × m` matrices with the spectrum of `ρ` and diagonal
       `p`. Which `p` occur is a majorisation condition (derived, unreviewed, in
       `explore/measures-on-cpn-2/report.pdf`). The theorem would then say that the volume of
       the set of ensembles with weights `p` is a piecewise polynomial in `p` and in the
       eigenvalues of `ρ`. Is that true, is it known, and what is it good for (a natural notion
       of "random decomposition of `ρ`"; upper bounds on roofs)?
    2. *Local unitaries.* The reduced state `ψ ↦ tr_B P_ψ` is the recorded quantity for Alice's
       local unitaries, and the entropy of entanglement is a function of it. So the cost of the
       entanglement of formation is built from a subgroup of the group whose recorded quantity,
       `P_ψ`, defines the constraint. The variance of `A` is built in the same way from the
       one-parameter group generated by `A`. Is "cost from a subgroup, constraint from the
       whole group" the common structure of the interesting roofs? The theorem gives the law of
       the Schmidt coefficients of a uniformly random state as a polynomial density; is the
       density of states of the many-boson operator behind the entanglement of formation its
       quantum counterpart, exactly?
    3. *The canonical ensemble.* Among measures with average `ρ`, the one of largest entropy
       relative to the uniform measure has density `exp⟨ψ|W|ψ⟩ / Z(W)`, and `Z(W)` is an exact
       finite sum (checked numerically by the advisor for `d = 2, 3, 4`). What is this ensemble,
       how is it related to the "Scrooge" ensemble and the subentropy of Jozsa, Robb and
       Wootters, what is its many-boson counterpart (a thermal state of free bosons?), and what
       does its exactness give for the smoothed roof? The second survey reduces the smoothed
       roof of a variance to a one-dimensional integral in this way; is there a clean theorem?
    A use that is forced is worth nothing. If none of these is natural, say so and say why.

## Rules

- Write only your output file and scratch files under `plan/scratch/<your-name>/`. Fetched
  literature goes to `refs/<short-name>/`.
- Do not read the other drafters' files in `plan/drafts/`. Independence matters.
- Do not commit or push.
- Markdown, with mathematics in LaTeX-style inline notation. Four to twelve pages of substance.
- Write in elementary terms (`CLAUDE.md`, "The two standards"). Your reader knows linear
  algebra, probability, basic quantum mechanics and Fock space. Define anything else in those
  terms where you use it, and give the literature's name for it once.
- A confident, plausible, wrong claim is the worst possible output. Say "open", "sketch" and
  "guess" freely.
- You may use helper subagents of your own provider for reading and checking. No Claude Fable.
