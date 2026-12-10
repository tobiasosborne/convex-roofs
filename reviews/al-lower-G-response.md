# Response to review G of al-lower

**M1.** The opening defines preparations, fields, prices, covers, leaves, condensates, lifted symbols, contact squares, polar coisometries and the race thresholds. Statement 12 now starts with the actual minimizing qubit rays and the squared overlap of the lowest two-copy eigenvector with each ray squared. Ordinary relative entropy uses $D(\rho\|\sigma)$ in bits. The circle and qubit examples explain why purity determines two-level entropy, how the commuting Gibbs metric specializes, and which real-circle ensemble reproduces the real second moment. [Revised node](../nodes/al-lower.md)

**M2.** All reported replays, including the near-symmetry widths, the upper preparations, the purity obstruction and the new support and polynomial intervals, are labeled **validated binary64 under the stated dot-product model**. The search and replay share routines. The report distinguishes these numbers, imported numerical costs and mathematical certificate inequalities. Numerical endpoints in the tables are outward displayed. We retained the residual-checked implementation. An independent exact/ball checker for the complete pipeline was outside this revision.

**M3.** Statement 11 records the independent tests. At 4095 splits the three qubit rank-one fields had price gaps about 0.14, 0.18, 0.18 bit. The two qutrit fields saw no movement from the root, with or without multiplier cuts. The $d=20$ probe also saw no movement in seven splits. The reduced-marginal tree is withdrawn as the general lower loop and retained for qubits or regions already tightly confined. FIFO ties, lowest-price scheduling, use of ambient dimension and the distinction from a forced uniform schedule are explicit. New Statements 14–16 branch in the support rays or close the root by a whole-spectrum polynomial; those measurements use different algorithms. [Root replays](../runs/al-lower/caps-root-replay.json)

**M4.** Implemented a streaming direct evaluation of the transported design. Each batch contributes a Gram residual, spectral error and entropy. One final charge accounts for the exact polar coisometry and rounding. For target distances 0.001, 0.01 and 0.1, the upward width bounds are respectively 0.000010, 0.000872 and 0.064177 bit for isotropic, and 0.000030, 0.002147 and 0.116791 bit for Werner. The front end has a configurable streaming budget and the root-distance fallback. [Direct replay](../src/al-lower/direct.py) · [Six records](../runs/al-lower/design-noise.json)

| Review item | Change |
|---|---|
| 1 | Statement 9 gives $L\le R_{\widetilde m}(\rho)\le\sum_i p_i\widetilde m(z_i)$ for the pointwise minimum over applicable leaves. The 801-atom law puts a global ceiling of 0.45920 bit on purity-only lower methods. Whether a future upper cost reaches gold against this ceiling is open. |
| 2 | Concentrate onto the largest coordinate. Concavity and the initial entropy slope give monotone entropy. The purity derivative in the parameter $p(s)=(1-s)p+se_1$ is $2[p_1(s)-q(s)]/(1-s)$ for $s<1$. |
| 3 | Statement 13 identifies the mean of the sum of diagonal projectors and the symmetric–antisymmetric cross term canceled by reversing the pair. |
| 4 | The construction is named as a weighted complex projective 2-design. The text distinguishes Klappenecker–Rötteler, Construction I and Theorem 3, and the Terhal–Vollbrecht optimal twirl from the finite moment construction in arbitrary $d$. |
| 5 | The al-smoothed citation is marked draft. |
| 6 | The larger solver run requested a 500-iteration phase budget and reported 750 total iterations. Its final search found reduced cost about $-0.479$ and its stationarity residual was about 0.0012. |
| 7 | Statement 10 names the Petz Rényi-2 divergence. |
| 8 | The front end accepts an explicit Hermitian-part interpretation and reports the raw input distance. An arbitrary non-Hermitian array defines no physical density without such an interpretation. Strict Hermitian input remains the default. |
| 9 | The uniform count is identified with orthonormal traceless coordinates. The implementation uses independent diagonal and real/imaginary off-diagonal entries and includes the dependent last diagonal in its radius. |

All 30 reference tests pass under the light wrapper. The suite includes a direct streamed-design check, singular-marginal cap tests, an explicit positive-curvature closure, and comparison of contracted polynomial symbols with independently evaluated Schmidt power sums. [Tests](../test/al-lower/test_support_caps.py)

