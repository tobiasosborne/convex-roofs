---
id: "al-copies"
title: "How far do symmetric copies price a convex roof?"
status: "accepted"
depends: "[al-lower]{.node}, [bo-lift]{.node}, [bo-twobody]{.node}, [bo-lastparticle]{.node}, [bo-gap]{.node}"
source: "nodes/al-copies.md"
---

A preparation of $\rho$ is a probability law on unit rays with mean projector $\rho$. Its average pure cost is an upper bound $U$ on the roof. Every atom belongs to the support $V$ of $\rho$, of dimension $r$. For a Hermitian field $W$ on that support, its expectation on a ray is $y_W(z)=z^\dagger Wz$. Every pure price floor $b\le\inf_z[f(z)-y_W(z)]$ gives the lower bound $\operatorname{tr}W\rho+b$ by averaging. Local dimensions are $d\times d$, logs are base two unless written $\ln$, and for formation $f(z)=S(A_z A_z^\dagger)$ with $A_z$ the normalized bipartite amplitude matrix. “Gold” means width at most 0.05 bit or 2% of $U$. “Silver” means 0.2 bit or 10% of $U$.


A condensate is a product ray $z^{\otimes N}$ in $\operatorname{Sym}^N V$, the subspace invariant under permuting particles. Its occupation basis counts the particles in each of the $r$ one-body modes. The field $W^{(k)}$ averages $W$ over the $k$ slots and has condensate expectation $y_W(z)$. A degree-$k$ symbol starts at its native order $k$, of side $\binom{r+k-1}{k}$. To elevate it, add identity slots and restrict to the new symmetric space. Atom loss is the preparation’s average difference between its pure cost and its minorant.

## Validated intervals at local dimension 20

On the seven matched draws, absolute gold extends through rank 6, relative gold through rank 8 and relative silver through rank 16. The two higher-rank intervals remain wide. Each row is one named input, not a population estimate or a universal rank cutoff. Endpoints are validated in binary64 under the stated rounding model and rounded outward to five decimals. Widths are computed from unrounded endpoints and rounded up. Percentages use unrounded endpoints. The side is the largest symmetric space in the winning calculation, before any partial-transpose tightening. The default path of `pricing.py` reproduces the rows at ranks 5, 6 and 12. The other four rows come from other programs, named in the preflight section below. [All endpoints and winning methods](../runs/al-copies/frontier.json)

| Support rank | Validated lower | Validated upper | Width, bits | Relative width | Winning polynomial / copies | Side |
|---:|---:|---:|---:|---:|:---|---:|
| 5 | 3.46319 | 3.49877 | .03558 | 1.02% | degree 8 / 12 | 1,820 |
| 6 | 3.42789 | 3.47352 | .04562 | 1.31% | degree 8 / 10 | 3,003 |
| 8 | 3.36864 | 3.43235 | .06370 | 1.86% | degree 6 / 8, refitted field | 6,435 |
| 12 | 3.17775 | 3.38242 | .20467 | 6.05% | degree 4 / 5 | 4,368 |
| 16 | 3.06692 | 3.32354 | .25661 | 7.72% | degree 4 / 5, refitted field | 15,504 |
| 32 | 2.37502 | 3.14175 | .76672 | 24.40% | cubic / 3, support ceiling | 5,984 |
| 64 | 1.37979 | 2.83217 | 1.45237 | 51.29% | retuned quadratic / 2, PPT band | 2,080 |

[Certificate widths, optimal atom losses by polynomial degree, and the gold threshold across the seven ranks](../runs/al-copies/frontier.png)

The degree-eight calculations at ranks 5 and 6 took 18 and 87 seconds. The packed runs at ranks 8 and 16 took 144 and 641 seconds, respectively, starting with the previously fitted native fields. At rank 12 the degree-four calculation at five copies took 56 seconds. At rank 32 the validated upper bound on the maximum Schmidt probability was .61767 (rounded up). The cubic with its interior node at .13314 had atom loss .30782 and took 128 seconds to price. Its lower endpoint beats 2.28717, the purity-chord bound at three copies (the earlier degree-two tangent gave 2.28350). At rank 64 retuning the collective PPT result raised .95630 to 1.35185 and the purity chord then raised it to 1.37979, exceeding the earlier 1.27737 support-purity result. [Direct levels](../runs/al-copies/levels.json) · [Packed levels](../runs/al-copies/stream.json) · [Cubic](../runs/al-copies/cubic.json) · [Retuned quadratics](../runs/al-copies/retuned.json)

**Where the width is lost.** With the actual polynomials, fields and finite levels at ranks 5–32, the measured atom losses / lower estimates of field mismatch / validated upper bounds on remaining copy-and-arithmetic loss are, respectively, in bits:

| Rank | Atom loss | Field mismatch, at least (numerical mean) | Copy loss, at most (ray replay, rounded up) |
|---:|---:|---:|---:|
| 5 | .01765 | .00488 | .01305 |
| 6 | .01990 | .01112 | .01460 |
| 8 | .03674 | .01019 | .01676 |
| 12 | .09424 | .02824 | .08219 |
| 16 | .10059 | .06082 | .09520 |
| 32 | .30782 | .16027 | .29863 |

Before display rounding, the three columns sum to the width by Statement 1. The middle and right columns trade off: a better minimizing ray raises the lower estimate of the field mismatch and lowers the upper bound on the relaxation error. They are **not** two independent measurements of the exact loss. For rank 16 the same fitted field and polynomial at native order four give 2.94501; at order five they give 3.06692. This demonstrates about .122 bit of actual copy-order gain before the check allowances. These are about $10^{-7}$ bit at degree four and respectively .000665 and .001164 bit at degree eight on ranks five and six. At ranks 12 and 16 the fourth-degree atom loss already exceeds the gold budget. Degree six fits better, but its native sides are 12,376 and 54,264. At rank 32 the cubic barely fits the silver budget at the atoms. The measured field mismatch alone prevents that particular polynomial and field from reaching silver even with exact pure pricing. The native quartic side is 52,360. At rank 64 the *optimal* quadratic atom loss .52909 exceeds silver; the cubic native side is 45,760 and quartic side 766,480. The check of the elevated quadratic at that last side does not build the native quartic cost. These are simultaneous polynomial, relaxation and storage limitations; their relative contributions vary with the field. [Trial rays and loss diagnostics](../runs/al-copies/probes.json) · [Atom losses](../runs/al-copies/quadrature.json)

## What raising the copy number changes

::: {.statement title="1. Three separate losses and an instance-dependent finite-copy estimate"}

Fix a pure minorant $p\le f$ which is the expectation of a Hermitian operator $K_k$ on $z^{\otimes k}$, and a field $W$. Write $A_k=K_k-W^{(k)}$ for subtraction of the mean one-body field, $A_N$ for its lift to $\operatorname{Sym}^N V$, $\lambda_N=\lambda_{\min}A_N$ and $e_p=\min_z[p(z)-y_W(z)]$. Then $\lambda_N\uparrow e_p$ and, for $N>k$, the following decomposition is exact for any input preparation:
$$U-\operatorname{tr}W\rho-\lambda_N
=\mathbb E(f-p)+\mathbb E[p-y_W-e_p]+(e_p-\lambda_N).$$
The second term measures the mismatch between the law and the global minimizing rays of the chosen field. A poor field can dominate even when the polynomial is accurate and the copy order is large.

If $A_k=R_k+B^{(k)}+aI$, with $R_k$ Hermitian, then
$$0\le e_p-\lambda_N\le \tfrac12\operatorname{osc}(R_k)\,\varepsilon_{k,N},\quad
\varepsilon_{k,N}=\min\{2,\ 2k(k-1)(r-1)/(N+r-1)+4rk(k-1)/(N-1)\}.$$
The reviewed sharper last-particle estimate also permits taking the minimum with $(2+\sqrt2)(r-1)k/N$ for every $k\le N$. For $k=2$ also take $\varepsilon_{2,N}\le\sqrt{r-1}/(N-1)$. Here $\operatorname{osc}$ is largest minus smallest eigenvalue. One may minimize the right side over the one-body part $B$ of the actual instance.
:::

::: proof

::: {.step #ac1a}
Compress $K_k\otimes I$ to the symmetric $N$-particle subspace. This preserves condensate expectations, positive semidefiniteness and constants. Consequently every increment of $N$ increases the spectral floor and every pure ray gives an upper bound on it. Adding and subtracting the mean polynomial and its pure price gives the identity.
:::

::: {.step .qed}
For a normalized lowest eigenstate use the law of [bo-lastparticle]{.node}, Statement 1. Its one-body density is exactly that of this eigenstate and its $k$th moment differs from the $k$-body marginal by at most $\varepsilon_{k,N}$ in full trace norm. For the linear-in-$k$ refinement apply [the sharper last-particle statement](bo-lastparticle-sharp.tex), Statement 4, to the same law. For $k=2$ one may instead choose the fixed-mean law supplied by [bo-twobody]{.node}, Statement 1. The scalar and one-body terms therefore cancel, and the difference of the mean slack and $\lambda_N$ is bounded by the trace norm times the operator norm of $R_k$ minus its spectral midpoint. The true minimum is at most that mean. This gives convergence, including for polynomial costs of either sign.
:::
:::

At every winning level in the opening frontier table the a priori trace-distance bound is the trivial value $2$. The numerical loss estimates there instead use Statement 1’s identity and a validated pure-ray replay. The sharp fragment used above was [accepted separately](../reviews/bo-lastparticle-sharp.md).

**How contacts enter.** If the polynomial slack rises by at least $m>0$ outside a set $C$ of contact neighborhoods, the very same law puts mass at most $\operatorname{osc}(R_k)\varepsilon_{k,N}/(2m)$ outside $C$. If on $C$ the rise is at least $h\,\operatorname{dist}(z,\mathcal Z)^2/2$ from the minimizing set $\mathcal Z$, the contribution to its mean squared distance on $C$ is at most $\operatorname{osc}(R_k)\varepsilon_{k,N}/h$. Both follow by integrating the nonnegative excess. These are concentration statements for the rounded law. They do not identify the ground vector with an atom's square. Use the slack of the actual polynomial and field, not the Hessian of a different pure cost.

::: {.statement title="2. Positive curvature and a separated contact set still permit an inverse-copy gap"}

On a qubit let $W=0$ and $p(z)=y_X(z)^2+a y_Y(z)^2$, $0<a<1$, using Pauli matrices. The two poles minimize the cost, the Hessian is positive there, and every closed set excluding their neighborhoods has a positive margin. Nevertheless $e_p-\lambda_N\ge 2(1-a)^2/[(6+2a)N]$ for every $N\ge2$.
:::

::: proof

The Bloch-sphere formula gives the contacts and the quadratic growth directly. In the occupation basis compress the lift to the rays with zero and two ones. The diagonal is $0,b$, $b=4(1+a)(N-2)/[N(N-1)]$, and the off-diagonal entry is $v=(1-a)\sqrt{2/[N(N-1)]}$. These follow by flipping a pair; opposite bits contribute the diagonal term and two identical bits the off-diagonal term. The negative eigenvalue has magnitude $v^2/(\sqrt{b^2/4+v^2}+b/2)\ge v^2/(b+|v|)$. Use $b\le4(1+a)/N$ and $|v|\le2(1-a)/N$. This refines the inverse-order obstruction of [bo-gap]{.node} to two isolated nondegenerate contacts.
:::


## Choosing the polynomial and its field

::: {.statement title="3. The best even-degree minorant on a supplied ensemble is a quadrature rule"}

Let $\mu=\sum_i p_i\sum_a\delta_{s_{ia}}$ be the count measure of Schmidt **probabilities** of an ensemble, weighted by its atom probabilities. The measure $x\,d\mu$ has mass one. Suppose there are at least $j$ distinct positive spectral values. This is the Gauss–Radau rule for $\mu$ with the fixed node zero. Take the $j$ Gaussian quadrature nodes for $x\,d\mu$ and interpolate $\phi(x)=-x\log_2x$ in value and derivative at them and in value at zero. Among **all** degree-at-most-$2j$ polynomials below $\phi$ on $[0,1]$, this polynomial has smallest integrated loss. With at most $j$ positive values, interpolate at the distinct values themselves and the loss is zero. This statement concerns the specified ensemble. The least eigenvalue after lifting also depends on off-ensemble rays.
:::

::: proof

1. On the polynomials of degree less than $j$ use the inner product of $x\,d\mu$. The monic orthogonal polynomial of degree $j$ has $j$ distinct roots in the positive spectral interval (including its endpoints in the discrete exact-support case): if it changed sign fewer times, multiplying by its lower-degree sign-change polynomial would give a nonzero integral with fixed sign. For exactly $j$ support points use the product over them. Dividing by the monic polynomial shows that integration against $x\,d\mu$ equals interpolation at those roots for every polynomial through degree $2j-1$. The weights are positive: integrate the squares of the cardinal Lagrange polynomials. Multiplication by $x$ compressed to degrees below $j$ has these roots as eigenvalues, by the orthogonal polynomial recurrence or by evaluation in the quadrature inner product. The implementation uses reorthogonalized multiplication by the diagonal of spectral values.
2. For any polynomial $q$ of degree at most $2j$, apply that rule to $(q(x)-q(0))/x$. This gives a rule for $\mu$ with the same positive nodes, weights divided by their nodes, and an additional weight at zero. The zero weight is nonnegative: it is the integral of the square of the cardinal polynomial equal to one at zero and zero at all positive nodes. Every minorant has quadrature value at most the quadrature sum of $\phi$. Our interpolant attains it. It is a global minorant by the repeated-root remainder $x\prod_i(x-t_i)^2\phi^{(2j+1)}(\xi)/(2j+1)!\ge0$, with a positive shift of the logarithm and a limit at zero.
:::

**Weak entanglement and safeguards.** For $x>0$ the pointwise loss has the exact representation
$$\phi(x)-p(x)=\frac{x}{\ln2}\prod_i(x-t_i)^2
 \int_0^\infty\frac{ds}{(x+s)\prod_i(t_i+s)^2}.$$
Interpolate $1/(s+x)$ at the doubled nodes: multiplying the error by $s+x$ gives a polynomial proportional to $\prod(x-t_i)^2$, with proportionality determined at $x=-s$. Integrate the resolvent identity for $-\ln x$ and multiply by $x$. This explains both the small error *at* clustered probabilities and the very large loss at an unrepresented spectral scale. Infinite slope at zero does not prevent zero loss on a spectrum with few distinct positive weights.

Mix the spectral design with a guard measure containing other relevant scales, for instance the measured spectra of low-price trial rays. Both measures here can be normalized by their total count before mixing. If $p_\alpha$ minimizes $(1-\alpha)\ell_\mu+\alpha\ell_\nu$, positivity gives $\ell_\mu(p_\alpha)\le\ell_\mu(p_0)+\alpha\ell_\nu(p_0)/(1-\alpha)$. For a Gaussian rule implemented on the mass-weighted distributions $x\,d\mu$, the analogous statement uses the loss for $-\log_2x$ there. Every choice still requires global pricing. On a validated small spectral interval $[0,b]$, the chord $-x\log_2b$ has loss at most $b/(e\ln2)$. Chords on $[a,b]$, $a>0$, lose at most $(b-a)^2/(8a\ln2)$ by the second derivative. Geometric bins can therefore handle a diffuse tail without fitting a high monomial degree over $[0,1]$; the bin memberships themselves must be enforced during pricing. Retaining the largest weight and applying an entropy minorant after normalizing the tail is another option (al-lower, Statement 9 and its tail example). Neither piecewise construction automatically gives a low-order global lift. [Quadrature and stress tests](../src/al-copies/nodes.py)

::: {.statement title="4. Refit the multiplier against the lifted cost"}

At a fixed order $N$ and fixed Hermitian cost operator $K$, the best field lower bound equals the finite semidefinite program
$$\sup_{W=W^\dagger}\{\operatorname{tr}W\rho+\lambda_{\min}(K-W^{(N)})\}
=\min_{\Gamma\succeq0,\ \operatorname{tr}\Gamma=1,\ \Gamma^{(1)}=\rho}\operatorname{tr}K\Gamma.$$
For a full-rank input on its support this supremum is attained, up to a scalar gauge. Every unit ground vector $u$ gives a supergradient $\rho-\gamma_u^{(1)}$. This is the dual master with columns supplied by *bosonic states*; the original ensemble field need not solve it.
:::

::: proof

For each unit vector $u$, its objective is an affine function with that slope. Taking their pointwise minimum gives concavity and the supergradient at any active vector. Eliminating the trace multiplier in the semidefinite dual gives the stated eigenvalue. For strict feasibility, choose sufficiently small $\delta>0$ so that $\rho-\delta I/r\succeq0$. The normalized symmetric identity has first marginal $I/r$ by unitary invariance. Mix it with condensates of an eigenensemble of the normalized remainder. The result is strictly positive on the symmetric space with exactly the required marginal, so finite-dimensional SDP duality gives equality and a multiplier. Adding a scalar identity to $W$ cancels between the two terms.
:::

The reference stores trial affine cuts and maximizes their lower envelope with a quadratic penalty on the change of field. Explicitly, with intercepts $a_i$, slopes $G_i$ and proximal center $B$, the trial step is $B+s\sum_i v_iG_i$, where the simplex weights minimize $\sum v_i(a_i+\langle G_i,B\rangle)+s\|\sum v_iG_i\|_F^2/2$. This follows by eliminating the field from the finite quadratic problem. A trial Rayleigh cut always gives an **upper** model for the concave dual. Only a fresh spectral lower check accepts a field. In the occupation basis the marginal is computed by deleting one particle, with coefficients $\sqrt{(\beta_i+1)/N}$. The change across the nearly isometric input basis need only cost $3\sqrt d\,\|\Delta V\|$ for the ambient entropy on $\|A\|_F\le1.01$: its gradient singular values are $-2s(\ln s^2+1)/\ln2$, whose absolute values on that interval are below three by differentiation. Both this and the earlier larger allowance are negligible on the reported well-conditioned supports. [Field optimization](../src/al-copies/refit.py)


## Checking large operators without storing them

::: {.statement title="5. A checked complement plus the image of a low-rank correction"}

Let $J:\operatorname{Sym}^N V\to\operatorname{Sym}^k V\otimes\operatorname{Sym}^{N-k}V$ be the isometric split, and suppose the native operator satisfies $A_k+ZZ^\dagger\succeq tI$. For any number of columns of $Z$,
$$A_N\succeq(t-c_N)I,\qquad
c_N=\|(Z^\dagger\otimes I)JJ^\dagger(Z\otimes I)\|.$$
The correction Gram matrix has side $\operatorname{cols}(Z)\binom{r+N-k-1}{N-k}$. Independently, $t-\sup_z\|Z^\dagger z^{\otimes k}\|^2$ is a pure price floor. A pure floor need not bound the finite-copy spectrum. Either suffices to bound the roof.
:::

::: proof

1. Compression by $J$ is positive and unital, so $A_N\succeq tI-TT^\dagger$ where $T=J^\dagger(Z\otimes I)$. The nonzero spectra of $TT^\dagger$ and $T^\dagger T$ coincide by singular-value decomposition. The split embeds the $N$ particles in the tensor product of the first $k$ and the remaining $N-k$ symmetric slots. Taking condensate expectations gives the second claim. The first premise verifies **all** directions outside the proposed correction; even an inaccurate trial low eigenspace is safe.
2. With occupation weight $w_\alpha=\sqrt{|\alpha|!/\prod_i\alpha_i!}$ the split coefficient at $\alpha=\beta+\gamma$, $|\beta|=k$, equals $w_\beta w_\gamma/w_\alpha$ by counting strings. Hence $T_{\alpha,(\gamma,a)}=(w_\beta w_\gamma/w_\alpha)Z_{\beta a}$ for this unique $\beta$, otherwise zero. This builds a sparse rectangular matrix. The same split applies $A_N$ to a vector by gathering each spectator $\gamma$, multiplying by $A_k$, and scattering back. It costs $O(D_{N-k}D_k^2)$ arithmetic with $D_j=\binom{r+j-1}{j}$, plus indexing, and avoids a $D_N^2$ matrix. For the Gram replay the computed weights and Gram receive a Frobenius allowance $\gamma_{16D_N+128N}(2\|T\|_F)^2$ with outward norm evaluation; for one native multiplication the dot length is $D_k$ and each final sum has at most $\binom Nk$ terms.
:::

**How the spectral check works.** The approximate low eigenvectors suggest the columns of $Z$, with weights from clipping low native eigenvalues at a trial threshold. To check a claimed small-matrix floor, propose $s$ just below a trial Ritz minimum and factor the shifted matrix. For any proposed triangular $L$, including one returned by a floating-point Cholesky routine,
$$\lambda_{\min}(A)\ge s-\|A-sI-LL^\dagger\|_{\rm op}.$$
Compute the residual in row strips and bound its Frobenius norm plus arithmetic and operator-construction errors. Back off the shift if factorization fails. A Ritz value or a small Ritz residual alone does not enclose the lowest eigenvalue. The native powers are collected from the coefficients of the alternating product of the support amplitude and its adjoint as in al-lower, Statement 16. In one output Gram entry at order $k$, each bra and ket occupation is partitioned into two prescribed sizes in at most $\binom{k}{\lfloor k/2\rfloor}$ ways each. Thus the accumulation length is bounded by the **square of this binomial**, independent of $r$. The code precomputes the occupation-sum index using two short tables and accumulates complex products in blocks. [Native contractions and residual check](../src/al-copies/operators.py) · [Compressed correction](../src/al-copies/compress.py) · [Large matrix–vector application](../src/al-copies/matrix_free.py)

::: {.statement title="6. Positive tests on copies, with a cheap partial-transpose norm"}

For even $k$, split its symmetric slots equally and reshape each column of $Z$ into a symmetric matrix $C_j$ of side $D_{k/2}$. Put $Q=ZZ^\dagger$ in this split and transpose its second block of slots, denoting the result by $Q^\Gamma$. Any $c\ge\lambda_{\max}(Q^\Gamma)$ bounds the overlap of $Q$ with every condensate. It suffices to find *one* positive definite matrix $X$ such that
$$\Psi(X)=\sum_j C_j X^T C_j^\dagger\preceq cX.$$
The smallest such bound in the limiting sense is $\lambda_{\max}(Q^\Gamma)$. Thus a $D_{k/2}^2$-dimensional partial-transpose spectral check can use matrices of side $D_{k/2}$. At $k=2$ there is a separate finite-$N$ star bound. Define $B_{(a,u),(b,v)}=\sum_i\overline{C_{a,iv}}\,C_{b,iu}$. Then
$$\|Q_N\|\le\frac{\|Q\|+(N-2)\|B\|}{N-1}.$$
:::

::: proof

1. A pure tensor across the split remains a positive projector when one half is transposed, so its overlap with $Q$ is at most the top eigenvalue of $Q^\Gamma$. Subtracting $cI-Q$ from a native price operator is consequently valid for the pure price (the subtracted form is nonnegative on condensates). The vectorization of $Q^\Gamma$ acts on a matrix $Y$ as $\sum C_jY^T\bar C_j=\Psi(Y)$ since the $C_j$ are symmetric. This is a Hermiticity-preserving positive linear map and its matrix is Hermitian. If $-X\preceq Y\preceq X$, positivity puts $\Psi(Y)$ between $-cX$ and $cX$. Every Hermitian eigenmatrix, after rescaling, belongs to this order interval, the set of Hermitian matrices bounded below by $-X$ and above by $X$ in positive-semidefinite order. Real and imaginary Hermitian parts supply eigenmatrices for any eigenvalue. Thus the order test bounds the spectral radius. The spectral radius equals the largest eigenvalue: decompose a Hermitian eigenmatrix for an extreme negative eigenvalue as $Y=P-M$, $P,M\succeq0$, $PM=0$. Positivity gives $|\langle Y,\Psi(Y)\rangle|\le\langle P+M,\Psi(P+M)\rangle$ with the same Frobenius norm. Conversely for $b$ above the radius, $X=\sum_{n\ge0}b^{-n}\Psi^n(I)\succeq I$ converges and satisfies $\Psi(X)\preceq bX$. Only the one-sided test is needed in code.
2. On distinguishable particles consider the star of pairs $(1,j)$ for $j=2,\ldots,N$. Write the operator on each pair as $T_jT_j^\dagger$ by inserting $Z$ there with identities on the other slots. The Gram of the concatenated maps has diagonal block norm $\|Q\|$ and off-diagonal block norm $\|B\|$: contracting the shared index gives exactly the matrix in the statement, tensored with a spectator identity up to permutations. Cauchy–Schwarz on the list of block norms bounds its largest eigenvalue by $\|Q\|+(N-2)\|B\|$. On symmetric vectors every pair has the same expectation. Divide by $N-1$. Alternative finite bounds are $\|Q\|$ and $c+\operatorname{osc}(Q)\varepsilon_{k,N}/2$ by Statement 1. Take the smallest valid bound.
:::

For a single correction the largest squared Schmidt coefficient across any copy split bounds its condensate overlap. For a symmetric pair with Takagi singular amplitudes bounded by $s$, a finite-$N$ improvement is $\|Q_N\|\le s^2(N-\ell)(N+\ell+r-2)/[N(N-1)]$, $\ell=N\bmod2$. In the Takagi basis of a complex symmetric matrix $C=U\operatorname{diag}(s)U^T$, whose nonnegative entries $s$ are its singular values, the pair annihilator is $\sum_i s_i a_i^2$; entrywise comparison with $sB$, $B=\sum a_i^2$, bounds its norm. On number $n$ the commutator $[B,B^\dagger]=4n+2r$ gives the top eigenvalue of $B^\dagger B$ recursively from number $n-2$, starting at zero for $n=0,1$. Summation gives $(n-\ell)(n+\ell+r-2)$. The copy normalization is $N(N-1)$. For a general spectral band the collective positive-map check can be considerably sharper than summing its individual product maxima. The reference measures both. [Single-vector and band cuts](../src/al-copies/cuts.py) · [Positive-map and star replay](../src/al-copies/ppt.py)

**Exact structure that can reduce the work.** If the state and the priced symbol are invariant under a compact unitary group on the support, average any field under the group. For an invariant pure cost one can first average its polynomial minorant to obtain an invariant minorant. Concavity and invariance of the objective preserve or improve its value. The lifted operator then splits as $\bigoplus_\nu I_{d_\nu}\otimes H_\nu$ on irreducible representations with multiplicities; its least eigenvalue is the least across *all* multiplicity blocks. This follows by commuting with the representation and Schur's lemma. For occupation-diagonal costs and fields, all occupations can be priced by their scalar diagonal entries. Conversely any exact preparation of a rank-$r$ state spans all $r$ one-body modes: a vector orthogonal to its atoms has zero density expectation. The span of proposed atoms' powers may omit low many-body eigenvectors (the two-pole example above already does). Neither discarding that complement nor keeping only the invariant irreducible sector is generally valid. Factored low-Schmidt-rank support matrices accelerate the alternating matrix products; if their local row and column spaces also have small common dimensions, local isometries compress them exactly. Individual low Schmidt ranks alone impose no such bound on a superposition, as the span of $|ii\rangle$ shows.


## Beyond formation

::: {.statement title="7. Any verified symbol minorant works; trace functions admit a sign test"}

On unit rays of a fixed support, any polynomial in $z,\bar z$ invariant under a common phase can be homogenized using $\|z\|^2=1$ and represented on a symmetric power. For a cost $f$ with a verified minorant given by such a symbol, Statements 1, 4 and 5 give lower fields for $R_f$. For $f=\sum_a h(s_a)$ with Schmidt probabilities $s_a$, $h(0)=0$, use the degree-$2j$ Hermite interpolant with a zero at zero and interior double nodes when $h^{(2j+1)}\ge0$. This sign is sufficient. The opposite sign gives a majorant. It suffices that $h$ is continuous at zero and smooth inside, with the sign holding there.
:::

::: proof

Average monomials over the common phase; only equal degrees in $z$ and $\bar z$ survive. Multiply lower degrees by powers of $\|z\|^2$ to obtain a common bidegree $(k,k)$. Their coefficients give the occupation-basis operator, Hermitian for a real symbol. Its condensate values are the desired polynomial; averaging the minorant proves the dual inequality for any cost. The confluent interpolation remainder argument of Statement 3 applies verbatim to $h$, first interpolating at a small positive left endpoint and then passing to zero. For a polynomial trace cost at or below the chosen degree the representation is exact and one may use its coefficients directly, independent of derivative signs. The copy relaxation may still have error.
:::

| Pure cost | Valid scalar comparison |
|---|---|
| Formation | $h(x)=-x\log_2x$ satisfies the odd-derivative test at all orders. |
| Tsallis $T_\alpha=(1-\sum p^\alpha)/(\alpha-1)$, $\alpha>0,\alpha\ne1$ | Take $h(x)=(x-x^\alpha)/(\alpha-1)$. For $m=2j+1$, $h^{(m)}=-\alpha(\alpha-2)\cdots(\alpha-m+1)x^{\alpha-m}$. It is nonnegative for $0<\alpha<2$. Beyond two use the sign at the actual degree, or represent integer orders exactly. $T_2=1-\operatorname{tr}\sigma^2$ is exact on two copies. |
| Rényi $H_\alpha=(1-\alpha)^{-1}\log_2 M$, $M=\sum p^\alpha$ | For $\alpha>1$ the outer function is convex decreasing. An affine tangent at $M_0>0$ evaluated at a polynomial **upper** bound on $M$ is a lower bound. For $0<\alpha<1$ the outer function is increasing concave; its chord on $[1,d^{1-\alpha}]$ evaluated at a polynomial **lower** bound is valid. Interpolation of $x^\alpha$ supplies the appropriate sign when its derivative test holds. Simply interpolating the logarithm of the sum term by term would change the cost. |
| Powers of I-concurrence $C^b=[2(1-\operatorname{tr}\sigma^2)]^{b/2}$, $b>0$ | Use an affine tangent of the increasing convex outer function for $b\ge2$ or a lower chord on $[0,2(1-1/d)]$ for $0<b<2$. Even integer $b$ gives an exact polynomial of degree $b$ in the probabilities after homogenization. For example $C^2=2T_2$. |

More generally for continuous phase-invariant $f$ there is an existence construction. Let $D_k=\dim\operatorname{Sym}^k V$ and take $T_k=D_k\int f(w)P_w^{\otimes k}\,d\nu(w)$ for uniform projective measure. At $z$ its symbol averages $f(w)$ with density $D_k|\langle w,z\rangle|^{2k}$. The first two beta integrals of $|\langle w,z\rangle|^2$ give mean squared sine distance $(r-1)/(k+r)$ (the uniform law has density $(r-1)(1-t)^{r-2}$ for $r>1$). Thus for a nondecreasing concave distance modulus $\omega$, subtract $\omega(\sqrt{(r-1)/(k+r)})I$ to obtain a uniform minorant with loss at most twice that number by Jensen. The rank-one support case is immediate. One must still compute or enclose the integral, then increase $N$ for its spectral relaxation. There is also a single-order uniform roof estimate, [bo-toeplitz]{.node}, Statements 1–2. Let $\theta=(r-1)/(N+r-1)$ and $a=\omega(\sqrt{(r-1)/(N+r)})$. Minimize the expectation of $T_N-aI$ over symmetric states of marginal $\rho$. Its shortfall below the roof is at most $a+\omega(\sqrt\theta)+\theta\operatorname{osc}f$. Indeed the last-particle construction produces an exact-mean output ray $w$ coupled to a measured ray $z$ with mean squared sine distance $\theta$. The $N$-particle Husimi law is obtained from their joint law by weighting by $|\langle w,z\rangle|^2/(1-\theta)$ and keeping $z$, by contraction of the last slot. Thus the original $z$ law is a mixture of this Husimi law with weight $1-\theta$ and a remainder of weight $\theta$. Jensen controls the $w$-to-$z$ change by $\omega(\sqrt\theta)$ and replacing the law costs at most $\theta\operatorname{osc}f$. Adding the shift $a$ proves the bound. Existence of this universal comparison does not price the high-dimensional integral cheaply.

On the same $d=20,r=5$ input as the entropy benchmark, the unscaled Tsallis-2 roof has validated interval **$[0.88662,0.89084]$**. Its scalar approximation loss is identically zero. We fitted its own field, used six copies, and evaluated its homogeneous cost on the saved coisometry, a matrix with orthonormal rows. A 311-start price search on this field gave at most 0.887596 for its ideal lower end. This places at most about .00098 of the .00422 width in the six-copy relaxation plus arithmetic, with the balance in the field fit. [Independent probe](../reviews/al-copies-G.md) [Cost-parameterized reference](../src/al-copies/general_costs.py) · [Run record](../runs/al-copies/other-cost.json)

## Dominant support and full-rank noise

::: {.statement title="8. What a low-rank piece certifies on the original input"}

Let $P$ be any projector with input mass $1-t>0$, and let $L$ be a lower bound on the roof of the normalized compression $P\rho P/(1-t)$. If the homogeneous pure cost $\Phi(v)=\|v\|^2 f(v/\|v\|)$ has a joint modulus $|\sum\Phi(x_i)-\sum\Phi(y_i)|\le C\|X-Y\|_F$ for coefficient matrices of Frobenius norm at most one, then $R_f(\rho)\ge(1-t)L-C\sqrt t$. For entropy use $C=4\sqrt d/(e\ln2)$. There is also a linear-in-$t$ extension when a common transverse gradient fits: suppose a field $W_P$ is feasible on $P$, meaning $y_{W_P}(x)\le f(x)$ for every unit $x$ in $P$, and $(I-P)b_x=C_0 x$ for every unit $x$ in $P$, where $b_x$ is the entropy amplitude gradient of al-lower, Statement 14 (the radial normalization term lies in $P$). Then a feasible full-space field has diagonal blocks $W_P,-MI$ and off-diagonal block $C_0$, with $M=\log_2d+4/\ln2+2\|C_0\|$. If $P$ is spectral for $\rho$, the cross term has zero trace. The transverse hypothesis always holds on a single ray by phase covariance. At higher rank the transverse entropy gradient need not be linear in the ray. No benchmark or implementation in this node invokes Statement 8’s conditional extension.
:::

::: proof

Project each weighted column of any preparation by $P$. The squared Frobenius displacement is exactly $t$, and the projected columns give a preparation of the compressed state after common normalization. This proves the first assertion without assuming a nonlocal projection is an allowed local operation. For the second, write $z=s x+\sqrt u\,y$ with $y\perp P$, $s=\sqrt{1-u}$. The amplitude supporting plane of al-lower, Statement 14, with global spectral radius one gives $f(z)\ge(2s-1)f(x)+2\sqrt u\,\operatorname{Re}\langle b_x,y\rangle-4(1-s)/\ln2$. Subtract the proposed field expectation. The on-support term is nonnegative except for $-(1-s)^2 f(x)$; the remaining cross term is at worst $-2(1-s)\sqrt u\|C_0\|$. Each of $(1-s)^2,1-s,(1-s)\sqrt u$ is at most $u$, proving feasibility. For $s=0$ use nonnegativity. A decomposition of $\rho$ into a dominant piece plus a tail alone gives an **upper** bound by convexity. A local projection with several outcomes instead supplies the probability-weighted lower bounds by monotonicity on average; on an invertible full-rank input a local projection to dimensions $a,b$ gives rank $ab$, so low-rank branches must really reduce local dimension.
:::

::: {.statement title="9. Sharp one-ray extension through a sorted Schmidt problem"}

Let $\rho_\epsilon=(1-\epsilon)|\psi\rangle\langle\psi|+\epsilon I/d^2$, and write $s_1\ge\cdots\ge s_d$ for the Schmidt *amplitudes* of $\psi$. For any descending $b_i>0$ put $\xi=\sum_i b_i|ii\rangle$ in its Schmidt axes. If
$$c\ge\max_{q\in\Delta_d}\left\{\left(\sum_i b_i\sqrt{q_i}\right)^2-H(q)\right\},$$
then $(1-\epsilon)(b\cdot s)^2+\epsilon\|b\|^2/d^2-c$ is a lower endpoint on the **full** state. Its dimension as a pricing calculation depends on $d$ and is independent of the ambient support rank. The conjugate can be upper bounded by a grid in only two scalar variables and coordinatewise concave tangents.
:::

::: proof

1. The singular-value trace inequality bounds the expectation of $|\xi\rangle\langle\xi|$ on a pure ray by $(\sum b_i\sqrt{q_i})^2$; alignment attains it. Thus the globally shifted rank-one field is feasible. Introduce $u\in[0,\|b\|]$ using $v^2=\max_u(2uv-u^2)$. For fixed $u>0$ maximize $\sum_i F_i(q_i)-u^2$ with $F_i(x)=2u b_i\sqrt x+x\log_2x$. A maximizing vector can be sorted in the order of $b$. Every component is positive: moving mass into a zero increases the square-root term to first order in the square root of the displacement. At an interior maximum $F'_i(q_i)$ is common. The second derivative switches from negative to positive at $q_i=(u b_i\ln2/2)^2$. Two strictly convex components would allow a mass exchange with positive second derivative. Moreover $u b_i/\sqrt{q_i}=\mu-\log_2q_i-1/\ln2$ is smallest at the largest $q_i$. Hence all coordinates except possibly the first lie on their concave branches.
2. Partition $q_1\in[1/d,1]$ into intervals. On each, majorize its square root by a tangent and $x\log_2x$ by a chord. For the other coordinates take any positive tangent point $a_i$ on the concave range $q_i\le h_i=\min(1,(ub_i\ln2/2)^2)$. For any multiplier $\lambda$ their upper contribution is
$$\lambda(1-q_1)+\sum_{i>1}\big[ub_i\sqrt{a_i}-a_i/\ln2+h_i(F'_i(a_i)-\lambda)_+\big].$$
The exceptional-coordinate bound is now affine and its maximum is at an endpoint. Slope matching is a proposal only. Between two $u$-grid points the objective for each fixed $q$ is a line minus $u^2$, so its excess over the interpolation of its endpoints is at most the squared spacing divided by four. Taking the maximum over $q$ preserves the bound. At $u=0$ the maximum is zero. This supplies a full-space price check; evaluating just the proposed Schmidt distribution would give the wrong side.
3. For the trial fields we chose $b_i\propto s_i(c_0-\log_2s_i^2)$ and sorted the entries, then compared several $c_0$. With normalization $\sqrt{H(s^2)+c_0}$ in the denominator the field has the correct tangent at the target when the entries are aligned in their original order. This proposes a field and asserts no global optimality.
:::

For an upper law, in Schmidt axes take the product with local entries $\sqrt{s_i}$ on both parties (unnormalized) and average under opposite diagonal phases. Its mean has the maximally correlated block $|s\rangle\langle s|$ and diagonal masses $s_i s_j$ at $|ij\rangle$, $i\ne j$. Thus up to $a=\min(1-\epsilon,\epsilon/(d^2s_1s_2))$ of the signal can be replaced by product preparations using only the available noise. The residual signal is pure and unused diagonal noise is product. More generally complete the diagonal $(s_i)$ by any off-diagonal entries $X_{ij}$. The same twirl gives masses $|X_{ij}|^2$ there. Use $a\le\epsilon/(d^2\max|X_{ij}|^2)$ and upper cost $(1-\epsilon-a)H(s^2)+a\Phi(X)$. Independent third-root phases per local coordinate suffice for both twirls: every exponent that occurs is between $-2$ and $2$, and equality modulo three is equality to zero for these exponents. At $d=20$ the recipe has $3^{20}=3,486,784,401$ equally costly phase labels per completed profile, plus the unused signal and the diagonal product remainder. Only one phase representative needs an entropy evaluation. The formulas use the actual Schmidt axes, which exist algebraically even when the binary factor was supplied in unrelated local bases. [Lower and product upper](../src/al-copies/noise.py) · [Completed-diagonal preparations](../src/al-copies/noise_upper.py)


## Cost of a good polynomial, before constructing its operator

All seven draws are $20\times20$. For rank $r$ the factor is the repository's complex Gaussian Wishart draw with seed $20281210+r$, normalized by its Frobenius norm. Each archived preparation uses $2r+1$ columns. The polar of the stored row frame gives an exact decomposition of the normalized binary input. The table gives measured losses in bits on that law, rounded to the nearest $0.0001$. Statement 3 identifies the best possible loss among polynomials of that degree below $-x\log_2 x$ on $[0,1]$. A price can use the larger class satisfying only $\sum_i p(s_i)\le H(s)$ for probability lists of length $d$. A different preparation can have a different obstruction. [Preparations](../runs/al-copies/atoms.json) · [Quadrature nodes and losses](../runs/al-copies/quadrature.json)

| Support rank | Degree 2 | Degree 4 | Degree 6 | Degree 8 |
|---:|---:|---:|---:|---:|
| 5 | .3033 | .0813 | .0330 | .0172 |
| 6 | .2980 | .0815 | .0344 | .0179 |
| 8 | .3133 | .0848 | .0356 | .0181 |
| 12 | .3197 | .0878 | .0368 | .0192 |
| 16 | .3360 | .0948 | .0404 | .0214 |
| 32 | .4006 | .1184 | .0530 | .0296 |
| 64 | .5291 | .1531 | .0699 | .0415 |

Degree four misses even relative gold on **every** law in this table. At rank 32 degree two misses relative silver before the field or the eigenvalue is computed. At rank 64 even degree six misses relative gold; its native side would already exceed a hundred million. Degree eight would pass the atom test there. For rank 5 the degree-eight nodes actually priced have measured loss .01765 against the optimum .0172; rank 6 gives .01990 against .0179. Different nodes can win at the spectral step.

**Weakly entangled stress test (numerical).** Give one Schmidt probability the value $1-t$ and the remaining 19 the values $it/190$, $1\le i\le19$. For degree eight a high-precision construction gives on-law losses $5.78\,10^{-5}$, $5.78\,10^{-7}$, $5.78\,10^{-9}$ at $t=.01,10^{-4},10^{-6}$. At $10^{-6}$ binary64 quadrature places the largest node a few ulps from the atom; even evaluating the resulting exact interpolant at 145-digit precision gives **10,035 bits** of loss. Snapping the node to the observed dominant probability restores the small on-law loss. The off-law test spectrum $(.4,.6/19,\ldots,.6/19)$ loses about $1.2\,10^{33}$ bits. With .001 mass on a 64-point Chebyshev grid in the $x\,d\mu$ design, the binary nodes at $t=10^{-6}$ give $1.74\,10^{-5}$ bits on the atom and .0217 bits on that other spectrum. At $t=.01,10^{-4},10^{-6}$ that guarded degree-eight design loses about **13.0, .0506, .0217 bits**, respectively, on the same off-law spectrum. Even the exact unguarded nodes give maximum coefficient magnitudes about $1.65\cdot10^{16},1.63\cdot10^{26},1.63\cdot10^{36}$. A good fit at the atoms can therefore give a vacuous matrix allowance even if every node is correctly placed. Replay the loss with higher precision before fitting the field, then try global and guarded node sets on trial pricing rays. A small on-law loss alone supplies no bound on the worst ray. [Stress test and implementation](../src/al-copies/nodes.py)

**Preflight before any elevation.** The budgeted entry point `pricing.py` tests the proposed nodes, a guarded version, and smaller degrees. Three tests can refuse a design. The polynomial's mean loss at the atoms, its loss on each atom and its loss on each of 16 low-price trial rays must not exceed the width budget; they need no copy matrix. Then the operator is built at its own degree, and the coefficient error computed during that assembly must not exceed a quarter of the budget. Nothing is forecast. An earlier version used a forecast that was $10^4$ to $10^8$ times too large at ranks 5 to 16 (review F, round 2). If every design is refused, the program evaluates the independent support bound from the largest Schmidt weight and the least possible entropy in the remaining tail.

A fourth test only warns. It evaluates the loss on synthetic spectra: those of a fixed set (largest probability .4, .75, .95, .99, .9999, the rest equal) that lie below the validated support ceiling, and five more with largest probability from .05 up to that ceiling. At ranks 5 to 12 the ceiling is below .4 and only the five remain. The warning says how many bits the polynomial alone loses there. It ignores the field, while an endpoint depends on the price $\sum_ip(s_i)-y_W(z)$, so a large loss there need not harm the endpoint. As a refusal this test had rejected every design in the next table.

The gate only chooses which polynomial is tried. The interpolant is a lower bound on the entropy for any distinct positive nodes, the full computed coefficient error is subtracted whatever its size, and the support-frame allowance uses the gradient of the entropy, not of the polynomial. An endpoint therefore has the same validation whether or not the gate passed, was refused or was skipped.

At budget .2 the gate accepts the table's own nodes at ranks 5 to 16 on the first attempt, each with a warning. At ranks 32 and 64 it refuses the quadratics, because they lose more than .2 bit at the atoms. The losses below are numerical, in bits.

| Rank, degree | Native coefficient error | Mean loss at the atoms | Largest loss, trial rays | Synthetic spectra (warning only) | Gate |
|:---|---:|---:|---:|---:|:---|
| 5, 8 | $6.7\cdot10^{-4}$ | .0177 | .0187 | 1.443 | accepts |
| 6, 8 | $1.2\cdot10^{-3}$ | .0199 | .0230 | 2.301 | accepts |
| 8, 6 | $2.6\cdot10^{-5}$ | .0367 | .0386 | 1.727 | accepts |
| 12, 4 | $4.5\cdot10^{-7}$ | .0942 | .1032 | 1.119 | accepts |
| 16, 4 | $1.1\cdot10^{-6}$ | .1006 | .1118 | 2.010 | accepts |
| 32, 2 | $2.0\cdot10^{-8}$ | .4006 | .4095 | 2.154 | refuses |
| 64, 2 | $5.7\cdot10^{-8}$ | .5291 | .5636 | 2.898 | refuses |

**What the default path reproduces.** It was run once on each input at budget .2. It gives three of the seven rows.

| Rank | Default path | Validated lower | Width | Row of the frontier table | Program that computes that row |
|---:|:---|---:|---:|:---|:---|
| 5 | degree 8, 12 copies | 3.46319 | .03558 | reproduced to 13 decimals | `pricing.py` |
| 6 | degree 8, 10 copies | 3.42789 | .04562 | reproduced to 13 decimals | `pricing.py` |
| 8 | degree 6, 8 copies | 3.35010 | .08225 | not reproduced (3.36864) | `stream.py`, refitted field |
| 12 | degree 4, 5 copies | 3.17775 | .20467 | reproduced to 14 decimals | `pricing.py` |
| 16 | degree 4, 4 copies | 2.92565 | .39788 | not reproduced (3.06692) | `stream.py`, refitted field, 5 copies |
| 32 | fallback support bound | .95967 | 2.18208 | not reproduced (2.37502) | `cubic.py` |
| 64 | fallback support bound | .48143 | 2.35074 | not reproduced (1.37979) | `ppt.py`, then `purity.py` |

The programs `stream.py`, `cubic.py`, `ppt.py` and `purity.py` do not contain the gate. At rank 8 the default path is silver, not gold: it uses the original field instead of the refitted one. At rank 16 it was run at four copies only and is not silver, because `pricing.py` stores the matrix densely and the side 15,504 at five copies does not fit the memory limit. [Tests of each design and the comparison](../runs/al-copies/gate.json) · [Default runs](../runs/al-copies/screened.json)

Geometric-bin chords are another option if the bins themselves are priced. With a dominant probability of .99 or higher the stress data already warrant routing away from unguarded degree eight. At .95–.98, test the design as above and offer the full-space fields in [al-noise](al-noise.md) when there is a known dominant density component. The largest Schmidt probability of an atom and the largest eigenvalue of the mixed input are different diagnostics. No universal crossover follows from either. [Preflight](../src/al-copies/safeguard.py) · [Budgeted pricing](../src/al-copies/pricing.py)

**An odd degree on a support with a spectral ceiling.** Suppose every Schmidt probability of $Vz$ is at most $B$. For a cubic, use simple nodes $0,B$ and an interior double node $u$. The fourth derivative of $-x\log_2x$ is negative and $x(x-B)(x-u)^2\le0$, so the interpolant is a global lower bound on this support. On an ensemble with a nonzero interior mass the best such node is $u=\int x^2(B-x)d\mu/\int x(B-x)d\mu$. Indeed, division by $x(x-B)(x-u)$ gives an exact three-node rule through degree three by the defining orthogonality. Its weights are nonnegative: integrate $(B-x)(x-u)^2$, $x(B-x)$ and $x(x-u)^2$ to isolate the three nodes. Equality at the nodes proves optimality among cubic minorants on $[0,B]$. One admissible ceiling is $\lambda_{\max}[(VV^\dagger)^{\Gamma_B}]$: the supremum of a squared Schmidt amplitude equals the supremum of $\langle ab|VV^\dagger|ab\rangle$ over local product rays, and partial transpose only conjugates the second factor in that expectation. This works also for the near-isometry used for the numerical polynomial. [Cubic pricing](../src/al-copies/cubic.py)

**A split into two support caps.** For a cap projector $P=|c\rangle\langle c|$, use the two closed regions $s(y_P-t)\le0$, $s=\pm1$. In each region price a separately fitted polynomial $p_s$ after **adding** $\mu_s s(y_P-t)$, $\mu_s\ge0$. This term is nonpositive on that region, so the resulting spectral floor is a valid child price there. Take the larger of that price and its inherited global floor, then the smaller across the two children. This proves validity even when the axis, split, nodes, multipliers and copy orders are chosen by a search. On the rank-8 and rank-12 laws, a degree-four split selected by its atom fit reduced the optimal measured atom loss from .0848 to .0837 and from .0878 to .0869. The accepted lower endpoints at $N=4$ stayed at 3.22915 and 3.09129. One child improved and the other retained the parent in each case. This small experiment supplies no evidence that one split extends the rank frontier. [Cap tests](../runs/al-copies/caps.json) · [Reproduction](../src/al-copies/caps.py)

## What the smaller calculations bought

At fixed polynomial and field, the gain from raising $N$ is attributable to the relaxation. This table gives the increase in checked lower endpoints from $N=8$ to 14 on all nine original degree-eight draws, in bits. On rank four the corresponding degree-four gains, from 4 to 14, were .09713, .04660, .03054 as $d$ increases; the degree-six gains were .04149, .02577, .01742. [Original records](../runs/al-lower/caps-moments.json)

| Local dimension | Rank 2 | Rank 3 | Rank 4 |
|---:|---:|---:|---:|
| 5 | .00584 | .01537 | .02058 |
| 10 | .01029 | .01221 | .01507 |
| 20 | .00231 | .00870 | .01298 |

The field can be refitted at the same $N$. On the original $d=10,r=4$ draw, at degree eight and $N=14$, the lower endpoint rose from 2.37704 to 2.39329 against $U=2.42409$ (rounded). The gain .01625 is about 35% of the original width and slightly exceeds the gain from raising $N$ from 8 to 14. At $d=20$ the fixed-level gains were .00536 at $(r,k,N)=(5,6,10)$, .01357 at $(8,4,6)$, .01912 at $(12,4,4)$ and .08940 at $(32,2,2)$. These are attained improvements; no run asserts convergence to the optimum over fields. [Checked before and after values](../runs/al-copies/refit.json)

At $(r,k)=(32,2)$ the uncorrected native lower endpoint was 1.73359. Summing individual Schmidt bounds for a low band raised the pure-price endpoint to 1.79475 and the collective partial-transpose test to 1.88240. The finite-$N=5$ star bound gave 1.87724 on a space of side 376,992. Direct order three gave 2.20258. At $(64,2)$ the corresponding numbers were .86005 native, .90571 individual, .95630 collective, and .93149 for the finite-$N=4$ star bound on side 766,480. The exact compressed Gram with one column at the latter size had side 2,080 and yielded .86151. Thus a validated spectral lower bound at these sides is affordable, but its strength depends on how much of the low band the small check can control. Keeping a previously validated smaller-order price costs nothing. Random-vector applications of the actual lifted operators at the two large sides took 4.23 and 13.05 seconds including setup; neither Rayleigh quotient was used as a lower endpoint. [Single-vector cuts](../runs/al-copies/cuts.json) · [Collective cuts](../runs/al-copies/ppt-bands.json) · [Compressed checks](../runs/al-copies/compressed.json) · [Matrix-free trials](../runs/al-copies/large-apply.json)

For closely spaced low eigenvalues, a second option is to factor the **entire lower triangle**, computing it a block column at a time from the previous order. For an occupation $\alpha$, deleting mode $i$ has coefficient $\sqrt{\alpha_i/N}$; this gives each requested block directly. Given a trial shift $t$, assemble its next block column, subtract previously factored column products, factor the diagonal tile, and solve triangular systems for the rest. The result is a literal binary matrix $L$. The code replays each tile column's final product against its computed Schur complement. Adding these residuals and the errors of the earlier dense products bounds $\|A_N-tI-LL^\dagger\|_F$. In the usual bounded-dot model the earlier products and their sums have entrywise errors bounded by $\gamma_{32D_N+256}(|L||L|^T+|A_N|+|t|I)$, where $\gamma_m=2m\,2^{-53}$; products of complex numbers, partial sums and the diagonal shift fit this count. Thus their joint Frobenius charge is bounded by the same factor times $\|L\|_F^2+\sqrt{D_N}(\|A_{N-1}\|_F+|t|+1)$. Assembly and the input operator error are charged separately. Subtract the total from $t$. The matrix–vector iteration only proposes $t$; an incorrect high proposal fails factorization or is covered by the residual. This reduces storage to roughly $8D_N^2$ bytes plus the native matrix and work strips, still cubic time. [Packed factor and replay](../src/al-copies/stream.py)

## Full-rank noisy pure draws

At $d=20$, seed 20281211, the pure signal has entropy about 3.52942 bits. The state supplied to each bound has **rank 400**. A sequential replay of all three noise levels, including the optional mixture search, took 41.6 seconds with one BLAS thread; collecting results and rendering the figure added 3.2 seconds. [Stage timings](../runs/al-copies/fullrank-timing.json) These intervals use Statement 9, its two-local-penalty extension below, and the completed-diagonal preparations. Endpoints in this table are rounded outward; its widths are computed from the unrounded endpoints and rounded up. Search selects a rank-one field and a finite twirled upper preparation. The lower check covers every Schmidt distribution, including arbitrary full-space deviations from the signal.

| White-noise weight | Validated lower | Validated prepared upper | Width at most | Class |
|---:|---:|---:|---:|:---|
| 1% | 3.48578 | 3.49240 | .00661 | absolute gold |
| 5% | 3.32589 | 3.34428 | .01838 | absolute gold |
| 20% | 2.74474 | 2.78884 | .04409 | absolute gold |

Keeping only the uncompleted product construction gave uppers 3.49363, 3.35046 and 2.81358. The completed law replaces more of the signal with moderately entangled preparations. A linear program also combined 94 proposed completions under the individual off-diagonal noise budgets; it retained a single profile at each noise level and did not improve the endpoint. For multiple completions $X_j$ the proof is the same: their nonnegative weights must sum to at most $1-\epsilon$ and each $\sum a_j|(X_j)_{uv}|^2$ to at most $\epsilon/d^2$ for $u\ne v$. The numerical optimizer proposes weights and the reference scales them downward before evaluating the upper cost. The general full-space bound also applies to a thermal or unstructured state: substitute the actual $\langle\xi|\rho|\xi\rangle$ for the white-noise expression and validate the same conjugate. These data cover one planted pure signal at three noise levels. They provide no close interval on the generic Wishart state of rank 400, for which [al-lower]{.node} reports $[0.03890592,0.73443095]$ bits after improving the original 1.12515-bit preparation. [Winning intervals and replay indices](../runs/al-copies/fullrank.json) · [Preparations](../runs/al-copies/white-noise.json) · [Mixture test](../runs/al-copies/mixed-upper.json)


## A local finite-copy bound from transverse matrix elements

::: {.statement title="10. A margin localizes the finite-copy error; vanishing pair coupling improves its order"}

For a unit ray $u$ let $J_{u,j}$ isometrically put $j$ particles from $u^\perp$ and $k-j$ particles from $u$ in the symmetric $k$-particle space (the normalized sum over placements). Put
$$B_j(u)=J_{u,j}^\dagger A_k u^{\otimes k},\qquad h(u)=p(u)-y_W(u)-e_p.$$
For a symmetric tensor $v$, let $\|v\|_*=\inf\sum|a_i|$ over $v=\sum a_i w_i^{\otimes j}$ with unit $w_i$. At $j=2$ this is the sum of Takagi singular values. Let $b_{N,2}=1/(N-1)$ and for $3\le j\le k$ put
$$b_{N,j}=\binom Nj^{-1}\inf_{s>0}(1+s^2)^{N/2}s^{-j},\qquad
D(u)=\sum_{j=2}^k\sqrt{\binom kj}\,b_{N,j}\|B_j(u)\|_*.$$
Then
$$0\le e_p-\lambda_N\le\max_u\{D(u)-h(u)\}.$$
If $\sup D<m$ and the slack has margin $m$ outside neighborhoods of its contacts, only the neighborhoods are needed in this maximum. Suppose there $h(u)\ge H\,\operatorname{dist}(u,\mathcal Z)^2/2$ and $\|B_2(u)\|_*\le L\,\operatorname{dist}(u,\mathcal Z)$. Then
$$e_p-\lambda_N\le \frac{\binom k2 L^2}{2H(N-1)^2}
 +\sum_{j=3}^k\sqrt{\binom kj}\,b_{N,j}\sup_{\mathrm{near}}\|B_j\|_*.$$
For fixed support and degree this is $O(N^{-3/2})$, and $O(N^{-2})$ for degree two. Positive curvature alone does not force the pair coupling to vanish, as Statement 2 shows. A scalar or a mean one-body term contributes nothing to $B_j$ for $j\ge2$.
:::

::: proof

Choose a normalized ground vector $\Psi$ and a ray $u$ maximizing $|\langle u^{\otimes N},\Psi\rangle|=c$. Condensates span the symmetric space by polarization, so $c>0$; choose the phase to make this overlap positive. Contract $\Psi/c$ with $N-j$ copies of $u$ and project the remaining slots onto $(u^\perp)^{\otimes j}$ to get $v_j$, the component with $j$ particles outside $u$ as seen from that ray. For unit $w\perp u$, the coefficient of degree $j$ in the complex line restriction $\langle(u+\bar t w)^{\otimes N},\Psi/c\rangle$ is $\binom Nj\langle w^{\otimes j},v_j\rangle$. The polynomial has modulus on the circle $|t|=s$ bounded by $(1+s^2)^{N/2}$. The Cauchy coefficient estimate on that circle gives the stated $b_{N,j}$ for $j\ge3$. At small $s$, choosing phases to maximize the linear and then the quadratic real coefficients gives $v_1=0$ and $|\langle w^{\otimes2},v_2\rangle|\le 1/(N-1)$. This last argument is the two-particle maximum-overlap estimate of [bo-twobody]{.node}, Statement 2. At $j<N$ the infimum is attained at $s^2=j/(N-j)$, so $b_{N,j}=O_j(N^{-j/2})$. At $j=N$ take the limit $s\to\infty$.

Evaluate the eigenvector equation against $u^{\otimes N}/c$. By symmetry the mean of all placements of $A_k$ equals the contribution of the first $k$ slots. The contraction onto those slots has $j$-excitation block $\sqrt{\binom kj}\,v_j$, because each choice of transverse slots has the same contraction. The zero block contributes $p(u)-y_W(u)$ and the first block vanishes. Each remaining inner product satisfies $|\langle B_j,v_j\rangle|\le b_{N,j}\|B_j\|_*$ by expansion into powers. This gives the first inequality and localizes the maximizing-overlap ray since $h(u)\le D(u)$. For the last bound maximize $\sqrt{\binom k2}Lx/(N-1)-Hx^2/2$ over $x\ge0$. This proof applies also to contact manifolds with transverse growth. To obtain a finite global upper estimate, the coherent resolution on $\operatorname{Sym}^j(u^\perp)$ and Cauchy–Schwarz give $\|B_j\|_*\le\sqrt{\dim\operatorname{Sym}^j(u^\perp)}\|B_j\|_2$. Computing sharp uniform coupling constants near contacts is a separate task; none were fitted and used as validated constants in the random benchmark.
:::


**A copy budget that can be used before running the eigensolver.** For the isolated-contact cost of Statement 2 write $n_i=\langle u,\sigma_i u\rangle$ and $t_i=\langle v,\sigma_i u\rangle$, $v\perp u$. In the spin frame with polar axis $n$, $t$ is a rotation of $(1,i,0)$ up to phase, so $\sum t_i^2=0$ and $|t_i|^2=1-n_i^2$. The pair coupling is $|t_X^2+a t_Y^2|=|(1-a)t_X^2-a t_Z^2|\le (1-a)+(2a-1)n_X^2+a n_Y^2\le (1-a)+h(u)$ for $0<a<1$, where $h=n_X^2+a n_Y^2$. Statement 10 therefore gives **$e_p-\lambda_N\le (1-a)/(N-1)$**. In particular $N=1+\lceil(1-a)/\epsilon\rceil$ suffices. For $a=1/100$ the comparison with the *exact first sufficient order* is:

| Tolerance | Planned copies | Exact minimum |
|---:|---:|---:|
| .05 | 21 | 19 |
| .01 | 100 | 84 |
| .001 | 991 | 813 |

To verify the minimum in integers, split by parity of the number $j$ of down spins. The tridiagonal blocks have diagonal $2(1+a)j(N-j)/[N(N-1)]$ and squared coupling from $j$ to $j+2$ equal to $(1-a)^2(j+1)(j+2)(N-j)(N-j-1)/[N(N-1)]^2$, by pair flips. Shift by $\epsilon I$, clear denominators and use the exact leading-minor recurrence $D_i=d_iD_{i-1}-b_i^2D_{i-2}$. Positive earlier minors and nonnegative last minor characterize positivity in each irreducible block by elimination; an earlier zero forces the next minor negative. Monotonicity in $N$ makes bisection exact. The three a-priori predictions are within 22% of the actual required count. This example has unit sphere dimension two and nonzero transverse curvature. For the random formation draws we have a-posteriori budgets in the loss table, and no equally sharp a-priori bound on the required order. [Exact count and previous-order failures](../runs/al-copies/copy-budget.json) · [Integer check](../src/al-copies/copy_budget.py)

**Retune a quadratic after the spectral check.** With one node $t$, the exact trace minorant on normalized states is $(1-\ln t)/\ln2-\operatorname{tr}(\sigma^2)/(t\ln2)$. Whatever finite-copy, product-overlap or field argument established a floor $l$ for its average, it established an upper bound $v=t(1-\ln t-l\ln2)$ on the average purity of **every** preparation of the same input. For each pure atom $S(\sigma)\ge-\log_2\operatorname{tr}\sigma^2$ by Jensen with weights its eigenvalues. Jensen again over the law gives $E_F\ge-\log_2\min(1,v)$. Equivalently, reuse the same purity proof and maximize $(1-\ln t')/\ln2-v/(t'\ln2)$ over $t'>0$: differentiation selects $t'=v$. Thus the node optimal at the atoms generally differs from the node optimal after a relaxation. The replay uses the actual rounded-down linear and quadratic coefficients and transfers the polynomial itself across the basis error, paying $(2.02|a|+4(1.01)^3|b|)\|\Delta V\|$ for $ax+bx^2$. This extra correction is needed because an entropy endpoint alone would not imply a purity bound. [Quadratic retuning](../src/al-copies/purity.py)


**Improvement from the probability constraint (proved).** Write $P=\sum_i p_i^2$. The polygon joining $(1/j,\log_2 j)$, $1\le j\le d$, is a lower bound on $H(p)$ at $P$. To prove each supporting line minimize $H(p)+bP$ with $b>0$. On a face, stationarity allows at most two positive entries of different sizes, because $-(1+\ln x)/\ln2+2bx$ decreases then increases. If there are two sizes, the smaller lies on the decreasing branch. It cannot occur twice at a minimum, by the second derivative in the direction exchanging those two coordinates. With $m$ equal large entries and one smaller entry $y\in[0,1/(m+1)]$, the second derivative along this curve is $2b(1+1/m)-1/[\ln(2)y(1-y)]$. It increases up to the endpoint, where the first derivative is zero. Thus the first derivative, initially positive, can only pass from positive to negative in the open interval; the minimum occurs at an endpoint. This leaves uniform laws on their support, including vertices. Choosing the slope between successive uniform laws proves the line, since $-\log_2 P$ is convex. The polygon is convex and decreasing, so Jensen over any preparation with mean purity at most $v$ gives the polygon evaluated at $v$. The validated rank-64 lower endpoint is 1.3797996786 bits (rounded down), up from 1.35185. This polygon is due to Harremoës and Topsøe (IEEE Trans. Inf. Theory 47, 2944 (2001); not read here), as reported by Rastegin (arXiv:2305.18005), text around Eqs. (23)–(25). Berry and Sanders (arXiv:quant-ph/0305059), Theorem 1 and §4, give the exact minimizers of the entropy at fixed purity. The proof above is included to keep the node self-contained. [Purity chord replay](../src/al-copies/purity.py)

**Two local penalties can also be priced.** In Schmidt axes put $C=\operatorname{diag}(c_i)$ and try $|\xi\rangle\langle\xi|-(C\otimes I+I\otimes C)/2$. Its excess over entropy has supremum
$$\max_{q\in\Delta_d}(b\cdot\sqrt q)^2-c\cdot q-H(q),$$
where the axis labels of $q$ now matter. Each local penalty is diagonal in its party’s own Schmidt basis of the signal. With subtracted excess $c_{\rm pen}$ the endpoint on a white-noise input is
$$(1-\epsilon)[(b\cdot s)^2-\sum_i c_i s_i^2]+\epsilon[\|b\|^2/d^2-\sum_i c_i/d]-c_{\rm pen}.$$
 To see equality, write an amplitude as $U\operatorname{diag}(\sqrt q)V^\dagger$, linearize the overlap square with $u\ge0$, and choose the global phase to maximize its real part. Apply $2\operatorname{Re}(U_{ij}\bar V_{ij})\le |U_{ij}|^2+|V_{ij}|^2$. The remaining expression, including the two local penalties, is an average of two linear assignment objectives with coefficients $2u b_i\sqrt{q_j}-c_i q_j$. The squared-modulus matrices are doubly stochastic, so a permutation attains their upper bound. Choosing both unitaries equal to this permutation realizes equality. The entropy is invariant under it. At a maximizer for fixed $u>0$ the derivatives of $F_i(x)-c_i x$ coincide. The possibly convex coordinate has largest $q_i2^{-c_i}$, since $ub_i/\sqrt{q_i}=\mu+c_i-\log_2q_i-1/\ln2$. If every coordinate is concave, choose any maximizing this same quantity. Its mass is at least $2^{c_i}/\sum_j2^{c_j}$. Thus one can enumerate the exceptional label and reuse exactly the two scalar grids of Statement 9 with the modified slopes. At $u=0$ the pure maximizer is a basis ray of minimum local penalty. This gives another globally checked full-space witness even when the candidate local shifts are obtained by fitting. For the 20% draw the scalar-shift field alone gave 2.66066. Trying a few local penalties gave 2.71062. To fit all entries, impose $(b\cdot\sqrt q)^2\le H(q)+c\cdot q$ on a growing finite trial set, linearize the positive quadratic reward in $b$, and penalize the field step. Local optimization proposes more trial Schmidt lists. Finally reprice the selected field over the full simplex with the scalar enclosure, subtracting its checked excess. The trained field gave 2.73984 at $181\times160$. Replaying the same field at $181\times640$ reduced the excess from about .014612 to at most .009710 and raised the lower end to 2.74474. [Fine-grid replay](../runs/al-copies/noise-refined.json) Fitting used the 20% instance; the same field improves the 5% draw. The result requires neither an assumption that all violating spectra were found nor an exact solution of the field fit. [Local-penalty replay](../src/al-copies/local_noise.py) · [Field exchange](../src/al-copies/noise_fit.py) · [Replayed witnesses](../runs/al-copies/noise-fit.json)


## Reproduction and numerical contract

The factor, field and row frame in a record denote their literal binary values. The physical density is normalized exactly, and the exact support basis and row coisometry are defined by polar decomposition as in [al-lower]{.node}, Statements 13–16. Verifying a proposed frame bounds the homogeneous cost of a genuine preparation. A stored lower field is Hermitian by construction. The price includes the support-frame displacement, coefficient rounding, operator accumulation and final matrix inequality. Reported enclosures use the repository's binary64 bounded-dot-product model, finite nonoverflowing normal-scale inputs, and outward scalar intervals for the interpolation coefficients. Library eigensolves, SVDs, numerical node selection and field searches are proposals. Matrix assembly and factor residuals are checked independently of their stopping flags. For the scalar conjugate replay the square roots, ratios, tangents, mass cutoffs and sums are rounded in binary64. The computed slope is increased by $5\cdot10^{-12}(1+|ub_i/\sqrt{s_i}|+|\log_2s_i|+|\mu+c_i|)$: this covers the log-series error of $10^{-12}(1+|\log_2s_i|)$ and the elementary rounded operations on the accepted $s_i\ge10^{-20}$. The tangent intercept cancels the logarithm; the potentially large ratio in the slope is multiplied by its cutoff. In the tangent formula its product with that cutoff can also be bounded by a multiple of $1+|\mu+c_i|+|\log_2s_i|$ for the proposed roots, or checked directly from the actual scalar terms. The final per-sample guard dominates the accumulated $d$ intercepts, endpoint evaluations and dot-product errors under the stated model; the implementation checks the scale of these terms before accepting it. Atom losses are numerical diagnostics. A value from local minimization can upper-bound the true pure price after a ray replay; it cannot replace the lower check. [Data inputs](../src/al-copies/frontier.py) · [Native pricing](../src/al-copies/pricing.py) · [Ray replay](../src/al-copies/probes.py)

Run one command at a time from the repository root with the prefix
`bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python`.
The stored preparations remove the need to rerun the primal search. To regenerate them, pass `src/al-copies/frontier.py` first. The exact stages used are:

| Output | Arguments following the prefix |
|---|---|
| Optimal atom losses and stress tests | `src/al-copies/nodes.py` |
| Degrees four through eight at small and intermediate sides | `src/al-copies/pricing.py --archived --cases 5:6:6,10 5:8:8,12 6:6:6,9 6:8:8,10 8:4:4,6 8:6:6,7 12:4:4 12:4:5 16:4:4` |
| Default path with the gate, then its record (rank by rank if wished) | `src/al-copies/pricing.py --cases 5:8:8,12 6:8:8,10 8:6:8 12:4:5 16:4:4 32:2:2,3 64:2:2`, then `src/al-copies/gate_report.py` |
| Rank 32 and 64 quadratics | `src/al-copies/pricing.py --archived --cases 32:2:2 32:2:3 64:2:2` |
| Fixed-order field fit | `src/al-copies/refit.py d:r:k:N:iterations`, with inputs and iteration counts in [the refit record](../runs/al-copies/refit.json) |
| Partial transpose and star | `src/al-copies/ppt.py r:k:N:band`; all trial vectors are generated with fixed seeds. Individual cuts use `src/al-copies/cuts.py r:k:N`. |
| Compressed Gram and fields for the packed run | `src/al-copies/compress.py 64:2:4:1:0 12:4:6:24:18 8:6:9:24:22 16:4:5:64:24` |
| Packed full-order checks | `src/al-copies/stream.py 8:6:7:14 16:4:4:0` |
| Large-side applications, then support caps | `src/al-copies/matrix_free.py`, then `src/al-copies/caps.py 8:4:4 12:4:4` |
| Cubic, quadratic retuning, pure price diagnostics | `src/al-copies/cubic.py 32`, then `src/al-copies/purity.py` and `src/al-copies/probes.py` |
| Other pure cost | `src/al-copies/general_costs.py` |
| White-noise interval | `src/al-copies/noise.py`, then `src/al-copies/noise_upper.py`, `src/al-copies/local_noise.py`, `src/al-copies/noise_fit.py` and `src/al-copies/mixed_upper.py` |
| Collect intervals and run checks | `src/al-copies/report.py`, then `-m pytest -q -p no:cacheprovider test/al-copies test/al-lower test/al-smoothed` |

A degree is the power in the Schmidt **probabilities**; a copy count may exceed the degree. Times are wall times on a shared machine and include the implementation's setup. The temporary native contraction kernel uses a C99 compiler. The integer copy-budget example uses `src/al-copies/copy_budget.py`. The heavy stages use one BLAS thread; the packed rank-16 calculation runs under the regular 4 GiB light-job cap.


## Prior work

Pricing a roof by symmetric copies is not this node's idea. Tóth, Moroder and Gühne
(arXiv:1409.3806), Eq. (10), write the roof of a polynomial cost as a minimum over symmetric, fully
separable states of $N$ copies with one-copy marginal $\rho$. Van Cleemput, Gühne and Rico
(arXiv:2610.37785) do the same for the entropy: the best polynomial under the cost (Eq. (22)),
found by a linear programme on a grid of spectra (§VIII), a $k$-copy semidefinite programme on the
symmetric subspace with the marginal fixed and partial-transpose constraints (Eq. (17)),
convergence (Results 1 and 5), and the matrix side $\binom{k+r-1}{k}$ at rank $r$ (§V). This node
works with the eigenvalue form of [al-lower]{.node}, Statement 16, and its own minorants and
budgets; the search for prior work was partial (`explore/prior-art/algorithm.md`).

## On the circle

Let the support be a real qubit and restrict the rays to real ones, $z=(\cos\frac\theta2,\sin\frac\theta2)$. The target is
$m=z_0+ix_0$, a field is $y_W(\theta)=a+b\cos\theta+c\sin\theta$, and $\operatorname{tr}\sigma^j$ is a trigonometric
polynomial of degree at most $j$, because $\sigma$ is quadratic in $z$. The three losses of Statement 1 become
$$\mathbb E(f-p)+\mathbb E[p-y_W-e_p]+(e_p-\lambda_N),\qquad e_p=\min_\theta[p(\theta)-y_W(\theta)].$$
The first is the quadrature loss of Statement 3, unchanged, since that statement sees only the Schmidt probabilities.
The third is not needed. By [rb-toeplitz]{.node}, Statement 1, $e_p$ is the largest $t$ for which $p-y_W-t=|q(e^{i\theta})|^2$
with $q$ of degree at most $k$. This is one semidefinite programme of side $k+1$, with no elevation in the copy number.
The third loss appears only if one fixes the operator $K_k$ before lifting. On real rays that operator is
not unique: $Y\otimes Y$ has expectation zero there ([rb-bosons]{.node}, Statements 3 and 7.1). The example of Statement 2 shows
this. For every $a$ the operator $X\otimes X+aY\otimes Y$ has the circle cost $\sin^2\theta$, with minimum zero at the two poles.
For $0<a<1$ its lowest eigenvalue on $N$ copies is negative, by at least $2(1-a)^2/[(6+2a)N]$. For $a=1$ it
equals $I-Z\otimes Z$ on the symmetric space, and the lowest eigenvalue is zero at every $N\ge2$.

## Is this the natural form?

For the empirical Schmidt measure the optimal pointwise polynomial comes from a Gauss–Radau moment problem, one small eigenproblem per degree. For a trace-polynomial cost the native symmetric operator is unique, and its one-body constraint has exactly the field multiplier used by exchange. This explains why fitting the field *after* choosing a polynomial pays: changing the minorant changes the optimization problem. The physically meaningful size is the number of support modes and copies, with two distinct opportunities to save space: represent spectral corrections on their images, or price a structured full-space field whose exact conjugate has fewer variables. The first helped on the Wishart ladder. The second reached all three absolute-gold noisy-state intervals using only Schmidt probabilities and two scalar grids. Neither observation establishes a generic full-rank complexity bound.

## For the coder, now

1. Replay a primal preparation and compute its marginal spectra. Run Gaussian quadrature for $x\,d\mu$ before allocating a copy matrix. If the measured optimal atom loss alone already exceeds the target width, move to a higher degree or another minorant. Before any lift build the operator at the polynomial's own degree and compare its computed coefficient error with the budget. Test the loss at the atoms and at low-price rays. A large loss at a synthetic spectrum is a warning, not a reason to refuse: used as a refusal it rejected every winning design at ranks 5 to 16. On failure try guarded nodes or a lower degree, then evaluate the top-weight-plus-tail bound. At tiny tail scales also replay the atom loss at high precision. A close node in binary64 can still give a very poor polynomial.
2. Fit $W$ against the **same polynomial and copy order** used for the price. Use the one-body marginal to generate trial supergradients, retain the best checked field, and elevate it by one copy. With a fixed polynomial and field, validated improvements on elevation identify a genuine loss at the earlier order. Local pure minimization supplies upper prices and distinguishes a poor field from ample room in the relaxation.
3. Estimate $D_N$ and the sizes of both the native and correction matrices before choosing a backend. Use full shifted Cholesky when it fits, packed block columns for the next order, and a checked correction band, PPT or star test at much larger sides. Retain every earlier endpoint. For a degree-two price, recover the implied purity cap and retune the scalar tangent essentially for free. A binary split on the support is an optional additional competitor; it gave zero increase on both tested rank-8 and rank-12 root floors.
4. For a dominant pure component, extract Schmidt axes for a trial field, evaluate its mean on the **full input**, and validate its Schmidt-distribution conjugate. On the white-noise family also build the finite diagonal-phase preparation. For other pure costs, supply a verified polynomial comparison, its amplitude modulus for the basis allowance and a primal cost evaluator; for a trace polynomial the reference can compute its own conservative modulus. The homogeneous Tsallis-2 example exercises both endpoints.

**Wording changes to the accepted al-lower node.** Statement 16 now distinguishes validity from node-dependent tightness, introduces its symmetric-symbol argument before the occupation indices, names the tensor powers explicitly and uses continuity at zero in the Rolle argument. The high-rank discussion explains cut validity, vertex minima, the Bernstein/Handelman-type localizing hierarchy and its optional positive semidefinite block. It distinguishes Lancien's exact center from asymptotic concentration and states the high-probability separation. Statement 11 uses “validated”, drops a stray relative-entropy symbol, and identifies the theoretical refinement and pricing dimension alongside the actual reference choices. Repository names replace role names. The support-cap text defines an anchor, describes qubit caps, and qualifies convergence with the binary64 depth limit. The current reference may raise on an exhausted midpoint; retaining the live minimum is the implementation remedy. Only wording was authorized in that node.


**Wording changes to the accepted al-smoothed node.** H2 is broken into its geometric and derivative promises. Statements 6 and 12 distinguish the sixth-power switch gap from the seventh-power work mesh, using the enlarged geometric-index exponent. Statement 13 states its fallback comparison in its own box. The rebit record identifies the analytic lower side, exact Sturm pricing, the a-posteriori switch, the unreached uniform threshold and the size of the enumeration estimate. The sphere and separability discussion distinguishes degenerate from generic pivots and qualifies the availability of product preparations. The family proof defines its differential-geometric terms, separates rank-two notation, explains the zero-adjustment constant and reports the measured conservatism of the growth coefficient. The new copy tests also cross-check the full-rank Wootters field against an independent concurrence calculation and 400 sampled pure rays.
