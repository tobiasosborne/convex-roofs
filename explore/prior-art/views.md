# Topic E: other views, closed forms and the two examples

Reader E (Claude Sonnet 5.5), 2026-12-13. Brief: `explore/prior-art/BRIEF.md`. Flags: `[read]` = passage read in the
fetched full text (location given); `[abstract]` = abstract or title only; `[memory]` = not fetched, a lead only;
`[derived]` = a short hand computation made here, shown. Levels 0 to 3 as in the brief, never rounded up.

**No level 2 or 3 statement of S3, S4 or S6 was found in this topic.** What was found is a level 3 statement of the
sphere moment matrix as a partial transpose, with exactness through three qubits and failure at four, in
Bohnet-Waldraff, Braun and Giraud 2016 and 2017 (about separability, not about roofs), and a level 3 statement of the
two-rebit closed form in Caves-Fuchs-Rungta 2001.

## 1. Verdicts (topic E sources only)

| Claim | Highest level | Source and location | Quotation |
|---|---|---|---|
| S1 measures (primal) | 2 | Brody-Hughston, *Geometric quantum mechanics*, quant-ph/9906086, Sec. 15 `[read]` | "the density matrix ρ_αβ, which is the lowest moment of the projection operator in the state ρ(x), does not in general contain all the information of the system when we are dealing with nonlinear observables. This follows from the fact that the information of a generic state ρ(x) is contained in the set of all the moments" |
| S1, same, newer words | 2 | Anza-Crutchfield, arXiv:2008.08682, Introduction `[read]` | "geometric quantum states ... are specified by a probability distribution on the manifold of quantum states"; "this fact is often addressed by declaring density matrices with the same barycenter equal" |
| S1 (dual, hull, no quantum words) | 2 to 3 | Oberman-Silvestre, arXiv:1007.0773, Introduction, Eq. (CE), Sec. 4 and Thm 5.1 `[read]` | "u(x) = sup{v(x) \| v convex, v(y) ≤ g(y) for all y ∈ ∂Ω}"; "In this last definition, the set of convex functions v can be replaced with the set of affine functions"; Sec. 4: the value function "u(x) = min J(x, θ(·))", with "J(x, θ(·)) ≡ E_x[g(x_τ)]" |
| S1, roof as a hull of a function | 2 | Vollbrecht-Werner, quant-ph/0010095, Sec. III A, Eqs. (30)-(31) `[read]` | "cof is the largest convex function, which is ≤ f at all points, where f is defined"; "E_F(ρ) = (coE)(ρ)" |
| S1, circle case (convex hull of a trigonometric curve is a Toeplitz spectrahedron) | 3, in convex geometry | Sanyal-Sottile-Sturmfels, *Orbitopes*, arXiv:0911.5436, Thm 5.2 and Cor. 5.3 `[read]` | "Corollary 5.3 (cf. Henrion [19]). The convex hull of any trigonometric curve is a projected spectrahedron." |
| S2 bosons (states) | 3 | Bohnet-Waldraff, Braun, Giraud, PRA 96, 032312 (2017), arXiv:1704.02277, Sec. II and Eq. (6) `[read]` | "a symmetric state is separable if and only if its tensor representation can be written as X_{μ1μ2...μN} = Σ_j w_j n^{(j)}_{μ1} ··· n^{(j)}_{μN}" |
| S2, sphere moment matrix is a partial transpose; exact for N=2,3; fails at N=4 | 3 (about separability) | same, Sec. IV C, Theorem 3, Sec. V, Eq. (39) `[read]` | "the necessary condition M_k(y) ≥ 0 ... turns out to be equivalent to the positivity of the partial transpose of ρ with respect to the k first qubits"; "for four qubits there exist entangled symmetric states with a positive partial transpose [44]" |
| S3 density functional | 0 | searches in Sec. 5 | none of the topic E sources mentions a ground state, an energy, a density functional or a mean-field limit |
| S4 entanglement | 0 for the bosonic form; E_F as a roof is classical | Caves-Fuchs-Rungta 2001, quant-ph/0009063, Eqs. (1.5), (3.1), (3.2) `[read]` | "E(ρ_AB) = H((1+√(1−C²(ρ_AB)))/2), where C(ρ_AB) = \|tr(τ)\| = \|tr(ρ_AB σ_y ⊗ σ_y)\|" |
| S5 algorithm (certified interval) | 0 | none in this topic; BWBG 2017 give a certificate of entanglement or separability from a hierarchy of SDPs, not an interval for a roof | see Sec. 3 |
| S6 chain | 0 | none | |

## 2. Topic table

Levels refer to the repo's statement. "Beyond" says what is left of the repo's statement after the closest source.

### 2.1 The two rebits and the rebit

| Repo statement (node) | Closest prior statement | Level | What the repo has beyond it | Flag |
|---|---|---|---|---|
| `rb-formation` Stat. 1: for the real states on span{00,11}, `R_f(m) = E_F(ρ) = F(\|x\|)`, `F(s) = h_2((1+√(1−s²))/2)`, ends of the horizontal chord attain it | Caves-Fuchs-Rungta (CFR), Sec. III, Eqs. (3.1)-(3.2): "E(ρ_AB) = H((1+√(1−C²(ρ_AB)))/2) ... C(ρ_AB) = \|tr(τ)\| = \|tr(ρ_AB σ_y ⊗ σ_y)\|". [derived] For ψ = cos(θ/2)\|00⟩ + sin(θ/2)\|11⟩ one has σ_y⊗σ_y\|00⟩ = −\|11⟩ and σ_y⊗σ_y\|11⟩ = −\|00⟩, so ⟨ψ\|σ_y⊗σ_y\|ψ⟩ = −sin θ and `tr(ρ σ_y⊗σ_y) = −x` for `ρ = (I+zZ+xX)/2` on that span. So CFR's C is \|x\| and their E is `F(\|x\|)`. | 3 | The identity of the repo's closed form with CFR's is a special case of the CFR formula. Beyond: the drawing on the disc, the chords `x = const`, the statement that complex ensembles do no better (CFR do not need it, because Wootters 1998 is the complex case) | `[read]` + `[derived]` |
| `rb-closed`, `rf-flat`: a roof of the form `h∘c` with `c` flat is `h(R_c)` | CFR Sec. II: "there is a pure-state ensemble such that the preconcurrence of every member of the ensemble is tr(τ) and, hence, the concurrence of every member of the ensemble is \|tr(τ)\|"; Eq. (2.23)-(2.24): "The inequality follows from the convexity of the function E(C), and the immediately following equality follows from the monotonicity of E(C)". Uhlmann 2000 (quant-ph/9909060), Cor. 4: "ρ → f(C_Θ(ρ)) and ρ → f(F_Θ(ρ)) are roofs over Ω for every function f(x) defined on the unit interval" and "To preserve convexity it suffices that f is convex and increasing." | 3 | The node's general `h∘c` with an arbitrary flat `c`, if not already in Uhlmann Cor. 4 (nv-novelty says it is); nothing more found | `[read]` |
| `rb-real`: real roof against qubit roof; when they agree, and an example where they do not | CFR Eq. (1.7): "E_R(ρ_AB) ≥ E_C(ρ_AB) ≥ D_C(ρ_AB) ≥ D_R(ρ_AB)"; Sec. III, class (3.6) `ρ = ¼(I⊗I + α σ_y⊗σ_y)`: "these states are complex separable, but real entangled". Also Eq. (3.5): "C_W(ρ_AB) = max(0, \|ν_1\| − \|ν_2\| − \|ν_3\| − \|ν_4\|) ≤ C(ρ_AB)" | 3 for the phenomenon (real roof ≥ complex roof, with a strict gap) | The repo's example is on one rebit, `g = 1 − y²` (real roof 1, qubit roof `\|m\|²`), a different example of the same inequality. Not found in CFR or in its citers (Sec. 5) | `[read]` |
| `rb-setup`, `rb-real`: rebit states fill a disc, pure states form the circle, an ensemble is a measure on the circle with `c_1 = m` | CFR Sec. I: "The three-dimensional space of real, symmetric matrices is spanned by the unit matrix I and two Pauli matrices, σ_x and σ_z" (the disc, as a vector space). Measures on pure states with the density matrix as first moment: Brody-Hughston Sec. 15 and Anza-Crutchfield (Sec. 1, row S1). | 1 for the disc picture with measures on the rim; 2 for measures on `CP^{n}` with barycentre ρ | Drawing the rebit disc with ensembles as measures on the rim and the roof on it. No source found that draws it (reader A reports the same, `measures.md`) | `[read]` |
| `rb-toeplitz` (vital): the roof of a trigonometric polynomial of degree k is one SDP of size k+1 over positive Toeplitz matrices; dual: contact set = zeros of a square `\|q\|²`; atoms from the kernel | (a) Sanyal-Sottile-Sturmfels, Thm 5.2: "The universal Carathéodory orbitope C_d is isomorphic to the spectrahedron consisting of positive semidefinite Hermitian Toeplitz matrices with ones along the diagonal"; Cor. 5.3 (above); Sec. 5 intro: "The coorbitope cone (2.3) dual to such a Carathéodory orbitope consists of non-negative trigonometric polynomials." Their Introduction: "if an orbitope admits a representation (1.1) then it is easy to maximize or minimize a linear function over that orbitope." The lower hull of `(cos θ, sin θ, f(θ))` is a face of the convex hull of a trigonometric curve. (b) Qian-Zhang 2026, arXiv:2611.24473, Sec. 2: "By the Carathéodory-Toeplitz theorem, every PSD Toeplitz matrix is decomposable when there is a single group (k = 1)". | 3 for the Toeplitz description of the hull (convex geometry, no quantum reading); 1 for "this is a roof SDP" (the hull is a projected spectrahedron, the roof is its lower boundary, nobody says so) | The reading as a roof of a quantum cost on the disc, the chords and polygons, the atom bounds `k`. Carathéodory-Toeplitz itself is classical `[memory]` (1911) and is the hypothesis, not the result | `[read]` |
| `rb-bosons`: mixtures of real condensates are exactly `D_a 𝕋 D_a†` | Qian-Zhang, Intro: "We call them Toeplitz states, because their matrix elements depend only on differences of Hamming weights and the coefficients form a multi-level Toeplitz matrix" (mixtures of products of equatorial coherent states `\|θ⟩^{⊗m}`, weights real, possibly negative). A rotation of the Bloch sphere takes the real great circle to the equator, so for one group of qubits and positive weights this is the repo's statement. | 2 | The `N`-boson reading and the levels `L_N`; the equatorial case with positive weights is the special case `k = 1` of their class. Qian-Zhang do not consider costs or roofs | `[read]`, rotation `[derived]` |
| `rb-schur` (Schur/Verblunsky parameters) | not searched | 0 (not searched) | | none |
| `rb-analysis`, `an-equation`: the roof is the largest convex function below `f`; unique solution of `λ_low(D²u) = 0` in the touching test sense; on the disc and the ball | Oberman-Silvestre 2011, Intro: "The convex envelope, u, of given boundary data, g, on a bounded domain, Ω ⊂ R^n, with boundary, ∂Ω, is the solution of the following fully nonlinear and degenerate elliptic Partial Differential Equation, (PDE) λ_1[u](x) = 0, for x in Ω, (D) u(x) = g(x), for x ∈ ∂Ω." Thm 5.1: "Consider (PDE),(D), for Ω = B_1 ⊂ R^n. If the boundary data g is C^{1,α} on ∂Ω = S_1 ... then the convex envelope u is C^{1,α} in B_{1/2}." | 3 as analysis. With `n = 2` this is the rebit disc, with `n = 3` the Bloch ball: the pure states are exactly `∂B_1`, so the roof of a cost `f` on pure states is their `u` with `g = f`. | The reading as quantum roof, the finite-rank faces, the qutrit non-uniqueness, the explicit circle and sphere paragraphs. The node's own remark already says "Statement 1 is their classical boundary-value problem on the rebit disc" (`nodes/rb-analysis.md` last section), which is right | `[read]` |
| `rb-symplectic`, `qb-symmetry`: moment map of the unitary group is `ψ ↦ P`; hyperbolic symmetry of the disc and ball | Not read. Leads: Sawicki-Oszmaniec-Kus, *Convexity of momentum map, Morse index, and quantum entanglement*, Rev. Math. Phys. 26 (2014): "Using geometric invariant theory (GIT) and momentum map geometry, we propose a way to divide the space of all SLOCC classes" | 0 for roofs (abstract only) | | `[abstract]` |

### 2.2 The qubit and the sphere moment matrix

| Repo statement (node) | Closest prior statement | Level | What the repo has beyond it | Flag |
|---|---|---|---|---|
| `qb-moments` Stat. 1: for `N = 2j`, `M_j(L) = L(hh†)` is an invertible congruence of `Γ_{2j}^{T_[j]}` | Bohnet-Waldraff-Braun-Giraud 2016, arXiv:1606.07635, abstract: "We construct a matrix from the tensor representation of the state and show that it is similar to the partial transpose of the density matrix written in the computational basis." Same authors 2017, Sec. IV C: "Then, up to a constant numerical factor, the matrix T is similar to the partial transpose of the density matrix in the computational basis for the partition into two sets of k qubits each [29]. Moreover, T has some recurring rows and columns, which when removed yield exactly the moment matrix M_k(y)." | 3 | The identity is the same. Beyond: the repo's occupation (Dicke) coordinates and printed entries, and the reading as a cost relaxation. The repo's node cites the 2016 paper (Eqs. (7)-(9), (14), (25), (33)-(34)) but **not the 2017 paper**; see Sec. 4 | `[read]` |
| `qb-moments` Stat. 1, last sentence: imposing positivity of every `Γ_N^{T_[k]}` and the mean gives a lower bound for the roof whenever `N ≥ deg f` | Tóth-Moroder-Gühne 2015 (Observation 1, Eq. (8): "E_lin^(ppt)(ρ) = min Tr(AAA′ ω_12), s.t. ω_12 symmetric, PPT, ω_1 = ρ"). Tóth-Gühne 2009 define the PPT extension: "We define the PPT symmetric extension of an N-qubit state ρ_N as a symmetric M-qubit state, ρ_M such that ρ_N = Tr_{N+1,N+2,...,M}(ρ_M), and all bipartitions of ρ_M are PPT. If there is an M for which such an extension does not exist then our state is entangled." | 1 for the roof statement (TMG, as the brief rules); 3 for the entanglement-detection hierarchy (Tóth-Gühne 2009, DPS 2004) | Nothing in these is a lower bound for a general polynomial cost on the sphere with the mean fixed, except TMG's own `N = 2` entropy cost. The sphere polynomial cost of degree `N` with all cuts is the repo's, and it is a form of TMG Eq. (8) | `[read]` |
| `qb-moments` Stat. 2: "At degree three the two displayed tests Γ_3 ≥ 0 and Γ_3^{T_[1]} ≥ 0 are together necessary and sufficient" | Eckert-Schliemann-Bruß-Lewenstein 2002, quant-ph/0203060, Thm 6.2 and Sec. 6.3 (below). BWBG 2017, Sec. V: "Rewriting the above theorem for N = 3 in the language of K-tms problems, this yields a theorem for a special case of a tms. ... we directly get a necessary and sufficient condition for a tms problem of degree d = 3 to admit a representing measure supported on the unit sphere of R^3. ... This result does not appear to have been known previously in the tms literature." | 3 (representing measure on the sphere, degree three) | A cost reading only | `[read]` |
| `qb-moments` Stat. 3: first failure at degree four | Tura-Augusiak-Hyllus-Kus-Samsonowicz-Lewenstein 2012, arXiv:1203.3711, abstract: "We solve the open question of the existence of four-qubit entangled symmetric states with positive partial transpositions (PPT states)." Generic ranks "(5, 7, 8)". Tura et al. 2018, arXiv:1706.09423, App. E.1, Eq. (105): "A four-qubit PPT-entangled symmetric state with a closed analytical form." | 3 for failure of the test at `N = 4` | The latitude obstruction, the explicit quartic cost `f`, the exact bracket `0.000511033172003 ≤ R_f(0) ≤ 0.000511033172006` and the five-boson certificate. I did not check those numbers (they are the repo's; the state is Tura 2018 Eq. (105) according to the node) | `[read]` for the literature |
| `qb-moments` Stat. 4: more bosons repair it; a finite N attains the roof for a given cost and mean | Tóth-Gühne 2009 (above); Doherty-Parrilo-Spedalieri 2004 (local copy `doherty-2004-complete-family-separability-quant-ph-0308032`, not read by me); BWBG 2017 Conclusions: "if at a given order k of the extension the SDP is feasible, one checks whether the rank of the extended moment matrix is the same as the one at order k − d_0 ... If so, the state is separable and one obtains its explicit convex decomposition into product states." | 3 for entanglement detection and decomposition by the moment hierarchy (a flat-extension rule, Curto-Fialkow); for a linear cost (a roof) the same hierarchy is Lasserre's `[memory]` | The exact finite-convergence argument on the sphere (Scheiderer, as the repo says); a certified five-boson example | `[read]` |
| `qb-moments` Stat. 4 on the circle: every feasible circle list has a representing law and extends to every order | Qian-Zhang Sec. 2 (above), Sanyal et al. Thm 5.2 | 3 (Carathéodory-Toeplitz) | | `[read]` |
| Dicke-diagonal special case (not a repo node) | Yu 2016, arXiv:1501.02957, abstract: "multi-qubit quantum states with Dicke states being its eigenvectors is separable if and only if two related Hankel matrices are positive semidefinite ... such state is separable if and only if it's partial transpose is non-negative, which confirms the conjecture in [Wolfe, Yelin, Phys. Rev. Lett. (2014)]". Gulati-Nechita-Pellegrini 2026, arXiv:2602.15800, abstract: "This dictionary maps separability to completely positive tensors, the PPT property to moment tensors". | 3 (for measures that are invariant under rotation about the z axis) | The repo's failing state at `N = 4` is **not** Dicke diagonal (it carries a (1,4) coherence), so there is no conflict with Yu | `[read]` |
| `qb-formation`: `E_F` of every rank-two two-qubit state drawn in the Bloch ball | Wootters 1998 (formula, via CFR Eq. (2.4): "C_W(ρ) = max{0, √λ_1 − √λ_2 − √λ_3 − √λ_4}"); for the ball picture none found | 3 for the value; 0 for the picture. Wootters 1998 itself was not re-read here (local copy absent in this checkout), only as quoted in CFR | | `[read]` (CFR's quotation) |
| `qb-setup`: a preparation is a measure on the sphere with mean `r` | Bohnet-Waldraff et al. 2016, Eq. (7)-(8) (classical spin states): "ρ = ∫dα P(α)\|α_j⟩⟨α_j\|"; "X_{μ1μ2...μN} = ∫_S dn P(n) n_{μ1} n_{μ2} ... n_{μN}" | 3 (for the symmetric subspace) | | `[read]` |

### 2.3 Closed formulas and the other views

| Repo statement (node) | Closest prior statement | Level | Beyond | Flag |
|---|---|---|---|---|
| `rf-ratio` with `C = I`: `R_{Var(A)} = F_Q/4` | Yu 2013, arXiv:1302.5311, Eq. (4): "min_{φ} σ^φ_ρ(H) = F_ρ(H)/4"; "In sum, we have constructed a special ensemble for a given mixed state in which the averaged variance of a given observable attains its minimal value, which equals exactly to the quantum Fisher information, proving that the the convex roof of variance equals to the quantum Fisher information." Tóth-Petz 2013, arXiv:1109.2831, abstract: "For rank-2 density matrices and operators with zero diagonal elements in the eigenbasis of the density matrix, we prove analytically that the quantum Fisher information is four times the convex roof of the variance." | 3 | General denominator `C` (not searched beyond nv-novelty) | `[read]` |
| `rf-fisher`: Fisher roof as the least within-condensate noise; the two-copy form `min tr(K_A ω)` over separable `ω` with both marginals ρ | TMG 2015, Supplement: "the quantum Fisher information is, apart from a constant factor, the convex roof of the variance [41]", "A very good lower bound can be obtained if we optimize over PPT states"; Eq. (S23): "F_Q[ρ, A] = 4 min Σ p_k (ΔA)²_{Ψ_k}" | 1 for the two-copy symmetric form (TMG, the brief's ruling); 3 for the Fisher roof itself | The boson/Bogoliubov reading `Var = Var_μ + N^{-1} tr(K_A Γ_2)` is not claimed by any source found | `[read]` |
| `rf-flat` | Uhlmann 2000, Thm 1 and Thm 2: "Theorem 2: C_Θ is the largest convex function and F_Θ is the smallest concave function on the state space coinciding with \|⟨ψ\|Θ\|ψ⟩\| at the pure states." Sec. V picture: "Assume a real number g = g(π) is given for every pure state π. The idea is to think of a wall, made of straight lines starting from π and terminating at g(π)π. The demand is, to cover the state space Ω by a roof, founded upon the wall, which is as flat as possible." | 3 | | `[read]` |
| `rb-closed` quadratics, `cos 3θ`, `cos 4θ`, entropy cost | quadratics: Yu 2013, TMG; entropy cost: CFR; `cos 3θ` and `cos 4θ`: nothing found | 3 for quadratics and entropy; 0 for `cos 3θ`, `cos 4θ` (a polynomial hull of a trigonometric curve; Sanyal et al. Fig. 3 draws hulls of such curves, e.g. `(cos θ, sin 2θ, cos 3θ)`, as `[read]` geometry) | | `[read]` |
| `sy-count`: weights of ensembles of ρ (Schur-Horn); Scrooge law as a uniformly random frame | Wootters 2018, arXiv:1808.05179, Intro: "for any given density matrix representing more than a single pure state, there are infinitely many ensembles described by that density matrix; let us call them ρ-ensembles." "the ρ-ensemble minimizing the accessible information was called the Scrooge ensemble ... in a 1994 paper [4]". McGinley-Schuster 2025, arXiv:2511.17172: "S_ρ is defined as the unique, maximally entropic ensemble of pure states whose first moment, E_{ψ∼S_ρ}\|ψ⟩⟨ψ\|, is equal to ρ" | 2 for "ensembles with a given first moment" | The count and Duistermaat-Heckman reading: not checked (nv-novelty cites Olshanski, Cantarella-Shonkwiler, not re-read here) | `[read]` for the Scrooge quotes |
| Terhal-Vollbrecht, Vollbrecht-Werner | Terhal-Vollbrecht 2000, abstract: "We give an explicit expression for the entanglement of formation for isotropic density matrices in arbitrary dimensions in terms of the convex hull of a simple function." | 2 (roof as hull of a function on a one-parameter family, by symmetry) | | `[read]` |

## 3. Connections found (sources that link two or more of S1 to S5)

Ranked by how much they connect.

1. **Bohnet-Waldraff, Braun, Giraud 2017** (PRA 96, 032312; arXiv:1704.02277). S1 with S2, level 3, about separability. Abstract:
   "We map the quantum entanglement problem onto the mathematically well-studied truncated moment problem. This yields
   a necessary and sufficient condition for separability that can be checked by a hierarchy of semi-definite
   programs." Sec. I: "decomposing a state into a convex combination of separable pure states amounts to finding a
   probability distribution whose lowest-order moments are fixed by the tensor entries." Sec. III A, III B, IV C:
   moment matrices `M_k(y)`, localizing matrices (for `n_1² + n_2² + n_3² = 1`), flat extensions, and "M_k(y) ≥ 0 with
   k ≤ N/2 can be interpreted as positivity of the partial transpose of the reduced density matrices". Sec. II also
   says: "decomposing ... Doherty, Parrilo, and Spedalieri ... use the concept of 'extensions'... The algorithms in
   [20-22] use the concept of 'extensions', i.e. states in a larger Hilbert space ... such that their partial trace
   gives back the original state". So the repo's qubit moment matrix, its exactness at degree three, its failure at
   degree four, and the hierarchy of "more bosons" are all here at level 3 for **separability**. What is missing for
   S1: a cost. The linear objective in their SDP is a random one used to select a flat extension (Appendix A:
   `msdp(min(mom(R)), K, con, k)`), never a roof. Missing for S3: any energy or ground-state language.
2. **Bohnet-Waldraff, Braun, Giraud 2016** (arXiv:1606.07635). Same, tensor-representation version, with classical
   spin states: "Classical spin-j states can thus be seen as separable symmetric states of N = 2j spins-1/2".
   Level 3 for S1+S2 on separability.
3. **Tóth-Gühne 2009** (PRL 102, 170503; arXiv:0812.4453). S2 hierarchy for entanglement detection: the PPT symmetric
   extension quoted in Sec. 2.2. Also: "It is known that such a state is either separable with respect to all
   bipartitions or it is entangled with respect to all bipartitions [28]." Level 3 for the extension hierarchy.
4. **Qian-Zhang 2026** (arXiv:2611.24473, 18 Nov 2026). S1 with S2 on the circle: Toeplitz states of equatorial
   coherent states are "fully separable exactly when its quasi-distribution can be replaced by a probability
   distribution, which is the truncated trigonometric moment problem in k variables". Signed weights and several
   groups, no costs. Level 2 on the circle structure. It cites "[38] F. Bohnet-Waldraff, D. Braun, and O. Giraud.
   'Entanglement and the truncated moment problem'" and "Faces of the two-qubit separable set were related to
   trigonometric moment curves by Kye [35]".
5. **Tóth-Moroder-Gühne 2015**: level 1 for S1+S2+S3, as ruled. Re-read here for Eq. (8) only.
6. **Brody-Hughston (quant-ph/9906086, Sec. 15), Anza-Crutchfield 2021**: S1, with "moments" as the full state (the
   start of S2 without bosons). Brody-Hughston treat observables as functions `F(x)` on the state manifold and say the
   density matrix "is the lowest moment of the projection operator in the state ρ(x)".
7. **McGinley-Schuster 2025 and Mark et al. 2024** (deep thermalization): ensembles of pure states with a fixed first
   moment ρ, with the `k`-th moment `χ^{(k)} = E_{ψ∼S_ρ}\|ψ⟩⟨ψ\|^{⊗k}` (an operator on the symmetric subspace, the
   moment operators of the design literature). This is S1 and S2 in the dialect of designs, with an entropy
   functional (accessible information), which is not linear in the measure. No boson wording, no roof.
8. **Gulati-Nechita-Pellegrini 2026**: "connect bosonic extendibility of mixtures of Dicke states to the duals of known
   hierarchies for non-negative polynomials, such as the ones by Reznick and Polya." Level 3 for Dicke-diagonal
   separability (S1, S2, duals).
9. **Oberman-Silvestre 2011, Sanyal-Sottile-Sturmfels 2011, Vollbrecht-Werner 2001, Uhlmann 2000**: S1 alone, each in its
   own language (PDE, convex algebraic geometry, symmetry reduction, roofs).

None of 1 to 9 reaches S3 or S4 or S6. None says "ground state", "energy", "density functional" or "mean-field" for a roof.

## 4. Corrections

1. **`nodes/qb-moments.md` "Prior work and checks" and `nodes/rb-beyond.md`** cite Bohnet-Waldraff 2016 but not
   Bohnet-Waldraff-Braun-Giraud, PRA 96, 032312 (2017), arXiv:1704.02277. Its Sec. IV C, Sec. V (Eq. (39) and the sentence
   "This result does not appear to have been known previously in the tms literature"), Theorem 3 and the sentence
   "for four qubits there exist entangled symmetric states with a positive partial transpose [44]" contain
   Statements 1 and 2 of `qb-moments` and the premise of Statement 3 at level 3, for separability. Add it, and say that
   what the repo adds is the roof reading, the quartic cost, and the certified bracket.
2. **Same nodes: Tóth-Gühne 2009 (PRL 102, 170503)** defines the PPT symmetric extension of a symmetric `N`-qubit state;
   `qb-moments` Statement 4 is that extension hierarchy with a cost and a fixed mean. Cite it next to
   Doherty-Parrilo-Spedalieri.
3. **`nodes/rb-formation.md` and `rebit/summary.md`** do not cite Caves-Fuchs-Rungta (a grep of `nodes/`, `rebit/`, `dag.md`,
   `refs/README.md`, `NORTHSTAR.md` finds nothing; `explore/prior-art/measures.md` row `rb-setup` cites it for the
   matrix space only). The closed form `F(|x|)` is CFR Eqs. (3.1)-(3.2) restricted to the real states on span{00,11}, and the
   introduction's running example ("two rebits in a state of rank two ... a real mixture supported on the span of |00⟩ and |11⟩")
   is exactly a two-rebit state in their sense. The introduction should say that the real two-rebit
   entanglement of formation is a published closed formula (CFR 2001), and that what the project adds there is the
   picture, the general costs, and the bosonic reading.
4. **`nodes/rb-toeplitz.md`**: the Toeplitz spectrahedron of the Carathéodory orbitope is Sanyal-Sottile-Sturmfels Thm 5.2,
   Cor. 5.3 (and Henrion `[memory]`); the node's local classical lemmas are Carathéodory-Toeplitz and Fejér-Riesz, which
   it already calls classical. Add Sanyal et al. as the closest source for "the hull of a trigonometric curve is a
   Toeplitz SDP", and Qian-Zhang 2026 for equatorial Toeplitz states.
5. **Introduction, claim (1) and ref. [14]** (Hughston-Jozsa-Wootters 1993): HJW classify *finite* ensembles of a
   density matrix. The statement "a convex decomposition ... is equivalent to a probability distribution on `CP^{d-1}`"
   for measures is in Brody-Hughston (Sec. 15) and Anza-Crutchfield; HJW is the finite case. I did not read HJW 1993 (not on disk, no arXiv copy);
   `[memory]`.
6. **Introduction, "the matrix that takes its place is exact only up to degree three"**: consistent with Eckert et al. 2002
   (Theorem 6.2 at `N = 3`) and Tura et al. 2012 (`N = 4`). Two caveats the author may want: (a) exactness extends past three
   for the Dicke-diagonal states (Yu 2016) and for symmetric states of rank at most `N` (Eckert Thm 6.2; Tura 2012 Thm 1); (b)
   the cost must be of degree four to expose the failure, as the node says.
7. **`nodes/nv-novelty.md`** has no row for the sphere moment matrix, the two-rebit formula, Oberman-Silvestre's
   equation (it appears only in `an-equation`'s own remark) or the trigonometric-hull literature.

## 5. Searches (2026-12-13)

| Engine | Query | Result |
|---|---|---|
| Consensus | "entangled symmetric states of N qubits with all positive partial transpositions" | Augusiak et al. 2012; Gulati et al. 2026 (copositive, extendibility); Louvet et al. 2025 (five-qubit symmetric absolutely PPT states, `[abstract]`); Gulati-Nechita-Pellegrini 2026; Qian-Zhang 2026; Cheng-Chen 2026 (three-qubit PPT rank 4, `[abstract]`) |
| Consensus | "convex roof entanglement measure Fourier or Toeplitz moment problem rebit disc" | Qian-Zhang 2026; Regula et al. 2016 (polynomial measures, `[abstract]`); Farenick et al. 2023 (Toeplitz separability, `[abstract]`); Osterloh 2026 (exact roof of the three-tangle square root for rank two within the Bloch sphere, `[abstract]`); Uhlmann 2010. No roof by Fourier or Toeplitz methods |
| Consensus | "convex envelope Hessian smallest eigenvalue partial differential equation applied to entanglement of formation convex roof" | Shirokov 2026 (Moreau-Yosida approximation of E_F, `[abstract]`), Holevo-Shirokov 2026, Song et al. 2026 (two-qubit E_F supporting functionals, `[abstract]`), Borsoni 2025 (convex extensions and optimal transport, `[abstract]`), Zhu et al. 2025. No hit that applies a PDE of the convex envelope to a roof |
| Consensus | "convexity of momentum map and quantum entanglement local unitary orbits" | Sawicki-Oszmaniec-Kus 2014; Huckleberry et al. 2013; Sawicki et al. 2011; all `[abstract]`; none is about roofs or measures with a barycentre |
| Consensus | "ensembles of pure states with given density matrix as probability measures on complex projective space moment map symplectic" | rate limited, not repeated |
| Semantic Scholar API | citations of arXiv:quant-ph/0009063 (100 listed) | forward list read by title: real quantum theory, imaginarity, Wootters 2014 (rebit three-tangle), Wootters 2010 (real entanglement sharing), Chiribella-Davidson-Paulsen-Rahaman 2022 (positive maps in real Hilbert spaces), Samuel-Shivam-Sinha 2018 (Lorentzian geometry for qubit entanglement). None is about measures, Toeplitz or a general-cost roof on a disc `[abstract]` |
| OpenAlex | title lookups for Augusiak 2012, Tóth-Gühne 2009 (symmetric), Yu 2016, Anza-Crutchfield, Qian-Zhang, Brody-Hughston, Oberman 2007, Uhlmann 2000, Scrooge | gave the arXiv ids. Later queries hit HTTP 429 |
| arXiv listing and arXiv API | title searches | listing worked once (Gulati), later empty; API returned 429. Abstract fetches for 1402.2219, 1007.1479, 2207.02510 worked |
| Scite | `search_literature` | refused: requires a paid plan |
| Google Scholar, INSPIRE | not used | |

Weakness of absence: all engines except Semantic Scholar's citation list were rate limited or abstract-only. For the claims "no source
draws the rebit disc with measures on the rim", "no roof by Toeplitz methods", "no source says S3": about forty
queries across A to F readers' topics, mine about fifteen, all on abstracts. Weak evidence.

Leads not verified (memory only): Carathéodory 1911 and Toeplitz; Henrion 2010 (semidefinite representation of convex hulls of
rational curves, cited in Sanyal et al.); Barvinok-Novik; Kirwan and Guillemin-Sternberg convexity; Hughston 1996 (geometry of stochastic
state vector reduction); Jozsa-Robb-Wootters 1994 (Scrooge; only the Wootters 2018 sentence read); Goldstein et al. ("GAP measure", keyword in
Wootters 2018's abstract); Oberman 2007 PAMS (cited as [16] by Oberman-Silvestre); Vese 1999 (an entry in Oberman-Silvestre's list,
ref. 20); Kohn-Serfaty; Wolfe-Yelin PRL 2014 (read only through Yu's abstract); Lasserre's generalised problem of moments
(`refs/deklerk-2018-survey-gpm-1811.05439`, `refs/lasserre-2018-moment-sos-hierarchy-1808.03446` exist, from another reader, not read by me);
Caves-Fuchs 1996 as the origin of "rebit" (not found; CFR's abstract only defines it); Verstraete-Dehaene-De Moor filtering (for `qb-symmetry`);
Horodecki-Horodecki-Horodecki 1996 Thm 3 (fetched, not re-read for the exact remark the repo uses); Doherty-Parrilo-Spedalieri 2004 (folder
present, not read by me); Gurvits-Barnum Toeplitz separability (via Farenick abstract).

## 6. New local sources (folders under `refs/`, each with `paper.pdf`, `paper.txt`, `abstract.txt`)

`eckert-2002-identical-particles-quant-ph-0203060`, `tura-2012-four-qubit-ppt-1203.3711`, `tura-2018-diagonal-symmetric-1706.09423`,
`augusiak-2012-symmetric-ppt-1206.3088`, `toth-2009-permutational-symmetry-0812.4453`, `toth-2009-separability-symmetric-0908.3679`,
`bohnet-waldraff-2016-partial-transpose-1606.07635`, `bohnet-waldraff-2017-truncated-moment-1704.02277`, `horodecki-1996-separability-quant-ph-9605038`,
`yu-2016-dicke-mixture-1501.02957`, `gulati-2026-dicke-subspace-2602.15800`, `qian-2026-bound-entanglement-trig-moment-2611.24473`,
`qian-2019-decomposition-completely-symmetric-1810.03125`, `kye-2013-two-qubit-faces-trig-moment-1302.2226`, `oberman-2011-dirichlet-envelope-1007.0773`,
`yu-2013-qfi-convex-roof-variance-1302.5311`, `toth-2013-variance-qfi-extremal-1109.2831` (the same paper as the README's `toth-2011-variance-qfi-extremal-1109.2831`),
`uhlmann-2000-conjugated-states-quant-ph-9909060`, `vollbrecht-2001-symmetry-quant-ph-0010095`, `terhal-2000-eof-isotropic-quant-ph-0005062`,
`brody-1999-information-content-quant-ph-9906085`, `brody-2001-geometric-quantum-mechanics-quant-ph-9906086`, `anza-2021-geometric-quantum-states-2008.08682`,
`wootters-2018-scrooge-distribution-1808.05179`, `mcginley-2025-scrooge-ensemble-2511.17172`, `mark-2024-max-entropy-deep-thermalization-2403.11970`.
`caves-2000-two-rebits-quant-ph-0009063` and `sanyal-2011-orbitopes-0911.5436` were already on disk (another reader) and were read from there.
Some of the above were created in the same minutes as a duplicate by another reader; the text was identical where checked.

## 7. For the author: what can be said about priority in this topic

**The rebit.** The closed form for the entropy cost on a rebit disc, `F(|x|)`, is a special case of Caves, Fuchs and Rungta's
formula for the entanglement of formation of an arbitrary state of two rebits (2001), and its mechanism, an ensemble every member of which
has the same concurrence, is theirs and Wootters's. The paper has no measures, no circle, no Fourier or Toeplitz structure and no general
cost; I found no later paper that does. The Toeplitz description of the set of moment lists of measures on the circle is classical
(Carathéodory-Toeplitz) and its convex-geometry form, with the hull of a trigonometric curve as a Toeplitz spectrahedron, is in
Sanyal, Sottile and Sturmfels (2011); that the roof of a trigonometric polynomial is the lower boundary of such a hull, and so a Toeplitz
SDP, is not said in any source I read, but a reader of Sanyal et al. would see it at once. The roof of a function on the boundary of the disc or ball
as the solution of `λ_1(D²u) = 0` is Oberman and Silvestre (2011).

**The qubit.** The statement that the sphere moment matrix is a partial transpose, is exact through three qubits and fails at four, is in the
literature in full, for separability: Eckert et al. (2002), Tura et al. (2012), and Bohnet-Waldraff, Braun and Giraud (2016, 2017), the last
of whom call it the truncated moment problem on the sphere and say that the three-qubit case "does not appear to have been known previously
in the tms literature". What can honestly be claimed is the use of this for roofs: a cost, the relaxation as a lower bound, an
explicit quartic cost with a certified gap, and the repair by more bosons with a certificate. The more-bosons hierarchy for separability
is Tóth-Gühne (2009), Doherty-Parrilo-Spedalieri (2004) and BWBG (2017).

**The wider picture.** Measures on `CP^{d-1}` with the density matrix as the first moment are in Brody-Hughston (1999) and Anza-Crutchfield
(2021). The "mixtures of condensates have symmetric-subspace moment operators" structure is in the deep-thermalization literature (Scrooge
ensemble) without the word boson. In this topic I found nothing that reads any of this as a ground-state or density-functional problem
(S3, S4, S6: no statement found at level 2 or above; searches above; weak evidence). The introduction can say that the measure picture, the
convex-envelope equation, the Toeplitz picture and the PPT-moment-matrix picture are each known; it cannot claim priority for the closed form of the rebit entanglement of formation.
