No. I found no statement at level 2 or above for S3, S4 or S6 for a general cost or for the entanglement of formation that the ledger lacks.

# Independent check of the ledger conclusion (Muse, 2026-12-13)

Task: assume the density-functional reading is in print and try to find it, in places the six readers did not search, or searched only by title. Levels, claims S1 to S6 and flags are those of `BRIEF.md`. By the author ruling in the brief, a formally equivalent optimisation that does not state the reading is level 1, and Toth-Moroder-Guhne Eq. (10) is the calibration point. Only `[read]` passages, read by me in a fetched full text, support a level 2 or 3 below. Absence in my searches is weak evidence, for the reasons in section 4.

## 1. Sources found, closest first

### 1.1 Wang, Geometry of Generalized Density Functional Theories (thesis, 2025)

Folder: `refs/wang-2025-geometry-functional-theories-2511.14822/` (already present, used by reader B). `[read]`, Definition 2.6, Eqs. (2.7) and (2.8), and Proposition 2.13.

Quotation, Definition 2.6: "That is, Fp(rho) (resp. Fe(rho)) is defined to be the minimum of the expectation value <Gamma, W> over all pure (resp. ensemble) states Gamma such that iota*(Gamma) = rho."

Quotation, Proposition 2.13: "The ensemble functional Fe is the lower convex envelope of both the Hohenberg-Kohn functional FHK and the pure functional Fp."

Level: 3 for the abstract pure against ensemble statement, for an arbitrary linear density map and an arbitrary interaction operator, at fixed particle number. Level 1 for S3.

What it lacks for S3: the envelope mixes many-body pure states and varies their densities. In S3 the mixing is over pure one-particle states, the cost is the energy of one condensate, and equality needs the limit of many bosons. The thesis has no such limit, no roof over one-particle pure states, and no entanglement measure. It is the abstract form of Schilling 2018, Eq. (7), which the ledger already grades in this way. A reader who wants S3 must add a de Finetti limit and must identify the one-particle density map and the condensate cost. Neither step is stated.

### 1.2 Lewin, Lieb and Seiringer, Universal functionals in density functional theory (chapter, arXiv:1912.10424)

Folder: `refs/lewin-2019-universal-functionals-dft-1912.10424/` (already present). `[read]`, section 2.1, Eq. (8), and section 2.2, Eqs. (9) and (10).

Quotation, after Eq. (8): "It is the lowest possible (kinetic plus interaction) energy of a quantum system having the prescribed density rho."

Quotation, section 2.2: "It is therefore convenient to look at the convex hull (also called lower convex envelope) FL := Conv(FLL), which is the Legendre transform of EN."

Quotation, after Eq. (10): "This is the claimed convex hull of FLL."

Level: 3 for the density version of the constrained-search and Legendre-transform story. Level 1 for S3.

What it lacks: the fixed quantity is the particle density rho(r), not a one-particle density matrix held at a prescribed rho in the roof sense. The cost is a fixed kinetic plus interaction operator, not an arbitrary function on pure states. There is no limit of many bosons, no mixture of condensates, and no roof. It gives the author the dialect and the Legendre-transform half of S3, and it does not state S3.

### 1.3 Di Marino, Lewin and Nenna, Ground state energy is not always convex in the number of electrons (arXiv:2409.08632)

Folder: `refs/dimarino-2024-ground-state-not-convex-2409.08632/` (fetched for this report). `[read]`, section 2, Eqs. (9) to (11).

Quotation, section 2: "It provides the lowest kinetic plus interaction energy of a system of electrons in a mixed state Gamma, under the constraint that the density is exactly equal to the given rho(r) everywhere."

Quotation, same section: "In other words, the two functionals V -> E[V, N] and rho -> F[rho] are Legendre-dual."

Level: 2 for the statement that the Lieb functional is the Legendre transform of the ground-state energy in the external potential. Level 1 for S3, for the same reasons as section 1.2. The grand-canonical functional of Eq. (12) mixes particle numbers. It is not a mixture of condensates at fixed one-particle density matrix, and no entanglement quantity appears.

### 1.4 Lewin, Nam and Rougerie, Derivation of Hartree theory for generic mean-field Bose systems (arXiv:1303.0981)

Folder: `refs/lewin-2013-hartree-generic-bose-1303.0981/` (fetched for this report; the de Finetti note arXiv:1310.2200 was already present). `[read]`, introduction, Eqs. (1.2) to (1.4) and (1.10).

Quotation: "The purpose of this paper is to prove that Hartree theory gives a correct approximation of the ground state of the many-body bosonic system in the limit of large particle number N with the intensity of the pair interaction assumed to decrease proportionally to N-1 (which is often called the mean-field regime)."

Level: 3 for the unconstrained mean-field limit of a bosonic ground-state energy. Level 1 for S3.

What it lacks: no one-particle density matrix is held fixed. With no constraint, the limit is one condensate, not a mixture chosen to meet a prescribed barycentre. Add the linear constraint on the one-particle density matrix and the same display becomes a roof. The paper does not add it, and does not mention roofs or entanglement measures.

### 1.5 Rougerie, De Finetti theorems, mean-field limits and Bose-Einstein condensation (lecture notes, arXiv:1506.05263)

Folder: `refs/rougerie-2015-definetti-meanfield-bec-1506.05263/` (fetched for this report). `[read]`, Eqs. (1.48) to (1.50) and (1.53) to (1.57).

Quotation, before Eq. (1.50): "By convexity P-infinity also contains all the convex combinations of product states" (the display then writes the limit set as integrals of product states against a probability measure on one-body states).

Quotation, after Eq. (1.52): "Our goal is to show that for large N the bosonic energy per particle can be calculated using Hartree functional" (as printed, with the limit stated in Eq. (1.53)).

Level: 3 as a review statement of the structure of the limit set and of the unconstrained limit. Level 1 for S3, and the closest formal display I found.

What it lacks is exactly the constraint. Because the energy is linear in the two-body state, Rougerie notes that the infimum over the mixing measure is attained at a Dirac mass. That step is correct with no constraint and it is the step that a fixed one-particle density matrix blocks. The notes never impose the constraint, never name the resulting minimum over measures with fixed barycentre as a roof, and never touch entanglement. A reader must supply the constraint, the roof name and the cost built from a function on pure states.

### 1.6 Cotar, Friesecke and Pass, and Lewin on the semiclassical Levy-Lieb limit

Folders: `refs/cotar-2013-infinite-body-ot-1307.6540/` (already present) and `refs/lewin-2017-semiclassical-levy-lieb-1706.02199/` (fetched for this report). `[read]` for Lewin 2017, abstract and section 1.

Quotation, Lewin 2017 abstract: "This enables us to prove the convergence of the Levy-Lieb functional in Density Functional Theory, to the corresponding multi-marginal optimal transport in the semi-classical limit."

Level: 3 in the classical and semiclassical dialect, as the ledger already has it. Level 1 for quantum S3. My forward-citation scan of Cotar-Friesecke-Pass (section 4) found no citing abstract with a roof, the entanglement of formation or the entanglement cost. Commuting variables, a fixed Coulomb cost and a fixed one-body density are the whole setting. There is no cost built from an arbitrary function on pure quantum states.

### 1.7 Borsoni, Metric convex extensions and optimal transport (arXiv:2512.01722)

Folder: `refs/borsoni-2025-metric-convex-extensions-ot-2512.01722/` (already present). `[read]`, Definition 1.2, Eq. (1.4), Proposition 1.4, Eqs. (1.6) and (1.7), and section 3 at page 19.

Quotation, Proposition 1.4: "Then the convex roof c* can be recast as the quotient c* = Kc/(r1, r2)" (notation as printed, with Kc the Kantorovich cost and r1, r2 the resultant, that is barycentre, maps).

Quotation, section 3: "This is the same mechanism as for entanglement measures, which are convex roofs of functions defined on pure states, here applied to a distance."

Level: 3 for S1 written as optimal transport. A general roof is stated as a minimum over measures with fixed resultant and as a quotient of a Kantorovich cost, and the mechanism is named for entanglement measures. Level 0 to 1 for S3 and S4. There are no bosons, no ground-state energy, no fixed one-particle density matrix as a variational constraint on a many-boson state, and no limit in a particle number. It closes the optimal-transport dialect for S1 and it does not reach S3.

### 1.8 Toth and Pitrik, Quantum Wasserstein distance based on an optimization over separable states (arXiv:2209.09925)

Folder: `refs/toth-2022-quantum-wasserstein-separable-2209.09925/` (already present). `[read]`, Eq. (13) and Observation 17 area.

Quotation: "The quantum Fisher information is the convex roof of the variance times four" (with the minimum over ensembles displayed in Eq. (13)).

Quotation: "Next, we show how the various generalized quantum Fisher information quantities can be expressed as a convex roof over the decompositions of the density matrix."

Level: 2 for one cost in the optimal-transport dialect. The roof of the variance is written as a separable two-copy optimisation with fixed marginals. Level 1 for the density-functional reading, by the author ruling. The words ground state, Hamiltonian energy at fixed marginal as a functional, mean field and density functional do no work here. The 2026 spin paper in the ledger adds the energy language and the 1/N estimate for the same cost. Neither paper treats a general cost or the entropy, so S4 stays at level 1.

### 1.9 Brandao and Harrow, Product-state approximations to quantum ground states (arXiv:1310.0017)

Folder: `refs/brandao-2013-product-state-1310.0017/` (already present). `[read]`, abstract.

Quotation: "First, we show the existence of a good product-state approximation for the ground-state energy of 2-local Hamiltonians with one or more of the following properties: (1) high degree, (2) small expansion, or (3) a ground state with sublinear entanglement with respect to some partition into small pieces."

Level: 3 for validity of a product, that is mean-field, ansatz for dense Hamiltonians with no constraint. Level 1 for S3. No marginal is fixed, no mixture is optimised to meet a barycentre, and no roof or entanglement measure is the object. My citation scan of this paper (section 4) found de Finetti and ground-state continuations and no roof statement with a fixed marginal.

### 1.10 Berta, Borderi, Fawzi and Scholz, Semidefinite programming hierarchies for constrained bilinear optimization (arXiv:1810.12197)

Folder: `refs/berta-2018-constrained-bilinear-sdp-1810.12197/` (fetched for this report). `[read]`, abstract and section 2 heading.

Quotation, abstract: "we derive ... quantum de Finetti theorems that allow imposing linear constraints on the approximating state" (one adjective in the printed sentence is left out here, in line with the brief).

Level: 2 for de Finetti approximation with linear constraints as a method. Level 1 for S3. A fixed one-particle density matrix is a linear constraint, so the machinery fits the roof optimisation. The paper never sets that constraint, never calls the result a roof or a ground-state energy at fixed marginal, and never treats the entanglement of formation. It is a tool a reader could use to prove a form of S3. It does not state S3.

### 1.11 Polynomial optimisation on the sphere and bosonic semidefinite hierarchies

Folders: `refs/doherty-2012-sdp-hierarchies-hypersphere-1210.5048/` (already present), `refs/blomenhofer-2024-moment-sos-sphere-definetti-2412.13191/` and `refs/navascues-2012-bosonic-energy-sdp-paradox-1203.3777/` (both fetched for this report). `[read]`, abstracts and introductions.

Quotation, Blomenhofer and Laurent abstract: "We revisit the convergence analysis of two approximation hierarchies for polynomial optimization on the unit sphere."

Quotation, Navascues et al. abstract: "We show that the recent hierarchy of semidefinite programming relaxations based on non-commutative polynomial optimization and reduced density matrix variational methods exhibits an interesting paradox when applied to the bosonic case."

Level: 1 for S3 in each case. A polynomial on pure states, a symmetric extension and a bosonic ground-state computation all appear in this literature. None of the three fixes the one-particle density matrix at a prescribed mixed state and reads the minimum as its roof. Doherty and Wehner optimise one polynomial over one sphere with no barycentre constraint. The bosonic hierarchy paper minimises an energy with no prescribed one-particle marginal.

### 1.12 Many copies and the entanglement cost

No source found at level 2 or above that treats the entanglement cost, or the regularised entanglement of formation, as a thermodynamic limit, a lattice model, a free energy, a boson problem, or with replica or large-deviation methods in the sense of S4. `[read]` checks on the local copies of Lami et al. on the PPT entanglement cost and of recent entanglement-cost papers found no lattice of copies, no binding energy between copies and no bosonic reading. Searches are in section 3. The word lattice in hits meant a physical lattice whose state has an entanglement of formation, or lattice surgery in fault tolerance. It never meant copies as sites.

## 2. Where I disagree with the ledger grades

On the headline grades I do not disagree. S3 for a general cost stays at level 1, S4 for the entanglement of formation stays at level 1, S4 for the entanglement cost as a lattice or boson problem stays at level 0 in these searches, and S6 for a general cost stays at level 0. Toth and Pitrik 2026 remains the only level 3 statement of the energy reading, for one cost and with the narrower scope in ledger section 7, point 1. I checked the van Cleemput, Guhne and Rico full text again by search of the extracted text `[read]`. The only bosonic line is the creation-operator bookkeeping at the symmetric-subspace definition. The ledger remark that the energy words do no work there stands.

Three smaller points. First, ledger section 2, point 5 should name Wang 2025 beside Schilling 2018. Reader B searched that thesis for the word roof and found none, which is correct, but Proposition 2.13 in section 1.1 states the same pure against ensemble envelope for every generalised functional theory. That strengthens the ledger point that this envelope is a different statement from S3. It does not raise the S3 grade, because the distinction by the mixing variable and by the many-boson limit applies with no change.

Second, on Borsoni the ledger S1 row says, in short, two sides as one linear programme at level 2 at best, with the dual left open and not checked. I read the passage. Proposition 1.4 is a stated primal identity between a roof and a quotient of a Kantorovich cost, so that optimal-transport form of the S1 primal is level 3. On duality Borsoni reports, at page 22 of the preprint text, that the Frobenius case at order two is settled by Miller through a dual formulation of the roof, and that other orders and ground distances remain open. So "dual left open" is right in general and too broad for that one case. Nothing in this changes S3, S4 or S6.

Third, the one-cost story starts earlier in another dialect than the ledger first line suggests. Toth and Pitrik, arXiv:2209.09925, already state the variance roof as a separable coupling problem with fixed marginals. That is level 2 for S3 in optimal-transport words for that one cost, and level 1 for the density-functional reading by the author ruling, because no ground-state or functional reading is stated or used. The 2026 paper is still the first energy statement I found. I would add the 2022 paper to ledger section 2, point 1 as its direct predecessor, with no change to any S3, S4 or S6 grade.

## 3. Searches, and leads I could not read

All outside queries used public bibliographic terms only. Dates are 2026-12-13 in every case. I did not repeat the keyword lists in section 5 of the six reports. I read citation lists by abstract, searched other dialects, searched the many-copy side as a thermodynamic problem, and checked work after 2024.

Forward citations by abstract. OpenAlex, works citing each seed, title plus abstract screened for roof as a whole word, entanglement of formation, entanglement cost, ground state, mean field, Hartree, density functional, reduced density matrix, de Finetti, optimal transport and related terms: Toth-Moroder-Guhne 2015, 124 citing records scanned, flagged hits were the papers the ledger already has and no joint statement; Benavides-Riveros et al. 2020, 42 citing records scanned, flagged hits were reduced-density-matrix papers including Wang 2025 and Wang and Schilling 2026, with no roof over one-particle states and no entanglement measure. OpenAlex then returned HTTP 429 for the other seeds, so I switched engine rather than repeat the query.

Forward citations by abstract, continued. INSPIRE, `refersto` lists with titles and abstracts: Toth-Moroder-Guhne, 81 records; Toth and Petz, 141; Yu, 96; Benavides-Riveros et al., 27 in this index; Liebert and Schilling, 11; Schilling 2018, 33; Brandao and Harrow, 83; Doherty, Parrilo and Spedalieri, 456 in two pages; Toth and Pitrik 2022, 23; Toth and Pitrik 2026, 1; van Cleemput, Guhne and Rico 2026, 0; Raggio and Werner 1989, 71. No citing abstract joined a roof with a ground-state energy at fixed one-particle density matrix. Substring hits on the letters inside the word proof were discarded by a whole-word check. Cotar, Friesecke and Pass and Lewin, Nam and Rougerie on Hartree theory have no INSPIRE record, so I used Semantic Scholar for them. Semantic Scholar citations with abstracts: Cotar, Friesecke and Pass by DOI, 53 citing papers, no hit for roof as a whole word, entanglement of formation or entanglement cost; Lewin, Nam and Rougerie, arXiv:1303.0981, 211 citing papers, no such hit, and the density-functional plus ground-state titles were mean-field physics papers on Bose gases. A third Semantic Scholar call returned HTTP 429.

Dialect searches. arXiv API, 13 queries, each with quoted phrases: entanglement of formation with mean field (3 hits, Bose-Einstein condensate physics, no roof reading); with ground state (8 hits, entanglement of physical ground states); with boson (8 hits, Gaussian and mode entanglement); convex roof with density functional (0); with Hartree (0); Levy-Lieb with de Finetti (0); constrained search with boson and mean field (0); one-particle reduced density matrix with convex hull (0); quantum optimal transport with entanglement of formation (0); separable with Wasserstein and convex roof (0 in this API form, although the papers in sections 1.7 and 1.8 exist and were read from local copies, which shows how weak a zero here is); entanglement cost with thermodynamic (2 hits, irreversibility and fluctuation theorems, no lattice of copies); with lattice (1 hit, fault tolerance); regularised entanglement of formation with free energy (0).

Web search, distinct from the readers queries: minimum energy at a given or fixed one-particle or reduced density matrix for bosons (found the 2024 variational one-particle functional paper in section 3 leads and no roof); quantum de Finetti with linear constraints and fixed marginals (found Berta et al., section 1.10); convex roof with polynomial optimisation on the sphere and bosonic Hamiltonians (found Doherty and Wehner and Blomenhofer and Laurent, section 1.11); bosonic energy by semidefinite relaxations (found Navascues et al., section 1.11); Legendre transform of ground-state energy as a convex hull (found Lewin, Lieb and Seiringer and Di Marino, Lewin and Nenna, sections 1.2 and 1.3); Raggio and Werner full text (bibliographic records only); theses and reviews on convex roofs, symmetric extensions and mean field (found Rougerie lecture notes, section 1.5, Liebert thesis already local, and a Calgary thesis on convex analysis listed as a lead below); entanglement cost as free energy, statistical mechanics, large deviation, replica, average field or collective field (no treatment of copies as sites); post-2024 convex roof with symmetric or Bose-symmetric extensions (found van Cleemput et al. 2026, already in the ledger, and no energy reading).

Local full-text check. I searched every `paper.txt` already under `refs/` for joint occurrence of a roof phrase with ground-state, mean-field or density-functional phrases, and read the contexts that survived. The joint hits were Toth and Pitrik 2026, the two Wasserstein papers, Borsoni, Beatty and Franca by citation titles, and papers where a physical ground state happens to have an entanglement measure. No passage that the readers had fetched and missed states S3, S4 or S6 at level 2. Wang 2025 was found by this route through the envelope wording rather than the roof wording.

Leads not read, with flags. Raggio and Werner 1989, Helvetica Physica Acta 62, 980: `[abstract]` by citing papers and by its INSPIRE record, full text not obtained, so no grade above level 1 can rest on it from me, and its 71 citing abstracts gave no roof hit. Fannes, Spohn and Verbeure on mean-field equilibrium states: `[memory]`, not fetched. A Calgary thesis, Convex Analysis in Quantum Information: `[abstract]` from the repository page, on convex roofs of symmetric states, no boson or functional claim in the abstract, full text not read. Optimal Quantum de Finetti Theorems via Argmax Rounding, arXiv:2608.02590: `[abstract]`, a de Finetti bound for bosonic states with no fixed marginal or roof in the abstract, full text not read. Vladaj et al., arXiv:2405.10593, on variational minimisation in ensemble representability for fermionic one-particle functional theory: fetched to `refs/vladaj-2024-variational-1rdmft-ensemble-2405.10593/`, abstract and introduction read `[read]` in part, no roof and no many-boson limit, not read in full. Di Marino, Lewin and Nenna, Grand-Canonical Optimal Transport, arXiv:2201.06859: fetched, searched by extracted text for roof and entanglement phrases with no hit, not read in full. These gaps are why the negative result stays weak. The one decisive paper in the ledger was found from a citation list, and a thesis, lecture note or journal article in a dialect with no abstract in these indexes could still hold a level 2 sentence.

Folders added under `refs/` for this report, each with `paper.pdf`, `paper.txt` and `abstract.txt`: `lewin-2013-hartree-generic-bose-1303.0981`, `lewin-2017-semiclassical-levy-lieb-1706.02199`, `dimarino-2024-ground-state-not-convex-2409.08632`, `rougerie-2015-definetti-meanfield-bec-1506.05263`, `dimarino-2022-grand-canonical-ot-2201.06859`, `navascues-2012-bosonic-energy-sdp-paradox-1203.3777`, `vladaj-2024-variational-1rdmft-ensemble-2405.10593`, `blomenhofer-2024-moment-sos-sphere-definetti-2412.13191`, `berta-2018-constrained-bilinear-sdp-1810.12197`. I did not edit `refs/README.md`.

## 4. For the author

You can honestly say that every piece has been in print for some time and that you claim no priority for any piece on its own, because measures with a fixed barycentre, symmetric-state optimisations with one fixed marginal, de Finetti limits to mixtures of condensates, constrained-search functionals and their convex envelopes, and the classical form of the whole limit are all stated and used in the sources above, and the energy reading itself is stated and used for one quadratic cost by Toth and Pitrik. What I did not find, after reading citation lists by abstract, searching the optimal-transport, functional-theory, mean-field, polynomial-optimisation and many-copy dialects, and searching work after 2024, is a source that states at level 2 or above that a general convex roof, or the entanglement of formation in particular, is the lowest energy of bosons at a fixed one-particle density matrix or the mean-field limit of such an energy, or that states the whole chain in one place, or that treats many copies as a lattice or the entanglement cost as a boson problem. That is a statement about these searches, and it is weak in the ways section 3 lists, so the strongest honest wording remains that the synthesis seems to you to be without a printed statement as far as you could find, with the one-cost and one-model exceptions named.

