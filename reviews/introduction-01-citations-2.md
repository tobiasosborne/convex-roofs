# Review: citations added by commit cfeff42, second pass (the part the first review did not reach)

Reviewer: Muse (muse-wonder-full-1.0), independent of the Opus authors. Date:
2026-12-13. Scope: every citation added or changed by cfeff42 that
[reviews/introduction-01-citations.md](/home/tobiasosborne/Projects/convex-roofs/reviews/introduction-01-citations.md)
listed under "Not reached", checked against `refs/<folder>/paper.txt`
(and `paper.pdf` where the extraction is unclear), at the text as corrected
by f4b9ecf. Journal details checked against the first page of the local
copy or a public title search (arXiv journal reference, publisher or
Crossref record found by title). Grading test:
`explore/prior-art/LEDGER.md` sections 4 and 6. What the first review
verified is not rechecked, except where this file says so.

Verdict: FIX NEEDED

One wrong equation number (Shirokov, in two files), one formula credited to
a lemma that does not contain it (Christandl-Schuch-Winter), one hypothesis
dropped in the statement of a derivation whose conclusion is right
(Toth-Pitrik, see the derivation section), and one unqualified "first".
Nothing found needs a statement, proof or status to change. In particular
no changed passage was found that claims more for this project than LEDGER
sections 4 and 6 allow, apart from the "first" of N4, which credits another
paper, not this project.

## Mismatches

| # | File and line | What our text says | What the source says (location) | Smallest correction |
|---|---|---|---|---|
| N1a | [overview.tex](/home/tobiasosborne/Projects/convex-roofs/overview/overview.tex:305) lines 304 to 305 | "the roof as an infimum over all probability measures with barycentre rho is Shirokov's mu-convex hull, Sec. 2.2, Eq. (3)" | Shirokov, `refs/shirokov-2008-space-of-quantum-states-0804.1515/paper.txt`: Eq. (3) defines the mu-convex hull of a function on all states, the infimum over measures on S(H) with barycentre rho. The roof, over measures supported by pure states, is the mu-convex roof of Sec. 2.3, Eq. (10). The first review noted the distinction and found the right number in the nodes; this paragraph, also added by cfeff42, has the wrong one. | Write "Shirokov's mu-convex roof, Sec. 2.3, Eq. (10)", as in [fd-ensembles.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/fd-ensembles.tex:233). |
| N1b | [summary.tex](/home/tobiasosborne/Projects/convex-roofs/summary/summary.tex:562) line 562 | "The roof as an infimum over all probability measures with barycentre rho: Shirokov (2010), Sec. 2.2, Eq. (3)." | Same source and places as N1a. | Same correction as N1a. |
| N2 | [mc-bosons.md](/home/tobiasosborne/Projects/convex-roofs/nodes/mc-bosons.md:69) line 69, last sentence (added by cfeff42) | "Christandl, Schuch and Winter (arXiv:0910.4151), Lemma 8, Eqs. (12) to (13), relax the many-copy purity to mixtures integral mu(alpha) |alpha><alpha| tensor |alpha><alpha| d alpha and note that every separable state on the symmetric square takes this form." | `refs/christandl-2009-antisymmetric-0910.4151/paper.txt`, Lemma 8: Eq. (13) writes the relaxed state as a sum over Young diagram labels of tensor products of states rho_y proportional to projectors onto irreducible subspaces, separable across the AnBn : A'nB'n cut. No integral over one pure state alpha, and no statement about separable states on a symmetric square, occurs in Lemma 8 or elsewhere in the paper (word search: "mixture" occurs once, in an unrelated continuity proof). The integral form is true mathematics for separable states supported on a symmetric square, but it is not what this lemma says. The first review excluded this sentence as predating cfeff42; the diff shows it was added by cfeff42, so it is graded here. The looser sentence in [manycopy/paper.md](/home/tobiasosborne/Projects/convex-roofs/manycopy/paper.md:1363) was passed by the first review; aligning both to Eq. (13) would be safer. | Replace the integral by the Eq. (13) description: "relax the purity to the states of Eq. (13), sums over Young labels of products of irrep projectors, separable across the doubled cut", and delete the sentence about every separable state on the symmetric square, or mark it as this node's own observation without the Lemma 8 citation. |
| N3a | [nv-novelty.md](/home/tobiasosborne/Projects/convex-roofs/nodes/nv-novelty.md:56) line 56 | "The argument of Eqs. (S67) to (S73) uses only that the N-particle state is permutation invariant with marginal varrho." | Toth-Pitrik, `refs/toth-2026-qfi-separable-energy-minima-2605.03022/paper.txt`, SM4: the equality in Eq. (S72) with CN(varrho) on the right "follows because omega_N minimizes the energy among states with the same single-particle marginal varrho" (text after Eq. (S72)). For a general permutation-invariant state the same computation gives its own pair correlation in place of CN(varrho). The conclusion for every varrho is still right, by the maximiser step proved in the derivation section below. | Add the missing step, in both places: "applied not to their ground state but to a permutation-invariant maximiser of the mean pair correlation over DN(varrho) (a maximiser exists, and symmetrisation does not change the objective or the marginal)". |
| N3b | [rf-fisher.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/rf-fisher.tex:454) lines 453 to 455 | "the argument of SM4, Eqs. (S67) to (S73), uses only a permutation-invariant state with marginal rho (our reading, ...)" | Same source and place as N3a. The passage is marked as our reading, which is honest, but the hypothesis as stated is still one step short. | Same added clause as N3a. |
| N4 | [rf-duality.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/rf-duality.tex:483) lines 482 to 484 | "Holevo and Shirokov (2026, arXiv:2608.27363), Prop. 3 with Eq. (13), refuted this ambient assertion first, for the entanglement of formation itself" | The proposition and equation are as cited (checked below). The word "first" is a priority claim for Holevo-Shirokov over every earlier reader of Uhlmann's Eq. (35). The search behind it was partial, and LEDGER section 6 sets "as far as I could find" as the strongest honest wording. Every other added "not found" in the commit carries that qualifier; this one does not. | Delete "first", or write "refuted this ambient assertion, for the entanglement of formation itself; no earlier refutation was found in the partial search". |

Notes. N1 and N2 are the same pattern as the first review's M5 and M1
respectively: a right source at a wrong number, and a short gloss that
credits a source with a form it does not state. N3 is not a wrong
conclusion; it is a derivation stated with one hypothesis missing, in a
bullet that is otherwise correctly marked "[Derived here, not reviewed]".
No bare priority claim for this project was found: every added "not found"
is scoped to the sources read or to a named partial search, as LEDGER
sections 4 and 6 require. No added line contains an em dash (checked on
the full diff).

One open flag can now be closed, though no text is wrong: Borsoni 2025
does not state a dual. Remark 1.8 of
`refs/borsoni-2025-metric-convex-extensions-ot-2512.01722/paper.txt` says
a Fenchel-Moreau argument "can provide a dual formulation" and "We did not
investigate further this duality in this work." The sentence "Whether it
states the dual was not checked here" in
[nv-novelty.md](/home/tobiasosborne/Projects/convex-roofs/nodes/nv-novelty.md)
and in [refs/README.md](/home/tobiasosborne/Projects/convex-roofs/refs/README.md)
may be replaced by that remark whenever a worker next touches them.

## The one derivation (Toth-Pitrik Eqs. (S67) to (S73) for every state)

The claim, [nv-novelty.md](/home/tobiasosborne/Projects/convex-roofs/nodes/nv-novelty.md:56)
line 56, marked "[Derived here, not reviewed]": the argument of
Toth-Pitrik (arXiv:2605.03022) Eqs. (S67) to (S73) needs only a
permutation-invariant state, and so gives, for every rho,
L_N^pol(Var(A); rho) at least (1 - 1/N) F_Q/4, with gap constant F_Q/(4N)
in place of `rf-fisher`'s t/(N-1).

Verdict on the mathematics: the conclusion is right. The hypothesis as
stated is one step short (mismatch N3). Exactly what the argument uses,
step by step, in
`refs/toth-2026-qfi-separable-energy-minima-2605.03022/paper.txt` SM4:

1. The set DN(varrho) of Eq. (S63) (defined in the text after Eq. (S48)):
   all N-particle states with prescribed single-particle reduced state
   varrho, and CN(varrho), the largest mean pair correlation
   (1/(N(N-1))) sum over m not equal n of <h^(m) h^(n)> over that set.
   Finite dimension is used here: DN(varrho) is compact, so the maximum
   is attained. The paper states its Theorem S2 for h of any dimension;
   nothing in SM4 needs qubits.
2. A state omega attaining CN(varrho). This is the step the paper buys
   with physics and the worker's sentence drops. In the paper omega_N is
   the zero-temperature ground state, Eq. (S64), of their complete-graph
   Hamiltonian with the ferromagnetic sign (L = 1, J1 = -J < 0, before
   Eq. (5)). A global energy minimiser also minimises the energy among
   states with its own marginal; at fixed marginal the energy is affine
   and decreasing in the pair correlation, so omega_N attains
   CN(varrho) for its own varrho. That gives the result only for
   marginals of ground states of that model (the first review's M1).
   For a general varrho the same step is available without any
   Hamiltonian: take a maximiser of the pair correlation over
   DN(varrho), then average it over all permutations. The objective of
   Eq. (S63) and the marginal condition are permutation-invariant, so
   the averaged state is permutation-invariant, still in DN(varrho),
   and still attains CN(varrho). No separability, no bosonic support,
   no ground state and no sign condition are needed for this step.
3. Permutation invariance, used three times: every one-particle marginal
   of omega is varrho, so the mean of G = h^(1) - (1/(N-1)) sum from
   n=2 to N of h^(n), Eq. (S67), is zero; every pair correlation is the
   same number, CN(varrho) by step 2; and expanding G^2 then gives
   <G^2> = (N/(N-1)) [<h^2>_varrho - CN(varrho)], Eq. (S72). The
   expansion was recomputed here: the coefficients of <h^2> and of the
   common pair correlation are N/(N-1) and -N/(N-1) respectively.
4. The factorisation of Eq. (S69) and the partial trace, Eq. (S70): the
   unitary e^{-i theta G} splits as e^{-i theta h} on particle 1 times
   a unitary on the rest, and the partial trace over the rest is
   unchanged by that second unitary. Hence the first particle of
   omega(theta) is exactly varrho(theta) = e^{-i theta h} varrho
   e^{i theta h}. This holds for every omega, with no invariance at all.
5. Two standard facts about the quantum Fisher information of a unitary
   family, Eq. (S71): monotonicity under the partial trace, applied to
   step 4, and F_Q at most four times the variance of the generator,
   applied with steps 3. Together:
   F_Q[varrho, h] at most (4N/(N-1)) [<h^2>_varrho - CN(varrho)],
   which is Eq. (S73).

Rearranging step 5 against the definition in Eq. (S62),
F_Q^(N) = 4[<h^2> - CN(varrho)], gives F_Q^(N) at least ((N-1)/N) F_Q
for every varrho and every Hermitian single-particle h in finite
dimension, at every N at least 2. That is the lower half of their
Eq. (6) without the ground-state restriction. The bosonic form in the
bullet follows because bosonic states with marginal rho form a subset
of DN(rho): replacing CN by the largest pair correlation over that
subset can only raise <h^2> - C, so the bosonic level of the variance
cost is at least F_Q^(N)/4, hence at least (1 - 1/N) F_Q/4. In the
notation of [rf-fisher.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/rf-fisher.tex:264),
where the full F_Q(rho, A) also contains the transitions out of the
support V, the bound as written is the weaker of the two forms and so
also holds: apply the argument with h = A_V on V and add Tr(rho Lambda),
which is at least (1 - 1/N) Tr(rho Lambda).

The side remark is also right: neither constant is smaller in every case.
For a pure rho with A_V = 0 but a nonzero block of A out of V, t = 0 while
F_Q/4 = Var_rho(A) > 0, so t/(N-1) is smaller; for rho = I/2 and A = Z,
F_Q = 0 while t = 1, so F_Q/(4N) is smaller.

So the derivation may be promoted from "derived, not reviewed" to
"derived, reviewed here", once the maximiser step of item 2 is written
into the two sentences of N3. Nothing in `rf-fisher` changes, as the
bullet already says: the node's own constant is sometimes better, and
the strictness statements are untouched. What the argument does not give
is the monotone chain of Eq. (S77) or the limit of Eq. (S75) for every
varrho at the bosonic level; (S77) in the paper is a statement about
CN(varrho) over the full DN(varrho), and the bullet does not claim more.

## Citations checked and found right

Each entry: files where the added passage was read; source; place verified
in `refs/<folder>/paper.txt`. "Journal" means volume, pages and year were
also checked (first page of the local copy, arXiv journal reference, or a
publisher or Crossref record found by public title search).

- Audenaert-Verstraete-De Moor, arXiv:quant-ph/0006128. Files:
  algorithm/summary.md, nodes/al-fast.md, nodes/al-simplex.md. Verified:
  abstract, a function "to be minimized over the manifold of unitary
  matrices" with a minimisation algorithm; Eq. (7), the minimum over
  T, K of the sum of G, with T an R by K matrix with T T-dagger = I
  (the rectangular isometry of al-simplex, enlarged to square unitary T
  in the text after Eq. (7)); Eq. (8), the definition of G; Lemma 2, the
  gradient of g(T) used for the geodesic search on the unitary manifold.
  The first review had only spot-checked that these numbers exist; the
  content matches the three glosses.
- Rothlisberger-Lehmann-Loss, arXiv:0905.3106. Files:
  algorithm/summary.md, nodes/al-fast.md, nodes/al-simplex.md. Verified:
  Sec. II, Eq. (8), M(rho) = min over k at least r of inf over
  U in St(k, r) of h(U); the text at Eq. (8), "already k = rank rho + 4
  yields very accurate results in all tests we have performed", as
  al-fast reports. Journal, in refs/README.md only: Phys. Rev. A 80,
  042301 (2009), the arXiv journal reference, as the README labels it.
- Zhu-Zhang-An-Zeng, arXiv:2406.19683. Files: algorithm/summary.md,
  nodes/al-fast.md, nodes/al-simplex.md. Verified: abstract,
  "reformulated as an optimization problem over a Stiefel manifold,
  which can be further unconstrained through polar projection", word for
  word the basis of all three glosses, each of which cites the abstract.
  The polar projection formula is their Eq. (4).
- Chen-Albeverio-Fei, arXiv:quant-ph/0511155. Files:
  algorithm/summary.md (two passages), nodes/al-lower.md. Verified: the
  Theorem, Eq. (6), E(rho) at least co[R(Lambda)] for every bipartite
  state, with Lambda = max of the trace norms of the partial transpose
  and of the realignment, Eq. (7) and proof at Eqs. (10) to (11); the
  gamma function of al-lower is their gamma(Lambda) at Eq. (12).
  al-lower's caveat is also right: the explicit branch of Eq. (12) is
  stated in the paper for m = 2, 3, with "strong evidence" for general
  m. Journal: Phys. Rev. Lett. 95, 210501 (2005), the arXiv journal
  reference, confirmed by title search.
- Shor, arXiv:quant-ph/0305035; Matsumoto-Shimono-Winter,
  arXiv:quant-ph/0206148; Hastings, arXiv:0809.3972. Files:
  manycopy/paper.md, nodes/mc-ladder.md, nodes/mc-meanfield.md (added
  lines). Verified: Shor Theorem 1, the four equivalent additivities,
  items (i) to (iv) as numbered in our text; Matsumoto-Shimono-Winter
  Theorem 1, Eq. (7), C(T) = sup over states on K of
  S(Tr_H1 rho) - Ef(rho), a channel capacity as an entropy minus a
  formation, with the ensemble correspondence in its proof; Hastings
  Theorem 1 with Eq. (8), a random channel pair whose joint least
  output entropy is strictly below the sum. The ledger sentence of
  manycopy/paper.md states no more than these.
- Pomeransky, arXiv:quant-ph/0305056. Files: manycopy/paper.md,
  nodes/mc-ladder.md (added lines). Verified: Eq. (6), the conjugate
  E*(H) as a maximum over all states; Eq. (7), the same maximum over
  pure states only; Eq. (9), the double conjugate returning EF;
  Eqs. (33) to (34), additivity at the product of the two marginals
  implies strong superadditivity at the joint state; Eq. (46), the
  optimal H of product form H1 tensor I + I tensor H2 on the product
  support.
- Vidal-Dur-Cirac, arXiv:quant-ph/0112131. Files: nodes/mc-ladder.md,
  nodes/rb-formation.md (added lines). Verified: Example 1 with
  Eq. (7), the subspace spanned by |00> and |11>; the Theorem,
  Eq. (12), additivity with every companion when the partial trace on
  V is entanglement-breaking (the condition stated before the theorem);
  Eq. (16), the per-vector strong inequality, and Eq. (19), its
  averaging. The mc-ladder shorthand "the support condition and the
  averaging proof" for Eqs. (16) and (19) is loose but not wrong: the
  condition itself is the sentence before the theorem, and Eq. (16) is
  the inequality that condition is used to prove.
- Synak-Radtke-Horodecki, arXiv:quant-ph/0507126. Files:
  nodes/rf-continuity.tex, nodes/mc-ladder.md, nodes/nv-novelty.md
  (added passages). Verified: Proposition 4, a subextensive and
  asymptotically continuous f has an asymptotically continuous roof;
  Eq. (66), the modulus K sqrt(2 epsilon) log dX + O(sqrt(2 epsilon))
  with epsilon = ||rho - sigma||_1 as rf-continuity writes it, proved
  through purifications of the two states at maximal fidelity,
  Eqs. (62) to (65); Sec. VII B, Eqs. (71) to (73), the application to
  the entanglement of formation. "Subextensive" is their word.
- Nielsen, arXiv:quant-ph/9908086. Files: nodes/rf-continuity.tex,
  nodes/nv-novelty.md (added passages). Verified: Eq. (11),
  E(rho) = S(AR') - S(R') for a measurement on the purifying system,
  and the proof of the continuity bound Eq. (18) through purifications
  chosen by Uhlmann's theorem, which is the one-preparation-for-both
  mechanism our text credits to him, for the entanglement of formation.
  Journal, in refs/README.md: Phys. Rev. A 61, 064301 (2000), the arXiv
  journal reference.
- Koashi-Winter, arXiv:quant-ph/0310037. Files: nodes/mc-ladder.md,
  nodes/nv-novelty.md (added lines). Verified: Theorem 1, Eqs. (2) to
  (3), Ef(rho_AB) + I-left(rho_AB') = S(rho_A) for B-complementary
  states, and the n-copy step in the proof after Eq. (5), as the
  sh-reference row of nv-novelty describes.
- The five 2026 preprints of manycopy/paper.md, cited there from their
  abstracts only and marked "not used above". Verified against the
  abstract on the first page of each local copy: Salek-Negari-Smith-
  Eisert-Leung, arXiv:2610.06758, E_F^phys(tau^{tensor m}) =
  ceil(m/2) log 2 for a two-mode fermionic Gaussian state under parity
  superselection, so the two-copy formation equals the one-copy value
  as stated; Adesso, arXiv:2608.01909, formation additive on arbitrary
  tensor products of two-mode Gaussian states; Adesso,
  arXiv:2611.37222, fermionic Gaussian states (our text claims nothing
  more); Zhen-Zhu-Chen-Wang, arXiv:2608.31081, deterministic
  minimum-output-entropy nonadditivity, and arXiv:2609.18747, the
  Renyi versions at all nonnegative orders simultaneously.
- Matsumoto-Yura and Shimono appear in added manycopy lines only
  through results the nodes already carried; the folders
  `matsumoto-2003-antisymmetric-quant-ph-0306009` and
  `shimono-2003-additivity-two-antisymmetric-quant-ph-0301011` exist
  and their titles match the refs/README.md rows (see the sample
  below). Their theorem numbers were not part of the added text.
- Holevo-Shirokov, arXiv:2608.27363 (A. S. Holevo and M. E. Shirokov,
  as on the first page of the local copy). Files:
  nodes/rf-duality.tex, nodes/rf-continuity.tex, nodes/nv-novelty.md.
  Verified: Theorem 1, the equivalence of the one-sided bound
  EF(rho) - EF(sigma) at most C ||rho - sigma||_1 on every subspace H0
  containing the support and a supporting functional there with
  spectral width D(Lambda) at most C; Lemma 8, such a functional on the
  support with D(Lambda_rho) at most (C - EF(rho))/lambda_min^rho when
  the pure-state entropy on the support is at most C, which is the
  width argument the derived item 7 of nv-novelty imitates for a
  general cost (it is marked as derived there, and the imitation is
  arithmetically right); Proposition 3 with Eq. (13), no supporting
  functional at (1/2)|Phi+><Phi+| + (1/2)|01><01|; Lemma 4, Eq. (16),
  with Lemma 5 and Eq. (18), the difference of formations along their
  segment is kappa sqrt(2t) + O(t) at trace distance of order t, which
  is the sharpness of the exponent 1/2 that rf-continuity cites. All
  three results are stated for EF only, as our texts say.
- Uhlmann 1998, arXiv:quant-ph/9704017. Files: nodes/rf-duality.tex,
  nodes/nv-novelty.md item 8, overview/overview.tex bibitem b6.
  Verified: Lemma 1, every omega admits an optimal decomposition with
  at least rank(omega) and at most rank(omega)^2 pure states, by
  Caratheodory, for his subalgebra entropy roof; the introduction says
  the convex-analysis lemmata 1, 2, 3 depart from the maximal
  commutative restriction, which is what nv-novelty paraphrases as
  holding for a general unital subalgebra. Journal: Open Syst. Inf.
  Dyn. 5, 209-228 (1998), as in b6.
- Uhlmann 2000, arXiv:quant-ph/9909060. Files: nodes/rf-flat.tex,
  nodes/nv-novelty.md. Verified: Eq. (7), the concurrence as
  max{0, lambda_1 - sum of the rest}; Theorem 1, Eq. (11), the
  Theta-concurrence as the minimum, and the Theta-fidelity as the
  maximum, of the mean of |<phi|Theta|phi>|, with the text "a convex
  roof for every conjugation Theta in every finite dimensional Hilbert
  space"; Corollary 4, the convex foliation on whose leaves the
  Theta-concurrence is constant, with the consequence drawn after it
  for compositions; Eqs. (32) to (33), f_HW and the map to
  f_HW(C_Theta(rho)), "a convex roof for every conjugation in every
  Hilbert space", quoted word for word. Journal, in refs/README.md:
  Phys. Rev. A 62, 032307 (2000), the arXiv journal reference.
- Uhlmann 2010, arXiv:1108.3218. Files: overview/overview.tex,
  summary/summary.tex, nodes/rb-closed.md, nodes/rf-flat.tex (added
  lines). Verified: Definition 3.2, g-cup the largest convex extension
  of g from the pure states; Proposition 3.5, under compactness and
  continuity g-cup and g-cap are roofs, the least and greatest roof
  extensions; Example 2.1, Eqs. (6) to (10), the bundle of parallel
  chords on the Bloch ball and the entropy of the diagonal as its roof
  for the diagonal channel, exactly as rb-closed states; Definition
  2.1b with Eq. (5), flat roof points; Proposition 4.1, Eq. (52), the
  roof value max{0, lambda_1 - sum of the rest} for a Hermitian
  antilinear map. Journal: Entropy 12, 1799-1832 (2010), printed on
  the first page of the local copy.
- Borsoni, arXiv:2512.01722. Files: nodes/nv-novelty.md item 7,
  refs/README.md. Verified: Definition 1.2, Eq. (1.4), the maximal
  convex extension, called convex roof there, as the infimum of the
  mean of g over measures on the extreme points with resultant
  (barycentre) x; the abstract, a two-way correspondence between
  convex extensions and Kantorovich optimal transport formulations.
  On the dual, see the note after the mismatch table: Remark 1.8
  leaves it uninvestigated, so our text credits the paper with
  nothing too much.
- Navascues-Owari-Plenio, arXiv:0906.2731. Files:
  nodes/bo-lastparticle.tex, nodes/nv-novelty.md. Verified: Theorem 2
  with Eq. (6), the bound d/(N+d), and Eq. (7), the separable operator
  built as a convex combination of the state itself and its reduced
  state tensored with the identity, which is the shifted-mean
  approximant our text names, in the separability setting.
- Chiribella, arXiv:1010.1875, as cited around the added bo-lastparticle
  passage: Theorem 3, Eq. (13), the finite de Finetti bound
  4(1 - ...) at most 2kd/M in the form the node quotes. The sentence
  "first derived by Chiribella" reports Lewin-Nam-Rougerie's own note
  and predates cfeff42; it was not regraded.
- Wang-Molmer, arXiv:quant-ph/0106145. Files: nodes/bo-gap.tex,
  nodes/rb-bosons.md. Verified in paper.pdf (the two-column extraction
  splits the display): Eq. (10) contains, for a permutation-symmetric
  state, <sigma_1^alpha sigma_2^alpha> = (4<S_alpha^2> - N)/(N(N-1))
  with S_alpha the collective spin of their Eq. (6), which is the
  identity (sum of Z)^2 = NI + N(N-1) H_N of bo-gap in that form.
- Olshanski, arXiv:1302.7116. Files: nodes/sy-count.tex,
  nodes/nv-novelty.md. Verified: Corollary 3.2, the corner-eigenvalue
  map projects the orbital measure onto the Gelfand-Tsetlin polytope
  with image the Lebesgue measure times the stated constant
  (the introduction calls it the uniform, normalised Lebesgue measure);
  Theorem 3.3 with the case K = 1, the density of one diagonal entry
  is the B-spline of his Eq. (1); X^0(N) is defined as the strictly
  increasing N-tuples, which is the distinct-eigenvalues assumption
  sy-count records.
- Cantarella-Shonkwiler, arXiv:1310.5924. Files: nodes/sy-count.tex.
  Verified: Proposition 18, a polygon is sampled from the standard
  measure exactly when its diagonal lengths are uniform on the fan
  polytope and its dihedral angles independent and uniform. The node
  states this and honestly adds that whether its conditional law is
  their standard measure was not checked. Journal, on the first page
  of the local copy: Ann. Appl. Probab. 26, 549-596 (2016), two
  authors as cited.
- Sanyal-Sottile-Sturmfels, arXiv:0911.5436, the one item the first
  review spot-checked but the added rb-toeplitz sentence goes one
  step further. Files: nodes/rb-toeplitz.md, rebit/paper.md. Verified:
  Corollary 5.4 with its proof, the faces of the universal
  Caratheodory orbitope in inclusion-preserving correspondence with
  sets of at most d points on the circle, each face spanned by the
  curve points at the zeros of a nonnegative Laurent polynomial. That
  is "identifies the proper faces through their circle points".
- Eckert-Schliemann-Brus-Lewenstein, arXiv:quant-ph/0203060;
  Tura et al., arXiv:1203.3711; Toth-Guhne, arXiv:0812.4453. Files:
  nodes/qb-moments.md, nodes/rb-beyond.md, rebit/paper.md. These were
  listed as checked by the first review; re-verified here at the
  numbers because the brief named them again: Eckert et al. Theorem
  6.2, a PPT bosonic state on the symmetric N-qubit space with
  rank at most N for N > 3 (and the N = 3 case proved first in its
  proof) is separable; Tura et al., title and abstract, entangled
  symmetric states with all partial transpositions positive, four
  qubits in the body as cited through Bohnet-Waldraff et al. 2017
  Sec. V; Toth-Guhne, the closing passage on fully PPT states defining
  the PPT symmetric extension. Journal for Toth-Guhne: Phys. Rev.
  Lett. 102, 170503 (2009), as in the first review.
- Yu, arXiv:1302.5311. Files: nodes/rb-closed.md, nodes/rf-fisher.tex.
  Verified: Eq. (1), the quantum Fisher information I_rho(H) with the
  text after it, one quarter of it a metric-adjusted skew information
  generalising Wigner-Yanase (rf-fisher's "only as a relative" is
  fair); Eq. (4), the minimum averaged variance over ensembles equals
  F_rho(H)/4, the general variance roof rb-closed cites.
- Eisert-Brandao-Audenaert, arXiv:quant-ph/0607167, and
  Guhne-Reimpell-Werner, arXiv:quant-ph/0607163, at the equation
  numbers the added overview and summary paragraphs add to those of
  the first review. Verified: EBA Eq. (25), the conjugate function
  f*(X) = sup over states of Tr(rho X) - f(rho); Eq. (30), the bound
  Emin at least sum ci alphai - f*(X); Eq. (37), the Schmidt form in
  Example 3, as al-noise states. GRW Eq. (5), the Legendre transform
  definition; Eq. (7), the roof; Eq. (8), the transform reduced to
  pure states, with the sentence after it saying the variation need
  only run over pure states. The overview phrase "the Legendre
  transform over pure states, Eqs. (7) and (8)" is right for the pair.
- Audenaert 2004 Theorem 1, Oberman-Silvestre and the rest of the
  Sanyal items were verified by the first review and are not repeated
  here, except the journal line of Oberman-Silvestre in the next entry.
- Overview bibliography, entries not covered by the first review,
  checked by public title search (no local folders exist for these):
  b1 Bennett-DiVincenzo-Smolin-Wootters, Phys. Rev. A 54, 3824-3851
  (1996), confirmed; b2 Bennett-Bernstein-Popescu-Schumacher, Phys.
  Rev. A 53, 2046-2052 (1996), confirmed; b5 Gurvits, Proc. 35th ACM
  STOC, pp. 10-19 (2003), confirmed; b13 Keyl-Kiukas-Werner, Rev.
  Math. Phys. 28, 1630001 (2016), confirmed; b14
  Hughston-Jozsa-Wootters, Phys. Lett. A 183, 14-18 (1993), confirmed;
  b28 Oberman-Silvestre, Trans. Amer. Math. Soc. 363, 5871-5886
  (2011), confirmed at the AMS page. Entry b9, Raggio-Werner, Helv.
  Phys. Acta 62, 980-1003 (1989), was confirmed the same way; b10 to
  b12 were not searched and are listed under Not reached.
- refs/README.md, the 124 rows added under "Added by the prior-art
  survey (2026-12-13)". All 124 folders exist in this checkout; the
  single row without a paper.txt is `unknown-2007-full-additivity-
  0704.1180`, whose row already says its paper.pdf is an HTML page
  (confirmed: the file is an HTML document). A sample of 36 rows,
  spread evenly over the table, was checked in full: folder exists,
  and authors and quoted title match the first page of paper.txt. All
  36 passed; four first-pass title mismatches were extraction
  artefacts only (curly apostrophe in Aubrun-Szarek-Werner, a dropped
  "the" in the arXiv title of Benatti-Narnhofer, and split title lines
  in Halvorson and Shirokov 2006), resolved by reading the first
  pages. Sample: abellanet-2026, adriazola-2025,
  arceci-2020, aubrun-2010, beatty-2024, benatti-2000,
  bohnet-waldraff-2017, brandao-2007, brody-2001, castillo-2021,
  christandl-2006, collins-2015, ding-2020,
  doherty-2012-sdp-hierarchies, fan-2002, fawzi-2017, fukuda-2009,
  gour-2011, halvorson-2003, kye-2013, langrenez-2024, lewin-2019,
  liebert-2022, lovitz-2026, matsumoto-2003, naceur-2025,
  protasov-2010, rothlisberger-2009, sahu-2025, shi-2020,
  shirokov-2006, shor-2003, tang-2012, toth-2009-separability,
  toth-2025, uhlmann-2000.
- refs/README.md, the substantive "What was located" claims in the new
  rows, checked where they assert a verifiable fact: the Doherty pair
  is byte-identical in paper.pdf and paper.txt (md5sums recomputed
  and equal, as the rows say); the empty abstract.txt files of
  castillo-2021 and liebert-2021-excited-states are empty, as stated;
  "Reader C: grepped for E_F: no hit" for naceur-2025 and "no roof
  content" for lami-2020 reproduce (zero hits for the formation in
  both extractions); androulakis-2020 does prove existence of optimal
  pure-state ensembles for norm-continuous functions, per its first
  page. The remaining rows say "one reading, not checked again", give
  a journal line explicitly labelled "(arXiv journal-ref)", or record
  a place read by worker D; of those D places, the ones relied on by
  added node text (Borsoni Definition 1.2, Halvorson Eq. (2), Shirokov
  Eq. (10), Uhlmann 1998 Lemma 1, Uhlmann 2000 Theorem 1 and
  Corollary 4, Toth-Pitrik SM4) are verified in the entries above.

## Not reached

So that silence is not read as agreement, the following citations in or
around the added passages were not opened in their sources. Most have no
folder in this checkout, which refs/README.md itself records in its list
of absent folders.

- Desrosiers-Lubbecke, Eqs. (1.16) to (1.17), in
  [al-simplex.md](/home/tobiasosborne/Projects/convex-roofs/nodes/al-simplex.md:808).
  There is no local copy under refs/ in any spelling, so the equation
  numbers could not be checked against a local source, and no external
  copy was fetched. The sentence itself predates cfeff42 (the commit
  extended the same long line), and explore/prior-art/algorithm.md
  already records the source as not fetched. Until a copy is on disk,
  the citation rests on memory, against CLAUDE.md rule 8.
- Sources with no folder in this checkout, restated in added passages:
  Nielsen, arXiv:quant-ph/9909020, Theorems 2 and 3 (the "Nielsen,
  Theorem 2" of fd-ensembles, qb-setup and the nv-novelty rows; the
  folder is in the README absent list); Jeronimo-Wu-Xu Proposition 3.5
  and Theorem 3.1 (nv-novelty bo-twobody row); Matsumoto-Hayashi
  Lemma 1 and Eqs. (5) to (6), and Matsumoto 2007 Theorems 2, 5 and 9
  (rb-formation, sh-rates, overview; both folders absent); Wootters
  1998, Eqs. (6) to (10) (rb-formation, through the input node
  in-wootters); Devetak-Winter Theorem 10 and Eq. (24), Rains
  Eq. (47), Datta-Leditzky Theorem 5.16, Winter Corollary 4 (sh-rates
  and the nv-novelty sh-reference row; the sh-rates sentences predate
  cfeff42 except for the Hayden-Horodecki-Terhal numbering, which the
  first review verified).
- The representation-theory sentences of
  [mc-bosons.md](/home/tobiasosborne/Projects/convex-roofs/nodes/mc-bosons.md:69)
  that predate cfeff42: Keyl-Werner, Eqs. (2) to (4) and (7) to (10);
  Christandl-Mitchison, Eqs. (21), (22), (37) and Proposition 1;
  Christandl-Doran-Kousidis-Walter, Sec. 7.1, Eq. (7.2) and Remark 7.1.
  None of the three has a folder in this checkout (the Christandl 2006
  folder present is a different paper, Christandl-Koenig-Mitchison-
  Renner). Only the two sentences added to that paragraph were graded
  here: Audenaert-Braunstein Lemma 1 (verified by the first review)
  and Christandl-Schuch-Winter (mismatch N2).
- Osborne, arXiv:quant-ph/0203087, Theorem 1 (qb-setup, the paragraph
  after Eq. (18), citing the local copy
  `refs/osborne-2005-rank-two-quant-ph-0203087`). That folder is absent
  in this checkout; only osborne-2004-convex-hulls is present. The
  sentence predates cfeff42, but its local-copy pointer is currently
  broken.
- Overview bibliography entries b10 to b12 (Duffield-Werner; Werner;
  Goderis-Verbeure-Vets), b4 (Gurvits, arXiv:quant-ph/0201022, title
  only), and the in-text uses of Keyl-Kiukas-Werner in the views, none
  of which has a local copy. Their journal lines were neither searched
  nor confirmed here, except b9 as recorded above.
- refs/README.md beyond the 36-row sample recorded above: the other
  88 new rows were checked only for folder existence (all exist) and
  for the substantive "located" facts listed; their citation lines
  were not read against the first pages, and journal lines marked
  "(arXiv journal-ref)" were not checked against Crossref except
  where the entries above say so. The README's own headnote says the
  same about itself, so no row overclaims.
- Every occurrence of a verified equation in files not named in the
  checked list, and every passage of the 53 changed files that carries
  no citation. The equation was verified once in the source; the
  surrounding sentence in those files was not re-read.

Files changed by this review: this file only. No other edit, no commit.



