# Council ledger — the wave-1 plan

Rounds: 1 of at most 3 (in progress)

| Seat | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| GPT-6.2 Astra (A) | 6/10 | | |
| Gemini Neon (G) | waiting (Gemini quota on hold) | | |
| Muse Wonder Full (M) | pending | | |
| Claude Opus 5.5 (C) | pending | | |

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
