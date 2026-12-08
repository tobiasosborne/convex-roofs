Score: 8/10
Satisfied: no

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| A12 | blocker | §2 B1, §1 step 3 | **Still open.** The raw symbol map misses square-integrable functions in the completed sum. | Read only. Qubit harmonics give the counterexample below. |
| A14 | blocker | §3 Br5 | **Still open.** Gottlieb identifies the limiting marginal, while a finite Gibbs marginal can have negative pair correlation. | Ran the exact three-boson check below, obtaining $-1/5$. |
| A15 | major | §2, algorithm scope after A8 | **Still open.** The plan attributes NP-completeness for entanglement cost to a theorem that proves NP-hardness for cost. | Read only. Theorem 1 and Remark 2 distinguish the conclusions. |
| A17 | major | Dictionary, doubled modes and marginals | **New.** The dictionary omits a factor of $\ell$ when it identifies pair annihilation with the ordinary partial trace over one particle. | Read only. At level two, they give coefficients two and one. |

**Earlier findings fixed in this round**

| ID | Round-2 severity | Where | Disposition and check |
|---|---|---|---|
| A2 | blocker | §1 step 4, B5, Br3, graph `bo-gap` | **Fixed.** For three bosons the pair energies are $1,-1/3,-1/3,1$. The story and graph now use the equal middle mixture at odd occupation. Ran the A14 script. |
| A8 | major | §1 step 5, Q3–Q4 | **Fixed.** Q4 repeats the fixed block, minimizes its rate at prescribed density, then takes the particle limit. Q3 and the story qualify the growth requirement by positive cost and the Schur observable. A product source has cost and Schur yield zero at every occupation. Read only. |
| A10 | blocker | §2 notation, C5, C8, E3–E4 | **Fixed.** The essential endpoints of an equal draw of 0 and 1 are now 0 and 1. E3 excludes the earlier counterexample with $r=2$, $\lambda_{\min}=1/4$, $h=0.9$. C8 defines both probabilities in the conditional law, and E4 specifies its mean-square measure. Read only. |
| A11 | blocker | §2 notation, A4–A5, E4 | **Fixed.** The allowed witnesses include $W=I$, which gives zero uniform error for $f=1$, and the E4 predictor includes a constant. Read only. |
| A13 | blocker | §2 notation, D3, §5 | **Fixed.** The joint dimension includes both local factors and the product starts at $x_i+1$. For two bosons on $2\times3$ the two sector dimensions are $3\cdot6$ and $1\cdot3$, giving weights $6/7$ and $1/7$. Read only. [Local dimension formula (22)](/home/tobias/Projects/convex-roofs/refs/matsumoto-2007-symmetric-entanglement-0708.3129/paper.txt:1754) |
| A16 | blocker | B9, §5, graph `bo-freebose` | **Fixed.** Both statements of the sum require distinct eigenvalues and prescribe the continuous limit. At zero qubit field the limit is $\lim_{t\to0}\sinh(t)/t=1$. Read only. |

A1, A3, A4, A5, A6, A7 and A9 remain fixed as recorded in round 2.

The main line can guide wave 2. B6 supplies a preparation law with the same one-particle density that C2 holds fixed. In §5 the uniform law on the simplex computes the partition function. The sector weights and the leading cooling terms each have a separate elementary argument. A12 affects the Hilbert-space identification used in step 3, and A14 affects the bridge from smoothing to interacting bosons.

### A12

**Claim.** B1 identifies the space of square-integrable functions with a subspace of ordinary Fock space and specifies the map from a Fock vector as its symbol. Its own norm formula gives a different scale at each degree. Aschieri’s isometric map includes the factor $1/\sqrt{c_\ell}$ at degree $\ell$. [Local Proposition 4, equation (2.12)](/home/tobias/Projects/convex-roofs/refs/aschieri-2025-sharp-quantization-thesis/paper.txt:4834)

**Smallest example.** For a qubit take $K_\ell=|0^{\otimes\ell}\rangle\langle 1^{\otimes\ell}|$ for $\ell\ge1$. Each is a unit Fock vector killed by pair annihilation. At level one its symbol has squared norm $\int_0^1 t(1-t)\,dt=1/6$. Across levels the symbols are orthogonal and $|s_\ell(K_\ell)(z)|=|z_0z_1|^\ell\le2^{-\ell}$, so their sum even converges uniformly. A preimage under the raw symbol map would have to contain every $K_\ell$, by orthogonality and levelwise injectivity. Its squared Fock norm would be $\sum_{\ell\ge1}1=\infty$.

**Suggested fix.** Specify the unitary map on the completed sum by $K\mapsto\sum_\ell s_\ell(K_\ell)/\sqrt{c_\ell}$. Keep the printed norm identity for each raw symbol.

### A14

**Claim.** Br5 now cites the quadratic result and marks the continuous-cost extension as a guess. Its quadratic sentence identifies each fixed-order marginal of the Gibbs state at inverse temperature $\beta/N$ with a mixture of condensates. Gottlieb identifies the limit of that marginal as $N\to\infty$. [Local Proposition 4 and its Hamiltonian](/home/tobias/Projects/convex-roofs/refs/gottlieb-2005-bosonic-gibbs-quant-ph-0506111/paper.txt:330)

**Smallest example.** Take three qubit bosons with $H_3=\sum_{i<j}Z_iZ_j$, where $Z$ has eigenvalues $+1,-1$. This is Gottlieb’s equation (15) with zero one-body term and pair interaction $2(Z\otimes Z)\Pi_{\rm sym}$, where $\Pi_{\rm sym}$ projects onto symmetric pairs. Across the four occupations the energies are $3,-1,-1,3$. At $\beta=(3/4)\ln 9$ the weights for $e^{-\beta H_3/3}$ are proportional to $1,9,9,1$. The two-particle marginal gives $\langle Z\otimes Z\rangle=-1/5$. Every mixture of $P^{\otimes2}$ gives $\int(\operatorname{Tr}ZP)^2\,d\mu\ge0$. Ran `bin/light -- .venv/bin/python council/plan/round-3/scratch-astra/check.py`. [Exact check](/home/tobias/Projects/convex-roofs/council/plan/round-3/scratch-astra/check.py)

**Suggested fix.** State that for each fixed $k$, the $k$-particle marginal converges as $N\to\infty$ to the mixture with the claimed density. Keep the separate continuous-cost statement as a node target.

### A15

**Claim.** Huang’s Theorem 1 treats varying local dimensions and a promised inverse-polynomial gap between the two possible answers. The plan now gives its conclusion for formation correctly. The words “and likewise for $E_C$” extend NP-completeness to entanglement cost, for which the theorem establishes NP-hardness only. [Local Theorem 1](/home/tobias/Projects/convex-roofs/refs/huang-2014-discord-complexity-1305.5941/paper.txt:161)

**Smallest example.** Read the proof at threshold $a=0$. The reduction gives hardness for both quantities. For formation, a finite ensemble also certifies a yes answer in polynomial time. Remark 2 explicitly leaves membership in NP open for cost. [Local proof and Remark 2](/home/tobias/Projects/convex-roofs/refs/huang-2014-discord-complexity-1305.5941/paper.txt:195)

**Suggested fix.** State the two complexity conclusions separately, retaining the dimension and precision assumptions.

### A17

**Claim.** The dictionary uses ordinary Fock creation and annihilation operators and trace-one reduced states. With those conventions, annihilating one boson from each species contributes a factor $\sqrt\ell$ from each side of a condensate projector at degree $\ell$. This changes the operator identity while preserving the kernel used in B1. [Doubled modes](/home/tobias/Projects/convex-roofs/council/plan/round-3/dictionary.tex:131) · [Marginal convention](/home/tobias/Projects/convex-roofs/council/plan/round-3/dictionary.tex:148)

**Smallest example.** At $\ell=2$, let $K=|00\rangle\langle00|$. Its ordinary partial trace over one particle is $|0\rangle\langle0|$. In the doubled Fock space, $K$ has two bosons in mode 0 of each species. Each annihilator in $a_0b_0$ contributes $\sqrt2$, and the other terms vanish. The resulting operator is $2|0\rangle\langle0|$. Read only.

**Suggested fix.** For $\ell\ge1$ identify the normalized partial trace with $\ell^{-1}\sum_i a_i b_i$ under vectorization.
