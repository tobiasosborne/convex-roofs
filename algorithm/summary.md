---
title: "Certified intervals for convex roofs"
subtitle: "The entanglement of formation at local dimension 20, in five pictures"
pagetitle: "Certified roofs"
pagesearch: "A short account, in five pictures, of an algorithm that brackets the entanglement of formation of a mixed state of two systems of twenty levels each between a lower and an upper number, each with a reason that can be checked without trusting the search. It explains preparations as upper bounds, fields as lower bounds, the method that alternates between them, and what was known before. A short typeset document; cream paper, light and dark themes. Also: convex roof, bounds on entanglement."
docnumber: "CR 9"
version: "1.0"
date: "2026-12-10 (the algorithm strand, at its first stop)"
---

Two systems of twenty levels each share a mixed state $\rho$, a $400\times400$ matrix. Its
*entanglement of formation* is the cost of the cheapest way to prepare it from pure states; for a
generic state no formula is known beyond two qubits. The algorithm described here returns two numbers,
$L\le E_F(\rho)\le U$, each with a reason that can be checked without trusting the search that
found it. Every picture is drawn from stored runs in `runs/`, and every statement says whether its
node is **accepted** or still **under review**.

This is the algorithm strand of the project. The project's introduction
(`overview/introduction/revision.md`) is the author's own account of why it exists; of the
algorithm it says:

> In particular, the dream of an algorithm to compute the entanglement of formation and supply a
> lower- and upper-bound certificate was quite possible.

The introduction states the structure of the project in nine numbered points. This document
carries out six of them. A preparation is the probability distribution of point (1), and its
average cost is the upper end. A field is the dual of point (5), a linear function under the cost
on the pure states. The method that alternates between the two solves the linear programme of
point (4). The polynomial floor below is points (6), (7) and (9): identical copies of a pure state
are bosons, and the price of a field is bounded below by the lowest energy of a system of $N$
bosons. Most of this was known before; @sec-prior says by whom.

![The smallest example, a real qubit, whose pure states form a circle. Black: the cost of each pure state. Blue: a field that stays under the cost. Dots: the two pure states of a preparation of the mixed state $m=0.2+0.6i$. Left: the weights are 0.438 and 0.562; the field misses the cost at the atoms, and the weighted gaps (vermilion) add up to the width. Right: the weights are 0.625 and 0.375; the field touches the cost at both atoms, and the interval closes on the roof, 0.469.](figures/certificate.svg){#fig-certificate}

## The question {.unnumbered #sec-question}

A *preparation* of $\rho$ is a list of pure states $\psi_i$ with probabilities $p_i$ whose mixture
is $\rho$. A pure state costs its entanglement: the entropy $S(\psi)$, in bits, of what one party
sees. It is 0 for a product state and $\log_2 20\approx4.32$ at most. The entanglement of
formation is the cheapest preparation,
$$
E_F(\rho)=\min\Bigl\{\textstyle\sum_i p_i\,S(\psi_i)\;:\;\sum_i p_i\,|\psi_i\rangle\langle\psi_i|=\rho\Bigr\},
$$
a *convex roof* ([rf-duality]{.node}, **accepted**). The minimum runs over all preparations, of
any length, and that is what makes it hard.

## A certificate: a preparation above, a field below {.unnumbered #sec-certificate}

**Above.** Any preparation at all gives an upper end $U$, its average cost. Anyone can check it:
rebuild the mixture, compare it with $\rho$, add up the costs.

**Below.** A *field* is a Hermitian matrix $W$ and a number $e$ with
$\langle\psi|W|\psi\rangle+e\le S(\psi)$ for every pure state: a linear function that stays under
the cost (@fig-certificate, blue under black). Average this inequality over any preparation of
$\rho$. The left side becomes $\operatorname{tr}(W\rho)+e$, whatever the preparation, so
$$
L=\operatorname{tr}(W\rho)+e\;\le\;E_F(\rho).
$$
The best $e$ for a given $W$ is its *price*, the least of $S(\psi)-\langle\psi|W|\psi\rangle$ over
all pure states.

**The width is the gap at the atoms.** Subtract: $U-L$ is the average, over the preparation, of
the gap between the cost and the field at its pure states. The interval closes exactly when the
field touches the cost at every atom (@fig-certificate, right). The method alternates as the
simplex method does: fit the field to the current atoms, look for the pure state that undercuts
it most, add it, repeat. It is proved correct and convergent, and it stops with an interval
([al-simplex]{.node}, **accepted**).

## The upper end is a search, the lower end needs a proof {.unnumbered #sec-proof}

A search that finds a good preparation has done its job: the preparation speaks for itself. The
solver is a descent over all preparations with a given number of atoms, adding atoms while that
helps ([al-fast]{.node}, **accepted**).

The lower end is different. The price of a field is a minimum over *all* pure states, here 400
complex amplitudes, of a function with many valleys. A search can miss the lowest valley, and then
$L$ is wrong without any sign of it. So the price must be bounded from below by an argument. That
is where the work went.

![Left: the entropy term $-x\log_2x$ (black) and polynomials under it that vanish at 0 and touch it at chosen points: degree 2 touching once, degree 4 twice (dots). Right: what each polynomial gives away, on a logarithmic scale, for degrees 2, 4 and 8; the worst loss on $[0,1]$ is 0.154, 0.041 and 0.011 bit. The touching points here were chosen to make that worst loss small; the algorithm fits them to the atoms.](figures/polynomial.svg){#fig-polynomial}

## A polynomial under the entropy makes the price one eigenvalue {.unnumbered #sec-polynomial}

The cost is a sum of one term per Schmidt probability, $S(\psi)=\sum_k g(\lambda_k)$ with
$g(x)=-x\log_2x$. Put a polynomial $p\le g$ under that term, touching it at a few chosen points
(@fig-polynomial). Then $\sum_kp(\lambda_k)$ is a polynomial in the amplitudes of $\psi$, and every
such polynomial is the expectation of one fixed Hermitian matrix $M$ in several identical copies of
$\psi$:
$$
S(\psi)-\langle\psi|W|\psi\rangle\;\ge\;\langle\psi^{\otimes N}|M|\psi^{\otimes N}\rangle\;\ge\;\lambda_{\min}(M).
$$
Identical copies live in the symmetric subspace: they are $N$ bosons, with one mode for each
dimension of the support of $\rho$. **The floor of the price is the lowest energy of $N$ bosons**,
one eigenvalue problem, and an eigenvalue bound is a proof ([al-lower]{.node}, Statement 16,
**accepted**). The architecture is not this project's: a polynomial under the cost, evaluated on
many symmetric copies with one marginal held at $\rho$, is Tóth, Moroder and Gühne's for
polynomial costs, and van Cleemput, Gühne and Rico's for the entropy (@sec-prior).

The matrix has side $\binom{r+N-1}{N}$ for a state of rank $r$. At rank 4 with a polynomial of
degree 8 and 14 copies that is 680, and the floor takes three seconds. At rank 400 it is out of
reach, which is why rank is the measure of difficulty below.

What a polynomial gives away at the atoms can be read off before anything expensive is built: no
field and no number of copies can win it back ([al-lower]{.node}, Statement 9, **accepted**). The
race uses this as a screen.

## A race of bounds {.unnumbered #sec-race}

No single lower bound wins everywhere, so several run side by side, as in a mixed-integer solver:
cheap ones first, then time to whichever is improving fastest. Each is valid alone, so the best is
kept.

- **Symmetry.** For the isotropic and Werner families, rotated locally in any way, explicit finite
  preparations and matching fields: both ends meet.
- **Rearranged matrices.** Trace norms of the partial transpose and the realignment bound the
  formation from below (Chen, Albeverio and Fei): fast, and exact on isotropic states.
- **The logarithm of a product test.** A positive matrix $T$ with expectation at most 1 on every
  product state gives the field $\log_2T$; it is positive whenever the partial transpose has a
  negative eigenvalue.
- **Blocks.** If local measurements split the state into blocks, each block is bounded alone.
- **The polynomial floor** above, for states of low rank.
- **Pure states plus noise.** A field of low rank, priced on the whole space; for a single pure
  state the price reduces to a problem in the Schmidt probabilities alone (a reduction to Schmidt
  form of the same kind is in Eisert, Brandão and Audenaert, Example 4, Eqs. (50)–(53)).

The first five are in [al-lower]{.node}, **accepted**; the last is [al-copies]{.node} and
[al-noise]{.node}, accepted in wave 7.

![Twenty-five intervals at local dimension 20, each from one input. The bar is the interval on the axis of bits; its width is printed. Ochre: gold. Grey: silver. Open: wide. Rows without a dagger come from accepted nodes.](figures/board.svg){#fig-board}

## Where it stands at local dimension 20 {.unnumbered #sec-board}

@fig-board is the scoreboard: 16 gold, 3 silver, 6 wide. Gold means a width of at most 0.05 bit or
2 % of the upper end; silver, 0.2 bit or 10 %.

- **Symmetric states** close to within $10^{-8}$ bit.
- **Random states of rank up to 8** are gold; rank 4 gives $[3.51936,\,3.54228]$ with no
  branching at all.
- **One pure state with up to 20 % noise** is gold, for white noise and for noise acting on each
  party separately.
- **Cold thermal states** are gold.

The lab's own suite of 31 inputs at this size, raced with every bound on a fixed time budget, has
20 gold, 5 silver and 6 wide, and no bound of any member above an upper end or on the wrong side
of a known value ([al-race]{.node}).

![How far the intervals reach at local dimension 20: the width as a share of the upper end, with the gold line at 2 % and the silver line at 10 %. Left: random states by rank; filled points are from an accepted node. Right: 1, 2, 3, 4 and 8 pure states with white noise.](figures/frontier.svg){#fig-frontier}

**Rank and noise set the limit** (@fig-frontier). Past rank 8 the boson matrix for a good
polynomial no longer fits, the degree has to drop from 8 to 6, 4, 3 and 2, and the polynomial gives
away more (@fig-polynomial). One pure state survives a fifth of noise; two survive 1 %; eight are
silver at 1 % and wide beyond.

## What is open {.unnumbered #sec-open}

![A generic state of full rank at local dimension 20. Black: the cost of the best preparation found against its number of pure states; the ring is a preparation of 9 600 pure states. Blue: the lower end, and dashed the ceiling of the family of fields it comes from. Nothing we know reaches the stretch between.](figures/open-gap.svg){#fig-open}

A generic state of full rank is the hard case, and it is not solved (@fig-open). The upper end
falls as atoms are added and levels off near 0.55 bit. The lower end, 0.0389, comes from the
logarithm of a product test, and that whole family is bounded by a relative entropy which is at
most 0.217 on this state. The interval is $[0.03890,\,0.55161]$.

The best preparation is made of thousands of nearly product states. What is missing is a theorem
that bounds how far a field fitted at those atoms can dip below the cost elsewhere. Such a theorem
would let the lower end rise towards the upper end.

## What was known before {.unnumbered #sec-prior}

The introduction's apology begins:

> These ideas have been out there for some time, and I claim no real priority.

For the algorithm that is so piece by piece. Each source below was read in its local copy in
`refs/`.

- **The field below.** The roof as a supremum of $\operatorname{tr}(X\rho)$ over operators $X$
  that stay under the cost on every pure state is Audenaert and Braunstein (quant-ph/0303045),
  Eq. (3), with the conjugate function in Eqs. (4)–(5) and Proposition 1. Eisert, Brandão and
  Audenaert (quant-ph/0607167), Eq. (23), and Gühne, Reimpell and Werner (quant-ph/0607163),
  Eqs. (5) and (8), use it for lower bounds on the entanglement of formation.
- **The method.** Carrijo, Cardoso and Avelar (arXiv:2007.13818), §III, write the dual of the roof
  as a linear semi-infinite programme, problem $D_\rho$, and solve it by a central cutting-plane
  algorithm; [al-simplex]{.node} names them as the closest general roof algorithm.
- **The upper end.** Descent over all preparations of a fixed length is Audenaert, Verstraete and
  De Moor (quant-ph/0006128), who minimise over unitary matrices (abstract); Röthlisberger, Lehmann
  and Loss (arXiv:0905.3106), Eq. (8), over the Stiefel manifold; and Zhu, Zhang, An and Zeng
  (arXiv:2406.19683), over the Stiefel manifold made unconstrained by polar projection (abstract).
- **Analytic lower ends.** Chen, Albeverio and Fei (quant-ph/0511155), Theorem: the trace norms of
  the partial transpose and the realignment bound the formation from below, for every bipartite
  state.
- **The polynomial floor.** Tóth, Moroder and Gühne (arXiv:1409.3806), Eq. (10), write the roof
  of a polynomial cost as a minimum over symmetric, fully separable states of $N$ copies whose
  one-copy marginal is $\rho$. Van Cleemput, Gühne and Rico (arXiv:2610.37785) extend this to the
  entanglement of formation: a polynomial under the entropy (Eq. (22)), the $k$-copy problem on
  the symmetric subspace with the marginal fixed, relaxed to a semidefinite programme with
  partial-transpose constraints (Eq. (17)), convergence as $k$ grows (Results 1 and 5), and the
  same matrix side $\binom{k+r-1}{k}$ at rank $r$ (§V). They write the marginal condition with
  bosonic creation operators (App. D); neither paper reads the problem as one of bosons with a
  fixed one-particle density matrix.

What differs here, as far as the accepted nodes go ([al-lower]{.node}, Statement 16): the floor
is the smallest eigenvalue of one matrix on the symmetric subspace, with no partial-transpose
constraint and no semidefinite solver; the polynomial lies under the entropy term by a proof
(confluent Hermite interpolation), where van Cleemput, Gühne and Rico fit it on a grid of spectra
and subtract a grid error computed numerically (§VIII and Result 5); the endpoints are replayed in
binary64 under a stated rounding model, where their programmes are solved by an interior-point
solver at its default tolerances (App. I); and the size reached is rank 4 at local dimension 20.
These searches found no published interval for the formation of a generic full-rank state that is
valid by proof, other than the analytic bounds; the one found here is wide (@sec-open). The
search of the literature was partial (`explore/prior-art/LEDGER.md`).

## What is proved, what is checked, what is not {.unnumbered #sec-checked}

**Accepted**, each after independent review: the method and its convergence
([al-simplex]{.node}); the catalogue of lower bounds, sixteen statements, with the polynomial
floor ([al-lower]{.node}); the solver ([al-fast]{.node}); and the analysis of typical cost
([al-smoothed]{.node}), which proves that a narrow enough interval lets Newton's method finish at
a cost almost independent of the tolerance, and does not yet prove a bound for typical inputs.

**Accepted on 22 December 2026.** [al-copies]{.node}, three rounds: no wrong number found, the
lower ends at ranks 5, 6 and 8 rebuilt independently; the default path reproduces the rows of
@fig-board at ranks 5, 6 and 12, the others replay from programs the node names. [al-noise]{.node},
two rounds: preparations and fields rebuilt with separate code and attacked without a break. The
thermal rows at 0.90 and 0.50 rest on one formula that so far only the model that wrote it has read;
without it the row at 0.90 is silver, not gold.

[al-race]{.node}, two rounds: no interval found wrong. Both ends of the 25 gold and silver rows at local dimension 20 are stored and can be
recomputed without a search. Without the bounds of [al-copies]{.node} the counts there are 17 gold and 20 silver or better of 31. The graded rows
at the smaller sizes are not stored.

**Arithmetic.** Interval ends are validated in double precision, rounded outward under a stated
model of rounding error. That is not interval arithmetic throughout.

**One input per row.** Nothing here is a statement about typical states.

**Not built yet:** the package. The plan is a core in Rust, a front end in Python, and the heavy
kernels, the boson matrices and the descent, on CPU threads or a GPU.
