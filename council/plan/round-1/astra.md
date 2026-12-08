Score: 6/10
Satisfied: no

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| A1 | blocker | §2 E5, §3 Br6, `an-ldp` | E5 omits the cooling and shrinking-target conditions for the sample-mean rate. | read only |
| A2 | blocker | §1 step 4, §2 B5, §3 Br3, `bo-gap` and `rf-fisher` | The collective variance loses a factor of $1/N$ in Br3, and the story’s qubit energy omits the odd-particle branch. | `bin/light -- .venv/bin/python council/plan/round-1/scratch-astra/check.py`, $N=2,3$ → $0.5$, $1$, $-1/3$ |
| A3 | blocker | §3 Br5, §2 B9 | B9’s scaled free field produces Gibbs laws with affine log density, while Br5 extends the result to nonlinear costs. | read only |
| A4 | blocker | §1 step 4, §2 B6 → C2 → C6, proposed main line | The last-particle construction omits the pure-state draw for mixed inputs and the growing-order estimate used in the proof of C6. | `bin/light -- .venv/bin/python council/plan/round-1/scratch-astra/check.py`, $N=2$, equator → $(1/2,1/2)$ |
| A5 | blocker | §2 A8, `al-grid` | The grid certificate can put its lower bound above its upper bound when the covering radius is too large. | `bin/light -- .venv/bin/python council/plan/round-1/scratch-astra/check.py`, two-pole grid → $2.828427>1$ |
| A6 | blocker | §5, smoothed formation, `sy-smoothed-ef` | Near-product rays determine the cooling exponent that §5 attributes to the maximally entangled spectrum. | read only |
| A7 | blocker | §1 step 3, §2 B1–B3, §8 Q1 | The uniform norm controls roof errors, and a preparation law determines compatible bosonic marginals with no specified particle-number distribution. | read only |
| A8 | blocker | §1 step 5, §2 C5 and C9, §8 Q3–Q4 | Independent-copy distillation lies outside the convex-roof construction on pure input states. | `bin/light -- .venv/bin/python council/plan/round-1/scratch-astra/check.py`, $s=1/2$ → $0.188722$, $0.354579$ |
| A9 | major | §7 M6, proposed channel node | A qubit dephasing channel disproves both the unchanged extreme-law criterion and the claimed action inside the Bose sector. | `bin/light -- .venv/bin/python council/plan/round-1/scratch-astra/check.py`, dephased two-copy condensate → antisymmetric weight $1/4$ |
| A10 | major | §2 B2, B7–B8, C5, C7–C8, D3–D5, E1–E4 and dictionary | The sharp-error constants and the curvature tests need definitions and examples for the intended reader. | read only |

### A1

**Claim.** At fixed temperature $\tau>0$, even zero cost can give an exponentially rare sample mean. The frozen statement lost the limits on temperature and target radius from my earlier analysis draft, statement 9.

**Smallest example.** Take $f=0$ and $\rho=\mathrm{diag}(3/4,1/4)$. For a uniform qubit ray, its first population $X$ is uniform on $[0,1]$. A sufficiently small ball about $\rho$ requires $\bar X>2/3$, whose probability is at most $[(e-1)e^{-2/3}]^m$ by applying Markov’s inequality to $\exp(\sum_i X_i)$. Thus the scaled negative log probability has positive lower bound $\tau[2/3-\ln(e-1)]$, while the claimed roof difference is zero.

**Suggested fix.** Specify the normalised draw law, $\tau_m\downarrow0$, and the event $\|\bar P-\rho\|_2<\epsilon_m$ with $\epsilon_m\downarrow0$ and $m\epsilon_m^2\to\infty$, as in the draft.

### A2

**Claim.** The dictionary defines $K_A=(A\otimes I-I\otimes A)^2/2$. Its expectation on two copies of a ray equals that ray’s single-particle variance. The within-condensate contribution to the variance of the mean carries an additional factor $1/N$. The same collective square in the gap example depends on the parity of $N$, which the story and the graph omit.

**Smallest example.** Let $N=2$, $A=Z=\mathrm{diag}(1,-1)$, and choose each of the two eigenrays of the Pauli $X$ matrix with probability $1/2$, so the one-body density is $I/2$. In either ray the mean of $Z$ is zero and its variance is one. The two-body observable averages to one, while the variance of $(Z_1+Z_2)/2$ is $1/2$. For $N=3$ the eigenvalues of $\sum_i Z_i$ are $\pm1,\pm3$. The least pair energy of $[(\sum_i Z_i)^2-NI]/[N(N-1)]$ is $-1/3$, attained at mean $I/2$ by mixing the two middle occupations. The story gives $-1/2$.

**Suggested fix.** Use $N^{-1}\operatorname{Tr}(K_A\Gamma_2[\mu])$ for the second term, giving the minimum $F_Q(\rho,A)/(4N)$. Carry both parity branches from B5 into the story and the graph.

### A3

**Claim.** A free field is the sum of the same single-particle operator over all particles. In the scaling of B9 its limiting law has log density $\operatorname{Tr}(KP)$ plus a constant. My earlier analysis draft, statement 12, establishes this family, whereas the general smoothed roof has the extra term $-f(P)/\tau$. [Gottlieb, Proposition 3(i)](/home/tobias/Projects/convex-roofs/refs/gottlieb-2005-bosonic-gibbs-quant-ph-0506111/paper.txt:305)

**Smallest example.** At $\rho=I/2$ take $f(P)=(\operatorname{Tr}ZP)^2$. Symmetry gives fitted field zero, so the log density is $-n_z^2/\tau$ plus a constant, where $n_z$ is the Bloch height. This density agrees at opposite points but differs between pole and equator. An affine function on the sphere that agrees at every pair of opposite points is constant.

**Suggested fix.** Restrict Br5 to the maximum-entropy family, including affine costs absorbable into the field. Treat a Bose realisation for nonlinear costs as a separate question.

### A4

**Claim.** A measurement outcome specifies a density matrix for the remaining particle, which can have rank greater than one for a mixed input. My earlier bosons draft, statement 6, refines it into pure rays and bounds the average squared distance between the resulting ray and the measured ray. This same construction gives the estimate used when the marginal order grows in statement 15. The displayed C2 rate uses a different construction that corrects a shifted mean. [Lewin–Nam–Rougerie, Eqs. (2.7)–(2.8)](/home/tobias/Projects/convex-roofs/refs/lewin-2013-definetti-bosonic-1310.2200/paper.txt:283)

**Smallest example.** Let $N=2$ and take $\Gamma=(|00\rangle\langle00|+|11\rangle\langle11|)/2$. For a measured ray $z$, put $t=|\langle0|z\rangle|^2$. The remaining state is $\mathrm{diag}(t,1-t)$, mixed for almost every outcome. Sampling $|0\rangle$ or $|1\rangle$ with probabilities $t,1-t$ produces rays and recovers the required average. For the C6 handoff, take local dimension and single-copy rank both two, block length $n$, $N=8^n$ and $k=\lfloor4^n/n^2\rfloor$. The block rank is $2^n$. The printed B6 error then truncates to $2$, while the same law’s estimate $2(2^n)k/(N-1)+2\sqrt{k\theta_N}$ tends to zero, with $\theta_N=(2^n-1)/(N+2^n-1)$.

**Suggested fix.** Include the conditional pure-state draw and its mean squared distance $\theta_N$ from the measured ray. Carry the resulting growing-$k$ estimate into C6, with a separate dependency for the C2 rate that uses the shifted mean.

### A5

**Claim.** A covering radius $h$ means that every ray is within distance $h$ of a grid ray. My earlier measures draft, statement 17, requires $h^2<\lambda_{\min}$ for the denominator and for guaranteed feasibility of the exact-mean problem. The displayed certificate drops this condition.

**Smallest example.** Take the two qubit poles as the grid, of radius $h=1/\sqrt2$. For $\rho=\mathrm{diag}(3/4,1/4)$ the grid is feasible and $f=n_z^2$ gives $U=1$, $\operatorname{osc}f=1$ and the valid modulus $m_f(t)=\min(4t,1)$. The printed lower endpoint is $2\sqrt2>1$. The square of the mean height gives the lower bound $1/4$, attained by two equal-weight rays at height $n_z=1/2$ with opposite transverse coordinates.

**Suggested fix.** State $r>1$ and $0<h<\sqrt{\lambda_{\min}}$ before the exact-mean grid programme. Handle the one-ray case directly.

### A6

**Claim.** Write $x=1-s_1$ for the weight outside the largest eigenvalue of Alice’s reduced state. Near a product ray the density of $x$ is proportional to $x^{k-1}$, with $k=(a-1)(b-1)$, as in my earlier symplectic draft, statement 13. This endpoint controls cooling because its entropy vanishes. The normalised eigenvalue law includes the orbit-volume factor in Christandl et al., Eq. (2.5) and Corollaries 5.15–5.16. [Local paper](/home/tobias/Projects/convex-roofs/refs/christandl-2014-marginal-distributions-1204.0741/paper.txt:2271)

**Smallest example.** For two qubits the smaller eigenvalue has density $6(1-2x)^2$ for $0\le x\le1/2$. Near $x=0$ its mass is $6\epsilon+O(\epsilon^2)$ on $[0,\epsilon]$, and $k=1$. At $x=1/2$ the density vanishes quadratically and the entropy is one bit. A neighbourhood of that endpoint is exponentially suppressed by the cooling weight.

**Suggested fix.** Explain $k$ at the product-state endpoint and retain the verified expansion. Keep the volume theorem for integrations over pure states, with the continuous limit for coincident field eigenvalues in $Z_1$, and retain Weyl’s dimension formula for the finite-sector count.

### A7

**Claim.** Continuous costs pair with every probability law on rays, including laws supported on finitely many rays. The union of the polynomial symbols is dense in the uniform norm on continuous functions, while completing in mean square gives $L^2(\nu)$ and loses point evaluations. Each law gives one trace-one matrix per particle number, compatible under partial trace. A density matrix on the direct sum of particle sectors would also require a choice of sector probabilities. [Local de Finetti formulation, Eqs. (1.4)–(1.5)](/home/tobias/Projects/convex-roofs/refs/lewin-2013-definetti-bosonic-1310.2200/paper.txt:86)

**Smallest example.** At $\rho=I/2$ take $f_j(P)=-n_z^{2j}$. Its $L^2$ norm is $1/\sqrt{4j+1}$ because the uniform qubit height is uniform on $[-1,1]$. Yet its roof is $-1$ for every $j$, attained by the equal mixture of the two poles. The direct sum of that law’s trace-one lifts also has infinite trace.

**Suggested fix.** Keep ensembles, duality, symbols and constrained energies as the main sequence, pairing continuous costs with laws or their compatible families. State that the uniform error over all density matrices equals $\|f-g\|_\infty$ by averaging and then testing pure states, and give $L^2$ as a second completion.

### A8

**Claim.** A roof agrees with its cost at every pure state, since a pure state has only one preparation law. Distillable entanglement on pure states is their entropy of entanglement, whose convex roof is already $E_F$. C5’s minimum of distillable entanglement over independently repeated Bose blocks is an operational description of formation. C9 instead supplies independent copies of the given mixed state to the parties. [Vidal–Dür–Cirac, Eqs. (2)–(7) and Example 1](/home/tobias/Projects/convex-roofs/refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.txt:55)

**Smallest example.** Set $s=1/2$ in the plan’s two-qubit family, a mixture with probabilities $3/4,1/4$ of the two Bell rays $(|00\rangle\pm|11\rangle)/\sqrt2$. C9 gives $E_D=1-h_2(1/4)\simeq0.188722$, while the unique roof of the pure-state values gives $E_F=h_2((2-\sqrt3)/4)\simeq0.354579$ bits. The two numbers in C9 refute its heading. For a Bell input, repeated one-particle blocks already supply one ebit each, although the one-particle Schur observable $M_1$ is zero.

**Suggested fix.** Name the repeated Bose-block source in the C5 headline and present C9 as distillation from independent copies of the supplied mixed state. Confine the exponential particle requirement in Q3 to recovering a positive rate with the Schur observable of C6.

### A9

**Claim.** A channel can discard part of the mean, so prespecifying its output allows several different input means. The extreme-law criterion must test independence of the measured matrices $\Phi(P_i)$. Applying the channel independently to each particle can also create weight outside the symmetric subspace. M6 is tagged as a guess, and this elementary example settles the proposed formulation.

**Smallest example.** Let $\Phi$ erase the off-diagonal entries in the computational basis. Both $|+\rangle$ and $|-\rangle$ have output $I/2$, so the equal mixture of their point masses is a midpoint of two feasible laws, even though their input projectors are linearly independent. On $|+\rangle^{\otimes2}$ the output is $I_4/4$, assigning probability $1/4$ to the antisymmetric vector $(|01\rangle-|10\rangle)/\sqrt2$.

**Suggested fix.** Record the failed generalisation and organise the surviving convex problem over input means satisfying $\Phi(\sigma)=\rho_{\rm out}$. Specify additional channel hypotheses if a claim about outputs supported on the Bose sector is retained.

### A10

**Claim.** The boson formulas need the falling factorial $(N)_k$, the multi-index factorial $\alpha!$, the factor $b_N$ in B8, and the particular norm $t(K_2)$ in B7. In C and D the essential endpoints, the saving $\Delta$, the outcome probabilities $p_x,q_x$, the sector dimension $d_\lambda$ and the label law conditional on a ray need definitions, as do the random isometry and balancing fixed weights. In E1–E4 define a face and its relative interior, a twice-differentiable test touching from above or below, the covariance on traceless Hermitian matrices, the coefficient $\alpha$ and its allowed radii, inverse temperature $\beta$, and the measure used for the squared norm.

**Smallest example.** For E2 at the uniform qubit, including the identity as a test observable makes the covariance singular because its reading is always one. In the traceless basis $X/\sqrt2,Y/\sqrt2,Z/\sqrt2$ the covariance is $I_3/6$, so the stated inverse makes sense. For B7 the norm is the supremum over unit rays of the sum of singular values of the matrix of the projected two-particle vector. Two equal singular values $1/\sqrt2$ contribute $\sqrt2$, while the vector’s ordinary length is one. [Jeronimo–Wu–Xu, Eq. (3.16)](/home/tobias/Projects/convex-roofs/refs/jeronimo-2026-argmax-definetti-2608.02590/paper.txt:1524)

**Suggested fix.** Introduce the definitions and parameter ranges with their first formulas and give a smallest example for each group. Use the same traceless convention for the fitted witness, whose scalar part otherwise makes it nonunique.
