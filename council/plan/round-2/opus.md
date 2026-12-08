Score: 8/10
Satisfied: no

Basis: I read the round-2 `plan.tex`, `dag-proposal.md`, `NORTHSTAR.md` and the ledger in full, diffed them against round 1 (`dictionary.tex` is unchanged), and read the draft passages and the local copies in `refs/` that each finding cites. No numerical run was needed this round: each finding below is settled by reading a source or by a two-line count, given in its section.

The plan has improved a lot. All eight of my round-1 findings are fixed. What is left comes mostly from the new text. The notation paragraph gives `d_λ` a meaning that makes the verified line D3 false (C9). The new vector form in B1 is tagged as numerics and called new, but it is already proved, with the same constant, in a source the plan itself cites (C10). One citation in the new scope paragraph points to the wrong theorem and misses the result that bears directly on formation (C11).

### Round-1 findings

| ID | Round-1 severity | Title | Round 2 |
|---|---|---|---|
| C1 | blocker | E5 is false at fixed τ | **fixed**: τ_m → 0, ε_m → 0 and mε_m² → ∞ restored, and the fixed-τ failure is recorded |
| C2 | major | "operators, not vectors" is a false opposition | **fixed** in story step 3, B1, Book candidate 3, Q1 and `fd-fock`; but see C10 for the status and the novelty claim |
| C3 | major | C2 does not use B6, yet the main line passes through it | **fixed**: C2 gives both proofs, depends on B6, and the main line uses (ii). The explicit bound tagged guess follows from B6's growing-k bound in four lines: blocks of size k by C1's superadditivity, 0 ≤ M_k ≤ log₂d_A so half the trace distance is enough, and an exact mean gives ∫(S − δ_k^S)dμ ≥ E_F − δ_k^S. The tag is honest; if anything it undersells the bound |
| C4 | major | the smoothed formation roof does not need Duistermaat–Heckman | **fixed**: moved to forced, k glossed correctly as a codimension, summary corrected. I re-derived the two terms: Z ≍ (τ/ln(1/τ))^k, so −τ ln Z = kτ ln(1/τ) + kτ ln ln(1/τ) + O(τ) |
| C5 | major | about twenty notions undefined | **fixed in the main** by the notation paragraph. A small residue remains, plus new symbols from the vector form; see C12 |
| C6 | minor | fd-ensembles is both vital and not vital; A2 does not use A1 | **fixed** |
| C7 | minor | Br3 is missing the factor 1/N | **fixed** |
| C8 | minor | four citations point to the wrong place | **fixed**: all four corrected as proposed |

### Current findings

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| C9 | blocker | plan §2 notation paragraph, against D3 | The new definition of d_λ (the dimension of one unitary irreducible) makes D3's verified Pr(λ) = d_λ/D_N false. The source means Tr Q_λ = dim U_λ^A · dim U_λ^B. | read only: `astra-symplectic` 8, `neon-verify-2` l. 88; two qubits, N = 1 |
| C10 | major | B1 vector form; story step 3; Book candidate 3; DAG `fd-fock` | The vector form with constant c_ℓ is already Aschieri–Ruba–Solovej ch. 4, eqs. (2.3)–(2.4) and Props. 4–5. It should be tagged cited, not numerics, and it is not new. | read `refs/aschieri-2025-…/paper.txt` l. 4734–4902 |
| C11 | minor | plan §2 "Scope of the algorithms" | Huang 2014 Thm. 1 is NP-hardness of E_F (NP-complete at 1/poly precision) and of E_C; discord is his Thm. 2. The E_F result is the scope fact the plan needs. | read `refs/huang-2014-…/paper.txt` l. 161–166, 236 |
| C12 | minor | notation paragraph; scope paragraph; story step 3; residue of C5 | ess inf/sup are defined the wrong way round; "(2r−2)-dimensional sphere of rays"; V̄, b_i, "charge", Husimi rounding, Born selection, flagged mixture are still undefined. | read only |
| C13 | minor | §5 "Natural"; B9; DAG `bo-freebose` | Z₁, "the one use that is natural and a proof step", appears in no line of §2. B9 does not state it, although `anal` 12 depends on `anal` 11. | read only: `astra-analysis` 11–13 |

### C9
**Claim.** The new notation paragraph defines "d_λ, f^λ: the dimensions of the unitary and of the permutation irreducible labelled by the Young diagram λ". D3 (tagged verified) says that each sector Q_λ of Sym^N(A⊗B) has Pr(λ) = d_λ/D_N under the uniform law ν. In the source (`astra-symplectic` 8, re-derived in `neon-verify-2` V3), d_λ means Tr Q_λ = dim U_λ^A · dim U_λ^B, the dimension of the sector, which is a product of two unitary irreducibles. Under the plan's new definition D3 is false. The same d_λ also enters the "Schmidt density on a lattice" item in §5, where it is again the product.
**Smallest example.** Two qubits (a = b = 2), N = 1: the only λ is (1), so Pr = 1. But dim U_(1) = 2 and D_1 = 4, so d_λ/D_N = 1/2. At N = 2, λ = (2): the true value is 9/10 (it matches the plan's own "(N−2j+1)²/C(N+3,3)"), while dim U_(2)/D_2 = 3/10.
**Suggested fix.** In D3 write d_λ = Tr Q_λ = dim U_λ^A dim U_λ^B, and keep the notation paragraph's d_λ only where one irreducible is meant, or rename one of the two.

### C10
**Claim.** B1's vector form says L²(ν) ≅ ⊕_ℓ {ψ ∈ Sym^ℓV ⊗ Sym^ℓV̄ : (Σa_ib_i)ψ = 0}, with inner products equal up to c_ℓ = 1/(D_{2ℓ}·C(2ℓ,ℓ)). B1 tags this "numerics (five cases, Opus seat)", Book candidate 3 calls it new, and the DAG marks the node vital with both forms. The statement, with the same constant, is in the source B1 already cites as prior (Aschieri–Ruba–Solovej, ch. 4 of the thesis in `refs/`):
- eqs. (2.3)–(2.4) define H_{n,m} as the kernel of the contraction Sym^n(C^d)* ⊗ Sym^m(C^d) → Sym^{n−1} ⊗ Sym^{m−1}. That is exactly the pair-annihilation condition.
- Prop. 4, eq. (2.12), embeds H_{n,m} isometrically in L²(S^{2d−1}) by tensor ↦ √((d+n+m−1)!/((d−1)! n! m!)) × the monomial.
- Prop. 5 gives L²(CP^{d−1}) = ⊕_n H_{n,n}.

At n = m = ℓ and d = r, that normalisation squared is (2ℓ+r−1)!/((r−1)! ℓ!²) = D_{2ℓ}·C(2ℓ,ℓ) = 1/c_ℓ. So the constant agrees exactly. I missed this in round 1 and should have found it. It is also the classical decomposition of spherical harmonics on the sphere of C^r by bidegree (p,q), at p = q. Under the Bargmann picture (a_i = ∂/∂z_i, b_i = ∂/∂z̄_i), the operator Σa_ib_i is the complex Laplacian Σ∂²/∂z_i∂z̄_i. So "pair-free" literally means "harmonic", which is why the dictionary calls H_ℓ harmonics. What is new is only the reading in Fock language: two species of boson, the contraction read as pair annihilation, and the phase seen as a charge. A related slip: story step 3 says "the functions of exact degree ℓ are the vectors … killed by Σa_ib_i". Those are the harmonics H_ℓ of the dictionary, i.e. degree ℓ and orthogonal to lower degrees. A function of exact degree ℓ such as y_Z² is not one of them.
**Smallest example.** r = 2, ℓ = 1: c₁ = 1/(D₂·2) = 1/6, and Aschieri's factor squared is (2+2−1)!/(1!·1·1) = 6. The contraction kernel is the traceless 2×2 matrices, and ∫|y_W|²dν = Tr(W†W)/6. This is the case my round-1 probe checked.
**Suggested fix.** Tag the vector form cited (Aschieri–Ruba–Solovej ch. 4, eqs. (2.3)–(2.4), (2.12), Props. 4–5) and drop "new: the exact vector form … and the constants" from Book candidate 3, keeping only the particle–antiparticle reading. Say "the harmonics H_ℓ" in story step 3. Optionally note that nothing downstream on the main line uses the L² form, only the operator form and uniform density.

### C11 (minor)
Huang 2014's Thm. 1 shows that deciding E_F(ρ) ≤ a against E_F(ρ) ≥ a + 1/poly is NP-complete, and that computing E_C is NP-hard. Discord is his Thm. 2. The plan cites "discord … NP-complete (Thm. 1)". The E_F statement is the direct complexity scope for line C: unless P = NP, no method computes E_F to 1/poly accuracy in time polynomial in the dimension, the bosonic searches of line B included. Separately, Navascués–Owari–Plenio (Book candidate 4) is not on disk; the plan cites it second-hand through Tóth–Moroder–Gühne.

### C12 (minor)
- **Essential infimum and supremum are reversed.** The notation paragraph defines the essential infimum as "the least value s exceeds with probability one". Every v ≤ ess inf has that property, so there is no least one. The correct form: the *largest* value s exceeds with probability one, and the *least* value it stays below for the supremum.
- **Not a sphere.** The scope paragraph says "a net on the (2r−2)-dimensional sphere of rays". CP^{r−1} is a sphere only at r = 2.
- **Undefined symbols.** Story step 3 and B1 use V̄ (the complex-conjugate space), b_i (antiparticle mode operators) and "charge" without defining them.
- **Residue of round-1 C5.** "Husimi rounding" (C2(i)), "Born selection" (D4) and "flagged mixture" (C7) are still undefined.

### C13 (minor)
§5 keeps one natural use of Duistermaat–Heckman, the closed form of Z₁, "both natural and a proof step". The DAG says `bo-freebose` carries it. But no line of §2 states Z₁, and B9 is listed as forced, with its proof given as "a Gaussian integral". In the drafts, `anal` 12 (B9's trace-norm limit to the largest-entropy law) depends on `anal` 11 (Z₁), and `anal` 13 (the smoothed variance) uses Z₁. Stating Z₁ in B9, or as its own line with these dependents, would give the one natural use a place in the chains.
