# Response to review F of al-lower

**M1.** Statement 3 now identifies the product-test supremum with the minimum measured relative entropy over separable comparisons, by Berta–Fawzi–Tomamichel, Lemma 1, Eq. (4), and Theorem 2. Its proof gives the finite-cover minimax argument, the PPT-cone specialization (including the positive slack in its dual), and the ceiling by ordinary relative entropy of entanglement. Scaling by the largest eigenvalue of the partially transposed test parametrizes the PPT boundary. The 0.216584-bit comparison on the square Ginibre draw applies to the PPT specialization. The closing “Is this the natural form?” remark distinguishes the two comparison sets. [Revised node](../nodes/al-lower.md)

**M2.** The opening paragraphs define the field, its expectation, its price and the shifted dual inequality, preparation and replay, pure products and aligned twirls, copies, lifts, Ritz values and the interval thresholds. Ordinary relative entropy is $D(\rho\|\sigma)$ in bits; the order-two divergence is named explicitly. Local average monotonicity and Schur concavity are defined at their first use. Statement 1 keeps the two applications under the same statement number, with separate proof steps for discarding a label and for a local measurement.

| Review item | Change |
|---|---|
| 1 | The singular pure-state argument now uses pinching, joint convexity and mixing with the identity before taking the limit. |
| 2 | For each initial PPT direction the reference bisects the concave line derivative down to zero, then replays the winning step. The family has positive value for every NPT state. Finite-precision replay may return zero below its allowance. A weakly NPT isotropic regression has a strictly positive replayed value below the exact answer. |
| 3 | The lower columns of “First numbers” use downward display rounding and the upper column uses upward rounding. The rank-64 two-copy entry identifies the separate run file. Imported preparation costs remain labeled numerical. |
| 4 | The Wootters citation includes Eqs. (8)–(10). |
| 5 | The Gram sizes, local-block costs, trace norms and two-copy construction costs have been taken out of the proof steps and grouped in the cost section. |
| 6 | The isotropic proof sums the two swap-sector eigenvalues of the partial transpose above threshold. Below threshold separability bounds both norms and the trace-one condition fixes their maximum at one. |
| 7 | The concave majorant is described as one admissible choice for the partial-sum bounds. |
| 8 | The general two-copy comparison now states $f\ge a-bq$, $b\ge0$, implying $R_f\ge a-bq_H$. |
| 9 | The zero obtained on the resolvent grid is in the results section, with the run record. |
| 10 | Added seeded embedded two-qubit cases with a spin-flip singular-value reference, a weakly entangled case, a separable mixture with a tiny eigenvalue, and an unequal-local-dimension refusal. |
| 11 | The portfolio and the roof entry point now try the Werner polar proposal, its conjugate, transpose and adjoint. Every candidate is evaluated on the actual input. |
| 12 and elementary examples | The definition of an amplitude factor now specifies its represented state. Statement 2 gives the three branches of the isotropic function. Statements 2, 3 and 5 give the qubit specialization, the pure-target min-entropy, and the two-entry phase-permuted diagonal example. |

All 30 reference tests pass under the light wrapper. The revised node also records a new whole-spectrum test, with separate files for the fitted proposal and its replay. [Tests](../test/al-lower/test_support_caps.py) · [Zero-split root replays](../runs/al-lower/caps-root-replay.json)

