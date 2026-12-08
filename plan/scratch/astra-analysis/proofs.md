# Proof details for the analysis draft

The hypotheses, distances and costs are those in the draft and dictionary. All claims in A–G are [PROVED] in the wave's draft sense. Numbers refer to the chain in the draft.

<a id="field"></a>

## A. Existence, field bound and curvature (5)

⟨1⟩1. On traceless Hermitians of unit Hilbert–Schmidt norm write $J$ for the variable direction. Its spectral width is at least $1/\sqrt r$, because one eigenvalue has absolute value at least $1/\sqrt r$ and its trace is zero. Therefore
$$
 j_{\max}-\operatorname{Tr}(J\rho)
 =\operatorname{Tr}[(j_{\max}I-J)\rho]
 \ge\lambda_{\min}(j_{\max}-j_{\min})\ge c,\quad c=\lambda_{\min}/\sqrt r .
$$
On a cap of radius $c/4$ about a top eigenray, $|y_J(P)-j_{\max}|\le\|J\|_{\rm op}\|P-P_{\rm top}\|_1\le c/2$. The cap mass $v=(c/4)^{2(r-1)}>0$ is independent of $J$, by the calculation in B. For $W=tJ,t\ge0$, bounding the partition integral below by its integral on this cap bounds the dual objective above by $\max f-tc/2+\tau\ln(1/v)$. Its value at $W=0$ is at least $\min f$. A maximum therefore exists, and every maximizer has
$$
 \|W_\tau\|_2\le 2\bigl(\operatorname{osc}f+\tau\ln(1/v)\bigr)/c .
$$

⟨1⟩2. The derivative of $\tau\ln\int e^{(y_W-f)/\tau}d\nu$ in direction $A$ is the trial mean of $y_A$. Its second derivative is its trial variance divided by $\tau$. Differentiating under the integral is justified by boundedness of $P$ and the finite-dimensional field. A zero variance implies $y_A$ is constant on all rays, since the trial density is everywhere positive and $y_A$ is continuous. Evaluating at eigenvectors makes $A$ scalar. On traceless directions this forces $A=0$. Thus the maximum is unique and differentiation at the maximum gives every prescribed traceless moment. The identity moment always holds. Direct expansion of relative entropy gives the primal-dual gap as $\tau D(\mu\Vert p_\tau\nu)$, nonnegative with equality exactly for $\mu=p_\tau\nu$. This follows by integrating $x\ln x-x+1\ge0$, assigning infinite relative entropy to a singular measure.

⟨1⟩3. With the scalar part omitted, the map $W\mapsto \mathbb E_W P-I/r$ has derivative $C_{p_W\nu}/\tau>0$. The inverse function theorem applies on the real trace-zero coordinates at each interior state. Differentiate the optimized expression for $R_\tau$. The terms containing the derivative of $W_\tau$ cancel by the moment equation, leaving gradient $W_\tau$ and Hessian $\tau C_{p_\tau\nu}^{-1}$. ∎

<a id="cooling"></a>

## B. A bounded density with exactly the target mean (7)

⟨1⟩1. Rotational symmetry and the elementary simplex law from normalized exponentials in 11, step 1 (independent of moment fitting) show that for a uniform ray $Q$, $1-\operatorname{Tr}(PQ)$ has distribution function $u^{r-1}$ on $[0,1]$. Indeed the portion of the simplex where the $r-1$ other populations sum to at most $u$ is a dilation by $u$ of their whole simplex. A cap of radius $h$ thus has mass $h^{2(r-1)}$. Within it the expected infidelity is $(r-1)h^2/r$. The mean projector inside the cap is $(1-h^2)P+h^2I/r$ because invariance under the phase of $P$ and all rotations of its complement leaves just two scalar blocks, whose weights are fixed by the infidelity.

⟨1⟩2. Put $\rho^-=(\rho-h^2 I/r)/(1-h^2)$. From its eigenvalues one obtains $\rho^-\ge(1-\alpha)\rho$ with the $\alpha$ of 7 and $0\le\alpha<1$. So it is the mean of a mixture of weight $1-\alpha$ from a cheapest preparation of $\rho$, and weight $\alpha$ from a preparation of the residual state (omit the latter if $\alpha=0$). Spread each sampled ray uniformly over its cap. The resulting density has mean $\rho$ by ⟨1⟩1, and its cost exceeds $R_f(\rho)$ by at most $\alpha\operatorname{osc} f +m_f(h)$. Its density is bounded by the reciprocal cap mass, so its relative entropy is at most $2(r-1)\ln(1/h)$. This yields 7 without requiring $f$ to be differentiable. Send $\tau$ to zero at fixed $h$, then send $h$ to zero. Continuous costs and observables pass to all weak limits. Probability measures on a compact metric space are sequentially compact in this sense (successive refinements of finite partitions and a diagonal subsequence, or the usual weak compactness theorem). Any nonconvergent sequence with a unique possible limit would have a subsequence bounded away from that limit, contradicting compactness.

⟨1⟩3. At $\rho=I/2$ take $f=z^2$ with $z$ the Bloch height. The Haar height is uniform on $[-1,1]$ by ⟨1⟩1. The azimuth is independent and uniform. The density proportional to $e^{-z^2/\tau}$ has the prescribed mean by symmetry, so is optimal by 5. For every $\delta>0$ the probability of $|z|\ge\delta$ is at most $2e^{-3\delta^2/(4\tau)}/\delta$ for $0<\delta<1$, by bounding the numerator there and the normalizer from below on $|z|\le\delta/2$. Hence its limit is uniform on the equator. Two opposite equatorial rays also give $I/2$ with zero cost. ∎

<a id="samples"></a>

## C. Shrinking windows as the sample size grows and temperature falls (9)

⟨1⟩1. Let $Z_0=\int e^{-f/\tau}d\nu$, $Z_W=\int e^{(y_W-f)/\tau}d\nu$, $W=W_\tau$, $p=p_\tau\nu$, and $q=e^{-f/\tau}\nu/Z_0$. At the target define $J_\tau=R_\tau(\rho)+\tau\ln Z_0$. For $E=\{\|\bar P-\rho\|_2<\epsilon\}$ the product-law density ratio is
$$
 {dq^{\otimes m}\over dp^{\otimes m}}
 =\exp\!\left[-{m\over\tau}
 (J_\tau+\operatorname{Tr}(W(\bar P-\rho)))\right].
$$
Under $p^{\otimes m}$, $\mathbb E\|\bar P-\rho\|_2^2=(1-\operatorname{Tr}\rho^2)/m\le1/m$. Markov's inequality and Hilbert–Schmidt Cauchy–Schwarz give, for $m\epsilon^2>1$,
$$
 J_\tau-\epsilon\|W\|_2\le-{\tau\over m}\ln q^{\otimes m}(E)
 \le J_\tau+\epsilon\|W\|_2-{\tau\over m}\ln(1-1/(m\epsilon^2)).
$$

⟨1⟩2. Bound $\|W\|_2$ uniformly as $\tau\downarrow0$ by A. Also $\tau\ln Z_0\to-\min f$ by bounding the integral above by $e^{-\min f/\tau}$, and below by integrating over any positive-mass neighborhood where $f<\min f+\delta$, then let $\delta\to0$. Statement 7 gives $J_\tau\to R_f(\rho)-\min f$. The two error terms in ⟨1⟩1 vanish under the stated simultaneous scaling.

⟨1⟩3. On $E$ the empirical cost is at least $R_f(\bar P)$, tending uniformly there to $R_f(\rho)$ by 2. For its upper tail by $\delta>0$, drop the mean constraint in the numerator. Under $q^{\otimes m}$ the probability that the sample cost exceeds $R_f(\rho)+\delta$ is bounded by $Z_0^{-m}\exp[-m(R_f(\rho)+\delta)/\tau]$. Divide by the lower bound for $q^{\otimes m}(E)$ in ⟨1⟩1. The conditional probability is at most
$$
 \frac{\exp[-m(R_f(\rho)+\delta-R_\tau(\rho)-\epsilon\|W\|_2)/\tau]}{1-1/(m\epsilon^2)} .
$$
Its exponent bracket eventually exceeds $\delta/2$. ∎

<a id="bosons"></a>

## D. Exact positive mixing law for a free gas (12)

⟨1⟩1. In the occupation basis $n_1+\cdots+n_r=N$, integrating a condensate projector over phases kills its off-diagonal entries. The entry at $n$ becomes $\binom{N}{n_1,\ldots,n_r}\mathbb E\prod x_i^{n_i}=1/D_N$. Indeed, for the independent exponentials $sx_i$ of 11 their product moment is $\prod n_i!$. Independence of $s$ and $x$ and $\mathbb E s^N=(N+r-1)!/(r-1)!$ give the identity. Thus $\int P^{\otimes N}d\nu=I_{\rm sym}/D_N$.

⟨1⟩2. Multiply this identity on both sides by $(B^{1/2})^{\otimes N}$. Each ray $z$ goes to $w=B^{1/2}z/\|B^{1/2}z\|$ with the unnormalized weight $(y_B(P_z))^N$. The unweighted new direction has density $(\det B)^{-1}(y_{B^{-1}}(P_w))^{-r}$ relative to $\nu$. To see this, apply $B^{1/2}$ to a standard complex Gaussian vector. Its resulting Euclidean density is $\pi^{-r}(\det B)^{-1}\exp(-v^\dagger B^{-1}v)$. The radial integral at direction $w$ has factor $(y_{B^{-1}}(P_w))^{-r}$ by the substitution $u=\|v\|\sqrt{y_{B^{-1}}(P_w)}$. The additional weight is $(y_{B^{-1}}(P_w))^{-N}$. Trace normalization yields the law in 12. For $B=\rho,N=1$, the average original weight is $\operatorname{Tr}\rho/r=1/r$, yielding the stated $r/\det\rho$ prefactor.

⟨1⟩3. For each fixed ray $P$, sample an eigenvalue $k_i$ of $K$ with its Born probability in $P$. Its mean is $y_K(P)$. The second derivative of its log moment-generating function at any real tilt is the tilted variance, at most $(k_{\max}-k_{\min})^2/4$ because the mean minimizes squared deviation, so deviation from the midpoint of the spectral interval is an upper bound. Taylor expansion with integral remainder yields
$$
 0\le \ln y_{e^{-K/N}} +y_K/N
 \le (k_{\max}-k_{\min})^2/(8N^2).
$$
Consequently the logs of the *unnormalized* densities $(y_{e^{-K/N}})^{-r-N}$ and $e^{y_K}$ differ by at most $b_N$. Their normalized density ratio is between $e^{-2b_N}$ and $e^{2b_N}$. Integrating the absolute difference and using $\|P^{\otimes N}\|_1=1$ proves the stated full trace norm bound. The normalized bosonic partition function $\operatorname{Tr}_{\rm sym}(e^{d\Gamma(K)/N})/D_N=\int(y_{e^{K/N}})^N d\nu$ also tends to $Z_1(K)$ by the same Taylor estimate and bounded convergence. Here the displayed identity follows by tracing ⟨1⟩1 against the operator on the left.

⟨1⟩4. Finite equality generally fails already at $N=1$. For $K=b\sigma_z$, $\omega_1(e^K)$ has height $\tanh b$, whereas $\Gamma_1[\pi_K]$ has height $\coth b-1/b$ by 11. At $b=0$ their first derivatives are $1$ and $1/3$, respectively. ∎

<a id="information"></a>

## E. What the Scrooge ensemble minimizes (12)

⟨1⟩1. A rank-one quantum measurement has effects $c_jP_{v_j}$, $\sum c_jP_{v_j}=I$. A general measurement can be refined into rank-one effects by a spectral decomposition. Discarding the refined labels cannot increase mutual information by the log-sum inequality. A continuous outcome is handled by the corresponding integrals against its trace measure (each matrix density can be refined by its columns after taking its square root). For any pure-state law with mean $\rho$, the outcome probability is $c_j a_j$, $a_j=\langle v_j|\rho|v_j\rangle$. The mutual information in nats is
$$
 \sum_j c_j\int s_j(P)\ln(s_j(P)/a_j)\,d\mu(P),\qquad s_j(P)=\langle v_j|P|v_j\rangle .
$$

⟨1⟩2. Average this quantity over a uniformly chosen orthonormal-basis measurement. Each basis vector is uniform, and $\sum_j$ has $r$ terms. The first log term averages to the constant $r\mathbb E[t\ln t]$, where $t$ is the overlap of a fixed ray with a uniform ray. The second gives $-r\int y_\rho\ln y_\rho\,d\nu$ because the mean of the input is $\rho$. The sum, independent of the preparation law, is a lower bound on its best measurement. This is subentropy in nats in the integral representation. At $\rho=I/r$ the expression is positive for $r>1$ by strict convexity of $t\ln t$, while the minimum relative entropy of a preparation to $\nu$ is zero.

⟨1⟩3. For the Scrooge law of D, integrate using the original $z\sim\nu$ with weight $r h$, $h=\langle z|\rho|z\rangle$, and output $w=\sqrt\rho z/\sqrt h$. Write $t_j=|\langle\rho^{1/2}v_j/\sqrt{a_j}|z\rangle|^2$, so $s_j(P_w)=a_j t_j/h$. Its mutual information is
$$
 r\sum_j c_j a_j \mathbb E[t_j\ln t_j]-r\,\mathbb E[h\ln h].
$$
Indeed $\sum_jc_ja_jt_j=h$. Each $t_j$ has the common law of $t$, and $\sum c_ja_j=1$. Every rank-one measurement therefore gives precisely the basis average in ⟨1⟩2, attaining its universal lower bound. ∎

<a id="convex-tests"></a>

## F. The upper touching tests enforce convexity (4)

[PROVED] Suppose a continuous function $u$ passes the upper test of 4 at every interior point of a support face. If convexity fails on an interior segment parametrized linearly by $0\le t\le1$, let $l(t)$ interpolate the endpoint values. At some $t_0$ the gap $u(t_0)-l(t_0)$ is a number $d>0$. Extend $l$ constantly in directions $w$ perpendicular to the segment. Choose $\eta>0$ so small that $u(t_0)-l(t_0)-\eta t_0(1-t_0)>d/2$. Choose a closed tube of positive radius about the segment inside the face interior. By continuity its two end caps can be made so small that $u-l<d/4$ there. On the lateral surface of the tube choose $M>0$ sufficiently large that $u-l-\eta t(1-t)-M\|w\|^2<d/4$. Compactness gives a maximum of this last expression in the interior. Adding its value as a constant to $l+\eta t(1-t)+M\|w\|^2$ now gives a smooth upper test with strictly negative second derivative along the segment, contradicting the upper rule. Convexity on the closed face follows by continuity, moving both endpoints slightly towards any fixed interior state and then taking the limit. ∎

<a id="quadrature"></a>

## G. An error bound before the numerical field fit is exact (13)

[PROVED] Write $\Phi_\tau(W)$ for the dual objective in 5, $B_\tau$ for the explicit field-norm bound in A, and $b(\tau,h)$ for the right side of the estimate in 7. Let $\rho_W$ be the mean at any traceless trial field. Then
$$
 \Phi_\tau(W)-b(\tau,h)\ \le R_f(\rho)\ \le
 \Phi_\tau(W)+(B_\tau+\|W\|_2)\|\rho-\rho_W\|_2 .
$$
Indeed, the left inequality follows from weak duality and 7. Concavity bounds the maximum of $\Phi_\tau$ by its tangent plane at $W$ evaluated at $W_\tau$. The plane's slope is $\rho-\rho_W$ by A. Cauchy–Schwarz and $\|W_\tau\|_2\le B_\tau$ give the right side since $R_f\le R_\tau$.

[PROVED] For the variance set $c=\|(W-A^2)/\tau\|_{\rm op}$ and $a=\sqrt{2/\tau}\|A\|_{\rm op}$, with the compressions specified in 13. The integrand before the Gaussian weight in 13 is bounded by $e^{c+a|\xi|}$. Inserting $P$ inside the projective integral gives the numerator of $\rho_W$ with the same bound in Hilbert–Schmidt norm. Outside $|\xi|\le L$ the integral of this majorant is at most $2e^{c+a^2/2}\Pr\{\xi>L-a\}$ by completing the square on each half-line. On the interval, multiplying by the standard normal density gives integrands with derivative of norm at most $(L+a)e^{c+aL}/\sqrt{2\pi}$, since differentiating the projective integrand inserts $\sqrt{2/\tau}\,y_A$ and differentiating the Gaussian inserts $-\xi$. For a midpoint rule with equally spaced cells of width $\ell$, integration of that derivative bound times the distance to the cell midpoint gives error at most $2L\ell(L+a)e^{c+aL}/(4\sqrt{2\pi})$. These bounds apply to integral truncation and ordinary quadrature. Matrix diagonalization, repeated eigenvalues and arithmetic would need separate enclosures in an exact implementation. ∎
