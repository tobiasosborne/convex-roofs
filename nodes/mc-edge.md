---
id: "mc-edge"
title: "Which low-entropy vectors can help prepare a uniform state?"
status: "accepted"
status_note: "Accepted 2026-12-11 after two review rounds (Opus): r1 FIX NEEDED (exposition; no statement found false), r2 ACCEPT WITH LISTED WORDING; W1–W4 applied by the advisor. Whether an ordinary Haar-random flat state binds at a Bell-violating rank fraction remains open; no statement here gives a value or a sign of the gap between formation and cost."
source: "nodes/mc-edge.md"
depends: "[mc-largen]{.node}, [mc-ladder]{.node}, [in-ecost]{.node}"
---

Does preparing many copies together save any entanglement per copy for a state uniform on a random subspace? This remains open even at ranks where pairing the subspace with its complex conjugate gives an unusually cheap vector. As Bob’s dimension grows, for any fixed number of copies, the least average entanglement needed for preparation tends to the same value whether the subspaces are identical, complex conjugates or independently drawn. So if preparing some fixed number of copies together saved a fixed amount per copy in this limit, the many-copy cost would stay below the one-copy cost by at least that amount. In the same limit, preparing one uniform state costs strictly more than its cheapest vector throughout the range up to the rank fraction where that vector’s cost first reaches zero. This includes every rank fraction where the usual Bell input beats two separate minima. Bob can tell from a measurement when a preparation uses too many nearly cheapest vectors. As Bob’s dimension grows, the many-copy cost also fluctuates less and less between draws. On the conjugate pair, adapting the Bell input to Bob’s measurement lowers its entropy by a small, calculable amount.

## A field on Alice and a price on the support

::: {.hyp #H1}

Let $J:\mathbb C^r\longrightarrow\mathbb C^d\otimes B$ be any finite-dimensional isometry, $r\ge1$. Write $T_K=J^*(K\otimes I)J$, $z(K)=\log_2\operatorname{Tr}2^{-K}$ and $C_K=T_K+z(K)I$. For an input unit vector $v$, $s(v)$ is the entropy in bits of Alice's output $\sigma_v=\operatorname{Tr}_B Jvv^*J^*$. Put $m=\min s$ and let $F$ be the least mean $s$ among ensembles of the uniform input $I/r$. Write $\tau=\operatorname{Tr}/r$ on the input. Take $J=W^{\otimes n}$, or any prescribed word in $W,\bar W$, for the many-copy quantities; group all Alice factors together.

:::

::: {.statement title="1. Two exact variational formulas and uniform finite fields"}

Under [H1]{.usehyp},
$$
 m=\inf_{K=K^*}\lambda_{\min}(C_K),\qquad
 F=\max_{H=H^*}\{\tau H:\ H\le C_K\text{ for every }K=K^*\}.
$$
The first infimum has a finite minimiser exactly when some cheapest ray has nonsingular Alice output. A finite ensemble and a finite $H$ attain the roof and its dual. For $0<\eta<1$, both values rise by at most $e_\eta=-\log_2(1-\eta)$ when only fields $K=-\log_2 q$, $\operatorname{Tr}q=1$, $q\ge(\eta/d)I$ are used. These satisfy $0\le K\le L I$, $L=\log_2(d/\eta)$, and $z(K)=0$. A finite list containing a field within operator-norm distance $\delta$ of each field in this family (a $\delta$-net) costs at most a further $\delta$ bits. All errors are independent of $r$.

:::

::: proof
::: {.step #gibbs}
For a density matrix $\sigma$, diagonalise it in basis $i$. For $q=2^{-K}/\operatorname{Tr}2^{-K}$, concavity of the scalar logarithm in the spectral basis of $q$ gives $-\langle i|\log q|i\rangle\ge-\log\langle i|q|i\rangle$. The classical log-sum inequality now gives $-\operatorname{Tr}\sigma\log_2q\ge S(\sigma)$, with equality only if $q=\sigma$ (equality in both steps on occupied indices and unit total mass). Conversely $q=(1-\eta)\sigma+\eta I/d$ overshoots by at most $e_\eta$, by comparing each occupied eigenvalue with $(1-\eta)\sigma_i$. Minimising jointly over rays and fields gives the first identity and attainment criterion by compactness of the unit sphere for a fixed field. The line spanned by $|00\rangle$ in two qubits has $m=0$ and every finite field gives a strictly positive cost.
:::
::: {.step #plane}
The compact convex hull of $(vv^*,s(v))$ has lower boundary the convex roof. The uniform state is interior relative to trace one on this support, so that boundary has a supporting affine minorant there (finite-dimensional supporting-plane theorem; [mc-ladder]{.node}, Statement 3a). Absorb the constant into $H$. A minorant is precisely $\langle v,Hv\rangle\le s(v)$ on all rays, equivalently $H\le C_K$ for each $K$ by the preceding step. The contact face lies in an affine hyperplane, so Carathéodory gives at most $r^2$ rays at the target. For a maximizing sequence with $\tau H\ge0$, feasibility gives $H\le(\log_2 d)I$ by $K=0$, hence $H\ge-(r-1)(\log_2d)I$. The feasible matrix $0$ covers the case $F=0$.
:::
::: {.step .qed}
Taking a lower envelope over the compact fields, then a net, approximates $s$ uniformly from above by the stated errors: $\|T_K-T_{K'}\|\le\|K-K'\|$. Taking a minimum or averaging and optimising preserves uniform errors. The same supporting-plane argument applies to either continuous approximate cost. With full-rank output an attaining field differs from $-\log_2\sigma$ only by a scalar. Its spectral spread can be arbitrarily large already on a one-dimensional two-qubit support with Schmidt probabilities $1-\varepsilon,\varepsilon$. Thus the useful uniform bound is at specified accuracy.
:::
:::

For $K=\sum_j K_j$ (one field per site, tensored with identities), $C_K=\sum_j C_{K_j}$ and its full lower edge is the sum of the edges. Restricting the fields this way replaces $s$ by $\sum_j S(\sigma_j)$. Its roof at a product mean is $\sum_j E_F(\rho_j)$ by [mc-ladder]{.node}, Statements 2–3, or by applying one-site supporting prices to the mixed marginals and using product preparations for equality. A sum of optimal one-site prices is feasible for the full fields exactly in the additive case at the product mean (Statement 3a there). This distinction matters even with no randomness.

## The conjugate pair as a matrix

::: {.statement title="2. The Bell ray and the compressed local matrices"}

Take $W:\mathbb C^D\to\mathbb C^k\otimes\mathbb C^m$, $P=WW^*$. Identify $u\otimes\bar v$ with $uv^*$, extending linearly. A unit pair vector becomes a matrix $X=PXP$ with $\operatorname{Tr}X^*X=1$. The bipartite entropy is the Shannon entropy of squared singular values of the matrix with entries $X_{ab,cd}$ rearranged with row $(a,c)$ on Alice and column $(b,d)$ on Bob. Here $a,c$ label Alice and $b,d$ Bob. Rank-one $X$ are exactly products across **sites**. The input Bell ray is $P/\sqrt D$ in these physical coordinates. Its squared overlap with $(I_k/\sqrt k)\otimes(I_m/\sqrt m)$ equals $D/(km)$; this overlap need not be a squared singular value of the rearrangement.

:::

::: proof
::: {.step #reshuffle}
The map on matrix units preserves inner products for the Hilbert–Schmidt inner product $\operatorname{Tr}X^*Y$. Grouping the two Alice indices together gives the stated amplitude matrix. Its product with its adjoint is Alice's reduced density matrix. Factorisation $X=uv^*$ is exactly factorisation across input sites, irrespective of how much entanglement $u,v$ individually carry. The paired basis sum is the identity on the input divided by $\sqrt D$. Its image has trace $\sqrt D$, giving the overlap.
:::
::: {.step .qed}
Set $T_{ac}=W^*(|a\rangle\langle c|\otimes I)W$. In *input* matrix coordinates the field acts by
$$
 \Phi\longmapsto\sum_{a,b,c,d} K_{ab,cd}\,T_{ac}\Phi T_{bd}^*,
$$
since $A\otimes\bar B$ acts as left multiplication by $A$ and right multiplication by $B^*$. The span $L_0$ of the $T_{ac}$ has dimension at most $k^2$ and contains $I=\sum_aT_{aa}$. Mapping back gives exactly $P(c\otimes I)P$. This identity alone supplies no invariance for the displayed action.
:::
:::

For an explicit failure of invariance take $k=2,m=6,D=3$ and $We_j=\sqrt{p_j}|0,2j\rangle+\sqrt{1-p_j}|1,2j+1\rangle$, $j=0,1,2$, with distinct $0<p_j<1$. Then $L_0=\operatorname{span}(I,T_{00})$, $T_{00}=\operatorname{diag}p_j$. The field $K=|00\rangle\langle00|$ sends $I$ to $T_{00}^2\notin L_0$. For a rank-one product support even the Bell ray is product across Alice and Bob, with sole squared singular value one, while its identity overlap is $1/(km)$.

## What removing a small subspace costs

::: {.statement title="3. Projecting an ensemble off a subspace"}

Under [H1]{.usehyp} take a subspace $L$ of dimension $j<r$, $Q=I-P_L$, and $q=j/r$. Write $F_Q$ and $m_Q$ for the formation and minimum restricted to $Q$, with the uniform mean on $Q$ for formation. Put $M=\log_2 d$, $A_d=\pi\sqrt{(\ln d)^2+2\ln d+2}/\ln2$. Then
$$
 (1-q)F_Q-A_d\sqrt q\ \le F\ \le (1-q)F_Q+qM,\qquad
 F\ge m_Q-A_d\sqrt q .
$$
Thus the cost of the full uniform state and that of the uniform state on the complement have the same limit if $\sqrt q(1+\log d)\to0$. One may use the smaller local dimension throughout this estimate. In particular $j=o(r/\log^2 r)$ suffices if the smaller local dimension grows at most polynomially in $r$, including the fixed-$k$, fixed-block Haar problem.

:::

::: proof
::: {.step #entropy-speed}
Along a unit-speed great circle of pure amplitudes, the absolute entropy derivative is at most $2\sqrt{(\ln d)^2+2\ln d+2}/\ln2$. Indeed for the amplitude matrix $B$ of Frobenius norm one, $S=-\operatorname{Tr}BB^*\ln(BB^*)/\ln2$. Differentiation gives $-2\Re\operatorname{Tr}(\dot B^*\ln(BB^*)B)/\ln2$, since $\Re\operatorname{Tr}\dot B^*B=0$. At zero singular values use the continuous derivative of $x^2\ln x^2$ at zero, or regularise the logarithm and pass to the limit. The squared Frobenius norm of the logarithmic factor is $\sum p_i\ln^2 p_i$ for the Schmidt probabilities $p_i$. A variable equal to $-\ln p_i$ with probability $p_i$ has tail at most $\min(1,de^{-u})$ for $u\ge0$. Integrate $2u$ against this tail. For an atom whose squared overlap with $L$ is $x$, its normalised projection on $Q$ lies at angle $\arcsin\sqrt x\le (\pi/2)\sqrt x$. At $x=1$ choose any ray of $Q$. Thus the entropy changes by at most $A_d\sqrt x$.
:::
::: {.step .qed}
For a flat ensemble of weights $p$, $\sum p x=q$. The projected atoms with weights $p(1-x)/(1-q)$ have exactly the uniform mean on $Q$. Jensen bounds the average change by $A_d\sqrt q$. For the first lower bound use $s\ge0$ to retain only weights $p(1-x)$ on the projected costs. For the second, every projected cost is at least $m_Q$, using all original weights. Conversely mix optimal ensembles on the two orthogonal summands with their dimension weights. This gives the upper bound.
:::
:::

Lead C admits an additive and a relative reading. The following example refutes a dimension-only bound with an additive error tending to zero. Give $r-1$ orthogonal Bob labels to a fixed maximally entangled pair of rank $2^r$ and use a separate locally flagged product vector for $L$. Every pure vector on $Q$ carries precisely $r$ bits. The flag is readable locally, so the uniform state costs $r-1$ bits ([mc-meanfield]{.node}, Statement 4). Here $j=1$ and the difference stays one bit. The ratio $(r-1)/r$ still tends to one, so the example preserves the leading term in the relative sense. For fixed local dimension Statement 3 gives the stronger additive conclusion.

## The random support

::: {.hyp #H2}

Fix $k\ge2$, $0<t<1$ and deterministic $1\le D_m\le N=km$ with $D_m/N\to t$. Take the first $D_m$ columns of a uniformly distributed unitary (Haar measure) on $\mathbb C^N$, independently for each $m$. An orientation specifies one of $W_m,\bar W_m$ at each of a fixed number $n$ of sites. Independent copies of the whole sequence may also be used where specified. Write $\alpha_m=P_m/D_m$. Almost sure assertions are for this product of Haar laws. For rational functions of a matrix use $G(z)=r^{-1}\operatorname{Tr}(zI-T)^{-1}$, the average inverse distance to its eigenvalues. Its singularities locate the spectrum.

:::

## Tools

**Uniform rotations.** Haar measure is the unique probability law on unitary matrices unchanged by multiplication by any fixed unitary. In one dimension it is a uniform phase on the circle. In H2 the first $D_m$ columns span a uniformly random subspace of that dimension.

**Finite nets.** A $\delta$-net is a finite list with a member within distance $\delta$ of every point under consideration. For $[0,1]$ a grid with spacing at most $\delta$ does the job. For fields we measure distance in operator norm.

**Strong convergence.** A family of matrices converges strongly when both the normalised trace and the operator norm of every fixed polynomial in the matrices and their adjoints converge to their values in the limiting model. For example, the diagonal matrix with a single entry one and all others zero has normalised trace tending to zero but norm one: it tends to zero in trace but not strongly. For a self-adjoint polynomial in our models, strong convergence with a faithful limiting trace (every nonzero positive operator has positive trace) rules out eigenvalues staying a positive distance outside the limiting spectral support.

**Principal angles.** For projections $P,Q$, an eigenvalue $\lambda$ of $PQP$ on the range of $P$ is the squared length retained by $Q$ on its eigenvector. The corresponding angle is $\arccos\sqrt\lambda$. For a line in $\mathbb C^2$ and $Q$ the first coordinate, its unit vector has the form $(e^{i\phi}\cos\theta,e^{i\psi}\sin\theta)$. Given $\theta$, independent uniform phases generate the uniformly rotated line; in higher dimensions, given all angles and intersection dimensions, independent uniform basis rotations in $Q$ and $Q^\perp$ generate the conditional law. The block-column proof is in Statement 11.

**Freeness and free compression.** Two matrix algebras are free for a limiting trace if an alternating product from the two has trace zero whenever every factor has been centred by subtracting its trace times the identity. For example $\tau((p-tI)(q-sI))=0$ gives $\tau(pq)=ts$ for free projections of traces $t,s$. Compressing a matrix $a$ means keeping $pap$ on the range of $p$ and using trace $\tau(\cdot)/t$ there; when $p$ is free from the algebra containing $a$ this is free compression. On a single line an ordinary compression is just the expectation of $a$ in its unit vector.

**The law of two free projections.** The measure $\mu_{s,t}$ counts, with weight $1/N$ each, the limiting eigenvalues of $QPQ$ in the full ambient space, for a fixed rank fraction $s$ of $Q$ and a uniformly rotated projection $P$ of rank fraction $t$. For $s=t=1/2$ half the ambient mass is at zero and the other half has density $1/(\pi\sqrt{x(1-x)})$ after normalising on the retained half. The nonzero eigenvalues of $PQP$ are the same. [Fukuda–Nechita, Proposition 2.9 and Eq. (2.27)](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)

**Stationary phase and merging saddles.** In an integral with a large parameter multiplying its exponent, a saddle is a point where the exponent has zero derivative. Stationary phase estimates the integral using expansions near those points on a suitable contour. For $\exp[iN(x^3/3-zx)]$ the two stationary points $\pm\sqrt z$ merge at $z=0$, where the quadratic term vanishes and an approximation by separate Gaussian integrals needs replacement.

## Measuring an edge with a determinant ratio

::: {.statement title="4. An exact radial integral at one copy and its stationary point"}

Let $b_i=\kappa_i-z_b$, $f_i=\kappa_i-z_f$, where $\kappa_i$ lists the eigenvalues of $K\otimes I_m$ with multiplicities ($1\le i\le N$). For real $z_b<\min\kappa_i$, arbitrary $z_f$ and $D=D_m$,
$$
\begin{split}
 R(z_b,z_f)&=\mathbb E\frac{\det(T_K-z_f I)}{\det(T_K-z_b I)}\\
 &=\int_0^\infty\frac{ds}{s}\oint\frac{du}{2\pi i}
 \left(\frac{s}{u}\right)^D\prod_i\frac{1+u f_i}{1+s b_i}
 \sum_i\frac{f_i}{(1+s b_i)(1+u f_i)} .
\end{split}
$$
The circle around zero extracts a polynomial coefficient; apparent poles at $1+u f_i=0$ cancel. In particular $R(z,z)=1$ and $D^{-1}\partial_{z_f}R(z,z_f)|_{z_f=z}=\mathbb E G(z)$. This is an evaluation of the supersymmetric integral: one ordinary vector supplies the inverse determinant, and one vector of anticommuting symbols supplies the determinant. Integrating an anticommuting symbol means taking its coefficient; for one pair we fix the sign so the Gaussian integral gives its matrix entry. No replicas or continuation in a copy count are used.

:::

::: proof
::: {.step #radial-pair}
A standard complex Gaussian matrix $Y$ of size $N\times D$ has polar isometry $Y(Y^*Y)^{-1/2}$ Haar by left invariance. The two factors of $\det(Y^*Y)$ cancel in the ratio. Introduce a complex vector $v$ and pairs $\theta,\bar\theta$ of anticommuting variables. The integrand is
$$
 \exp[-v^*Y^*B Yv-\bar\theta Y^*A Y\theta],
 \quad B=\operatorname{diag} b_i,\quad A=\operatorname{diag} f_i .
$$
Use Lebesgue measure $d^{2D}v/\pi^D$ and the coefficient convention above. Ordinary diagonal Gaussian integration gives the reciprocal determinant; expansion in the other variables gives the alternating determinant sum. Convergence of the ratio for $B>0$ follows already from its bounded isometry expression. Diagonalise the field by Haar invariance.
:::
::: {.step .qed}
By right invariance turn $v$ to $\sqrt s\,e_1$; its radial measure is $s^{D-1}ds/(D-1)!$. Integrate the anticommuting variables. Cauchy–Binet writes the numerator as $\sum_{|I|=D}\prod_{i\in I}f_i\,|\det Y_I|^2$. The remaining exponential tilts only column one of $Y$, giving the common factor $\prod_i(1+s b_i)^{-1}$ and variances $(1+s b_i)^{-1}$ in that column. Independence leaves just the identical permutations in the squared determinant, giving $(D-1)!\sum_{i\in I}(1+s b_i)^{-1}$. Extract the coefficient of $u^{D-1}$ in $\sum_i f_i(1+s b_i)^{-1}\prod_{h\ne i}(1+u f_h)$. This proves the integral, including the case $D=N$. It integrates out the odd entries of the one commuting/one anticommuting field exactly and leaves two scalar radial coordinates. The Haar average is performed by the Gaussian polar identity, an alternative to the colour–flavour change of variables (an integration identity exchanging matrix indices with the source-vector indices).
:::
:::

The fixed-size matrix itself can be kept in the formula. Put $Q=\left(\begin{smallmatrix}s&\xi\\\zeta&u\end{smallmatrix}\right)$ with two anticommuting symbols, and use $\mathrm{SDet}\left(\begin{smallmatrix}x&v\\w&y\end{smallmatrix}\right)=x/(y-wx^{-1}v)$ (the determinant with the odd block in the denominator). Then the same $R$ is the integral with measure $ds\,du/(2\pi i)$ of **minus the coefficient of $\xi\zeta$** in
$$
 \mathrm{SDet}(Q)^D\prod_i\mathrm{SDet}\big(I+Q\operatorname{diag}(b_i,f_i)\big)^{-1}.
$$
Indeed coefficient extraction gives the ordinary exponential weight in Statement 4 times $D/(su)-\sum_i b_i f_i/[(1+s b_i)(1+u f_i)]$. Contour integration of the total $u$-derivative of that weight replaces $D/u$ by $\sum f_i/(1+u f_i)$, giving exactly the radial formula. This verifies the integration convention without assumptions on supermatrix boundary terms. Littelmann–Sommers–Zirnbauer Eqs. (1.8)–(1.10) give the general measure for invariants of ordinary and odd vectors; Zirnbauer's Eq. (4) is a different Haar identity with sources linear in the unitary and its adjoint. [Littelmann–Sommers–Zirnbauer](../refs/littelmann-2007-superbosonization-0707.2929/paper.pdf) · [Zirnbauer](../refs/zirnbauer-1996-colour-flavour-chao-dyn-9609007/paper.pdf)

### Stationary-point calculation

*(exact)* Let $\mu$ give weight $1/k$ to each Alice eigenvalue and $g(w)=\int(w-x)^{-1}d\mu(x)$. The exponent in the radial weight is $N[V_{z_f}(u)-V_{z_b}(s)]$, with $V_z(s)=\int\ln(1+s(x-z))d\mu(x)-(D/N)\ln s$. At equal real sources $z<\min\kappa_i$ the positive stationary solution is unique by strict monotonicity of $\int[1+s(x-z)]^{-1}d\mu(x)$ in $s$. In the limiting stationary equation this integral equals $1-t$. Substitution of $w=z-1/s$ gives
$$
 z=w-(1-t)/g(w),\qquad \partial_z V_z(s)=-(1-t)s=g(w).
$$

*(exact)* The radial curvature in $\log s$ is $\int s(x-z)/(1+s(x-z))^2\,d\mu(x)>0$ on this branch. An imaginary tangent to the $u$ contour reverses the sign of its real quadratic term. A massive direction has nonzero quadratic curvature. The two equal actions cancel at equal sources, in agreement with the exact normalisation $R(z,z)=1$.

*(heuristic)* Replacing the integral by its stationary contribution would give $G_t(z)=g(w)/t$ after differentiation. Following this branch from $z=-\infty$ suggests that at a regular lower edge its two saddles merge, the continued radial curvature vanishes, and the predicted edge is
$$
 \sup_{w<\min\operatorname{supp}\mu}\{w-(1-t)/g(w)\}.
$$

*(exact)* At an interior maximum $1+(1-t)g'(w)/g(w)^2=0$. For a nonconstant field put $y=(x-w)^{-1}>0$. Then $-g'/g^2=\mathbb E y^2/(\mathbb E y)^2$ increases in $w$ by $\mathbb E y^3\mathbb E y\ge(\mathbb E y^2)^2$. Its endpoint values are $1$ and $1/v$ when the lowest field value has fractional multiplicity $v$. If $v+t\ge1$, the displayed supremum is that lowest value. When $D+vN>N$ the subspaces already intersect in at least $D+vN-N$ dimensions. A constant field follows directly.

*(exact)* The odd fluctuation has $\xi\zeta$ coefficient $-D/(su)+\sum_i b_i^2/[(1+s b_i)(1+u b_i)]$ in the logarithm of the integrand at equal sources. At the common positive stationary point this is $-s^{-2}\sum_i q_i(1-q_i)$, $q_i=s b_i/(1+s b_i)$, nonzero below the uncompressed spectrum. At two distinct roots $s,u$ it equals zero, by subtracting $\sum_i b_i/(1+s b_i)=D/s$ and its counterpart at $u$ and dividing by $u-s$. This algebraic cancellation alone gives no information about whether both roots lie on the physical contour or about eigenvectors of the input operator.

*(cited)* Collins–Male Theorem 1.4 and Belinschi–Collins–Nechita Proposition 2.2(3),(5),(6), Proposition 3.2 and the equation following Lemma 3.3, applied to a scalar shift of $-K$, give the outer edge and inverse-transform branch predicted above. They exclude isolated eigenvalues below this edge. Belinschi–Collins–Nechita Theorem 5.2 then gives the minimised entropy. These results establish the conclusions for which a contour argument through the merging saddle would require error bounds. [Collins–Male](../refs/collins-2011-strong-haar-deterministic-1105.4345/paper.pdf) · [Belinschi–Collins–Nechita](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)

### What the same integral does on a pair

For either orientation let $Y_o=Y\otimes\bar Y$ or $Y\otimes Y$, with the physical factors reordered, and $B_z=(K-zI)\otimes I_{m^2}$. The exact pair integral is the same Gaussian expectation of $\exp[-v^*Y_o^*B_{z_b}Y_o v-\bar\theta Y_o^*B_{z_f}Y_o\theta]$ over $D^2$ commuting and $D^2$ anticommuting coordinates. Indeed the denominator factors from the polar isometries once again cancel. This time the first term is quartic in the Gaussian entries. Writing $v$ as a $D\times D$ matrix, its image is $YvY^*$ on the conjugate pair and $YvY^{\mathsf T}$ on the identical pair. Right invariance rotates $v$ by unitary similarity or unitary congruence, respectively. Neither action takes all unit matrices of amplitudes to one fixed ray: already the singular values are invariant. The single positive radial variable in Statement 4 therefore loses information. The calculation below performs the Haar average of the **differentiated** integral exactly, coefficient by coefficient; it has no assumed closure on a fixed-size supermatrix at two copies.

For $|z|>\|K\|$ expand $G(z)=\sum_{h\ge0}z^{-h-1}\tau T_K^h$, an absolutely convergent series, and use the orientation in Statement 2. Write $e_{ac}=|a\rangle\langle c|\otimes I_m$. Each monomial in its $h$th coefficient is a product of $n$ cyclic traces of length $h$ in $P e_{ac}$. A conjugated trace is the trace of the adjoint word, which reverses its order and adjoints the units. Let $p=nh$, and $S_p$ denote permutations of $p$ letters. On $p$ ambient copies, $U_\sigma$ permutes the factors. To evaluate the product of traces, contract the $p$ units and the permutation recording their cycles against
$$
 \mathbb E P^{\otimes p}=\sum_{\sigma,\pi\in S_p}
   (G_p^{-1})_{\sigma\pi}\,D^{\#\pi} U_\sigma,
 \qquad (G_p)_{\sigma\pi}=N^{\#(\sigma^{-1}\pi)},\quad N\ge p.
$$
Here $\#$ counts cycles. This is the unitary integration formula (Collins–Fukuda–Nechita, Theorem 2.2), or orthogonal projection onto the permutation operators with the displayed matrix of inner products. Each remaining cycle of units gives trace $0$ or $m$. At $N<p$ the same projection uses the inverse on the range of $G_p$. This is a finite Haar average at every order, for either orientation. Its leading normalised moments are products of one-copy trace moments (Statement 5). Higher coefficients, which include contractions between the two cyclic traces, can see levels absent in that bulk. [Collins–Fukuda–Nechita, Theorem 2.2](../refs/collins-2011-entropy-input-1111.6269/paper.pdf)

The undifferentiated ratio itself has an exact Haar average by the same contractions, including both orientations. Put $r=D^2$ and let $e_j(T)$ be the sum of products of $j$ distinct eigenvalues, $h_l(T)$ the sum of all monomials of degree $l$ in the eigenvalues with weakly increasing indices. For $|z_b|>\|K\|$,
$$
 R(z_b,z_f)=z_b^{-r}\sum_{j=0}^{r}\sum_{l\ge0}(-1)^j z_f^{r-j}z_b^{-l}\,
   \mathbb E[e_j(T_K)h_l(T_K)] .
$$
Expand $\prod_i(1-y\lambda_i)$ and its reciprocal to get these coefficients. Equivalently exponentiate $\mp\sum_{a\ge1} y^a\operatorname{Tr}(T_K^a)/a$ as formal power series, expressing both coefficients in products of cyclic traces. Evaluate each such product by the displayed permutation Gram formula using all its cycles, with the inverse on the range when necessary. The double series is absolutely convergent at every fixed size since $|h_l|\le\binom{r+l-1}{l}\|K\|^l$. This determines the analytic ratio off the spectral interval, and its derivative yields the simpler single-trace expansion above. The number of group contractions grows with the requested order; their normalised leading part has the matrix stationary description that follows.

### The matrix saddle for the limiting density

*(exact)* Freeze an independent second channel of finite input size $l$ and put $B=\sum_{ac}|a\rangle\langle c|\otimes b_{ac}$, where $b_{ac}=\sum_{bd}K_{ab,cd}T^{(2)}_{bd}$. The first Gaussian integration now has $l$ ordinary and $l$ odd vectors of length $D$. Collect the ordinary amplitudes into a $D\times l$ matrix and put $S_{ij}=\sum_h v_{hi}\bar v_{hj}$. Each environment label gives a Gaussian vector of covariance $I_k\otimes S$, hence the ordinary factor $\det[I+(I_k\otimes S)(B-z)]^{-1}$.

*(heuristic)* Keep the terms of order $N$ in the exponent at fixed $l$ and use a stationary point to predict the limiting density. The radial determinant power contributes $D\log\det S$ up to fixed powers from the measure. At zero odd coordinates the two sectors have opposite actions. For $X=S^{-1}$ the stationary action, up to sign and overall scale, is
$$
 V(X)=k^{-1}\log\det(B-zI+I_k\otimes X)-(1-t)\log\det X .
$$

*(exact)* Let $E_k$ trace the $k$ indices and divide by $k$, and $G_B(w)=E_k[(I_k\otimes w-B)^{-1}]$. Putting $w=zI-X$, the stationary equation gives $H=G_B(w)$, $w=zI+(1-t)H^{-1}$, with branch $H\sim tI/z$. The curvature on an ordinary Hermitian variation $Y$ is $(1-t)\operatorname{Tr}(X^{-1}YX^{-1}Y)-k^{-1}\operatorname{Tr}[L(I\otimes Y)L(I\otimes Y)]$, $L=(B-zI+I\otimes X)^{-1}$. When $z<\lambda_{\min}B$ at a positive stationary point it is strictly positive on $Y\ne0$: use $0<L<I\otimes X^{-1}$ in the second quadratic form and $E_k L=(1-t)X^{-1}$. Thus the radial variations there have nonzero curvature. Stationary continuation alone gives no theorem about the first exceptional pair level. In this calculation $l$ stays fixed while the first environment grows. For a growing second input the field is matrix-valued and its dimension grows.

*(exact)* The equation can also be evaluated as a series at infinity. For scalar matrices $e_i$ in the first factor, define their joint cumulants by writing each trace of a word as the sum over partitions with no crossing blocks of the products of block cumulants. For example $\kappa_2(x,y)=\operatorname{tr}(xy)-\operatorname{tr}x\operatorname{tr}y$. In the series $G_B(w)$, group partitions by the block containing the first letter. The pieces between consecutive letters of that block are full moment series. This gives $w=G_B(w)^{-1}+\mathcal R(G_B(w))$, where $\mathcal R(M)=\sum_{j\ge1}\sum_{i_1,\ldots,i_j}\kappa_j(e_{i_1},\ldots,e_{i_j})\,b_{i_1}M b_{i_2}\cdots M b_{i_j}$ and $i$ labels the matrix units.

*(cited)* Nica–Speicher Eq. (1.15) multiplies the $j$th joint cumulant by $t^{j-1}$ after independent free compression on the first site with trace normalised on its range. [Nica–Speicher, Application 1.11](../refs/nica-1996-multiplication-funct-an-9604011/paper.pdf)

*(exact)* Thus the compressed resolvent $G_c$ obeys $zI=G_c^{-1}+\mathcal R(tG_c)$; taking $H=tG_c$ gives exactly the matrix saddle equation. Coefficient by coefficient, the trace over the second input then converges by its one-site moments. Statement 5's factorisation shows that this iterated independent calculation gives the leading normalised two-site moments for **both** original orientations. This identifies the averaged bulk resolvent outside the spectral interval by its convergent moment series. The same replacement does not preserve the weight of an isolated level of size $D^{-2}$.

*(cited)* Collins–Fukuda–Nechita Theorem 8.1 treats output-set convergence with one fixed companion. [Collins–Fukuda–Nechita](../refs/collins-2013-output-sets-1311.7571/paper.pdf)

*(exact)* Already the first trace moment distinguishes the two finite models. For the positive Alice Bell projector the two expected input-normalised traces, in identical and conjugate order, are $(A m^2+B m)/D^2$ and $(A m^2+B m k)/D^2$, respectively, where $A=D(DN-1)/[N(N^2-1)]$, $B=D(N-D)/[N(N^2-1)]$. Indeed the permutation formula at order two gives $\mathbb E(P\otimes P)=A I+B\,\mathrm{Swap}$. The two normalised traces before averaging are $\operatorname{Tr}(\rho_A\rho_A^{\mathsf T})/k$ and $\operatorname{Tr}(\rho_A^2)/k$ for $\rho_A=\operatorname{Tr}_B(P/D)$. Contracting the identity and swap yields the formulas. Their nonzero difference has order $N^{-2}$ at fixed $k,t$.

### The special contraction

For the negative Alice Bell projector $K=-|\Omega_k\rangle\langle\Omega_k|$, write $W_a$ for the $m\times D$ row blocks and $J_B=\sum_aW_a\otimes\bar W_a$. On the conjugate pair $T_K=-J_B^*J_B/k$. The ray $I_D/\sqrt D$ contracts with the identity on the two environments: $\langle I_m/\sqrt m,J_B(I_D/\sqrt D)\rangle=\sqrt{D/m}$. The remaining squared norm gives the correction in the Bell output $t+(1-t)/k^2$ (Belinschi–Collins–Nechita, Theorem 6.2). This contraction is what the proposed zero mode detects. A zero mode in a saddle calculation is a direction with zero quadratic curvature; no general such curvature identity for the $k^2$ trial vectors follows from $\sum_a W_a^*W_a=I$. Even the Bell field sends $I_D$ to $-W^*(I_k\otimes\sum_a W_aW_a^*)W/k$, which is nonscalar, for instance, in the disjoint-Bob-label example of Statement 2 when the three values $p_j^2+(1-p_j)^2$ are not all equal. For the identical pair the factor is $\sum_a W_a\otimes W_a$, acting by transposes instead of adjoints; unitarity gives no such identity contraction. The pure Bell ray is the explicit witness used in Hayden–Winter Lemma III.3 (Rényi entropy), Hastings Lemma 1 (a different channel model), and [mc-largen]{.node}, Statement 4. In any finite system with a strict violation the set of violating rays is open by continuity, so it cannot be contained in a proper linear trial space. Collins–Fukuda–Nechita, Theorems 3.1 and 3.4, compare specified input sequences satisfying their Eqs. (22)–(23); they do not optimise over channel-dependent rays. [Hayden–Winter](../refs/hayden-2008-pnorm-counterexamples-0807.4753/paper.pdf) · [Hastings](../refs/hastings-2008-superadditivity-0809.3972/paper.pdf) · [Collins–Fukuda–Nechita](../refs/collins-2011-entropy-input-1111.6269/paper.pdf)

For the conjugate Bell field there is also a rigorous bound on its complementary quadratic form: almost surely on input matrices perpendicular to $I_D$, its lower edge is at least $-g_{k,tk}^2/k-o(1)$, where $g_{k,\lambda}=2(1+\sqrt\lambda)^2/(\sqrt k\,\chi_{k/\lambda})$ and $\chi_c$ is defined by Eq. (13) of González-Guillén–Junge–Nechita. This is their Theorem 5.5, Eqs. (17)–(18), applied to precisely the rectangular map $J_B$; it can be weaker than the elementary bound $-1$. Their Theorem 6.1 bounds a singular-value gap. Hastings' paired independent unitary Kraus operators, Eqs. (1)–(4) and (12), and Lancien–Pérez-García's Gaussian transfer operator, Theorem 1.4, have different laws. None of these bounds deals with general $K$. [González-Guillén–Junge–Nechita](../refs/gonzalez-guillen-2018-spectral-gap-random-channels-1811.08847/paper.pdf) · [Hastings](../refs/hastings-2007-quantum-expanders-0706.0556/paper.pdf) · [Lancien–Pérez-García](../refs/lancien-2019-correlation-length-mps-1906.11682/paper.pdf)

## The uniform state sees ordinary trace moments

::: {.statement title="5. The flat formation cost has a deterministic limit at every fixed block length"}

Under [H2]{.usehyp}, for every fixed $n$ there is a number $f_n(k,t)$ such that $F_n\to f_n$ almost surely, simultaneously for all $n$. The same $f_n$ applies to every conjugation pattern, even if some or all sites use independent Haar draws with the same limiting rank fraction. It is determined by the ordinary normalised trace moments of the one-site matrices $T_{ac}$. In particular
$$
 E_F(\alpha_m\otimes\bar\alpha_m)-E_F(\alpha_m^{\otimes2})\longrightarrow 0 .
$$
No estimate on an extreme eigenvalue of a two-copy matrix is required. The result continues to hold if a prescribed $o(D_m^n)$-dimensional subspace is removed and the remaining state made uniform.

:::

::: proof
::: {.step #finite-decision}
Use Statement 1 with $d=k^n$. For a fixed finite list of normalised fields write its input prices as $C_1,\ldots,C_s$, $0\le C_i\le L I$. The value of the finite problem is
$$
 v=\min_{M_i\ge0,\ \sum M_i=I}\sum_i\tau(M_i C_i)
   =\max_{H\le C_i\ (1\le i\le s)}\tau H .
$$
For the first equality with the net roof, split each $M_i$ into spectral rank-one terms to make an ensemble, or group the atoms of an ensemble by their cheapest field, multiplying their subnormalised projectors by $r$. The second equality is Statement 1's supporting-plane proof. At optima $H_*,M_i$, every $\tau M_i(C_i-H_*)$ vanishes; positivity gives $(C_i-H_*)M_i=0$. Hence $H_*=\sum_i C_i M_i$, and $\|H_*\|\le sL$ independent of input dimension.
:::
::: {.step #positive-penalty}
Here is an elementary approximation of $v$ by traces. For $\gamma>0$ define
$$
 B(H)=\tau H-\frac\gamma2\sum_i\tau[(H-C_i)_+^2],
 \qquad H_{a+1}=H_a+(\gamma s)^{-1}\big[I-\gamma\sum_i(H_a-C_i)_+\big],\quad H_0=0.
$$
Positive part keeps the positive eigenvalues and sets the rest to zero. Then for every $a\ge1$
$$
 v-\frac{\gamma s^3L^2}{2a}\le B(H_a)\le v+\frac{s}{2\gamma}.
$$
Indeed subtracting $\sum_i(H-C_i)_+$ from $H$ makes it feasible. Bound each scalar $x-\gamma x^2/2$ by $1/(2\gamma)$ to get the upper bound. In the inner product $\tau XY$ on Hermitian matrices the gradient of $\tfrac12\tau X_+^2$ is $X_+$ (differentiate the spectral trace of the continuously differentiable scalar function). This map is the nearest-point projection onto positive matrices in squared norm $\tau X^2$, hence a contraction. The concave function $B$ has gradient with Lipschitz constant $b=\gamma s$. For $Y=X+\nabla B(X)/b$, integration along the segment gives $B(Y)\ge B(X)+\|\nabla B(X)\|_2^2/(2b)$. Combining this with the tangent upper bound for $B(H_*)$ gives $B(H_*)-B(Y)\le b(\|X-H_*\|_2^2-\|Y-H_*\|_2^2)/2$. Telescope and use monotonicity and $B(H_*)=v$.
:::
::: {.step #trace-limit}
Each finite iterate has a uniform operator-norm bound, since $\|H_{a+1}\|\le2\|H_a\|+L+1/(\gamma s)$. Polynomials uniformly approximate $x_+$ on any fixed bounded interval. Induction therefore makes $B(H_a)$ a uniform limit of normalised traces of polynomials in the finite price list: use scalar polynomial approximation on a common spectral interval, then continuity of each fixed matrix polynomial in operator norm on bounded sets. This works even though positive part need not be a contraction in operator norm. Thus whenever the bounded lists have convergent joint trace moments, $v$ converges to a number determined by those moments. Choose $\gamma$ first and $a$ second in the two-sided error above. Then let the field-net error in Statement 1 go to zero. This also specifies $f_n$ by finite scalar limits with an explicit truncation error; no density matrix on an infinite Hilbert space is required.
:::
::: {.step .qed}
For each word in the one-site $T_{ac}$ its normalised trace is $N/D_m$ times the ambient trace of the cyclic word in $P,e_{ac}$. These have the deterministic limits of a projection of trace $t$ free from Alice's matrix units. The alternating centred trace rule in Tools recursively computes each word from shorter ones. Represent $P_m=U_mQ_mU_m^*$ with a diagonal rank-$D_m$ projection. To apply Collins–Male Theorem 1.4 with arbitrary rank rounding, choose $Q_m$ to be a projection built from full $k$-dimensional blocks on Bob labels with one possible partial block. Drop the partial block for normalised traces, an error at most a constant times $k/N$ for any fixed word by telescoping. For the block-aligned projection the deterministic tuple with $e_{ac}$ has only two fixed block types, both with positive limiting weights for $0<t<1$, hence has convergent polynomial traces and norms. Haar-conjugating this projection makes it free from the matrix units by Theorem 1.4 (expand alternating centred words). The rank-$D_m$ and rounded-down projections may use the same Haar rotation. The original Haar law does not depend on the deterministic choice of rank-$D_m$ projection. This establishes the required trace assertion. For **one-copy edges** one can use the same construction rounded both up and down and interlace the nested compressions; both rounded ranks have the same limiting free edge.

A trace of a word in tensor fields factors, after expanding Alice's indices, into a finite sum of products of one-site traces, even when every site uses the same $W$. Their limiting moments are real on matrix-unit words: they agree with their conjugates because conjugating the Haar draw preserves its law and the limits are deterministic. Independent draws give exactly the same limits. Intersect the countably many full-measure events for words, sites and block lengths and apply the previous steps. Removal of the small subspace uses Statement 3 at fixed $d=k^n$. [Collins–Male, Theorem 1.4](../refs/collins-2011-strong-haar-deterministic-1105.4345/paper.pdf) · [Fukuda–Nechita, Proposition 2.6](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
:::
:::

**Scope of the saddle estimates.** Disertori–Pinson–Spencer, Theorem 1 and Eqs. (2.6)–(2.7), control a three-dimensional Gaussian band matrix in its specified bulk interval. Shcherbina–Shcherbina, Theorem 1.1, control the mean resolvent of a one-dimensional band matrix. Disertori–Spencer–Zirnbauer, Theorems 1–2, bound fluctuations of a lattice integral whose variables have hyperbolic, noncompact coordinates. All three analyse particular actions and fluctuation estimates. The quartic paired Haar integral here has none of their lattice covariance hypotheses. The rigorous replacements here are the one-copy free edge, the product trace law for the matrix saddle, and the smooth high-order Haar expansion for exceptional levels in Statements 7 and 10. A closed two-copy finite-size supermatrix saddle for the full edge remains missing. [Disertori–Pinson–Spencer](../refs/disertori-2001-band-matrix-math-ph-0111047/paper.pdf) · [Shcherbina–Shcherbina](../refs/shcherbina-2016-transfer-1603.08476/paper.pdf) · [Disertori–Spencer–Zirnbauer](../refs/disertori-2009-quasi-diffusion-0901.1652/paper.pdf)

The closest asymptotic results compute costs of individual vectors. Belinschi–Collins–Nechita Theorems 5.2 and 6.2 give the one-copy minimum and the conjugate Bell output. Fukuda–Nechita Proposition 4.4 and Theorem 5.5 bound minimum-output additivity rates. Among the sources examined here, none gives a deterministic limit for the convex roof at the random flat state or identifies its equal, conjugate and independent pair limits. Statement 5 obtains both by uniformly approximating the optimised roof with normalised traces. [Belinschi–Collins–Nechita](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf) · [Fukuda–Nechita](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)

For the fixed-input channel formulation see Matsumoto–Shimono–Winter Theorem 1, Eq. (7), with the average held fixed before maximisation. Audenaert–Braunstein Proposition 1 and Lemma 1 supply the convex-roof dual and additivity tests. [Matsumoto–Shimono–Winter](../refs/matsumoto-2002-additivity-holevo-eof-quant-ph-0206148/paper.pdf) · [Audenaert–Braunstein](../refs/audenaert-2003-strong-superadditivity-quant-ph-0303045/paper.pdf)

::: {.statement title="6. What a fixed-block deficit implies for ordinary entanglement cost"}

Under [H2]{.usehyp}, $f_{n+l}\le f_n+f_l$ and almost surely
$$
 \limsup_m E_C(\alpha_m)\le f_*:=\inf_{n\ge1}f_n/n,\qquad
 \liminf_m (E_F-E_C)(\alpha_m)\ge f_1-f_* .
$$
If for some fixed conjugation pattern at length $n$ the limiting roof deficit $nf_1-f_n$ is $\Delta>0$, then ordinary binding is at least $\Delta/n$ in limit inferior. The same upper bound on cost holds for the fair, locally flagged mixture of $\alpha_m$ and $\bar\alpha_m$. A sufficient hypothesis for equality in the cost limit is that for every $\epsilon>0$ there is a finite $J$ such that eventually $\inf_n F_n(\alpha_m)/n\ge\min_{1\le j\le J}F_j(\alpha_m)/j-\epsilon$.

:::

::: proof
::: {.step #block-inf}
Tensoring optimal preparations gives subadditivity at every $m$, hence in the limit. For each fixed $n$, [in-ecost]{.node} gives $E_C(\alpha_m)\le F_n(\alpha_m)/n$. Use Statement 5 and take the countable infimum of these upper bounds. One-copy convergence allows subtraction. The readable flag averages the formation of the finitely many orientation words at fixed $n$ by [mc-meanfield]{.node}, Statement 4. Each has the same limit.
:::
::: {.step .qed}
The stated finite-length hypothesis gives the reverse limiting inequality by taking the limit in the finite minimum and then $\epsilon\downarrow0$. This uniformity has not been obtained. A bound on $E_C$ by the infimum of the **ray minima** would be false: at qubit half rank every minimum vanishes, while the uniform state costs a positive amount by [mc-largen]{.node}, Statement 1.
:::
:::

## The full lower edge can see terms beyond the limiting density

::: {.statement title="7. The unrestricted minimum also has a deterministic limit at each fixed length"}

Under [H2]{.usehyp}, for each fixed $n$, each fixed orientation word in the same isometry, and each Hermitian $K$ on $\mathbb C^{k^n}$, the full lower edge of $T_K$ tends almost surely to a deterministic $a_n(K;k,t)$ (the orientation is implicit). Convergence is uniform on every compact family of fields. Consequently
$$
 \lim_m m_n=\inf_{K=K^*}\big[a_n(K;k,t)+z(K)\big].
$$
The limit can depend on the orientation. A prescription for the edge uses the first $n+1$ coefficients of **smooth** averaged spectral statistics, including the leading term. Their supports may extend outside the limiting density. This existence statement does not identify the lower edge after removing precisely $L_0$, nor evaluate the full two-copy minimum.

:::

The [proof of Statement 7](#full-edge-proof) uses the weight of a single eigenvalue. Statements 8–14 below can be read before the details of the expansion.

## One copy can cost more to fill than its cheapest ray

::: {.statement title="8. One-copy bounds, and a strict gap for a qubit below half rank"}

Under [H2]{.usehyp} put $L_k(x)=h_2(x)+(1-x)\log_2(k-1)$, $u=1/k$, and $a=(\sqrt{t(1-u)}+\sqrt{u(1-t)})^2$ if $t+u<1$, $a=1$ otherwise. Then
$$
 L_k(a)=\lim m_1\ \le f_1(k,t)\le
 \min\{U(k,t), L_k(t+(1-t)/k)\},
$$
where $U(k,t)$ is the spectral-ensemble upper bound of [mc-largen]{.node}, Statement 11. For $k=2$ and $0<t<1/2$, write $a=1/2+\sqrt{t(1-t)}$, $C_t=1/[\pi t a(1-a)]$ and $\delta=\min\{(a-1/2)/2,(15/(32C_t))^2\}$. Then
$$
 f_1(2,t)\ \ge h_2(a)+\frac{1-h_2(a)}{a-1/2}\,\frac\delta2>\lim m_1 .
$$
The strict separation at $k=2,t=1/2,D_m=m$ already follows from the cost lower bound of [mc-largen]{.node}, Statement 1. Statement 5 gives the same one-copy formation limit for every rank sequence tending to that fraction. The qubit estimates separate formation from the minimum; they give no lower bound on formation minus cost.

:::

::: proof
::: {.step #isotropic-frame}
The equality on the left is Belinschi–Collins–Nechita Theorem 5.2, and an ensemble costs at least the minimum. The spectral-ensemble bound in the accepted node includes its normalisation. For the other upper bound, project every product basis vector $v=|a,b\rangle$ onto the support. Its weight is $\|Pv\|^2/D$ and the ensemble has mean $P/D$. For a fixed $v$ let $x=\|Pv\|^2$. The normalised projection has law $\sqrt x\,v+\sqrt{1-x}\,w$ where, conditionally on $x$, $w$ is uniform on the sphere of $v^\perp$ by stabiliser invariance. The entry $x$ tends in probability to $t$: its law is a sum of $D$ squared coordinates of an $N$-dimensional Haar vector, equivalently a ratio of sums of independent mean-one exponentials. The reduced matrix of $w$ tends to $I/k$ in probability by the same normalised Gaussian representation: each of the $k^2$ block inner products divided by $m$ tends to its mean, and omitting one entry changes the limit by zero. The cross term with $v$ has norm tending to zero since it uses only the $k$ entries at one Bob label. Thus the limiting eigenvalues of the projected ray are $t+(1-t)/k$ and $(1-t)/k$ repeated $k-1$ times. By exchangeability the expected ensemble price is $(N/D)\mathbb E[x s(Pv/\sqrt x)]\to L_k(t+(1-t)/k)$. Since $F_1$ is bounded and converges almost surely to a constant by Statement 5, expectation suffices here. This derives the actual price of the projected **product basis**; the spectral ensemble of Statement 11 uses a different choice of Bob vectors. [Belinschi–Collins–Nechita, Theorem 5.2 and Eq. (6)](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)
:::
::: {.step #direction-cap}
For a qubit output with larger eigenvalue $p$, measure a uniformly random direction $u$ on Alice. The probability $s_u$ of outcome $u$ is uniform on $[1-p,p]$, since the squared overlap of a random qubit with a fixed ray is uniform on $[0,1]$. Thus for $z\ge1/2$, $\mathbb E_u(s_u-z)_+=(p-z)_+^2/[2(2p-1)]$, interpreted as zero at $p=1/2$. For a fixed $u$ the same probability on an atom is the expectation of $B_u=T_{|u\rangle\langle u|}$. Convexity of positive part as a scalar function gives $(s_u-z)_+\le\langle(B_u-z)_+\rangle$. In **every** flat ensemble,
$$
 \mathbb E_{\rm ens}(p-z)_+^2\le 2\int \tau(B_u-z)_+\,du,
 \qquad \mathbb E_{\rm ens}p\le z+\sqrt{2\int\tau(B_u-z)_+\,du}.
$$
By the one-copy trace limit, the integral tends almost surely to $\int(x-z)_+\,d\nu_t(x)$. One can intersect almost-sure events on a countable dense set of $u$ and use uniform continuity: the trace of positive part is 1-Lipschitz in operator norm by eigenvalue interlacing. The compressed two-projection law $\nu_t$ for $0<t<1/2$ has density $\sqrt{(a-x)(x-1+a)}/[2\pi t x(1-x)]$ on $[1-a,a]$ without atoms. This is Fukuda–Nechita Proposition 2.9 Eq. (2.27), removing the ambient zero space and dividing by $t$. On $[z,a]$ for $z=a-\delta\ge1/2$, $x(1-x)\ge a(1-a)$ and $\sqrt{x-1+a}\le1$. This gives the sharper density coefficient $C_t/2$. We retain $C_t$ in the stated bound for $\delta$ and in its numerical comparison. Therefore the integral is at most $(4C_t/15)\delta^{5/2}$ and the limiting upper bound on the mean $p$ is $a-\delta/2$, by the chosen $\delta$. [Fukuda–Nechita, Proposition 2.9](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf)
:::
::: {.step .qed}
By the $p=\infty$ case of Belinschi–Collins–Nechita Theorem 5.2 the greatest possible qubit eigenvalue $a_m$ tends almost surely to $a$. On $[1/2,a_m]$ the binary entropy lies above the chord joining its endpoint values. Averaging the chord and using the preceding mean bound proves the displayed separation. The strict improvement uses the *amount of spectrum* near the edge seen by all flat preparations; the one-ray bound alone cannot provide it.
:::
:::

## What would settle the two-copy saving

::: {.hyp #H3}

Fix $(k,t)$. Work with prices on ordinary identical copies. For each desired accuracy $\epsilon>0$ choose a compact normalised two-site field net as in Statement 1 with $e_\eta+\delta\le\epsilon$. Suppose there are uniformly norm-bounded one-site matrices $H_m$ with $\liminf\tau H_m\ge f_1-\epsilon$ such that, for every field in this finite net,
$$
 \tau\big(H_m\otimes I+I\otimes H_m-C_K\big)_+\longrightarrow0
$$
almost surely. The choice of $H_m$, its uniform bound, and the net may depend on $\epsilon$. This is a condition on the **amount** and size of violations of a candidate price, measurable from ordinary spectra. If $H_m$ is a fixed polynomial in the one-use compressed units, each limit is given by the trace model in Statement 5.

:::

::: {.statement title="9. Conditional two-copy additivity under the trace condition H3"}

Under [H2]{.usehyp} and [H3]{.usehyp}, $f_2=2f_1$, for both identical and conjugate copies. Independently of H3, any fields $K=A\otimes I+I\otimes B$ have additive lower edges. More generally the full and complementary edges agree asymptotically for $K=cI+uA\otimes I+wI\otimes B+vA\otimes B$, with $c,u,w,v$ real and $A,B$ Hermitian, after removing *any* $o(D_m^2)$-dimensional subspace. This restricted class has its exact full edge at a product across sites. The conclusion $f_2=2f_1$ by itself concerns two-copy formation only.

:::

::: proof
::: {.step #repair}
Subtract from $H_m\otimes I+I\otimes H_m$ the sum of the positive defects in H3. This gives a common minorant for the entire net, at trace cost tending to zero because the net is fixed before $m\to\infty$. The difference between net and exact formation is at most $\epsilon$. Thus $f_2\ge2f_1-3\epsilon$; send $\epsilon$ to zero and use product preparations. Statement 5 handles every orientation.
:::
::: {.step .qed}
The restricted field compresses to the same bilinear polynomial in $T_A\otimes I$ and $I\otimes T_B$ (use the partner's adjoint channel for $B$). These commute and all eigenvalues are $c+ux+wy+vxy$ for eigenvalues $x,y$ of the two one-site matrices. Its minimum over the rectangle of their spectral intervals is at a corner, attained by a product of eigenvectors. The one-site spectral measures converge, with both edges in the support of the limiting measure by one-copy strong convergence and faithfulness (a nonempty neighbourhood of a spectral point has positive trace). Each fixed neighbourhood of a minimising limiting corner therefore has a positive fraction of tensor eigenvectors, whether or not the two matrices are statistically independent. Interlacing after deletion of $o(D_m^2)$ dimensions preserves the limiting edge. For $v=0$ the product partition functions also factor.
:::
:::

An alternative sufficient hypothesis for the **scalar** approach in D is that for every field on each compact net the compression to $L_0^\perp$ has lower edge plus $z(K)$ at least $2f_1-o(1)$. Then Statements 1 and 3 give the same conditional conclusion. Matching a putative spatial edge off that sector would still require evaluating the resulting entropy or proving a valid product-price bound. A lower bound $2\lim m_1$ alone falls short if $f_1>\lim m_1$, as happens in Statement 8. H3 drops both the full edge requirement and the need to identify every exceptional ray. The opposite sign, $f_2<2f_1$, would give the explicit transfer of Statement 6. The current finite-block evidence decides neither sign in the Bell-violating range.

::: {.statement title="10. Existence of the edge after deleting the proposed Bell sector"}

Under [H2]{.usehyp}, on the conjugate pair and for each fixed $K$, the bottom eigenvalue of the compression of $T_K$ to $L_0^\perp$ has an almost-sure deterministic limit $a_\perp(K)$. Convergence is uniform on compact field sets. In particular the minimum entropy off $L_0$ has a deterministic limit given by Statement 1 with $a_\perp$ as its edge. Neither equality to the spatial bulk edge nor additivity of this new limit is assumed. The construction below gives it as an increasing limit of full edges with a penalty.

:::

The [proof of Statement 10](#complement-edge-proof) also computes the limiting inner products of the compressed matrix units, used in Statements 11 and 14.

## Why the cheapest rays cannot fill a Bell-violating support

The direction average of Statement 8 loses too much information for $k\ge3$. A uniform complex direction has squared overlap at least $1-\eta$ with a fixed ray with probability $\eta^{k-1}$ (normalise $k$ independent complex Gaussians). Below the product threshold the fraction of eigenvalues within $h$ of a regular upper edge is of order $h^{3/2}$. With angular squared error of order $h$, comparing these powers forces a deficit in the qubit argument only for $k=2$. Bob can instead perform a measurement that depends only on the support. Its observable is $R_B=\operatorname{Tr}_A P$, with $0\le R_B\le kI$. A ray with a nearly maximal probability on some Alice direction has a larger reading of $I\otimes R_B$ than the flat state. The direction may vary arbitrarily from atom to atom. This gives a one-copy separation even at the rank fractions where the conjugate Bell test violates additivity.

::: {.statement title="11. A strict one-copy separation at every fraction up to the product-vector threshold"}

Under [H2]{.usehyp}, for $0<t\le1-1/k$, one has $f_1(k,t)>L_k(a)=\lim m_1$. Here is one explicit positive variational bound. Put $r=k-1$, $r_0=kt+(1-t)/k$, and
$$
 d_0=a(a-t)+(1-a)(1-a-t)/r-(1-t)/k .
$$
Let $h=2^{-j}$ for the smallest positive integer $j$ for which $h<(a-1/k)/4$, $4k\sqrt{2h}+2kh<d_0/8$, and
$$
 k\,\mu_{1/k,t}([a-h,a])<d_0^2/(400000k^2\ln 9).
$$
Use the ambient two-projection law in [mc-largen]{.node}, Statement 11 (equivalently Fukuda–Nechita Eq. (2.27)). It has no atom at $a$ in this range, including the endpoint. Put $s=h d_0^2/(4096k^2)$ and define
$$
 e=\min\{H(p)-L_k(a):\ p\text{ a probability vector of length }k,\;
 \sum_i\sqrt{p_i}\ge\sqrt{k(1-t)},\ \max_i p_i\le a-s\}.
$$
Then $d_0\ge t/k$, $e>0$, and $f_1\ge L_k(a)+e\,d_0/(2r_0+d_0)$. The explicit constant serves a qualitative purpose by guaranteeing a positive gap. At the qubit quarter fraction the band construction gives a gap of about $3.46\cdot10^{-12}$ bit, while the simpler estimate in Statement 8 gives $3.95\cdot10^{-4}$ bit. [Numerical evaluation](../runs/mc-edge/checks.json)

:::

**Lemma (Bob’s reading on a top band).** Use the $h,r_0,d_0$ of Statement 11 and $D=\lfloor tkm\rfloor$. For a fixed unit vector $u$ on Alice let $B_u=W^*(|u\rangle\langle u|\otimes I)W$. Almost surely every unit ray in the spectral band $|B_u-a|\le h$ reads at least $r_0+3d_0/4-o(1)$ on $I\otimes R_B$ after applying $W$. The error is uniform over rays in that band. This also holds simultaneously for any fixed finite list of directions.

::: proof
::: {.step #bob-bias}
The flat mean reading is $D^{-1}\operatorname{Tr} R_B^2\to r_0$: sum the diagonal of the Gram limit in Statement 10 and divide by $t$. Fix one Alice direction and separate its Bob block $Q$ (dimension $m$) from the others (dimension $rm$). For this proof one may take $D=\lfloor tkm\rfloor\le rm$: Statement 5 and the one-copy minimum limit transfer the claimed numerical gap to any admissible ranks.

Let $\lambda_j$ be the eigenvalues on the support of $PQP$. In an orthonormal eigenbasis its inclusion has columns
$$
 w_j=\sqrt{\lambda_j}\,|1\rangle u_j+\sqrt{1-\lambda_j}\,y_j .
$$
The $u_j$ with nonzero coefficient are orthonormal in $Q$ and the $y_j$ are orthonormal in $Q^\perp$ for the occupied coefficients. These assertions follow by taking inner products after projecting the eigenvectors into the two summands. Write the names of projections also for their ranges and $x_+=\max(x,0)$. Almost surely the dimensions of $P\cap Q$, $P\cap Q^\perp$, $P^\perp\cap Q$ and $P^\perp\cap Q^\perp$ are respectively
$$
 (D+m-N)_+,\quad (D-m)_+,\quad (m-D)_+,\quad (N-D-m)_+.
$$
Indeed the $m$ and $rm$ row blocks of a Gaussian basis matrix for $P$ have full possible rank. Their kernels give the first two dimensions, and the kernels of their adjoints give the other two. Thus $P\cap Q=0$ at the ranks used here, so no $\lambda_j=1$. With the intersection dimensions fixed, the block-column form maps any projection with these angles to any other by one basis rotation in each block. The conditional law given the angles is invariant on this single orbit, hence is the image of the product Haar measure on $U(m)\times U(rm)$. This justifies using independent block rotations even when an angle is repeated.

Take the band $|\lambda_j-a|\le h$ and replace each of its angles by $a$ in that column formula. The inclusion changes by operator norm at most $\sqrt{2h}$ and the projection by at most $2\sqrt{2h}$ (the column differences are mutually orthogonal). Hence each corresponding unit ray in the band changes its reading by at most $4k\sqrt{2h}$, using $\|\operatorname{Tr}_A X\|\le k\|X\|$ on Hermitian $X$. For the flattened angles every prescribed combination of band columns has the same mean reading over the independent rotations as a single column: make the same change of band basis in both frames. For that column put $U=uu^*$, $Y=\operatorname{Tr}_{\mathbb C^r}yy^*$. Its Bob state is $aU+(1-a)Y$. Write $P'$ for the flattened projection. Given $u,y$, the two diagonal blocks have conditional means $aU+c_1(I-U)$ and $(1-a)yy^*+c_2(I-yy^*)$ before tracing out the $r$ labels of the second block. Here $c_1=(\operatorname{Tr}QP'-a)/(m-1)$ and $c_2=(\operatorname{Tr}(I-Q)P'-(1-a))/(rm-1)$. Their deviations from $t$ are at most $h+o(1)$: the original normalised block traces tend to $t$ by Statement 5 and flattening changes each mean eigenvalue by at most $h$. In these expressions replacing $c_1,c_2$ by $t$ changes the conditional mean reading by at most $2kh+o(1)$, since the partial traces of the two positive complement projectors have norms at most $1,r$.

The independent Haar vectors give $\mathbb E\operatorname{Tr} UY=1/m$ and $\mathbb E\operatorname{Tr}Y^2=(r+m)/(rm+1)\to1/r$. For the latter, the two-copy mean of $yy^*$ is $(I+\mathrm{Swap})/[rm(rm+1)]$ by unitary invariance on the symmetric subspace, and tracing against the Bob swap gives the formula. Thus the mean band reading after the replacement tends to
$$
 kt+(a-t)a+(1-a-t)(1-a)/r=r_0+d_0 .
$$
Inserting $ka=1+t(r-1)+2\sqrt{rt(1-t)}$ gives $k d_0/t=3-4t+2(r-1)\sqrt{t(1-t)/r}$. This is concave in $t$, and at the endpoints $0,r/k$ its continuous values are $3,1$. This proves $d_0\ge t/k$. Also $d_0\le k$ by the bound on the reading (or the explicit formula).
:::
::: {.step #uniform-band .qed}
The mean just computed controls **every** direction inside a sufficiently narrow band for each fixed Alice test. Its dimension $M$ satisfies $M/m\to k\mu_{1/k,t}([a-h,a])$ by the two-projection law: the ambient eigenvalue measure has a continuous part there and no endpoint atom. For a fixed flattened band ray the reading is $4k$-Lipschitz in the two Haar rotations with their joint Hilbert–Schmidt metric: the unit ray changes by at most the rotation distance, and the projection by at most twice that distance in operator norm. Meckes–Meckes Corollary 17 gives tail $2\exp[-m d_0^2/(49152k^2)]$ for deviation $d_0/16$. A Euclidean $1/4$-net on the unit sphere of $M$ complex coordinates has size at most $9^{2M}$ by packing disjoint balls. A Hermitian quadratic form differs from its fixed scalar mean in operator norm by at most twice the largest absolute net deviation, since replacing a unit vector by a net point changes its expectation by at most half that norm. Conditional on the angles satisfying the specified dimension cutoff, the union bound is summable in $m$. That cutoff holds eventually almost surely by the strict choice of $h$. Together with the flattening and mean errors this gives a lower bound $r_0+3d_0/4-o(1)$ on the reading of every original band ray. An empty band requires no test. [Fukuda–Nechita, Proposition 2.9](../refs/fukuda-2014-additivity-rates-ppt-1411.6881/paper.pdf) · [Meckes–Meckes, Corollary 17](../refs/meckes-2012-spectral-measures-1210.2681/paper.pdf)
:::
:::

**Proof of Statement 11.**

::: proof
::: {.step #shape-contact}
Every limiting output spectrum satisfies the displayed square-root constraint. Indeed for any real diagonal field $x$ and $w>\max x_i$, its upper edge is at most $w-(1-t)/[k^{-1}\sum_i(w-x_i)^{-1}]$, by Statement 4 on $-x$. The bound applies in the eigenbasis of a chosen sequence of outputs, by the compact-net argument of Statement 7 at one copy. If $p$ is a limiting spectrum, take $w=0$, $x_i=-1/\sqrt{p_i+\epsilon}$ and then $\epsilon\downarrow0$ in the resulting bound on $p\cdot x$. This gives the constraint, including zero components.

Its entropy minimiser is unique up to permutation, with one large entry $a$ and all the rest equal. The extremal values are also in Sakai–Iwata, Theorem 2 at order $1/2$. Here is a direct equality argument. At $t=1-1/k$ only a point mass minimises entropy. Otherwise $1<R=\sqrt{k(1-t)}<\sqrt k$. At a minimum $\sum\sqrt p=R$, since a transfer towards a larger entry can decrease entropy strictly whenever there is slack. No such minimum has a zero entry. To see this if two positive entries are unequal, transfer mass $c\epsilon$ from the smaller to the larger and mass $\epsilon^2$ from the larger to a zero. The change in the square-root sum is $\epsilon-O(c\epsilon)-O(\epsilon^2)>0$ for fixed sufficiently small $c$, whereas the entropy falls linearly in $c\epsilon$ up to $O(\epsilon^2|\ln\epsilon|)$. If the positive entries are all equal and there is a zero, use a transfer $c\sqrt\epsilon$ between two equal entries instead: the square-root sum loses $O(c^2\epsilon)$ and the entropy drops by a strictly positive multiple of $c^2\epsilon$, by their second derivatives. There must be at least two positives because $R>1$.

Write $y_i=\sqrt{p_i}$. Minimise $\sum b(y_i)$ for $b(y)=-y^2\ln y^2$ at fixed $\sum y_i^2=1$, $\sum y_i=R$. These constraints are regular, since not all $y_i$ agree. Stationarity gives $b'(y_i)=2\alpha y_i+\beta$. The derivative $b''(y)=-4\ln y-6$ is strictly decreasing, so there are at most two positive roots. At the larger root $b''<2\alpha$ by the secant-slope identity. If it occurred twice, the tangent exchanging those two coordinates would have negative second variation, contradicting minimality. Solving the two constraints with one large entry gives exactly $a$ of Statement 8. Compactness gives $e>0$, and the uniform vector ensures feasibility. [Sakai–Iwata, Theorem 2](../refs/sakai-2016-extremal-entropy-1601.07678/paper.pdf) · [Belinschi–Collins–Nechita, Theorem 5.2](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf)
:::
::: {.step .qed}
Use the band lemma and choose a finite $s$-net of Alice's rank-one projectors in operator norm. Almost surely all net tests satisfy the band bound and have top eigenvalue at most $a+s$ eventually, by one-copy convergence; one may also take them all at most $a+h$ since $s<h$. Any ray with Alice eigenvalue at least $a-s$ then has expectation at least $a-2s$ on some net test. Its squared component below the band is at most $3s/(h+s)$ by the preceding top bound, and there is no component above it. Normalised projection to the band changes the Bob reading by at most $2k\sqrt{3s/h}<d_0/8$. Thus all such rays read at least $r_0+d_0/2$ eventually. The flat state reads $r_0+o(1)$ and the observable is positive, so asymptotically at least the fraction $d_0/(2r_0+d_0)$ of every ensemble has largest Alice eigenvalue below $a-s$. By the first step and compactness each of those rays costs at least $L_k(a)+e-o(1)$, uniformly (otherwise take a converging subsequence of spectra). All remaining rays cost at least $L_k(a)-o(1)$. Average to obtain the result.
:::
:::

In particular $g(k,t)>0$ in [mc-largen]{.node}, Statement 4, requires $L_k(a)>0$, so **all its strict Bell-violating fractions** lie in Statement 11. For them, additivity of a putative complementary *minimum* at $2L_k(a)$ could never, on its own, give the desired two-copy *formation* lower bound $2f_1$. The physical observable $I\otimes R_B$ is the negative Bell field applied to the identity, up to scale, as in Statement 4. It independently tests which one-copy edge vectors the uniform mean can afford.

::: {.statement title="12. A quantitative cost consequence for the locally flagged state"}

Let $s_B=L_{k^2}(t+(1-t)/k^2)$ and $q=2f_1(k,t)-s_B$ under [H2]{.usehyp}. For the equal, locally readable flag $\omega_m$ on $\alpha_m$ and $\bar\alpha_m$, if $q>0$ then almost surely
$$
 \liminf_m D_m^2\log_2 D_m\,(E_F-E_C)(\omega_m)\ \ge q^2/8 .
$$
In particular this holds even at interior fractions $0<t<1-1/k$ with $g(k,t)=2L_k(a)-s_B=0$. For any $k$ for which $g(k,\cdot)$ is positive somewhere, there are also fractions with $g<0$ where this flag binds at every sufficiently large finite size. These are size-dependent lower bounds. They give no positive limiting binding for the flag or for the ordinary Haar flat state.

:::

::: proof
::: {.step #flag-filter}
Put $D=D_m$, $F=E_F(\alpha_m)$ and let $s_*$ be the entropy of the paired Bell ray. The filter proof of [mc-largen]{.node}, Statement 4, step “pair-conversion”, gives for $0<\eta<1$, $L=\log_2(k/\eta)$ and $0\le h\le1$,
$$
 2F-E_F(\alpha_m\otimes\bar\alpha_m)
 \ge 2\log_2(1-\eta)+[2h(2F-s_*)-2Lh^2]/D^2 .
$$
To check the substitution of $F$ for the ray minimum, that proof smooths the optimal one-site ensemble's reference states and denotes their mean cross entropy by $C\in[F,F-\log_2(1-\eta)]$. The linear gain is $2h(2C-s_*)/D^2$, bounded below by the term displayed here. The other terms use the same uniform $L$. Choose $h=(2F-s_*)/(2L)$ for all sufficiently large $m$ and $\eta=D^{-2}(1+\log_2 D)^{-2}$. This also gives $\liminf D^2\log_2D\,[2F-E_F(\alpha_m\otimes\bar\alpha_m)]\ge q^2/4$ on taking the limit below. Indeed $2F-s_*\to q$ by Statement 5 and Belinschi–Collins–Nechita Theorem 6.2. The flag's binding is at least half the pair deficit by the sorting or exact flag identity in that node. Since $L/\log_2D\to2$ and $D^2\log_2D\log_2(1-\eta)\to0$, this gives the claimed coefficient. The finite conversion is the accepted node's filter; the actual one-copy price and cutoff sharpen its constant.
:::
::: {.step #one-copy-price-continuity}
The one-copy price $f_1(k,t)$ is continuous for $0<t<1$. On a compact subinterval each one-site limiting trace of a word in the compressed units is continuous in $t$, by expanding centred words and normalising by $t$. Fix a desired error. Statement 1 chooses the field cutoff and finite net using only $k$ and that error. For this list Statement 5 chooses the penalty, number of iterations and polynomial approximations using the list size and price bound, all independent of $t$. Consequently $f_1$ is a uniform limit on the subinterval of continuous functions of those traces.
:::
::: {.step .qed}
By Statement 11, $q=g+2(f_1-L_k(a))>g$ on the stated interval. Now $g$ is continuous, is strictly negative for small positive $t$ (Taylor expand $L_k$ at $1/k$: $g=-4t/\ln2+O_k(t^{3/2})$), and real analytic up to the open threshold. At a first crossing into a region with positive $g$, $q>0$ persists on both sides by continuity. In particular nearby negative $g$ still allows strictly positive finite flag binding. The assertion concerns that flag; the only transfer to ordinary cost given here is the **order-one** fixed-block transfer of Statement 6.
:::
:::

## The regularised cost concentrates before any block limit is taken

::: {.statement title="13. A Gaussian tail for the ordinary cost, uniform in the block length"}

Under [H2]{.usehyp} put $J_k=\pi\sqrt{\ln^2(2k)+2\ln(2k)+2}/\ln2$. For $Z_m=E_C(\alpha_m)$ or $F_n(\alpha_m)/n$ at any $n$, and every $u>0$,
$$
 \Pr\{|Z_m-\mathbb E Z_m|\ge u\}\le
  2\exp[-kmD_m u^2/(12J_k^2)] .
$$
For $Z_m=(E_F-E_C)(\alpha_m)$ the same bound holds with $2J_k$. For a median $M_m$, either one-sided tail gives $|M_m-\mathbb E Z_m|\le J_k\sqrt{12\ln 2/(kmD_m)}$ for the individual cost (twice that for the gap). Equivalently $\Pr(|Z_m-M_m|\ge u)\le 4\exp[-kmD_m u^2/(24J_k^2)]$ for the individual cost, using $(u-a)_+^2\ge u^2/2-a^2$. Thus the cost and its binding gap differ from their deterministic means by $o(1)$ almost surely. A limit for the means of the regularised quantities remains open. This sharpens the continuity-based self-averaging route in the [parallel exploration, Statement A](../explore/large-n/susy.md). The bound is valid for each choice of block length, including a prescribed sequence $n(m)$.

:::

::: proof
::: {.step #conditional-speed}
Along a unit-speed great circle of pure amplitudes consider the state $\rho$ on $AX$, $\dim A=k$, obtained by discarding any other systems. Its conditional entropy is $S(AX)-S(X)$; it can be negative, for example $-1$ bit for a Bell pair. Put $D_X=I_A\otimes\rho_X$. The derivative of the conditional entropy is the real inner product of the amplitude derivative with $-2[(\ln\rho-\ln D_X)\otimes I]\psi/\ln2$, by the same spectral differentiation as in Statement 3. Logs on null spaces may be assigned arbitrary finite values there; $\psi$ has no component in those spaces, and the derivative of $x^2\ln x^2$ vanishes at zero.

To bound the squared norm, diagonalise $\rho$ and $D_X$ with positive occupied eigenvalues $p_i,q_j$ and eigenvectors $i,j$. Give $(i,j)$ probability $p_i|\langle i|j\rangle|^2$. The support of $\rho$ lies in that of $D_X$. Then $\operatorname{Tr}\rho(\ln\rho-\ln D_X)^2=\mathbb E\ln^2(p_i/q_j)$, expanding the square in the two bases. Both exponential moments satisfy
$$
 \mathbb E(q_j/p_i)\le\operatorname{Tr}D_X=k,\qquad
 \mathbb E(p_i/q_j)=\operatorname{Tr}(\rho D_X^{-1}\rho)\le k.
$$
Indeed $\rho\le kD_X$: decompose a test vector into its $k$ Alice-basis components and apply squared Cauchy–Schwarz to their images under $\sqrt\rho$. The Alice block diagonal is bounded by $D_X$, since each diagonal block is a positive summand of $\rho_X$. On the occupied space $D_X^{-1/2}\rho D_X^{-1/2}\le kI$, hence $\rho D_X^{-1}\rho\le k\rho$. Markov on either tail gives $\Pr(|\ln(p_i/q_j)|>v)\le\min(1,2ke^{-v})$. The integral of $2v$ against this tail is $\ln^2(2k)+2\ln(2k)+2$. Integrate the derivative along the shortest great circle between purifications, whose length after a phase choice is at most $\pi/2$ times the original Euclidean distance. The conditional entropy difference is at most $J_k$ times that distance, independent of $\dim X$.
:::
::: {.step .qed}
For two isometries $W,W'$ start with the same optimal *input* ensemble for the uniform state on $D^n$. Replace one site's isometry at a time. On each pure atom the marginal of the other Alice sites is identical at the two ends of this replacement: tracing out the changed site after either isometry is the original partial trace. The entire change in leg entropy is therefore the change in conditional entropy of the changed Alice site given the rest. By the preceding step its mean magnitude is at most $J_k\|W-W'\|_{\rm HS}/\sqrt D$: average the squared pure-vector displacement first and use the exact one-site marginal $I/D$ of the input ensemble. Telescope, divide by $n$, then reverse the isometries using the other optimal ensemble. The resulting Lipschitz constant is uniform in $n$ and survives taking the infimum defining $E_C$. The first columns' Hilbert–Schmidt distance is bounded by the distance of the unitaries. Meckes–Meckes Corollary 17 gives both tails and their summability. The difference of the two prices has at most twice the Lipschitz constant. On the house disc there is no random isometry and the binding is identically zero. [Meckes–Meckes](../refs/meckes-2012-spectral-measures-1210.2681/paper.pdf)
:::
:::

Winter Corollary 4 and Berta–Lami–Tomamichel Proposition 8 give continuity of entanglement cost in trace distance, with the smaller local dimension. Liu–Kanitschar–Arqand–Tan Theorem 1 gives angular Lipschitz continuity for quantum–classical conditional entropy and discusses the fully quantum case. Meckes–Meckes Theorem 15 proves the log-Sobolev constant $6/N$ for Haar measure with the Hilbert–Schmidt metric, and Corollary 17 gives the one-sided exponent $-Nu^2/(12L^2)$ at Lipschitz constant $L$. This supplies the group constant left for verification in the parallel note. The rougher constant in the derivative estimate above allows arbitrary quantum conditioning. The cost application here uses the common flat input on every hybrid, which yields the factor $1/\sqrt D$ without a trace-distance-to-purification conversion. [Winter](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf) · [Berta–Lami–Tomamichel](../refs/berta-2024-continuity-2408.15226/paper.pdf) · [Liu et al.](../refs/liu-2022-angular-entropy-2210.04874/paper.pdf)

## An explicit paired ray cheaper than the Bell input

::: {.statement title="14. Projecting Bob's observable beats the Bell trial by a fixed amount"}

Under [H2]{.usehyp} put $d=k^2$, $b=t+(1-t)/d$ and $v=(d-1)t^2(1-t)/d^2$. Both are positive. On $V\otimes\bar V$, use the two-dimensional span of the physical matrices $P$ and $P(I_k\otimes\operatorname{Tr}_A P)P$. Maximise the Alice Bell probability over its Hilbert–Schmidt unit sphere. Almost surely that probability tends to
$$
 \beta=\frac{b+\ell+\sqrt{(b-\ell)^2+4v}}2,
 \qquad \ell=\frac{1+2t+(d-4)t^2}{d}.
$$
The entropy of the resulting ray tends to $L_d(\beta)$. In particular
$$
 \limsup_m m_2(V_m\otimes\bar V_m)\le L_d(\beta)<L_d(b).
$$
The negative Alice Bell field has full limiting lower edge at most $-\beta$. The optimiser within the two-dimensional span has limiting squared projection onto $L_0$ equal to $v/[v+(\beta-b)^2]$, strictly between zero and one. The second matrix alone, after normalising, has squared component outside $L_0$ tending to $v/(b^2+v)$ and Alice Bell probability at least $b+v/b-o(1)$. The value $-\beta$ is a variational bound. Locating the full edge relative to the bulk still requires another estimate. The entropy witness improves the conjugate minimum even at some fixed fractions where the Bell input itself fails. It remains a single ray for purposes of flat formation.

:::

::: proof
::: {.step #weyl-variance}
Let $C=-T_{-|\Omega_k\rangle\langle\Omega_k|}\in[0,I]$ and let $\Omega$ be the normalised input Bell vector. In paired matrix coordinates $C\Omega$ is $W^*(I\otimes R_B)W/(k\sqrt D)$, so its physical normalisation is the second trial matrix. To compute its norm, use the $d=k^2$ Alice unitaries $u_{ij}|a\rangle=\exp(2\pi i ja/k)|a+i\bmod k\rangle$. They are orthogonal for the trace inner product, and summing their conjugations on the matrix units gives $I\otimes R_B=k^{-1}\sum_g u_g P u_g^*$. In the one-copy limit the projections $p_g=u_g p u_g^*$ are free and have trace $t$. To check freeness, a centred polynomial in $p_g$ is a multiple of $u_g(p-tI)u_g^*$. In an alternating word the interior products $u_g^*u_h$, $g\ne h$, have trace zero. Cycle the outside unitaries together; centre their product, treating its scalar part separately. Both alternating centred traces vanish by freeness of $p$ and the Alice algebra, including the term in which the exterior product was scalar. This is the matrix-unit generalisation of the Pauli argument in [mc-largen]{.node}, Statement 1.

On the range of $p=p_0$ with trace divided by $t$, the image of the input identity under $C$ is $c=d^{-1}(p+\sum_{g\ne0}p p_g p)$. Its mean is $b$. Each compressed $p p_g p$ has variance $t^2(1-t)$, and distinct such terms have zero covariance: expand their centred first and second moments using freeness, or use Nica–Speicher Eq. (1.15) multiplying a second cumulant by $t$. Therefore the variance of $c$ is $v$. Equivalently $\langle\Omega,C\Omega\rangle\to b$ and $\langle\Omega,C^2\Omega\rangle\to b^2+v$. This calculates a higher Bell moment than the Bell-output spectrum in Belinschi–Collins–Nechita Theorem 6.2 or the Bell lower estimate of González-Guillén–Junge–Nechita Theorem 4.2. [Nica–Speicher](../refs/nica-1996-multiplication-funct-an-9604011/paper.pdf) · [Belinschi–Collins–Nechita](../refs/belinschi-2012-almost-one-bit-1305.1567/paper.pdf) · [González-Guillén–Junge–Nechita](../refs/gonzalez-guillen-2018-spectral-gap-random-channels-1811.08847/paper.pdf)
:::
::: {.step #bell-third-moment}
Write $h=c-bp=d^{-1}\sum_{i\ne0}p(p_i-tI)p$, with corner norm $\sqrt v$, and $\gamma_g(x)=u_g x u_g^*$. On supported physical matrices the action of $C$ is $x\mapsto d^{-1}\sum_g p\gamma_g(x)p$ by the same twirl of Alice's matrix units. The phases of Weyl multiplication cancel in conjugation, so $\gamma_g(p_j)=p_{g+j}$. The diagonal matrix element on the centred unit vector is thus the mean over $g$ of $\tau(h\gamma_g(h))/(tv)$, where $\tau$ is the ambient trace. For $g=0$ the summand is one. For each $g\ne0$ expand the two centred factors. Up to the prefactor $d^{-2}$ the terms are
$$
 \tau\big(p(p_i-tI)p\,p_g(p_j-tI)p_g\big),\qquad i\ne0,\quad j\ne g.
$$
An index occurring only once as a centred factor gives zero. For $i=j\notin\{0,g\}$ the two occurrences contract to $t(1-t)\tau(pp_g)^2=t^5(1-t)$ by freeness. There are $d-2$ such choices. The remaining case $i=g,j=0$ contributes $2t^4(1-t)^2$. Indeed it equals $\tau((pp_g)^3)-2t\tau((pp_g)^2)+t^2\tau(pp_g)$. The three mixed moments are $t^4(5-6t+2t^2),2t^3-t^4,t^2$ in descending order. These follow from the first three cumulants $t,t(1-t),t(1-t)(1-2t)$ of a projection and the compression rule used above. Divide by $d^2tv$, sum over $g$ and divide by $d$ to obtain $\ell$.

Consequently the compressed two-by-two matrix in the orthonormal basis formed by $\Omega$ and its normalised centred image has limit $\left(\begin{smallmatrix}b&\sqrt v\\\sqrt v&\ell\end{smallmatrix}\right)$. Its top eigenvalue is $\beta>b$ and the squared first coordinate tends to $v/[v+(\beta-b)^2]$. Every matrix entry computed here is a trace of a fixed one-site polynomial and converges almost surely by the one-copy trace law. Equivalently the centres and normalisations in the finite calculation can be taken from the actual draw.
:::
::: {.step #outside-alice}
The inner products of $C\Omega$ with the normalised columns $\operatorname{vec}(T_{ac})/\sqrt D$ have deterministic limits by Statement 5: these are traces of fixed one-site polynomials. As a linear functional of the Alice test matrix the limiting inner product is invariant under every fixed Alice basis change. Indeed $R_B$ is unchanged by that change, the support law is invariant and the limits are deterministic. Such a linear functional is proportional to trace (test the units with diagonal phase rotations and permutations). The same holds for $\Omega$ in place of $C\Omega$, and testing the identity fixes the proportionality for their difference to zero in $C\Omega-b\Omega$. The columns' limiting Gram matrix is strictly positive by Statement 10. Consequently the orthogonal projection of $C\Omega-b\Omega$ onto their span tends to zero in norm, whereas $\|C\Omega-b\Omega\|^2\to v$. This is an explicit component outside the proposed Alice trial sector.
:::
::: {.step .qed}
The entire Alice density of the two-dimensional optimal ray converges entry by entry, by the same one-site trace convergence. To see the polynomial dependence, both trial matrices are polynomials in $P$ and in its Alice matrix-unit twirl, and an Alice-pair matrix element is the trace of their product with one unit inserted on the left and another on the right, divided by $D$. The coefficients of the compressed top eigenvector can be chosen real with positive first coordinate and also converge. Conjugating Alice by a fixed unitary carries the trial equivariantly to the trial for the rotated support. It follows that its deterministic limiting Alice density commutes with every $u\otimes\bar u$. The only such Hermitian matrices are scalar on the identity ray and on its orthogonal complement of traceless matrices. For an elementary verification, a map on matrices commuting with conjugations by diagonal phases must preserve each off-diagonal matrix-unit line and the diagonal subspace. Permutations give a common scalar on all off-diagonal units and a common scalar on diagonal differences. A two-letter real rotation through $\pi/4$ interchanges a diagonal difference with the sum of the two off-diagonal units, equating the two scalars. The identity spans the remaining line. The Bell probability fixes the first eigenvalue at $\beta$ and all the rest at $(1-\beta)/(d-1)$, giving the entropy $L_d(\beta)$. Belinschi–Collins–Nechita Theorem 6.2, used in Statement 4, gives the Bell input entropy limit $L_d(b)$, and $L_d$ decreases strictly above $1/d$.

For the second matrix alone, Cauchy–Schwarz for the positive spectral measure of $C$ on $\Omega$ gives $\langle C^3\rangle/\langle C^2\rangle\ge\langle C^2\rangle/\langle C\rangle\to b+v/b$. The left side is exactly its Alice Bell probability. The exterior norm from the preceding step gives the claimed fractions for this ray and the optimising combination. At an interior crossing $g(k,t)=0$ the improved trial beats twice the limiting minimum strictly, hence the same is true on some neighbouring fractions with $g<0$ as in Statement 12. This says nothing about a cheap frame on a positive fraction of the pair support. On the house span $R_B=I$, so the new trial is just the Bell ray and the exterior component is zero.
:::
:::


Fukuda–Nechita Theorems 4.3 and 5.2 compare sequences of prescribed inputs with the contraction parameters of their Eq. (43). In the calculation here the second trial matrix is selected after observing the same channel used on both sites. The Wick or Haar expectations with a prescribed input therefore cannot be substituted for its correlated moments. [Fukuda–Nechita](../refs/fukuda-2012-well-behaved-inputs-1212.1630/paper.pdf)

**An explicit fraction with opposite signs.** At $k=183$ and $t=1/10$, twice the limiting one-use minimum minus the Bell input entropy lies in $[-8705,-8704]$ billionths of a bit. For the optimised two-dimensional trial the corresponding interval is $[26716,26717]$. Almost surely, for all sufficiently large $m$, the conjugate minimum therefore violates additivity at this fixed fraction even though the Bell input costs more than twice the minimum.

The gain is small. At this fraction the Bell probability increases by $2.99\cdot10^{-6}$ and the entropy decreases by $3.54\cdot10^{-5}$ bit. On the comparison window $0.01\le t\le0.6$, the numerically optimised gains in bits (Bell, then the two-dimensional trial) are $(-6.29,-5.89)\cdot10^{-4}$ at $k=182$ and $(1.77,2.18)\cdot10^{-4}$ at $k=183$. At $k=182$ the negative numbers describe an interior peak. The supremum over *all* fractions is zero, approached as $t\downarrow0$ and as $t\uparrow1$. The smallest Alice dimension for which this trial gives a strictly positive gain remains **183**. An interval check over every fraction and every smaller dimension is given [below](#threshold-check); the positive example above supplies the other direction. The improvement extends the rank fractions at the same dimension. Whether the flat state binds there remains open. [Numerical peaks and interval record](../runs/mc-edge/threshold.json)

Both intervals enclose the analytic limiting expressions using rational arithmetic. The square roots use enclosing dyadics obtained by integer square root. To enclose $\ln x$, first scale $x$ by a power of two to $1\le y\le2$, set $z=(y-1)/(y+1)$ and sum $2\sum_{j=0}^{r-1} z^{2j+1}/(2j+1)$. The positive remainder is at most $2z^{2r+1}/[(2r+1)(1-z^2)]$. Apply the same rule to $\ln 2$, use monotonicity of $L_j$ on the tested interval, and round each final bit interval outwards. A second checker uses rational bisection on the two-by-two characteristic polynomial and bounds $\int_1^y dx/x$ independently between its midpoint and trapezoidal sums. It checks both strict signs. [Rational interval record](../runs/mc-edge/checks.json) · [Independent arithmetic check](../test/mc-edge/test_edge.py)

## On the house disc

For the logical letters $|0_L\rangle=|00\rangle$, $|1_L\rangle=|11\rangle$, every supported word superposition $\sum_wc_w|w\rangle_A|w\rangle_B$ costs $H((|c_w|^2)_w)$. Compressing a field keeps only its diagonal entries $K_{ww}$, so Statement 1 gives the word-ray infimum zero (send all other diagonal entries to infinity). The fair mixture of words attains flat formation zero and $H=0$ is an optimal price at every length. For the nonuniform real state $(I+xX+zZ)/2$ on the disc, change the normalised trace objective to the prescribed mean; the optimal chord of [rb-formation]{.node}, Statements 1 and 4, and [qb-formation]{.node}, Statement 2, costs $h_2((1+\sqrt{1-x^2})/2)$ per site. Products attain this on every power by [mc-ladder]{.node}, Statement 9. Thus $b=0$, including an independent readable conjugate flag.

On the conjugate pair $T_{00},T_{11}$ are the two logical letter projectors and $T_{01}=T_{10}=0$. Their span in matrix coordinates corresponds to the two even words $00,11$; the two other words span its orthogonal complement. The Bell ray has probabilities one half on each even word and costs one bit; all four individual words have zero cost. The negative Alice Bell field has entry $-1/2$ on each even word and zero on each odd word. For this support the trial space happens to be invariant. Its removal gives $m_Q=F_Q=0$, and the penalty of Statement 10 lifts just the even words. The dual trace iteration treats diagonal matrices, so each word selects its cheapest field independently. Likewise a regular scalar resolvent is just the arithmetic mean of $1/(z-K_{ww})$. There is no Haar average or growing environment in this example. In particular $R_B=I$, all rays read one, and the random one-copy separation has no counterpart on this disc.

## What was built and how it was checked

[Search code](../src/mc-edge/edge.py) generates complex Haar isometries by Gaussian QR. It minimises the leg entropy by a real L-BFGS search on normalised complex amplitudes with its analytic gradient. The conjugate search projects amplitudes and gradients onto the orthogonal complement of the numerically determined compressed-unit span. Each two-site search has a product initialisation and independent random starts. All starts, iteration counts, convergence flags, random seeds, tolerances, support ranks and final orthogonality residuals are in [the search data](../runs/mc-edge/search.json). An empty complement is recorded as null. These are upper estimates for ray minima. Feasible one-site formation bounds use the equal-weight eigenbasis of a compressed Alice projector above, and the largest sampled logarithmic witness $Z=I-\lambda[(P^\Gamma)_-]^\Gamma$ below. Here $\Gamma$ transposes Alice's indices, and $X_-$ keeps the magnitudes of its negative eigenvalues. The step sizes in the code ensure $Z>0$ and $0\le Z^\Gamma\le I$, so [mc-largen]{.node}, Statement 2, applies in any of the sampled dimensions. Values of those expressions are numerical.

[Integral and moment checks](../src/mc-edge/checks.py) integrate the one-copy formula, evaluate the paired Bell resolvent in both orientations, solve the stationary matrix equation with a frozen companion below all field levels, and compare the Bob reading in the highest-eigenvalue vector of one Alice test with its flat mean. [Check data](../runs/mc-edge/checks.json) include sizes, seeds, means, Monte Carlo standard errors and the numerically integrated qubit angular bound. The matrix solver stops at operator-norm step below $10^{-12}$, and the scalar ratio uses absolute and relative quadrature targets $2\cdot10^{-12}$. The one-site and pair minimisers use gradient tolerance $10^{-8}$, function tolerance $10^{-13}$, at most 160 iterations and a relative sector singular-value cutoff $10^{-11}$. The code accepts finite complex isometries in $(A,B)$ row order, valid ranks, the two documented pair orientations, and for the radial checks a real source below all levels.

[Tests](../test/mc-edge/test_edge.py) compare the house support and its Bell ray with their exact entropies; compare both pair maps and their adjoints with explicit tensor products, and compare the analytic entropy gradient with a finite difference. They check the compressed matrix-unit action and finite-penalty error, the radial integral against a uniform qubit Rayleigh quotient and constant-ratio identities, the stationary edge against the two-projection formula, the matrix saddle against separate scalar equations, the trace-price iteration against the exact two-choice optimisation, and the first pair trace at full and unit rank. They also check the Bob trace directly, the conditional entropy derivative with quantum memory against a finite difference, and the two-dimensional Bell trial against a full tensor compression. Invalid parameter and degenerate trial cases are exercised.

### Numerical results

The table gives the range over the two independent draws of the best conjugate-complement cost minus twice the best one-copy cost, in bits. Each entry uses all starts on that draw. A dash means the trial space exhausted the pair support. These are differences of local-search readings, so their signs do not certify a global inequality. [Full results](../runs/mc-edge/search.json)

| $k$ | $t$ | $m=4$ | $m=8$ | $m=12$ | $m=16$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 0.25 | — | 0.2583 to 0.5676 | 0.0530 to 0.1094 | 0.0612 to 0.1503 |
| 2 | 0.5 | 0.0217 to 0.1377 | 0.0043 to 0.0057 | 0.0055 to 0.0075 | 0.0006 to 0.0008 |
| 3 | 0.25 | — | 0.3221 to 0.4318 | 0.0793 to 0.1844 | 0.1494 to 0.1539 |
| 3 | 0.5 | 0.1177 to 0.2373 | 0.0925 to 0.1234 | 0.0328 to 0.0661 | 0.0498 to 0.0613 |

On identical copies the largest absolute discrepancy from twice the best single-site value after rechecking was 5e-14 bit. On one draw ($k=3,m=12,t=0.5$, seed 2647) an apparent saving of 0.02634 bit disappeared: the putatively better pair was a product to numerical precision and one of its factors improved the single-site search. At qubit half rank the complementary readings decrease across these sizes; the other rows do not resolve a scaling exponent. Belinschi–Collins–Nechita Theorem 6.3 places both sampled Alice dimensions below the range in which the asymptotic Bell input beats twice the minimum. These runs test the proposed mechanism and the optimiser. They cannot select between (i) and (ii) in the regime of an actual Bell violation. [All starts and recheck](../runs/mc-edge/search.json)

For the largest sampled environment the next table gives the formation bracket on each draw. The lower endpoint also bounds regularised cost by the cited logarithmic-witness theorem. [Finite bounds](../runs/mc-edge/search.json)

| $k$ | $t$ | seed | logarithmic lower bound | ensemble upper bound |
|---:|---:|---:|---:|---:|
| 2 | 0.25 | 2647 | 0.25224 | 0.74832 |
| 2 | 0.25 | 4049 | 0.22759 | 0.81006 |
| 2 | 0.5 | 2647 | 0.04719 | 0.53311 |
| 2 | 0.5 | 4049 | 0.04933 | 0.52587 |
| 3 | 0.25 | 2647 | 0.22718 | 1.27244 |
| 3 | 0.25 | 4049 | 0.23033 | 1.30233 |
| 3 | 0.5 | 2647 | 0.05041 | 1.05333 |
| 3 | 0.5 | 4049 | 0.05069 | 1.06302 |

On 6000 independent Haar draws, the radial determinant ratio was 0.267823 (standard error 0.000919); direct quadrature gives 0.269059. At the qubit quarter fraction the integrated angular bound is 0.360751 bits, above the limiting minimum 0.354579. [Parameters and data](../runs/mc-edge/checks.json)

At $k=2,t=0.5,m=24$ and $z=-1.5$, the identical and conjugate normalised Bell-field resolvents were -0.828463 and -0.828617; the frozen-companion saddle gave -0.828552. The conjugate bottom was -0.817550, its complementary bottom -0.807528, and its Bell trial value -0.623184. A good trace fit at this source plainly coexists with distinct edge and trial values. [Resolvent runs](../runs/mc-edge/checks.json)

The Bob readings in the highest one-direction eigenvector and in the flat state independently test the bias used in Statement 11. The eigenvector is a single sample from the band; the uniform band estimate comes from the proof. [Draws and parameters](../runs/mc-edge/checks.json)

| $k$ | $t$ | $m$ | edge reading / limit | flat reading / limit |
|---:|---:|---:|---:|---:|
| 2 | 0.25 | 160 | 1.1129 / 1.1250 | 0.8806 / 0.8750 |
| 3 | 0.5 | 120 | 1.9589 / 1.9512 | 1.6653 / 1.6667 |
| 6 | 0.5 | 100 | 3.2940 / 3.3157 | 3.0840 / 3.0833 |
| 12 | 0.5 | 60 | 6.1872 / 6.2090 | 6.0417 / 6.0417 |
| 2 | 0.5 | 180 | 1.4804 / 1.5000 | 1.2530 / 1.2500 |
| 3 | 0.6667 | 120 | 2.2884 / 2.3333 | 2.1108 / 2.1111 |

For the two-dimensional trial in Statement 14 the following are measurements on single Haar draws. Each pair compares the finite observation with its predicted limit at the actual rank fraction. The last column compares the actual entropies of the optimised trial and Bell input. The sector weight is that of the optimised *trial* within this plane. The extremal vector of the full Bell field can have a different weight. [Measurements and seeds](../runs/mc-edge/checks.json)

| $k$ | $m$ | $D$ | centred field reading / limit | largest trial probability / limit | sector weight / limit | trial / Bell entropy |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 32 | 16 | 0.3893 / 0.3750 | 0.5188 / 0.5051 | 0.6277 / 0.6581 | 1.7378 / 1.8736 |
| 2 | 128 | 64 | 0.3658 / 0.3750 | 0.5007 / 0.5051 | 0.6805 / 0.6581 | 1.7905 / 1.8804 |
| 3 | 32 | 29 | 0.2380 / 0.2289 | 0.4160 / 0.4137 | 0.8379 / 0.8444 | 2.7145 / 2.8113 |
| 3 | 120 | 108 | 0.2289 / 0.2278 | 0.4123 / 0.4116 | 0.8434 / 0.8445 | 2.7397 / 2.8217 |
| 4 | 80 | 160 | 0.3119 / 0.3125 | 0.5591 / 0.5608 | 0.8958 / 0.8938 | 2.7109 / 2.8313 |

## Proofs of the fixed-length edge limits

### Proof of Statement 7 {#full-edge-proof}

::: proof
::: {.step #rank-smoothing}
Fix $K$, write $C=\|K\|$ and suppose $C>0$. Use $X=T_K/C$ so $\|X\|\le1$. For a fixed rank $D$, the bottom eigenvalue is $2n$-Lipschitz in the Haar unitary for its Hilbert–Schmidt distance: telescope the $n$ isometry factors in a quadratic form, including their conjugates, and minimise. Meckes–Meckes, Corollary 17 applied to either sign, bounds deviations by $2\exp[-N u^2/(48n^2)]$ at distance $u$ from the mean.

Write $a(D)$ for that mean at this $m$. If $1\le D'\le D$, nest a uniformly random rank-$D'$ subspace inside the rank-$D$ space. Conditional on the larger isometry, each one-site retained input projector has mean $(D'/D)I$, including its conjugate. On the larger space's bottom ray the mean squared loss under the product projection is at most $n(1-D'/D)$, by the commuting projection union bound $I-\prod Q_j\le\sum(I-Q_j)$. Normalise its projection, or choose any retained ray when the projection vanishes. The trace distance (half the trace norm) between these two pure states is the square root of the squared loss. Thus
$$
 0\le a(D')-a(D)\le 2\sqrt{n(1-D'/D)} .
$$
Introduce an auxiliary random rank $d'\sim\operatorname{Binomial}(N,t)$, independently of the unitary, solely inside the proof. In this model $X$ has the fixed-rank conditional law and we assign no spectral mass to $d'=0$. For every fixed $u>0$ its bottom is exponentially concentrated about $a(D_m)$ up to $u$ for large $m$. Indeed put $\delta=\min(t/4,tu^2/(256n))$. If both ranks are within $\delta N$ of $tN$, their means differ by at most $2\sqrt{2n\delta/(t-\delta)}<u/2$. The binomial tail is at most $2e^{-2N\delta^2}$ (the scalar Hoeffding bound, or the Bernoulli exponential moment bound), and the preceding Haar bound applies at $u/2$. This use of a random rank permits arbitrary real $t$ and arbitrary rank rounding. [Meckes–Meckes, Corollary 17](../refs/meckes-2012-spectral-measures-1210.2681/paper.pdf)
:::
::: {.step #rational}
For a smooth real test $h$ on $[-1,1]$ set $A_m(h)=N^{-n}\mathbb E\operatorname{Tr}_{(d')^n} h(X)$ in the auxiliary model. At every fixed integer $b\ge0$ there is an expansion
$$
 A_m(h)=\sum_{l=0}^b c_l(h)m^{-l}+O_{h,k,n,b}(m^{-b-1}).
$$
Here are the details giving the needed control of the remainder. For the degree-$j$ Chebyshev polynomial $h_j(\cos\theta)=\cos(j\theta)$, write $p=nj$ and $y=1/m$. The finite Haar contraction following Statement 4 makes $A_m(h_j)=H_j(y)/g_j(y)$ at $km>p$, with
$$
 g_j(y)=\prod_{v=1}^p(1-v^2y^2/k^2)^p,\qquad \deg H_j\le Q=4(p+n+1)^2 .
$$
Chen–Garza-Vargas–van Handel Lemma 7.1 is the direct precedent for encoding a normalised trace by a rational function of inverse dimension. The following count adapts their argument to several cycles and a binomially distributed rank. [Chen–Garza-Vargas–van Handel, Lemma 7.1](../refs/chen-2024-classical-ensembles-2412.00593/paper.pdf)
:::
::: {.step #numerator-degree}
Count powers of $y=1/m$ separately in a nonconstant monomial. If its Haar contraction has order $l\le p$, Eq. (7.2) is a sum of products $\prod_{i=1}^{l}(N+c_i)^{-1}$ with integer $|c_i|\le l$. Substitution gives $k^{-l}y^l/\prod_i(1+c_i y/k)$. The denominator divides $g_j$: each nonconstant linear factor occurs at most $p$ times. Clearing it therefore multiplies $y^l$ by a polynomial of degree at most $\deg g_j=2p^2$.

The ambient trace normalisation $N^{-n}$ supplies $k^{-n}y^n$. Each closed cycle of matrix units gives zero or $m=y^{-1}$. The factor $(d')^{\#\pi}$ becomes a sum of falling-factorial moments $(N)_v t^v$, $0\le v\le\#\pi\le l$, hence a polynomial in $N=k/y$. Both kinds of factors can only lower the highest power of $y$. Its total is consequently at most $2p^2+l+n\le2p^2+p+n$. The constant monomial $N^{-n}\mathbb E(d')^n$ satisfies the same bound after clearing $g_j$. Adding monomials yields a Laurent polynomial. Its negative powers must cancel because $A_m(h_j)$ is bounded along $1/m\downarrow0$ and $g_j(0)=1$. This proves the claimed degree for $H_j$. Randomising the rank is what permits the polynomial substitution at arbitrary real $t$. [Chen–Garza-Vargas–van Handel, Eq. (7.2) and Lemma 7.4](../refs/chen-2024-classical-ensembles-2412.00593/paper.pdf)
:::
::: {.step #discrete-markov}
For completeness, bounds polynomial in $j$ on each fixed derivative suffice; no control of individual character coefficients is needed. Put $M=64(Q+1)^2$. On the reciprocal grid $y=1/m\le1/M$ one has $|H_j(y)|\le1$ because $|h_j|\le1$ and $0<g_j\le1$. Every point of $[0,1/M]$ is within $1/M^2$ of the grid or zero. Markov's scalar polynomial inequality on this interval gives $\|H'_j\|_\infty\le2Q^2 M\|H_j\|_\infty$. Hence $\|H_j\|_\infty\le2$, and iteration bounds its $l$th derivative divided by $l!$ by $2(2Q^2 M)^l$. On the complex disc $|y|\le2/M$, $|1/g_j(y)|\le2$: use $-\ln(1-x)\le2x$ for $0\le x\le1/2$ and $\sum_{v\le p}p v^2\le p^4$ for $p\ge1$. Cauchy's circle of radius $1/M$ about the real interval bounds the $l$th derivative of the reciprocal divided by $l!$ by $2M^l$. By the product rule the analogous bound for the ratio is $4(l+1)(2Q^2 M)^l$. Taylor's formula thus gives an order-$b$ remainder bounded by $4(b+2)(2Q^2 M/m)^{b+1}$ when $m\ge M$. For $m<M$ we still have $|A_m(h_j)|\le1$ and the same Taylor coefficient bounds at zero, so the bound $8(b+2)^2(2Q^2 M/m)^{b+1}$ works for all $m$. These factors grow only polynomially in $j$ at fixed $n,b$. Expand $h(\cos\theta)$ in cosines; its coefficients decay faster than every power by repeated integration by parts. Termwise summation gives the smooth expansion with absolute remainder bounded by the sum of those explicit bounds times the absolute cosine coefficients. This adapts the polynomial method of Chen et al.; their convergence theorem for irreducible representations is not being applied to these corners. [Chen et al., Lemma 4.1](../refs/chen-2024-new-approach-strong-convergence-2405.16026/paper.pdf)
:::
::: {.step #detect-level}
If the bounded deterministic sequence $a(D_m)$ had two distinct subsequential limits $a_-<a_+$, take a smooth nonnegative test, bounded by one, equal to one on a neighbourhood of $a_-$ and supported strictly below $a_+$. Along the high subsequence its expected statistic is exponentially small by the first step. Its expansion through order $n$ consequently has every coefficient zero, successively multiplying by $m$ and taking that subsequence. Along the low subsequence its expected statistic is at least $(1-o(1))/N^n$ from the single bottom eigenvalue. This contradicts the $O(m^{-n-1})$ remainder. The fixed-rank concentration and summability then give almost-sure convergence. Equivalently, on the rescaled interval the edge is the infimum of the union of supports of $c_0,\ldots,c_n$. A coefficient vanishes on an open set when it gives zero on every smooth test supported there. Tests strictly below the edge have exponentially small expectation, and tests equal to one near the edge see spectral weight at least $(1-o(1))/N^n$. The factor $C$ restores the original energy units. The constant-zero field is immediate.
:::
::: {.step .qed}
Intersect over a countable dense family of Hermitian fields and use $|\lambda_{\min}T_K-\lambda_{\min}T_{K'}|\le\|K-K'\|$. Finite nets give convergence uniformly on compacts and extend the deterministic limit by continuity. The compact approximation and its dimension-independent error in Statement 1 then give the claimed limit for $m_n$. The proof tracks every level down to the mass of one eigenvalue; leading density by itself would skip the detection step.
:::
:::

The smooth expansion here is only used at a fixed $n$. An application of the defining-representation theorem of Collins–Male directly to $U\otimes\bar U$ would assert a different hypothesis. Bordenave–Collins Theorem 2 concerns fixed exterior matrix coefficients times whole group representations $U_i^{\otimes q_+}\otimes\bar U_i^{\otimes q_-}$, with the group's fixed vectors removed. Magee–de la Salle Theorem 1.1 and Chen–Garza-Vargas–van Handel Theorem 9.11 extend the representation ranges. The four-author Chen et al. Theorem 3.14 concerns representations of permutations. The classical-ensemble sequel's Theorem 9.8 uses independent Gaussian matrices at its specified tensor supports. Parraud Corollary 1.3 permits deterministic matrices on the first factor and a separate coefficient factor of dimension $o(N/\log^{5/2}N)$ in the stated convergence regime. The repeated isometry has neither independent tensor factors nor that dimension separation. Matrix units and the input cutoff occur **between** represented Haar factors; they can mix the fixed vectors with their complement. Statement 7 gives edge existence, not the conjectured spatial value off the trial space. [Bordenave–Collins](../refs/bordenave-2020-nontrivial-representations-2012.08759/paper.pdf) · [Magee–de la Salle](../refs/magee-2024-quasi-exponential-representations-2409.03626/paper.pdf) · [Chen et al.](../refs/chen-2024-new-approach-strong-convergence-2405.16026/paper.pdf) · [Chen–Garza-Vargas–van Handel](../refs/chen-2024-classical-ensembles-2412.00593/paper.pdf) · [Parraud](../refs/parraud-2023-asymptotic-expansion-2302.02943/paper.pdf)

### Proof of Statement 10 {#complement-edge-proof}

::: proof
::: {.step #sector-penalty}
In paired input coordinates put $v_i=\operatorname{vec}(T_i)/\sqrt N$, indexing Alice's $k^2$ matrix units by $i$, and $S=\sum_i v_i v_i^*$. Their Gram matrix has almost-sure limit
$$
 G_{ij}=t^2\operatorname{tr}_k(e_i^*e_j)+t(1-t)\operatorname{tr}_k(e_i^*)\operatorname{tr}_k(e_j).
$$
Here $e_i$ in the right hand side is the Alice matrix alone. Expand $P=tI+(P-tI)$ twice in the ambient trace of $Pe_i^*Pe_j$; the centred free-product rule in Statement 5 gives the formula. Thus $G\ge(t^2/k)I$ and eventually $S\ge cP_{L_0}$ with $c=t^2/(2k)$. For all sufficiently large $m$ the dimension is exactly $k^2$. The upper bound $\|S\|\le k^2$ holds in every dimension.
:::
::: {.step #edge-penalty}
For every fixed integer $b\ge0$, Statement 7's proof works for $T_K+bS$. Here are the required changes. Normalise by $C_b=\|K\|+bk^2$ when nonzero. Each column $v_i$ has norm at most one and varies by at most $2\|U-U'\|_{\rm HS}/\sqrt N$. Thus the normalised edge is Lipschitz, for example with constant $(4\|K\|+4bk^2)/C_b=4$. For nested isometries the retained paired input projector compresses *each* $v_i$ to the corresponding smaller vector, with the same $\sqrt N$ normalisation. The deformed matrix on the smaller rank is precisely the compression of the larger one. The rank comparison still applies. In a degree-$j$ moment, an occurrence of $S$ cuts the cyclic tensor trace into matrix elements. Each cut gives a single trace $\langle\operatorname{vec}T_i,(A\otimes\bar B)\operatorname{vec}T_l\rangle=\operatorname{Tr}(T_i^* A T_l B^*)$ and contributes the prescribed inverse-$N$ factor per insertion. The total number of one-site compressed letters is at most $2j$. Haar integration is therefore the same permutation sum on at most $p=2j$ letters. At most $j$ additional inverse powers of $N$ appear in the numerator-degree bound, still below $4(p+n+1)^2$. This supplies the same smooth expansion for the auxiliary binomial ranks. The subsequence argument in Statement 7 gives a deterministic edge $a_b(K)$.
:::
::: {.step .qed}
Write $C=\|K\|$ and $l$ for the actual complementary edge. For a unit ray with component of length $s$ in $L_0$, the deformed quadratic form is at least $l+(bc-2C)s^2-2Cs$: bound the cross term by $2Cs$ and use $|l|\le C$. Testing entirely in the complement gives the other inequality. Hence for $bc>2C$,
$$
 0\le l-\lambda_{\min}(T_K+bS)\le C^2/(bc-2C).
$$
Intersect over integer $b$ and let $b\to\infty$. This gives $a_\perp(K)=\sup_b a_b(K)$ with the indicated error for large $b$. Uniformity and the entropy formula follow from the same contraction and compactness argument as Statement 7. This establishes existence off the specified trial vectors without declaring that they span an invariant subspace.
:::
:::

### Checking the dimension threshold in Statement 14 {#threshold-check}

Write $d=k^2$, $G_k(t)=2L_k(a)-L_d(\beta)$ and let $D(x\Vert u)=x\ln(x/u)+(1-x)\ln((1-x)/(1-u))$ be the relative entropy of two binary distributions in natural units. Then
$$
 (\ln 2)G_k(t)= D(\beta\Vert 1/d)-2D(a\Vert 1/k).
$$
For $t\ge1-1/k$, $a=1$ and $G_k(t)\le0$. For $0<t\le1/(16d)$, the largest row sum in the two-dimensional compression gives $\beta\le1/d+3t/2$ since both diagonal entries are at most $1/d+t$ and $\sqrt v\le t/2$. The scalar inequality $\ln x\le x-1$ gives $D(\beta\Vert 1/d)\le(\beta-1/d)^2/[(1/d)(1-1/d)]\le3dt^2$. Integrating $D''(x\Vert u)=1/[x(1-x)]$ on $[u,a]$ gives $2D(a\Vert u)\ge(a-u)^2/[a(1-u)]$. At $u=1/k$, the formula for $a$ bounds this below by $4t(1-t)/(ka)>2t$, since $ka\le(1+\sqrt{kt})^2\le25/16$. This proves strict negativity on the small-fraction interval.

On the remaining compact interval the recorded binary subdivisions cover the whole domain for every integer $2\le k\le182$. For a leaf $[l,r]$, $a$ increases up to $1-1/k$ and is constant thereafter, so its left endpoint rounded down gives $a_-\le a(t)$. To upper-bound $\beta$ use the same two-dimensional matrix with diagonal entries $b(r),\ell(r)$ and off-diagonal entry $r\sqrt{(d-1)(1-l)}/d$. Each entry is an upper bound on the corresponding nonnegative entry on the leaf. The largest eigenvalue increases under these replacements, by the variational principle and taking absolute values of the components of the test vector. Round outwards and cap at one to obtain $\beta_+$. Monotonicity of $L_j$ above $1/j$ now gives the upper bound $2L_k(a_-)-L_d(\beta_+)$ on that entire leaf.

The search proposes the subdivisions in floating point. A separate integer checker starts at the two outward-rounded endpoints, reconstructs all splits and checks that every leaf’s upper bound is strictly negative. It encloses square roots by integer square root and logarithms by the positive series with remainder given after Statement 14, rounding each term outwards. A record for each dimension contains the subdivision tree and its largest verified upper bound. Thus the exclusion below 183 uses all fractions, including those outside the numerical peak search. [Generator and integer checker](../src/mc-edge/threshold.py) · [Subdivision records](../runs/mc-edge/threshold.json)

## Is this the natural form?

For the minimum, an Alice energy field converts the entropy into an optimisation over the lowest eigenvalue. At one copy the determinant ratio recovers the known lower edge. At two copies it recovers the normalised spectral density and shows where a single low eigenvalue first becomes visible in the expansion. For the flat state every proposed preparation must also average to the identity on the input. A supporting price tests that constraint. The finite-field approximation in Statement 5 converts the resulting optimisation to ordinary traces and dispenses with locating the lowest ray. The Bob observable of Statement 11 gives a physical instance of the constraint: too much probability on nearly cheapest rays would shift a one-copy measurement by a detectable amount.

There is also a dual problem directly in the limiting space. Compress Alice’s matrices by a free projection of trace $t$ and take $n$ tensor copies on the Hilbert space of words with inner product $\tau(x^*y)$. Let $\mathcal A_n$ be the operator-norm closure of the resulting tensor polynomials and $\tau_n$ the product trace. For the limiting compressed prices $C_K$, the companion draft identifies
$$
 f_n=\sup\{\tau_n(h): h=h^*\in\mathcal A_n,\ h\le C_K\text{ for every }K\}.
$$
Thus the prescribed mean is still the trace, and the same price inequalities as in Statement 1 survive the limit. The companion’s Statement 1 is unreviewed. [Limiting dual in mc-free](mc-free.md)

**Comparison with the independent exploration.** Its §3.1 identifies the exact identities $N^*(I)=I$ and $N(I)=R_B$ for $N(x)=\sum W_a x W_a^*$. Statement 14 checks the fluctuations surviving the second application: the squared residual of $C\Omega$ from the Bell line tends to $v>0$. At the qutrit fraction in table T5 the measured bottom ray shares its weight between the proposed sector and the complement. At the qubit quarter fraction that table finds no separated level up to its largest dimensions. Our two-dimensional calculation gives an improved trial in both settings; the presence or absence of a separated limiting level is still undetermined at those parameters. The exact one-copy actions agree on their free-compression equation. For a convergent real Gaussian integral we take the bosonic source below the field spectrum. With the convention $\operatorname{Im}z>0$ the damping sign for an integrand in $z-T$ is $+i$, correcting the sign in the exploration’s one-page formula. [Independent derivation, §§1, 3.1](../explore/large-n/susy.md) · [Independent spectra, table T5](../runs/large-n-susy/tables.md)

Section 3.3 correctly identifies the missing comparison with $2F_1$. Its Markov estimate in full generality needs the positive parts of **both** lower factors in $(1-j/(\delta N))(M_\perp-\mathrm{error})$: when both are negative their product can be an erroneous positive lower bound. On the house disc $j=2$ and $N=4$, as the explicit matrix units above show. Statement 3 compares formation on the two flat states directly and gives the fixed-local-dimension $O(\sqrt{j/N})$ error. A search finding few cheap points or a small observed violation of a price supplies no global lower certificate; a certified repair of a price needs an upper bound on its worst violation. Our numerical one-copy lower bounds use globally feasible logarithmic witnesses. [Independent derivation, §§2.3, 3.3](../explore/large-n/susy.md)

Section 5 proposes concentration of the cost about its median. Its continuity premise is Winter’s Corollary 4 with the smaller local dimension. For the concentration step we verified Meckes–Meckes Corollary 17 from the original proof. Statement 13 improves the modulus and controls all block lengths with the same constant. Section 5 also suggests that fields diagonal in a product basis lead to commuting compressed effects. Already $k=3,m=D=2$ permits $W_a=\sqrt{A_a}$ with $A_0=|0\rangle\langle0|/3$, $A_1=|+\rangle\langle+|/3$ and $A_2=I-A_0-A_1\ge0$. The two diagonal compressed units $A_0,A_1$ do not commute. With two Alice letters the effects are complementary, and Statement 9 covers all fields diagonal in such a product basis by a bilinear function of the two rank-one effects. In the spatial limiting algebra the same obstruction for $k\ge3$ can be seen directly: for distinct diagonal Alice units $e_i,e_j$, in the free product the alternating word $(p-tI)(e_i-I/k)(p-tI)(e_j-I/k)(p-tI)$ in $p e_i p e_j p$ has reversed middle factors in $p e_j p e_i p$. The two length-five tensors differ, since the centred units are linearly independent. Alternating centred products of different lengths are orthogonal in trace inner product and inner products at equal lengths factor position by position by freeness. Hence shorter terms cannot cancel this commutator. [Independent derivation, §5](../explore/large-n/susy.md) · [Winter, Corollary 4](../refs/winter-2015-tight-continuity-1507.07775/paper.pdf) · [Meckes–Meckes, Corollary 17](../refs/meckes-2012-spectral-measures-1210.2681/paper.pdf)

A further precision about the literature in §5: Parraud’s later Theorem 1.2 permits an independent Haar/Gaussian side and strongly converging deterministic coefficients on a second factor of size $\exp(o(N^{2/3}))$. Its Theorem 1.3 treats inflated deterministic matrices together with Gaussian matrices in the random factor. Neither assertion implements the same Haar isometry with deterministic corners on both legs. Our expansion establishes existence of the actual edges; identifying them with spatial values after deleting a trial sector remains a separate problem. [Parraud, Theorems 1.2–1.3](../refs/parraud-2024-tensor-random-deterministic-2410.04481/paper.pdf)

## Unresolved / failed

- **Lead D remains open at a fixed Bell-violating fraction.** Product preparations give $2f_1-f_2\ge0$. Strictness at two copies, a positive ordinary limiting binding gap, and equality of the one-copy and regularised limiting prices are undecided. Statement 9 gives a sufficient trace condition H3. A proof could start by calculating its positive-part traces for one-copy prices from Statement 5, uniformly on the compact field nets there. Finding a strict deficit instead requires a family of cheap rays carrying nonvanishing ensemble weight or another upper bound on the constrained price.
- **The Efetov calculation stops at an identifiable step.** The exact differentiated group average and its high-order expansion give existence of a possibly exceptional paired edge. The positive radial saddle at one copy and the matrix saddle for the paired density do not evaluate the general exceptional level. Statement 14 evaluates a two-dimensional compression for one field. An upper bound on the positive Bell field on all remaining directions or a convergent control of its higher Bell moments would be needed to identify its true edge. The identical pair has no protected identity contraction.
- **Growing blocks remain unresolved.** Fixed-block limits of both the minimum and formation exist. Statement 13 controls random fluctuations of the regularised cost, whereas determining its asymptotic mean requires a lower bound uniform in block length, such as the condition in Statement 6. The one-copy exact value $f_1$ is also unknown in the general Haar model.
- **Review status.** Round 1 checked the band argument of Statement 11 and independently derived Statement 14. It requested more detail on the polynomial degree in Statement 7. Round 2 checked the revised degree count and reproduced the threshold exclusion below 183 with independent interval arithmetic. [Round 1](../reviews/mc-edge.md) · [Author’s response](../reviews/mc-edge-response.md)

## Proposed dictionary entries

- *Flat state on a support.* The support projector divided by its rank. A preparation drawn from any pure ensemble for it has the same mean reading for each observable.
- *Compressed field.* An observable on Alice pulled back to the input support by the encoding isometry. Its lowest eigenvalue is the least reading attainable by an input ray.
- *Bell trial sector.* The span of the compressed Alice matrix units, interpreted as vectors on a support paired with its conjugate. Its identity direction is the Bell input. A Bell-field eigenvector can extend outside this span.
- *Stationary mode.* A variation of an integration variable at a stationary point. A massive mode has nonzero quadratic curvature. A zero mode has vanishing quadratic curvature. The terminology concerns a specified integral.

## References fetched

Each paper below links to one local folder with the PDF, extracted text and abstract. For papers also fetched by the independent exploration, this node consistently links to the exploration’s copy. The cited statements and equations are identified at their applications above. The polynomial argument in Statement 7 uses the inverse permutation Gram formula, reproduced there. It does not assume a tensor strong-convergence conjecture from a preprint.

- **One-site and tensor strong convergence.** [collins-2011-strong-haar-deterministic-1105.4345](../refs/collins-2011-strong-haar-deterministic-1105.4345/paper.pdf) · [bordenave-2020-nontrivial-representations-2012.08759](../refs/bordenave-2020-nontrivial-representations-2012.08759/paper.pdf) · [magee-2024-quasi-exponential-representations-2409.03626](../refs/magee-2024-quasi-exponential-representations-2409.03626/paper.pdf) · [chen-2024-new-approach-strong-convergence-2405.16026](../refs/chen-2024-new-approach-strong-convergence-2405.16026/paper.pdf) · [chen-2024-classical-ensembles-2412.00593](../refs/chen-2024-classical-ensembles-2412.00593/paper.pdf) · [parraud-2023-asymptotic-expansion-2302.02943](../refs/parraud-2023-asymptotic-expansion-2302.02943/paper.pdf).
- **Conjugate channels, transfer operators and compression.** [fukuda-2012-well-behaved-inputs-1212.1630](../refs/fukuda-2012-well-behaved-inputs-1212.1630/paper.pdf) · [collins-2011-entropy-input-1111.6269](../refs/collins-2011-entropy-input-1111.6269/paper.pdf) · [collins-2013-output-sets-1311.7571](../refs/collins-2013-output-sets-1311.7571/paper.pdf) · [gonzalez-guillen-2018-spectral-gap-random-channels-1811.08847](../refs/gonzalez-guillen-2018-spectral-gap-random-channels-1811.08847/paper.pdf) · [hastings-2007-quantum-expanders-0706.0556](../refs/hastings-2007-quantum-expanders-0706.0556/paper.pdf) · [lancien-2019-correlation-length-mps-1906.11682](../refs/lancien-2019-correlation-length-mps-1906.11682/paper.pdf) · [nica-1996-multiplication-funct-an-9604011](../refs/nica-1996-multiplication-funct-an-9604011/paper.pdf).
- **Supersymmetric integral estimates.** [disertori-2001-band-matrix-math-ph-0111047](../refs/disertori-2001-band-matrix-math-ph-0111047/paper.pdf) · [shcherbina-2016-transfer-1603.08476](../refs/shcherbina-2016-transfer-1603.08476/paper.pdf) · [disertori-2009-quasi-diffusion-0901.1652](../refs/disertori-2009-quasi-diffusion-0901.1652/paper.pdf).
- **Concentration and entropy.** [meckes-2012-spectral-measures-1210.2681](../refs/meckes-2012-spectral-measures-1210.2681/paper.pdf) · [sakai-2016-extremal-entropy-1601.07678](../refs/sakai-2016-extremal-entropy-1601.07678/paper.pdf) · [liu-2022-angular-entropy-2210.04874](../refs/liu-2022-angular-entropy-2210.04874/paper.pdf) · [berta-2024-continuity-2408.15226](../refs/berta-2024-continuity-2408.15226/paper.pdf).
