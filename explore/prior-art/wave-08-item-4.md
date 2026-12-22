<!-- Reader's note of track prior, wave 8, kept as evidence. The verdicts that count are in wave-08.md; where the two differ, wave-08.md holds. -->

# Item 4: two urns, one ensemble, the gap, chords, only squares

Literature reader (Claude Opus 5.6), 22 December 2026. Not reviewed. It continues `explore/book/prior-work-A.md` Section 3 and does not repeat it.
Marks: **[read]** statement read in the source, proofs only where said. **[reader]** my own short argument, checked by nobody.
"Not found" means not found by the searches at the end. Line numbers are lines of `refs/<directory>/paper.txt` (made with `pdftotext -layout`).
All sources are the arXiv versions named; the journal versions were not compared.

| Statement | Verdict | Closest source |
|---|---|---|
| (a) `R_f(rho) <= sum <Abar_k^2>`, general | not found as stated. The dual form is a **short corollary of** Jeronimo, Wu, Xu, Lemma 3.3 | arXiv:2608.02590 |
| (a) commuting squares, one-particle part real and positivity preserving | **known**, dual form only | Lewin, arXiv:1510.04407, Eq. (3.3) |
| (a) one or two squares, any dimension | **corollary of** a known equality and Cauchy-Schwarz | Tóth and Pitrik, arXiv:2605.03022, Eq. (S26c) |
| (a) qubit | **corollary of** a known roof formula and the total spin | Tóth and Pitrik, Theorem S1 |
| (b) one ensemble for all squares | not found for dimension 3 or more. Qubit: corollary, see (d) | none |
| (c) the gap | not found with `R_f(rho)` in it. It is a count on top of (a); the worst case over `rho` is **known in substance** | Jeronimo, Wu, Xu, Prop. 3.5; Lewin (3.3) |
| (d) covariance matrices of preparations of `r` | **known** | Tóth and Pitrik, Theorem S1 (proof); Fialkow and Nie, Theorem 4.7(a) |
| (d) the equality with `1 + 2/(N(1-|r|^2))` | not found as stated, **corollary of** the line above and the total spin | same |
| (e) only squares; the `N = 2` theorem | not found | none |

**Three things to act on**
1. `bosons.md` Theorem 2 (the bound from above by the Fisher information) is weaker than what Tóth and Pitrik's proof gives. See "Fisher" below.
2. The proof of (a) can be got from a printed lemma in three lines. The credit in BOOK.md should say so.
3. Fannes and Vandenplas, Theorem 2, looks like a stronger form of (b). It is about mixed states, and as printed it is false for local dimension 5 or more. Do not cite it as a tool.

## (a) The inequality

**Verdict: not found as stated; short corollary of a printed lemma.**

*Jeronimo, Wu, Xu, arXiv:2608.02590v1 [read, with proof].* Lemma 3.3 (line 1375, "Complex-sphere argmax estimate"): at the product state `u^N` nearest to `Psi`, with overlap `c`,
the partial product over `N-2` particles is `c u^2 + zeta` with `zeta` in `Sym^2(u-perp)`, and `|<v^2, zeta>| <= c/(N-1)` for unit `v` orthogonal to `u`.

*Why it gives the dual form of (a)* **[reader]**. Write `A u = a u + delta` with `delta` orthogonal to `u`, so `|delta|^2 = Var_u(A)`. Count the `N` equal pairs and the `N(N-1)` unequal pairs in `Abar^2`:

    <u^N|Abar^2|Psi>/c  =  a^2 + Var_u(A)/N + ((N-1)/N) <delta^2, zeta>/c .

By the lemma the last term has modulus at most `Var_u(A)/N`. So the real part is at least `a^2` and at most `a^2 + 2 Var_u(A)/N`. This is the whole window of `bosons.md`, both ends.
One-particle operators are exact by the lemma, so `sum Abar_k^2 - Wbar >= 0` follows, and duality in `W` gives the statement at fixed `rho`.
I checked the identity numerically (20 random states, `N = 4`, dimension 3, error `3e-14`; `scratch/prior-08/w4/check.py`).

*The difference.* They state only a two-sided bound with an error, for the two-particle energy without replacement and without a density constraint. They do not have the energy with replacement,
nor an inequality without error, nor a roof. The rotation by `exp(-itA/N)` is a shorter road to the same second-order condition; it is not a different fact.

**Known special case: commuting squares and a real one-particle part.**
Lewin, arXiv:1510.04407v1, Lemma 3.2 (Hoffmann-Ostenhof), Lemma 3.3 and Eq. (3.3) **[read, with proofs]**. Line 378: "We start with the well-known case of a positive-definite / interaction."
Setting: `H_N = sum h_j + (1/(N-1)) sum_{j<k} w(x_j - x_k)`, `w` with nonnegative Fourier transform, `h` real and positivity preserving. Eq. (3.3):

    <H_N>  >=  N E(sqrt(density of Psi)) - N w(0)/(2(N-1))  >=  N e_Hartree - N w(0)/(2(N-1)) .

*Translation* **[reader]**. Such a `w` is a sum of squares of the commuting operators `cos kx`, `sin kx`, and `N w(0)/2` is exactly the energy of the pairs `i = j`. So (3.3) says: with the equal pairs counted, no bosons get
below the Hartree energy, with no error term. That is the dual form of (a) for these `A_k` and `W = -h`.
*How the proof differs.* It completes the square, `Abar^2 >= 2a Abar - a^2`, and then needs the square root of the density as a trial state. This uses the real, positivity-preserving `h`. It does not reach non-commuting `A_k` or complex `h`:
with the three Pauli matrices the linearised operator at `u` is `2 u.sigma - 1`, whose lowest value is `-3`, while the cost is 1.
It does not give the statement at a fixed density *matrix* either, only at a fixed diagonal.
Lewin says of the other case, line 577: "not satisfy the property (i), a completely different approach is necessary." There the literature uses quantum de Finetti theorems, with errors.
The same lemma is in Rougerie, arXiv:2002.02678v2, Lemma 2.6 ("Onsager's inequality"), Eq. (2.10) **[read, with proof]**. He says of the method, line 2141, that it
"is too rough in that it does not really distinguish the bosonic from the “boltzonic” / problem". (a) uses the Bose symmetry, and that is what is new in it.

**A sign that the general case was not known to specialists in 2014.** Nam and Seiringer, arXiv:1402.1153v2, end of Section 2 **[read: that passage]**, about degenerate Hartree minimisers (rotating gases). Lines 477-478: "we cannot / show that HN − N eH is bounded from below uniformly in N". Here `HN` is their `H_N` and `eH` the Hartree energy per particle.
**[reader]** For bounded `w` of positive type, (a) would give `H_N - N e_H >= -N w(0)/(2(N-1))`, with no condition on the minimiser and with magnetic fields allowed. This needs (a) in infinite dimension with an unbounded one-particle operator, which nobody has written out.
I looked through the titles of the papers citing theirs (OpenAlex, about 50) and found none announcing such a bound; I did not open them. If it holds, it is the best application of (a) to show a mathematical physicist. Ask an expert before saying it is new.

**One or two squares.** Tóth and Pitrik, arXiv:2605.03022v3, Eq. (S26c), line 767 **[read]**: the least average of `<h_1>^2 + <h_2>^2` over pure-state decompositions is `<h_1>_rho^2 + <h_2>_rho^2`, in any dimension
(both means can be held constant; Léka and Petz, see `prior-work-A.md`). Then (a) is `<Abar^2> >= <Abar>^2`. So for one or two squares (a) has no content beyond this. The content starts with three squares.

**Qubit.** By Theorem S1 of the same paper (see (d)) the roof is `A(r) + lambda_min(M)(1-|r|^2)`. For bosons the value is `A(r) + tr(MC)` with `C >= 0` and `tr C = 1-|r|^2+2/N`. So (a) follows in one line **[reader]**.

**Statistical mechanics.** Lower bounds by coherent states (Berezin, Lieb) are of another kind. Manai and Warzel, arXiv:2302.00465v4, Eqs. (1.6), (A.5)-(A.7) **[read: statements]**, citing Lieb 1973:
the partition function lies between two classical integrals, one with the lower and one with the upper symbol. The upper symbol of `S_z^2` is `(J+1)(J+3/2) e_z^2 - (J+1)/2`.
So the lower bound on the ground energy is the minimum of the upper symbol. For `J_x^2+J_y^2+J_z^2` this bound is `(J+1)(J+3/2) - 3(J+1)/2 = J(J+1)`, exact. For `J_z^2` alone it is `-(J+1)/2`, below the classical value 0, while (a) gives 0 **[reader]**.
So (a) is not a Berezin-Lieb inequality. No source calls it a known operator inequality.

**Spin systems at fixed density.** Tóth and Pitrik also fix the one-particle density and minimise energies over *separable* states (their Theorems 1 and 3 and Eq. (10), **[read]**). For antiferromagnetic couplings on the complete graph their symmetric separable minimum is `(number of pairs) R_f(rho)`.
They use its violation to detect entanglement. They do not say how far below it bosons can go, except in the opposite sign, see "Fisher".

## (b) One ensemble for all squares

**Verdict: not found** in dimension 3 or more. For a qubit it follows from (d).
In dimension `d` it is (a) plus a separation argument.

**Fannes and Vandenplas, quant-ph/0605216v1 [read, with proof], the nearest in form.** Theorem 2, line 95: "A symmetric state ω on Md (C) ⊗ Md (C) is exchangeable iff", then `omega(B x B) >= 0` for all Hermitian `B`.
Theorem 4, line 405: the distance between the two-site marginals of symmetric `N`-site states and the exchangeable ones is at most `d(d+1)/N`.
- *What it is not.* "Symmetric" there means invariant under permutations, and exchangeable states are mixtures of `sigma x sigma` with `sigma` **mixed**. For mixed `sigma` (b) is empty: take `sigma = rho`. The content of (b) is that the ensemble is pure.
- *It is false as printed for `d >= 5`* **[reader]**. Take the state on `C^5 x C^5` that is diagonal with probabilities proportional to `P`, where the 5 by 5 matrix `P` has 1 on the diagonal, `(sqrt5-1)/2` for neighbours on the 5-cycle and 0 elsewhere.
  `P` is positive semidefinite with nonnegative entries, so `omega(B x B) = sum P_ij B_ii B_jj >= 0` up to scale. If `omega` were a mixture of `sigma x sigma`, `P` would be a mixture of `p p^T` with `p >= 0`.
  But the Horn form (1 on the diagonal, -1 for neighbours, +1 elsewhere) is nonnegative on every `p >= 0` and gives `5 - 5(sqrt5-1) = 10 - 5 sqrt5 = -1.18` on `P`.
  (The copositivity of the Horn form is classical **[recalled, not checked]**; 200000 random `p >= 0` gave no negative value; `scratch/prior-08/w4/check.py`.)
  The gap in the proof is the claim that one can always subtract a positive matrix and arrive at an *invertible* minimiser. No erratum was found.
- Theorem 4 and Theorem 6 there use Theorem 2, so they are not proved in dimension 5 or more by that paper.

*Constrained de Finetti theorems.* Berta, Borderi, Fawzi, Scholz, arXiv:1810.12197, Theorems 2.3, 2.4 (local) **[read: abstract and headings of the statements only]**: mixtures that satisfy given linear constraints exactly, close to the marginal, with an error. Not an inequality and not one-sided.

## (c) The gap

**Verdict: not found in this form.** Once (a) is known it is the count of equal pairs. The worst case over all `rho` is known in substance.
- Jeronimo, Wu, Xu, Prop. 3.5, Eq. (3.17) **[read, with proof]**: `lambda_max(M^[N]) - h(M) <= tau(M)/(N-1)`, `tau(M)` the largest, over `u`, of the projective norm of the part of `M u^2` in `Sym^2(u-perp)`.
  For `M = -sum A_k x A_k + (one-particle terms)` this part is `-sum (delta_k)^2`, so `tau(M) <= max_u sum_k Var_u(A_k)` **[reader]**. Same rate `1/(N-1)`.
  *Difference*: ours has the largest *average* variance over preparations of the given `rho`, theirs the maximum over all `u` and no `rho`. Neither statement names the other.
- Lewin (3.3): in the commuting case, the gap is at most `w(0)/(2(N-1))` per particle. This is ours with the term `-R_f` dropped.
- Not a contradiction anywhere.

## Fisher: a printed bound that is better than `bosons.md`, Theorem 2

Tóth and Pitrik, arXiv:2605.03022v3, Theorem 2, Eq. (6), and its proof in SM4 **[read, with proof]**. Statement: for the ground-state ensemble of the fully connected ferromagnetic model with one observable `h`,
`((N-1)/N) F(rho,h) <= F^(N)(rho,h) <= F(rho,h)`, where `F^(N) = 4(tr(h^2 rho) - C_N)` and `C_N` is the mean of `h x h` over unequal pairs.
Proof of the left side: apply `F <= 4 Var` and monotonicity under the partial trace to `G = h^(1) - (1/(N-1)) sum_{n>=2} h^(n)`.

*Consequence* **[reader]**. That argument uses only permutation invariance, not the ground state. So for every permutation-invariant state with density `rho`

    <Abar^2>_G  <=  tr(A^2 rho) - (1-1/N)^2 F(rho,A)/4 .

`bosons.md` Theorem 2 has `1-2/N` in place of `(1-1/N)^2 = 1-2/N+1/N^2`. The printed argument is better, shorter, needs no nearest condensate, and holds without Bose symmetry.
I tested it on 2000 random states (pure states of `N = 2, 3, 4` bosons, dimension 2 and 3; `scratch/prior-08/w4/check2.py`): no violation.
At a pure `rho` it gives `<A>^2 + 2Var/N - Var/N^2`; the truth is `<A>^2 + Var/N`. So it is not sharp there either.
**Replace Theorem 2 of `bosons.md` by this and credit them.** That the variance roof is `F/4` is Yu, arXiv:1302.5311, as already credited.

## (d) Chords

**The covariance matrices: known.** Two sources give it, one for the qubit and one for every sphere.
1. *Tóth and Pitrik, arXiv:2605.03022v3, Theorem S1 with proof* **[read]**. For a qubit and `f = sum (a_l + b_l.n)^2`, `M = sum b_l b_l^T`: the least and largest averages over preparations are `A(r) + lambda_min(M)(1-|r|^2)` and `A(r) + lambda_max(M)(1-|r|^2)`.
   The proof takes the covariance matrix `K`, which (line 710) "satisfies K ≥ 0 and Tr K = 1 − |⃗r|2", and (line 723) "bounds are attained by a two-state decomposition along / an eigenvector".
   This is the "Consequence" in BOOK.md, with the same proof. They state that `K` satisfies the two conditions and use the extreme chords; they do not state that every such `K` occurs.
   BOOK.md credits quant-ph/0203087, Theorem 1, for the roof formula. That credit stands; add this one.
2. *Fialkow and Nie, arXiv:0908.3230v2, Theorem 4.7(a) with proof* **[read]**. Lines 1186-1187: "Suppose q(x) is quadratic and S(q) is compact and nonempty. / (a) y ∈ Mn,2 has a representing measure supported in E(q) if and only if", then `M_1(y) >= 0` and `L_y(q) = 0`.
   Here `y` is a list of moments up to degree two in `n` variables and `E(q)` is the zero set of `q`.
   *Why it gives ours*: take `q = 1-|x|^2`. Then `M_1(y) = [[1, r^T],[r, T]] >= 0` says `T - r r^T >= 0`, and `L_y(q) = 0` says `tr T = 1`. With `P = T - r r^T` this is exactly the statement, on the sphere in **every** dimension, with at most `n+1` points.
   So "exactly the `P >= 0` with trace `1-|r|^2`" is a known theorem, more general than ours. The dimension is that of the sphere, not of the Hilbert space.
   Its engine is Sturm and Zhang, "On cones of nonnegative quadratic functions", report 2001-26, Corollary 4 **[read, with proof]** (local, line 1055): if `X >= 0` has rank `r` and `G.X >= 0`, then `X = sum p_i p_i^T` with `p_i^T G p_i = G.X/r` for all `i`. This turns "recalled, not checked" in `ensemble.md` into a checked reference.
3. *The same fact as separability of two symmetric qubits.* Usha Devi, Uma, Prabhu, Rajagopal, quant-ph/0601035v4, Lemma and Theorem **[read, with proofs]**: with `T_ij = <sigma_i x sigma_j>` and `s` the Bloch vector, `tr T = 1`, a symmetric two-qubit state is separable if and only if `C = T - s s^T >= 0`.
   A separable symmetric state is a mixture of `Psi x Psi`, so its `T - s s^T` is the covariance matrix of a preparation **[reader]**. This is consequence 4 of `ensemble.md`; credit this paper there next to Tóth and Gühne.

**The equality with the factor `1 + 2/(N(1-|r|^2))`: not found as stated, an easy corollary.** The covariance matrix `C` of the averaged Pauli matrices is `>= 0` with trace `1-|r|^2+2/N`, by the total spin.
Multiply it by `(1-|r|^2)/tr C` and apply 1 or 2.
- *Nearest*: Usha Devi et al., Eq. (25) **[read]**: the collective covariance matrix is `(N/4)(I - s s^T + (N-1)(T - s s^T))`. All the ingredients are there; they use them only to detect entanglement.
- Moroder, Keyl, Lütkenhaus, arXiv:0803.1873v1, Theorems 4.1, 4.2 and Eq. (18) **[read, with proofs]**: which first and second spin moments a spin `j` can have, squeezed between the separable set and a larger set given by the variance condition `v - u^2 + (1-v)/(2j) >= 0` in every direction. Both sets converge as `j` grows. The rescaling to one ensemble is not there.
- *What is ours* is the proof by the product of the chord segments and the reading "one ensemble, all variances in one ratio". I found no source using Euclid's theorem here, but I did not search for this beyond the queries below.

## (e) Only squares

**Verdict: not found**, neither the theorem nor its failure for `|x|` or `x^4`, nor the `N = 2` theorem for `phi` and `phi''` convex.
- Searches in the vocabulary of operator Jensen inequalities, coherent states and collective spin gave only Jensen for one operator, `<phi(A)> >= phi(<A>)`, and operator convexity. Neither compares several non-commuting `A_k` with product states.
- Manai and Warzel, Theorems 2.3-2.5 **[read: statements only, not in detail]**, give the ground energy of mean-field spin Hamiltonians to order one, for smooth symbols. In principle the order-one term decides the sign for each fixed smooth `phi`. They do not ask the question. **[reader]**
- This is the weakest search of the five: the statement has no standard name. Treat "not found" with that in mind.

## Suggested changes to BOOK.md, "Two urns"

1. *Known*: "The nearest condensate and its second-order condition are Lemma 3.3 of Jeronimo, Wu and Xu; the inequality follows from it by counting equal pairs. For commuting squares and real one-particle terms it is the classical mean-field bound (Lewin 1510.04407, Eq. (3.3); Onsager's lemma). We did not find the general inequality in print."
2. *Chords*: the consequence is known: Fialkow and Nie, Theorem 4.7(a), on every sphere; Tóth and Pitrik, Theorem S1, for the roof.
3. *Only squares*, *One ensemble*: "not found in a short search". Do not write "new".
4. `bosons.md` Theorem 2: replace as above.

## Searches

About 20 web searches and 15 OpenAlex queries. Topics: Hartree energy as a lower bound; positive-definite interactions; rotating bosons and degenerate minimisers; product-state bounds on the symmetric space; collective spin and coherent states; Berezin-Lieb and symbols of `S_z^2`;
rank-one decompositions; degree-two moment problems on spheres; covariance matrices of qubit ensembles; de Finetti with exact marginals; Jensen inequalities for collective spin; errata to Fannes and Vandenplas.
Citing papers looked through by title: Nam-Seiringer 2014, Lewin 2015, Usha Devi et al. 2006 (this one and the related PRL 98, 060501), Fialkow-Nie.
Gittsovich, Gühne, Hyllus, Eisert, arXiv:0803.0757: opened, searched for the qubit case only; it treats covariance matrices of states (Prop. II.5), nothing on the set over ensembles in the passages read.
The arXiv search interface refused most queries (rate limit), so arXiv was searched through the other two.
Not searched, although named in the task: Reznick; Doherty and Wehner and Fang and Fawzi were not reopened for the direction of their bounds; Banach 1938 and real Waring decompositions; Huang and Palomar; Ai, Huang and Zhang; Kitagawa and Ueda; Wang and Sanders; Hall-Post bounds in few-body physics (only a search extract seen).

## Needs a library copy

- E. H. Lieb, "The classical limit of quantum spin systems", Commun. Math. Phys. 31 (1973) 327-340, doi:10.1007/BF01646493. Project Euclid and another host returned web pages instead of the PDF. Look at the table of symbols and at the ground-state remarks: is there an inequality for a single square without error?
- F. Trimborn, R. F. Werner, D. Witthaut, "Quantum de Finetti theorems and mean-field theory from quantum phase space representations", J. Phys. A 49 (2016) 135302, doi:10.1088/1751-8113/49/13/135302. No arXiv copy found. Look for bounds on the ground energy, one-sided or with explicit `1/N`.
- The journal version of Fannes and Vandenplas (J. Phys. A, 2006; volume and pages not checked): does Theorem 2 still stand there without a bound on the dimension?

## New directories in `refs/` (not yet in `refs/README.md`)

`fannes-2006-finite-size-mean-field-quant-ph-0605216`, `ushadevi-2006-entangled-symmetric-qubits-quant-ph-0601035`, `gittsovich-2008-covariance-matrix-criterion-0803.0757`,
`sturm-2001-cones-nonnegative-quadratic` (Optimization Online copy), `fialkow-2009-positivity-riesz-functionals-0908.3230`, `lewin-2015-mean-field-bose-review-1510.04407`,
`rougerie-2020-scaling-limits-bosonic-2002.02678`, `manai-2023-spectral-gap-mean-field-2302.00465`, `moroder-2008-truncated-su2-moment-0803.1873`, `gerken-2026-spin-coherent-eigenstates-2612.27165` (not relevant, only skimmed).
Already local and used: `toth-2026-qfi-separable-energy-minima-2605.03022`, `jeronimo-2026-argmax-definetti-2608.02590`, `nam-2014-collective-excitations-1402.1153`, `toth-2009-separability-symmetric-0908.3679`, `berta-2018-constrained-bilinear-sdp-1810.12197`.
