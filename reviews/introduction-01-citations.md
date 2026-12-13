# Review: citations added by commit cfeff42 (waves/introduction-01.md)

Reviewer: Muse (muse-wonder-full-1.0), independent of the Opus authors. Date:
2026-12-13. Scope: citations added or changed by cfeff42, checked against
`refs/<folder>/paper.txt`. Journal details checked against the arXiv journal
reference or Crossref records found by public title search. Grading test:
`explore/prior-art/LEDGER.md` sections 4 and 6, and the author ruling that a
formally equivalent optimisation without the physical reading does not know
that reading.

Verdict: FIX NEEDED

No wrong equation number, theorem number or journal entry was found among the
decisive sources. No changed passage credits Toth-Moroder-Guhne 2015 or van
Cleemput-Guhne-Rico 2026 with the boson reading; the texts say the opposite.
The fixes are scope words dropped from short glosses of Toth-Pitrik 2026, two
counts in the README, and one misplaced equation number. Nothing found needs
a statement, proof or status to change.

## Mismatches

| # | File and line | What our text says | What the source says (location) | Smallest correction |
|---|---|---|---|---|
| M1a | [bo-lift.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/bo-lift.tex:284) lines 284 to 286 | "the least energy of N particles at fixed one-particle state tends to the roof (FQ/4) with error of order 1/N (Supplement SM4, Eqs. (S74)-(S75)) and monotonically in N (Eq. (S77))", for the variance, with no restriction on the state or the sign | Toth-Pitrik, `refs/toth-2026-qfi-separable-energy-minima-2605.03022/paper.txt`, Theorem 2 and Eqs. (5) to (6): the estimate is "For the complete-graph ground-state ensemble specified above, with L = 1 and J1 = -J < 0". Before it: "Let us prepare its zero-temperature thermal state wN and denote the resulting single-particle marginal by ϱ." SM4, Eq. (S63) and text after Eq. (S72): equality in Eq. (S62) holds "because wN minimizes the energy among states with the same single-particle marginal ϱ". Eqs. (S74), (S75), (S77) are proved for that ϱ only. | Add after "variance": "for the ferromagnetic sign and for one-particle states of ground states of their fully connected model". The same clause is already correct in [bo-twobody.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/bo-twobody.tex:228), [rf-fisher.tex](/home/tobiasosborne/Projects/convex-roofs/nodes/rf-fisher.tex:443) and [rb-bosons.md](/home/tobiasosborne/Projects/convex-roofs/nodes/rb-bosons.md:695); copy their words. |
| M1b | [nv-novelty.md](/home/tobiasosborne/Projects/convex-roofs/nodes/nv-novelty.md:54) line 54 | "for the variance cost, the least energy of N particles at fixed one-particle state tends to the roof, with an error of order 1/N and monotonically. Level 3 for this one cost." | Same source and places as M1a. The bullet above quotes Eqs. (S62) to (S63) correctly, and the derived bullet below honestly marks the extension to every state as "[Derived here, not reviewed]". Only this gloss drops the restriction. | Same added clause as M1a. |
| M1c | [summary.tex](/home/tobiasosborne/Projects/convex-roofs/summary/summary.tex:169) lines 169 to 172 and [summary.tex](/home/tobiasosborne/Projects/convex-roofs/summary/summary.tex:593) lines 592 to 594 | "the lowest energy at a fixed one-particle state and its approach to the roof ... with an error of order 1/N are in Toth and Pitrik"; "That reading is in Toth and Pitrik ... for one cost, the variance: the lowest energy at a fixed one-particle state tends to the roof" | Same source and places as M1a. | Same added clause as M1a, in both places. |
| M1d | [overview.tex](/home/tobiasosborne/Projects/convex-roofs/overview/overview.tex:491) lines 491 to 494 | "That reading, with the lowest energy at a fixed one-particle state tending to the roof with an error of order 1/N, is in Toth and Pitrik for one cost, the variance" | Same source and places as M1a. | Same added clause as M1a. |
| M2 | [overview.tex](/home/tobiasosborne/Projects/convex-roofs/overview/overview.tex:69) line 69, apology paragraph | Same unrestricted sentence as M1d, in first person | Same source and places as M1a. But this paragraph is the author text verbatim from `overview/introduction/revision.md` line 39, and the brief required verbatim copying. The workers copied correctly. | No worker fix. For the advisor and author only: the settled text overstates Toth-Pitrik in the same way as M1. Leave it, or settle new words with the author. Do not let a worker edit it silently. |
| M3 | [README.md](/home/tobiasosborne/Projects/convex-roofs/README.md:27) lines 27 to 28 | "125 rows, of which 44 accepted, 23 draft, 36 open, 10 input and 9 merged into other rows." The five numbers sum to 122, not 125. | `dag.md` status cells, counted by leading status word: 44 accepted, 23 draft, 36 open, 10 input, 9 merged, and 3 rows with other words: `rb-numerics` "done" (dag.md line 135), `sy-dh` "both candidates decided" (line 26), `(bo-freebose)` cross-reference with empty status (line 77). [summary.tex](/home/tobiasosborne/Projects/convex-roofs/summary/summary.tex:81) lines 81 to 84 already say this correctly. | Copy the summary wording, ending "and three others (rb-numerics, code, done; sy-dh, both candidates decided and the wish open; one cross-reference row)". |
| M4 | [README.md](/home/tobiasosborne/Projects/convex-roofs/README.md:38) line 38 | "The algorithm (nodes/al-*.md, 2026-12-10): four accepted nodes and three drafts." | `dag.md` has six `al-` rows with status draft: al-grid, al-entropic, al-flow, al-copies, al-noise, al-race. The first three are counted in the general-case line above (README lines 33 to 35, "al-grid, al-entropic and al-flow among them"), so the algorithm line alone understates the `al-` drafts by three. The four accepted (al-simplex, al-smoothed, al-fast, al-lower) are right. | Write "four accepted nodes and six drafts, three of them counted with the general case above", or make the strand counts disjoint. |
| M5 | [co-interval.md](/home/tobiasosborne/Projects/convex-roofs/nodes/co-interval.md:125) line 125 | "Their grid error ϵ in Eq. (22) 'is estimated from the polynomial returned by the solver' (their App. F 1)" | van Cleemput-Guhne-Rico, `refs/vancleemput-2026-schur-weyl-entanglement-measures-2610.37785/paper.txt`: Eq. (22) is the exact bound with "P ≤ F" on all spectra and contains no ϵ. The grid error ϵ belongs to the finite-grid bound of Eq. (23) and Result 5 item 3. The quoted words are exact, in App. F 1: "ϵ = max (P* - F) is estimated from the polynomial returned by the solver." | Change "in Eq. (22)" to "of the finite-grid form, Eq. (23) and Result 5". The quote and the point stand. |

Notes on M1. The direction of the grading is right everywhere: level 3 for
one cost, level 1 for Toth-Moroder-Guhne Eq. (10) and for van
Cleemput-Guhne-Rico. The fault is only that four short glosses state the
1/N result for every fixed one-particle state. Read literally, they credit
Toth-Pitrik with the extension that `nv-novelty` itself records as a worker
derivation, not yet reviewed (LEDGER section 7 item 6). That is the pattern
CLAUDE.md rule 1 exists to catch, in miniature. It is a one-clause fix in
four files.

No bare priority claim was found. Changed passages use "not found" with the
partial search named, as LEDGER sections 4 and 6 require. The one "novel" is
the author sentence "The synthesis is fascinating to me still and, I think,
novel: as far as I could find, ..." (overview.tex line 69, revision.md line
39), which carries the qualifier LEDGER section 6 allows. No added line
contains an em dash (checked on the full diff).

## The one derivation (Caves-Fuchs-Rungta on span{|00>, |11>})

Checked as mathematics, and it holds.

Source: `refs/caves-2000-two-rebits-quant-ph-0009063/paper.txt`, Eq. (2.9)
"H(x) = -x log2 x - (1-x) log2 (1-x)", Eq. (3.1) "E = H((1+sqrt(1-C^2))/2)",
Eq. (3.2) "C = |tr(rho sigma_y x sigma_y)|", for every real two-rebit state.
Node: [rb-formation.md](/home/tobiasosborne/Projects/convex-roofs/nodes/rb-formation.md:25)
Statement 1, target rho = (I + zZ + xX)/2 on V = span{|00>, |11>}, roof
F(|x|) with F(s) = h2((1+sqrt(1-s^2))/2).

Direct computation: sigma_y|0> = i|1> and sigma_y|1> = -i|0>, so
(sigma_y x sigma_y)|00> = -|11> and (sigma_y x sigma_y)|11> = -|00>. On V it
is the matrix with zeros on the diagonal and -1 off the diagonal, that is
-X in the logical basis. Hence tr(rho sigma_y x sigma_y) = -tr(rho X) = -x
and C = |x|. Substituting in Eqs. (3.1) to (3.2) gives F(|x|) exactly.
Restriction is legitimate: rho supported on V forces every member of every
ensemble for rho to lie in V, so the full two-rebit real minimum and the
minimum over real rays in V agree. The constant-preconcurrence ensemble of
Eqs. (2.18) to (2.24) (all numbers verified in the source) becomes, on the
circle, the two chord ends, since a pure rebit cos(t/2)|00> + sin(t/2)|11>
has preconcurrence -sin(t), and sin(t) = x has exactly those two solutions.
The same claim in [rebit/paper.md](/home/tobiasosborne/Projects/convex-roofs/rebit/paper.md:821)
and the second use, Eq. (1.7) with class (3.6) "complex separable, but real
entangled" in nodes/rb-real.md, were also verified at those numbers.

## Citations checked and found right

Each entry: files where the added passage was read; source; place verified
in `refs/<folder>/paper.txt`. "Journal" means volume, pages and year were
also checked (arXiv journal reference or Crossref record by title).

- Toth-Pitrik 2026, arXiv:2605.03022v3. Files: nodes/bo-twobody.tex,
  nodes/rf-fisher.tex, nodes/rb-bosons.md, rebit/paper.md,
  nodes/nv-novelty.md items and rows apart from M1b. Verified: abstract
  sentence on fixed single-particle density matrices; Eq. (2) with
  Theorem 1; Eq. (3) "max over Sep2 = max over SymSep2 = <h^2> - FQ/4";
  Eq. (5) and Eq. (6) with "(N-1)/N FQ ≤ FQ(N) ≤ FQ"; Eq. (10) symmetric
  separable minimum with sum of <h_l>^2 for the positive sign; SM4
  Eqs. (S62) to (S63), (S74) "[lambda_max - lambda_min]^2 / N", (S75)
  limit, (S77) monotone chain; DN "contains all N-particle states with the
  prescribed" marginal, text at Eq. (S48). The rf-fisher use of Table I
  line (c) is flagged in the node itself as not read in SM2; that flag is
  honest and the table exists.
- van Cleemput-Guhne-Rico 2026, arXiv:2610.37785. Files:
  algorithm/summary.md, nodes/al-lower.md, nodes/bo-lift.tex,
  nodes/bo-formation.tex, nodes/co-interval.md, nodes/co-level.md,
  nodes/nv-novelty.md, summary/summary.tex, overview/overview.tex.
  Verified: Eq. (17) SDP with first marginal rho and partial transposes;
  Result 1 convergence for a polynomial; Eq. (21) repair with
  supp rho inside supp sigma; Eq. (22) supremum over polynomials below F;
  Result 4 extraction of an upper bound; Result 5 and Eq. (F4) convergence
  for continuous F, entanglement of formation included (so the worker
  correction to the ledger, Result 5 not Result 1 for formation, is
  right); matrix side binom(k+r-1, k) at rank r, section V and App. D 5;
  monotonicity, App. C; bosonic creation operators as bookkeeping, App. D;
  grid of spectra and grid error, section VIII, Result 5 item 3, App. F 1;
  "All the SDPs are solved with the interior-point conic solver QICS, with
  its default tolerances", App. I. Word search confirms: no "energy",
  "ground state", "Hamiltonian", "density functional" or "mean field" in
  the text, so level 1 stands.
- Toth-Moroder-Guhne 2015, arXiv:1409.3806. Files: as for van
  Cleemput-Guhne-Rico, plus nodes/rf-fisher.tex, nodes/rb-toeplitz.md.
  Verified: Observation 1, Eq. (7) for the linear entropy over symmetric
  separable two-copy states; Eq. (10) "E = min Tr(L w) s.t. w symmetric,
  fully separable, w1 = rho". Journal: Phys. Rev. Lett. 114, 160501
  (2015), title "Evaluating Convex Roof Entanglement Measures", as used.
- Benavides-Riveros, Wolff, Marques, Schilling 2020, arXiv:2002.06943.
  Files: nodes/rb-bosons.md, rebit/paper.md, nodes/bo-twobody.tex,
  summary/summary.tex, overview/overview.tex. Verified: Hamiltonian
  Eq. (5) with W = sum n_j(n_j - 1); Eqs. (A2) to (A3), (A7) to (A8)
  ellipses, (B7) to (B8) two-boson functional, (B9), (B10), (B11) with
  "Due to the convexity of the ensemble functional this implies that FN in
  the limit of large N is independent of gamma_LR" and "the pure and
  ensemble functionals coincide in the limit N to infinity". The algebra
  behind "per ordered pair (1+ZxZ)/2", the B11 limit 1+z^2, and the B10
  even-N value matching -1/(N-1) after the affine change was recomputed
  and holds. Journal: Phys. Rev. Lett. 124, 180603 (2020).
- Caves-Fuchs-Rungta 2001, arXiv:quant-ph/0009063. Files:
  nodes/rb-formation.md, nodes/rb-real.md, nodes/rb-closed.md,
  rebit/paper.md, rebit/summary.md. Verified: Eqs. (1.7), (2.18) to
  (2.24), (3.1), (3.2), (3.6); derivation above. Journal: Found. Phys.
  Lett. 14, 199-212 (2001).
- Audenaert-Braunstein 2004, arXiv:quant-ph/0303045. Files:
  algorithm/summary.md, nodes/al-simplex.md, nodes/co-grid.md,
  nodes/rf-duality.tex, nodes/nv-novelty.md, manycopy/paper.md.
  Verified: Eq. (3) supremum form, Eqs. (4) to (6) conjugate forms with
  "max" in Eq. (5), Proposition 1(a)(ii) contact necessity, Eq. (7), and
  Lemma 1 with Eq. (9) Kronecker sum. Journal: Commun. Math. Phys. 246,
  443-452 (2004).
- Audenaert 2004, arXiv:quant-ph/0402076. Files: nodes/bo-lift.tex,
  nodes/nv-novelty.md item 4. Verified: Theorem 1, sequence
  lambda_max(P_{q+n}(A x I^n)) non-increasing, limit max Tr(A rho^q), by
  the quantum de Finetti theorem, no marginal fixed.
- Halvorson 2004, arXiv:quant-ph/0310001. Files: nodes/fd-ensembles.tex,
  nodes/rf-duality.tex, nodes/rb-setup.md, nodes/qb-setup.md,
  nodes/nv-novelty.md item 6. Verified: section II, Eq. (2) barycentre,
  and the sentence after it, quoted word for word. Journal: J. Math.
  Phys. 45, 4920-4931 (2004).
- Shirokov, arXiv:0804.1515. Files: same as Halvorson. Verified:
  Eq. (10) roof as infimum "over all probability measures supported by
  pure states with the barycenter rho" (section 2.3 in the journal
  layout; Eq. (3) earlier is the hull on all states, a different object,
  and the workers cited the right one); Proposition 3 attainment.
  Journal: Izv. Math. 74, 849-882 (2010).
- Cotar-Friesecke-Pass, arXiv:1307.6540. Files: nodes/bo-lift.tex,
  nodes/bo-twobody.tex, nodes/nv-novelty.md item 9, summary/summary.tex,
  overview/overview.tex. Verified: abstract "is well approximated by the
  infinite-body problem"; Theorem 1.2 with Eq. (1.20); Theorem 2.6 with
  Eq. (2.6) mixtures of products; Proposition 3.2. Journal: Calc. Var.
  Partial Differ. Equ. 54, 717-742 (2015).
- Schilling 2018, arXiv:1812.09291, and Liebert-Castillo-Labbe-Schilling,
  arXiv:2106.03918. Files: nodes/bo-lift.tex, nodes/nv-novelty.md item 3,
  summary/summary.tex. Verified: Eq. (7) "Fe = conv(Fp)" with the quoted
  sentence (spelling "envelop" is the source spelling); Theorem 9
  (Schilling) with Eq. (32); the stated difference from the roof is
  correct. Journals: J. Chem. Phys. 149, 231102 (2018); J. Chem. Theory
  Comput. 18, 124-140 (2022). The worker correction that Theorem 9 is in
  arXiv:2106.03918, not arXiv:2010.06634, is right.
- Bohnet-Waldraff, Braun, Giraud 2016, arXiv:1606.07635, and 2017,
  arXiv:1704.02277. Files: nodes/qb-moments.md, nodes/qb-setup.md,
  nodes/rb-beyond.md, rebit/paper.md. Verified: 2016 Eqs. (7) to (8)
  mixture integral and moments, Eqs. (14) and (25) Pauli-coordinate
  matrices; 2017 section III C Theorem 2 and section III D SDP with flat
  extensions; section IV C quote "turns out to be equivalent to the
  positivity of the partial transpose of rho with respect to the k first
  qubits", word for word; section V Theorem 3, Eq. (39), quote "does not
  appear to have been known previously in the tms literature", and "for
  four qubits there exist entangled symmetric states with a positive
  partial transpose" citing Tura et al. Journals: Phys. Rev. A 94,
  042343 (2016); Phys. Rev. A 96, 032312 (2017).
- Eckert et al., arXiv:quant-ph/0203060, Theorem 6.2 (PPT symmetric
  N-qubit state separable for N = 2, 3, or rank at most N), and
  Toth-Guhne 2009, arXiv:0812.4453, closing passage defining the PPT
  symmetric extension after "fully PPT states". Files:
  nodes/qb-moments.md, nodes/rb-beyond.md. Journal for Toth-Guhne:
  Phys. Rev. Lett. 102, 170503 (2009).
- Gour-Friedland 2011, arXiv:1105.6122. Files: manycopy/paper.md,
  summary/summary.tex. Verified: Theorem 5 local additivity statement;
  abstract quote "a global effect of quantum channels", word for word
  apart from the source spelling "Hasting's" in its second sentence,
  which our text does not quote.
- Christandl-Schuch-Winter 2009, arXiv:0910.4151. Files:
  manycopy/paper.md (added passage), nodes/nv-novelty.md. Verified:
  Lemma 8 with Eqs. (12) to (13); Theorem 2 bound log2(4/3) about 0.415.
  The added manycopy sentence ("relax the purity ... to a linear
  programme ... they do not use the language of bosons") is a fair
  summary at level 1. The stronger integral gloss in nodes/mc-bosons.md
  line 69 predates this commit and was not part of the check.
- Hayden-Horodecki-Terhal, arXiv:quant-ph/0008134. Files:
  manycopy/paper.md, nodes/rb-formation.md, summary/summary.tex.
  Verified: Theorem 1 with Eq. (7); section I quote "it might be more
  economical to produce the state rho^n all at once than it is to produce
  its n constituents one by one", word for word.
- Carrijo-Cardoso-Avelar, arXiv:2007.13818. Files: algorithm/summary.md,
  nodes/al-simplex.md, nodes/co-grid.md. Verified: Eqs. (1) to (3)
  primal and dual; problem D_rho, Eq. (4); no duality gap and bounded
  optima, section III A; central cutting-plane algorithm, section III B;
  Lemma 1 of Appendix B bounding the feasible set. Journal: Phys. Rev. A
  104, 022413 (2021), as given in co-grid.md.
- Eisert-Brandao-Audenaert, arXiv:quant-ph/0607167. Files:
  algorithm/summary.md, nodes/al-lower.md, nodes/al-noise.md,
  nodes/al-simplex.md. Verified: Eq. (23) supremum form; Example 3 with
  witness of partial-transpose form and Schmidt reduction. Journal: New
  J. Phys. 9, 46 (2007).
- Guhne-Reimpell-Werner, arXiv:quant-ph/0607163. Files:
  algorithm/summary.md, nodes/al-simplex.md. Verified: Eq. (5) conjugate
  definition and Eq. (8) reduction to pure states. Grouping them with
  the Eq. (3) supremum as the same dual in conjugate form is accurate.
- Qian-Zhang 2026, arXiv:2611.24473. Files: nodes/rb-bosons.md (prior
  work), nodes/rb-toeplitz.md. Verified: Definition 1, Eq. (1)
  rho_T = V T V* with V onto unnormalised Dicke vectors, Proposition 2
  phase representation with signed measures, positive measure exactly
  when T is decomposable. Our text correctly limits the identification
  to one group, a positive measure, and separability without costs.
- Spot checks beyond the decisive list, all found right: Sanyal-Sottile-
  Sturmfels, arXiv:0911.5436, Theorem 5.2, Eq. (5.2), Corollary 5.3,
  Eq. (5.4) (nodes/rb-toeplitz.md, nodes/rb-bosons.md);
  Oberman-Silvestre, arXiv:1007.0773, Definition 2.1, Theorems 2.2 and
  3.2, Corollary 3.4 (nodes/an-equation.tex, rebit/paper.md);
  Audenaert-Verstraete-De Moor, arXiv:quant-ph/0006128, Eqs. (7) to (8)
  and Lemma 2 exist at those numbers (nodes/al-simplex.md);
  refs/README.md duplicate claims for the two vancleemput folders and
  the two doherty folders (equal md5sums, recomputed);
  summary/summary.tex node counts (125 rows split 44, 23, 36, 10, 9, 3;
  accepted split 18 general, 4 algorithm, 12 rebit, 2 qubit, 8 many
  copies), recomputed from dag.md.

## Not reached

So that silence is not read as agreement, the following added citations
were not opened in their sources. They need a second pass before anyone
relies on them.

- Descent and analytic-bound details in algorithm/summary.md and
  nodes/al-*.md: Rothlisberger-Lehmann-Loss Eq. (8), Zhu et al. 2025
  (cited from the abstract in our text), Chen-Albeverio-Fei 2005,
  Desrosiers-Lubbecke Eqs. (1.16) to (1.17).
- Many-copy chain in manycopy/paper.md and nodes/mc-*, nodes/sh-* beyond
  the entries above: Shor Theorem 1, Matsumoto-Shimono-Winter Theorem 1
  Eq. (7), Hastings Theorem 1, Pomeransky Eqs. (6), (7), (9) and (33) to
  (34), (46), Vidal-Dur-Cirac, Synak-Radtke-Horodecki, Koashi-Winter,
  and the 2026 preprints named there (for example Salek et al.,
  arXiv:2610.06758).
- General-node remarks in nodes/fd-*.tex, nodes/rf-*.tex, nodes/bo-*.tex,
  nodes/sy-*.tex beyond the passages listed above: in particular
  Holevo-Shirokov 2026 Theorem 1, Lemma 8, Proposition 3; Uhlmann 1998
  Lemma 1 (nv-novelty item 8); Borsoni 2025 Definition 1.2 (item 7, dual
  honestly marked unchecked in our text); Jeronimo-Wu-Xu Proposition 3.5
  and Theorem 3.1; Matsumoto-Hayashi Lemma 1 and Matsumoto 2007
  Theorems 5 and 9; Keyl-Werner and Christandl-Mitchison equations in
  nodes/mc-bosons.md; Wang-Molmer Eq. (10) in nodes/rb-bosons.md;
  Yu 2013 and Uhlmann Example 2.1 in the rebit nodes.
- Bibliography of overview/overview.tex beyond the decisive published
  works above (entries b1 to b27 were checked only where listed), and
  the long folder index added to refs/README.md, including its list of
  116 absent folders. Only the two byte-identical claims were recomputed.
- Every occurrence of a verified equation in files not named in the
  checked list. The equation was verified once in the source; the
  surrounding sentence in those files was not re-read.

Files changed by this review: this file only. No other edit, no commit.
