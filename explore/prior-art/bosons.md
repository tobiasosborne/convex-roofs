# Topic B: bosons and density functionals

Reader: Claude Sonnet 5.5, 2026-12-13. Brief: `explore/prior-art/BRIEF.md`. Flags: `[read]` passage read in the
fetched full text, `[abstract]` abstract or metadata only, `[memory]` not fetched. Levels 0 to 3 as in the brief
(Tóth-Moroder-Gühne Eq. (10) is level 1). Quotations are copied from `paper.txt` of the local copy; where
`pdftotext` interleaved columns I say so. No em dashes.

## Answer to the central question

**No source found states, at level 2 or above, that a convex roof, or `E_F`, is the lowest energy of bosons at fixed
one-particle density matrix, or the mean-field limit of that energy, for a general cost.** Highest levels found:

- **Quantum, general cost, general roof: level 1.** Same object, no identification: Tóth-Moroder-Gühne Eq. (10);
  van Cleemput-Gühne-Rico 2026, Eq. (17) and Result 1 (the same fixed-marginal symmetric-extension programme, now with
  a convergence statement for `E_F` and Schmidt-spectrum polynomials, still no ground-state or boson reading).
- **Quantum, two special cases: level 2, and in words only for that case.**
  (a) Benavides-Riveros-Wolff-Marques-Schilling 2020, App. B 2, Eqs. (B9) to (B11): the large-`N` limit of the bosonic
  ensemble functional of the two-mode Bose-Hubbard dimer is fixed by its values on condensates plus convexity.
  (b) Tóth-Pitrik 2026 (arXiv:2605.03022), Eqs. (2) and (6): for a quadratic ferromagnetic spin cost, the roof (QFI) is
  the energy minimum over symmetric separable states at fixed one-particle marginal, and the `N`-body ground-state
  value is within `1/N` of it. Spin language, no bosons, no RDMFT; marginals restricted to ground-state marginals.
- **Classical analogue: level 3.** Cotar-Friesecke-Pass 2013, Thm. 2.6 Eq. (2.6), Thm. 1.2 Eq. (1.20), Prop. 3.2:
  the `N`-body problem at fixed one-body marginal converges, at rate `1/N`, to a roof over measures on probability
  measures with fixed barycentre, with DFT as the stated motivation. Not quantum.
- **RDMFT literature: level 3 for a different statement** (pure-to-ensemble relaxation is a convex envelope; Schilling
  2018, Eq. (7)). It is the roof of a functional of the 1-RDM, not S3. Section 2 gives the exact difference.
- The RDMFT group states in 2022 that the bosonic Hartree-Fock-type (mean-field) functional is not established:
  Liebert thesis, Introduction: "In bosonic RDMFT even the analogue of the Hartree-Fock functional has not been
  established yet." [read]. No paper of that group (2018 to 2026, nine read, listed in Section 5) contains the word
  "roof" in the text of the RDMFT papers [read, grep].

Weak evidence of absence: about 30 queries on four engines (Section 5); full-text indices (OpenAlex) cover only part
of the literature; Scite was unavailable (paywall), Semantic Scholar rate-limited.

## 1. Verdicts

| Claim | Highest level | Source and location | Quotation |
|---|---|---|---|
| S1 Measures (topic B view) | quantum 1; classical 3 | TMG 2015 Eq. (10) with ref. [23]; classical: Cotar-Friesecke-Pass Thm. 2.6 Eq. (2.6) | TMG: "the convex roof of Eq. (9) can be obtained as an optimization over N-copy symmetric fully separable states [23] E(ϱ) = min Tr(Lω12..N) s.t. ω12..N symmetric, fully separable, ω1 = ϱ"; ref. [23]: "Every symmetric separable state of N particles can be written as Σk qk |Φk⟩⟨Φk|^⊗N". CFP: "F∞^OT[µ] = inf{∫ c dµ2 : µ2 = ∫ Q⊗Q dν(Q) and µ = ∫ Q dν(Q) for some ν ∈ P(P(R^d))}" [read] |
| S2 Bosons | 3 for fixed `N`, one kind of boson; 0 found for "all degrees, two kinds of boson" | Aschieri-Ruba-Solovej 2025 (arXiv:2508.19968) Eqs. (1.1) to (1.4) and intro p. 2; Lewin-Nam-Rougerie 2013 Eqs. (1.5), (2.1) to (2.3) | ARS: "Symmetric tensor spaces ... may be viewed as spaces of complex homogeneous polynomials of degree m in d variables, as the m-particle subspace of the bosonic Fock space in quantum theory"; "Op_m[f] = dim(Sym^m(C^d)) ∫ f(z)|z⟩⟨z| dz ... The function f is called an upper symbol"; "The lower symbol of T, also called the Husimi function, is defined by Hm[T](z) = Tr[T |z⟩⟨z|]". LNR (1.5): "Γ^(k) = ∫_{SH} |u^⊗k⟩⟨u^⊗k| dµ(u)" [read] |
| S3 Density functional | general: 1. Special cases: 2 (BR 2020 dimer; Tóth-Pitrik 2026 quadratic spin cost). Classical: 3 | BR 2020 App. B 2 Eqs. (B9)-(B11); Tóth-Pitrik 2026 Thm. 2 Eqs. (5)-(6), SM4 (S65)-(S75); CFP Thm. 1.2 | see "Answer" and Section 2 rows `bo-lift`, `bo-twobody` [read] |
| S4 Entanglement | E_F: 1. E_C: 0 | van Cleemput-Gühne-Rico 2026 (arXiv:2610.37785) Result 1, Eq. (17), Sec. VIII | "Our approach can also be used to determine non-polynomial measures, such as the entanglement of formation" (abstract); Result 1: "The bound of Eq. (17) is saturated asymptotically, lim_{k→∞} PLBk(ρ) = P̂(ρ)." [read] |
| S5 Algorithm | 1 (from topic B sources) | Audenaert 2004 Thm. 1; vC-G-R 2026 Results 1 and 4; TMG relaxations. Sizes and certification belong to topic C | Audenaert: "µn(A) := λmax(P_{q+n}(A ⊗ 1^⊗n)) ... converging to lim µn(A) = max_ρ Tr[Aρ^⊗q]" [read] |
| S6 The chain | quantum: 1; classical: 3 | quantum: Tóth-Pitrik 2026 (S1, S3 special case, symmetric separable = mixtures of identical products, but no S2 reading, no S4); classical: CFP 2013 (S1, de Finetti, S3, DFT) | CFP keywords: "N-representability, density functional theory, Hohenberg-Kohn functional, ... de Finetti's Theorem, finite exchangeability, N-extendability" [read] |

## 2. Topic table

Notation: TMG = Tóth-Moroder-Gühne (arXiv:1409.3806); BR20 = Benavides-Riveros-Wolff-Marques-Schilling
(arXiv:2002.06943); LS21 = Liebert-Schilling (arXiv:2010.06634); TP26 = Tóth-Pitrik (arXiv:2605.03022);
vCGR = van Cleemput-Gühne-Rico (arXiv:2610.37785); CFP = Cotar-Friesecke-Pass (arXiv:1307.6540); LNR =
Lewin-Nam-Rougerie (arXiv:1310.2200).

| Node: repo statement | Closest prior statement (location, quotation) | Level | Repo has beyond it | Flag |
|---|---|---|---|---|
| `fd-fock`: operators on `Sym^N V` are polynomials of degree `≤ N` in `P`; uniformly dense; ray functions | ARS 2025 Eq. (1.1): "Op_m[f] = dim(Sym^m(C^d)) ∫ f(z)|z⟩⟨z| dz"; "Every linear operator T on Sym^m(C^d) admits a smooth upper symbol"; (1.3): "‖g‖L∞ ≤ ‖T‖ ≤ ‖f‖L∞". Also LNR Sec. 2.1: "dim H^N ∫ |u^⊗N⟩⟨u^⊗N| du = 1_{H^N}" (2.1), "coherent state representation [19, 34]". Lieb 1973 (CMP 31, 327; bibliographic data confirmed, content not read) and Berezin 1975 [memory] | 3 (one kind of boson, fixed `N`) | The Fock space with doubled modes (kets and bras, equal numbers, no annihilating pair); the exact bidegree decomposition of `L²(CP^{d-1})`. No source found for the "two kinds of boson" phrasing (level 0); the bidegree decomposition of functions on the sphere `S^{2d-1}` is classical harmonic analysis [memory] | [read] ARS, LNR |
| `bo-lift`: for polynomial cost of degree `≤ N`, roof = least `Tr H_N Γ` over mixtures of condensates with `Γ^(1) = ρ`; `L_N^pol ≤ L_{N+1}^pol ≤ R_f`; dual with one-body field; exactness criterion | (i) TMG Eq. (10), above: level 1 (no ground-state reading, by the author's ruling). (ii) BR20 Eq. (4): "F^(p/e)[γ] = min_{Γ↦γ} Tr_N[WΓ]" and p. 3: "The corresponding ensemble functionals follow directly as the lower convex envelops, F_N^(e) = Conv(F_N^(p)) [36]"; (A11): "the minimization ... of the total energy functional E_h[·] is nothing else than the Legendre-Fenchel transform of F_p (up to minus signs)". That is the repo's `L_N^pol` and its field dual, as a definition of the universal functional of bosonic RDMFT, for any `W`. It is not connected to roofs there. (iii) TP26 Thm. 3 Eq. (9): "Esymsep(ϱ) = Np min_{ϱAB∈SymSep2(ϱ)} ⟨HAB⟩ϱAB" (symmetric separable minimum at fixed marginal reduces to two particles), Thm. 1 Eq. (2): minimum energy over separable states with fixed marginal equals the convex-roof (QFI) expression. (iv) Monotone chain: vCGR App. C: "Moreover, the bound is nondecreasing in k"; Audenaert 2004, Thm. 1 (non-increasing `µn`, free marginal) | 1 (general); 2 for dimer (BR20) and quadratic spin cost (TP26) | The statement for every polynomial cost as an `N`-boson ground-state problem with the identification written out; the exactness criterion (Gram certificate at the optimal witness) and the gap bound: no source found (level 0, searches Section 5). The monotone chain is not new: vCGR App. C and Audenaert Thm. 1 have it for relaxations and for free marginals | [read] TMG, BR20, TP26, vCGR (App. C only by its mention in the main text), Audenaert |
| `bo-gap`: qubit `f = Tr(ZP)²`, `ρ = I/2`: `L_N = -1/(N-1)` even, `-1/N` odd | BR20 App. B 2 Eq. (B10): "F_N^(e)[γLL = n/N, γLR = 0] = n² + (N−n)² − N" (even case at half filling, after an affine change of cost). TP26 SM4 Eq. (S65), (S66): `⟨h²⟩ϱ − (1/(N(N−1)))⟨Σ_{m≠n} h^(m)h^(n)⟩ ≤ F_Q/4` for permutation-invariant `N`-qubit states. The bound `⟨σ1^z σ2^z⟩ ≥ −1/(N−1)` for symmetric states follows from `⟨J_z²⟩ ≥ 0` and is standard in the spin-squeezing literature (Wang-Mølmer 2002, per `nv-novelty`; I did not re-read it) | 2 (even case, BR20) | Odd case `-1/N`, uniqueness of minimisers. `nv-novelty` is right about (B10) | [read] BR20, TP26; Wang-Mølmer [memory] |
| `bo-lastparticle`: keep the last particle; exact barycentre, no `λ_min` | LNR Thm. 2.1 Eq. (2.6): "‖γN^(k) − γ̃N^(k)‖ ≤ 2kd/(N−kd)"; Chiribella 2010 Thm. 3 Eq. (13): "‖MeasPrep − Tr‖⋄ ≤ 4(1 − …)^{1/2} ≤ 2kd/M"; classical exact marginal: CFP Prop. 3.2 Eq. (3.2): "there exists an infinitely representable measure P2,γN such that ‖γ2 − P2,γN‖ ≤ 1/N and γ1 = P1,γN". New neighbour: vCGR Eq. (21): "|φj⟩ = ρ^{1/2} σ^{-1/2} √pj |ψj⟩ ... If supp ρ ⊆ supp σ, then Σj |φj⟩⟨φj| = ρ^{1/2} Πσ ρ^{1/2} = ρ", used to turn an approximate decomposition into an exact one of `ρ` | 2 (CFP classical; vCGR Eq. (21) as a repair, quantum, exact barycentre, no rate) | A quantum de Finetti law with mean exactly `Γ^(1)` and an explicit rate with no `λ_min`. vCGR's repair needs `supp ρ ⊆ supp σ` and gives no bound | [read] |
| `bo-twobody`: `0 ≤ R_f − L_N ≤ t(K_2)/(N−1)` at fixed `ρ` | TP26 Eq. (6): "(N−1)/N · FQ[ϱ,h1] ≤ FQ^(N)[ϱ,h1] ≤ FQ[ϱ,h1]" and SM4 (S61)/(S74): "0 ≤ ∆ ≤ (1/N)·FQ ≤ ... ≤ (1/N)[λmax(h1) − λmin(h1)]²", for the cost `h⊗h` (quadratic) at fixed marginal. CFP Prop. 3.2 (classical, `1/N`). Jeronimo-Wu-Xu per `nv-novelty` [not re-read] | 2 for `K_2 = h⊗h` (TP26, ground-state marginals only); 2 classical | General `K_2` with the constant `t(K_2)`, attainment at even `N` | [read] |
| `bo-formation`: `E_F = lim L_N^S` (Schur yield) | vCGR Result 1 and Sec. VIII: the fixed-marginal Bose-symmetric hierarchy converges to the convex roof of polynomials of the Schmidt spectrum, and EoF is obtained "by linear programming" from polynomial approximants. Not the Schur yield. Matsumoto-Hayashi and Matsumoto 2007 as in `nv-novelty` [not re-read] | 1 | The statement `E_F = lim_N L_N^S` with the yield energy; the bound with no `λ_min`. vCGR have a different convergent hierarchy for `E_F` | [read] vCGR |
| `bo-limits` (draft): `E_C` needs exponentially many bosons | Nothing found in this topic. Hayden-Horodecki-Terhal is topic D | 0 | All of it | [read] searches only |
| `bo-freebose`: free thermal boson trace as a mixture of condensates | Carusotto-Castin, Gottlieb 2005 Prop. 3 per `nv-novelty` [not re-read]. Fannes-Spohn-Verbeure, J. Math. Phys. 21, 355 (1980): bibliographic data confirmed in Audenaert 2004 refs [7]; content [memory]. Raggio-Werner, Helv. Phys. Acta 62, 980 (1989): metadata only (the core.ac.uk copy was an HTML challenge page) | 2 (Gottlieb) | density on output rays, whole-state bound, as `nv-novelty` says | [memory]/[abstract] |
| `bo-schur`: yield on a condensate `N^{-1} Σ_λ log2 f^λ Tr(Π_λ σ^⊗N)` | vCGR Eq. (10): "tr(Π_λ ρ_A^⊗k) = f^λ sλ(spec ρA)" (weak Schur sampling) and Sec. III on the Schur-Weyl decomposition, used for polynomial bases, not yield | 1 (identity present, different use) | the yield bound and operator superadditivity; `nv-novelty` stands | [read] vCGR Eq. (10) |
| `rb-bosons`: circle, real condensates `D_a T D_a†`, Toeplitz | Doherty-Wehner 2012 (arXiv:1210.5048) abstract: "Our method is inspired by ... quantum de Finetti theorems. In particular, we prove a de Finetti theorem for a special class of real symmetric matrices to establish the existence of approximate representing measures for moment matrix relaxations." Real symmetric states and moment matrices, no fixed marginal, no roof | 1 | The rebit bosonic reading with Toeplitz structure; see topic A for the Toeplitz side | [abstract] and grep of intro |
| `qb-moments`: sphere moment matrix, positive and partially transposed positive | DPS hierarchy (Doherty-Parrilo-Spedalieri 2004, quant-ph/0308032, fetched; no "roof", no boson wording in the text [read, grep]); TMG: symmetric PPT states; vCGR Eq. (17) with `Ω_k^{T_l} ⪰ 0`. Exactness at degree 3 and failure at 4 is topic E | 1 | The sphere statement of exactness | [read] grep |

### The RDMFT statement about roofs, and how it differs from S3

What the RDMFT literature says [read]:

- Schilling 2018, abstract: "we then show that the ensemble functional follows instead as the lower convex envelop of
  the pure functional." Eq. (7): "Fe ≡ conv(Fp)." Text before Eq. (7) (column-interleaved extraction reassembled):
  "(7) namely states that Fe(γ) follows as the minimisation of Σi wi Fp(γi) with respect to all possible convex
  decompositions γ = Σi wi γi (0 ≤ wi ≤ 1, Σi wi = 1) involving only 1RDMs γi from P^1_N." This is a convex roof,
  of the pure functional `F_p` on the set of pure `N`-representable 1-RDMs. Fermions, any interaction, any `N`.
- BR20 p. 3 (bosons, dimer): "The corresponding ensemble functionals follow directly as the lower convex envelops";
  LS21 after Eq. (6): "the corresponding ensemble functional would follow as the lower convex envelop of the pure
  functional F [23]"; Lewin-Lieb-Seiringer 2019 (arXiv:1912.10424) Sec. 2.2: "F_L := Conv(F_LL) ... Here the convex hull
  means that it is the largest convex function below F_LL" (Lieb 1983 for DFT) [read]. The wording is that of a roof.
- Bosons: BR20: "for every 1RDM there exists a corresponding bosonic pure state ... Hence, in contrast to fermions
  ... the one-body pure N-representability problem is trivial", so `F_p` has the whole disc as domain.

The difference with S3, exactly:

1. In RDMFT the roof is taken **of `F_p`** (a function on all pure `N`-boson 1-RDMs), over decompositions of `γ` into
   1-RDMs of pure `N`-boson states. Its output `F_e` is the `N`-boson energy at fixed `γ` over **all** `N`-boson
   states. This is the repo's `L_N^pol`.
2. In S3 the roof is taken **of the condensate energy** `ψ ↦ ⟨ψ^⊗N|H_N|ψ^⊗N⟩` (the restriction of `F_p` to the rank-one
   1-RDMs, the extreme points of the domain), over decompositions of `ρ` into pure one-particle states. Its output is
   `R_f` (for `N ≥ deg f`, the repo's `bo-lift` Statement 1).
3. So `F_e = conv(F_p) ≤ conv(F_p|_{rank one}) = R_f`, and S3 says the gap closes as `N → ∞`. That equality of the
   two convexifications is not stated in the RDMFT papers except for the dimer (BR20 (B9) to (B11)), where convexity
   plus the values on the boundary circle (condensates) fix the limit.
4. The RDMFT papers fix the interaction (`W`, a two-body operator) and ask for `F` as a function of `γ` (Coulomb or
   Hubbard). S3 starts from a cost `f` on pure states and builds `H_N` from it, then asks for the roof `R_f`.

## 3. Connections found

Every source linking two or more of S1 to S5. Level is the highest for the combination.

| Source | Links | Level | Note |
|---|---|---|---|
| TMG 2015, Eq. (10) | S1, S2 (symmetric separable = mixtures of `Φ^⊗N`, ref. [23] Korbicz-Cirac-Lewenstein 2005, `[memory]` for that paper), S5 (PPT relaxation) | 1 | the author's ruling. Does not mention bosons, ground states or `N → ∞` convergence in its text (grep, no hit for "boson", "ground state", "Hamiltonian" in the relevant sense) |
| Tóth-Pitrik 2026, arXiv:2605.03022 v3 (24 Nov 2026) | S1 (QFI = 4 × roof of variance, quoted as "convex-roof representation"), S3 (energy minimum at fixed marginal, `E_g ≤ E_symsep(ϱ)`, `1/N`), S2 formal (mixtures of identical products) | 2 for a quadratic spin cost | closest quantum source to S3. Abstract: "bound the minimum energy of spin Hamiltonians over separable states with fixed single-particle reduced density matrices". See quotes below. Not found in `nv-novelty`; the abstract is dated May 2026 (v1) |
| vCGR 2026, arXiv:2610.37785 (27 Oct 2026) | S1, S2 ("de Finetti theorem for Bose-symmetric states"), S4 (EoF), S5 (SDP lower bounds `PLBk`, upper bounds `PUBk` by extraction and the repair (21)) | 1 | quotes in Section 2. Small sizes (two qutrits, `2×4`, `4×4` PPT examples); certification only to solver tolerance (they say "the solver precision" in Sec. V). Details for topic C |
| BR20, arXiv:2002.06943, App. B 2 | S2 (bosons), S3 (dimer only), RDMFT dual (A11) | 2 (dimer) | not about entanglement measures at all |
| Schilling 2018, arXiv:1812.09291 | S1-like (decomposition of 1-RDM into pure ones), S3's pure-to-ensemble relation | 3 for its own statement, not S3 | fermions; see Section 2 |
| CFP 2013 + Friesecke-Mendl-Pass-Cotar-Klüppelberg 2013 | S1 (measures on measures with barycentre), S2 (de Finetti, exchangeable), S3 (classical, mean-field limit, DFT) | 3 classical | Thm. IV.2 of the 2013 paper: "A pair density of form (20) is N-representable for all N if and only if it lies in the convex hull of the mean field densities" [read]. Quantum version missing |
| Audenaert 2004, quant-ph/0402076 | S2 (polynomials of degree `q` on states = operators on the symmetric subspace), S3 without fixed marginal (monotone `N`-boson eigenvalue chain to the mean-field value), S5 | 3 for the unconstrained polynomial maximum | Thm. 1 quoted above. The monotone eigenvalue chain `λmax(P_{q+n}(A ⊗ 1^⊗n))` is the "lowest eigenvalue of an `N`-boson matrix" device, 2004, without marginal constraint |
| Doherty-Wehner 2012, arXiv:1210.5048 | S2, S5 (de Finetti for convergence of moment hierarchies on the sphere, real case) | 2 (S2 for polynomial optimisation on the sphere) | no marginal |
| Brandão-Harrow 2013, arXiv:1310.0017 | S3 without marginal: mean-field ground-state energy via de Finetti | 2 for "mean field = product-state ansatz" | quote below. No roof, no fixed marginal |
| Weinbrenner-Rico-Goodenough 2026, arXiv:2601.23243 | S2, S5 for the geometric measure (hierarchies from several copies on the symmetric subspace) | 1 | abstract: "based on considering several copies of the pure state"; "complete" via de Finetti. Roof of geometric measure is listed as an application |
| Lewin-Lieb-Seiringer 2019, Sec. 2.2 | pure to ensemble = convex hull in DFT | 3 for DFT densities | not roofs of pure one-body states |
| Benavides-Riveros-Wasak-Recati 2024, arXiv:2311.12596 | RDMFT with the quantum Fisher information of bosonic ground states | 1 at most | abstract: "QFI matrix terms can universally be determined by the one-body reduced density matrix". Full text has no "roof" [read, grep]. QFI is 4 × roof of variance (Yu, Tóth-Petz), but they do not use it |
| Borsoni 2025, arXiv:2512.01722 | S1 (roof as a transport cost, "convex extension") | 1 | OT language, no bosons (grep of full text: no "boson", "de Finetti", "functional") |

### Quotations for the three closest sources

**Tóth-Pitrik 2026** [read]:

- Intro, p. 1: "Using the convex-roof representation of QFI and fixed-marginal separable-state optimization [15-17], we
  reduce the constrained many-body problem to a two-particle optimization".
- p. 1: "We prescribe the same marginal ϱ at every site and denote the compatible separable states by SepN(ϱ), with
  minimum energy Esep(ϱ). The smaller set SymSepN(ϱ) consists of mixtures of identical pure products, |Ψ⟩⟨Ψ|^⊗N, with
  minimum energy Esymsep(ϱ)."
- Theorem 1 (Eq. (2)): "For L = 1 and J1 = −J < 0 on any regular interaction graph, Esep(ϱ) = Esymsep(ϱ) = −J Np
  (⟨h1²⟩ϱ − FQ[ϱ,h1]/4) − N B⟨g⟩ϱ" (the extraction prints the same terms; I reassemble them).
- Proof of Thm. 1: "Each decomposition defines a symmetric separable state ω12 = Σk pk |Ψk⟩⟨Ψk|^⊗2 with both marginals ϱ."
- Theorem 2, Eq. (6): "(N−1)/N · FQ[ϱ,h1] ≤ FQ^(N)[ϱ,h1] ≤ FQ[ϱ,h1]" and: "The upper bound follows from the
  ground-state variational principle: the energy cannot exceed the separable minimum for its own marginal".
- "Equation (6) limits the relative underestimate to 1/N when the QFI is nonzero. The absolute error is at most
  [λmax(h1) − λmin(h1)]²/N."
- SM4: "Note that the de Finetti theorem also shows that the two-body reduced state approaches the set of separable
  states as N increases [38, 39]. In our setting, however, we additionally require the separable state to have the
  prescribed single-particle reduced state ϱ."; (S72) "...follows because ωN minimizes the energy among states with
  the same single-particle marginal ϱ."
- What is missing for S3: general `f`; marginals that are not ground-state marginals (Levy-Lieb search over all states
  with marginal `ϱ`); the words "bosons", "functional", "mean field"; ensembles; `E_F`. Their lower bound over all states
  with marginal `ϱ` is the two-body relaxation `E_LB(ϱ) = Np min_{ϱAB ∈ D2(ϱ)} ⟨HAB⟩` (SM3, (S48)).

**Benavides-Riveros et al. 2020** [read], App. B 2 "Ensemble functional for large N":

- "For each γLL the values of F_N^(e) at γLR = 0 and on the boundary of the disc Pp coincide in leading order in N.
  Due to the convexity of the ensemble functional this implies that F_N in the limit of large N is independent of γLR
  and follows as lim_{N→∞} (2/N²)(F_N^(e)[γLL,γLR]) − 1 = 4(γLL − 1/2)² (B11). As a matter of fact, since the minor
  radius 1/2N of the black filled ellipses ... is getting smaller and smaller for increasing N, the pure and ensemble
  functionals coincide in the limit N → ∞."
- The boundary values (B9) are condensate energies: "|Ψ⟩ = (1/√N!)(b†ϕ)^N|0⟩ ... F_N^(e)[D = 0, ϕ] = ⟨Ψ|Ŵ|Ψ⟩".
  A convex function that equals the boundary values at the two points with equal `γLL` is the convex envelope of the
  boundary values; I checked that (B11) has that property. The paper does not say "convex envelope of the condensate
  energy", so I grade the identification level 2 for this example and level 1 in general.

**Brandão-Harrow 2013** [read], Sec. 1: "In quantum many-body physics this approximation [a product state ansatz] is
commonly refereed to as mean-field theory"; Sec. 2: "For rotationally symmetric models this can be rigorously established
[52] using the standard quantum de Finetti Theorem [26]."

## 4. Corrections to `nodes/nv-novelty.md` and to node remarks

1. **`bo-lift`, "Tóth-Moroder-Gühne ... closest prior result".** Under the brief's scale: TMG is level 1. The bosonic
   RDMFT papers define `L_N^pol` as `F^(e)` (a definition; Eq. (4) of BR20) but never connect it to roofs: level 1
   for the roof reading, level 2 for the dimer only. `nv-novelty` item 2 says "the level is the bosonic RDMFT
   functional" without this qualification. The identification is the repo's own, and it is correct as mathematics.
2. **Missing sources in `nv-novelty` for `bo-lift`:** Tóth-Pitrik 2026 (closest quantum source at fixed marginal,
   energy language, `1/N`); van Cleemput-Gühne-Rico 2026 (fixed-marginal Bose-symmetric hierarchy converging to the
   roof, EoF included); Audenaert 2004 Thm. 1 (monotone `N`-boson eigenvalue chain converging to the mean-field value,
   no marginal); Brandão-Harrow 2013 (mean field via de Finetti); Doherty-Parrilo-Spedalieri 2004 (symmetric extension
   hierarchy). Korbicz-Cirac-Lewenstein 2005 (ref. [23] of TMG, symmetric separable states are mixtures of `Φ^⊗N`)
   [memory].
3. **"The monotone chain in `N`" is listed as new** in `nv-novelty` (`bo-lift`). vCGR states "the bound is
   nondecreasing in k (Appendix C)" for the PPT-symmetric-extension programme (level 1 for the exact `L_N`), and
   Audenaert Thm. 1 has the free-marginal monotone chain. The chain for the exact bosonic level `L_N^pol` is the repo's.
4. **`bo-gap`.** BR20 (B10) as `nv-novelty` says. Also: the bound `-1/(N-1)` is the standard bound for symmetric
   states from `⟨J_z²⟩ ≥ 0` [memory], and TP26 SM4 (S66) has a related inequality for all permutation-invariant
   states. The node's novelty is the odd case and uniqueness.
5. **`bo-twobody`.** TP26 (S61) and (S74) give an error `[λmax(h) − λmin(h)]²/N` for the quadratic cost `h⊗h` at fixed
   marginal. This is the first quantum statement of that shape I found; the node should name it.
6. **`bo-lastparticle`.** vCGR Eq. (21) is a quantum exact-barycentre repair (needs `supp ρ ⊆ supp σ`, no rate).
   `nv-novelty`'s statement "no quantum source with exact mean was found" is true for rates, false in the loose sense.
7. **`nv-novelty` on BR20 App. B 2.** It says the paper "already shows the large-`N` convergence to the convex
   envelope of the condensate energy for the two-mode dimer". The convex-envelope wording is not in the paper;
   the argument in (B9) to (B11) is equivalent. Fine as a gloss, wrong as a quotation.
8. **The Liebert thesis sentence** ("even the analogue of the Hartree-Fock functional has not been established yet",
   2022) is evidence that the RDMFT community had not identified the condensate functional as a mean-field
   functional. It should be cited if the introduction says that the roof is the mean-field functional of bosonic RDMFT.
9. **Leads of the brief not verified or not found:**
   - Doherty-Parrilo-Spedalieri: verified (quant-ph/0308032), no roof or boson reading.
   - Liebert-Schilling and later: verified for nine papers, no mention of convex roofs (Section 5).
   - Schilling 2018 on "the convex-roof form of the fermionic functional": verified as `F_e = conv(F_p)`. The paper never
     writes "roof".
   - Valone 1980, Levy 1979, Lieb 1983: only through citations in Schilling 2018 and Lewin-Lieb-Seiringer [read, as
     cited]; not fetched (not on arXiv).
   - Raggio-Werner 1989: bibliographic data confirmed; text not read. Fannes-Spohn-Verbeure 1980: bibliographic data
     confirmed (reference [7] of Audenaert 2004), text not read. Both are mean-field theory papers about product
     states; their relevance is [memory].
   - Christandl-König-Mitchison-Renner: read Thm. II.8 ("ξ^k is ε-close to P(k)(C^d), for ε := 2dk/n").
   - Berezin 1975, Lieb 1973: not read ([memory], bibliographic data for Lieb confirmed by search).
   - Aschieri-Ruba-Solovej: exists as arXiv:2508.19968, read intro.
   - Cotar-Friesecke-Pass: read.

## 5. Searches (engine, query, date 2026-12-13; all queries contain only public bibliographic terms)

Engines: WebSearch (standard mode) = W; OpenAlex API title/abstract search = OA-ta; OpenAlex full-text = OA-ft;
OpenAlex citing-work lists = OA-cit; arXiv API (rate-limited mid-session) = AX. Scite MCP: refused (needs paid
plan). Semantic Scholar API: HTTP 429. Consensus: not used.

| Engine | Query (abridged) | Result |
|---|---|---|
| W | Schilling "Relating the pure and ensemble density matrix functional" convex roof | found 1812.09291; no "roof" |
| W | convex roof entanglement of formation bosonic ground state energy fixed one-particle density matrix functional | BR20; nothing connecting |
| W | Schilling RDMFT bosons convex roof entanglement measure N-representability mean-field limit | Liebert, Wang-Schilling 2601.01652; nothing connecting |
| W | "entanglement of formation" "Levy-Lieb" OR "constrained search" ... | nothing connecting |
| W | convex roof ... de Finetti symmetric extension fixed marginal energy minimization | nothing |
| W | quantum optimal transport entanglement of formation convex roof multi-marginal ... DFT | Borsoni 2512.01722, no DFT link |
| W | Aschieri Ruba Solovej optimal remainder | found 2508.19968 |
| W | Raggio Werner mean field systems 1989 | bibliographic data; PDF not obtainable |
| W | Lieb classical limit of quantum spin systems 1973 | bibliographic data |
| OA-ta | "convex roof" "density functional"; "convex roof" "reduced density matrix functional"; "entanglement of formation" "density matrix functional theory"; "convex roof" Hartree mean-field limit; "convex roof" "ground state" "one-particle reduced density matrix" | only Tóth-Pitrik 2026 hits the second; Ding-Schilling 2020 and Ding thesis hit the others (convex roof used for entanglement, not for the functional) |
| OA-ta | "de Finetti" "Levy-Lieb"; "quantum de Finetti" "one-body density matrix"; "reduced density matrix functional theory" "de Finetti"; "symmetric extension" "ground state energy" separable fixed marginal; "mean-field" "constrained search" bosons ...; "convex hull" "condensate" "universal functional" | Friesecke-Gerolin-Gori-Giorgi 2022; Rougerie 2016; Tóth-Pitrik 2026; no further |
| OA-ta | "entanglement of formation" "de Finetti"; "entanglement cost" "symmetric subspace" bosons condensate; "entanglement of formation" "symmetric extension" limit; "convex roof" "de Finetti"; "convex roof" "bosonic"; "convex-roof" "mean-field" | vCGR 2026, Weinbrenner 2026, Mathé-Usui-Gühne 2026, Audenaert 2004, Brandão-Harrow 2012 and 2013, Tóth-Pitrik 2023 and 2026; none states S3 |
| OA-ft | "convex roof" with "one-particle reduced density matrix" (4 hits), "Hohenberg-Kohn" (0), "Levy" "constrained search" (0), "entanglement of formation" "constrained search" (2), "Bose-Einstein condensate" (73), "Gross-Pitaevskii" (3) | the 4 and 2 hits read by title: fermionic entanglement, libCreme; none about RDMFT |
| OA-cit | citers of TMG (124), Schilling 2018 (77), BR20 (42), Liebert et al. 2023 (38), CFP (about 40 shown), LNR | scanned by title. From TMG's citers: Tóth-Pitrik 2026, vCGR 2026, Weinbrenner et al. 2026, Carrijo et al. 2021, Zhu et al. 2025. From the RDMFT side: none cites a convex-roof paper except Benavides-Riveros-Wasak-Recati 2024 (QFI) and Wang et al. (geometry); from CFP: Lewin 2018, Lewin-Lieb-Seiringer 2022, Jex-Lewin-Madsen 2023 (classical DFT), none with entanglement |
| AX | title queries for 6 papers | blocked by HTTP 429 after the first batch; replaced by OA metadata |

Full texts grepped for "roof", "entanglement of formation", "mean-field", "convex envelope" [read]: Schilling 2018; BR20;
LS21; Liebert thesis 2022; Liebert-Chaou-Schilling 2023; Liebert-Schilling NJP 2023 (2204.12715);
Liebert-Castillo-Labbé-et al. 2021 (2106.03918); Benavides-Riveros-Wasak-Recati 2024; Wang 2025; Wang-Schilling 2026;
Wang-Liebert-Penz 2026. Result: no occurrence of "roof" or "entanglement of formation" except in Ding-Schilling 2020
(entanglement of fermionic molecules, no functional) and the QFI papers. "Mean-field" appears only as contrast with
RDMFT or for the dimer.

Not searched (time): Google Scholar, INSPIRE, Mathematics Genealogy, MathSciNet, the Raggio-Werner and
Fannes-Spohn-Verbeure texts, Korbicz-Cirac-Lewenstein 2005, Stroud-type papers on "bosonic extension" in
entanglement (Zhu et al. 2022 is local, abstract only: "pure bosonic extension" approximates the set of separable
states from outside; no roof).

## 6. New local sources

Created by this reader under `refs/` (each with `paper.pdf`, `paper.txt`, `abstract.txt`, the abstract file being the
arXiv API record where it was fetched before the rate limit):

- `toth-2015-convex-roof-evaluation-1409.3806`
- `benavides-riveros-2020-bosonic-rdmft-2002.06943`
- `liebert-2021-functional-theory-bosons-2010.06634`
- `liebert-2021-excited-states-rdmft-2106.03918`
- `liebert-2022-bosonic-rdmft-foundations-2205.02635`
- `liebert-2023-refining-relating-functional-theory-2301.10193`
- `liebert-2023-exact-one-particle-bosonic-excitations-2204.12715`
- `schilling-2018-pure-ensemble-functional-1812.09291`
- `lewin-2013-definetti-bosonic-1310.2200`
- `lewin-2019-universal-functionals-dft-1912.10424`
- `cotar-2013-infinite-body-ot-1307.6540`
- `friesecke-2013-n-density-representability-ot-1304.0679`
- `friesecke-2022-strong-interaction-limit-dft-2202.09760`
- `christandl-2006-one-and-a-half-definetti-quant-ph-0602130`
- `chiribella-2010-estimation-cloning-1010.1875`
- `aschieri-2025-optimal-remainder-cpn-2508.19968`
- `audenaert-2004-quantum-global-optimisation-quant-ph-0402076`
- `doherty-2004-complete-family-separability-quant-ph-0308032`
- `toth-2026-qfi-separable-energy-minima-2605.03022`
- `benavides-riveros-2024-qfi-rdmft-2311.12596`
- `wang-2025-geometry-functional-theories-2511.14822`, `wang-2026-bosons-geometry-2601.01652`,
  `wang-2026-unified-functional-theories-2606.06676`
- `ding-2020-correlation-paradox-2001.04858`

Folders of other readers that I used (their names): `vancleemput-2026-schur-weyl-entanglement-measures-2610.37785`,
`weinbrenner-2026-complete-hierarchies-geometric-measure-2601.23243`, `brandao-2013-product-state-1310.0017`,
`doherty-2012-hypersphere-hierarchies-1210.5048`, `navascues-2009-symmetric-extensions-0906.2731`,
`borsoni-2025-metric-convex-extensions-ot-2512.01722`. I removed five folders I had made that duplicated these.
`refs/README.md` was not edited. Working files: `scratch/prior-art-B/` (fetch and query scripts, citation lists).

## 7. For the author

You can say, honestly and with the sources named, that the pieces are old: the roof of a polynomial cost as a
minimum over symmetric separable states with fixed one-particle marginal is in Tóth-Moroder-Gühne (2015); the
mean-field energy as a limit of `N`-body quantities by de Finetti is standard (Brandão-Harrow, Audenaert 2004, Lewin-Nam-Rougerie);
the pure-to-ensemble relaxation as a convex envelope is standard in RDMFT (Schilling 2018, Eq. (7)) and in DFT
(Lieb); the classical version of the whole chain, measures with fixed barycentre, the `N`-body problem at fixed marginal,
de Finetti, a `1/N` rate, and the Hohenberg-Kohn motivation, is Cotar-Friesecke-Pass (2013). Two special cases of your
S3 are already in print in a quantum setting: the Bose-Hubbard dimer (Benavides-Riveros et al. 2020, App. B 2) and the quadratic
ferromagnetic spin cost at ground-state marginals with a `1/N` bound (Tóth-Pitrik 2026). A third neighbour you
should cite is van Cleemput-Gühne-Rico 2026: the same fixed-marginal Bose-symmetric hierarchy, with convergence to the
roof and entanglement of formation, but no boson or ground-state reading. What I could not find, in the searches
above, is a statement that a general convex roof, or `E_F`, is the bosonic ground-state energy at fixed one-particle
density matrix, or a mean-field limit of it, in the quantum setting, with that identification written in words or as a
theorem. That is a statement of absence in about thirty searches, weak evidence: the identification is close to many
neighbours, a reader who knows both fields could supply it, and I cannot exclude a lecture note or a thesis chapter.
If you write that you claim no priority and that the synthesis seems new to you, the sentence is safe as long as it is
about the combination, and it names TMG, Tóth-Pitrik, vCGR, BR20 and CFP as the sources that each hold part of it.
