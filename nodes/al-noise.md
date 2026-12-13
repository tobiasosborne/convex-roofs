---
id: "al-noise"
title: "A few dominant components and a noisy remainder"
status: "draft"
depends: "[al-lower]{.node}, [al-copies]{.node}, [al-simplex]{.node}"
source: "nodes/al-noise.md"
---

# A few dominant components and a noisy remainder

**Question.** How much does a low-rank description buy when the density matrix actually has full rank? We price on the *whole* bipartite space, even for arbitrarily small noise. The dimension in the new certificate is the rank of the **field**, which the algorithm chooses. The noise enters its expectation and the construction of the preparation. Entropies and interval endpoints throughout are in bits.

A pure ray is a unit vector up to phase. A preparation is a probability law on rays with mean projector equal to the input. Its mean entropy of one party gives an upper bound. A field is a Hermitian matrix bounded by that entropy on every ray, so its expectation gives a lower bound. On a real two-dimensional support, the direction in Statement 1 runs over a circle with opposite points identified. A midpoint cover of angular radius $h$ costs a factor $1/\cos^2 h$ in the resolvent test. Numerical endpoints below are validated in binary64 under the stated rounding model. Gold means width at most .05 bit or 2% of the upper end, silver means .2 bit or 10%.

## What a package can promise at local dimension 20

On the measured inputs, gold is available for rotated symmetric states, the small presolve blocks in the tested bound-entangled family, several random low-rank supports through rank eight, and one dominant pure signal with up to 20% white or independent local depolarizing noise. Two dominant components still reach gold at 1% on both noise models. On this random thermal Hamiltonian the tested ground weights .99 and .90 reach gold. Random signals at ranks twelve to sixteen have reached silver in the earlier copy hierarchy. For a generic full-rank draw, the package can now hand over a short-replay preparation worth 0.55161 bit, but the validated interval is still wide, **[0.03890, 0.55161]**. These are performance claims for specified fixtures; any new input receives the interval its own checks support. The single most valuable missing theorem is a computable upper bound on the worst violation of a fitted full-space entropy field that is small when it fits the nearly product atoms of a generic mixed state. That would improve the lower end where adding thousands of preparation atoms no longer closes the gap.

<!-- start numerical tables -->

## Validated intervals on the measured inputs

Each row uses one signal draw, shared across channels and strengths. White replacement uses the displayed fraction once. Local depolarization acts independently on each party, so at 20% the probability that neither party is replaced is 64%. G, S and W denote gold, silver and wide. The grades use unrounded endpoints.

| Signal rank | Channel | 1% | 5% | 20% |
|---|---|---|---|---|
| 1 | White replacement | [3.4857, 3.4921] G | [3.3258, 3.3423] G | [2.7447, 2.7800] G |
| 1 | Local depolarization | [3.4429, 3.4524] G | [3.1304, 3.1516] G | [2.0868, 2.1343] G |
| 2 | White replacement | [3.5066, 3.5561] G | [3.2717, 3.4034] S | [2.4606, 2.8306] W |
| 2 | Local depolarization | [3.4473, 3.5158] G | [3.0083, 3.2100] S | [1.7113, 2.1768] W |
| 3 | White replacement | [3.4308, 3.5313] S | [3.1626, 3.3798] S | [2.3412, 2.8114] W |
| 3 | Local depolarization | [3.3564, 3.4912] S | [2.8707, 3.1874] S | [1.5043, 2.1613] W |
| 4 | White replacement | [3.3659, 3.5048] S | [3.0989, 3.3547] S | [2.2745, 2.7913] W |
| 4 | Local depolarization | [3.2778, 3.4651] S | [2.8166, 3.1636] W | [1.5152, 2.1452] W |
| 8 | White replacement | [3.1541, 3.3963] S | [2.8447, 3.2515] W | [1.9439, 2.7082] W |
| 8 | Local depolarization | [3.0529, 3.3575] S | [2.5277, 3.0652] W | [1.1792, 2.0785] W |

Of the 30 noise tests, 8 reached gold, 11 silver and 11 stayed wide. At 1% both channels reached at least silver at every tested signal rank. At 20% both stayed wide for every mixed signal. [Winning fields and preparations](../runs/al-noise/portfolio.json)

![Validated formation intervals by signal rank and channel](../runs/al-noise/noise-ladder.png)

### Other remainders

These rows use the same pure signal. The product and Wishart remainders are full rank. The dephasing rate applies independently on each party in the fixed computational bases.

| Remainder or channel | 1% | 5% | 20% |
|---|---|---|---|
| Random product | [3.4857, 3.4942] G | [3.3259, 3.3530] G | [2.7449, 2.8236] S |
| Random Wishart | [3.4857, 3.4997] G | [3.3258, 3.3806] G | [2.7447, 2.9339] S |
| Local dephasing | [3.4470, 3.4592] G | [3.1485, 3.1854] G | [2.1474, 2.2589] S |

The 36 additional runs use signal ranks two, three, four and eight with these three remainders. For example, 1% Wishart replacement on the rank-two signal gives [3.3796, 3.5638]. [All mixed-signal remainders](../runs/al-noise/other-ladders.json)

### One thermal Hamiltonian

The four temperatures use the same two-site interaction. Inverse temperatures and ground weights are displayed approximately. The interval ends bound the state at the binary inverse temperature stored in the record.

| Ground weight | Inverse temperature | Validated formation (bits) |
|---|---|---|
| 0.99 | 73.12949 | [3.5351, 3.5839] G |
| 0.90 | 38.25979 | [3.5111, 3.5789] G |
| 0.50 | 14.53219 | [3.0955, 3.4719] W |
| 0.10 | 3.72843 | [0.3947, 2.9194] W |

The ground-weight .99 lower end comes from truncation, and the .90 and .50 lower ends come from a polynomial tangent that charges the thermal remainder. At ground weight .10 the partial-transpose/realignment entropy bound wins. Only the two coldest of these four inputs reach gold. [Thermal comparisons](../runs/al-noise/portfolio.json) · [Prepared upper ends](../runs/al-noise/thermal-preparations.json)

At the hot end, the separable ball proves zero throughout $0\le\beta\le0.0354311657$. The ball test has already failed at $0.0354311678$; entanglement there is undetermined. Interpolating from the ball gives [0, 0.00733] at $\beta=0.036$ and [0, 0.05860] at $\beta=0.04$. The positive lower end at ground weight .10 is far outside this sufficient separability region. [Ball crossing](../runs/al-noise/thermal-ball-bracket.json) · [Hot upper bounds](../runs/al-noise/thermal-hot.json)

<!-- end numerical tables -->

## Pricing on the field’s column space

::: {.statement title="1. A resolvent test for a field of any rank"}

Let $B:\mathbb C^k\to A\otimes B_0$ be any linear map, $c,a>0$, and $s_i(v)$ the decreasing singular values of the matrix of a bipartite vector $v$. Define $g(q)=1/(c-\log_2 q)$, with $g(0)=0$. Then $BB^*/a-cI$ is a lower field for entanglement of formation **if and only if**
$$a\ \ge\ \max_{\|u\|=1,\ q\in\Delta_d}\ \sum_i s_i(Bu)^2g(q_i).$$
The probabilities can be sorted in decreasing order. For rectangular systems use the first subsystem for $q$ and pad its list of singular values by zeros.

:::

::: proof

1. For any unit ray $y$, $S(y_A)=\inf_{\sigma>0,\ \mathrm{tr}\sigma=1}\langle y|(-\log_2\sigma)\otimes I|y\rangle$ by positivity of relative entropy and approximation of $y_A$ by positive states. For completeness, diagonalize $y_A$ with probabilities $p_i$. Concavity of the scalar logarithm bounds $\langle i|\log\sigma|i\rangle$ by $\log\langle i|\sigma|i\rangle$. The remaining classical relative entropy is nonnegative by $-\ln x\ge1-x$. Thus the required inequality holds exactly when $BB^*\preceq a (cI-\log_2\sigma)\otimes I$ for every such $\sigma$. 
2. Multiplying on both sides by the inverse square root gives the operator norm test on $B^*[(cI-\log_2\sigma)^{-1}\otimes I]B$. For a fixed maximizing direction $u$, its Rayleigh quotient is the trace pairing of two positive matrices on the first subsystem. In arbitrary eigenbases their squared overlaps form a doubly stochastic matrix. The rearrangement inequality gives the maximum by aligning the ordered eigenvalues, and this alignment is possible. 
3. Compactness and continuity of $g$ include boundary probabilities. Averaging the ray inequality proves the mixed-state bound. □
:::

**Two enclosures.** For any fixed $\sigma$ the form on $u$ is positive semidefinite. If a global maximizer lies in a cap of projective sine radius $\delta<1$ about $z$, then the joint maximum is at most $F(z)/(1-\delta^2)$, where $F$ denotes the inner maximum. Indeed a maximizing $u$ is a top eigenvector for its maximizing $\sigma$. In the spectral resolution the contribution at $z$ of that eigenvector alone is at least $(1-\delta^2)F(u)$. Take the maximum of the bounds of all caps in a cover. This quadratic mesh error requires no concavity in $u$. On rank two use bands of the Bloch sphere. For larger $k$ choose a largest coordinate, set it to one, and bisect the real and imaginary parts of the remaining coordinates. If the box has half-width vector $h$ and componentwise smallest absolute coordinates $b$, its squared sine radius is at most $\|h\|^2/(1+\|b\|^2)$, by projection of the unnormalised ray onto the orthogonal complement of its center.

Alternatively put $P\ge\max_{u,i}s_i(Bu)^2$. A computable choice is $\lambda_{\max}((BB^*)^{\Gamma})$, since the partial transpose of a pure product projector is another product projector. Split the largest $q_i$ into intervals $[l,h]$; all other $q_i\le\min(h,1-l)$. For $v\ge0$, majorise $\max_q\{Pxg(q)-vq\}$ on each allowed interval by $p(x)$ for ordinary coordinates and $p(x)+\Delta$ for the exceptional coordinate. Then
$$a_{[l,h]}=v+\Delta+\lambda_{\max}\left(\text{symmetric-copy lift of }\sum_i p(s_i(Bu)^2/P)\right)$$
is an upper bound on this branch. Sum the scalar inequalities using $\sum q_i=1$ and bound each coherent power by the largest eigenvalue. The degree-$j$ moment is a $j$-copy contraction of the reduced-state cycle as in [al-copies](al-copies.md), lifted with identities to the chosen common level. The largest of the branch bounds works globally. A grid rectangle in $q$ uses $g$ at the right and $-vq$ at the left. The envelope is convex in $x$, so its upper chords work between adjacent $x$ knots. Add $\|p''\|_\infty h_x^2/8$ for polynomial interpolation. This proves the postcheck independently of the LP that proposed $p$. For the direct cover it is also safe to limit ordinary coordinates to $2^c/e^2$: $g''$ is positive above this value, and moving mass between any two coordinates on a strictly convex branch excludes a maximum there. With positive singular weights the exceptional coordinate can be chosen largest by rearrangement. Zero-weight coordinates can be set to zero.

With rank $k$, degree $j$, and $N\ge j$, the spectral matrix has side $\binom{k+N-1}{N}$. Its physical contractions still depend on $d$. The cap cover instead has real dimension $2(k-1)$. Both work for every remainder, including one supported completely outside the column span of $B$. In contrast, a certificate valid only for states supported on the signal cannot just be averaged with the noise.

## Extending a field in transverse directions

::: {.statement title="2. A local extension with a finite transverse penalty"}

Let $V$ be an isometry for the signal, $Q=I-VV^*$, $W$ a logical field candidate, $C$ a map into $Q$, and $H>0$ on $Q$. For each center $z$ choose any physical $g_z$ and certify $|\langle g_z,y\rangle|^2\le\alpha_z(S(y_A)+c)$ by Statement 1 with $k=1$. Put $D_z=Qg_z z^*-C$ and
$$E_z=V^*g_z z^*+zg_z^*V-\alpha_z zz^*-cI-W-D_z^*H^{-1}D_z.$$
If for every logical unit $x$ there exists a $z$ with $x^*E_zx\ge\ell$, the full block field with diagonal blocks $W+\ell I$, $-cI-H$ and lower off-diagonal block $C$ is feasible.

:::

::: proof

1. For $y=Vs x+h$, $s\ge0$, $h=Qy$, use $S+c\ge2\Re(\bar t g_z^*y)-\alpha_z|t|^2$, which follows by completing a scalar square, with $t=sz^*x$. 
2. Subtract the candidate field, use $s^2+\|h\|^2=1$ and complete the square in $h$ with $H$. The remaining term is $s^2x^*(E_z-\ell I)x$. 
3. The case $s=0$ follows directly. This proves feasibility on all rays. □
:::

For a cap about $z$ use the larger of $\lambda_{\min}E_z$ and $z^*E_zz-2\delta\|(I-zz^*)E_zz\|-\delta^2(z^*E_zz-\lambda_{\min}E_z)$. Decompose a ray into its parallel and orthogonal parts to prove this inequality. The implementation uses $H=hI$ plus positive penalties along sampled transverse-gradient directions. These directions, the fit of $C$, and the entropy gradients are proposals. Only the independent center tests and the covering proof are needed for validity.

## Product noise in Schmidt coordinates

::: {.statement title="3. Spending the available diagonal product noise"}

Consider one normalized signal atom in Schmidt coordinates, with diagonal amplitude $s$. Suppose its share of the state contains $h|s\rangle\langle s|$ and diagonal product dust $D_{ij}\ge0$. For any matrix $X$ of diagonal $s$ and any $0\le a\le h$ with $a|X_{ij}|^2\le D_{ij}$ for $i\ne j$, a preparation costs at most
$$(h-a)S(s^2)+a\Phi(X),\qquad \Phi(X)=\|X\|_F^2 S(XX^*/\|X\|_F^2).$$
Here $|s\rangle=\sum_i s_i|ii\rangle$, and $\Phi(0)=0$. 
:::

::: proof

1. Independently apply the same uniformly random third-root diagonal phases on Alice and their conjugates on Bob to $X$. Averaging retains the entire $|s\rangle\langle s|$ block and only the individual off-diagonal populations $|X_{ij}|^2$, as follows by matching exponents modulo three. 
2. Add the unused signal and remaining product populations. This proves the bound, including its normalization since the cost is homogeneous. 
3. Sum over any preparation of the signal. White noise at fraction $t$ gives $h=1-t$, $D_{ij}=t/d^2$. Independent local depolarization at rate $t$ gives $h=(1-t)^2$ and $D_{ij}=t(1-t)(s_i^2+s_j^2)/d+t^2/d^2$. For arbitrary noise this formula applies to any demonstrably available diagonal submass; a preparation of the remaining operator is still required. □
:::


## Charging the actual remainder

::: {.statement title="4. A polynomial tangent priced on the signal, with a measured cost for its action on the remainder"}

Let $V$ be any isometry with $k$ columns, $P=VV^*$, $Q=I-P$, and $\mu=\mathrm{tr}(P\rho)$. For a unit logical $x$, put $X=\mathrm{mat}(Vx)$ and choose a real polynomial $J$. Form the physical vector $T(x)=\mathrm{vec}(J(XX^*)X)$. Choose $c>0$. Write $p_i=s_i(X)^2$ and let
$$
 b(x)=2\sum_i p_iJ(p_i)-c-
 \max_{q\in\Delta_d}\sum_i p_iJ(p_i)^2/(c-\log_2 q_i).
$$
The maximum includes all assignments of the $q_i$ to the entries, even if $J$ changes their order. Suppose $b(x)\ge x^*W x+e$ globally. Write $QT(x)=Cx+R w(x)$ where $V^*C=0$, $V^*R=0$ and $\|w(x)\|^2\le b_0$. Then
$$
 E_F(\rho)\ \ge\ \mathrm{tr}[(VWV^*+CV^*+VC^*)\rho]
 +\mu e-c(1-\mu)-2\sqrt{\mu b_0\,\mathrm{tr}(R^*\rho R)}.
$$
Only the *actual* remainder in the directions of $R$ is charged. For $R=FD+E$ the last charge can instead be bounded by $2\sqrt{\mu v\,\mathrm{tr}(F^*Q\rho QF)}+2\|E\|\sqrt{\mu b_0(1-\mu)}$, whenever $\sup_x\|Dw(x)\|^2\le v$.

:::

::: proof

1. For $y=sVx+h$ with $h=Qy$, the rank-one resolvent test gives $S(y_A)\ge 2s\Re\langle T(x),y\rangle-s^2\alpha(x)-c$, where $\alpha$ is the maximum in the definition of $b$. This is scalar completion of the square and holds even if $J$ is chosen by a fit. The contribution on $P$ is $s^2b(x)$, and the remaining scalar term is $-c(1-s^2)$. 
2. In any preparation, the linear cross term averages to the displayed trace. The absolute value of the remaining cross contribution is bounded by $2\mathbb E[s\sqrt{b_0}\|R^*h\|]$. Cauchy–Schwarz and $\mathbb E hh^*=Q\rho Q$ give the claimed bound. 
3. Apply the same inequality separately to $F D$ and $E$ for the second version. These arguments also cover $s=0$ and $\mu=0$. □
:::

**Building the features.** For $n=\deg J$ use $w_0(x)=x^{\otimes(n+1)}\otimes\bar x^{\otimes n}$ in separate symmetric occupation bases. A component indexed by occupations $I,J'$ is $\sqrt{m_I m_{J'}}x^I\bar x^{J'}$, where $m_I=|I|!/\prod I_i!$. Expanding matrix products, and multiplying lower powers by $(\sum|x_i|^2)^{n-j}$, represents $QT(x)=M w_0(x)$. The constant coefficient of $J$ vanishes after $Q$. Define $L=k\int w_0(x)x^*\,dx$ using uniform rays. Its entry $(I,J';i)$ vanishes unless $I=J'+e_i$, when it equals $a\sqrt{m_I m_{J'}}/m_I$, $a=k/\binom{k+n}{n+1}$. Indeed phases kill the other terms, and the mean of $|x^I|^2$ is $1/(m_I\binom{k+n}{n+1})$, obtained by normalizing independent complex Gaussian coordinates and integrating their squared moduli over the simplex. Equivariance under unitary changes of basis and evaluation at $x=e_1$ give $L^* w_0(x)=a x$, hence $L^*L=aI$. Thus $C=ML$ and $R=M(I-LL^*/a)$, with the remaining feature $w=(I-LL^*/a)w_0$ of squared norm $1-a$. For the factored version, the polynomial $\|D w(x)\|^2$ has an ordinary symmetric-copy representation at order $2n+1$: multiply conjugate monomials, add occupations, and divide by the two output occupation weights. A validated upper eigenvalue supplies $v$. [Polynomial tangent and pricing](../src/al-noise/coherent.py) · [Feature norm replay](../src/al-noise/feature_metric.py)

**Closing the logical inequality.** On each interval for the largest $q$, fit a polynomial $p_0(x)$ such that $p_0(x)\le 2pJ(p)-pJ(p)^2g(q)+v q$ for ordinary coordinates, and $p_0(x)-\Delta$ satisfies the same inequality for the exceptional one, with $p=Bx$ and $B$ a support Schmidt ceiling. Summation gives a polynomial lower price after subtracting $v+\Delta+c$. The scalar replay evaluates the worst discrepancy at knots and adds $h^2/8$ times a uniform second-derivative bound for the individual discrepancy at fixed $q$. The single-copy field $W$ is the same on every branch. The least symmetric-copy eigenvalue minus its arithmetic allowance and the minimum over branches give $e$. This differs from assuming a common transverse derivative. Every polynomial fit is allowed. At large $k$ the feature dimension $\binom{k+n}{n+1}\binom{k+n-1}{n}$ and the measured cross charge can make adding another degree counterproductive.

## Nearly cold and very hot Gibbs states

::: {.statement title="5. Truncation by ground-space mass and an exactly separable high-temperature region"}

For any orthogonal projection of mass $1-t>0$, let $L$ be a lower price for the normalized compressed state. In local dimension $d$,
$$
 E_F(\rho)\ge(1-t)L-C_d[\sqrt t+(\pi/2-1)t],\qquad
 C_d=2\sqrt{(\ln d)^2+4/e^2}/\ln 2.
$$
This has no transverse matching hypothesis. For any bipartite state of total dimension $D$, purity at most $1/(D-1)$ implies separability.

:::

::: proof

1. Parametrize a great circle of unit amplitudes at unit speed. Differentiating entropy in Schmidt singular values gives an angular derivative of magnitude at most $2\sqrt{\mathrm{Var}_p(-\ln p)}/\ln 2$, since the velocity is perpendicular to the amplitude in the real inner product. The function $-s^2\ln s^2$ is differentiable at zero with derivative zero; continuity handles repeated singular values. 
2. Bound variance by the second moment about $\ln d$. For $dp_i\ge1$ the squared log is at most $(\ln d)^2$, and for $dp_i\le1$ use $u(\ln u)^2\le4/e^2$ and sum over at most $d$ entries. 
3. If a ray has tail mass $q$, its angle to its normalized projection is $\arcsin\sqrt q\le\sqrt q+(\pi/2-1)q$ by the positive power series. Use the nonnegativity of the projected ray's entropy to multiply it by $1-q$, average over the preparation, and apply Jensen to $\sqrt q$. The normalized projections with these weights prepare the compression.

4. For the separable ball, a Hermitian $Z$ is nonnegative on products exactly when $Z_a=\langle a|Z|a\rangle$ is positive on the second party for every first-party unit $a$. Hence $\mathrm{tr}\,Z_a^2\le(\mathrm{tr}\,Z_a)^2$. Average this inequality using $\int (aa^*)^{\otimes2}=(I+\mathrm{Swap})/[d_A(d_A+1)]$ (unitary invariance on the symmetric subspace and trace one). Expansion gives $\|\mathrm{tr}_A Z\|_F^2+\|Z\|_F^2\le(\mathrm{tr}Z)^2+\|\mathrm{tr}_B Z\|_F^2$. Add the swapped inequality to get $\|Z\|_F\le\mathrm{tr}Z$. 
5. Therefore $\|b\rho-I\|_F\le1$ implies $\mathrm{tr}(Z b\rho)\ge0$ for every such $Z$. Separation of a point from the closed convex cone of product mixtures gives separability. Minimizing the squared norm over $b$ gives $D-1/\mathrm{tr}\rho^2$, proving the criterion. 
6. For Gibbs weights purity is nondecreasing in inverse temperature $\beta\ge0$: its log derivative is $2(\mathbb E_\beta H-\mathbb E_{2\beta}H)\ge0$, since the derivative of mean energy is minus its variance. Thus a successful hot test covers all higher temperatures. □
:::

Just outside the ball one also gets an upper bound tending continuously to zero. Set $r=\|\rho-I/D\|_F$, $r_s=1/\sqrt{D(D-1)}$ and $a=1-D\lambda_{\min}(\rho)$. The positive state $\tau=(\rho-\lambda_{\min}(\rho) I)/a$ has radius $r/a$ on the same line. Interpolate between $\tau$ and the point on that line of radius $r_s$. The latter is separable by Statement 5. The weight of $\tau$ is $(r-r_s)/(r/a-r_s)$, giving an upper end of that weight times $\log_2 d$. Use zero directly for $r\le r_s$. [Thermal interpolation](../src/al-noise/hot.py)

## Removing a product part of the input

::: {.statement title="6. Extracting an explicit separable part before preparing the residual"}

Write $\rho=GG^*$ with $G$ invertible and $\mathrm{tr}\rho=1$. Let the columns of $X$ be literal tensor products. Any $0\le a\le1/\|G^{-1}X\|_{\rm op}^2$ removes the positive separable submass $aXX^*$ and leaves the exact factor $G(I-aTT^*)^{1/2}$, $T=G^{-1}X$. 
:::

::: proof

1. Conjugation by $G^{-1}$ reduces the positive-remainder test to $I-aTT^*\succeq0$. 
2. The residual factor times any row coisometry gives a preparation; the mean cost of the product columns is zero. This also applies on the support of a singular input if every product column belongs to that support. □
:::

One proposal fits product vectors to the columns of $GU$. At fixed product frame $X$, minimizing $\|GU-X\|_F$ over $UU^*=I$ maximizes $\Re\mathrm{tr}(U^*G^*X)$, solved by the row polar from an SVD. At fixed $U$, the independent closest rank-one matrices are the leading Schmidt terms of the columns. Extrapolation may speed the iteration; only complete polar frames are replayed. A second proposal uses the largest *operator* on Bob that fits below the input for a given Alice ray. If $J_a b=a\otimes b$, the positive block $J_a B J_a^*\preceq\rho$ is equivalent, for $B>0$, to $B\preceq (J_a^*\rho^{-1}J_a)^{-1}$ by the same norm test (extend by continuity to singular $B$). Its eigenvectors suggest product columns. Choose their loadings jointly, then repeat the global positive-remainder check. These constructions lower-bound the extractable separable mass. They do not solve the optimization over all separable parts. [Cold frames and exact remainder](../src/al-noise/separable.py) · [Conditional product blocks](../src/al-noise/conditional_pack.py)

## Optimizing entire phase orbits

::: {.statement title="7. The full phase-orbit preparation problem"}

For an input invariant under the opposite local diagonal phases of Statement 3, let $M$ be its block on $\{|ii\rangle\}$ and $D_{ij}$ its other diagonal populations. The exact roof is the infimum of $\sum_a\Phi(X_a)$ over finite complex matrices $X_a$ with diagonal columns $z_a$ satisfying $\sum_a z_a z_a^*=M$ and $\sum_a |(X_a)_{ij}|^2=D_{ij}$ for $i\ne j$. Equivalently allow “$\le$” for the off-diagonal budgets and fill the unused mass by free product atoms. 
:::

::: proof

1. Twirling each column proves sufficiency. 
2. Conversely, average an optimal preparation over the phase group. Each orbit has one representative of the same entropy, and equality of its blocks with the input forces precisely these equations. 
3. Compactness of the convex hull of pure projectors with their costs in a finite-dimensional real vector space gives a finite optimal preparation. □
:::

For white or local noise on one signal atom, $M=hss^*+\operatorname{diag}(D_{ii})$. A convenient factor is $G=[\sqrt h\,s,\operatorname{diag}(\sqrt{D_{ii}})]$. The reference writes the diagonals as $GU$ with $UU^*=I$ and distributes $\sqrt{D_{ij}}$ along a unit vector across columns, including a slack coordinate for product leftovers. It searches only real symmetric completions, a restriction on the upper experiment. Validity uses the exact row polar and normalized rows. For a mixture of signals one may use the construction in each atom’s own bases and then forget the label. This spends the available diagonal noise as well as the off-diagonal noise. [Orbit fit and replay](../src/al-noise/orbit.py)

## Numerical contract and reproducibility

All enclosures are **validated in binary64 under the stated rounding model**. A field price requires a global inequality on all rays. A local optimizer, a sampled ray and an extremal Ritz estimate are proposals. Matrix products assume binary64 real dot products with the usual $\gamma_n=2n2^{-53}$ bound for the sizes used here, no mixed-precision accumulation, and nonoverflowing inputs. Scalar logs in prices use the bounded series from [al-lower](al-lower.md). Spectral tests use polar-frame reconstruction of SVDs or shifted Cholesky with its product residual. The full-space field $B$ denotes its literal saved binary matrix. A physical density supplied by a factor $G$ is $GG^*/\mathrm{tr}(GG^*)$. A Gibbs input denotes the polar of the archived binary eigenframe and the exact binary energies and inverse temperature. The seed generated a dense random complex Hermitian interaction between the two sites. The thermal experiment makes no claim about a distribution of local many-body chains.

In the direct scalar table each interval in $q$ is replaced by its upper reciprocal slope and lower mass endpoint. A proposed polygon is checked against every discarded grid point, convex interpolation bounds all intermediate squared singular values, and $d$ per-coordinate allowances are added. In rank-two angular pricing a Bloch band is covered along its meridian and mid-latitude. The rank-three atlas orders the three amplitudes, fixes the largest phase and covers the four remaining angles. With moduli $(\cos t,\sin t\cos u,\sin t\sin u)$ and two relative phases, the squared speed is $\dot t^2+\sin^2t[\dot u^2+\cos^2u\,\dot\phi^2+\sin^2u\,\dot\psi^2]$. Maximize the four coefficients on the angle box and integrate along the straight parameter segment. This bounds the projective sine distance and explains the radius used on each box. The numerical polar correction for $[V,L]$, small eigensystem residual and the inverse penalty norm are charged before accepting a cap. The center gradients and fitted matrix do not have to solve stationarity equations. [Tables and direct cover](../src/al-noise/directions.py) · [Atlas](../src/al-noise/atlas.py) · [Rank-three cover](../src/al-noise/atlas3.py)

In the polynomial test, each normalized monomial moment is computed from alternating amplitude products, with the inherited per-moment error multiplied by the absolute scalar coefficient. A congruence with the field does not restrict the physical competitor to the signal. In the tangent test the scalar identity is evaluated at the literal near-isometry $V$; replacing $Vx$ in its overlap by the exact polar costs at most $2\|T(x)\|\,\|\Delta V\|$. Each physical feature is a sum of at most $k^{n+j+1}$ words at level $j$ after elevation to $n$; normalization by the occupation weights can only decrease this absolute error budget. The tail computation includes word, projection and Gram errors. A separately factored transverse trial can use the full unit feature $w_0$ when replaying $\|Dw_0\|^2$. The coherent trace projection saves the factor $1-a$ in the direct Frobenius bound. For thermal states the first $k$ eigenvectors and the remaining eigenvectors define the two exact blocks. Scaling the transverse coefficient matrix by the actual square-root Gibbs probabilities suggests a factorization. The weighted residual is checked. An upper field for $\|Dw_0\|^2$ can use the known one-body mean of the projected preparation by applying the ordinary price test to its negative. Both the transverse check and a refit of the logical multiplier may improve an endpoint. Every scalar branch is rechecked against the same final multiplier. [Thermal metric](../src/al-noise/thermal_metric.py) · [Common field refit](../src/al-noise/tangent_refit.py)

For upper bounds, the joint error of a column factor enters through the homogeneous entropy modulus $4\sqrt d/(e\ln2)$. It follows by differentiating $\Phi$: its singular-value derivatives are $-2s_i\log_2(s_i^2/\|s\|^2)$ and $\max_{0\le u\le1}|u\ln u|=1/e$. Integrate along a segment and use Cauchy–Schwarz over columns. For the orbit construction an exact local budget square root is the Euclidean norm of $[\sqrt{t(1-t)/d}\,s_i,\sqrt{t(1-t)/d}\,s_j,t/d]$, so the error in the whole budget array is controlled even at zero Schmidt weight. For separable extraction the residual of $GT-X$ and a lower singular value of $G$ bound the whitening error. A verified strict loading keeps the residual positive. For a positive trial square root $S$ and exact positive $R$, the identity $S(S-\sqrt R)+(S-\sqrt R)\sqrt R=S^2-R$ bounds its Frobenius error by $\|S^2-R\|_F/\lambda_{\min}(\sqrt R)$, by diagonalizing the two factors separately. Replaying a row polar on this residual gives an actual preparation. No inverse of a tiny Gibbs eigenvalue is needed.

The cheap odd-degree floor uses the endpoint $B$ from Statement 1, the endpoint zero, and $j$ double interior nodes at the Gaussian quadrature nodes of $x(B-x)d\mu$, with $\mu$ the law of the tested Schmidt spectra. For the interpolant of degree $2j+1$ the remainder sign is that of $\phi^{(2j+2)}(\xi)x(x-B)\prod_i(x-a_i)^2\ge0$, with $\phi=-x\log_2x$. Approximation by $-(x+\delta)\log_2(x+\delta)$ proves the sign at the endpoint without assuming a finite derivative there. A low spectral band can be lifted across the split of one and two copies. If $H+ZZ^*\succeq bI$, a product-ray price is at least $b-\lambda_{\max}[(JZZ^*J^*)^\Gamma]$, since partial transpose sends a product projector to another one. Here $J$ is the occupation split isometry. This is the rectangular version of the cut in [al-copies](al-copies.md). [Small-order experiments](../src/al-noise/truncate.py)

The benchmark recipes run serially under `bin/light`, ordinarily with one BLAS thread. An early thermal-preparation timing overlapped briefly with another test and was discarded; the reported thermal run was repeated serially. From the repository root prefix Python invocations with `bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python`. Run `-m pytest -p no:cacheprovider -q test/al-noise` for the independent small tests. Inputs and row-frame recipes come from the matched [support preparations](../runs/al-lower) and [round-four preparations](../runs/al-copies). The raw JSON files give field parameters, copy levels, shifts, seeds or archived frame names. Elapsed times describe these reference runs on a shared machine.

## What the smaller calculations buy

The 1% white-noise rank-two interval reaches the absolute target with a cover of 5,414 Bloch centers. The 1%-per-party interval reaches the relative target. Polynomial tangents and a common refitted field help at ranks three through eight. At rank three, a separate four-angle cover used 109,938 centers, radius at most .104 and 33.4 seconds, yet had a weaker floor. A sampled competitor and the formula for a rank-$k$ field reduce the search dimension; neither alone supplies a lower end.

For the inexpensive **noise-free** subroutine requested by the race, the rank-eight quintic had native side 792 and gave 3.30293 bits in 9.7 s against $U=3.43235$. Elevating once gave 3.32481 in 21.2 s. Both are silver. Round four’s 144 s degree-six, eight-copy, refitted run was gold. These are the same signal and distinct levels, not conflicting timings for a single calculation. At rank twelve a native quartic with 22 field updates gave 3.04834 in 7.8 s against $U=3.38242$, relative silver. At rank sixteen the native cubic cost 4 s and gave 2.84807 against $U=3.32354$. A rectangular partial-transpose correction and refit gave 2.88463 in 10.3 s. At four copies the corresponding quartic reached 2.90451 in 138.3 s. Relative silver would require about 2.99118 on this preparation. Wall times are separate measurements under varying machine load. The race’s gold result for bound-entangled block fixtures uses presolve to find small blocks before pricing; it does not identify a hidden block in the generic draw. [Cheap rank-eight floor](../runs/al-noise/cheap-k8-j5-n5.json) · [Elevation](../runs/al-noise/cheap-k8-j5-n6.json) · [Rank-sixteen cubic](../runs/al-noise/band-cheap-k16-j3-n3.json) · [Quartic](../runs/al-noise/band-cheap-k16-j4-n4.json) · [Race comparison](al-race.md)

**Arbitrary remainders.** A known product remainder adds zero to the flagged preparation. A general remainder adds at most its mass times the cost of *its* preparation. Complete local dephasing in a specified basis is a measurement followed by preparation; a single dephased party already makes a pure input separable. The event that neither side dephases has mass $(1-t)^2$. Both parties dephased give a diagonal state, with full rank on the tested amplitudes. To get a global lower price use the original field’s actual expectation, including its local penalties in the target’s Schmidt axes. The input need not have those symmetries. [Pure target and arbitrary noise](../src/al-noise/remainders.py) · [Other mixed signals](../src/al-noise/other_ladders.py)

**The generic draw.** The cold polar method can be implemented with only two wide dense products per step. If $XX^*=KK^*$, $K$ nonsingular, then $L=K^{-1}X$ is a row coisometry and $\operatorname{polar}(G^*X)=\operatorname{polar}(G^*K)L$. Compute the square matrix $G\operatorname{polar}(G^*K)K^{-1}$ and apply it to $X$. Power iteration proposes cheap leading product factors between entropy evaluations. For the last iterations use $Y-\eta\nabla\Phi(Y)/2$ as the target and project it back to the input’s preparation manifold. This changes only the search. Validate the final polar and the entropies of all columns. On the matched generic draw (seed 20281610), 3,200 columns already gave 0.58921 bit and 6,400 gave 0.56607. At 9,600 columns, 90 product iterations and 75 entropy steps gave **0.55161** in 244.3 s including the law-cost replay on the initial timing. The 10,457-atom, 59-minute comparison is 0.55666 displayed upward. The new upper end improves it by about 0.00504 bit. This is a roughly four-minute cold search; only replay takes seconds. On the 9,600-column run an explicit subtraction of at least 0.0074% product mass still gave 0.55243. The largest tested product submass on that law was about 1.49% and gave 0.58009. Thus a nontrivial exact separable split also beats the earlier upper, while the best preparation uses only the product-guided initialization. The independent conditional-block fit removed at least 1.18% and gave 0.70644 in 23.8 s. The lower end on this generic draw is inherited from the earlier portfolio and is still far below the upper end. [Search and explicit split](../runs/al-noise/separable-transport-m9600-i90-p75.json) · [First timing](../runs/al-noise/generic-first-timing.json) · [Conditional-block record](../runs/al-noise/conditional-separable.json) · [Prior solver curve](../runs/al-fast/coder20_u_curve.json)

On the compact replay law, an explicit submass of at least 0.3139% still gives an upper end of 0.55571. Increasing the validated submass to 1.4872% raises the upper end to 0.58009. The six subtractions together took 27.4 s after loading the saved law. [Product subtraction records](../runs/al-noise/generic-packed-splits.json) · [Cold transport](../src/al-noise/transport.py)

**Checking the saved generic preparation.** Each entry of the stored row frame is a pair of IEEE binary16 numbers. Its exact row polar gives a preparation of the original normalized binary generator. With $A=ZZ^*$ close to identity, $Z\mapsto(3I-A)Z/2$ preserves its polar: the left factor is positive and commutes with $A$. For a singular value $s$ near one the updated value is $s(3-s^2)/2$, with decreasing distance to one. Two iterations suffice; in a ball of operator norm at most 1.1 one iteration is Frobenius-Lipschitz with constant $(3+3(1.1)^2)/2$, by expanding the three factors. The replay bounds the rounded products at each step and uses $|s-1|\le|s^2-1|$ to enclose the final distance to the exact row polar. The 14.3 MB archive replayed independently of the search in 2.8 s (rounded up), giving an upper end of 0.551610 bit. Relative to the uncompressed search this costs less than 0.000003 bit. [Saved frame](../runs/al-noise/generic-9600-law.npz) · [Replay and SHA-256](../runs/al-noise/generic-packed.json) · [Portable replay](../src/al-noise/packed_law.py)

## Prior work

For one signal ray the field is priced in the Schmidt probabilities alone. A reduction of the same
kind is in Eisert, Brandão and Audenaert (quant-ph/0607167), Example 3: for the witness
$|\phi\rangle\langle\phi|^\Gamma$ the conjugate function is invariant under local unitaries, so
$|\phi\rangle$ may be taken in Schmidt form (their Eq. (37)). The field as a lower bound is
Audenaert and Braunstein (quant-ph/0303045), Eq. (3); the descent on the upper side is that of
[al-fast]{.node}, which names its sources.

## Is this the natural form?

On the real circle $x=(\cos t,\sin t)$ the feature monomials become ordinary trigonometric polynomials, with the two antipodal vectors giving the same price. For one signal ray, its Schmidt probabilities price a field over the entire physical space. With several signal rays the extra variable is a ray in the field’s column space. The transverse calculation adds what a support-only treatment discards: the cost of those off-support components that the input actually contains. On the preparation side the diagonal block and off-diagonal budgets are the exact variables of the phase symmetry. On a general state the simplest compact object to exchange between solvers is a row frame for its given square-root factor.

## For the coder, now

1. Keep a replayable lower and upper record after every candidate. A nonzero remainder requires a field valid on the full physical space. For one dominant signal try the Schmidt field with local penalties and the multiple-diagonal phase preparation. Use both actual channel strengths if the two parties are noisy.
2. With a few signal modes, price the positive field first. Add the atlas for two modes and the polynomial tangent for more modes. Fit the same logical field across all scalar branches. At a new temperature recompute the tail covariance; a white-noise penalty can waste much of the available margin.
3. For a known Gibbs spectrum, try the separable ball, the marginal entropy and partial-transpose bounds, then the dominant-mode prices. Keep the angular truncation floor for very small tails. On the upper side optimize a small Gibbs compression and prepare the remaining eigenvectors explicitly.
4. Use the cold product projection followed by entropy polishing as an independent upper start on weakly entangled full-rank inputs. A large extracted product weight and a small prepared cost are different objectives. Keep the cheaper complete preparation. The saved generic frame and the portfolio include everything necessary to compare a new solver on these fixtures.
