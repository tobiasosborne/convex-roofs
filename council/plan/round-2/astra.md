Score: 7/10
Satisfied: no

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| A2 | blocker | §1 step 4, B5, Br3, graph `bo-gap` | The graph still gives the even energy for odd particle counts, and the story names an impossible odd-particle occupation. | Probe below, 3 particles → −1/3 |
| A8 | major | §1 step 5, C5–C6, C9, Q3–Q4 | Q4 reverses the operational limits, and Q3 requires exponential occupation even for a source with zero cost. | read only |
| A10 | blocker | §2 notation, C5, C8, E3–E4 | The essential endpoints have reversed definitions, and the missing radius restriction makes the cooling bound false for a biased qubit. | Probe below, zero cost → 0.338561 lower, 0.210721 upper |
| A11 | blocker | §2 notation, A4–A5, E4 | Requiring every witness to be traceless removes the constant from affine approximation and falsifies the verified width formula. | read only |
| A12 | major | §1 step 3, B1, Book candidate 3, Q1 | A locally cited source already proves the doubled-mode decomposition and its normalization, and gives the unitary map for the infinite sum. | read only |
| A13 | blocker | §2 notation, D3, §5 sector weights | The stated sector dimension loses Bob’s factor, and the shifted-lattice product starts one unit too low for unequal local dimensions. | Probe below, two particles on 2 × 3 → (6/7, 1/7) |
| A14 | major | §3 Br5, B8–B9 | A local interacting-boson theorem realizes quadratic Gibbs laws, and a Toeplitz estimate extends the construction to continuous costs at fixed temperature. | Probe below, 512 particles → 0.252825, limit 0.253704 |
| A15 | major | §2 algorithm scope | Huang’s Theorem 1 proves complexity for the formation roof itself, under a promise on precision and varying dimensions. | read only |
| A16 | blocker | §5 one-body partition function | The verified sum divides by zero at a repeated field eigenvalue, including the zero field for the uniform qubit. | read only |

The numerical checks above use `bin/light -- .venv/bin/python council/plan/round-2/scratch-astra/check.py` from the repository root.

**Round-1 dispositions.** Severities here are those of the original findings. The table above gives current severities for issues that remain.

| ID | Original severity | Ruling on the frozen plan |
|---|---|---|
| A1 | blocker | **Fixed.** E5 specifies the draw law, cooling, shrinking radius and growing sample precision. Br6 and the graph agree. Read only. |
| A2 | blocker | **Still open.** Br3 now has the correct Fisher factor and B5 has both energies. The odd case is still wrong in the graph and its optimizer is misidentified in the story. |
| A3 | blocker | **Fixed.** Br5 confines the free-field statement to affine log densities. A14 concerns the new open question about interacting fields. Read only for the free-field ruling. |
| A4 | blocker | **Fixed.** B6 supplies the conditional pure-state draw and growing-order estimate. C2 gives separate arguments, and C6 uses the exact-mean one. Read only. |
| A5 | blocker | **Fixed.** A8 states both necessary restrictions for the printed certificate, $r>1$ and $0<h<\sqrt{\lambda_{\min}}$. Read only. |
| A6 | blocker | **Fixed.** The cooling exponent in §5 now comes from the volume near product rays. A16 concerns the separate partition-function limit also mentioned in the earlier suggested fix. Read only. |
| A7 | blocker | **Fixed.** Step 3 specifies uniform control of roof errors and a family of fixed-particle states compatible under partial trace. A12 concerns the attribution of the added vector form. Read only. |
| A8 | blocker | **Still open.** C5 names its repeated source and C9 correctly distinguishes ordinary distillation. Q3–Q4 still misstate when occupation must grow and which limit comes first. Read only. |
| A9 | major | **Fixed.** M6 records both dephasing counterexamples and formulates the surviving optimization over input means. Read only. |
| A10 | major | **Still open.** Several operator symbols and the covariance coordinates are now defined. C5 and E3 acquire false readings, and C8 still uses undefined probabilities. |

**The main line.** The edge from keeping the last particle to formation now works. Fix $N>1$ and $1\le k<N$, let $b=(N\bmod k)/N$, and apply B6 to a minimizing state $\Gamma$. Its law $\mu$ has the required mean. The eigenvalues of $M_k$ lie between zero and $\log_2d_A$, so replacing $\Gamma^{(k)}$ by $\Gamma_k[\mu]$ costs at most half the trace norm of their difference, times $\log_2d_A$. C1 loses at most $b\log_2d_A$ on the discarded particles and at most $\delta_k^S$ on condensates. Adding these errors gives precisely the proposed bound in C2(ii). This is a deduction from the stated inputs, pending node review. The shifted-mean proof in C2(i) uses a different law. B6 should print its source's range $N>1$, $k<N$, so the denominator is defined. [Local shifted-mean estimate](/home/tobias/Projects/convex-roofs/refs/lewin-2013-definetti-bosonic-1310.2200/paper.txt:283) · [Local measurement estimate](/home/tobias/Projects/convex-roofs/refs/chiribella-2010-estimation-cloning-1010.1875/paper.txt:371)

### A2

**Claim.** Br3 now gives the least within-condensate variance as $F_Q/(4N)$. A Dicke state has fixed integer occupations in the two modes. The graph gives the wrong odd-$N$ energy, and no Dicke state has half of an odd number of particles in each mode.

**Smallest example.** For $N=3$ the probe gives energies $1,-1/3,-1/3,1$ in occupation order. The graph predicts $-1/2$. Equal weights on the two middle occupations give one-body density $I/2$ and attain $-1/3$.

**Suggested fix.** Carry B5’s two branches into the graph. Use the middle occupation for even $N$ and the equal mixture of the neighboring occupations for odd $N$.

### A8

**Claim.** An operational distillation rate for a fixed state takes the limit over independent repetitions of that state. C5 therefore first repeats each fixed $N$-boson block, then minimizes its rate at the given density and lets $N$ grow. Q4 lists the limits in the other order. C6 forces exponential occupation only when the Schur observable must recover a positive cost. [Local symmetric-source rate theorems](/home/tobias/Projects/convex-roofs/refs/matsumoto-2007-symmetric-entanglement-0708.3129/paper.txt:871)

**Smallest example.** Let one draw choose $|00\rangle$ or the Bell ray $(|00\rangle+|11\rangle)/\sqrt2$ equally. With independent repetitions of each fixed-size block, C5 gives a distillation rate per particle tending to $1/2$. A single growing block has rate zero because the product branch has probability $1/2$ at every size. For the input $|00\rangle$ alone the cost is zero, and $N=1$ gives the correct Schur value at every coding length.

**Suggested fix.** State the order of the repetition limit, minimization, and particle limit in Q4. Add the positive-cost hypothesis in Q3 and in the last sentence of story step 5.

### A10

**Claim.** The essential infimum is the greatest almost-sure lower bound, and the essential supremum is the least almost-sure upper bound. The notation paragraph reverses the extremizations. E3 gives a formula for the cap coefficient $\alpha$ while omitting its radius condition $0<h^2<r\lambda_{\min}$.

**Smallest example.** For the equal product/Bell draw in A8 the entropy takes values $0,1$. Every negative number is an almost-sure lower bound, so there is no *least* such real number. For E3 take $f=0$, $\tau=1$ and $\rho=\mathrm{diag}(3/4,1/4)$. Every feasible law has mean Bloch height $1/2$. Comparing its relative entropy against the uniform law with that against the density proportional to $e^{n_z}$ gives the lower bound $1/2-\ln(\sinh 1)=0.338561$. At $h=0.9$ the displayed upper bound is $2\ln(1/h)=0.210721$.

**Suggested fix.** Reverse the endpoint definitions and restore the radius condition from analysis statement 7. At C8 define the outcome probability $q_x(P)=\operatorname{Tr}(K_x P K_x^\dagger)$, its ensemble mean $p_x$, and the normalized outgoing ray for $q_x>0$ and specify that E4 takes the mean square under $p\,d\nu$.

### A11

**Claim.** Adding a scalar identity to a witness cancels out in the dual expression $\operatorname{Tr}(W\rho)+e(W)$. A4 minimizes the uniform error $\|f-y_W\|_\infty$ without that compensating term. This minimum depends on the scalar, as the independent width verification explicitly requires. [Width verification, V6](/home/tobias/Projects/convex-roofs/plan/drafts/neon-verify-2.md:175)

**Smallest example.** For a qubit let $f=1$. Every preparation costs one, so the largest spread is zero. A traceless $W$ has eigenvalues $-t,t$ with $t\ge0$, giving $\|1-y_W\|_\infty=1+t$. A4 predicts a spread of two. The unrestricted choice $W=I$ gives zero error. In A5 the same constant cost occurs for $B=C=I$ and $A=0$, where the printed zero-slack identity also needs $W=I$.

**Suggested fix.** Use traceless matrices for covariance and for fitting a field up to addition of a scalar. Retain the identity in A4–A5 and in the space of predictors in E4, or write each affine predictor as $c+y_{W_0}$ with $\operatorname{Tr}W_0=0$.

### A12

**Claim.** Chapter 4 of Aschieri–Ruba–Solovej defines the contraction kernel in (2.3)–(2.4), makes its symbol map isometric in Proposition 4, and gives the full projective-space sum in Proposition 5. Their contraction pairs one index of each species, which has the same kernel as $\sum_i a_i b_i$. At equal occupations $\ell$ the square of their multiplier (2.12) is $(2\ell+r-1)!/[(r-1)!(\ell!)^2]=1/c_\ell$. Thus the levelwise map from an ordinary Fock vector to a function of equal norm is $v_\ell\mapsto s_\ell(v_\ell)/\sqrt{c_\ell}$. [Contraction kernel](/home/tobias/Projects/convex-roofs/refs/aschieri-2025-sharp-quantization-thesis/paper.txt:4735) · [Isometry and normalization](/home/tobias/Projects/convex-roofs/refs/aschieri-2025-sharp-quantization-thesis/paper.txt:4834) · [Projective decomposition](/home/tobias/Projects/convex-roofs/refs/aschieri-2025-sharp-quantization-thesis/paper.txt:4893)

**Smallest example.** The qubit matrix $|0\rangle\langle1|$ has squared Fock norm one and symbol $\bar z_0z_1$. Its squared function norm is $\int_0^1 t(1-t)\,dt=1/6$, so multiplication by $\sqrt6$ gives the isometry. The kernel selects degree-$\ell$ functions orthogonal to lower degrees. For instance, $1+n_z$ has polynomial degree one but includes a constant component.

**Suggested fix.** Mark the vector decomposition and its normalization as cited, give the normalized map when completing the infinite sum, and credit the roof application as the contribution. Use “harmonics of degree $\ell$” where the story means the orthogonal component of that degree.

### A13

**Claim.** A Schur sector collects states with one fixed permutation label $\lambda$. On the full bipartite Bose space its dimension is the product of the dimensions of Alice’s and Bob’s unitary factors, while the notation paragraph supplies just one local dimension for $d_\lambda$. With $a\le b$ and $x_i=\lambda_i+a-i$, the extra factors from Bob’s dimension are $\prod_{u=1}^{b-a}(x_i+u)$ for each row $i$. [Matsumoto, dimension formula (22)](/home/tobias/Projects/convex-roofs/refs/matsumoto-2007-symmetric-entanglement-0708.3129/paper.txt:1754) · [Independent count, V5](/home/tobias/Projects/convex-roofs/plan/drafts/neon-verify-1.md:149)

**Smallest example.** On $2\times3$ with $N=1$ the only sector has probability one. Alice's local dimension gives $2/6$ in D3. At $N=2$ the labels $(2)$ and $(1,1)$ have local dimension products $3\cdot6$ and $1\cdot3$, so the probabilities are $6/7$ and $1/7$. The printed factorial starts at $x_i$ and kills the first label because its second row has $x_2=0$, giving probabilities zero and one.

**Suggested fix.** Define the joint dimension as $\operatorname{Tr}Q_\lambda=\dim U_\lambda^A\dim U_\lambda^B$ and restore the product starting at $x_i+1$ from formation statement 15. The sector count belongs with the dimension formula, as the revised architecture proposes.

### A14

**Claim.** For a cost quadratic in the pure projector, Gottlieb’s Proposition 4 gives every fixed-order marginal of the limiting interacting Gibbs state as the corresponding condensate mixture, with precisely the exponential of the one- plus two-body energy as density. For continuous $g=f-y_W$ at fixed $\tau>0$, there is also a whole-state route using the plan’s $T_N$, the operator formed by weighting condensate projectors. The product estimate in Aschieri–Ruba–Solovej, Chapter 4, Theorem 2 at first order, gives $\|T_N(u)T_N(v)-T_N(uv)\|_{\rm op}\to0$ for smooth functions and hence for continuous ones by uniform approximation and $\|T_N(u)\|_{\rm op}\le\|u\|_\infty$. Applying this to powers of $g$ and uniformly approximating the exponential by polynomials gives $\|e^{-T_N(g)/\tau}-T_N(e^{-g/\tau})\|_{\rm op}\to0$. [Gottlieb, Proposition 4](/home/tobias/Projects/convex-roofs/refs/gottlieb-2005-bosonic-gibbs-quant-ph-0506111/paper.txt:344) · [Toeplitz product estimate](/home/tobias/Projects/convex-roofs/refs/aschieri-2025-sharp-quantization-thesis/paper.txt:4591)

**Smallest example.** For the squared qubit height $f(P)=(\operatorname{Tr}ZP)^2$, mean $I/2$ and $\tau=1$, the fitted field vanishes by symmetry. Take the pair interaction $2 Z\otimes Z$ compressed to symmetric pairs in Gottlieb’s (15), with zero one-body term and inverse temperature $1/N$. The probe gives a two-particle $Z\otimes Z$ expectation of $0.252825$ at $N=512$. The limiting law on the height $x\in[-1,1]$ has density proportional to $e^{-x^2}$ and gives $0.253704$.

**Suggested fix.** Cite the quadratic case and add the fixed-temperature general corollary as a node target. After division by trace, the Toeplitz operator on the right is exactly the lift of the fitted Gibbs law, and the operator-norm error above gives a vanishing trace-norm error because its trace before normalization is $D_N\int e^{-g/\tau}d\nu$ and $\|A\|_1\le D_N\|A\|_{\rm op}$.

### A15

**Claim.** Huang’s Theorem 1 concerns entanglement of formation itself. For variable local dimensions $m,n$ it gives NP-completeness of deciding between $E_F(\rho)\le a$ and $E_F(\rho)\ge a+\epsilon$ under an inverse-polynomial promise gap $\epsilon$. This means an efficient general decision algorithm would yield one for every problem in NP. The discord result cited in the scope paragraph is Huang’s Theorem 2. [Huang, Theorem 1](/home/tobias/Projects/convex-roofs/refs/huang-2014-discord-complexity-1305.5941/paper.txt:161) · [Huang, Theorem 2](/home/tobias/Projects/convex-roofs/refs/huang-2014-discord-complexity-1305.5941/paper.txt:236)

**Smallest example.** In Huang’s reduction the threshold is $a=0$. A separable input has formation zero, and an input promised sufficiently far from the separable set has formation at least $\epsilon$. This is precisely a decision problem about the roof the plan proposes to compute.

**Suggested fix.** State the formation promise problem directly, including its precision and varying dimensions. Describe the A8 grid as a net on projective space of real dimension $2r-2$, with the Bloch sphere as the qubit example.

### A16

**Claim.** Section 5 displays the sum for $Z_1(K)$ for arbitrary eigenvalues of the field $K$. Its denominators require distinct eigenvalues, while the defining integral is continuous for every Hermitian field. The geometric interpretation of the uniform population law fits this calculation, and the revised section correctly attributes the sector count and cooling exponent to elementary proofs. [Analysis statement 11](/home/tobias/Projects/convex-roofs/plan/drafts/astra-analysis.md:95) · [Duistermaat–Heckman, qualification on isolated fixed points](/home/tobias/Projects/convex-roofs/refs/duistermaat-1982-reduced-phase-space/paper.txt:507)

**Smallest example.** Take $K=0$ on a qubit. The defining integral is one and both terms of the displayed sum divide by zero. Taking the two eigenvalues $t,-t$ gives $\sinh(t)/t\to1$.

**Suggested fix.** Specify distinct eigenvalues before the sum and prescribe its continuous limit when eigenvalues coincide. The zero-field example gives the normalization needed at the uniform state.
