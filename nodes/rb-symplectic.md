---
id: "rb-symplectic"
title: "No phase space on a circle; the disc’s own symmetry"
status: "accepted"
status_note: "Round 1 accepted by Muse. Review responses below."
depends: "The rebit dictionary. [bo-hbar]{.node}, Statement 1 (sphere normalisation, rederived here). Loustau, Hyperbolic Geometry, Theorems 8.28 and 8.34 and Proposition 8.31. [fd-ensembles]{.node}, Statement 3. [rb-setup]{.node}, Statement 1. [rb-shape]{.node}, Statement 1. [rb-closed]{.node}, Statements 1–3. [rf-ratio]{.node}, Statement 1. [rb-toeplitz]{.node}, Statements 1–3."
source: "nodes/rb-symplectic.md"
---

Draw the square of cheapest mixtures for $\cos 4\theta$, with parallel chords beyond each side. Now push the centre of the disc to the right, taking the whole drawing along. The square becomes an off-centre quadrilateral. Straight chords stay straight, though some of the parallel families spread into fans. The new drawing answers a new mixing problem exactly. To read its price, we need to know how the push changes the weight of each pure state.

::: {.hyp #H1}

Use the rebit dictionary. The Bloch number is $m=z+ix$, with $z$ drawn to the right and $x$ up. The rim is the great circle $n_y=0$ of the qubit sphere. It consists of real rays $P(\theta)$ with $w=e^{i\theta}$. All roofs here use probability laws of real rays, including point masses.

:::

## What the real circle loses

::: {.statement title="1. The missing tangent direction"}

The pure rebit circle admits no nondegenerate alternating area form. On the qubit sphere the project's form is half the usual oriented area, with total area $2\pi$. Its restriction to the real circle is zero.

:::

::: proof

::: {.step #s1}

At a real ray every real tangent vector is a multiple of one vector.

::: pf

Use the unit representative $v=(\cos(\theta/2),\sin(\theta/2))$. Its real perpendicular space is a line. An alternating bilinear form vanishes on $(u,u)$, hence on every pair from this line. Nondegeneracy would require each nonzero $u$ to pair nontrivially with some tangent vector.

:::
:::

::: {.step .qed}

::: pf

Allow complex amplitudes and a second tangent $iu$ becomes available. The qubit form on vectors perpendicular to $v$ is $\varpi(u,u')=2\operatorname{Im}\langle u,u'\rangle$, so $\varpi(u,iu)=2\|u\|^2$. For $v=(\cos(\vartheta/2),e^{i\phi}\sin(\vartheta/2))$, the $\phi$ tangent of the ray is the projection $u_\phi=\partial_\phi v-v\langle v,\partial_\phi v\rangle$. Since $\partial_\vartheta v$ is perpendicular to $v$, we get $\langle\partial_\vartheta v,u_\phi\rangle=\langle\partial_\vartheta v,\partial_\phi v\rangle=i\sin\vartheta/4$. Thus $\varpi=\tfrac12\sin\vartheta\,d\vartheta\wedge d\phi$, of integral $2\pi$. Step 1 gives its real restriction. This is the phase space and normalisation of [bo-hbar]{.node}, Statement 1 (draft). There, pairing the velocity with $\varpi$ gives the derivative of the Hamiltonian. On the real circle the pairing can give only zero.

:::
:::
:::

## How to push the disc

::: {.hyp #H2}

Let $A$ be an invertible real $2\times2$ matrix. For a state $\rho$ put
$$
t_A(\rho)=\operatorname{Tr}(A^{T}A\rho),\qquad
K_A(\rho)=A\rho A^{T}/t_A(\rho).
$$
We also write $K_A(m)$ for the Bloch number of the image and $t_A(m)$ for the same trace. Its range on the disc lies between the smallest and largest eigenvalues of $A^TA$, so it is positive even on the rim.

:::

::: {.statement title="2. The open disc is the hyperbolic plane in chord coordinates"}

Under [H1]{.usehyp} and [H2]{.usehyp}, $K_A$ maps the closed disc onto itself, the rim onto the rim and every chord onto the chord joining its image endpoints. For interior points its invariant distance is given by
$$
\cosh d(m,n)=\frac{1-\operatorname{Re}(\bar m n)}
{\sqrt{1-|m|^2}\sqrt{1-|n|^2}} .
$$
These are the isometries of the Beltrami–Klein disc. The disc has two dimensions. Its orientation-preserving group has three real parameters.

:::

::: proof

::: {.step #p2-s1}

Normalising after a linear change preserves straight segments.

::: pf

Congruence preserves positivity and rank. The inverse is $K_{A^{-1}}$, since two successive normalisations give $K_B K_A=K_{BA}$. For a mixture $(1-p)\rho_0+p\rho_1$, its image is the mixture of the two images with second weight
$$
\frac{p\,t_A(\rho_1)}{(1-p)t_A(\rho_0)+p\,t_A(\rho_1)} .
$$
As $p$ runs from zero to one, so does this weight.

:::
:::

::: {.step #p2-s2}

The determinant gives the distance.

::: pf

Write an unnormalised matrix as $(sI+uZ+vX)/2$. Four times its determinant is $s^2-u^2-v^2$. The linear map $M\mapsto AMA^T/|\det A|$ preserves this quadratic form and its bilinear form, obtained by expanding the square of a sum. Lift $m$ to $(1,z,x)/\sqrt{1-|m|^2}$ on the sheet where the quadratic form is one and $s>0$. The bilinear form of two lifts is exactly the displayed $\cosh d$. The map carries lifts into lifts and gives $K_A$ on division by the first coordinate. This projection of the sheet is the Klein model. Its straight chords are hyperbolic lines. For example $m=\tanh u$ and $n=\tanh v$ on the real diameter have $d=|u-v|$. [Loustau, *Hyperbolic Geometry*, Theorem 8.28 (projection), Proposition 8.31, Eq. (8.6) (distance), and Theorem 8.34 (chords)](https://brice.loustau.eu/ressources/book.pdf#page=162)

:::
:::

::: {.step .qed}

::: pf

For any isometry $F$, put $A=\sqrt{\rho(F(0))}$. Since $K_A(0)=F(0)$, the isometry $G=K_{A^{-1}}\circ F$ fixes the centre. The distance from the centre determines $|m|$, so the distance formula for pairs shows that $G$ also preserves Euclidean dot products. Take the perpendicular radius vectors $r,ir$ with $0<r<1$. The images $G(r)/r,G(ir)/r$ form an orthonormal basis. The dot products of $G(m)$ with these two vectors are $z,x$, respectively, so $G$ is one rotation or reflection on the whole open disc. Real amplitude rotations through angle $\alpha$ rotate the Bloch disc through $2\alpha$, and $\operatorname{diag}(1,-1)$ reflects $m$ to $\bar m$. Thus $G$, and hence $F=K_A\circ G$, comes from a real filter. Only scalars fix every real ray (test the two basis lines and their sum). Dividing matrices by nonzero scalars gives the effective group $\mathrm{PGL}(2,\mathbb R)$. The positive-determinant part is $\mathrm{PSL}(2,\mathbb R)$, obtained by choosing determinant one and identifying $A$ with $-A$. Reflections supply the other component.

:::
:::
:::

The positive square root in the proof is a *boost*: it takes the centre to $m$ without an added rotation. Its especially simple formula on the rim will distinguish our new costs from trigonometric polynomials.

::: {.statement title="3. The boost seen from the rim"}

For $|m|<1$ and $A=\sqrt{\rho(m)}$, put $a=m/(1+\sqrt{1-|m|^2})$. Then on $|w|=1$ the new angle is given by the point
$$
K_A(w)=\frac{w+a}{1+\bar a w}.
$$

:::

::: proof

::: {.step #p3-s1}

Read the boost coefficients from the positive square root of $\rho=\rho(m)$.

::: pf

The identity $\rho^2-\rho+(\det\rho)I=0$ gives
$$
\sqrt{\rho}=\frac{\rho+\sqrt{\det\rho}\,I}{\sqrt{1+2\sqrt{\det\rho}}}.
$$
The numerator is positive and squaring verifies the formula. Reading off the entries gives $\alpha=\operatorname{Tr} A/2>0$ and $\beta=(A_{11}-A_{22}+2iA_{12})/2$ with $\beta/\alpha=m/(1+2\sqrt{\det\rho})=a$.

:::
:::

::: {.step .qed}

::: pf

Represent a real unit amplitude by $u=e^{i\theta/2}$, so $w=u/\bar u$. The symmetric matrix $A$ sends $u$ to $\alpha u+\beta\bar u$. Dividing by its conjugate and using Step 1 gives $(\alpha w+\beta)/(\alpha+\bar\beta w)=(w+a)/(1+\bar a w)$, the fractional linear (Möbius) map on the rim. Interior mixtures follow Statement 2's weight rule.

:::
:::
:::

## The price of the same tiling

::: {.hyp #H3}

Let $f$ be a continuous real cost on the rim. Define its transformed cost by $(A\cdot f)(P)=t_A(P)\,f(K_A(P))$.

:::

::: {.statement title="4. Covariance of the roof and every optimal law"}

Under [H1]{.usehyp}–[H3]{.usehyp}, at every state of the closed disc,
$$
\boxed{R_{A\cdot f}(m)=t_A(m)\,R_f(K_A(m)).}
$$ {#eq-filter-roof}
The optimal preparations for the new cost are obtained by moving those for $f$ back with $K_{A^{-1}}$ and changing their weights. The chords and polygons move by the same inverse map. The plane of a face can tilt.

:::

::: proof

::: {.step #p4-s1}

Move a law of mean $\rho$ forward by multiplying its mass at $P$ by $t_A(P)/t_A(\rho)$, then sending $P$ to $K_A(P)$.

::: pf

For any continuous test function $h$ the resulting law $\nu$ satisfies
$$
\int h(Q)\,d\nu(Q)=\frac{\int t_A(P)h(K_A(P))\,d\mu(P)}{t_A(\rho)}.
$$
Setting $h=1$ gives mass one. Testing the entries of $h(Q)=Q$ gives mean $K_A(\rho)$ because $t_A(P)K_A(P)=APA^T$. On each ray $t_{A^{-1}}(K_A(P))=1/t_A(P)$, and the same cancellation holds at the mean. The inverse change therefore recovers every mass and ray. This works for continuous laws as well as finite lists. At the centre, with $A=\sqrt{\rho(m)}$, this is [fd-ensembles]{.node}, Statement 3.

:::
:::

::: {.step #p4-s2}

Taking $h=f$ in Step 1 transports the entire objective.

::: pf

The lifted rim consists of the points $(\cos\theta,\sin\theta,f(\theta))$ in $\mathbb R^3$. In a finite mixture with more than four positive weights these points are affinely dependent. Moving the weights along that dependence until one reaches zero preserves their sum and their mean. Repeating leaves at most four points (Carathéodory’s reduction). The hull is therefore compact, as the continuous image of four copies of the rim and the compact set of four probability weights. The mean and price of any law lie in this hull by approximation with finite mixtures.

Every state has a rim ensemble by [rb-setup]{.node}, Statement 1, so the vertical slice above it is nonempty and compact and attains its lowest price. Step 1 identifies both minima and every minimising law because the factor $t_A(\rho)$ is fixed and strictly positive. This includes the sole law at a pure state.

:::
:::

::: {.step .qed}

::: pf

If $y_W(Q)=\operatorname{Tr}(WQ)$ is an affine lower plane for $f$, its pullback is $t_A(P)y_W(K_A(P))=y_{A^TWA}(P)$. The new gap is the old gap times the positive trace, so the new contacts are precisely the inverse images of the old ones. Their hull consists of means of laws supported on the contacts. Step 1 carries all such laws in both directions, so $K_{A^{-1}}$ carries the whole old contact hull onto the new one. This transports the contact picture of [rb-shape]{.node}, Statement 1. The pullback reverses composition, $A\cdot(B\cdot f)=(BA)\cdot f$. Multiplying $A$ by a scalar $s\ne0$ multiplies the cost and roof by $s^2$, even though it induces the same disc map.

:::
:::
:::

## Two signs give two chord families

For $\cos^2\theta$, mixing two points at the same $z$ attains the lower bound $(\mathbb E z)^2$. Subtract that cost from one on the rim and the roles of the coordinates switch. This change of direction survives a boost and matters for the sign in the ratio theorem.

::: {.hyp #H4}

Let $B,D,C$ be real symmetric $2\times2$ matrices, with $C$ positive definite. The two costs are $f_\pm=y_B\pm y_D^2/y_C$, with $y_D(\rho)=\operatorname{Tr}(D\rho)$ and likewise for $B,C$. The matrix $D$ plays the role of the numerator observable called $A$ in [rf-ratio]{.node}.

:::

::: {.statement title="5. The ratio roofs and their pencils of chords"}

Under [H1]{.usehyp} and [H4]{.usehyp}, let $a+b,a-b$ be the eigenvalues of $C^{-1/2}DC^{-1/2}$, with $b\ge0$. At every state, writing the expectations on the right at $\rho$,
$$
\begin{aligned}
R_{f_+}(m)&=y_B+y_D^2/y_C,\\
R_{f_-}(m)&=y_B-\big(y_D^2+4b^2\det C\det\rho\big)/y_C .
\end{aligned}
$$
Each non-affine cost is an affine function plus $b^2$ times a filtered $\cos^2\theta$, allowing a rotation of the axes. The plus sign keeps $y_D/y_C$ constant along an optimal chord. The minus sign keeps the perpendicular coordinate constant in the transformed disc.

:::

::: proof

::: {.step #p5-s1}

Make the denominator the trace, and diagonalise the numerator.

::: pf

Choose an orthogonal $U$ with $U^T C^{-1/2}DC^{-1/2} U=aI+bZ$, set $S=U^T C^{1/2}$ and write $u+iv=K_S(m)$. Then $t_S=y_C$ and $y_D=t_S(a+bu)$. Both $t_S$ and $t_S u=y_{S^TZS}$ are affine in the original disc. At a pure state,
$$
\begin{aligned}
 f_+&=y_B+t_S(a^2+2ab u)+b^2 t_S u^2,\\
 f_-&=y_B-t_S(a^2+2ab u+b^2)+b^2 t_S v^2,
\end{aligned}
$$
using $u^2+v^2=1$ on the rim. Thus the remaining cost is the filtered square of one coordinate. A literal equality to a filtered $\cos^2\theta$ alone would fail even for $D=C=I$ and $B=0$: the plus cost is one on the rim, whereas any filtered square has two zeros.

:::
:::

::: {.step #p5-s2}

The two displayed pure-state expressions, evaluated at the mixed state, are their respective roofs.

::: pf

Adding an affine cost adds its value at the mean to every ensemble price. The roofs of the squares $u^2$ and $v^2$ are the same squares throughout the disc by Jensen and the chord of constant coordinate ([rb-closed]{.node}, Statement 1). Apply Statement 4. For the minus sign, $1-u^2-v^2=4\det(K_S(\rho))=4\det C\det\rho/t_S^2$ yields the stated determinant correction.

:::
:::

::: {.step .qed}

::: pf

For $b>0$, equality in Jensen forces the prepared coordinate to be constant. The interior optimum is the uniquely weighted pair of rim endpoints. In the original disc the plus family has lines $y_D=h\,y_C$, and the minus family has lines $y_{S^TXS}=h\,y_C$ for varying $h$. Such a family is called a pencil. Write its two affine forms as linear forms on $(s,z,x)$, with $s=1$ the original disc plane. The common point in projective coordinates is a nonzero common zero of the two forms, taken up to scaling, with $s=0$ allowed. It is unique because the independent forms have a one-dimensional common kernel. If $s\ne0$, scale to $s=1$. The point is outside the closed disc because $y_C>0$ there. If $s=0$, $(z,x)$ gives the common direction of parallel lines. At $b=0$, $D=aC$ and both costs are affine, so every law is optimal. A rim state always has its single point mass.

:::
:::
:::

The sign in [rf-ratio]{.node}, Statement 1, is **minus**. For its real data the solution of its matrix equation is real symmetric by uniqueness, so its real eigenbasis supplies an optimal real ensemble as well. The smallest sign check is $B=0$, $D=Z$, $C=I$ at the centre. The plus roof is zero, attained on the $x$ diameter. The minus roof is $-1$, attained on the $z$ diameter. Using the plus pencil for the accepted theorem would give the wrong mixture.

## Concurrence on the two half-discs

::: {.statement title="6. Which boosts preserve concurrence"}

Under [H1]{.usehyp}, the logical two-qubit ray $\cos(\theta/2)|00\rangle+\sin(\theta/2)|11\rangle$ has concurrence $c=|\sin\theta|$. Its roof is $R_c(m)=|x|$. A horizontal chord $x=\mathrm{constant}$ always gives an equal-cost optimal preparation. For [H2]{.usehyp} the full transformed roof is
$$
R_{A\cdot c}(m)=|y_{A^T X A}(\rho)|.
$$
The transformed cost is a scalar multiple of $c$ exactly for diagonal and antidiagonal $A$, with multiplier $|\det A|$. Along the $z$ diameter the determinant-one boosts fix the cost. They come from rescaling the positive square root $A$ of Statement 3 to $A/\sqrt{\det A}$. The closed half-discs $x\ge0$ and $x\le0$ are the maximal convex regions where the roof is affine.

:::

::: proof

::: {.step #p6-s1}

On a real amplitude $(r,s)$, $c=2|rs|=|\operatorname{Tr}(XP)|$.

::: pf

The two-qubit coefficient matrix is $\operatorname{diag}(r,s)$, so this is the dictionary's twice-absolute-determinant formula. Averaging gives $\mathbb E|\sin\theta|\ge|\mathbb E\sin\theta|=|x|$. The two ends $w=\pm\sqrt{1-x^2}+ix$ attain equality, including their coincident limit. More generally every optimal law at $x>0$ has $\sin\theta\ge0$ almost surely, and conversely. Reverse the sign at $x<0$. At $x=0$ only the two $z$ poles can have mass. These are precisely the equality cases of the absolute-value bound. The roof $|x|$ equals $x$ on one closed half-disc and $-x$ on the other. On a segment joining points of opposite strict signs it vanishes at the crossing, strictly below the interpolation of the positive endpoint values. Thus any convex region of affinity lies in one closed half-disc. In particular there are many optimal chords inside either half-disc. The vertical diameter at the centre gives price one. The horizontal diameter gives zero. The entropy chords $x=\mathrm{constant}$ of [rb-closed]{.node}, Statement 3, are horizontal in these same coordinates.

:::
:::

::: {.step .qed}

::: pf

Statement 4 and Step 1 give $t_A(\rho)|y_X(K_A(\rho))|=|y_{A^T X A}(\rho)|$. A nonzero scalar multiple must preserve the two zero rays of $2|rs|$, the two amplitude axes. Invertibility forces the two axes to be fixed or exchanged, giving exactly the two matrix patterns stated. In either pattern the product of the output amplitudes before normalisation is $\pm(\det A)rs$, so the multiplier follows. For an off-axis positive boost take $A=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$. At $(1,0)$ the original cost is zero and the weighted new cost is $2|2\cdot1|=4$. Rescaling this example to determinant one preserves the contradiction.

:::
:::
:::

## A triangle and a square under a boost

::: {.statement title="7. Exact non-polynomial costs and their roofs"}

Under [H1]{.usehyp} and [H2]{.usehyp}, take $f_k(\theta)=\cos(k\theta)$, $k=3,4$. For $n=K_A(m)$, put
$$
h_k(n)=\max\!\left(\cos(\pi/k),\ \max_{0\le j<k}\operatorname{Re}(e^{-2\pi ij/k}n)\right).
$$
Then the entire new roof is
$$
R_{A\cdot f_k}(m)=t_A(m)\cos\!\big(k\arccos h_k(n)\big).
$$
The polygon has vertices $K_{A^{-1}}(e^{(2j+1)\pi i/k})$ and plane of height $-t_A(m)$. In each cap the optimal chords are the inverse images of lines parallel to the corresponding old side. Every boost moving the centre gives a rim cost with no finite trigonometric expansion. Its roof is rational on each piece and cannot be a single polynomial in $z,x$.

:::

::: proof

::: {.step #p7-s1}

Pull back the old polygon, its plane, and its supporting chords.

::: pf

[rb-closed]{.node}, Statement 2, gives the old roof as $\cos(k\arccos h_k)$, attained precisely by mixtures of minimum vertices in the polygon and by the chord at fixed side-normal projection in each open cap. Statement 4 takes its constant central plane $-1$ to $-t_A$ and transports every optimizer. For a side normal $(d_z,d_x)$ the parallel lines $d_z\operatorname{Re}n+d_x\operatorname{Im}n=h$ become
$$
y_{A^T(d_z Z+d_x X)A}=h\,t_A .
$$
For a positive diagonal $A$, the boost gives $n_z=(z+s)/(1+sz)$ and $n_x=\sqrt{1-s^2}\,x/(1+sz)$, with $s=K_A(0)\in(-1,1)$. This follows by multiplying the two diagonal entries and the off-diagonal entry of $\rho$ by their respective factors. The new lines are
$$
(d_z-hs)z+d_x\sqrt{1-s^2}\,x=h-d_zs .
$$
If $s d_x\ne0$, their direction varies with $h$. If $d_x=0$, they stay parallel. On a cap $\cos(k\arccos h)$ is the degree-$k$ multiple-angle polynomial in $h$. Here $h$ is the ratio of an affine numerator to $t_A$, so the roof $t_A\cos(k\arccos h)$ is rational.

:::
:::

::: {.step .qed}

::: pf

Take a positive boost as in Statement 3, with $a\ne0$, and retain its $\alpha>0$. On $|w|=1$ write $\phi=(w+a)/(1+\bar a w)$. The trace is $\alpha^2 |1+\bar a w|^2=\alpha^2(1+\bar a w)(w+a)/w$, so the new cost there is the rational function $t_A(w)(\phi^k+\phi^{-k})/2$. At $w=-a$ off the circle, $\phi^{-k}$ has a pole of order $k$, meaning that the power of $w+a$ left in the denominator after cancellation is $k$. Since $0<|a|<1$, both $\phi$ and $t_A$ have a simple zero there. Thus $t_A\phi^k$ vanishes there and $t_A\phi^{-k}$ retains a pole of order $k-1$. A trigonometric polynomial is a Laurent polynomial in $w$, a finite sum of integer powers of $w$, with poles possible only at zero and infinity. Equality on the whole rim would give a rational identity by clearing denominators, which is impossible. The restriction of any polynomial in $z,x$ to the rim is a Laurent polynomial too, ruling out a global polynomial roof. A scalar multiple of a boost changes only the scale. An orthogonal factor acting after a boost changes the harmonic to $\cos(\pm k\theta+\delta)$, with nonzero coefficients of both powers, so the same pole persists. If $A^T A$ is scalar, the action is a rotation or reflection with a constant multiplier and preserves polynomiality.

:::
:::
:::

## The finite matrix for a rational cost

::: {.hyp #H5}

Write a cost as $p(w)/q(w)$, with real trigonometric polynomials $p,q$ and $q>0$ on the rim. Choose $d\ge\max(\deg p,1+\deg q)$. For moments $b_{-j}=\bar b_j$, $b_0$ real, put $L_b(g)=\sum_{\ell=-d}^d \widehat g_\ell b_\ell$. This rule also applies to the complex polynomial $wq$.

:::

::: {.statement title="8. One positive matrix, also after a boost"}

Under [H1]{.usehyp} and [H5]{.usehyp}, $R_{p/q}(m)$ is the minimum of $L_b(p)$ subject to
$$
\mathbb T_d(b)\succeq 0,\qquad L_b(q)=1,\qquad L_b(wq)=m .
$$
It is one semidefinite programme of matrix size $d+1$, including for $|m|=1$. For the transform of any degree-$k$ trigonometric polynomial with $k\ge1$ one may take $d=k$.

:::

::: proof

::: {.step #p8-s1}

Absorb the denominator into the law.

::: pf

Set $d\nu=d\mu/q$. This is a finite positive measure since $\min q>0$. Its mass $b_0$ is free. Its moments give exactly the three constraints by [rb-toeplitz]{.node}, Statement 2, and its integral of $p$ is the original price. Conversely that statement represents any feasible list by such a positive measure. Then $d\mu=q\,d\nu$ has mass one, mean $m$, and the stated price. The two problems therefore have the same attainable prices. Since $p/q$ is continuous, the compact hull in Step 2 of Statement 4 gives a minimising $\mu$ at every $m$. The moments of $d\mu/q$ attain the matrix minimum. In plane language, a candidate affine $y$ lies below the cost exactly when $p-yq$ is nonnegative, so the square-factor test of [rb-toeplitz]{.node}, Statement 1, gives the same degree bound.

:::
:::

::: {.step .qed}

::: pf

On the rim both $t=t_A$ and $N=t K_A(w)=y_{A^T(Z+iX)A}(P)$ have degree at most one. For each harmonic $w^j$, $1\le j\le k$, the transformed term is $t(N/t)^j$. Putting it over $q=t^{k-1}$ gives numerator $N^j t^{k-j}$ of degree at most $k$. Conjugate harmonics give the conjugates and the constant term gives a multiple of $t^k$. Thus $\deg p\le k$ and $1+\deg q\le k$. A constant pure cost transforms to an affine function, whose roof is already known by taking its mean.

:::
:::
:::

## Prior results and checks

The filtering law of [fd-ensembles]{.node}, Statement 3, already transports all ensembles from the centre. Uhlmann, Proposition 4.1 and equations (51), (55)–(56), uses homogeneity and a change of ensemble for the special pure cost $|\langle\psi,\vartheta\psi\rangle|$. His Proposition 6.1 transports the faces for invariant costs under unitary and antiunitary symmetries. Verstraete, Dehaene and De Moor give determinant scaling of two-qubit concurrence under local filters in equation (2), and the corresponding Lorentz transformations in Theorem 2. Here the trace factor transports an arbitrary rebit cost and its faces. The real logical filter in Statement 6 can move either product ray, which is why its exact stabiliser matters. [Uhlmann, *Roofs and Convexity*](https://arxiv.org/abs/1108.3218), [Verstraete, Dehaene and De Moor, *Local filtering operations on two qubits*](https://arxiv.org/abs/quant-ph/0011111)

::: check

**Numerical check.** The standalone script `test/rebit/rb-symplectic/check_rb_symplectic.py` writes `runs/rebit/rb-symplectic/check.json`. With seed 427319, it solved direct linear programmes on 8,192 rim atoms. For 12 random-filter comparisons, including both determinant signs, the largest covariance discrepancy was $1.277\times10^{-15}$ on corresponding atom sets and $5.262\times10^{-7}$ against a moment programme for the continuous original cost. The LP feasibility tolerance was $1.000\times10^{-9}$ and the moment solver tolerance was $1.000\times10^{-8}$.

| Comparison | Largest absolute difference |
|:-----------|---------------------------:|
| Positive ratio formula against atom LP | $3.401\times10^{-6}$ |
| Negative ratio formula against atom LP | $1.186\times10^{-6}$ |
| Negative ratio against the matrix equation of [rf-ratio]{.node} | $7.105\times10^{-15}$ |
| Transformed concurrence against atom LP for the off-axis filter | $8.882\times10^{-16}$ |
| Boosted triangle against atom LP | $3.002\times10^{-7}$ |
| Boosted square against atom LP | $4.679\times10^{-7}$ |
| Rational moment programme against the closed form, both polygons | $8.315\times10^{-9}$ |
| General rational moment programme against atom LP | $7.795\times10^{-8}$ |

The run also checks the sphere area coefficient, invariance of hyperbolic distance, the rim map, inverse weights, concurrence’s zero-ray counterexample, a proportional ratio numerator, and the polygon interior, side, cap and pure rim. For an off-grid pure input its exact atom was included in the LP. The rational moment constraints at a pure input were checked directly on its one-atom moments. The comparisons above are floating-point results. Separate exact polynomial cancellation for $A=\operatorname{diag}(2,1)$ leaves a pole at $w=-1/3$ of order 2 for the triangle and 3 for the square.

:::

## Proposed dictionary entries

$t_A$ and $K_A$ denote the trace and the normalised state for a real filter in this node. The circle coordinates, moments and roof use the existing dictionary.

## Is this the natural form?

Keep the mass attached to the ray. An ensemble then consists of positive matrices that add to the state, and one linear operation sends every summand to $A(pP)A^T$. Reading off its trace gives the new mass. Reading off its ray gives the new endpoint. That single operation accounts for both the change of price and the motion of the drawing.

## Review r1: responses

1. Statement 7 restores the diagonal boost formulas and displays the equation of the transported line.
2. Statement 2 cites the locally checked projection, distance and chord results of Loustau. Its last step composes an arbitrary isometry with the inverse boost and recovers both coordinates from dot products.
3. Statement 5 defines the common projective point of a pencil, including parallel lines. Statement 7 defines Laurent polynomials and explains how to read the order of a pole after cancellation.
4. Statement 4 reduces the lifted hull to mixtures of at most four points. Its law transport carries every contact hull, and its attainment argument supplies the minimiser in Statement 8.
5. Statement 6 gives the determinant-one rescaling and shows why a convex region of affinity for concurrence lies in one closed half-disc.
6. Statement 1 projects the phase derivative onto the perpendicular space. Statement 3 now computes the square root in a numbered step before taking the rim ratio.
