---
id: "mc-largen"
title: "A random space spanned by product vectors can cost entanglement to fill uniformly"
status: "draft"
status_note: "Proofs submitted for independent review"
source: "nodes/mc-largen.md"
depends: "[in-ecost]{.node}, [mc-meanfield]{.node}, [mc-ladder]{.node}, [mc-fluct]{.node}, [sh-rates-2]{.node}, Fukuda–Nechita, Propositions 2.6, 2.9 and 6.5"
---

Choose a uniformly random $m$-dimensional space in a qubit times an $m$-level system. Almost surely it has a basis of product vectors, so a separable mixture of these generally nonorthogonal rays has exactly this support. **The uniform state on the same space costs a positive number of ebits per copy, even as $m$ tends to infinity.** Its almost-sure lower and upper limiting bounds are approximately **0.019953 and 0.557305** ebits. The lower bound holds after arbitrarily many copies have been optimised. It comes from the limiting spectrum of a partially transposed random projection. The upper bound comes from an explicit ensemble. They leave the value of the cost and its difference from one-copy formation open. [Numerical values of the exact constants](../runs/mc-largen/checks.json)

## Candidates

**A. The random subspace and its conjugate.** For a fixed output dimension $k$ and fraction $t$ of the ambient space, the planar limit takes the environment dimension $m$ to infinity. Belinschi–Collins–Nechita compute the one-use minimum and the entropy of one two-use input. This input joins a basis of the support to its complex conjugate in equal amplitudes. Both marginal states are the uniform states on their supports. But the specified two-use target for formation is the *product* of those marginals. A single such input can occur in an ensemble of that product with weight at most the inverse squared support dimension. The $Delta$ in [mc-meanfield]{.node}, Statement 4, must be the deficit of a **roof**. Applying it with the channel deficit is an invalid inference. Statement 4 below accounts for the order-one constant without assigning it all to binding. Pomeransky's criterion does give strict binding for each sufficiently large finite violating draw. A smoothed trial ensemble below gives a lower bound of order $1/(D_m^2\log D_m)$ for the actual binding, where $D_m$ is the support dimension. A lower bound independent of $m$ is open. The earlier finite conversion in [mc-meanfield]{.node}, Statement 5, assumes a positive output floor and its specified deterministic example uses an unrefereed preprint. The present bound is unconditional and keeps the original random state. The house support has additive formation. [Belinschi–Collins–Nechita, Theorems 5.2, 6.2–6.3](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf) · [Pomeransky, Eqs. (33)–(34)](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf)

**B. Exponential boson number.** A boson carries a word of $n$ uses, and the imposed mean of one boson is $\rho^{\otimes n}$. The proposed straight line with saturation concerns the *infimum* of a distillation rate over sources. Its initial value and large-exponent endpoint on the house disc are known. The two endpoints give no matching lower bound in between. An occupation count gives an improvement: the entropy of the target, in place of its log rank, suffices as the exponent for recovering its cost on the disc. Statement 5 gives the exact maximum entropy density of the admissible bosonic states and the exact limiting rate of the random-phase source across the full crossover. The straight line requires optimising a difference of entropies for the *same* state. It remains open at mixed entangled points. [sh-rates-2, Statements 6–7](sh-rates.tex)

**C. Which lower bounds can mean field certify?** A symmetric intensive observable in the sense of Raggio–Werner can be uniformly approximated by a reading on a fixed number of sites, averaged over the choice of sites. Repeating finite blocks and randomly permuting them hides their internal correlations from every such reading. This gives an *exact* limit on all these certificates: minimise formation after requiring only the one-site marginals, and then regularise. A single one-site matrix already attains that limit. The older broadcast regularisation names precisely this weakening of the mean constraint. Statement 3 identifies its dual here and gives the exact criterion for attaining $E_C$ with this class of witnesses. It does not decide equality with $E_C$ in general. On the house disc the one-site tangent attains all three quantities. [Raggio–Werner, Definition II.1](../refs/raggio-1989-general-mean-field/paper.pdf) · [Piani et al., p. 2 and note 24](../refs/piani-2009-broadcast-0901.1280/paper.pdf)

**D. Stability per site.** There are two different questions even for a fixed state. A radius excluding *any* strict improvement in a mean one-site distance is equivalent to additivity, since one can hide any offending finite block among arbitrarily many contacts. A specified positive saving per site, on the other hand, forces a positive density of impurity among the one-site marginals of the preparation. Statement 6 gives a uniform modulus without curvature hypotheses. Whether the indicated one-site curvature or invertibility hypotheses suffice for additivity is open here. The finite-angle theorems alone cannot establish that implication. The house tangent holds globally. [mc-fluct, Statements 1, 3 and 3a](mc-fluct.md)

**E. The flat-state prediction.** The flat-state part of prediction 5 in the parallel exploration proposes that the uniform state attains the planar one-copy minimum asymptotically. The qubit, at support fraction one half, is a decisive test. Here the minimum is exactly zero in every finite dimension, so every tensor-power minimum is zero as well. A state-dependent lower bound can nevertheless detect a positive cost. We pursue this and the witness question because both remove an otherwise uncontrolled change of constraint. In the unrestricted wording all three parts of prediction 5 fail on the qubit example. The uniform state costs a positive amount, and a product ray beats the Bell ray and its powers. All three restrictions to the intended Bell-violating regime remain undecided. [Parallel predictions, §3](../explore/large-n/predictions.md)

## The state on a random half-dimensional support

::: {.hyp #H1}

$P_m=U_m Q_m U_m^\dagger$ on $\mathbb C^2\otimes\mathbb C^m$, with $Q_m=|0\rangle\langle0|\otimes I_m$ and independent Haar unitaries $U_m$ (uniform, invariant under multiplication by any fixed unitary). Write $\tau_m=P_m/m$. All probabilities refer to the product of these laws. $\Gamma$ as a superscript transposes Alice's matrix indices in this basis. For a Hermitian $X$, $X_-$ replaces each eigenvalue $x$ by $\max(-x,0)$. Every entropy is in bits. Each fixed finite state has $E_C=\inf_n E_F(\rho^{\otimes n})/n$ by [in-ecost]{.node}.

:::

::: {.statement title="1. A two-sided interval for the cost on a product-spanned support"}

Under [H1]{.usehyp}, almost surely for every $m$ there is a separable state with support $\operatorname{ran}P_m$. For the uniform state on that support, almost surely
$$
c\ \le\ \liminf_{m\to\infty} E_C(\tau_m)\ \le\ \limsup_{m\to\infty}E_C(\tau_m)\ \le\ \limsup_{m\to\infty}E_F(\tau_m)\ \le\ 2-1/\ln2 .
$$
For the exact constant let $a=2-\sqrt3$, $d=2+\sqrt3$, $B=3/2$ and let $Y$ have density $2\sqrt{(y-a)(d-y)}/[\pi y(4-y)]$ on $[a,d]$. Set $X=(Y-1)/2$. For a spectral test $0\le f\le1$ put $p=2\mathbb E f(X)$, $v=-2\mathbb E[X f(X)]$, $w=2\mathbb E f(X)^2-(p+v)^2$. Use $c_f=0$ when $v\le0$, and otherwise put
$$
 c_f=\frac{1}{\ln2}\left[\frac{v}{B}-\frac{w}{B^2}\ln(1+Bv/w)\right]>0.
$$
Take $c$ to be the larger of the two $c_f$ for the negative spectral projector $f(x)=\boldsymbol{1}_{x<0}$ and the continuous ramp $f(x)=\min(1,\max(0,(1-5x)/2))$. The latter gives the quoted numerical bound. In fact every fixed $f$ continuous except on a set of zero limiting probability gives a valid lower bound by the same argument. There is no uniformity requirement on the block length in a random-matrix limit. The finite-state lower witness in Statement 2 works for **every** block length before taking $m\to\infty$.

:::

::: proof

::: {.step #product-basis}
A matrix pencil gives a basis of product vectors. A Haar support has the law of the kernel of an $m$ by $2m$ matrix $(G_0\ G_1)$ of independent complex standard Gaussians, by unitary invariance. Almost surely $G_1$ is invertible and $-G_1^{-1}G_0$ has $m$ distinct eigenvalues. The determinant and the discriminant after clearing denominators are nonzero polynomials, as seen by taking $G_1=I$ and $G_0$ diagonal with distinct entries. For an eigenvector $v_i$ of eigenvalue $z_i$, $(|0\rangle+z_i|1\rangle)\otimes v_i$ is in the kernel. These $m$ vectors are independent by their first components. Any positive mixture of their normalised projectors has the specified full support and cost zero. Tensoring product rays proves that every support-power minimum is zero, also for the conjugate pair and its powers. At $k=2,t=1/2$ the paired Bell output instead has limiting spectrum $(5/8,1/8,1/8,1/8)$ by Belinschi–Collins–Nechita, Theorem 6.2. Products of such Bell rays retain that positive entropy per pair. Countably many probability-one assertions hold simultaneously.
:::

::: {.step #law}
Identify the limiting eigenvalue law, including its negative edge. Use normalised trace $\mathrm{tr}=\operatorname{Tr}/(2m)$. The deterministic matrix units $e_{ij}=|i\rangle\langle j|\otimes I_m$ have the same polynomial traces and norms for every $m$. In particular $Q_m=e_{00}$. Fukuda–Nechita, Proposition 2.6 (Collins–Male), gives almost-sure convergence of normalised traces **and norms** of every fixed polynomial in these matrices and $U_m,U_m^\dagger$. This is strong asymptotic freeness. Here its role is that the eigenvalue distribution and both edges of the indicated self-adjoint polynomial have deterministic limits. Indeed $P_m^\Gamma=\sum_{ij}e_{ij}P_m e_{ij}$ is such a polynomial, with a faithful limiting trace. Uniform polynomial approximation on a bounded interval gives the same conclusion for continuous functions of this polynomial, including the negative part. [Fukuda–Nechita, Definition 2.5 and Proposition 2.6](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)

Fukuda–Nechita, Proposition 6.5, Eq. (6.24), identifies the limiting trace moments. For $k=2,t=1/2$ the variable has the law of $X=(Y-1)/2$, where $Y$ is the sum of four free projections of trace one half. In elementary terms the operation adds the limiting spectra of independently rotated large matrices. The three positive Bernoulli summands and one negative one in (6.24) give this expression because negating a fair Bernoulli has the law of subtracting one from a fair Bernoulli. Proposition 2.9, Eq. (2.29) with $T=4$, gives $Y$ density $2\sqrt{(y-a)(d-y)}/[\pi y(4-y)]$ on $[a,d]$, with no atoms. **Equation (6.34) alone computes expected moments.** The preceding almost-sure polynomial convergence is what licenses both the almost-sure law and use of its edge; boundedness identifies the moments with their expectation limits. There is no atom at zero, so the normalised rank of the negative spectral projector also converges. Consequently $m^{-1}\operatorname{Tr}[(P_m^\Gamma)_-^2]\to u=2\mathbb E X_-^2$, while $\|(P_m^\Gamma)_-\|\to(1-a)/2$. The factor two in $p,v,u$ comes from the rank $m$ against ambient dimension $2m$. [Fukuda–Nechita, Eqs. (2.29), (6.24), (6.34)](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)
:::

::: {.step #lower}
Apply the half-rank bound in Statement 2 to $P_m$. The normalised traces of the bounded functions defining $p,v,w$ converge since their discontinuity sets have limiting mass zero. The negative spectral projector gives $v>0$ since $a<1$. Moreover $w\ge v^2>0$: at finite rank $w$ bounds the second moment of a field whose mean is $-v$. Positivity follows from $\ln(1+x)<x$ for $x>0$.
:::

::: {.step #upper}
To prepare $\tau_m$, mix an orthonormal eigenbasis $w_i$ of $P_m Q_m P_m$ on $\operatorname{ran}P_m$ with equal weights. Measuring Alice in the computational basis on $w_i$ returns zero with probability $\lambda_i=\langle w_i,Q_m w_i\rangle$. Erasing off-diagonal entries can only increase entropy, so the ensemble costs at most $m^{-1}\sum_i h_2(\lambda_i)$. Proposition 2.6 again gives the limit. The projections $Q_m$ and its independent Haar conjugate $P_m$ become free projections of trace one half; equivalently the deterministic projection and its conjugate by a free Haar unitary are free (alternating centred words have zero trace by expanding the conjugations). The free product-of-projections law, Proposition 2.9, Eq. (2.27), has mass one half at zero on ambient space and density $1/[2\pi\sqrt{x(1-x)}]$. Restriction to $\operatorname{ran}P_m$ removes the extraneous half and doubles the density. The elementary integral of $h_2$ against $dx/[\pi\sqrt{x(1-x)}]$ is $2-1/\ln2$. For example, put $x=\sin^2\theta$ and differentiate $\int_0^{\pi/2}\sin^p\theta\,d\theta=\sqrt\pi\,\Gamma((p+1)/2)/(2\Gamma((p+2)/2))$ at $p=2$. [Fukuda–Nechita, Proposition 2.9](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)
:::

::: {.step .qed}
The probability-one event is the intersection of those above. Subadditivity gives $E_C(\tau_m)\le E_F(\tau_m)$ separately for every $m$. Nothing in the squeeze identifies a limit of $E_C$.
:::
:::

::: {.statement title="2. A finite-state lower witness that survives regularisation"}

For any orthogonal projection $P$ of rank $r\ge1$ on $\mathbb C^2\otimes B$, set $A=(P^\Gamma)_-$, $u_P=\operatorname{Tr}(A^2)/r$ and $b_P=3\|A\|/2$. Then
$$
E_C(P/r)\ \ge\ u_P\frac{b_P-\ln(1+b_P)}{b_P^2\ln2},
$$
with the continuous coefficient $1/(2\ln2)$ at $b_P=0$.

If $r=\dim B$, there is also a half-rank estimate. Take any $0\le D\le I$, $p=\operatorname{Tr}D/r$, $v=-\operatorname{Tr}(P^\Gamma D)/r$ and $w=\operatorname{Tr}(D^2)/r-(p+v)^2$. The lower bound is the expression for $c_f$ in Statement 1 evaluated at these finite $p,v,w$, or zero if $v\le0$. In particular use $D=f(P^\Gamma)$.

:::

::: proof

::: {.step #tensor-witness}
Let $Z>0$ with $0\le Z^\Gamma\le I$. On any number $n$ of copies, every state $\sigma$ separable across the two legs has $\sigma^\Gamma\ge0$, trace one and $\operatorname{Tr}\sigma Z^{\otimes n}\le1$. For a pure block ray $v$, take $\sigma$ to be its mixture of Schmidt basis products with the Schmidt probabilities. The relative entropy $D(P_v\|\sigma)=\operatorname{Tr}P_v(\log_2 P_v-\log_2\sigma)$ on the occupied space equals its entanglement entropy. Measure in the eigenbasis of $Z^{\otimes n}$. Relative entropy decreases under measurement. For the two resulting laws $p,q$ and positive eigenvalues $z_i$, the classical log sum inequality gives $D(p\|q)\ge\sum p_i\log_2 z_i-\log_2\sum q_i z_i$. This follows by comparing $p$ with the normalised law proportional to $q_i z_i$. Thus $s(v)\ge\langle v|\log_2 Z^{\otimes n}|v\rangle$. Averaging at mean $\rho^{\otimes n}$ yields $E_C(\rho)\ge\operatorname{Tr}\rho\log_2 Z$. [Ruskai, monotonicity Eq. (7)](../refs/ruskai-2002-entropy-quant-ph-0205064/paper.pdf)
:::

::: {.step #moment-bound}
Take $H=A^\Gamma$, $b=b_P$ and $\rho=P/r$. Any unit qubit-by-$B$ ray has at most two Schmidt probabilities $p,1-p$. The positive part of its partially transposed projector has trace $1+\sqrt{p(1-p)}\le3/2$, by diagonalising its two-by-two off-diagonal block. Hence $H\le bI$ by testing on unit rays. Trace duality and preservation of the Hilbert–Schmidt norm under transposition give
$$
 \operatorname{Tr}\rho H=-u_P,\qquad \operatorname{Tr}\rho H^2\le r^{-1}\operatorname{Tr}H^2=u_P .
$$
With $\lambda=1/(1+b)$, $Z=I-\lambda H>0$ and $0\le Z^\Gamma=I-\lambda A\le I$. For $h\le b$, Taylor's formula with integral remainder bounds $-\ln(1-\lambda h)-\lambda h$ by $h^2[-\ln(1-\lambda b)-\lambda b]/b^2$: its ratio to $h^2$ is $\lambda^2\int_0^1(1-v)(1-v\lambda h)^{-2}dv$, increasing in $h$. Apply the scalar inequality to the eigenvalues of $H$, then take the state expectation. The preceding two moments give the stated coefficient after substitution of $\lambda$ and division by $\ln2$.
:::

::: {.step #half-rank}
Use the positive contraction $D$ in $H=D^\Gamma$, with $B=3/2$. Again $H\le B I$, and $\operatorname{Tr}\rho H=-v$. Now $\operatorname{Tr}H^2/r=\operatorname{Tr}(D^2)/r$ and $\operatorname{Tr}H/r=p$. On the complementary space the mean of $H$ is $p+v$ since it too has rank $r$. Its second moment is at least the square of this mean. Therefore $\operatorname{Tr}\rho H^2\le w=\operatorname{Tr}(D^2)/r-(p+v)^2$. For $v>0$, $w\ge v^2$. The same logarithm inequality as above gives the numerator $\lambda v-(w/B^2)[-\ln(1-\lambda B)-\lambda B]$ for every $0\le\lambda<1/B$. Set $\lambda=v/(w+Bv)$ to obtain the displayed half-rank estimate. The finite bound relies on the barycentre being the full, equally weighted projection; an arbitrary state with this support need not have this second moment.
:::
::: {.step .qed}
If $A=0$, the bound reads $E_C\ge0$. This proof uses neither a continuity bound whose dimension grows with $n$ nor monotonicity of logarithmic negativity as a lower bound for ordinary dilution.
:::
:::

**Closest results.** Fukuda–Nechita compute the random spectral law and bounds for regularised minimum output entropy. Every such minimum here is exactly zero. Wang–Jing–Zhu give a faithful lower bound on cost for each nonpositive-partial-transpose state, via a different optimisation. Positivity separately at every $m$ would allow the cost to vanish as $m$ grows. Our added assertion is the dimension-independent, two-sided interval for this specified flat state on a product-spanned support. No claim of priority for using negativity to lower-bound cost is needed. [Fukuda–Nechita, Proposition 4.4 and §6.3](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf) · [Wang–Jing–Zhu, Theorem 1 and Proposition S9](../refs/wang-2023-faithful-2311.10649/paper.pdf)

**On the house disc.** The fixed support $\operatorname{span}\{|00\rangle,|11\rangle\}$ is also product-spanned. Its uniform state is the separable mixture of the two indicated rays: $A=0$ in Statement 2, and the ensemble in the upper-bound step costs zero. For general $\rho=(I+xX+zZ)/2$ on the disc, $E_C=E_F=F(|x|)$ with $F(s)=h_2((1+\sqrt{1-s^2})/2)$; two states on the same support can already have different costs. What the planar theorem adds is a positive asymptotic lower bound even for the **uniform** state of the random support. [rb-formation, Statements 1 and 4](rb-formation.md)

**An interval of support fractions (corollary of Statements 1–2).** Put $r_m=\lfloor2tm\rfloor$ with $0<t<1$, use the flat state $\tau_{m,r_m}$ on a Haar support of this dimension, and take sufficiently large $m$ that $r_m>0$. Then
$$
 \liminf_m E_C(\tau_{m,r_m})\ \ge\ c_0-\frac{|2t-1|}{\max(1,2t)}\log_2\sqrt3\qquad\text{almost surely}.
$$
Here $c_0=u[b_0-\ln(1+b_0)]/(b_0^2\ln2)$ with $u=2\mathbb E X_-^2$ and $b_0=3(\sqrt3-1)/4$. In particular at $t=499/1000$ this exceeds the strictly positive planar minimum of the support. Thus the counterexample to the flat-state part of prediction 5 persists on the side where **no product ray exists**.

::: proof
::: {.step #coupling}
Use the first $r_m$ and the first $m$ columns of the same Haar unitary. Half the trace norm distance of the flat states is $|r_m-m|/\max(r_m,m)$ by simultaneous diagonalisation. The first witness (step [moment-bound](#moment-bound)) built at rank $m$ works for every target by step [tensor-witness](#tensor-witness). The negative part of the partial transpose of a pure qubit-by-$B$ projector has trace at most $1/2$. Thus the field $H$ used there has spectrum in $[-b/3,b]$. With $\lambda=1/(1+b)$ the range of $\log_2 Z_m$ has width at most $\log_2(1+4b/3)$. Multiplying this width by the trace distance bounds the loss in expectation (subtract the spectral midpoint). Step [law](#law) makes the width bound tend to $\log_2\sqrt3$. The marginal law of the chosen $r_m$-space is the specified Haar law.
:::
::: {.step .qed}
For $r_m<m$, condition on the $m$-space in the coupling. Its only product directions are the finitely many eigenvectors from step [product-basis](#product-basis); the putative direction with zero first component is ruled out by $G_1$ invertible. A random proper subspace misses each. Belinschi–Collins–Nechita, Theorem 5.2, gives the limiting support entropy $h_2(1/2+\sqrt{t(1-t)})$ for $t<1/2$. At $t=499/1000$ the two values are approximately $0.00783804$ bits (lower bound on cost) and $0.0000213743$ bits (minimum), respectively. [Numerical comparison](../runs/mc-largen/checks.json) For an elementary strict comparison, the density of $Y$ exceeds $1/7$ on $[1/3,2/5]$ and $[2/5,3/5]$. Bound each square-root factor below and the denominator above on each interval, using $a<27/100$, $d>37/10$, $\pi<22/7$. Thus $u>(2/7)[(1/15)(3/10)^2+(1/5)(1/5)^2]=1/250$. Since $b_0<11/20$ and $b_0-\ln(1+b_0)=\int_0^{b_0} v/(1+v)dv\ge b_0^2/[2(1+b_0)]$, one gets $c_0>9/5000$ using $\ln2<7/10$. The coupling loss is below $(1/500)(4/5)$ since $3^5<2^8$. The smaller Schmidt weight at $499/1000$ is $10^{-6}/(1/2+\sqrt{1/4-10^{-6}})<2\cdot10^{-6}$. Its binary entropy is below $2\cdot10^{-6}\log_2(e/(2\cdot10^{-6}))<42\cdot10^{-6}$. The resulting cost lower bound strictly exceeds this support minimum. [Belinschi–Collins–Nechita, Proposition 2.2(5), Eq. (6), Theorem 5.2](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf)
:::
:::

## What every approximately symmetric witness can certify

::: {.hyp #H2}

Work on the finite-dimensional support $V$ of the target $\rho$. At length $n$ an intensive lower witness is a Hermitian observable $H_n$ on $V^{\otimes n}$ with $\langle H_n\rangle_\psi\le s(\psi)/n$ for every unit vector. For an observable $K$ on $k$ sites, $\mathrm{Sym}_n(K)$ is $K$ tensored with identities and averaged over all site permutations. An approximately symmetric sequence is symmetric and for every $\epsilon>0$ has some fixed $k,K$ with $\|H_n-\mathrm{Sym}_n(K)\|\le\epsilon$ eventually. For example $n^{-1}\sum_j W_j$ averages one matrix. This is Raggio–Werner's Definition II.1 for a scalar additional system. [Original definition](../refs/raggio-1989-general-mean-field/paper.pdf)

:::

::: {.statement title="3. The exact value of this class of cost certificates"}

Let $G(\rho)=\inf_{l\ge1}l^{-1}\min E_F(\xi)$, where $\xi$ is an $l$-rung state with each rung marginal $\rho$. Correlations between rungs are allowed. Under [H2]{.usehyp},
$$
 G(\rho)=\max_{(H_n)}\lim_{n\to\infty}\operatorname{Tr}H_n\rho^{\otimes n}\ \le\ E_C(\rho).
$$
The maximum ranges over approximately symmetric lower witnesses. A single averaged one-site matrix attains it. Such a sequence certifies $E_C$ exactly if and only if $G(\rho)=E_C(\rho)$. Regularised formation at fixed one-site marginals is the broadcast regularisation of $E_F$ in the terminology of Piani et al., note 24. [Definition and their different result for mutual information](../refs/piani-2009-broadcast-0901.1280/paper.pdf)

:::

::: proof
::: {.step #hiding}
Fix a block length $l$ and any state $\xi$ as above. At $n=jl$, repeat it $j$ times. Sampling $k$ distinct sites from this product selects two sites in the same block with probability at most $\binom{k}{2}(l-1)/(n-1)$ by counting partners. Conditional on no collision each selected marginal is $\rho$, independently in the quantum tensor-product sense. Thus the expectation of $\mathrm{Sym}_n(K)$ differs from $\operatorname{Tr}K\rho^{\otimes k}$ by at most twice the collision probability times $\|K\|$. For $H_n$ add $2\epsilon$ to compare its expectations on the two states. Its expectation on $\xi^{\otimes j}$ is at most $E_F(\xi)/l$ by using independent optimal ensembles. On $\rho^{\otimes n}$ its expectations converge, since for each $\epsilon$ the tail is within $\epsilon$ of a constant. Take the multiples limit, then $\epsilon\downarrow0$, then the infimum over $l,\xi$. This proves the upper bound $G$ on certificates.
:::
::: {.step #plane}
The infimum defining $G$ is a limit by block concatenation and subadditivity. The function on all density matrices on $V$ is convex: choose near-minimising blocks for two means, repeat them to a common multiple, then take the desired probabilistic mixture of these two states. Formation is convex. Also $0\le G\le E_C$ by testing product means. Since $\rho$ is interior relative to its support, a finite convex function has a supporting affine functional there; write it as $\operatorname{Tr}W\tau$ by absorbing the constant. For every $l$-site pure ray, randomise its site order. All marginals now equal the average $\bar\tau$ of its rung marginals. Each permutation acts by local unitaries across the legs, so this mixed state costs at most $s(\psi)$ in formation. Therefore $l^{-1}s(\psi)\ge G(\bar\tau)\ge\operatorname{Tr}W\bar\tau$.
:::
::: {.step .qed}
The intensive sum of the $W_j$ is feasible at every length and its expectation on every product target $\rho^{\otimes n}$ is $G(\rho)$. This proves attainment. In Statement 1 the one-site matrix $\log_2 Z$ from Statement 2 already witnesses the same positive lower bound on $G(\tau_m)$. If $b(\rho)=0$, the stronger contact criterion of [mc-meanfield]{.node}, Statement 6, supplies such a witness with value $E_F$. The converse from $E_C=G$ to $b=0$ has not been shown.
:::
:::

::: {.statement title="4. Where the half-bit planar deficit goes"}

Fix $k\ge2$, $0<t<1$ and independent Haar ranges $V_m\subset\mathbb C^k\otimes\mathbb C^m$ of dimension $D_m=\lfloor tkm\rfloor>0$. Locally flag the uniform state $\alpha_m$ on $V_m$ and its complex conjugate in equal proportions, giving $\omega_m$. Define $L_j(p)=h_2(p)+(1-p)\log_2(j-1)$. Put $u=1/k$, $a=1$ for $t+u\ge1$ and $a=(\sqrt{t(1-u)}+\sqrt{u(1-t)})^2$ otherwise. Write $g(k,t)=2L_k(a)-L_{k^2}(t+(1-t)/k^2)$. Almost surely
$$
\liminf_m\big[(E_F-E_C)(\omega_m)+(E_C-G)(\omega_m)\big]\ge g(k,t)/2 .
$$
Both terms are nonnegative. At $t=1/2$, the right side tends to half a bit as $k\to\infty$ **after** the environment limit. Hence at least one of the two discrepancies is at least $g(k,t)/4-o(1)$ in each sufficiently large draw when $g>0$. The side on which this occurs may vary. For each fixed finite draw with a strict Bell violation, $E_C(\omega_m)<E_F(\omega_m)$. For $g(k,t)>0$, the following weaker quantitative bound **on ordinary cost itself** holds almost surely:
$$
 \liminf_m D_m^2\log_2 D_m\,[E_F(\omega_m)-E_C(\omega_m)]\ \ge\ g(k,t)^2/16 .
$$
An order-one bound for that first discrepancy alone remains open.

:::

::: proof
::: {.step #mixed-bell}
Prepare a single pure Bell ray $\Psi=D_m^{-1/2}\sum_i v_i\otimes\bar v_i$ from orthonormal basis vectors of the range, with deterministic flags $0,1$. Swap the two rungs with probability one half. Each marginal is $\omega_m$ and the two-rung formation of this correlated state is at most $s(\Psi)$. Thus $G(\omega_m)\le s(\Psi)/2$. The orthogonal flag identity gives $E_F(\omega_m)=E_F(\alpha_m)$, which is at least the minimum on $V_m$. Theorems 5.2 and 6.2 of Belinschi–Collins–Nechita give the two limiting entropies $L_k(a)$ and $L_{k^2}(t+(1-t)/k^2)$, respectively. Their Eq. (58) gives the large-$k$ half-fraction limit, converting nats to bits. Subtract and insert $E_C$ between the terms by Statement 3. [Orthogonal flags, Statement 4](mc-meanfield.md) · [Belinschi–Collins–Nechita, Eqs. (6), (53), (57)–(58)](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf)
:::
::: {.step #independent-flags}
For the ordinary product target the strict sign follows from the unlike-pair supporting-plane criterion, [mc-fluct]{.node}, Statement 1, applied to the two Bell marginals, and then the orthogonal flag identity. To see the quantitative obstruction, pull back the product of those marginals to $I/D_m^2$. If an ensemble contains the specified Bell input with probability $p$, its positive residual requires $p\le1/D_m^2$. Distinct cheap inputs might provide further weight; neither the limit of one input nor the flag identity supplies them. In particular swapping whole blocks preserves their cost but changes a product mean into a correlated mean in the construction above.
:::
::: {.step #pair-conversion}
Here is a finite quantitative conversion for the **unchanged** support. Suppress the subscript $m$, write $D=D_m\ge2$, and write $\Phi$ for tracing out the environment of the isometry into $V$. Put $s_* = s(\Psi)$, $g_D=2S_{\min}(\Phi)-s_*>0$, $F=E_F(\alpha)$. Pull an optimal ensemble for $\alpha$ back to unit input vectors $v_i$ of weights $p_i$ and mean $I/D$. For $0<\eta<1$, put $\sigma_i=\Phi(P_{v_i})$, $T_i=(1-\eta)\sigma_i+\eta I/k$, $Q_i=\Phi^*(-\log_2 T_i)$, and $L=\log_2(k/\eta)$. The adjoint moves an output expectation back to the input. Cross entropy against $T_i$ bounds output entropy from above by relative-entropy positivity. Moreover $0\le Q_i\le LI$ and $F\le C=\sum_i p_i\langle v_i,Q_iv_i\rangle\le F-\log_2(1-\eta)$ since $T_i$ and $\sigma_i$ commute. Only this trial price is smoothed. The channel and the prescribed mean stay fixed.

Let $P_*$ be the unit input Bell projector, $K=I-hP_*$, $0\le h\le1$, and $w_{ij}=v_i\otimes\bar v_j$. Filter these unnormalised rays by $K$, using their squared norms as part of their weights. The missing mean is exactly $(2h-h^2)P_*/D^2$; supply that weight on the Bell ray. For each filtered ray use the product reference $T_i\otimes\bar T_j$ to upper-bound its weighted entropy by $\langle K w_{ij}|Q_i\otimes I+I\otimes\bar Q_j|K w_{ij}\rangle$. In the averaged expansion the constant is $2C$, the linear term is $-4hC/D^2$, and the quadratic term is at most $2Lh^2/D^2$. For the linear identity, average the second vector in $P_*(Q_i\otimes I)$ first: $\operatorname{Tr}_2[P_*(I\otimes I/D)]=I/D^2$. Exchange sites for the other summand. This avoids a differentiated supporting field at singular outputs. Add the Bell entropy contribution. Since $2C-s_*\ge g_D$, the actual unlike-pair roof deficit satisfies
$$
 \Delta=2F-E_F(\alpha\otimes\bar\alpha)\ \ge\ 2\log_2(1-\eta)+\frac{2hg_D-2Lh^2}{D^2} .
$$
Take $h=g_D/(2L)\le1$. For the fair flag the known exact identity $E_C(\omega)=E_C(\alpha\otimes\bar\alpha)/2$ gives $b(\omega)\ge\Delta/2$. Equivalently, sorting a long fair-flag word lets one match all but a mean $O(\sqrt n)$ sites into unlike pairs. Thus
$$
 b(\omega)\ge\frac{g_D^2}{4D^2\log_2(k/\eta)}+\log_2(1-\eta).
$$
Choose $\eta=D^{-4}$ and use $g_D\to g(k,t)>0$ from the planar theorem to get the claimed scaled bound. The insertion is adapted from [mc-meanfield, Statement 5](mc-meanfield.md); the conjugate orientations, the singular-output estimate and the dimension-dependent application are the changes. The factor one half for a true roof deficit in the regularised flag is known. [Brandão–Horodecki–Plenio–Virmani, Eq. (13)](../refs/brandao-2007-flags-quant-ph-0702136/paper.pdf)
:::
::: {.step .qed}
For the same flagged state one can also get the direct tensor-uniform lower bound
$$
 \liminf_m E_C(\omega_m)\ge -\log_2 v_{k,t},\quad v_{k,t}=\begin{cases}(1-2t)/k+2\sqrt{(1-k^{-2})t(1-t)},&t<(k-1)/(2k),\\1,&\text{otherwise}.\end{cases}
$$
Indeed measure the local flags of each product mean. Every flag word has a channel that is a product of the original isometry channels or their conjugates. Fukuda–Nechita, Proposition 4.4, proof of (4.21), bounds the purity of every pure input's output by the norm of the partially transposed, **unnormalised** channel Choi matrix. This matrix records the channel's action on the matrix units. For a product of channels it is a tensor product up to rearranging factors, so the bound is the $n$th power of the one-use norm, also for mixed orientations by conjugation. Entropy is at least minus the logarithm of purity. Averaging the ray bound and the flag words gives a bound for every $n$ before taking the planar limit. The cited Theorem 5.5 gives $v_{k,t}$. This yields a positive lower bound when $v_{k,t}<1$. An upper ratio uniformly below one is open. [Fukuda–Nechita, Proposition 4.4 and Eqs. (5.24)–(5.25)](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf)
:::
:::

**On the house disc.** The one-site supporting price of [mc-ladder]{.node}, Statements 3a and 9, is feasible on every pure block, hence Statement 3 gives $G=E_C=E_F=F(|x|)$. Even artificially flagging two copies of the same real house state leaves the same cost: the flag is independent and can be locally added or discarded. Both discrepancies in Statement 4 vanish. The random-channel limits require different supports.

## Boson number and the entropy of the target

::: {.statement title="5. Exact entropy capacity of the bosonic constraint"}

Let $N=N(n)\ge1$, $\log_2 N/n\to\gamma\in[0,\infty)$ and $S=S(\rho)$, $r=\operatorname{rank}\rho$. Among states $G_N$ on the symmetric subspace of $(V^{\otimes n})^{\otimes N}$ with one-particle marginal $\rho^{\otimes n}$,
$$
 \lim_n\max_{G_N}\frac{S(G_N)}{nN}=(S-\gamma)_+ .
$$
The same maximum in the limit is reached within mixtures of pure condensates $|v\rangle^{\otimes N}$. On any maximally correlated support $\operatorname{span}\{|ii\rangle\}$, let $q,\bar q$ denote the minimum per particle of one-way or two-way distillation over all such states and over condensate mixtures respectively. Then, for either sequence $x_n=q/n$ or $\bar q/n$ at the specified $n,N(n)$,
$$
 \max\{d,E_C-(S-\gamma)_+\}\ \le\ \liminf_n x_n\ \le\ \limsup_n x_n\ \le\ \min\{E_C,d+\gamma\},\qquad d=S(\rho_B)-S(\rho).
$$
The random-phase source of [sh-rates-2]{.node} itself has limiting distillation rate $d+\min(\gamma,S)$ on these supports. The phase source and the formation ensemble thus give precisely the proposed upper bound after selecting the cheaper of the two, for $N\to\infty$. In particular $\gamma\ge S(\rho)$ suffices for both infima to reach $E_C$. For condensate mixtures alone this sufficient exponent works for arbitrary bipartite targets and either distillation rate.

:::

::: proof
::: {.step #occupation}
Fix $\delta>0$. In the tensor eigenbasis of $\rho^{\otimes n}$ let the typical subspace contain eigenwords of probability at least $2^{-n(S+\delta)}$. Its dimension $M\le2^{n(S+\delta)}$ and the discarded weight $\epsilon_n\to0$. Explicitly $\epsilon_n\le\operatorname{Var}(-\log_2 p_I)/(n\delta^2)$ for $I$ drawn from the positive one-copy eigenvalues. Measure the number $j$ of particles occupying atypical modes; its expectation is $N\epsilon_n$ by the prescribed marginal. Deleting coherences between sectors increases entropy. In sector $j$ the dimensions multiply: symmetric occupation vectors distribute $N-j$ particles over the typical modes and $j$ over the others. The former dimension is at most $\binom{N+M-1}{N}\le[e(1+M/N)]^N$; the latter is at most $r^{nj}$ even if one forgets symmetry. Empty sectors can be omitted. The outcome label costs at most $\log_2(N+1)$. This gives the finite upper bound
$$
 \frac{S(G_N)}{nN}\le \frac{\log_2(N+1)}{nN}+\frac{\log_2[e(1+2^{n(S+\delta)}/N)]}{n}+\epsilon_n\log_2 r .
$$
Take the limit superior and then $\delta\downarrow0$.
:::
::: {.step #phase}
For eigenvalues $w_i$ and eigenvectors $e_i$ of the word state, draw independent uniform phases and use $v=\sum_i\sqrt{w_i}e^{i\theta_i}e_i$. Phase averaging the condensates gives the required marginal and one orthogonal pure term for each occupation vector of $N$ independent draws from $w$. The entropy of this count is at least the entropy of the ordered draws minus $\log_2 N!$. This is precisely [sh-rates-2]{.node}, Statement 6, proof step 7. Divide by $nN$, use $\log_2 N!\le N\log_2 N$ and positivity. This matches the upper bound.
:::
::: {.step #gas-word}
On the correlated support the same phase source leaves at most one bit of word entropy per particle below the maximum. In the word basis $|xx\rangle$ its pure conditional probabilities have the form $q_x=|\sum_i c_{xi} e^{i\theta_i}|^2$, with $p_x=\mathbb E q_x=\sum_i|c_{xi}|^2$. Expanding four phase factors gives $\mathbb E q_x^2=2p_x^2-\sum_i |c_{xi}|^4\le2p_x^2$. Ignore $p_x=0$. Concavity of the logarithm, first under $q$ and then under the phases, yields
$$
 H(p)-\mathbb E H(q)=\mathbb E D(q\|p)\le\log_2\mathbb E\sum_x q_x^2/p_x\le1 .
$$
Given the phases, Bob's $N$ word readings are independent with law $q$. Concavity of entropy bounds their joint entropy below by $N\mathbb E H(q)$, and subadditivity bounds it above by $NH(p)=nNS(\rho_B)$. Thus $S((G_N)_B)/(nN)\to S(\rho_B)$ **for every** $N(n)$. Subtract the now-known $S(G_N)/(nN)$ by the exact correlated-support distillation formula. For comparison, a finite optimal block ensemble can use at most $r^{2n}+1$ rays by the finite-dimensional convex hull theorem. Its condensate mixture has total entropy at most the label entropy; Bob's entropy is between $NE_F(\rho^{\otimes n})$ and that value plus the same label entropy, by the entropy of mixing. The label costs at most $\log_2(r^{2n}+1)/(nN)=o(1)$ per use per particle when $N\to\infty$. This proves both branch values advanced heuristically in [the parallel exploration, §2.4](../explore/large-n/predictions.md).
:::
::: {.step #distill}
For any condensate mixture, concavity gives $S((G_N)_B)\ge N\int s(v)\ge N E_F(\rho^{\otimes n})$. For every bosonic state on a maximally correlated support the same inequality holds: the strong superadditivity on these supports gives $E_F(G_N)\ge N E_F(\rho^{\otimes n})$, and $S((G_N)_B)\ge E_F(G_N)$. This follows also directly on pure atoms by applying the chain rule to their common classical word and convexity of the one-site roof, as in [mc-ladder]{.node}, Statement 9, or the entanglement-breaking partial-trace proof in [mc-meanfield]{.node}, Statement 7. Hashing gives $D_\to(G_N)\ge S((G_N)_B)-S(G_N)$. Combine with step [occupation](#occupation) and the upper bound by formation for the infima. For the other two sides of the interval use exactly [sh-rates-2]{.node}, Statement 6(vi), including its restriction to correlated supports, and $E_F(\rho^{\otimes n})/n\to E_C$. [Devetak–Winter, Theorem 10](../refs/devetak-2003-distillation-quant-ph-0306078/paper.pdf) · [sh-rates-2](sh-rates.tex)
:::
::: {.step .qed}
The maximal block entropy is now known throughout the crossover. Equality in the proposed straight line for the *minimum distillation rate* would also need control of Bob's word entropy for each candidate minimiser. Maximising $S(G_N)$ alone does not minimise their difference.
:::
:::

**On the house disc.** At $(x,z)$, $S=h_2((1+\sqrt{x^2+z^2})/2)$ and $d=h_2((1+z)/2)-S$. The interval for the exponent where the infimum first reaches formation is $[F(|x|)-d,S]$, improving the previous sufficient exponent one for nonmaximally mixed states. At $(x,z)=(1/2,0)$ it is numerically $[0.165857,0.811278]$. At pure points $S=0$ and $d=E_C$; at diagonal points $E_C=d=0$ so every exponent works. Neither endpoint regime tests the conjectured interior line. [Run values](../runs/mc-largen/checks.json)

## Dilution of a finite defect

::: {.statement title="6. Positive saving requires positive density of one-rung impurity"}

Let $r=\dim V\ge2$. For a pure block ray with one-rung marginals $\tau_j$ put $q_j=1-\|\tau_j\|_\infty$, and for a preparation of $\rho^{\otimes n}$ put $\bar q=\int n^{-1}\sum_jq_j$. If the saving per site over $E_F(\rho)$ is $b'$, then
$$
 b'\ \le\ h_2(\bar q)+\bar q\log_2(r-1),\qquad 0\le\bar q\le1-1/r .
$$
The bound holds uniformly in $n$. An exclusion radius for *any* strict violation of the product supporting plane, measured by mean one-rung trace distance to contact rays, exists exactly when $b(\rho)=0$.

:::

::: proof
::: {.step #entropy-density}
The free part of [mc-ladder]{.node}, Statements 2–3, costs at least $nE_F$. Its possible saving by subtracting Alice's total correlation is thus at most the mean of that correlation. For each pure block, the relative entropy to the product of its rung marginals equals $\sum_j S(\tau_j)$. Tracing out Bob turns it into Alice's total correlation, which cannot increase by relative-entropy monotonicity. Holding the largest eigenvalue $1-q_j$ fixed, the remaining mass has greatest entropy when equally divided. Concavity of $h_2$ then gives the displayed bound. The function on the right is increasing up to $1-1/r$ and vanishes at zero. Thus a fixed saving has a strictly positive lower bound on $\bar q$, also on the average distance to pure states (half trace norm is minimised by a top eigenray, giving $q_j$). The relative entropy used here has a mixed product reference. A distinct rank-one product ray as reference gives infinite relative entropy.
:::
::: {.step .qed}
For the exact radius assertion take any optimal one-rung supporting matrix $W$ on $V$. If $b>0$, [mc-fluct]{.node}, Statement 1, gives a finite ray $v$ with $s(v)-\langle\sum W_j\rangle_v<0$. Append $n-l$ copies of any contact to this $l$-rung vector. Both price and field are additive on that tensor product, so its strict violation survives. Its mean one-rung distance to contact rays is at most $l/n$. At the preparation level one may instead append independent optimal preparations to a saving block. Conversely if $b=0$, the same fixed-state criterion gives feasibility on **all** rays at all lengths. For $r=1$ the only ray is the product of its factors. On the house disc $b=0$ and the exclusion holds globally. This establishes the distinction for a specified density distance; no assertion here transfers it to ordinary global angle.
:::
:::

## What was built and checked

The deterministic integrals, conjugate-channel comparison and finite random draws are in [the computation](../src/mc-largen/checks.py), [the tests](../test/mc-largen/test_checks.py) and [the numerical data](../runs/mc-largen/checks.json). Complex Gaussian QR generates one Haar isometry per $(m,\mathrm{seed})$. The finite readings include the negative spectral mass, edge and moments of $P^\Gamma$, the finite lower witnesses, and the eigenbasis ensemble's upper bound. These are bounds, not computations of $E_C$. The experiment samples $m=1,2,3,4,8,16,32,64,128,256$ with seeds 9103, 9157 and 9199. $m=1$ is separable. The negative-part and negative-projector lower witnesses are positive in all three $m=2$ runs, the first possible environment dimension. The per-seed readings at $m=256$ are tabulated in the data. These sample ranges are not confidence intervals. Quadrature uses absolute and relative tolerances $10^{-13}$. An independently parameterised angular integral checks the first six trace moments including $35/64,79/128$, and the negative second moment. Independent angular quadratures check both the ramp lower bound and the upper endpoint. A random complex matrix pencil independently recovers product rays spanning a sample kernel, and a direct two-rung calculation tests the additive logarithmic witness. Rational arithmetic checks the margin used for the nearby-rank comparison. The phase fourth moment and the conjugate Bell filter are also checked directly, with complex inputs and nonscalar fields. Direct unit tests use the exact Bell partial-transpose spectrum, the one-dimensional environment, the signs of the limiting Bell comparison at output dimensions 182 and 183 and parameter refusals. The Bell threshold concerns a planar limiting formula; no finite-$m$ onset is inferred for that high-dimensional test.

## Is this the natural form?

A subspace specifies the allowed pure vectors. A density matrix specifies how a preparation must fill that subspace. At half rank on a qubit the former question is solved exactly by a product basis, while the latter costs a positive number of ebits even after regularisation. A positive function of the partially transposed projection supplies a one-copy measurement field whose logarithm adds on every power. That is the feature a lower bound for $E_C$ needs.

## Unresolved / failed

The actual cost of the random flat state, convergence of its cost, and its binding gap are open. The three unrestricted planar predictions in §3, item 5 of the parallel exploration fail at the qubit half fraction. Their restrictions to the large-$k$ Bell-violating regime are undecided. The almost-one-bit channel calculation establishes the disjunction in Statement 4, not a quarter-bit formation-to-cost gap. The Page formula for the infima is open on the mixed entangled house states; the bounds here agree at the ends. For the witness question the necessary and sufficient condition is equality with the broadcast regularisation. Whether it is equivalent to zero binding, and whether a specified one-rung curvature hypothesis forces zero binding, remain open. No result here uses the 2026 two-qubit or antisymmetric preprints.

## Proposed dictionary entries

$G(\rho)$, broadcast regularisation of entanglement of formation: the infimum per rung when all one-rung marginals, instead of their full product, are prescribed. $u_P,b_P$ are local to the finite projection bound.

## References fetched

- [Fukuda–Nechita, *Additivity rates and PPT property for random quantum channels*, arXiv:1411.6881](../refs/fukuda-2014-additivity-rates-1411.6881/paper.pdf). Propositions 2.6, 2.9, 4.4 and 6.5, Theorem 5.5.
- [Piani–Christandl–Mora–Horodecki, *Broadcast copies reveal the quantumness of correlations*, arXiv:0901.1280](../refs/piani-2009-broadcast-0901.1280/paper.pdf). Page 2 and note 24; Theorem 4 concerns mutual information.
- [Wang–Jing–Zhu, *Computable and Faithful Lower Bound on Entanglement Cost*, arXiv:2311.10649](../refs/wang-2023-faithful-2311.10649/paper.pdf). Theorem 1 and Proposition S9.
- [Brandão–Horodecki–Plenio–Virmani, *Remarks on the equivalence of full additivity and monotonicity for the entanglement cost*, arXiv:quant-ph/0702136](../refs/brandao-2007-flags-quant-ph-0702136/paper.pdf). Equation (13).
