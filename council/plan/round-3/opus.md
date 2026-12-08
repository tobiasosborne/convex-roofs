Score: 9/10
Satisfied: no

Basis: I read the round-3 `plan.tex` in full, the round-3 `dictionary.tex`, `dag-proposal.md` and `NORTHSTAR.md` (diffed against round 2), the ledger, and my round-2 review. I checked the citations below against the local copies in `refs/` (Gottlieb 2005, Huang 2014, Aschieri 2025 ch. 4). I ran one script, `council/plan/round-3/scratch-opus/gottlieb_finiteN.py`, under `bin/light`. It tests C14 and also re-checks two formulas the round-3 text now prints (Z₁ at r = 3, and the B1 constant c₂ at r = 3). Both formulas agree to Monte Carlo accuracy.

All five of my round-2 findings are fixed. I found one new major, a cited statement that leaves out the source's limit N → ∞. The fix is a few words. Otherwise the plan is ready to guide wave 2.

### Round-2 findings

| ID | Round-2 severity | Title | Round 3 |
|---|---|---|---|
| C9 | blocker | d_λ defined as one irreducible makes D3 false | **fixed**: d_λ = dim U_λ^A · dim U_λ^B, the dimension of the sector, with the N = 1 check. I re-checked two qubits at N = 2: d_(2) = 9, d_(1,1) = 1, D₂ = 10, which matches the §5 mass (N−2j+1)²/C(N+3,3) |
| C10 | major | the vector form of B1 is Aschieri ch. 4 | **fixed**: tagged cited, Props. 4–5, eqs. (2.12)–(2.16). I confirmed these numbers in the local copy (l. 4834–4899). Book candidate 3 now claims only the reading as particles and antiparticles, and story step 3 says "the harmonics H_ℓ". Probe at r = 3, ℓ = 2: ∫s(K)²dν = 1.8714 against c₂ Tr K² = 1.8737 (4·10⁵ samples) |
| C11 | minor | Huang Thm. 1 is about E_F, not discord | **fixed** for E_F. A small leftover: the plan says "likewise for E_C", meaning NP-complete. Huang's Thm. 1 (`refs/huang-2014-…/paper.txt` l. 163–165) says E_C is NP-*hard*. Only E_F and E_R are shown to be in NP. This is a one-word fix and not a finding |
| C12 | minor | ess inf/sup reversed; "sphere of rays"; undefined symbols | **fixed**: the essential bounds are now correct, the text says "manifold of rays (the Bloch sphere for r = 2)", and V̄, b_i, charge, Husimi rounding, Born selection and flagged mixture are all defined (in the plan or the dictionary) |
| C13 | minor | Z₁ is in no line of the chains | **fixed**: Z₁ is stated in B9 with the continuous limit and Z₁(0) = 1, B9 now cites `anal` 11–12, and the DAG gives Z₁ to `bo-freebose`. Probe at r = 3, k = (0.7, −0.4, 1.3): Monte Carlo 1.8085, closed form 1.8093 |

### Current findings

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| C14 | major | plan §3, Br5, the sentence tagged cited | Gottlieb 2005 Prop. 4 holds only in the limit N → ∞. At finite N the interacting Gibbs state is not a condensate mixture, let alone the one with that density. | ran `scratch-opus/gottlieb_finiteN.py`; read `refs/gottlieb-2005-…/paper.txt` l. 330–360 |

### C14
**Claim.** Br5 says: "For a quadratic cost, Gottlieb 2005 Prop. 4 gives every fixed-order marginal of the interacting Gibbs state at inverse temperature β/N as the condensate mixture with that density [cited]." Read as written, this is an exact statement at each N. Gottlieb's Prop. 4 is a statement about G_m = lim_{n→∞} Γ_n(β/n)_{:m}. The density e^{−β(Tr TP + Tr V(P⊗P)/2)} describes only that limit. At finite N the statement is false, and the failure is the same lesson as B5: particles in correlated states lower the energy below what any condensate mixture can reach. Here a "condensate mixture" is a state ∫P^{⊗N}dμ, and the "triplet-zero" vector is (|01⟩+|10⟩)/√2.
**Smallest example.** Qubit, T = 0, V = Z⊗Z. Then H_N = (N−1)⁻¹Σ_{i<j}Z_iZ_j, whose condensate symbol is N·y_Z²/2, so the claimed law is ∝ e^{−βy_Z²/2}dν. Compare the weight of the two-body marginal on the triplet-zero vector:
- On a condensate this weight is (1−cos²θ)/2 ≤ 1/2, so every condensate mixture has weight ≤ 1/2.
- At N = 2, β = 10 the Gibbs state has weight 0.99991, so it is no condensate mixture at all.
- The claimed law gives 0.45085. The Gibbs value approaches it only as N grows: 0.6198 (N = 4), 0.4667 (N = 32), 0.45109 (N = 2048).
- At β = 2 the picture is the same: 0.787 (N = 2) against 0.37315, and 0.37326 at N = 2048.
**Suggested fix.** Write "in the limit N → ∞" (Gottlieb's G_m = lim Γ_n(β/n)_{:m}) and add that at finite N the marginal is not a condensate mixture (N = 2 example above). Then the next sentence's operator-norm estimate reads as the quantitative version of the same limit.
