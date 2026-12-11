---
id: "mc-fluct"
title: "How far is a cheaper vector from a product preparation?"
status: "draft"
status_note: "Derivations and numerical checks, awaiting independent review"
source: "nodes/mc-fluct.md"
depends: "[rf-duality]{.node}, [qb-formation]{.node}, [rb-formation]{.node}, [bo-lift]{.node}, [bo-twobody]{.node}, [bo-limits]{.node}"
---

Two rungs prepared separately give a reference point. Move the **vector** a little while allowing the rungs to become entangled. Does formation get cheaper? There are two tests. The first asks whether any vector anywhere beats the supporting plane. The second asks whether the plane is crossed close to a product. For von Neumann entropy the first test is exact. The second finds no negative quadratic direction. It gives a positive exclusion distance at stiff contacts and, even with flat one-site directions, at square invertible contacts.

On two antisymmetric rungs the distinction can be seen explicitly. For every finite Rényi order above one, a simple wedge on each rung is a local minimum. A different vector beats it at sufficiently high order. At order infinity, an arbitrarily small perturbation can already beat it.

::: {.hyp #H1}

$A,B$ are finite complex Hilbert spaces, $V=\operatorname{supp}\rho\subset A\otimes B$, $r=\dim V$. A unit coefficient matrix $Z$ represents a ray with Alice state $ZZ^\dagger$. The norm of a vector or coefficient matrix is its Euclidean (Frobenius) norm. Entropies and prices are in bits. All variations allow complex amplitudes, including for a real target.

:::

::: {.hyp #H2}

$W$ is any optimal one-rung field on $V$. Include its offset by writing $H=W+e(W)I$, so $s(z)\ge\langle H\rangle_z$ with equality at the contacts and $\operatorname{Tr}H\rho=E_F(\rho)$. Put $H_{[n]}=\sum_jH_j$ and $G_n(z)=s(z)-\langle H_{[n]}\rangle_z$. Thus $G=G_2$ in the brief.

:::

## The exact test

::: {.statement title="1. A cheaper vector is necessary and sufficient"}

Under [H1]{.usehyp}–[H2]{.usehyp}, $F_n(\rho)=nE_F(\rho)$ if and only if $G_n\ge0$ on $V^{\otimes n}$. The normalized field $H$ is unique on $V$. Every product of contacts is a critical zero of $G_n$, even if the answer to the global test is negative. The same proof allows different targets on the different sites. This is Pomeransky's product-witness argument in the notation of [rf-duality]{.node}, rather than a new additivity theorem. [Pomeransky, Eqs. (31), (33)–(34), (45)–(46)](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf)

:::

::: proof

::: {.step #s1}

The value and derivative at a contact fix the action of its supporting matrix. Put $D(z)=(-\log_2 ZZ^\dagger)\otimes I$ on occupied Alice levels, assigning zero to the logarithm on its kernel. The sphere derivative in $y\perp z$ is $2\operatorname{Re}\langle y,D(z)z\rangle$. Indeed a new singular value is $O(|t|)$ and contributes $O(t^2|\log |t||)$ to entropy. The positive eigenvalue part has the ordinary trace derivative, and the term proportional to the derivative of the trace vanishes. Testing $y$ and $iy$, and using the contact value in the $z$ direction, gives $Hz=\Pi_V D(z)z$. Some finite optimal ensemble spans $V$ because its average is positive definite there. This fixes $H$ on a spanning set, as in [rf-duality]{.node}, Statements 3–4.

:::

::: {.step #s2}

At $x=\bigotimes_j z_j$ the occupied Schmidt weights multiply. Consequently $D(x)x=\sum_j D(z_j)_jx$ and $s(x)=\sum_j s(z_j)$. Step 1 gives precisely the value and derivative of $H_{[n]}$ at products of contacts, including derivatives into entangled directions.

:::

::: {.step .qed}

A feasible $H_{[n]}$ bounds every preparation from below and a product optimal ensemble attains its average. Conversely, if its average is optimal, an $n$-site supporting matrix exists by [rf-duality]{.node}. It must touch at every atom of the product of a finite one-site optimal ensemble with positive weights. Steps 1–2 force it to agree with $H_{[n]}$ on each such vector, and they span $V^{\otimes n}$. This proves both implications. The vector that fails the test need not itself have product rung marginals or furnish a whole preparation.

:::
:::

## What happens to a small Schmidt component

::: {.statement title="2. The complete directional expansion"}

Let $x$ be a product of two contacts and $x(t)=x\cos t+y\sin t$, with $y\in V^{\otimes2}$ unit and complex-orthogonal to $x$. Write $Z,Y$ for their coefficient matrices across the legs. Let $P,Q$ project onto the column and row spaces of $Z$. Write $\nu_j$ for the squared singular values of $L=(I-P)Y(I-Q)$ and $\ell=\sum_j\nu_j$. Then
$$
G(x(t))=\ell\,t^2\log_2(1/t^2)+t^2\left(q_0(y)-\sum_j\nu_j\log_2\nu_j\right)+o(t^2).
$$
A zero summand is zero. For $\ell=0$ the ordinary second derivative is $2q_0(y)$. The logarithmic term is positive precisely when the perturbation opens a singular value at **first order in amplitude**.

:::

::: proof

::: {.step #p2-s1}

Use the Hermitian matrix $J(Z)=\left(\begin{smallmatrix}0&Z\\ Z^\dagger&0\end{smallmatrix}\right)$. Its eigenvalues $u_i$ are signed singular values and additional zeros. In that eigenbasis let $B=J(Y)$. Define $h(u)=-u^2\log_2 u^2$ off zero. In the following finite formula use $h'(0)=h''_{\rm reg}(0)=0$ and use the true first and second derivatives away from zero. Set $d_{ij}=(h'(u_i)-h'(u_j))/(u_i-u_j)$ at distinct arguments and $h''_{\rm reg}(u_i)$ at equal ones. Then
$$
q_0(y)=\tfrac14\left(\sum_{ij}d_{ij}|B_{ij}|^2-\sum_i u_i h'(u_i)\right)
+\langle H_{[2]}\rangle_x-\langle H_{[2]}\rangle_y .
$$
Indeed, smoothly continue $h$ to zero identically near zero while keeping it unchanged near the nonzero spectrum. Its half trace gives the smooth part. The derivative of a matrix function in slot $ij$ multiplies that entry by the divided difference of the function: this follows for monomials by differentiating each factor, and for this trace Hessian by interpolating the values and the first two derivatives at the finitely many eigenvalues by a polynomial (the scalar remainder is $o(t^2)$ by the eigenvalue perturbation bound). Applying this to the derivative of the half trace, and using $J(Z)''(0)=-J(Z)$, gives the formula.

:::

::: {.step #p2-s2}

Eliminate the nonzero spectral block of $J(x(t))-\lambda I$ for $\lambda=O(t)$. Its inverse stays bounded, so the small block is $t B_{00}-\lambda I+O(t^2)$. The small eigenvalues are $t$ times the eigenvalues of $B_{00}$ up to $O(t^2)$ (equivalently, rotate the off-diagonal blocks away to first order with a unitary). $B_{00}$ is the dilation of $L$. Substitution in $h/2$ gives the two displayed singular terms with remainder $o(t^2)$, including when a first-order eigenvalue is zero. Step 1 of Statement 1 gives zero total linear term.

:::

::: {.step .qed}

For full positive Alice spectrum a shorter formula follows by differentiating $ZZ^\dagger$. Put $\sigma=ZZ^\dagger$, $C=YZ^\dagger+ZY^\dagger$, $D=-\log_2\sigma\otimes I-H_{[2]}$. In an eigenbasis of $\sigma$ with eigenvalues $\lambda_i$ the coefficient is
$$
q_0=\langle y,Dy\rangle-\langle x,Dx\rangle-
\frac{1}{2\ln2}\sum_{ij}\frac{\ln\lambda_i-\ln\lambda_j}{\lambda_i-\lambda_j}|C_{ij}|^2 .
$$
At coincident weights use $1/\lambda_i$. The same expression works in a fixed occupied Alice space if the entire path stays there. Changing that space alone need not create entropy. For example $Z=|0\rangle\langle0|$, $Y=|1\rangle\langle0|$ keeps zero entropy. More sharply, $Y=(|0\rangle\langle1|+|1\rangle\langle0|)/\sqrt2$ gives determinant $-\sin^2t/2$ and a genuinely new Schmidt weight of order $t^4$, with zero quadratic logarithm. This corrects the proposed rank-opening rule. Either example is also a two-site direction after tensoring an unchanged rung.

:::
:::

## Stability of a product of contacts

::: {.statement title="3. No downhill quadratic mode, and a radius at stiff contacts"}

Call a contact *stiff* if its one-site entropy slack has strictly positive second derivative in every unit ray direction, allowing $+\infty$. At arbitrary products of contacts every finite quadratic coefficient in Statement 2 is nonnegative. Under the stiffness hypothesis **H3** that both contacts are stiff, it is strictly positive in every finite direction. Such products have an explicit neighbourhood with $G\ge0$, given below. A vanishing second derivative at a general degenerate product leaves a higher-order question.

:::

::: proof

::: {.step #p3-s1}

Split a tangent into $y_1\otimes b+a\otimes y_2+z$ at $x=a\otimes b$, with $z\in a^\perp\otimes b^\perp$ inside the input support. At square invertible Schmidt matrices the quadratic form splits into these three real blocks. Its first two blocks are the one-site forms by product additivity. For the mixed entries, the first normal derivative of the slack is zero at **every** product, since its entropy gradient and its sum field each act by one-site terms there. Differentiate this identity along a product direction, transporting the normal direction orthogonally. At a critical point the gradient term from the transport vanishes. On the product manifold the two single-site costs are separate, so their cross entry also vanishes.

:::

::: {.step #p3-s2}

For a unit normal vector take its Schmidt expansion **between rungs**, $z=\sum_l c_l u_l\otimes v_l$, where both lists are orthonormal, $c_l\ge0$, $\sum_l c_l^2=1$. Denote by $q_a(u)$ the one-site coefficient of $t^2$ and write $\bar q_a(u)=(q_a(u)+q_a(iu))/2$. Then, for invertible Schmidt matrices,
$$
 q_{ab}(z)\ \ge\ \sum_l c_l^2\big(\bar q_a(u_l)+\bar q_b(v_l)\big).
$$
Here is the input from Gour–Friedland's proof rather than an application of their theorem to a different functional. In nats their Eq. (22) writes the entropy half-Hessian as $\Gamma-M$. In Schmidt coordinates $\Gamma=-S_{\rm nat}(a)-\operatorname{Tr}[(uu^\dagger+u^\dagger u)\ln(aa^\dagger)]/2$, and the phase average of $M$ multiplies each $|u_{ij}|^2$ by $\widetilde\Phi(s_i/s_j)$ for Schmidt amplitudes $s_i$. Their Lemma 6, Eqs. (29)–(30), bounds the product $M$ by the sum of those two one-site averages. Taking the two rung partial traces gives exactly the weights $c_l^2$, as in their Eqs. (34)–(38). The product $\Gamma$ equals the sum of the two marginal $\Gamma$ averages by the logarithm of a tensor product. Subtracting the field in bits adds $\langle H\rangle_a-\langle H\rangle_{u_l}$ and its $b$ counterpart on **both** sides, since the field is a sum and is invariant under the phase of a direction. Divide the entropic terms by $\ln2$. This gives the inequality for every field. The one-site terms are nonnegative at contacts. [Gour–Friedland, Lemmas 4, 6 and proof of Theorem 5](../refs/gour-2011-local-additivity-1105.6122/paper.pdf)

:::

::: {.step #p3-s3}

The same bound and splitting hold on the finite directions at a singular product. Here are details of the limiting argument. Pad the two matrices separately to squares and choose Schmidt bases. In each factor set $E_a=\{u\in V:u\perp a,\ (I-P_a)u(I-Q_a)=0\}$, and likewise $E_b$. If the product double-null block of $y$ vanishes, then its projection onto the one-rung double-null block tensored with **all** matrices on the other rung vanishes. Contracting the other rung with $b$ and with $b^\perp$ separately gives $y_1\in E_a$ and $z\in E_a\otimes E_b$, and similarly $y_2\in E_b$. The local terms have zero product double-null block, so $z$ does too. Choose the Schmidt lists in step 2 inside $E_a,E_b$.

Replace $a$ by the normalized diagonal matrix $a_\delta\propto a+\delta(I-P_a)$ in its padded Schmidt bases, and similarly for $b$. Each $u\in E_a$ stays orthogonal to $a_\delta$ exactly. Transfer the compressed field from $\mathbb Ca\oplus E_a$ to $\mathbb Ca_\delta\oplus E_a$ by this isometry. The projected sphere gradient tends to zero by the continuous first derivative in amplitudes. Step 2's bound on the normal block requires no stationarity. At the regularized product the mixed entries of step 1 are $o(1)$: the transported product and normal frames have bounded first derivatives, and their contractions with this gradient tend to zero. Replace $a,b$ by $a_\delta,b_\delta$ in the three tangent summands. In the fixed signed-dilation eigenbasis the entries between two vanishing levels are $O(\delta)$, because the limiting double-null block was zero. Their divided differences are $O(1+|\ln\delta|)$: the nonzero regularized amplitudes vanish at worst as $\delta^2$ and $h'$ is odd with size $O(|u|(1+|\ln |u||))$. All remaining coefficients converge to the finite ones in Statement 2. This also applies to the single-site terms. Passing to the limit proves the assertion. For nonunit components scale the finite forms by their squared norm. Strictness when both sites are stiff follows from steps 1–2 and the nonnegative weights. Directions with $\ell>0$ were settled by Statement 2.

:::

::: {.step #p3-s4}

An explicit radius can be obtained even at rank loss. Let $s_i>0$ be the **distinct occupied probabilities** of the product $x$. Form the polynomial $P$ interpolating $-\log_2 s$ with multiplicity four at each $s_i$ (matching through derivative three), and with multiplicity two at $\eta$, where $\eta=2^{-j}\min_i s_i$ and $j\ge1$. Write $h_\eta(s)=sP(s)=\sum_{k\ge1}a_k s^k$. For $s>0$ the Hermite interpolation remainder has the sign of the even derivative of $-\log_2 s$ times a product of even powers, hence is nonnegative. At zero $h_\eta(0)=0$. This gives a global polynomial minorant of the entropy integrand. Moreover $h'_\eta(0)=P(0)\ge-\log_2\eta$: in Newton interpolation order the repeated $\eta$ nodes first. Every term evaluated at zero is nonnegative after the first because the divided differences of the negative logarithm alternate in sign (the repeated-node mean-value formula).

Let $m_\eta$ be the minimum eigenvalue of the real **half**-Hessian at $x$ of $\operatorname{Tr}h_\eta(ZZ^\dagger)-\langle H_{[2]}\rangle$. It has exactly the same finite smooth form $q_0$ as Statement 2 plus $P(0)\ell$, by applying the dilation formula to $h_\eta(u^2)$. The positive spectral jets match and its second derivative at zero is $2P(0)$. If $q_0$ is strictly positive on unit directions in $\ker L$, some finite $j$ has $m_\eta>0$. Otherwise a sequence of unit minimising directions with nonpositive values would limit to $\ker L$ by compactness, contradicting positivity there. Use the first successful $j$ and set
$$
 B_\eta=8\|H_{[2]}\|_{\rm op}+\sum_k |a_k|(2k)^3,\qquad
 R_x=\min\{\pi/2,\ 3m_\eta/B_\eta\}.
$$
Each moment $\operatorname{Tr}(\sigma^k)$ is the expectation, on $k$ copies, of a cyclic permutation on Alice (expand the indices). The great circle is generated by a Hermitian matrix of norm one, so differentiating this expectation three times bounds its absolute third derivative by $(2k)^3$; use the same argument for the field. The polynomial slack and its first derivative vanish at $x$. Taylor's formula gives at least $m_\eta t^2-B_\eta|t|^3/6\ge m_\eta t^2/2$ up to $R_x$. This bounds the true $G$ at projective angle $|t|=\arccos|\langle x,x(t)\rangle|$. A zero-dimensional ray space needs no radius test. If every contact is stiff, the compact contact set consists of finitely many isolated points (apply the same argument at one site). The least of these product radii excludes a negative vector near **every** product of contacts.

:::

::: {.step .qed}

Gour–Friedland, Theorems 5 and 7, concern minimum output entropy of channels, equivalently entropy on complex matrix subspaces with **constant** field. Their Theorem 5 covers two nondegenerate minima and also a pair with one nondegenerate minimum. Ruskai–Yard, Theorems 2 and 9, also treat relative entropy against a specified output reference, which supplies a field of a special form. The inequality in step 2 accommodates an arbitrary supporting matrix on the input. The following refinement handles two smooth degenerate contacts as well. [Ruskai–Yard, Eqs. (52)–(53)](../refs/ruskai-2021-local-additivity-2111.11385/paper.pdf)

:::
:::

::: {.statement title="3a. Every product of square, invertible contacts has a positive exclusion distance"}

Choose active local spaces once for each rung so that **all vectors in its support** fit there. The invertibility hypothesis **H4** is that the two contact coefficient matrices are square and invertible in these spaces. Even at two degenerate tilted contacts, $q_{ab}$ is strictly positive on $a^\perp\otimes b^\perp$. Let $\mu$ be the smallest eigenvalue of this real normal half-Hessian, $s$ the least singular value of $a\otimes b$, and $m=s^2/4$. For a nonempty normal space put
$$
 C=\frac{8|\ln m|+24/m+8/m^2}{\ln2}+8\|H_{[2]}\|_{\rm op},\qquad
 R=\min\{\pi/8,\ s/10,\ \mu/(5C)\}.
$$
Every ray at angle at most $R$ has $G\ge0$. If all contacts meet this fixed-space invertibility hypothesis, the minimum of these radii on the compact set of product contacts is strictly positive. When one rung has a one-dimensional input there are only products and its partner's one-site inequality suffices.

:::

::: proof

::: {.step #p3a-s1}

Use the independently chosen positive diagonal Schmidt coordinates of Statement 3, step 2. In Lemma 6 of Gour–Friedland the bound $\Phi(rs)\le\widetilde\Phi(r)+\widetilde\Phi(s)$ has equality only for $r=s$. Here $\Phi(r)=(r+1)\ln|r|/(r-1)$, with its continuous values at $\pm1$, and $\widetilde\Phi(r)=(\Phi(r)+\Phi(-r))/2$. On the anti-Hermitian part of a normal $z$ the left coefficient is $\Phi(-rs)$ for **positive** ratios of amplitudes $r,s$. Apply the lemma with $r,-s$: the inequality there is strict at every entry. Therefore equality in the normal bound of Statement 3 requires $z=z^\dagger$. All square matrices here act between the identified Schmidt bases; this property refers to those bases.

:::

::: {.step #p3a-s2}

Suppose a nonzero normal cost were zero. Its Schmidt slice spaces (the spans of the $u_l$ and $v_l$ with $c_l>0$) lie in the kernels of the positive semidefinite Hermitian forms $\bar q_a,\bar q_b$, since the lower bound is zero. Phase averaging a real quadratic form produces such a Hermitian form. Hermiticity of $z$ implies its first slice space is closed under adjoint: take all contractions of $z$ with arbitrary second-site matrices and use $z^\dagger=z$. It therefore contains a nonzero Hermitian $u$. Yet $q_a(iu)>q_a(u)\ge0$. Indeed the field and the $\Gamma$ term are phase invariant, while the entropy penalty $M$ in Eq. (22) switches from $\Phi(r)$ to $\Phi(-r)$ at each entry. The difference $4r\ln r/(r^2-1)$ is strictly positive for every $r>0$, with limit two at one. Thus $\bar q_a(u)>0$, a contradiction. Compactness of the normal unit sphere gives $\mu>0$.

:::

::: {.step .qed}

For a test ray at angle $t\le R$ from $x=a\otimes b$, choose a closest product $x'$ across rungs. Its distance to the test ray is $v_*\le t$, and its distance to $x$ is at most $2t$. Each of its two factors is at angle at most $2t$ to its original factor since the product overlaps multiply. Choose factorwise geodesic rotations giving $x'=U(u_*)x$ up to phase with $U(u)=e^{iuL}$, $\|L\|\le1$, $u_*\le4t$. The test ray equals $U(u_*)(x\cos v_*+y\sin v_*)$ up to phase with a unit normal $y$ at $x$, by its rung Schmidt decomposition. The case $v_*=0$ follows directly from the one-site slack.

On this two-parameter patch the amplitude differs from $x$ by at most $u+|v|\le5t\le s/2$, so every Alice eigenvalue stays above or at $m$. All partial derivatives of the amplitude through order three have norm at most one. For the reduced matrix the corresponding trace norms are at most $2^j$ at order $j$ by the product rule and $\|AB^\dagger\|_1\le\|A\|_F\|B\|_F$. The identity $d\ln\sigma[D]=\int_0^\infty(\sigma+h)^{-1}D(\sigma+h)^{-1}\,dh$ follows from the scalar resolvent integral and differentiation. It and its derivative have operator norm bounds $1/m$ and $1/m^2$ times the norms of the directions. Differentiating $-\operatorname{Tr}\sigma'\ln\sigma$ twice now bounds either third derivative $\partial_u\partial_v^2G,\partial_v^3G$ by $C$ (the three terms containing one first and one second derivative of $\sigma$ contribute at most $24/m$). The field contributes at most $8\|H_{[2]}\|$. Therefore $\partial_v^2G(u_*,v)\ge2\mu-5Ct\ge\mu$. At $v=0$ the product slack is nonnegative and its normal derivative vanishes even at a non-contact product. Integrate twice. For uniformity, the least normal eigenvalue and least singular value vary continuously on the fixed-rank compact contact family.

:::
:::

**What one can tell the user.** Binding for formation cannot start with a negative quadratic mode of a product of contacts. At stiff contacts, or at square invertible contacts even with flat one-site modes, it requires a jump of at least the stated angle. Higher-order departure at general degenerate, rank-deficient contacts is unresolved here. The distance concerns individual vectors. A mixture of an optimal product preparation with any cheaper preparation can have arbitrarily small mixing weight.

## Smooth costs can bind locally

::: {.statement title="4. The smooth test needs the right field"}

For finite $p>1$ put $T=\operatorname{Tr}(\sigma^p)$ and $S_p=\log_2(T)/(1-p)$. Use the same signed dilation as in Statement 2, now with $h(u)=|u|^{2p}$. It is twice continuously differentiable even at zero. Let $T_1=\sum_i h'(u_i)B_{ii}/2$ and let $T_2$ be the first term of the formula for $q_0$ with this $h$ (the term with factor $1/4$). Against any normalized candidate field $K$ on the two rungs the linear and quadratic coefficients are
$$
 g_1=\frac{T_1/T}{(1-p)\ln2}-2\operatorname{Re}\langle y,Kx\rangle,\qquad
 q=\frac{T_2/T-T_1^2/(2T^2)}{(1-p)\ln2}
     +\langle K\rangle_x-\langle K\rangle_y .
$$
Given an optimal one-site ensemble, the product ensemble has a local **disproof** of optimality if no Hermitian matrix fits its values and first derivatives, or if the fitted matrix has negative slack curvature at any of its atoms. When all the first jets fit, a negative eigenvalue is exactly a quadratic unstable direction. This applies to any $C^2$ two-rung cost and to a polynomial in the projector.

:::

::: proof

::: {.step #p4-s1}

Use the trace differentiation in Statement 2 and the ordinary chain rule for the logarithm. For an arbitrary real polynomial $f(P)$ substitute $P+t(xy^\dagger+yx^\dagger)+t^2(yy^\dagger-P)$ into it and take terms through degree two, subtracting the field. For each product atom $x$ require $\langle x,Kx\rangle=f(x)$ and $2\operatorname{Re}\langle y,Kx\rangle=df_x(y)$ for each real tangent basis vector (use both $u$ and $iu$). Spanning and [rf-duality]{.node} give at most one fitting Hermitian matrix and require its feasibility for optimality. Compute the real matrix of $q$ by polarization on the $2(r^2-1)$ unit real/imaginary tangent axes. A negative direction contradicts feasibility. The product average is the mean-field price for any cost additive on product rays; for another polynomial it is the average for the specified candidate preparation.

:::

::: {.step #p4-s2}

Simply substituting the *sum* field can falsely diagnose an instability. Put $c_p=p/((1-p)\ln2)$ and $L_a=\Pi_V[(\sigma_a^{p-1}/T_a)\otimes I]|_V$. For $u\perp a,v\perp b$ the entropy derivative at $a\otimes b$ in $u\otimes v$ is $2c_p\operatorname{Re}(\langle u,L_a a\rangle\langle v,L_b b\rangle)$. A sum field always gives zero in that direction. On the house disc at $p=2$, the pure cost as a function of concurrence $c$ is $-\log_2(1-c^2/2)$, strictly convex and increasing. Hence the same constant-$c$ chords are optimal by the triangle inequality. At an interior chord end $a=(\alpha,\beta)>0$ with $\alpha\ne\beta$, $u=(-\beta,\alpha)$ gives $\langle u,L_a a\rangle=\alpha\beta(\beta^2-\alpha^2)/T_a\ne0$. Taking the same rung twice disproves the proposed general stationarity of the Rényi sum-field test. Symmetry giving a constant field, or the full jet test in step 1, resolves this issue.

:::

::: {.step .qed}

Here is a genuine soft Rényi roof. Take $u=|00\rangle$, $v=(|11\rangle+|22\rangle+|33\rangle)/\sqrt3$, $\rho=(P_u+P_v)/2$ and $p=2$. In their span a pure state with weight $s$ on $v$ has purity $g(s)=(1-s)^2+s^2/3$. Its cost is at least $s\log_2 3$. Indeed $g(s)3^s$ equals one at the endpoints. Its derivative has the sign of $g'+(\ln3)g$, an upward quadratic with negative constant term and positive value at one, so its unique interior extremum is a minimum. The endpoints give equality and $H=(\log_2 3)P_v$ supports the one-site roof. Their four product atoms have stationary entropy and are eigenvectors of $H_{[2]}$, so it fits the jets. At $uu$ take the unit direction $vv$. For $s=\sin^2t$ the slack is
$$
 -\log_2((1-s)^2+s^2/9)-2s\log_2 3
   = \frac{2(1-\ln3)}{\ln2}t^2+O(t^4)<0
$$
for sufficiently small nonzero $t$. Explicitly replace mass $1/4$ of $uu$ and mass $s/[4(1-s)]$ of $vv$ by equal weights on $\sqrt{1-s}\,uu\pm\sqrt s\,vv$, with total weight $1/[4(1-s)]$. The two signs cancel the off-diagonal entries. For $s<1/2$ this is feasible and its cost change is that total weight times the negative slack. Thus all its atoms can be arbitrarily close to product contacts. The local minimum-output results of Gour–Kemp, Theorem 1(a,b), concern a constant field and at least one nondegenerate minimum. The different one-site prices here matter. [Gour–Kemp, Theorem 1 and Lemma 3](../refs/gour-2016-local-renyi-1601.00982/paper.pdf)

:::
:::

## Two antisymmetric rungs

::: {.statement title="5. No finite stability threshold on the antisymmetric support"}

The antisymmetric hypothesis **H5** takes $d\ge3$, $V=\bigwedge^2\mathbb C^d$ (the matrices $Z=-Z^{\mathsf T}$), and $\rho=I_V/\dim V$. A unit simple wedge $a_{ij}=(|ij\rangle-|ji\rangle)/\sqrt2$ costs one bit. At $x=a_{12}\otimes a_{12}$, and at its local unitary orbit, all finite $p>1$ have the same eigenvectors of the half-Hessian. Their eigenvalues are
$$
 \frac{p}{(p-1)\ln2}\ \times\ \{0,\tfrac12,1\}
$$
with absent modes omitted. The kernel consists exactly of rotations of the two occupied planes. The least transverse coefficient diverges like $1/[2(p-1)\ln2]$ as $p\downarrow1$. At $p=1$ the transverse cost instead starts with $\ell\,t^2\log_2(1/t^2)$. At $p=\infty$ the product **is** locally unstable.

:::

::: proof

::: {.step #p5-s1}

Every pure antisymmetric vector has largest Schmidt probability at most $1/2$: the squared norm of the projection of a product $u\otimes v$ onto $V$ is $(1-|\langle u,v\rangle|^2)/2$. The Rényi minimum is therefore one bit, with equality at finite $p>1$ exactly at a flat rank-two spectrum (equivalently a simple wedge: a rank-two skew matrix has its two-dimensional column space as its wedge plane). Averaging any ray over the local action $U\otimes U$ gives $I_V/\dim V$. Diagonal phases kill distinct wedge entries and basis permutations make the diagonal uniform. Independent copies do the same on the tensor square. Thus the least two-copy pure cost equals the roof at $\rho^{\otimes2}$ by this explicit orbit preparation. This is the symmetry reduction of [mc-renyi]{.node}. [Grudka–Horodecki–Pankowski, Proposition 1 and Eqs. (5)–(12)](../refs/grudka-2009-renyi-counterexamples-0911.2515/paper.pdf)

:::

::: {.step #p5-s2}

Let $P$ denote the active Alice two-rung space $\operatorname{span}\{1,2\}^{\otimes2}$, also the active Bob space in these coordinates. For every tangent matrix $Y$, $PYP=0$: on one rung the skew block on the first two indices is a multiple of $a_{12}$. Hence the four initially positive probabilities are $1/4+O(t^2)$. Statement 2's kernel calculation gives total weight $\ell t^2+O(t^3)$ outside these four. Their power sum is $4^{1-p}-p4^{1-p}\ell t^2+o(t^2)$ including all other probabilities, whose $p$th powers are $O(|t|^{2p})$. This gives the displayed factor times $\ell$.

Classify a wedge by the number $i=0,1,2$ of its indices outside $\{1,2\}$. In its four matrix entries on a pair of wedges of types $i,j$, the fraction with row in $P$ is $(1-i/2)(1-j/2)$, and the same holds for columns. These events are disjoint away from the base wedge pair. Distinct basis pairs occupy disjoint entries, even after the projections. Thus $\ell$ is diagonal, with entries $1-2(1-i/2)(1-j/2)$. Only $(0,1),(1,0)$ give zero. These change one of the vectors spanning an occupied plane at one site and are precisely the tangent to the product orbit. If $m=\binom d2$ and $a=2(d-2)$, the complex multiplicities are $2a,a^2,m^2-1-2a-a^2$, respectively.

:::

::: {.step #p5-s3}

The positive transverse Hessian gives a finite neighbourhood even though the orbit is flat. An explicit one works for all $1\le p\le k$ at once, with integer $k\ge2$. The polynomial slack $4^{1-k}-\operatorname{Tr}\sigma^k$ has normal coefficient at least $m_k=k4^{1-k}/2$ by step 2. Its third derivative along a unit great circle has absolute value at most $(2k)^3$ by Statement 3. Choose a closest product of simple wedges (compact unitary orbit). The shortest ray geodesic to the given vector starts orthogonal in the real tangent metric to that orbit, by differentiating the overlap with its footpoint. Up to angle $\min(\pi/2,3m_k/(2k)^3)$ Taylor's bound makes the polynomial slack nonnegative. Then $S_p\ge S_k\ge2$ by monotonicity of the Rényi entropy in its order (convexity of $\log\sum_i\lambda_i^p$ and its value zero at one). This also excludes continuous approach to this orbit at a **finite** onset order.

:::

::: {.step #p5-s4}

To see binding away from the orbit take the pairing vector $\sum_{i<j}a_{ij}\otimes a_{ij}/\sqrt m$. In grouped leg coordinates its coefficient matrix is $(|\Omega\rangle\langle\Omega|-\mathrm{Swap})/(2\sqrt m)$ with $\Omega=\sum_i|ii\rangle$. Squaring gives one probability $(d-1)/(2d)$ and $d^2-1$ copies of $1/[2d(d-1)]$. Its entropy decreases strictly with $p$ since the positive probabilities differ. The unique crossing with two bits at an order above one for the listed dimensions follows by comparing its explicit entropy at one and infinity. Beyond that crossing its orbit is a cheaper preparation. These are upper bounds for the onset, without assuming that this vector minimizes at intermediate orders. The computed comparison is given below.

:::

::: {.step .qed}

At infinite order the cost is $-\log_2\lambda_{\max}$. Put $Y=(a_{13}\otimes a_{13}+a_{23}\otimes a_{23})/\sqrt2$. On the span of $(|11\rangle+|22\rangle)/\sqrt2$ and $|33\rangle$ the amplitude $x\cos t+Y\sin t$ has matrix $\left(\begin{smallmatrix}\cos t&\sin t\\ \sin t&0\end{smallmatrix}\right)/2$. Its larger eigenvalue $(\cos t+\sqrt{1+3\sin^2t})/4$ exceeds $1/2$ for all sufficiently small nonzero $t$. The largest Schmidt probability exceeds $1/4$. Thus the local threshold is absent among finite orders, or equals infinity if that endpoint is included. The limits $p\to\infty$ and $t\to0$ need different treatment. A polynomial example of the same kind at $d=3$ uses the cost $-(u-1/2)(u-1/4)$ with $u=\operatorname{Tr}\sigma^2$. All one-site rays and all their products cost zero. Step 2 at $p=2$ shows $u<1/4$ near the product in this direction, giving negative cost and hence a cheaper orbit preparation.

:::
:::

**Numerical comparison.** The pairing crossings and complex dimensions below are from the SVD and projected Gram matrix in [the run](../runs/mc-fluct/checks.json). The exact multiplicity formula is in step 2.

| $d$ | flat modes | modes of weight $1/2$ | modes of weight $1$ | pairing crosses two bits at $p$ (numerical) |
|---:|---:|---:|---:|---:|
| 3 | 4 | 4 | 0 | 4.782311 |
| 4 | 8 | 16 | 11 | 3.397945 |
| 5 | 12 | 36 | 51 | 2.934649 |
| 6 | 16 | 64 | 144 | 2.702437 |

The laboratory's [purity bounds](../runs/mc-renyi/ppt_lp.json) give $1/4$ at $d=3,n=2$, hence exactly two bits for $1\le p\le2$ there. Its upper bound $9/34$ on purity at $d=4$ does not decide equality. Local stiffness by itself cannot improve these global certificates.

## Fix the number of rungs and increase the number of bosons

::: {.statement title="6. The quadratic quantum Hamiltonian and the constraint"}

The polynomial hypothesis **H6** fixes $n$, so one boson's space $D=V^{\otimes n}$ is fixed. For a cost polynomial in the pure projector of degree $k$, the exact lift of [bo-lift]{.node} at a fixed field has the quadratic oscillator as its limit **on each fixed finite set of excitation occupations** about a stationary contact. The theorem on convergence of the entire low spectrum quoted below has additional hypotheses. A one-particle-density constraint imposes another minimisation.

:::

::: proof

::: {.step #p6-s1}

Use a basis with the contact first and expand the field-subtracted and offset-subtracted polynomial homogeneously as $\sum_{\alpha,\beta}c_{\alpha\beta}\bar z^\alpha z^\beta$, with $|\alpha|=|\beta|=k$ (multiply by powers of $\|z\|^2$). Its value on the unit sphere is the slack. Its exact lift is $\sum c_{\alpha\beta}(a^\dagger)^\alpha a^\beta/(N)_k$, where $(N)_k=N(N-1)\cdots(N-k+1)$: the condensate expectation gives each monomial exactly and polarization fixes the operator. Excitation occupations count particles outside the first mode, e.g. one particle in the second mode and $N-1$ in the first. On states with at most $M$ excitations, for fixed $M,k$, a term with $s$ excited creation and annihilation symbols together, after multiplying by $N$, has scale $N^{1-s/2}$. Indeed each ground-mode factor is $\sqrt{N-m}$ with $0\le m\le M+k$, an excited factor is at most $\sqrt{M+k}$, and $(N)_k/N^k\to1$. Terms with $s=0,1$ are absent by zero value and stationarity. Terms with $s=2$ have limit equal to the quadratic Taylor coefficient with $\bar z_i,z_j$ replaced by $a_i^\dagger,a_j$, keeping creation operators first. The higher terms tend to zero. This proves convergence of finite matrix entries, including the pair creation and annihilation entries. It does not bound the number of excitations in an actual low-energy eigenvector.

:::

::: {.step #p6-s2}

For example, write the real quadratic coefficient as $z^\dagger A z+\operatorname{Re}\sum B_{ij}\bar z_i\bar z_j$ with $A$ Hermitian and $B$ symmetric. The operator just found is $\sum A_{ij}a_i^\dagger a_j+\tfrac12\sum(B_{ij}a_i^\dagger a_j^\dagger+\bar B_{ij}a_ia_j)$. Its frequencies are those of the canonical linear Hamilton equations, not the ordinary eigenvalues of a real Hessian. For $q=\alpha(\operatorname{Re}z)^2+\beta(\operatorname{Im}z)^2$ with $\alpha,\beta>0$, set $z=(Q+iP)/\sqrt2$ and $[Q,P]=i$. Rescaling $Q,P$ inversely gives spacing $\sqrt{\alpha\beta}$ and lowest energy $(\sqrt{\alpha\beta}-(\alpha+\beta)/2)/2$. The scalar comes from ordering the operators. At two sites the tangent contains both one-site tangent spaces **and** $a^\perp\otimes b^\perp$ of complex dimension $(r-1)^2$. For the von Neumann quadratic form the first two blocks retain the one-site values and the last is the interaction to compute. For an arbitrary smooth extension agreeing on products, use its full fitted-field Hessian, including possible mixed entries. An uncoupled sum of two independent quantized oscillators has sums of excitation energies. A union of spectra instead describes competing distinct wells.

:::

::: {.step #p6-s3}

**Literature theorem.** Nam–Seiringer take the one-particle space $L^2(\Omega)$ and a one-body operator $T\ge1$ with compact resolvent (discrete levels tending to infinity). Their interaction is the two-body multiplication operator $w(x_i-x_j)/(N-1)$, $w$ real and even, $w^2\le C(T\otimes I+I\otimes T)$. Suppose the energy per particle on condensates (the Hartree functional) has exactly $J$ minimizers up to phase, all with a strictly positive Hessian on the tangent as specified there. Their Theorem 4, Eq. (11), gives for each fixed $\ell$ the limit of $\lambda_\ell(\mathcal H_N)-Ne_H$: it is the $\ell$th member of the ordered union, with multiplicities, of the $J$ quadratic spectra of Eq. (5). For energy per particle the corresponding term is this eigenvalue divided by $N$. An added scalar one-body operator merely shifts the energy; the substantive issues for our lift are the allowed interaction, quantization and marginal constraint. Deleporte's Theorems A–B cover smooth functions with finitely many isolated positive-Hessian minima on compact quantized phase spaces, including complex projective space, for the operator obtained by compressing multiplication by that fixed symbol (Toeplitz quantization). Specifying the symbol to order $1/N$ matters if changing quantization. [Nam–Seiringer, Eqs. (1), (5), (11)](../refs/nam-2014-collective-excitations-1402.1153/paper.pdf) · [Deleporte, Definition 1.4 and Theorems A–B](../refs/deleporte-2019-toeplitz-wells-1609.05680/paper.pdf)

:::

::: {.step .qed}

For the polynomial lift $H_N$, the constrained value is the maximum over fields $K$ of $\operatorname{Tr}K\rho^{\otimes n}+\lambda_{\min}(NH_N-d\Gamma(K))/N$, by [bo-lift]{.node}, Statement 2. A fixed-field expansion gives a lower bound here. Its minimizing quantum state need not have the requested marginal, several contacts may be necessary, and the finite-level optimal field may move with $N$. For a two-body lift there **is** the fixed-density bound $0\le R_f-L_N^{\rm pol}\le t(K_2)/(N-1)$, with $t(K_2)$ the largest sum of singular values of the matrix of the doubly transverse pair transition from a condensate ([bo-twobody]{.node}, Statement 2). On the balanced logical qubit $f=\langle Z\rangle^2$ it is attained at every even $N$. No coefficient for general constrained polynomial roofs is deduced here. At integer $p>1$ it is $\operatorname{Tr}\sigma^p$ that is polynomial. The logarithm is harmless when locating a pure-state extremum with constant field, but taking the logarithm after averaging changes a roof. Von Neumann entropy uses Statement 2 at rank loss; neither that expansion nor the Schur yield is a polynomial Bogoliubov theorem. The session's general fluctuation, doublet, and field-to-Schur energy shift remain conjectural. The smooth interior house frequencies below are classical quadratic data.

:::
:::

## Increase the number of copies in the product state

::: {.statement title="7. The Gaussian field of the source and the second-order price"}

On the rung Hilbert space take centered Hermitian observables $X$ (subtract $\operatorname{Tr}\rho X$ times the identity). Write $F^{\rm obs}_n(X)=n^{-1/2}\sum_jX_j$. In $\rho^{\otimes n}$ these converge in ordered characteristic functions to centered Gaussian observables with symmetric covariance $C(X,Y)=\operatorname{Tr}\rho(XY+YX)/2$ and commutator $i\omega(X,Y)I$ where $\omega(X,Y)=\operatorname{Tr}\rho[X,Y]/i$. A Gaussian field here means exactly that the ordered exponentials have the limit written in the proof. Its canonical pairs come from distinct eigenvalues of the rung density. This limit describes the state being prepared. It supplies no second-order formula for its roof.

:::

::: proof

::: {.step #p7-s1}

For a finite ordered list $X_l$ the expectation of the product of exponentials factors into the $n$th power of $\operatorname{Tr}\rho\prod_l e^{iX_l/\sqrt n}$. Expand through order $1/n$. Centering removes the linear term and the fixed finite-dimensional remainder is $O(n^{-3/2})$. The limit is
$$
 \exp\left[-\tfrac12 C\!\left(\textstyle\sum_l X_l,\sum_l X_l\right)
            -\tfrac i2\sum_{l<m}\omega(X_l,X_m)\right].
$$
The commutator of the two empirical fluctuations itself is a sample mean of the one-site commutator and converges in state mean square to its expectation. These are distributional statements in the product state. Goderis–Verbeure–Vets give the Gaussian limit and central part in Theorem 3.1 and Proposition 3.2. Kahn–Guţă, Theorem 4.4, gives the ordered-product central limit. Their Theorem 4.3 is stronger for full-rank states with simple spectrum: nearby statistical models at scale $n^{-1/2}$ can be transformed by channels in both directions into shifted classical and oscillator Gaussians, uniformly on the stated local sets. Guţă–Kahn, Theorem 1.1, gives the qubit rotation model. [Goderis–Verbeure–Vets](../refs/goderis-1989-noncommutative-central-limits-BF00341282/paper.pdf) · [Kahn–Guţă](../refs/kahn-2008-local-normality-0804.3876/paper.pdf) · [Guţă–Kahn](../refs/guta-2005-qubit-normality-quant-ph-0512075/paper.pdf)

:::

::: {.step #p7-s2}

In an eigenbasis of $\rho$, for $\lambda_i>\lambda_j$ use $X=|i\rangle\langle j|+|j\rangle\langle i|$ and $Y=-i(|i\rangle\langle j|-|j\rangle\langle i|)$. Divide both by $\sqrt{2(\lambda_i-\lambda_j)}$. They have limiting commutator $iI$ and equal variance $(\lambda_i+\lambda_j)/(2(\lambda_i-\lambda_j))$. Different index pairs have zero cross covariance and commutator. Count each pair of **basis vectors** from distinct eigenspaces, including multiplicity. Centered operators commuting with $\rho$ have classical Gaussian limits; directions of zero variance disappear. For a qubit $\rho=(I+zZ)/2$, $0<z\le1$, the Pauli $X,Y$ divided by $\sqrt{2z}$ give one oscillator and $Z-zI$ an independent classical variance $1-z^2$. At $z=0$ all three Pauli variables are classical with unit variance. For negative $z$ reverse the axis. The elementary limit handles degeneracies directly.

:::

::: {.step .qed}

A change of the eigenvectors by any rung unitary gives the same abstract fluctuation field with relabelled observables; changing the physical Alice–Bob cut can change the price. A pure Bell rung and a pure product rung are isospectral with different formation. More generally one can assign the eigenvalues of a binding state to an orthonormal product basis to obtain a separable state. Specifying all physical observables and their identification does encode the state; an abstract list of Gaussian modes misses the cut and the optimisation.

For pure targets the unsmoothed roof is **exactly** $F_n=nS(\rho_A)$. The different, fixed-error pure-state dilution task of Datta–Leditzky, Definition 5.17 and Theorem 5.19, needs $nS(\rho_A)-\sqrt{nv}\,\Phi^{-1}(\epsilon)+O(\log n)$ bits for $0<\epsilon<1$ in their error convention. Here $\Phi$ is the standard normal distribution function and $v=\operatorname{Var}_{i\sim\lambda}(-\log_2\lambda_i)$ on the positive Schmidt weights. This is the variance in [bo-limits]{.node}, Statement 3. On the house circle, for one Schmidt weight $u=\cos^2(\theta/2)$ it is $u(1-u)\log_2^2(u/(1-u))$, with endpoints by continuity. The full mixed house family has $F_n=nE_F$ by [rb-formation]{.node}, Statement 4. In general subadditivity gives $F_n=nE_C+o(n)$ and $F_n\ge nE_C$. More precisely $0\le F_n-nE_C\le\lfloor n/k\rfloor(F_k-kE_C)+F_{n\bmod k}-(n\bmod k)E_C$ for each fixed $k$, with $F_0=0$. No universal $\sqrt n$ coefficient or rate stronger than this for arbitrary mixed-state $F_n$ was found in the cited results. [Datta–Leditzky, Theorem 5.19](../refs/datta-2014-second-order-asymptotics-1403.2543/paper.pdf)

:::
:::

## Increase the local dimension

::: {.statement title="8. What the random-support limit computes"}

The random-subspace hypothesis **H7** fixes Alice output dimension $k\ge2$ and $0<t<1$. Choose a uniformly random subspace $V_m\subset\mathbb C^k\otimes\mathbb C^m$ of dimension $D_m\sim tkm$. Here $m$ is the environment dimension. Neither $m$ nor $k$ counts bosons or copies. As $m\to\infty$ the one-rung set of output spectra and the spectrum of one specified two-rung vector have exact limits.

:::

::: proof

::: {.step #p8-s1}

For probability vectors $a$, define $\|a\|_{(t)}$ as the limiting largest eigenvalue of the compression of $\mathrm{diag}(a)\otimes I_m$ to $V_m$. The deterministic set is the simplex cut by all half-spaces $\langle a,\lambda\rangle\le\|a\|_{(t)}$, taking eigenvalues up to permutation. Almost surely the eventual spectrum sets lie in every neighbourhood of this set and contain each compact subset of its relative interior (use the source's simplex/eigenvalue convention). This is Belinschi–Collins–Nechita, Eq. (18), Thm. 5.2 of the random-subspace paper. The one-bit paper, Prop. 2.2, Eqs. (5)–(6), Thms. 2.4 and 5.2, gives the limiting least entropy as $S(x_*)$ where $x_*=(a_*,(1-a_*)/(k-1),\ldots)$ and, writing $u=1/k$,
$$
a_*=\begin{cases}
(\sqrt{t(1-u)}+\sqrt{u(1-t)})^2,&t+u<1,\\
1,&t+u\ge1.
\end{cases}
$$
This computes the limiting minimum by an explicit spectral vector. [Random subspaces, §5](../refs/belinschi-2010-random-subspaces-1008.3099/paper.pdf) · [Almost one bit, Thms. 2.4 and 5.2](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf)

:::

::: {.step #p8-s2}

Pair an orthonormal basis $v_i$ of $V_m$ with its conjugate in $\overline{V_m}$ in the unit vector $\sum_i v_i\otimes\bar v_i/\sqrt{D_m}$. Its Alice probabilities converge almost surely to $\gamma=(t+(1-t)/k^2,(1-t)/k^2,\ldots,(1-t)/k^2)$. Thus $2S(x_*)-S(\gamma)$ is the limiting saving of this **test vector** below two one-use minima. At fixed $t$ and then $k\to\infty$ the saving tends to $h_2(t)$, hence to one bit at $t=1/2$. Theorem 6.3 reports a positive saving first at $k=183$ for this limiting Bell test; its threshold analysis uses a numerical study of the explicit scalar function. Other vectors, ensembles and simultaneous limits are separate questions. [Collins–Nechita I, Thm. 6.5](../refs/collins-2009-random-channels-i-0905.2313/paper.pdf) · [Collins–Nechita II, Thm. 5.2](../refs/collins-2009-random-channels-ii-0906.1877/paper.pdf) · [Belinschi–Collins–Nechita, Thms. 6.2–6.3 and Eq. (58)](../refs/belinschi-2013-one-bit-1305.1567/paper.pdf)

:::

::: {.step .qed}

For a finite realization with a strict saving, the two rung marginals of this vector are $\tau=I_{V_m}/D_m$ and $\bar\tau$. Each one-site roof is at least the minimum on its support. The sum of the two optimal fields has expectation $E_F(\tau)+E_F(\bar\tau)$ on the test vector because its marginals are known. Its price is therefore negative. By Statement 1 with different targets, formation at $\tau\otimes\bar\tau$ is strictly subadditive. The proof gives a strict sign; the size of the pure-vector saving is not the size of the roof deficit. For identical uses take the equally weighted locally distinguishable flagged sum of $\tau,\bar\tau$, as in [sh-reference]{.node} and [mc-meanfield]{.node}; a two-input **roof** deficit $\Delta$ gives at least $\Delta/4$ per rung of the flagged pair. The fixed house dimension has no such limit and no binding. Also the brief's historical suggestion about a lack of explicit examples needs updating. Shou–Gorshkov's 2026 preprint, Thm. 1.1 and Props. 4.2–4.3, specifies a deterministic identical-use channel and Bell test; the same marginal argument applies. [Pomeransky, Eqs. (33)–(34)](../refs/pomeransky-2003-strong-additivity-quant-ph-0305056/paper.pdf) · [Shou–Gorshkov](../refs/shou-2026-constructive-2609.23946/paper.pdf)

:::
:::

## On the circle

::: {.statement title="9. All six real curvatures on the house disc"}

On $\operatorname{span}\{|00\rangle,|11\rangle\}$ let $\rho=(I+xX+zZ)/2$ be mixed and $0<c=|x|<1$. A local sign change makes $x=c$. Write $F(c)=h_2((1+\sqrt{1-c^2})/2)$ and $k=2F'(c)/c$. In the two-copy tangent at **any** of the four products of chord ends the half-Hessian is diagonal:
$$
\begin{array}{c|cc}
 &\text{real amplitude}&\text{imaginary amplitude}\\ \hline
 \text{change the first rung}& k-2/\ln2&k\\
 \text{change the second rung}& k-2/\ln2&k\\
 \text{change both rungs}&2k-2/\ln2&2k .
\end{array}
$$
In particular all six curvatures are positive. Restriction to real preparations keeps the first column. In fact $G_n\ge0$ globally at every $n$ here.

:::

::: proof

::: {.step #p9-s1}

The chord ends are $a=(\alpha,\beta)$ and $(\beta,\alpha)$ with positive entries, $\alpha^2=(1+\sqrt{1-c^2})/2$ and $\beta^2=1-\alpha^2$. The field including intercept is $H=(F(c)-cF'(c))I+F'(c)X$ by [rb-formation]{.node}, Statement 1, and [qb-formation]{.node}, Statement 3. At either end $a$, $\operatorname{diag}(-\log_2 |a_i|^2)-H$ annihilates $a$ and equals $kP_{a^\perp}$: compare off-diagonal entries using $\alpha\beta=c/2$. Here $F'(c)=c\,\operatorname{atanh}(\sqrt{1-c^2})/(\sqrt{1-c^2}\ln2)$, so $k>2/\ln2$.

:::

::: {.step #p9-s2}

For a product $a\otimes b$ the amplitude is diagonal in the four bit words. In Statement 2 the cross-probability tangent on bit word $i$ is $2(a\otimes b)_i\operatorname{Re}y_i$. Thus the subtracted entropy metric is $(2/\ln2)\|\operatorname{Re}y\|^2$. The remaining operator is $k(P_{a^\perp}\otimes I+I\otimes P_{b^\perp})$. Its three real tensor axes are $a^\perp\otimes b,a\otimes b^\perp,a^\perp\otimes b^\perp$, using unit real perpendiculars. This gives both columns. The canonical oscillator spacings associated to the first two axes are $\sqrt{k(k-2/\ln2)}$ and to the genuinely two-rung axis $\sqrt{2k(2k-2/\ln2)}$. This is the interaction mode missing from a list of the two one-site frequencies. It is a statement about the classical quadratic coefficient; its appearance in the spectrum of the entropy reader is open.

:::

::: {.step .qed}

At $x=0$ the two computational poles give the zero supporting field. At a product pole each tangent has $\ell=1$, and the finite coefficient is $1/\ln2-\sum_i |y_i|^2\log_2 |y_i|^2$ over the three other words, by the Shannon entropy of the four diagonal probabilities. At a pure target $V$ is one-dimensional and there are no support-tangent directions. For all mixed or pure house states, [rb-formation]{.node}, Statement 4, gives $F_n=nF(|x|)$, so Statement 1 supplies the global inequality. In Statement 7 the mixed house source is exactly the qubit example after rotating its Bloch axis to $(x,0,z)$ of length $\sqrt{x^2+z^2}$. The purity limit in the antisymmetric example and the large random supports are different physical systems.

:::
:::

## What was checked

All eleven regression tests passed. The code computes $G$ directly from singular values. It obtains its derivatives independently from a Hermitian eigensystem and divided differences, with rank tolerance $10^{-12}$. It accepts finite $p\ge1$ and normalized states and orthogonal unit tangents. Use an isometric input basis, a Hermitian field including its offset, and a gap separating nonzero singular values from the numerical rank cutoff. The infinite-order example has its own exact two-dimensional compression.

- [Entropy and derivative routines](../src/mc-fluct/fluct.py), [run script](../src/mc-fluct/check.py), [tests](../test/mc-fluct/test_fluct.py), [numerical data and parameters](../runs/mc-fluct/checks.json).
- From the repository root run `bin/light -- .venv/bin/python -B src/mc-fluct/check.py` and `bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-fluct`. All floating-point comparisons are numerical, with seed and steps in the data file.
- The house tests compare all six analytic entries at every product end for three concurrences. The rank-opening tests include both a first-order and a later opening of the new singular value. The antisymmetric check forms the projected Gram matrix over the entire tangent basis, reconstructs the pairing spectrum by a separate SVD, and compares finite differences at $p=1,2,4,8$. The four dimensions' pairing crossings agree with the independent [laboratory run for $d=3$](../runs/mc-renyi/twocopy_d3.json), [for $d=4$](../runs/mc-renyi/twocopy_d4.json), [for $d=5$](../runs/mc-renyi/twocopy_d5.json), and [for $d=6$](../runs/mc-renyi/twocopy_d6.json) to the six decimals in the table. The first cheaper grid points there occur above the corresponding pairing crossings. Their smallest normal **second derivative** is twice the smallest coefficient in Statement 5.
- The random tests use three Haar two-qubit subspaces at each rank two and three. The targets are selected to have known optimal fields. At rank two we use the mixed center, the two roots of the determinant quadratic, and the antipodal chord ends of [qb-formation]{.node}. The action in Statement 1 recovers the field. At rank three, in singular-vector bases put the omitted vector in the form $\operatorname{diag}(s,-t)$, $s,t>0$. Three positive matrices proportional to $\left(\begin{smallmatrix}t&w\\\bar w&s\end{smallmatrix}\right)$ with $|w|=\sqrt{st}/2$ and three equally spaced phases span its orthogonal complement. All have the same normalized concurrence $c$. On unit amplitudes the operator $J=2P_{(|00\rangle+|11\rangle)/\sqrt2}-I$ has $\langle J\rangle=|\operatorname{Tr}Z|^2-1\le 2|\det Z|$ since $|\operatorname{Tr}Z|$ is at most the sum of its singular values. Equality holds for the three positive matrices. Convexity and monotonicity of $F$ give the common exact supporting field $F(c)I+F'(c)(J-cI)$ compressed to this support. Their equal mixture has rank three, with a continuous family of contacts. Randomness is in the supports and test directions, not an assumption that generic fitted numerical fields are optimal.
- Across the house and Haar products the largest centered second-difference error in the coefficient was $3.65\cdot10^{-5}$ at step $10^{-4}$ (tolerance $10^{-4}$). In the wedge examples the log-subtracted and smooth quadratic checks at step $2\cdot10^{-4}$ agreed within $4\cdot10^{-7}$ in the recorded run. The rank-two flagged $p=2$ example saves $1.7612\cdot10^{-4}$ bits per pair at angle $0.05$ with zero computed mean residual. The test verifies both the mean and the sign. Numerical eigensystem radii are illustrative; the radius statements are algebraic inequalities.

## Is this the natural form?

There are two geometries. Use the occupied Schmidt row and column spaces to decide whether entropy is twice differentiable in a direction. Use the rung product manifold to decide which changes can exploit binding. They are different cuts of the same four-party vector. Along the product manifold the price is the sum of known one-site slacks. Testing the genuinely two-rung directions exposes both the positive normal stiffness for invertible von Neumann contacts and the negative mode for the flagged Rényi example.

## Unresolved / failed

The universal assertion of a positive exclusion distance at every possible von Neumann product contact is open here for degenerate cases with singular Schmidt matrices. The flat normal block is a real obstruction to the radius proof. For instance $V=|0\rangle_A\otimes\mathbb C^2_B$ has constant zero slack, even in directions entangling the two rungs. After padding the Schmidt matrices to squares the strict multiplier gap in Statement 3a can disappear on their null blocks. This example has no binding; it explains why a proof using a strictly positive normal block cannot cover the remaining case. Semidefinite second variations alone do not control higher orders. The claim that any new Schmidt component costs a quadratic logarithm fails in Statement 2. A finite soft-mode threshold on the antisymmetric support fails in Statement 5. Smoothness alone and the one-site Rényi fields cannot decide binding. The general coefficient of $1/N$ for the constrained polynomial lift, the proposed entropy doublets of `bo-doublet`, the conjectural general `bo-fluct` spectrum, and a general second-order term of the mixed-state unsmoothed roof remain unresolved. The local computation does not determine the exact global binding onset at each finite $d$.

## Proposed dictionary entries

- $G_n$, the entropy of an $n$-rung ray minus the expectation of the sum of normalized one-rung supporting fields.
- $\ell=\|(I-P)Y(I-Q)\|_F^2$, the coefficient of $t^2\log_2(1/t^2)$ in entropy along a normalized ray geodesic. Here $P,Q$ are the occupied left and right Schmidt projections.
- For a unit ray tangent, the half-Hessian means the coefficient of $t^2$, one half the second derivative in the projective angle $t$.

## References fetched

Each of the following new directories under `refs/` contains `paper.pdf`, `paper.txt` (local text extraction) and `abstract.txt`. The citations above refer to the numbered results in these local copies.

- [Benatti–Narnhofer, additivity of formation](../refs/benatti-2000-additivity-quant-ph-0005126/paper.pdf), Prop. 3, Eq. (14), an earlier optimal-pair criterion. Pomeransky's Eq. (46) is the closer product-field calculation in Statement 1.
- [Gour–Friedland, local additivity](../refs/gour-2011-local-additivity-1105.6122/paper.pdf), Theorems 5, 7 and Lemma 6.
- [Ruskai–Yard, local additivity revisited](../refs/ruskai-2021-local-additivity-2111.11385/paper.pdf), Theorems 2, 9.
- [Gour–Kemp, Rényi local additivity](../refs/gour-2016-local-renyi-1601.00982/paper.pdf), Theorem 1.
- [Goderis–Verbeure–Vets, noncommutative central limits](../refs/goderis-1989-noncommutative-central-limits-BF00341282/paper.pdf), Theorem 3.1 and Proposition 3.2.
- [Guţă–Kahn, qubit normality](../refs/guta-2005-qubit-normality-quant-ph-0512075/paper.pdf), Theorem 1.1.
- [Kahn–Guţă, finite-dimensional normality](../refs/kahn-2008-local-normality-0804.3876/paper.pdf), Theorems 4.3–4.4.
- [Collins–Nechita, Random quantum channels I](../refs/collins-2009-random-channels-i-0905.2313/paper.pdf), Theorem 6.5.
- [Collins–Nechita, Random quantum channels II](../refs/collins-2009-random-channels-ii-0906.1877/paper.pdf), Theorem 5.2.
- [Belinschi–Collins–Nechita, random subspaces](../refs/belinschi-2010-random-subspaces-1008.3099/paper.pdf), Eq. (18), Theorem 5.2. Their *Almost one bit violation* and the other cited papers already had local copies.
