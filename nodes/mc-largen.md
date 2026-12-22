---
id: "mc-largen"
title: "A random space spanned by product vectors can cost entanglement to fill uniformly"
status: "accepted"
status_note: "Accepted 2026-12-11 after two review rounds (Opus): r1 FIX NEEDED, r2 ACCEPT WITH LISTED WORDING; W1–W6 applied by the advisor. The headline is a small lower bound on cost and says nothing about binding; no order-one gap between formation and cost is proved."
source: "nodes/mc-largen.md"
depends: "[in-ecost]{.node}, [mc-meanfield]{.node}, [mc-ladder]{.node}, [mc-fluct]{.node}, [sh-rates-2]{.node}, Fukuda–Nechita, Propositions 2.6, 2.9 and 6.5"
---

Choose a uniformly random $m$-dimensional space in a qubit times an $m$-level system. Almost surely it has a basis of product vectors, so a separable mixture of these generally nonorthogonal rays has exactly this support. **The uniform state on the same space costs a positive number of ebits per copy, even as $m$ tends to infinity.** Its almost-sure lower and upper limiting bounds are approximately **0.019953 and 0.557305** ebits. The lower bound holds after arbitrarily many copies have been optimised. The lower number is a small bound from two spectral moments. A ten times smaller uniform bound already follows from Wang–Jing–Zhu's theorem and the same law (Statement 2a). It says nothing about binding, the saving from preparing copies together. It comes from the limiting spectrum of a partially transposed random projection. The upper bound comes from an explicit ensemble. They leave the value of the cost and its difference from one-copy formation open. [Numerical values of the exact constants](../runs/mc-largen/checks.json)

![The limiting eigenvalue density of the partially transposed projection. The shaded negative tail is the signal for a positive cost. The dashed ramp gives larger weight to its negative eigenvalues.](../runs/mc-largen/spectrum.svg){#fig-transpose-law}

A second family shows where binding is absent. The fixed-label Temperley–Lieb supports of the free orthogonal quantum group are, up to $O(1/N)$, a fixed maximally entangled pair of rank $N^r$ times a nearly maximally mixed remainder. Statement 10 shows that distillable entanglement, cost and formation all equal $r\log_2N$ up to $O(N^{-2}\log N)$. The cost lower bound with the weaker error $O(N^{-1}\log N)$ already follows from Youn's capacity estimate.

## Candidates

**A. The random subspace and its conjugate.** For a fixed output dimension $k$ and fraction $t$ of the ambient space, the planar limit takes the environment dimension $m$ to infinity. Belinschi–Collins–Nechita compute the one-use minimum and the entropy of one two-use input. This input joins a basis of the support to its complex conjugate in equal amplitudes. Both marginal states are the uniform states on their supports. But the specified two-use target for formation is the *product* of those marginals. A single such input can occur in an ensemble of that product with weight at most the inverse squared support dimension. The $\Delta$ in [mc-meanfield]{.node}, Statement 4, must be the deficit of a **roof**. Applying it with the channel deficit is an invalid inference. Statement 4 below accounts for the order-one constant without assigning it all to binding. Pomeransky's criterion says that if a correlated joint state costs less than the sum of the formation costs of its marginals, their product has a strict formation deficit. Thus a strict Bell-input violation at a given finite $m$ implies strict binding of the flagged state at that $m$. A smoothed trial ensemble below gives a lower bound of order $1/(D_m^2\log D_m)$ for the actual binding, where $D_m$ is the support dimension. A lower bound independent of $m$ is open. Here a roof deficit means the sum of the two one-copy ensemble costs minus the ensemble cost at their product state. The earlier finite conversion in [mc-meanfield]{.node}, Statement 5, assumes a positive output floor and its specified deterministic example uses an unrefereed preprint. The present bound is unconditional and keeps the original random state. The house support has additive formation. [Belinschi–Collins–Nechita, Theorems 5.2, 6.2–6.3](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf) · [Pomeransky, Eqs. (33)–(34)](../refs/pomeransky-2003-strong-superadditivity-quant-ph-0305056/paper.pdf)

**B. Exponential boson number.** A boson carries a word of $n$ uses, and the imposed mean of one boson is $\rho^{\otimes n}$. The proposed straight line with saturation concerns the *infimum* of a distillation rate over sources. Its initial value and large-exponent endpoint on the house disc are known. The two endpoints give no matching lower bound in between. An occupation count gives an improvement: the entropy of the target, in place of its log rank, suffices as the exponent for recovering its cost on the disc. Statement 5 gives the exact maximum entropy density of the admissible bosonic states and the exact limiting rate of the random-phase source across the full crossover. The straight line requires optimising a difference of entropies for the *same* state. It remains open at mixed entangled points. [sh-rates-2, Statements 6–7](sh-rates.tex)

**C. Which lower bounds can mean field certify?** A symmetric intensive observable in the sense of Raggio–Werner can be uniformly approximated by a reading on a fixed number of sites, averaged over the choice of sites. Repeating finite blocks and randomly permuting them hides their internal correlations from every such reading. This gives an *exact* limit on all these certificates: minimise formation after requiring only the one-site marginals, and then regularise. A single one-site matrix already attains that limit. The older broadcast regularisation names precisely this weakening of the mean constraint. Statement 3 identifies its dual here and gives the exact criterion for attaining $E_C$ with this class of witnesses. It does not decide equality with $E_C$ in general. On the house disc the one-site tangent attains all three quantities. [Raggio–Werner, Definition II.1](../refs/raggio-1989-general-mean-field/paper.pdf) · [Piani et al., p. 2 and note 24](../refs/piani-2009-broadcast-0901.1280/paper.pdf)

**D. Stability per site.** There are two different questions even for a fixed state. A radius excluding *any* strict improvement in a mean one-site distance is equivalent to additivity, since one can hide any offending finite block among arbitrarily many contacts. A specified positive saving per site, on the other hand, forces a positive density of impurity among the one-site marginals of the preparation. Statement 6 gives a uniform modulus without curvature hypotheses. Whether the indicated one-site curvature or invertibility hypotheses suffice for additivity is open here. A contact is a pure ray on which the supporting linear lower bound equals the entropy. The finite-angle estimate in the cited node depends on the number of copies. It establishes neither monotone shrinkage of the true radius nor a radius uniform in that number. The house tangent holds globally. [mc-fluct, Statements 1, 3 and 3a](mc-fluct.md)

**E. The flat-state prediction.** The flat-state part of prediction 5 in the parallel exploration proposes that the uniform state attains the planar one-copy minimum asymptotically. The qubit, at support fraction one half, is a decisive test. Here the minimum is exactly zero in every finite dimension, so every tensor-power minimum is zero as well. A state-dependent lower bound can nevertheless detect a positive cost. We pursue this and the witness question because both remove an otherwise uncontrolled change of constraint. In the unrestricted wording all three parts of prediction 5 fail on the qubit example. The uniform state costs a positive amount, and a product ray beats the Bell ray and its powers. All three restrictions to the intended regime where the Bell input costs strictly less than two one-use minima remain undecided. [Parallel predictions, §3](../explore/large-n/predictions.md)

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
Take $c$ to be the larger of the two $c_f$ for the negative spectral projector $f(x)=\mathbf{1}_{x<0}$ and the continuous ramp $f(x)=\min(1,\max(0,(1-5x)/2))$. The latter gives the quoted numerical bound. In fact every fixed $f$ continuous except on a set of zero limiting probability gives a valid lower bound by the same argument. There is no uniformity requirement on the block length in a random-matrix limit. The finite-state lower witness in Statement 2 works for **every** block length before taking $m\to\infty$.

:::

::: proof

::: {.step #product-basis}
A matrix pencil gives a basis of product vectors. A Haar support has the law of the kernel of an $m$ by $2m$ matrix $(G_0\ G_1)$ of independent complex standard Gaussians, by unitary invariance. Almost surely $G_1$ is invertible and $-G_1^{-1}G_0$ has $m$ distinct eigenvalues. The determinant and the discriminant after clearing denominators are nonzero polynomials, as seen by taking $G_1=I$ and $G_0$ diagonal with distinct entries. For an eigenvector $v_i$ of eigenvalue $z_i$, $(|0\rangle+z_i|1\rangle)\otimes v_i$ is in the kernel. These $m$ vectors are independent by their first components. Any positive mixture of their normalised projectors has the specified full support and cost zero. Tensoring product rays proves that every support-power minimum is zero, also for the conjugate pair and its powers. At $k=2,t=1/2$ the paired Bell output instead has limiting spectrum $(5/8,1/8,1/8,1/8)$ by Belinschi–Collins–Nechita, Theorem 6.2. Products of such Bell rays retain that positive entropy per pair. Countably many probability-one assertions hold simultaneously.
:::

::: {.step #law}
Identify the limiting eigenvalue law, including its negative edge. Use normalised trace $\mathrm{tr}=\operatorname{Tr}/(2m)$. The deterministic matrix units $e_{ij}=|i\rangle\langle j|\otimes I_m$ have the same polynomial traces and norms for every $m$. In particular $Q_m=e_{00}$. Fukuda–Nechita, Proposition 2.6 (Collins–Male), gives almost-sure convergence of normalised traces **and norms** of every fixed polynomial in these matrices and $U_m,U_m^\dagger$. This is strong asymptotic freeness. Here its role is that the eigenvalue distribution and both edges of the indicated self-adjoint polynomial have deterministic limits. Indeed $P_m^\Gamma=\sum_{ij}e_{ij}P_m e_{ij}$ is such a polynomial, with a faithful limiting trace. Uniform polynomial approximation on a bounded interval gives the same conclusion for continuous functions of this polynomial, including the negative part. [Fukuda–Nechita, Definition 2.5 and Proposition 2.6](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)

A limiting trace $T$ is **faithful** if $T(M^\dagger M)=0$ forces $M=0$. Thus every open interval meeting the spectrum of a self-adjoint limit has positive spectral mass. Freeness of subalgebras means $T(A_1\cdots A_h)=0$ whenever each factor is centred ($T(A_i)=0$) and adjacent factors come from different subalgebras. For example, a fixed half projection and its Haar rotation are free in the limit. The compression of one to the range of the other then has the arcsine density used below.

Let $u_0,u_1,u_2,u_3=I,\sigma_x,\sigma_y,\sigma_z$ act on Alice. Transpose fixes $I,\sigma_x,\sigma_z$ and negates $\sigma_y$. Checking on these four basis elements gives
$$
 P^\Gamma=(P+u_1Pu_1-u_2Pu_2+u_3Pu_3)/2 .
$$
Why do the four rotated copies become free? Proposition 2.6 gives a limiting half projection $p$ free from Alice's matrix algebra (expand its Haar conjugation in centred words). A centred polynomial of a projection is a multiple of $p-I/2$. In an alternating word of its four conjugates the intervening factors $u_i^\dagger u_j$ have trace zero for $i\ne j$. Cycle the exterior factors together and split that last matrix into its scalar and centred parts. Both resulting traces vanish by freeness with Alice's algebra. Thus replacing the subtracted free projection by its complement gives $X=(Y-1)/2$ for the sum $Y$ of four free half projections. This also derives the qubit case of Proposition 6.5, Eq. (6.24). Proposition 2.9, Eq. (2.29) with $T=4$, gives $Y$ density $2\sqrt{(y-a)(d-y)}/[\pi y(4-y)]$ on $[a,d]$, with no atoms. **Equation (6.34) alone computes expected moments.** The preceding almost-sure polynomial convergence is what licenses both the almost-sure law and use of its edge; boundedness identifies the moments with their expectation limits. The almost-sure trace convergence gives weak convergence of the spectral law. There is no atom at zero, so the normalised rank of the negative spectral projector also converges. Consequently $m^{-1}\operatorname{Tr}[(P_m^\Gamma)_-^2]\to u=2\mathbb E X_-^2$, while $\|(P_m^\Gamma)_-\|\to(1-a)/2$. The factor two in $p,v,u$ comes from the rank $m$ against ambient dimension $2m$. [Fukuda–Nechita, Eqs. (2.29), (6.24), (6.34)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
:::

::: {.step #lower}
Apply the half-rank bound in Statement 2 to $P_m$. The normalised traces of the bounded functions defining $p,v,w$ converge since their discontinuity sets have limiting mass zero. The negative spectral projector gives $v>0$ since $a<1$. Moreover $w\ge v^2>0$: at finite rank $w$ bounds the second moment of a field whose mean is $-v$. Positivity follows from $\ln(1+x)<x$ for $x>0$.
:::

::: {.step #upper}
To prepare $\tau_m$, mix an orthonormal eigenbasis $w_i$ of $P_m Q_m P_m$ on $\operatorname{ran}P_m$ with equal weights. Measuring Alice in the computational basis on $w_i$ returns zero with probability $\lambda_i=\langle w_i,Q_m w_i\rangle$. Erasing off-diagonal entries can only increase entropy, so the ensemble costs at most $m^{-1}\sum_i h_2(\lambda_i)$. Proposition 2.6 again gives the limit. The projections $Q_m$ and its independent Haar conjugate $P_m$ become free projections of trace one half; equivalently the deterministic projection and its conjugate by a free Haar unitary are free (alternating centred words have zero trace by expanding the conjugations). The free product-of-projections law, Proposition 2.9, Eq. (2.27), has mass one half at zero on ambient space and density $1/[2\pi\sqrt{x(1-x)}]$. Restriction to $\operatorname{ran}P_m$ removes the extraneous half and doubles the density. The elementary integral of $h_2$ against $dx/[\pi\sqrt{x(1-x)}]$ is $2-1/\ln2$. For example, put $x=\sin^2\theta$ and differentiate $\int_0^{\pi/2}\sin^p\theta\,d\theta=\sqrt\pi\,\Gamma((p+1)/2)/(2\Gamma((p+2)/2))$ at $p=2$. [Fukuda–Nechita, Proposition 2.9](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
:::

::: {.step .qed}
The probability-one event is the intersection of those above. Subadditivity gives $E_C(\tau_m)\le E_F(\tau_m)$ separately for every $m$. Nothing in the squeeze identifies a limit of $E_C$.
:::
:::

::: {.statement title="2. A finite-state lower witness that survives regularisation"}

For any finite bipartite state, $E_C(\rho)\ge\sup_{Z>0,\ \|Z^\Gamma\|_\infty\le1}\operatorname{Tr}\rho\log_2 Z$. The same lower bound holds for the regularised Rains relative entropy and for entanglement cost when operations preserving positive partial transpose (PPT) are allowed.

For any orthogonal projection $P$ of rank $r\ge1$ on $\mathbb C^2\otimes B$, set $A=(P^\Gamma)_-$, $u_P=\operatorname{Tr}(A^2)/r$ and $b_P=3\|A\|/2$. Then
$$
E_C(P/r)\ \ge\ u_P\frac{b_P-\ln(1+b_P)}{b_P^2\ln2},
$$
with the continuous coefficient $1/(2\ln2)$ at $b_P=0$.

If $r=\dim B$, there is also a half-rank estimate. Take any $0\le D\le I$, $p=\operatorname{Tr}D/r$, $v=-\operatorname{Tr}(P^\Gamma D)/r$ and $w=\operatorname{Tr}(D^2)/r-(p+v)^2$. The lower bound is the expression for $c_f$ in Statement 1 evaluated at these finite $p,v,w$, or zero if $v\le0$. In particular use $D=f(P^\Gamma)$.

:::

::: proof

::: {.step #tensor-witness}
Take $Z>0$, $\|Z^\Gamma\|_\infty\le1$. On $n$ copies $\Gamma$ transposes all of Alice's factors, so $(Z^{\otimes n})^\Gamma=(Z^\Gamma)^{\otimes n}$. For every positive $\sigma$ with $\|\sigma^\Gamma\|_1\le1$, trace duality gives $\operatorname{Tr}\sigma Z^{\otimes n}\le\|\sigma^\Gamma\|_1\|Z^\Gamma\|_\infty^n\le1$. Such substates form the Rains set, which includes all PPT states. Measuring $\rho^{\otimes n}$ and any such $\sigma$ in the field's eigenbasis and applying the log-sum inequality below bounds their relative entropy below by $n\operatorname{Tr}\rho\log_2 Z$. Taking the infimum over the set and regularising gives the Rains claim. Restricting to PPT states yields the PPT relative entropy, whose regularisation lower-bounds PPT-assisted cost (Wang–Duan, Proposition 1 and its preceding operational bound). This is the measured-relative-entropy variational argument of Berta–Fawzi–Tomamichel, Lemma 1. For a pure block ray $v$, take $\sigma$ to be its mixture of Schmidt basis products with the Schmidt probabilities. The relative entropy $D(P_v\|\sigma)=\operatorname{Tr}P_v(\log_2 P_v-\log_2\sigma)$ on the occupied space equals its entanglement entropy. Measure in the eigenbasis of $Z^{\otimes n}$. Relative entropy decreases under measurement. For the two resulting laws $p,q$ and positive eigenvalues $z_i$, the classical log sum inequality gives $D(p\|q)\ge\sum p_i\log_2 z_i-\log_2\sum q_i z_i$. This follows by comparing $p$ with the normalised law proportional to $q_i z_i$. Thus $s(v)\ge\langle v|\log_2 Z^{\otimes n}|v\rangle$. Averaging at mean $\rho^{\otimes n}$ yields $E_C(\rho)\ge\operatorname{Tr}\rho\log_2 Z$. [Ruskai, monotonicity Eq. (7)](../refs/ruskai-2002-entropy-quant-ph-0205064/paper.pdf)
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

**Closest results and scope of the headline.** Positivity at each $m$ was known (Yang et al.; Wang–Jing–Zhu). Once the limiting law of the partially transposed projection is known, a uniform positive bound follows in a few lines from Wang–Jing–Zhu's theorem (Statement 2a, about $0.0021$ ebit). The two-moment witness of Statement 2 gives a constant about ten times larger. To our knowledge neither uniform bound has appeared before. Its support admits a separable state with exactly the same range, so every nonnegative lower bound determined by the support alone is exactly zero. The inequality in Statement 2 is a short instance of a standard relative-entropy method. The large-$N$ theorem evaluates the constant. Yang–Horodecki–Horodecki–Synak-Radtke prove positive cost for every entangled finite state without evaluating a uniform constant here. The closest dimension-free precedent is Christandl–Schuch–Winter's $\log_2(4/3)$ for the antisymmetric state, whose support contains no product rays. Lami–Mele–Regula compute zero-error PPT cost; their exact-preparation limit is a different operational task. [Yang et al., Theorem 2](../refs/yang-2005-irreversibility-bound-quant-ph-0506138/paper.pdf) · [Christandl–Schuch–Winter, Theorem 2](../refs/christandl-2009-antisymmetric-0910.4151/paper.pdf) · [Lami–Mele–Regula, Theorem 3](../refs/lami-2024-ppt-entanglement-cost-2405.09613/paper.pdf)

Fukuda–Nechita's regularised support minima vanish here: a product ray survives every power. Their limiting partially transposed Choi norm is one, and their partially transposed support-projection norm is $(1+\sqrt3)/2>1$. Montanaro's Theorem 3 requires the smallest dimension or rank to grow at least as $2(\log_2\max(d_A,d_B))^{3/2}$; the qubit violates its hypotheses at large $m$. Wang–Duan's support bound and Lami–Regula's tempered negativity both certify zero, with a distinction about the raw SDP in Statement 2a. For the latter, $\|X\|_\infty=\operatorname{Tr}\tau X$ forces $X$ to equal its largest eigenvalue throughout the range. Testing $X^\Gamma$ on the partially conjugated product ray gives $\operatorname{Tr}\tau X\le1$ and $X=I$ attains one. The same argument works on every power and for their tempered robustness since the support contains a free state. [Fukuda–Nechita, Proposition 4.4 and Theorem 5.5](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf) · [Montanaro, Theorem 3](../refs/montanaro-2011-weak-multiplicativity-1112.5271/paper.pdf) · [Lami–Regula, Eqs. (11)–(13), (S14), (S47), Theorem S7](../refs/lami-2021-no-second-law-2111.02438/paper.pdf)

Wang–Jing–Zhu (WJZ) instead optimise the fidelity to a set of substates. Their finite-dimensional bound is larger than the two-moment bound on every reviewed draw with $m\ge3$. Their paper gives no dimension-uniform evaluation for this family. Combining their theorem with the same spectral law gives a smaller positive uniform constant analytically, as shown below. The optimal large-$m$ WJZ value remains unknown. The methods bound different one-copy divergences to PPT-related sets. [Wang–Jing–Zhu, Theorem 1 and Eqs. (S3), (S9), (S14)](../refs/wang-2023-faithful-2311.10649/paper.pdf) · [Berta–Fawzi–Tomamichel, Lemma 1, Eq. (4)](../refs/berta-2017-variational-1512.02615/paper.pdf)

| Environment $m$ | Draws | WJZ, ebits | Two moments, same draws |
|---|---:|---:|---:|
| 2 | 3 | 0.00091–0.00744 | 0.00099–0.00497 |
| 3 through 6 | 12 | 0.01681–0.06652 | 0.00854–0.03155 |
| 8, 10, 12 | 6 | 0.03293–0.05633 | 0.01608–0.02087 |

Numerical ranges are displayed to about five decimal places (the raw extrema and seeds are in the data). CLARABEL with the review's default tolerances solved the finite SDPs. At $m=256,512$ the direct ramp value $\operatorname{Tr}\tau\log_2 Z$ was about $0.028$ at the moment formula's $\lambda$ and $0.048$ at the review's best scalar $\lambda$ in $[0,2/3)$, versus $0.020$ after the two-moment relaxation. For each fixed $\lambda<2/3$ the direct value has a deterministic almost-sure limit: approximate the continuous ramp, the partial transpose (a fixed linear combination of Pauli conjugations) and the logarithm on its gapped spectral interval by matrix polynomials and use Proposition 2.6. The same applies to the moment choice since its $\lambda$ converges strictly inside the interval. These draw values do not evaluate that limit. [Comparison and direct-witness runs](../runs/mc-largen/round2.json)

::: {.statement title="2a. What two earlier PPT bounds certify on this family"}

With $k=\dim A$ fixed and $\nu=\operatorname{Tr}(\rho^\Gamma)_-$, the WJZ lower bound satisfies
$$
 E_{N,2}^{1/2}(\rho)\ \ge\ -\log_2(1-\nu^2/k^2).
$$
Consequently its almost-sure limit inferior under [H1]{.usehyp} is at least $-\log_2(1-(\mathbb E X_-)^2)$, numerically $0.00207357$ ebit. Wang–Duan's nonnegative cost certificate $\max(0,E_\eta)$ vanishes identically on the product-spanned supports. The raw $E_\eta$ can be strictly negative even in the present ensemble, with positive probability at $m=5$.

:::

::: proof
::: {.step #wjz-distance}
WJZ's set $\mathrm{PPT}_2$ lies inside $\{\sigma\ge0:\|\sigma^\Gamma\|_1\le1\}$ by their Proposition S4. Thus $2\nu\le\|(\rho-\sigma)^\Gamma\|_1\le k\|\rho-\sigma\|_1$. For the second inequality decompose a Hermitian matrix into signed eigenprojectors. The transposed trace norm of a pure projector with Schmidt probabilities $p_i$ is $(\sum_i\sqrt{p_i})^2\le k$. Now $\|\rho-\sigma\|_1\le2\sqrt{1-F(\rho,\sigma)}$ for the squared fidelity: append an orthogonal vacuum with the missing trace of $\sigma$, take purifications with overlap $\sqrt F$ and use the exact trace distance of pure states and contraction under partial trace. The appended blocks can only enlarge the trace norm difference. Optimising $-\log_2 F$ proves the assertion. The law step in Statement 1 gives $\nu\to2\mathbb E X_-$.

For completeness $\tau_m$ is NPT almost surely for each $m\ge2$ (at $m=1$ it is separable). Write $P=VV^\dagger$ with $V$ an isometry, $C=\operatorname{Tr}_A P$. Generically $C>0$. The qubit identity $\sigma_y M^T\sigma_y=(\operatorname{Tr}M)I-M$ makes PPT equivalent to $I\otimes C\ge P$, hence to $V^\dagger(I\otimes C^{-1})V\le I$. Its trace is $m$, so equality is necessary. It is a proper algebraic condition after clearing denominators. Indeed on the span of $00,(01+10)/\sqrt2$ and $0j$ for $2\le j<m$, the first diagonal entry is $2/3$. Equivalently write the test as $P(I\otimes C^{-1})P=P$ and parametrize Haar ranges by full-rank Gaussian columns to apply the polynomial zero-set argument. The same example has nonsingular $C$.
:::
::: {.step #wd-sign}
Wang–Duan's Proposition 1 bounds the raw value above by $-\log_2\max_{\sigma\ {\rm PPT}}\operatorname{Tr}P\sigma=0$. For strict negativity, their dual SDP (13) maximises $\operatorname{Tr}P(V-F)^\Gamma$ over $V,F,W,X\ge0$ with $V+F\le(W-X)^\Gamma$ and $\operatorname{Tr}(W+X)\le1$. The raw bound is minus the logarithm of that maximum. The linked rational certificate gives a rank-five projection $P=B(B^\dagger B)^{-1}B^\dagger$ and four feasible matrices after division by their common trace $\operatorname{Tr}(W+X)$. Exact leading principal minors certify positivity of all five required matrices and the exact dual objective exceeds $10002/10000$. The top and bottom halves of $B$ give a graph with simple spectrum, checked by a square-free characteristic polynomial modulo 101. Thus this very projection has a product basis. The strict dual objective with fixed witnesses persists on an open set of projections of positive Haar measure. This corrects the attribution of the outlying finite SDP reading to solver noise. It also distinguishes the raw Eq. (4) from the interpretation suggested after WJZ's Eq. (S9): the minimum of the conventional $-\log_2\operatorname{Tr}P\sigma$ over their positive substates is exactly zero here, since each has trace at most one and a product ray in the support attains one. The fidelity theorem used above has a different objective. On the house disc $\nu=|x|/2$, so the WJZ estimate gives $-\log_2(1-x^2/16)$. On its flat state both nonnegative bounds give zero. [Wang–Duan, Eqs. (4), (12)–(13), Proposition 1](../refs/wang-2016-ppt-irreversibility-1606.09421/paper.pdf) · [Exact certificate](../runs/mc-largen/wd-certificate.json) · [Independent integer and rational checks](../src/mc-largen/wd_certificate.py)
:::
:::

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
For $r_m<m$, condition on the $m$-space in the coupling. Its only product directions are the finitely many eigenvectors from step [product-basis](#product-basis); the putative direction with zero first component is ruled out by $G_1$ invertible. A random proper subspace misses each. Belinschi–Collins–Nechita, Theorem 5.2, gives the limiting support entropy $h_2(1/2+\sqrt{t(1-t)})$ for $t<1/2$. At $t=499/1000$ the two values are approximately $0.00783804$ bits (lower bound on cost) and $0.0000213743$ bits (minimum), respectively. [Numerical comparison](../runs/mc-largen/checks.json) For an elementary strict comparison, the density of $Y$ exceeds $1/7$ on $[1/3,2/5]$ and $[2/5,3/5]$. Bound each square-root factor below and the denominator above on each interval, using $a<27/100$, $d>37/10$, $\pi<22/7$. Thus $u>(2/7)[(1/15)(3/10)^2+(1/5)(1/5)^2]=1/250$. Since $b_0<11/20$ and $b_0-\ln(1+b_0)=\int_0^{b_0} v/(1+v)dv\ge b_0^2/[2(1+b_0)]$, one gets $c_0>9/5000$ using $\ln2<7/10$. The coupling loss is below $(1/500)(4/5)$ since $3^5<2^8$. The smaller Schmidt weight at $499/1000$ is $10^{-6}/(1/2+\sqrt{1/4-10^{-6}})<2\cdot10^{-6}$. Its binary entropy is below $2\cdot10^{-6}\log_2(e/(2\cdot10^{-6}))<42\cdot10^{-6}$. The resulting cost lower bound strictly exceeds this support minimum. [Belinschi–Collins–Nechita, Proposition 2.2(5), Eq. (6), Theorem 5.2](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)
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
Prepare a single pure Bell ray $\Psi=D_m^{-1/2}\sum_i v_i\otimes\bar v_i$ from orthonormal basis vectors of the range, with deterministic flags $0,1$. Swap the two rungs with probability one half. Each marginal is $\omega_m$ and the two-rung formation of this correlated state is at most $s(\Psi)$. Thus $G(\omega_m)\le s(\Psi)/2$. A fair flag is a locally readable classical bit with equal branch probabilities. The orthogonal flag identity says that formation averages the conditional formation costs, since each party can read the bit without changing the branch. It gives $E_F(\omega_m)=E_F(\alpha_m)$, which is at least the minimum on $V_m$. Theorems 5.2 and 6.2 of Belinschi–Collins–Nechita give the two limiting entropies $L_k(a)$ and $L_{k^2}(t+(1-t)/k^2)$, respectively. Their Eq. (58) gives the large-$k$ half-fraction limit, converting nats to bits. Subtract and insert $E_C$ between the terms by Statement 3. [Orthogonal flags, Statement 4](mc-meanfield.md) · [Belinschi–Collins–Nechita, Eqs. (6), (53), (57)–(58)](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)
:::
::: {.step #independent-flags}
For the ordinary product target the strict sign follows from the unlike-pair supporting-plane criterion (a block ray below the sum of the two tangent prices forces a saving at the product of the specified means), [mc-fluct]{.node}, Statement 1, applied to the two Bell marginals, and then the orthogonal flag identity. To see the quantitative obstruction, pull back the product of those marginals to $I/D_m^2$. If an ensemble contains the specified Bell input with probability $p$, its positive residual requires $p\le1/D_m^2$. Distinct cheap inputs might provide further weight; neither the limit of one input nor the flag identity supplies them. In particular swapping whole blocks preserves their cost but changes a product mean into a correlated mean in the construction above.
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
Indeed measure the local flags of each product mean. Every flag word has a channel that is a product of the original isometry channels or their conjugates. Fukuda–Nechita, Proposition 4.4, proof of (4.21), bounds the purity of every pure input's output by the norm of the partially transposed, **unnormalised** channel Choi matrix. This matrix records the channel's action on the matrix units. For a product of channels it is a tensor product up to rearranging factors, so the bound is the $n$th power of the one-use norm, also for mixed orientations by conjugation. Entropy is at least minus the logarithm of purity. Averaging the ray bound and the flag words gives a bound for every $n$ before taking the planar limit. The cited Theorem 5.5 gives $v_{k,t}$. This last lower bound is an immediate corollary of those results. It is positive only for $t<(k-1)/(2k)$, which requires $t<1/4$ at $k=2$ and excludes the headline state. An upper ratio uniformly below one is open. [Fukuda–Nechita, Proposition 4.4 and Eqs. (5.24)–(5.25)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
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
Given the phases, Bob's $N$ word readings are independent with law $q$. Concavity of entropy bounds their joint entropy below by $N\mathbb E H(q)$, and subadditivity bounds it above by $NH(p)=nNS(\rho_B)$. Thus $S((G_N)_B)/(nN)\to S(\rho_B)$ **for every** $N(n)$. Subtract the now-known $S(G_N)/(nN)$ by the exact correlated-support distillation formula, including its relative-entropy converse in [sh-rates-2]{.node}, Statement 7 (and Statement 6(vi)). For comparison, a finite optimal block ensemble can use at most $r^{2n}+1$ rays by the finite-dimensional convex hull theorem. Its condensate mixture has total entropy at most the label entropy; Bob's entropy is between $NE_F(\rho^{\otimes n})$ and that value plus the same label entropy, by the entropy of mixing. The label costs at most $\log_2(r^{2n}+1)/(nN)=o(1)$ per use per particle when $N\to\infty$. This proves both branch values advanced heuristically in [the parallel exploration, §2.4](../explore/large-n/predictions.md).
:::
::: {.step #distill}
For any condensate mixture, concavity gives $S((G_N)_B)\ge N\int s(v)\ge N E_F(\rho^{\otimes n})$. For every bosonic state on a maximally correlated support the same inequality holds: strong superadditivity means that joint formation is at least the sum of the marginal formations, and on these supports gives $E_F(G_N)\ge N E_F(\rho^{\otimes n})$, and $S((G_N)_B)\ge E_F(G_N)$. This follows also directly on pure atoms by applying the chain rule to their common classical word and convexity of the one-site roof, as in [mc-ladder]{.node}, Statement 9, or the entanglement-breaking partial-trace proof in [mc-meanfield]{.node}, Statement 7. Hashing, a distillation protocol with classical messages from Alice to Bob only, gives $D_\to(G_N)\ge S((G_N)_B)-S(G_N)$. Combine with step [occupation](#occupation) and the upper bound by formation for the infima. For the other two sides of the interval use exactly [sh-rates-2]{.node}, Statement 6(vi), including its restriction to correlated supports, and $E_F(\rho^{\otimes n})/n\to E_C$. [Devetak–Winter, Theorem 10](../refs/devetak-2003-distillation-quant-ph-0306078/paper.pdf) · [sh-rates-2](sh-rates.tex)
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
The bound holds uniformly in $n$. If $b(\rho)>0$, some finite length $l$ gives strict violations at mean one-rung trace distance at most $l/n$ from contact rays for every $n\ge l$. When $b=0$ there is no violation to exclude.

:::

::: proof
::: {.step #entropy-density}
The free part of [mc-ladder]{.node}, Statements 2–3, costs at least $nE_F$. Its possible saving by subtracting Alice's total correlation is thus at most the mean of that correlation. For each pure block, the relative entropy to the product of its rung marginals equals $\sum_j S(\tau_j)$. Tracing out Bob turns it into Alice's total correlation, which cannot increase by relative-entropy monotonicity. Holding the largest eigenvalue $1-q_j$ fixed, the remaining mass has greatest entropy when equally divided. Concavity of $h_2$ then gives the displayed bound. The function on the right is increasing up to $1-1/r$ and vanishes at zero. Thus a fixed saving has a strictly positive lower bound on $\bar q$, also on the average distance to pure states (half trace norm is minimised by a top eigenray, giving $q_j$). The relative entropy used here has a mixed product reference. A distinct rank-one product ray as reference gives infinite relative entropy.
:::
::: {.step .qed}
For the exact radius assertion take any optimal one-rung supporting matrix $W$ on $V$. If $b>0$, [mc-fluct]{.node}, Statement 1, gives a finite ray $v$ with $s(v)-\langle\sum W_j\rangle_v<0$. Append $n-l$ copies of any contact to this $l$-rung vector. Both price and field are additive on that tensor product, so its strict violation survives. Its mean one-rung distance to contact rays is at most $l/n$. At the preparation level one may instead append independent optimal preparations to a saving block. Conversely if $b=0$, the same fixed-state criterion gives feasibility on **all** rays at all lengths. For $r=1$ every block ray is the tensor power of the one-rung ray, which may itself be entangled. On the house disc $b=0$ and the exclusion holds globally. This establishes the distinction for a specified density distance; no assertion here transfers it to ordinary global angle.
:::
:::

## What would give an order-one gap between formation and cost

Write $b=E_F-E_C$. A useful two-copy experiment needs a lower bound for the one-copy roof, a saving relative to twice that bound, and an ensemble carrying the saving **at the product mean**. The quantity to control is the *average* saving: expensive rays needed to complete the mean count against the gain. At block length $h$, an ensemble of mean $\rho^{\otimes h}$ with average entropy at most $h(E_F(\rho)-c)$ proves $b(\rho)\ge c$ simply by repeating the ensemble.

::: {.statement title="7. The weight available to a Bell input, and when symmetry supplies all the weight"}

In a uniform product target on $V\otimes V'$ of dimension $D D'$, the total weight of ensemble rays lying in a fixed $j$-dimensional subspace is at most $j/(D D')$. If a compact group of local unitaries preserves $V$ and acts irreducibly there (its only invariant subspaces are zero and $V$), write $m(V)$ for the minimum pure entanglement entropy on $V$. Then for $\alpha_V=P_V/D$,
$$
 E_F(\alpha_V)=m(V),\qquad E_C(\alpha_V)=\inf_{h\ge1}m(V^{\otimes h})/h .
$$
For two such supports the formation deficit is exactly $m(V)+m(V')-m(V\otimes V')$. A two-use entropy saving $\delta$ therefore gives $b\ge\delta/2$ for the identical support, or for the fair locally flagged mixture of unlike supports. The latter conclusion concerns the flagged state. With two independent classical input labels and a flat conditional product mean in every branch, the total weight of one designated ray per branch is again at most $1/(DD')$. For an ordinary group with an irreducible representation of multiplicity $M$, any invariant support consisting of one copy occupies at most the fraction $1/M$ of the ambient tensor product.

:::

::: proof
::: {.step #weight-and-twirl}
Take the expectation of the subspace projector in the target. For a block-diagonal target with readable labels, apply this within each pair of labels and average the conditional bounds. The multiplicity bound follows since the ambient representation already contains $M$ copies of this dimension. For $V'=\bar V$, identify $V\otimes\bar V$ with matrices on $V$. The only vectors fixed by every logical basis change $U\otimes\bar U$ are scalar matrices, since commuting with every unitary forces a scalar. The normalised identity is the Bell vector. This is a statement about basis invariance. It puts no upper bound on the number of cheap *noninvariant* rays.

For a physical local group, the orbit of a minimising ray consists entirely of minimisers. Its uniform average commutes with the group and is scalar by irreducibility, so equals $\alpha_V$. The reverse inequality holds term by term in any ensemble. On a product, averaging over each group's action in turn erases that factor and tensors its uniform state with the remaining marginal. Independent group elements therefore average **any** input to the product of uniforms, including a correlated minimiser. Iterate for $h$ copies and use the cost formula. For unlike supports the flag-sorting identity in Statement 4 applies equally to any two states, giving $E_C(\omega)=E_C(\alpha_V\otimes\alpha_{V'})/2$. This is the orbit proof of Matsumoto–Shimono–Winter and the symmetry lemma already proved in the laboratory. [Matsumoto–Shimono–Winter, §7, Eqs. (15)–(18)](../refs/matsumoto-2002-additivity-holevo-eof-quant-ph-0206148/paper.pdf) · [mc-renyi, Statement 3](mc-renyi.md)
:::
::: {.step .qed}
On the house support a simultaneous swap interchanges $00,11$ and local phases distinguish them. Its flat state and every power have minimum zero. The antisymmetric laboratory illustrates the size a twirl can retain: for the Rényi entropy $H_p=\log_2(\sum_i\lambda_i^p)/(1-p)$, the per-site two-copy saving at $p=\infty$ is exactly $(1-\log_2(d/(d-1)))/2\to1/2$ bit. At fixed finite $p>2$ the trial vector gives at least $(p-2)/(2(p-1))-o(1)$ as $d\to\infty$ (its largest Schmidt probability tends to $1/2$); at finite $d$ the trial saves above its threshold $p_T(d)$. These are Rényi roofs. The same vector gives no von Neumann saving there. [mc-renyi, Statements 5–7](mc-renyi.md)
:::
:::

**Assessment of the conversions.** For the Haar conjugate pair, a lone Bell ray can carry only $1/D^2$. Shor's classical extension measures a label and rotates the *output*. His ensemble puts the same cheap logical joint input in every pair of labels. It flattens the average **output** for the capacity calculation. Tracing out the labels still leaves the correlated logical input. Pomeransky's Eqs. (33)–(34) imply a *strict sign* for the product deficit by contraposition; they contain no numerical loss factor. Thus neither paper proves that all conversions lose exactly $1/D^2$. The weight bound applies if one retains the same designated ray at the specified flat input mean. [Shor, §9, classical extension and signal ensemble](../refs/shor-2003-equivalence-additivity-quant-ph-0305035/paper.pdf) · [Pomeransky, Eqs. (33)–(34)](../refs/pomeransky-2003-strong-superadditivity-quant-ph-0305056/paper.pdf)

For a design on the **input**, write a uniform classical flag $i$ into the state and apply $U_i$ on that branch. A design here means that averaging the unitary conjugations sends every matrix to its scalar trace times the identity (normalised trace). In the product of two independently flagged **flat input states**, each pair of labels still has conditional mean $I/D^2$. A designated rotated Bell ray in that branch still has conditional weight at most $1/D^2$, hence the same bound after averaging flags. A preparation coherent across labels can also be measured first; this weight argument then applies to its conditional rays. With the labels erased, independently twirling just one side of a Bell ray already gives the right mean. All rotated inputs must then be costed in the *same* channel. Only a physical entropy-preserving covariance or another estimate on those costs would justify using their full weight.

::: {.statement title="8. The stabiliser test for random Weyl channels"}

Take a prime $q>2$, labels $s=(u,v)\in\mathbb F_q^2$, and the $q$-dimensional unitaries $W_s|j\rangle=e^{2\pi i vj/q}|j+u\rangle$. Mix $n\ge2$ distinct $W_s$, $s\in S$, with equal weights. The corresponding support satisfies Statement 7. The conjugate Bell output has eigenvalues $\#\{(s,t):s-t=z\}/n^2$. The minimum over all stabiliser inputs is
$$
 \log_2 n-\frac1n\max_L\sum_{c\in\mathbb F_q^2/L} m_c\log_2 m_c,\qquad m_c=|S\cap c|,
$$
with $0\log 0=0$ and $L$ running over the $q+1$ lines through zero. For fixed $n$ and uniformly sampled distinct labels, with probability tending to one as $q\to\infty$, this minimum is $\log_2 n-2/n$. Twice this minimum minus the Bell entropy is then $(\log_2 n-4)/n$. Thus the Bell saving survives **every stabiliser input** precisely when $n>16$ in this event. For tensor-product Paulis on $h$ qudits of prime local dimension $p$, the same exact histogram formula for the best stabiliser uses maximal commuting subspaces $L$ in $\mathbb F_p^{2h}$ in place of lines. The prime-dimension asymptotic threshold above uses $h=1$. For qubits with fixed $n$ and $h\to\infty$, the generic Bell entropy is instead $(2-1/n)\log_2 n-1+1/n$.

:::

::: proof
::: {.step #weyl-lines}
The embedding $Jv=n^{-1/2}\sum_s W_s v\otimes|s\rangle$ intertwines $W_g$ with $W_g$ on the first leg and diagonal commutation phases on the second. Shifts and phases have scalar commutant. The vectors $(W_z\otimes I)|\Omega_q\rangle$ are orthonormal by trace orthogonality. Since $(W_s\otimes\bar W_t)|\Omega_q\rangle$ is one of them up to phase with $z=s-t$, the histogram gives the full spectrum, including the eigenvalue $1/n$ for label $z=0$. A stabiliser ray is a simultaneous eigenray for a commuting line. Outputs with labels in the same coset agree up to phase, and outputs in different cosets have distinct characters of that line, hence are orthogonal. Taking the smallest of their Shannon entropies proves the formula. In the tensor-product case the commutation phase is the symplectic pairing of the labels. For a maximal commuting subspace $L$ its orthogonal complement for this pairing is $L$, so distinct cosets again give distinct eigencharacters. For $p=2$, the two orderings of a distinct pair always give the same label. With fixed $n$ all different unordered pairs have different sums with probability tending to one as $h$ grows (a fixed disjoint-pair equality has probability $O(2^{-2h})$). Thus the nonzero histogram entries equal two, giving the stated Bell entropy. The best stabiliser still requires the maximum over $L$ in this convention.
:::
::: {.step .qed}
For two distinct unordered pairs of sampled labels, condition on all but one of the involved endpoints. Parallelism requires the last label to lie on a particular affine line, so has probability at most $q/(q^2-3)$. A union bound over the pairs of secants tends to zero for fixed $n$. On the complementary event every secant direction occurs once; its histogram has one double occupancy, the others single. Also all ordered nonzero differences are distinct, since $q$ is odd. The Bell entropy is $(2-1/n)\log_2 n$ and the claimed subtraction follows. These are counts for the Weyl channel. Hastings' Haar-unitary ensemble has different one-use statistics. [Hastings, Eqs. (6)–(13)](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf)
:::
:::

::: {.statement title="9. A fixed Weyl count has a positive-probability obstruction beyond stabilisers"}

For every fixed $n\ge2$ and $\eta>0$, the probability that the one-use minimum is below $\eta$ has positive limit inferior over primes $q\to\infty$. This holds jointly with the generic stabiliser and Bell spectra of Statement 8. In particular a nontrivial high-probability lower bound $\log_2 n-C/n>0$ in this fixed-$n$ limit is false. Good sets do not exist at small counts. For any labels and any pair $\{i,j\}$, two of the $n-2$ angles $2\pi\,\omega(s_i-s_j,s_k)/q$ ($k\notin\{i,j\}$; $\omega$ the symplectic pairing of the labels, which gives the commutation phase) lie within $2\pi/(n-2)$ of each other, so some disjoint pair of secant differences has commutation angle at most $2\pi/(n-2)$. A joint approximate eigenvector of these two Weyl operators (the top eigenvector of Harper's operator after a symplectic change of labels) merges two pairs of outputs. In the second review round this beat the Bell threshold for every label set at every tested count from 17 to 192 (numerical; `reviews/mc-largen-r2.md`). A different joint limit remains open.

:::

::: proof
::: {.step #commutator-box}
Sample independent uniform labels first; coincidences have vanishing probability. Their pairwise commutation phases become jointly uniform on the torus of $\binom n2$ angles. Indeed for any nonzero integer Fourier mode the expectation is the average of $\exp(2\pi i\,u^T A v/q)$, where $A$ is its skew integer coefficient matrix and $u,v$ are independent uniform $n$-vectors. Summing over $u$ gives $q^{-\operatorname{rank}_{\mathbb F_q} A}\to0$. Trigonometric polynomial approximation proves equidistribution. Thus the event that *all* commutation factors lie within $\epsilon$ of 1 has positive limiting probability for each fixed $\epsilon>0$.

For an integer $L$, form the sum $B$ of the ordered monomials $W_1^{a_1}\cdots W_n^{a_n}$, $0\le a_i<L$. With probability tending to one all label sums on the enlarged box $0\le a_i\le L$ are distinct: each nonzero difference vector gives a uniform label modulo $q$ for $q>L$, and the box is fixed. Distinct Weyl matrices are orthogonal in the normalised Hilbert–Schmidt norm $\|B\|_2^2=\operatorname{Tr}(B^\dagger B)/q$. Hence $\|B\|_2^2=L^n$. In $W_iB-B$ the two boundary faces each contribute $L^{n-1}$ to the squared norm. Interior coefficients differ by at most $nL\epsilon$, by commuting one letter past the preceding powers. Thus $\|(W_i-I)B\|_2^2/\|B\|_2^2\le2/L+(nL\epsilon)^2$.
:::
::: {.step .qed}
Averaging over the columns of $B$ with squared-norm weights gives a unit column direction $x$ with $n^{-1}\sum_i\|(W_i-I)x\|^2\le e=2/L+(nL\epsilon)^2$. The mixture of $W_ix$ has rank at most $n$ and top eigenvalue at least its expectation in $x$, at least $1-e$ since $1-|\langle x,W_i x\rangle|^2\le\|(W_i-I)x\|^2$. Its entropy is at most $h_2(e)+e\log_2(n-1)$ for small $e$. First choose $L$ large and then $\epsilon$ small to make this less than $\eta$. The positive-probability commutator event survives intersection with both probability-one-in-the-limit box and secant conditions. On these draws the stabiliser minimum misses cheap nonstabiliser rays. On the generic secant event even a perfect one-use lower bound could give at most $(\log_2 n)/n$ from this Bell count, since the one-use output has rank at most $n$. Thus a positive surplus at fixed $n$ would be constant in $q$, while this particular surplus vanishes with growing $n$. The house support has no growing Weyl parameter.
:::
:::

::: {.statement title="10. Fixed-label Temperley–Lieb flat supports have vanishing binding"}

Fix three nonnegative integers $\ell,m,k$ with $k=|\ell-m|,|\ell-m|+2,\ldots,\ell+m$ and write $r=(\ell+m-k)/2$. For the free orthogonal quantum group's Temperley–Lieb embedding $J:H_k\to H_\ell\otimes H_m$ at dimension parameter $N$, let $\tau=JJ^\dagger/d_k$, $d_k=\dim H_k$. With constants depending on the three fixed labels,
$$
 r\log_2 N-O(N^{-2}\log N)\ \le\ E_C(\tau)\ \le\ E_F(\tau)\
 \le\ r\log_2 N+O(N^{-2}\log N).
$$
In particular $b(\tau)=O(N^{-2}\log N)$. The lower bound even holds for every state supported on $JH_k$. On any number $h$ of copies, every supported ray has entropy at least $h[r\log_2 N-O(N^{-2}\log N)]$ with the same per-copy constant. Thus a pair of fixed-label channels cannot save an order-one amount of von Neumann output entropy either.

:::

::: proof
::: {.step #youn-embedding}
Here $H_j\subseteq(\mathbb C^N)^{\otimes j}$ is the range of the Jones–Wenzl projection $p_j$: $p_0=1$, $p_1=I$ and $p_{j+1}=p_j\otimes I-([j]/[j+1])(p_j\otimes I)e_j(p_j\otimes I)$, where $e_j$ is $|\Omega\rangle\langle\Omega|$ on letters $j,j+1$ with the unnormalised $\Omega=\sum_i|ii\rangle$, and $[1]=1$, $[2]=N$, $[j+1]=N[j]-[j-1]$. Then $d_j=[j+1]$, and $J$ is $\sqrt{[k+1]N^r/\theta}\,(p_\ell\otimes p_m)T$ restricted to $H_k$ (Youn, Eq. (2.8)), with $T$ and $\theta$ as below. The free orthogonal quantum group is the symmetry that makes these spaces irreducible; nothing below uses it. The term *Clebsch–Gordan support* means one irreducible summand in a tensor product representation. Youn's Theorem 3.1 approximates the actual embedding in operator norm by a simple isometry $T$: split the $k$ input letters into $\ell-r$ and $m-r$, keep them on the respective sides, and insert a maximally entangled vector of Schmidt rank $D=N^r$ between them. The reversal of Bob's inserted letters is local. The simple isometry extends to all $N^k$ input words. Set $\delta=\|J-T|_{H_k}\|=O(1/N)$. Also $a=N^k/d_k-1=O(N^{-2})$ by the dimension recurrence $d_0=1,d_1=N,d_{j+1}=Nd_j-d_{j-1}$, or directly from Youn's dimension formula. These two quantitative facts are the large-$N$ input. Both errors can also be evaluated at finite $N$. Put $[j]=d_{j-1}$ for $j\ge1$, $[j]!=\prod_{i=1}^j[i]$ and $[0]!=1$. With $\theta=[r]![\ell-r]![m-r]![k+r+1]!/([\ell]![m]![k]!)$, Eqs. (2.8)–(3.3) write $J$ as the normalised orthogonal projection of $T$ on the two local output spaces, with constant overlap $\sqrt{\theta/(d_k N^r)}$. Hence $\delta^2=2(1-\sqrt{\theta/(d_kN^r)})$ exactly. [Youn, §2 and Theorem 3.1, Eqs. (3.1)–(3.3)](../refs/youn-2021-asymptotic-temperley-lieb-2102.07394/paper.pdf)
:::
::: {.step #tl-distill}
Alice and Bob discard the exterior letters locally. The inserted pair is in its specified Bell state with probability at least $1-\delta^2$ for every input: project $Jv$ orthogonally away from that Bell subspace and use that $Tv$ is in it. Linearity gives the same inequality for mixed inputs. Twirl the extracted pair by a shared random $U\otimes\bar U$. Alternatively, dephase it in the Bell basis via conjugate Weyl unitaries, which is already sufficient. The resulting Bell-diagonal state has marginal $I/D$ and entropy at most $h_2(e)+e\log_2(D^2-1)$ for actual error $e\le\delta^2$. One-way hashing therefore distils at least $\log_2 D-h_2(e)-e\log_2(D^2-1)$ ebits per copy. Cost dominates this rate. For $h$ copies dephase independently on each extracted pair. Even with a correlated input this gives a mixture of product Bell-basis projectors, with Bob's joint marginal $I/D^h$. Its entropy is at most the sum of the $h$ individual error-label entropies; each rung still has error at most $\delta^2$ by its supported marginal. Hashing gives $h$ times the same lower bound, independent of $h$. For two different fixed triples, use their respective Bell ranks and error bounds in that sum. The one-copy upper bound proved next bounds the one-use minima from above. For $r=0$ use positivity in place of hashing a trivial pair. [Devetak–Winter, Theorem 10](../refs/devetak-2003-distillation-quant-ph-0306078/paper.pdf)
:::
::: {.step #tl-form}
For the upper bound use the ensemble $JP_k|x\rangle$ of unnormalised vectors for all computational words $x$ of length $k$, dividing their squared norms by $d_k$ for the probabilities. Here $P_k$ projects onto $H_k$. Its mean is exactly $\tau$. For each word take the subspace on Alice spanned by its specified $\ell-r$ exterior letters tensored with all $r$ inserted letters. Its dimension is $D$ and $T|x\rangle$ lies over it. The ensemble-averaged probability of leaving these subspaces is bounded by the squared Hilbert–Schmidt norm
$$
 e'\le \|JP_k-T\|_{\rm HS}^2/d_k\le\delta^2+a .
$$
Indeed, the two orthogonal input domains contribute at most $d_k\delta^2$ and exactly $N^k-d_k$. Pinching Alice into the subspace and its complement increases entropy. For each ray with leakage $z$ the entropy is thus at most $\log_2 D+h_2(z)+z\log_2(N^\ell)$. Average by concavity. Both entropy errors are $O(N^{-2}\log N)$ for fixed labels. This also covers $\ell=0$ and zero-probability ensemble members can be dropped.
:::
::: {.step .qed}
The estimate prepares the full uniform state and extracts ordinary ebits; it needs no local-unitary interpretation of a quantum-group average. On the fixed house disc the relevant equality is the exact $E_F=E_C$ of Statement 6. The simplest member of this family is $(\ell,m,k)=(1,1,0)$, a pure Bell pair of rank $N$ with both costs exactly $\log_2 N$.
:::
:::

**Closest cost comparison.** Sahu–Li–Sala evaluate formation, cost and distillation exactly for mixtures diagonal in a singlet basis with locally readable representation sectors and multiplicity labels. Their Eq. (8) takes a mixture of pure singlets. Here the mean fills the image of one specified coupling of two fixed irreducible representations to a possibly nontrivial output label $k$. The local extraction in Statement 10 applies even when that support lacks the singlet ensemble of their Proposition 1. [Sahu–Li–Sala, Eqs. (6)–(8), Proposition 1 and Appendix A2](../refs/sahu-2025-fragmented-mixed-states-2506.04637/paper.pdf)

**Assessment of classical and free quantum groups.** For classical compact groups, decomposing a tensor product means splitting it into invariant spaces on which the group acts irreducibly. Each such summand has the physical symmetry required by Statement 7. A highest-weight summand contains the product of highest-weight rays and hence costs zero when flat. Other summands can have positive one-use minima. For the coherent-spin channels Lieb–Solovej prove that coherent inputs minimise the output entropy; that one-use theorem supplies no strict two-use saving. The classical antisymmetric summands already give the Rényi laboratory. In growing rank outside the solved cases the missing estimate is a strict, dimension-independent *von Neumann* saving. [Lieb–Solovej, Theorem 2.4 and Corollary 2.5](../refs/lieb-2012-bloch-coherent-1208.3632/paper.pdf) · [Christandl–Schuch–Winter, Theorem 2](../refs/christandl-2009-antisymmetric-0910.4151/paper.pdf)

For the free orthogonal quantum groups the matrix coefficients need not commute. Their Haar average on an irreducible summand is the uniform projection, but the formula uses operator-valued matrix entries: it gives no ensemble of physical local unitaries preserving the cost of the starting ray. Even the classical subgroup $O(N)$ acts reducibly on $H_2$, the space of two tensors orthogonal to the invariant trace tensor: symmetric traceless and antisymmetric tensors are invariant separately. Brannan–Collins bound the largest Schmidt probability and hence the minimum entropy. Brannan–Collins–Lee–Youn prove the sharp one-use value $r\log_2 N+o(1)$ and give two-channel output spectra for particular entangled states. Their numerical tests in §6.3 find no saving; they do not prove exact additivity. Youn later proves asymptotic strong additivity for the **capacities** in Proposition 3.5. Statement 10 instead uses his embedding theorem to settle formation versus cost for the specified flat states. Its lower half with error $O(N^{-1}\log N)$ is one line from Youn's Remark 3.4, Eq. (3.20). Every ensemble of $\tau^{\otimes h}$ has mean output $(I/d_\ell)^{\otimes h}$, so its average entropy is at least $h(\log_2 d_\ell-C(\Phi))$, with $C(\Phi)=(\ell-r)\log_2N+O(N^{-1}\log N)$. The extraction argument improves the error and covers every supported state and every ray on $h$ copies. The upper ensemble is not in these papers. Fixed labels cannot give the desired gap. Growing labels require control of both approximation errors uniform in those labels. [Brannan–Collins, Proposition 4.1 and Corollary 4.2](../refs/brannan-2016-highly-entangled-quantum-groups-1612.09598/paper.pdf) · [Brannan–Collins–Lee–Youn, Proposition 2.9, Theorems 4.3 and 6.3, §6.3](../refs/brannan-2018-temperley-lieb-1810.08001/paper.pdf) · [Youn, Proposition 3.5](../refs/youn-2021-asymptotic-temperley-lieb-2102.07394/paper.pdf)

**Assessment of invariant random supports.** For a fixed ordinary compact group acting locally, write $A\otimes B=\bigoplus_\lambda U_\lambda\otimes M_\lambda$, collecting all copies of each irreducible representation $U_\lambda$ in a multiplicity space $M_\lambda$. Every irreducible invariant support is $U_\lambda\otimes L$ for a line $L\subset M_\lambda$: projections commuting with the action are precisely $\bigoplus_\lambda I\otimes Q_\lambda$ by Schur's lemma. One can choose a Haar line in $M_\lambda$. With multiplicity one there is no continuous randomness to exploit. Even at high multiplicity the resulting isometry is random only among intertwiners, so the one-use Haar-subspace entropy law has to be replaced. There is also a dimension constraint: a single copy of $U_\lambda$ occupies at most the fraction $1/\dim M_\lambda$ of the ambient tensor product. Growing multiplicity cannot retain the fixed support fraction of the Haar Bell example. Independent physical twirls solve the product-mean constraint exactly, but the one- and two-use estimates must both fit these dimensions.

::: {.statement title="11. Upper bounds on binding for Haar supports, including two endpoint limits"}

For fixed $k\ge2$ write $t_m=D_m/(km)$ for the fraction of a Haar support, $\alpha_m=P_m/D_m$, and let $\omega_m$ be its fair conjugate flag. At the qubit half fraction both have $\limsup b\le 2-1/\ln2-c$, numerically $0.5373521$ ebit. At a fixed fraction $0<t<1$, for either target, almost surely
$$
 \limsup_m b\le U(k,t)+\log_2 v_{k,t},\quad
 U(k,t)=\min\left\{\log_2 k,\frac{k}{t}\int x L_k(x)\,d\mu_{1/k,t}(x)\right\}.
$$
Here $L_k$ and $v_{k,t}$ are as in Statement 4. The law $\mu_{s,t}$ on the ambient space for $QPQ$ with free projections of traces $s,t$ has masses $1-\min(s,t)$ at zero and $(s+t-1)_+$ at one. Its density between $x_\pm=(\sqrt{(1-s)t}\pm\sqrt{s(1-t)})^2$ is $\sqrt{(x_+-x)(x-x_-)}/(2\pi x(1-x))$. For arbitrary positive ranks with $t_m\to0$, almost surely $E_C,E_F\to\log_2 k$ and $b\to0$. For $t_m\to1$ the two costs and $b$ tend to zero even for deterministic supports. These endpoint conclusions include the flagged states. The half-fraction number is the upper bound of Statement 1 minus $c$. The limit $t_m\to1$ is continuity of formation at fixed Alice dimension. The limit $t_m\to0$ is the Fukuda–Nechita bound of Statement 4 applied through nested supports.

:::

::: proof
::: {.step #projected-reading}
For each Alice basis vector $i$ let $Q_i=|i\rangle\langle i|\otimes I$ and diagonalise $Q_i P Q_i$ on its $m$-space with eigenvalues $x$. Project each resulting product eigenvector through $P$. The vectors resolve $P$ and have squared norm $x$. In the normalised vector Alice reads $i$ with probability $x$, since the component in $Q_i$ was $x$ times the original vector. Thus dephasing and maximising the entropy of the other $k-1$ outcomes gives ensemble cost at most $\sum_{i,x}xL_k(x)/D_m$. The free compression law gives the displayed integral (for $t_m\to t$ couple to rank $\lfloor tkm\rfloor$ with the same Haar columns: the compression changes by rank $o(m)$ and eigenvalue interlacing preserves the weak limit). Subtract the tensor-uniform lower bound from Statement 4, valid also without flags. For varying ranks use a larger fixed fraction $t+\epsilon$ and continuity of $v_{k,t}$ as $\epsilon\downarrow0$, as in the next step. At half rank the single-state witness of Statement 2 applies to the flag word by using $Z$ or $\bar Z$ in the indicated positions: their tensor product remains feasible, and its logarithm is the sum of the fields. Thus the same $c$ bounds the flagged cost. [Fukuda–Nechita, Proposition 2.9 Eq. (2.27), Proposition 4.4 and Theorem 5.5](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
:::
::: {.step #endpoint-supports}
When $t_m\to0$, complete each small Haar range to a nested Haar range of dimension $\lfloor tkm\rfloor$ at any fixed rational $t>0$, using the first columns of the same Haar unitary. Each pure tensor-word input on the smaller supports is allowed on the larger ones, also in conjugate orientations. The same partially transposed Choi norm for the larger channel bounds the cost below by $-\log_2 v_{k,t}$ in the limit, uniformly over copy counts. Intersect the countably many probability-one events, then send $t\downarrow0$, so $v_{k,t}\to1/k$. The upper bound is $\log_2 k$.

At the other endpoint the projected ensemble has weighted mean error $\sum_{i,x}x(1-x)/D_m\le1-t_m$, since the unweighted mean of the $km$ eigenvalues is $t_m$. Concavity gives $E_F\le h_2(1-t_m)+(1-t_m)\log_2(k-1)$ for $t_m\ge1/k$ by monotonicity on the relevant error interval. A fair flag averages its two equal one-copy roofs. The same formula gives the dense conclusion, including full rank.
:::
::: {.step .qed}
At the house flat state $b=0$ exactly. The bounds above concern sequences of growing supports; they do not improve that identity.
:::
:::

**Assessment at the Bell-violating Haar fractions.** A vanishing binding limit at a fixed interior fraction is consistent with every bound here. Weight $1/D^2$ controls one ray and provides no evidence against a large *family* of cheap rays. Nor does it control entangled inputs spread over many copies. Statement 11 gives upper bounds, and Statement 4 gives a positive finite-size lower bound for the flagged state. Neither tends to the proposed answer at a fixed Bell-violating fraction. To place the whole half bit in $E_C-G$ one needs vanishing binding for the **flagged** state (or a lower bound on $E_C(\alpha\otimes\bar\alpha)$ matching the one-copy sum); vanishing binding of $\alpha$ alone would leave the conjugate-pair question open. The endpoint limits settle two distinct regimes outside that fixed-fraction question. At the qubit half fraction an unevaluated improvement is available: subtract from $2-1/\ln2$ the supremum over fixed $0\le\lambda<2/3$ of the deterministic direct ramp limit in the comparison following Statement 2. Every member is a valid all-copy witness and the supremum is at least $c$. The $0.5373521$ above is the evaluated upper bound. Optimality is open.

**Next route.** Fixed-count Weyl sets are not a promising route. Two nearly commuting secant differences merge two pairs of outputs, and pigeonhole guarantees such a pair in every set (Statement 9). On the seeded 32-label example at prime 1000003, an explicit input has one-use entropy about 4.8515 bits, below both the stabiliser minimum 4.9375 and the Bell threshold 4.9219 (computed in the second review round). A useful covariant family must keep the irreducible physical symmetry of Statement 7 while keeping the products $W_i^\dagger W_j$ far from commuting. No such family is known here.

## What was built and checked

The deterministic integrals, conjugate-channel comparison and finite random draws are in [the computation](../src/mc-largen/checks.py), [the tests](../test/mc-largen/test_checks.py) and [the numerical data](../runs/mc-largen/checks.json). Complex Gaussian QR generates one Haar isometry per $(m,\mathrm{seed})$. The finite readings include the negative spectral mass, edge and moments of $P^\Gamma$, the finite lower witnesses, and the eigenbasis ensemble's upper bound. These are bounds, not computations of $E_C$. The experiment samples $m=1,2,3,4,8,16,32,64,128,256$ with seeds 9103, 9157 and 9199. $m=1$ is separable. The negative-part and negative-projector lower witnesses are positive in all three $m=2$ runs, the first possible environment dimension. The per-seed readings at $m=256$ are tabulated in the data. These sample ranges are not confidence intervals. Quadrature uses absolute and relative tolerances $10^{-13}$. An independently parameterised angular integral checks the first six trace moments including $35/64,79/128$, and the negative second moment. Independent angular quadratures check both the ramp lower bound and the upper endpoint. A random complex matrix pencil independently recovers product rays spanning a sample kernel, and a direct two-rung calculation tests the additive logarithmic witness. Rational arithmetic checks the margin used for the nearby-rank comparison. The phase fourth moment and the conjugate Bell filter are also checked directly, with complex inputs and nonscalar fields. Direct unit tests use the exact Bell partial-transpose spectrum, the one-dimensional environment, the signs of the limiting Bell comparison at output dimensions 182 and 183 and parameter refusals. The Bell threshold concerns a planar limiting formula; no finite-$m$ onset is inferred for that high-dimensional test.

[Round-two computations](../src/mc-largen/round2.py) reproduce the finite comparison table from the reviewer's SDP output, draw the spectral law and count the Weyl collisions. At prime 1000003 the three seeded examples with 16, 17 and 32 labels have the generic secant pattern, with stabiliser-versus-Bell surpluses of zero, 0.005145 and 0.03125 bit. The exact dual check and direct low-dimensional matrix checks are in [the round-two tests](../test/mc-largen/test_round2.py). [Numerical rows and seeds](../runs/mc-largen/round2.json)

## Is this the natural form?

A subspace specifies the allowed pure vectors. A density matrix specifies how a preparation must fill that subspace. At half rank on a qubit the former question is solved exactly by a product basis, while the latter costs a positive number of ebits even after regularisation. A positive function of the partially transposed projection supplies a one-copy measurement field whose logarithm adds on every power. That is the feature a lower bound for $E_C$ needs.

## Unresolved / failed

The actual cost of the random flat state, convergence of its cost, and its binding gap are open. The three unrestricted planar predictions in §3, item 5 of the parallel exploration fail at the qubit half fraction. Their restrictions to the large-$k$ Bell-violating regime are undecided. The almost-one-bit channel calculation establishes the disjunction in Statement 4, not a quarter-bit formation-to-cost gap. The Page formula for the infima is open on the mixed entangled house states; the bounds here agree at the ends. For the witness question the necessary and sufficient condition is equality with the broadcast regularisation. Whether it is equivalent to zero binding, and whether a specified one-rung curvature hypothesis forces zero binding, remain open. At fixed, interior Haar fractions neither an order-one lower bound nor vanishing binding has been proved. The endpoint limits, the fixed-count Weyl obstruction, and the vanishing binding of the fixed-label Temperley–Lieb family delimit three versions of this search. No result here uses the 2026 two-qubit or antisymmetric preprints.

## Proposed dictionary entries

$G(\rho)$, broadcast regularisation of entanglement of formation: the infimum per rung when all one-rung marginals, instead of their full product, are prescribed. $u_P,b_P$ are local to the finite projection bound.

## References fetched

- [Fukuda–Nechita, *Additivity rates and PPT property for random quantum channels*, arXiv:1411.6881](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf). Propositions 2.6, 2.9, 4.4 and 6.5, Theorem 5.5.
- [Piani–Christandl–Mora–Horodecki, *Broadcast copies reveal the quantumness of correlations*, arXiv:0901.1280](../refs/piani-2009-broadcast-0901.1280/paper.pdf). Page 2 and note 24; Theorem 4 concerns mutual information.
- [Wang–Jing–Zhu, *Computable and Faithful Lower Bound on Entanglement Cost*, arXiv:2311.10649](../refs/wang-2023-faithful-2311.10649/paper.pdf). Theorem 1 and Proposition S9.
- [Brandão–Horodecki–Plenio–Virmani, *Remarks on the equivalence of full additivity and monotonicity for the entanglement cost*, arXiv:quant-ph/0702136](../refs/brandao-2007-flags-quant-ph-0702136/paper.pdf). Equation (13).

- [Brannan–Collins–Lee–Youn, *Temperley–Lieb quantum channels*, arXiv:1810.08001](../refs/brannan-2018-temperley-lieb-1810.08001/paper.pdf). Proposition 2.9, Theorems 4.3 and 6.3, §6.3.
- [Youn, *Asymptotic analysis for free orthogonal Temperley–Lieb quantum channels*, arXiv:2102.07394](../refs/youn-2021-asymptotic-temperley-lieb-2102.07394/paper.pdf). Theorem 3.1 and Proposition 3.5. The new reference folders include PDF, searchable text and abstract. The Wang–Duan, Lami–Regula, Yang et al., Lami–Mele–Regula and Brannan–Collins papers were already present and are linked at the point of use.

- [Sahu–Li–Sala, *Entanglement cost hierarchies in quantum fragmented mixed states*, arXiv:2506.04637](../refs/sahu-2025-fragmented-mixed-states-2506.04637/paper.pdf). Eqs. (6)–(8), Proposition 1 and Appendix A2, a distinct singlet-sector cost calculation.
