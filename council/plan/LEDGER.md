# Council ledger — the wave-1 plan

Rounds: 3 of at most 3 (closed at the limit). Every finding of every round is ruled; none is open. No seat declared itself satisfied in round 3: the last findings (C14 = M17 = A14, M18 = A15, A12, A17) were fixed after the round-3 freeze and were not re-reviewed. The Gemini Neon seat produced no result in any round (Gemini quota on hold from 07:57Z).

| Seat | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| GPT-6.2 Astra (A) | 6/10 | 7/10 | 8/10 |
| Gemini Neon (G) | no result (quota hold) | no result (quota hold) | no result (quota hold) |
| Muse Wonder Full (M) | 6/10 | 8/10 | 9/10 |
| Claude Opus 5.5 (C) | 7/10 | 8/10 | 9/10 |

## Findings

| ID | Seat | Round | Severity | Claim (chair's words) | Ruling | State |
|---|---|---|---|---|---|---|
| A1 | Astra | 1 | blocker | E5 (large deviations) drops the cooling schedule and shrinking target; with f=0 at fixed tau the rate is positive. | Accept. Restore tau_m -> 0, eps_m -> 0, m eps_m^2 -> infinity. | fixed |
| A2 | Astra | 1 | blocker | Br3 misses a factor 1/N on the within-condensate term; the story gives the even-N gap only. | Accept. Second term N^{-1} Tr(K_A Gamma_2); both parity branches in the story. | fixed |
| A3 | Astra | 1 | blocker | B9 gives Gibbs laws with affine log density only; Br5 extends it to nonlinear costs. | Accept. Restrict Br5 to the maximum-entropy family; Bose realisation of nonlinear smoothing is an open question. | fixed |
| A4 | Astra | 1 | blocker | B6 omits the conditional pure-state draw for mixed inputs and the growing-order estimate C6 needs; C2 uses a different (shifted-mean) construction. | Accept. State the draw, the estimate 2rk/(N-1)+2 sqrt(k theta_N), and the separate dependency of C2. | fixed |
| A5 | Astra | 1 | blocker | A8 grid bound needs r>1 and h^2<lambda_min; otherwise the lower end exceeds the upper. | Accept. | fixed |
| A6 | Astra | 1 | blocker | In the smoothed formation roof the exponent k comes from near-product rays (density x^{k-1}), not from the maximally entangled point. | Accept. Rewrite the explanation in §5. | fixed |
| A7 | Astra | 1 | blocker | Roof errors are controlled in the uniform norm, not L^2; a preparation law gives a compatible family of N-boson states, not one Fock-space state. | Accept. Uniform density as the main statement, L^2 as a second completion; reword step 3. | fixed |
| A8 | Astra | 1 | blocker | Distillable entanglement from copies of rho is not a roof; C9's heading is wrong; C5 must name its repeated-block source. | Accept. Reword C5, C9 and Q3. | fixed |
| A9 | Astra | 1 | major | Dephasing refutes M6 as stated: extreme-law criterion changes and the Bose sector is not preserved. | Accept. Record the counterexample in §7; restate M6 over input means. | fixed |
| A10 | Astra | 1 | major | Many symbols in §2 lack definitions and examples for the intended reader. | Accept. Notation paragraph at the head of §2 with the smallest examples; traceless convention. b_N, alpha, Delta deferred to their nodes (said so in the plan). | fixed |
| M1 (= A2) | Muse | 1 | blocker | Br3 loses the factor 1/N. | Accept; fixed with A2. | fixed |
| M2 (with A5) | Muse | 1 | blocker | A8, B9, C1 drop hypotheses (h^2<lambda_min; B>0 invertible; superadditivity is an operator inequality on labelled particles, expectations on bosons). | Accept; all three printed. | fixed |
| M3 (with C3) | Muse | 1 | major | C2 prints the Husimi-route bound with eta_N while the main line claims B6; C6's lambda_min-free diagonal holds only through B6. | Accept. C2 now lists both proofs; main line uses B6, explicit bound is a guess for the node; C6 sufficiency tagged drafted (bos 15). | fixed |
| M4 | Muse | 1 | major | The proposed graph has a cycle (al-entropic <-> an-curvature) and wrong edges (A2<-A1, sy-smoothed-ef<-sy-sectors, missing Devetak-Winter input). | Accept. New node an-fieldfit; edges fixed; in-devetakwinter and in-schmidt added. | fixed |
| M5 | Muse | 1 | major | D3 verified tag covers an unverified operator-norm claim; a fifth loose citation; the neon draft is empty. | Accept. D3 retagged; citations listed; neon described as an outline. | fixed |
| M6 | Muse | 1 | major | Continuity of the roof across ranks is missing; E1 and E5 need it. | Accept. Added to A2 and as node rf-continuity. | fixed |
| M7 | Muse | 1 | major | No complexity scope; B4-B8 not placed against the symmetric-extension hierarchy. | Accept. Scope paragraph (dimensions, Gharibian, Huang) and placement in Book candidate 4. | fixed |
| M8 | Muse | 1 | major | C5 hides two limits and a minimum over all bosonic states; C8 does not connect to C5. | Accept. Q4 answered no as stated; C5 names the repeated-block source; C8 link recorded as open. | fixed |
| M9 (with A10, C5) | Muse | 1 | major | Undefined notions (touching test, face, moment map, t(K2), ess inf, alpha, Kempf-Ness, irreducible). | Accept. Notation paragraph extended; D1 and D5 marked as pointers a node must teach. | fixed |
| M10 (with C4) | Muse | 1 | major | Even the natural DH uses are proved without the theorem. | Accept in part. Free bosons and smoothed formation moved to forced. Z_1 stays natural: its proof in anal 11 is the hat-box law, which is the theorem for the diagonal unitaries. | fixed |
| C1 (= A1) | Opus | 1 | blocker | E5 false as stated at fixed tau. | Accept; fixed with A1. | fixed |
| C2 | Opus | 1 | major | Operators versus vectors is a false opposition: L^2 on pure states is the charge-zero, pair-free part of the Fock space over V + conj(V), inner products equal up to c_l. Step 3 of the thesis holds after doubling. | Accept. Story step 3, B1, Book candidate 3, Q1 and fd-fock rewritten; vector form tagged numerics (five cases) until a node proves it. | fixed |
| C3 (with M3) | Opus | 1 | major | The main-line edge bo-lastparticle -> bo-formation is not real; C2's proof does not use B6. | Accept; see M3. | fixed |
| C4 (with M10) | Opus | 1 | major | The smoothed formation roof needs only the codimension k of the product states; the gloss on k was false. | Accept. Moved to forced; k explained as complex codimension; summary says the theorem has computed no roof. | fixed |
| C5 (with A10, M9) | Opus | 1 | major | About twenty notions undefined. | Accept. Notation paragraph; b_N and Delta deferred to their nodes, said so. | fixed |
| C6 | Opus | 1 | minor | fd-ensembles both vital and not vital; A2 does not use A1. | Accept. Main line starts at rf-duality. | fixed |
| C7 (= A2) | Opus | 1 | minor | Br3 factor 1/N. | Accept. | fixed |
| C8 | Opus | 1 | minor | Four citations point to the wrong place (LNR Thm 2.1, M-H Lemma 1, VDC eq. (12), Christandl eq. (2.5)). | Accept; corrected. | fixed |
| C1-C8 | Opus | 2 | — | Opus confirms all eight round-1 findings fixed. | — | closed |
| C9 | Opus | 2 | blocker | The new notation defines d_lambda as one unitary irreducible; D3 needs the sector dimension dim U_A dim U_B (two qubits, N=1: probability 1, not 1/2). | Accept. Redefined, with the N=1 check. | fixed |
| C10 | Opus | 2 | major | The vector form of B1 with the same c_l is in Aschieri's thesis ch. 4, Props. 4-5; tag cited, not new. | Accept, checked in the local copy (eqs. (2.12)-(2.16)). B1, story step 3 and Book candidate 3 corrected; only the particle-antiparticle reading is new. | fixed |
| C11 | Opus | 2 | minor | Huang 2014 Thm. 1 is NP-completeness of E_F (and E_C), not discord; NOP not on disk. | Accept; corrected. | fixed |
| C12 | Opus | 2 | minor | Essential inf/sup reversed; rays are not a sphere for r>2; conj(V), b_i, charge, Husimi rounding, Born selection, flagged mixture undefined. | Accept; all defined or corrected. | fixed |
| C13 | Opus | 2 | minor | Z_1 has no line in the chains. | Accept; stated in B9. | fixed |
| A1, A3-A7, A9 | Astra | 2 | — | Astra confirms these round-1 findings fixed. | — | closed |
| A2 (r2) | Astra | 2 | blocker | Still open: the graph row and the story give the even-N optimiser only; odd N needs the mixture of the two middle Dicke states. | Accept. | fixed |
| A8 (r2) | Astra | 2 | major | Q4 must state the order: repetition limit, then minimum, then N; Q3 and story step 5 need the positive-cost hypothesis. | Accept. | fixed |
| A10 (r2) | Astra | 2 | blocker | Essential endpoints reversed (fixed after Opus C12); E3 lacks the radius condition h^2 < r lambda_min; C8 and E4 symbols undefined. | Accept. | fixed |
| A11 | Astra | 2 | blocker | The traceless-witness convention makes A4 false (f=1 gives spread 2). | Accept. Traceless only for covariances and fitted fields up to a scalar; witnesses general. | fixed |
| A12 (= C10) | Astra | 2 | major | The vector form and its normalisation are in Aschieri ch. 4. | Accept; fixed with C10. | fixed |
| A13 (with C9) | Astra | 2 | blocker | d_lambda must be the sector dimension; the rising factorial for a<b starts at x_i+1. | Accept. | fixed |
| A14 | Astra | 2 | major | Interacting bosons do realise nonlinear Gibbs laws (Gottlieb Prop. 4, quadratic costs; general continuous costs via the Toeplitz product estimate). | Accept. Br5 rewritten: quadratic case cited, general case a guess and node target. | fixed |
| A15 (= C11) | Astra | 2 | major | Huang Thm. 1 is about E_F itself. | Accept; fixed with C11. | fixed |
| A16 | Astra | 2 | blocker | The Z_1 sum needs distinct eigenvalues. | Accept; continuous limit stated, Z_1(0)=1. | fixed |
| M1-M10 | Muse | 2 | — | Muse confirms all ten round-1 findings fixed and accepts the partial ruling on M10 (Z_1). | — | closed |
| M11 (with A10, A16) | Muse | 2 | blocker | E3's h-range and Z_1's distinct-eigenvalue condition dropped. | Accept; fixed with A10, A16. | fixed |
| M12 (with C10, A12) | Muse | 2 | major | Vector form mistagged; the map and the side of c_l not printed; conj(V), b_i, charge undefined. | Accept. Map and equation printed with the qubit check; tagged cited; charge defined in the dictionary. | fixed |
| M13 (with C9) | Muse | 2 | major | d_lambda ambiguous; t(K_2) coefficient convention unstated; two alphas. | Accept. d_lambda fixed; labelled-coefficient convention of JWX eq. (3.12) stated; E3's constant renamed kappa. | fixed |
| M14 (= C11) | Muse | 2 | minor | Huang theorem numbers. | Accept; fixed. | fixed |
| M15 | Muse | 2 | minor | No node owns Z_1; an-fieldfit not in the chain. | Accept. Z_1 in bo-freebose; an-fieldfit named in E2. | fixed |
| M16 (= A2) | Muse | 2 | minor | Odd-N minimum is a mixture. | Accept; fixed. | fixed |
| C9-C13 | Opus | 3 | — | Opus confirms all five round-2 findings fixed (re-checked d_lambda at N=2, c_2 at r=3, Z_1 at r=3). Leftover: Huang Thm. 1 gives NP-hardness, not completeness, for E_C. | Accept the leftover; corrected. | closed |
| C14 | Opus | 3 | major | Br5 cites Gottlieb Prop. 4 as exact at every N; it holds only as N -> infinity (N=2, beta=10: weight 0.9999 on a vector no condensate mixture can exceed 1/2 on). | Accept; "in the limit N -> infinity" added, with the finite-N caveat. | fixed |
| M11-M16 | Muse | 3 | — | Muse confirms all six round-2 findings fixed. | — | closed |
| M17 (= C14) | Muse | 3 | major | Br5 drops the N -> infinity limit in Gottlieb Prop. 4. | Accept; fixed with C14 (found independently by both seats). | fixed |
| M18 (= C11 leftover) | Muse | 3 | major | Scope paragraph calls E_C NP-complete; Huang Thm. 1 gives NP-hard. | Accept; fixed (found independently by Opus). | fixed |
| A2, A8, A10, A11, A13, A16 | Astra | 3 | — | Astra confirms these fixed. | — | closed |
| A12 (r3) | Astra | 3 | blocker | The raw symbol map is not onto L^2: the unitary needs the factor 1/sqrt(c_l) at each degree (unit vectors |0..0><1..1| give a uniformly convergent sum with no finite-norm preimage). | Accept. The unitary K -> sum_l s_l(K_l)/sqrt(c_l) printed with the example. | fixed |
| A14 (r3, = C14, M17) | Astra | 3 | blocker | Gottlieb's identity holds only as N -> infinity (three bosons: pair correlation -1/5 < 0). | Accept; already fixed after the round-3 freeze (C14). | fixed |
| A15 (r3, = M18) | Astra | 3 | major | E_C only NP-hard. | Accept; already fixed (M18). | fixed |
| A17 | Astra | 3 | major | With the dictionary's mode operators, sum a_i b_i is l times the partial trace; the kernel is the same. | Accept; dictionary corrected. | fixed |
