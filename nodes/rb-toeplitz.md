---
id: "rb-toeplitz"
title: "The cost of a circle ensemble from its first moments"
status: "draft"
status_note: "Not yet reviewed."
depends: "Dictionary entries on polynomial costs, ensembles and witnesses. The circle moment lemmas are derived here."
source: "nodes/rb-toeplitz.md"
---

At the centre of the rebit disc, a fair coin can prepare two opposite points. Every such coin has the same first moment, zero. For the cost $\cos^2\theta$, the two vertical points cost zero and the two horizontal points cost one. The second moment distinguishes the coins. For a cost of degree $k$, the first $k$ moments tell us everything we need to minimise its average. A single positive matrix says which lists of moments are possible.

::: {.hyp #H1}

A rebit has state $\rho=(I+zZ+xX)/2$ and Bloch number $m=z+ix$ in the closed unit disc. At a pure state $P(\theta)$ this number is $w=e^{i\theta}$. A probability measure $\mu$ on the circle has moments $c_\ell=\int w^\ell\,d\mu$, with $c_0=1$ and $c_{-\ell}=\overline{c_\ell}$. Integrating the two coordinates of $P(\theta)$ shows that $\mu$ prepares $\rho$ exactly when $c_1=m$.

:::

::: {.hyp #H2}

The real cost $f(\theta)=\sum_{\ell=-k}^k\widehat f_\ell e^{i\ell\theta}$ has degree at most $k$, where $k\ge1$. Here $\widehat f_\ell=\int f(\theta)e^{-i\ell\theta}\,d\theta/(2\pi)$ and $\widehat f_{-\ell}=\overline{\widehat f_\ell}$. This includes every polynomial of degree at most $k$ in the entries of $P(\theta)$, since those entries are affine in $w,\bar w$. Conversely $w^\ell=(z+ix)^\ell$ on the circle for $\ell\ge0$. For a constant cost one can simply return the constant.

:::

## Two facts about the circle

::: {.statement title="1. A nonnegative polynomial on the circle is a square"}

For any real trigonometric polynomial $t$ of degree at most $k$, $t(\theta)\ge0$ at every angle if and only if $t(\theta)=|q(e^{i\theta})|^2$ for an ordinary polynomial $q$ of degree at most $k$. A nonzero $t$ has at most $k$ distinct circle zeros.

:::

::: proof

::: {.step #s1}

Remove the unused highest frequencies.

::: pf

Zero and positive constants have constant square roots. Otherwise let $d\ge1$ be the actual degree of the nonnegative $t$. Then $p(w)=\sum_{\ell=-d}^d\widehat t_\ell w^{d+\ell}$ has degree $2d$ and nonzero constant term. Its coefficients give the polynomial identity $p(w)=w^{2d}\overline{p(1/\bar w)}$. Thus nonzero roots off the circle occur in pairs $r,1/\bar r$ of equal multiplicity, as one also sees by reversing the factorisation of $p$.

:::
:::

::: {.step #s2}

A root on the circle has even multiplicity.

::: pf

At $w_0=e^{i\theta_0}$ write $p(w)=(w-w_0)^s h(w)$ with $h(w_0)\ne0$. Since $e^{i(\theta_0+u)}-w_0=iw_0u+O(u^2)$, the real function $t(\theta_0+u)=e^{-id(\theta_0+u)}p(e^{i(\theta_0+u)})$ has leading term $C u^s$ with real $C\ne0$. An odd $s$ would give opposite signs on the two sides.

:::
:::

::: {.step #s3}

Choose half the roots, counting multiplicities.

::: pf

Form a monic $Q$ with one member of each off-circle pair, repeated according to its multiplicity, and half the copies of each circle root. Its degree is $d$ and $Q(0)\ne0$. The polynomial $Q^\sharp(w)=w^d\overline{Q(1/\bar w)}$ supplies the complementary roots. Thus $p=C Q Q^\sharp$ as ordinary polynomials of degree $2d$. At any circle point where $t>0$, division by $w^d$ gives $C=t/|Q|^2>0$. Take $q=\sqrt C\,Q$.

:::
:::

::: {.step .qed}

::: pf

The construction gives the factor at the actual degree. A squared modulus is nonnegative, and the circle zeros of a nonzero factor are among its at most $k$ roots.

:::
:::
:::

::: {.statement title="2. Which moment lists come from measures"}

Given $c_0=1$, $c_1,\ldots,c_k\in\mathbb C$ and $c_{-\ell}=\overline{c_\ell}$, there is a probability measure with these moments exactly when
$$
\mathbb T_k(c)\succeq0,\qquad
[\mathbb T_k(c)]_{jl}=c_{l-j}\quad(0\le j,l\le k).
$$
A finite ensemble suffices. The same test works for finite positive measures when $c_0$ is their mass.

Here $T\succeq0$ means $v^*Tv\ge0$ for every complex column $v$. Strict positivity $T\succ0$ means the inequality is strict for every nonzero $v$.

:::

::: proof

::: {.step #p2-s1}

A moment matrix is positive.

::: pf

For $v=(v_0,\ldots,v_k)^T$ write $v(w)=\sum_j v_j w^j$. Even before a measure has been found, the real linear rule $L_c(t)=\sum_{\ell=-k}^k\widehat t_\ell c_\ell$ satisfies $L_c(|v|^2)=v^*\mathbb T_k(c)v$, by multiplying out the coefficients. For a measure this is $\int |v(w)|^2\,d\mu\ge0$.

:::
:::

::: {.step #p2-s2}

The possible finite positive sums of moment vectors form a closed convex cone.

::: {.step #p2-s2-1}

The convex hull $B$ of $s(w)=(1,w,\ldots,w^k)$ on the unit circle is compact.

::: pf

Use real coordinates $(c_0,\operatorname{Re}c_1,\operatorname{Im}c_1,\ldots)$. In the hyperplane $c_0=1$ any finite convex combination with more than $2k+1$ positive weights has an affine dependence among its points. Thus some real numbers $\alpha_i$, of both signs, obey $\sum_i\alpha_i=0$ and $\sum_i\alpha_i s(w_i)=0$. Subtract $t\alpha_i$ from each weight $p_i$, taking $t=\min_{\alpha_i>0}p_i/\alpha_i$. The new weights give the same point and one fewer positive weight. Iterating shows $B$ is the continuous image of $2k+1$ circle points and their closed simplex of weights, a compact set.

:::
:::

::: {.step #p2-s2-2}

The cone $K=\{s b:s\ge0,\ b\in B\}$ is closed, including at zero mass.

::: pf

If $s_n b_n$ converges, its first coordinate $s_n$ converges to a finite $s\ge0$. Some subsequence of $b_n$ converges in $B$, so the original limit belongs to $K$. Its only member of mass zero is zero.

:::
:::
:::

::: {.step #p2-s3}

A list outside $K$ fails the matrix test.

::: pf

Take the point $x\in K$ nearest to $c\notin K$. It exists by restricting to a closed ball about $c$ containing $0$. Minimising along $x+t(y-x)$ for $y\in K$ gives $(x-c)\cdot(y-x)\ge0$. Substituting $y=0,2x$ gives $(x-c)\cdot x=0$. Hence the real linear functional $h(y)=(x-c)\cdot y$ is nonnegative on $K$ and $h(c)=-\|x-c\|^2<0$. Evaluating it on the curve gives $t(\theta)=h(s(e^{i\theta}))\ge0$. Each real linear functional in these coordinates has the form $h(y)=a_0 y_0+2\operatorname{Re}\sum_{\ell=1}^k a_\ell y_\ell$, so $t$ has degree at most $k$ and $h(c)=L_c(t)$. Statement 1 gives $t=|q|^2$. Step $\langle1\rangle1$ now gives $q^*\mathbb T_k(c)q<0$.

:::
:::

::: {.step .qed}

::: pf

Positivity forces membership in $K$, whose members have finite representing measures by construction. The first coordinate fixes their mass. Necessity holds for arbitrary measures by step $\langle1\rangle1$.

:::
:::
:::

## The programme and its witness

::: {.statement title="3. The roof in one matrix (Theorem A)"}

Under [H1]{.usehyp} and [H2]{.usehyp} the least ensemble cost is
$$
R_f(m)=\min_{\substack{c_0=1,\ c_1=m\\\mathbb T_k(c)\succeq0}}
  \left(\widehat f_0+2\operatorname{Re}\sum_{\ell=1}^k\widehat f_\ell c_\ell\right).
$$
The objective is affine in the real variables, as are the entries of the single Hermitian matrix of size $k+1$ required to be positive semidefinite. Such an optimisation is called a semidefinite programme. Its dual maximises $y(m)$ over $y(u)=a+\operatorname{Re}(\bar b u)$, $a\in\mathbb R$, $b\in\mathbb C$, with $f(\theta)-y(e^{i\theta})\ge0$ everywhere. Both extrema are attained throughout the closed disc. In matrix form the dual condition is
$$
D\succeq0,\qquad
\sum_{j=0}^{k-\ell}D_{j+\ell,j}=\widehat{(f-y)}_\ell
\quad(0\le\ell\le k).
$$
The zeroth and first coefficients of $y$ are $a$ and $\bar b/2$.

:::

::: proof

::: {.step #p3-s1}

The primal equality is exact and attained.

::: pf

Integration of [H2]{.usehyp} gives the objective. Statement 2 gives the feasible lists in both directions. Each $m$ is a mixture of the two ends of a diameter through it. The feasible lists form a closed subset of the compact base in Statement 2. At $|m|=1$, $\int|w-m|^2\,d\mu=1-|m|^2=0$, so only the point mass at $m$ is feasible.

:::
:::

::: {.step #p3-s2}

The matrix equations express exactly the dual inequality.

::: pf

Put $u(w)=(1,\bar w,\ldots,\bar w^k)^T$. The Fourier coefficient of frequency $\ell\ge0$ in $u^*Du$ is the displayed diagonal sum. If $D\succeq0$ this function is nonnegative. Conversely Statement 1 gives $f-y=|q|^2=u^*qq^*u$, writing $q$ also for its coefficient column padded with zeros. An unrestricted positive $D$ therefore describes the same condition with linear equations. For any feasible pair the difference of the objectives is $\int(f-y)\,d\mu=\operatorname{Tr}(D\mathbb T_k(c))\ge0$, since $\mathbb T_k(c)=\int uu^*\,d\mu$.

:::
:::

::: {.step #p3-s3}

At an interior mean a supporting plane supplies equality.

::: pf

Let $A$ be the set of attainable $(\operatorname{Re}c_1,\operatorname{Im}c_1,L_c(f))$. It is a compact convex linear image of the mass-one base in Statement 2. Write $h=R_f(m)$ and identify a complex coordinate with its real pair. For $\epsilon>0$ the point $(m,h-\epsilon)$ is outside $A$. Take its nearest point in $A$ and the unit vector $(B_\epsilon,s_\epsilon)$ from the outside point towards that nearest point. The nearest-point inequality in Statement 2 gives a supporting plane there. Testing at $(m,h)$ gives $s_\epsilon\epsilon\ge\operatorname{dist}((m,h-\epsilon),A)>0$. As $\epsilon\downarrow0$, the distance is at most $\epsilon$. Along a subsequence the normals converge to a unit $(B,s)$ with $s\ge0$ and
$$
B\cdot(v-m)+s(t-h)\ge0\qquad((v,t)\in A).
$$
If $s=0$, the unit vector $B$ would satisfy $B\cdot(v-m)\ge0$ for every $v$ in the disc. Moving a little from the interior point $m$ in direction $-B$ rules this out. Thus $y(v)=h-B\cdot(v-m)/s$ is an admissible affine function with $y(m)=h$.

:::
:::

::: {.step #p3-s4}

A boundary point also has a global affine lower bound touching it.

::: pf

Let $m=e^{i\theta_0}$. On $-\pi\le t\le\pi$ the function $g(t)=f(\theta_0+t)-f(\theta_0)-f'(\theta_0)\sin t$ has $g(0)=g'(0)=0$ and $|g''|\le B_0=\|f''\|_\infty+|f'(\theta_0)|$. Twice integrating gives $g(t)\ge-B_0t^2/2$. Concavity of sine on $[0,\pi/2]$ gives $1-\cos t\ge 2t^2/\pi^2$. Hence
$$
y(e^{i(\theta_0+t)})=f(\theta_0)+f'(\theta_0)\sin t
       -\tfrac{\pi^2}{4}B_0(1-\cos t)
$$
is affine in the circle coordinates, lies below $f$ and takes the required value at $m$.

:::
:::

::: {.step .qed}

::: pf

Step $\langle1\rangle1$ attains the primal value. The planes from steps $\langle1\rangle3$ and $\langle1\rangle4$ attain that value in the matrix dual by step $\langle1\rangle2$.

:::
:::
:::

For comparison with the dictionary, the witness is $W=aI+(\operatorname{Re}b)Z+(\operatorname{Im}b)X$. Adding $e(W)=\min_\theta(f-y_W)$ to its constant gives the affine lower bound above. This is the circle version of the supporting plane in [rf-duality]{.node}, Statement 3(a,c). The boundary argument here uses the smoothness of the circle cost.

The smallest slice showing why positivity matters has $k=2$ and $m=0$. Reordering the matrix indices as $0,2,1$ leaves the block $\left(\begin{smallmatrix}1&c_2\\\bar c_2&1\end{smallmatrix}\right)$ and the entry one. Thus $c_2$ fills the unit disc. A finite list of linear inequalities in its real and imaginary parts would have a polygonal boundary.

## Where the atoms are

::: {.statement title="4. Contacts, support and weights"}

Under [H1]{.usehyp} and [H2]{.usehyp}, fix any optimal dual plane and a factor $f-y=|q|^2$. The circle zeros of $q$ are its contacts. A feasible measure is optimal exactly when it gives these contacts total mass one. For each optimal list $c^*$ one has $\mathbb T_k(c^*)q=0$.

For a nonaffine cost every optimal measure is supported on at most $k$ points. In particular no optimal measure at an interior mean has a density with respect to angle. Some optimal measure uses at most three points for every cost. For $f(\theta)=\cos4\theta$ at the centre, all mixtures of the two fair diagonals of the square of minima are optimal. Any singular feasible moment list has a unique representing measure. Its atoms are precisely the zeros of the monic kernel polynomial of *least* degree, and its weights follow from linear equations.

:::

::: proof

::: {.step #p4-s1}

Zero excess cost gives both contact and the kernel equation.

::: pf

By Statement 3 the excess is $\int |q(w)|^2\,d\mu=q^*\mathbb T_k(c)q$. A nonnegative function of zero integral vanishes almost surely. For a positive matrix a zero quadratic form forces the vector into its kernel, by diagonalisation. If a coefficient of $f$ of frequency $\ell\ge2$ is nonzero, no affine $y$ can make $q$ identically zero. Statement 1 then bounds the number of contacts, and a finite set has zero angular length. For an affine cost $y=f$ is optimal with $q=0$ and the entire circle in contact, so every feasible measure is optimal. A uniform law at the centre then even gives $\mathbb T_k=I$.

:::
:::

::: {.step #p4-s2}

Three atoms suffice, and two can cost more.

::: pf

By Statement 2 choose a finite optimal measure. Its mean belongs to the convex hull of its contacts in the plane. Apply the weight reduction in Statement 2, step $\langle2\rangle1$, in real dimension two to leave at most three weights. All retained points still have zero excess. For $f(\theta)=\cos3\theta$ and $m=0$, three equally weighted minima give $-1$. Any two-point law of mean zero is a fair antipodal pair, with average cost exactly zero. Throughout the open triangle of the three minima, the barycentric weights on those three points are positive and unique. No two of those points can prepare such a mean, and the compact set of two-point ensembles at fixed mean attains its minimum, so the two-atom gap there is strict.

:::
:::

::: {.step #p4-s3}

For a singular matrix the least-degree kernel polynomial picks out the occupied contacts.

::: pf

Take a representing law from Statement 2. A nonzero kernel polynomial forces it onto finitely many circle roots by step $\langle1\rangle1$'s integral argument, which holds for any kernel vector. Write its distinct atoms $w_1,\ldots,w_r$ and positive weights $p_i$. Then $r\le k$. A vector lies in the kernel exactly when its polynomial vanishes at every $w_i$. Every such polynomial is divisible by $h(w)=\prod_i(w-w_i)$, and $h$ itself is in the kernel. Thus $h$ is its unique monic polynomial of least degree and its roots are also the common roots of the whole kernel. A longer kernel polynomial can have extra roots.

:::
:::

::: {.step #p4-s4}

The matrix determines the degree, the polynomial and the weights.

::: pf

The columns $u(w_i)$ from Statement 3 are independent because their first $r$ rows have determinant $\prod_{i<j}(\bar w_j-\bar w_i)\ne0$. Since $\mathbb T_k=\sum_i p_i u(w_i)u(w_i)^*$, its rank is $r$ and the leading $r$ by $r$ block is invertible. Write $h(w)=w^r+\sum_{j=0}^{r-1}h_j w^j$. The first $r$ kernel equations and then the first $r$ moments are
$$
\sum_{j=0}^{r-1} c_{j-l}h_j=-c_{r-l}\quad(0\le l<r),\qquad
\sum_{i=1}^{r}p_i w_i^\ell=c_\ell\quad(0\le\ell<r).
$$
Both square systems are invertible by the preceding determinant. Any representing measure is carried by the roots of $h$ and has these weights, giving uniqueness for this fixed list.

:::
:::

::: {.step #p4-s5}

Four contacts can give many optimal lists at the same state.

::: pf

Take $f(\theta)=\cos4\theta$, $m=0$. The plane $y=-1$ has $f-y=|1+w^4|^2/2$. Its four contacts are $w_j=e^{i(\pi/4+j\pi/2)}$, $j=0,1,2,3$. The two diagonal directions of the square are independent. Hence mean zero says exactly that opposite weights coincide. All optimal laws have weights $(p,1/2-p,p,1/2-p)$ with $0\le p\le1/2$. At an endpoint only two contacts are occupied, although the displayed factor still has four circle roots. At any interior parameter the list has rank four, and changing $p$ changes its second moment $c_2=i(4p-1)$. More generally $\cos k\theta$ at zero attains the contact bound for $k\ge2$ by mixing the $k$ minima equally.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle2$ give the support and count assertions. Steps $\langle1\rangle3$–$\langle1\rangle4$ recover the measure belonging to a singular list. Step $\langle1\rangle5$ gives the square example.

:::
:::
:::

## Which measures we allow, which programme we get

::: {.hyp #H3}

For the density and approximation bounds take an interior mean $r_0=|m|<1$. A density is relative to $d\theta/(2\pi)$. Write $\omega=\max f-\min f$, $B=\|f''\|_\infty$ and $A_f=2\sum_{\ell=1}^k\ell^2|\widehat f_\ell|$. A polynomial density has degree at most $M\ge0$. A regular grid has $G\ge3$ equally spaced angles including zero.

:::

::: {.statement title="5. Restricting the ensemble"}

Under [H1]{.usehyp}–[H3]{.usehyp} the following table gives the values. Both error rates are analytic upper bounds, with the constants and feasibility conditions below. All statements in this node are **not yet reviewed**.

| Measures allowed | Programme at fixed $c_1=m$ | Value |
|:------------------|:---------------------------|:------|
| All probability measures | $\mathbb T_k(c)\succeq0$, $c_0=1$ | $R_f(m)$, attained |
| Square-integrable densities | $\mathbb T_k(c)\succ0$, $c_0=1$ | Infimum $R_f(m)$. An affine cost attains it. |
| Nonnegative polynomial densities of degree $\le M$ | One positive matrix of size $M+1$ for the density, with prescribed mass and mean | Minimum $U_M$ for $r_0\le\lambda_M=\cos(\pi/(M+2))$. $U_M\downarrow R_f(m)$ with error $O(M^{-2})$ |
| At most $n\ge1$ atoms with free positions | $\mathbb T_k(c)\succeq0$, $c_0=1$, $\operatorname{rank}\mathbb T_k(c)\le n$ | $n\ge3$ gives $R_f(m)$. Two atoms can cost more. The rank constraint can be nonconvex. |
| Atoms on a fixed grid | Linear programme in nonnegative weights of total one and mean $m$ | Minimum $V_G$ on the grid polygon. For the regular grid the error is $O(G^{-2})$ at fixed interior $m$. |

For the third row the objective is $L_c(f)$ with $c_\ell=0$ for $\ell>M$. For $M\ge1$ and $r_0\le\lambda_M$,
$$
0\le U_M-R_f(m)\le (1-\lambda_M)
  \left(A_f+\frac{r_0\,\omega}{\lambda_M(1-r_0)}\right).
$$
For the last row put $r_G=\cos(\pi/G)$. For $r_0<r_G$,
$$
0\le V_G-R_f(m)\le\frac{(2\pi/G)^2}{8}
       \left(B+\frac{\omega}{r_G-r_0}\right).
$$
The grid estimate applies to any real twice continuously differentiable periodic cost. For an irregular grid whose largest angular gap is $h<\pi$, the same estimate holds with $2\pi/G$ replaced by $h$ and $r_G$ by $\cos(h/2)$. Outside the grid polygon the grid value is infeasible. At a pure mean only its own point mass is possible. A density is then infeasible at every degree, and a grid is feasible exactly when it contains that point.

:::

::: proof

::: {.step #p5-s1}

A degree-$M$ density has a positive matrix description and its possible means form the disc of radius $\lambda_M$.

::: {.step #p5-s1-1}

The density can be written as $d(\theta)=|\sum_{j=0}^M v_j w^j|^2$, with $\sum_j|v_j|^2=1$.

::: pf

Apply Statement 1 to $d$ and integrate to enforce mass one. Its coefficient of $w^\ell$ is $c_{-\ell}$. Equivalently, as in Statement 3, use a positive $(M+1)$ by $(M+1)$ matrix whose lower diagonal sums are $c_{-\ell}$, whose trace is one, and whose first moment is $m$. Higher moments vanish above degree $M$. The matrix set is compact and its objective is linear, so a feasible minimum is attained.

:::
:::

::: {.step #p5-s1-2}

The greatest possible real part of the mean is $\lambda_M$, attained by an even density $K_M$.

::: pf

From the square, $c_1=\sum_{j=0}^{M-1}v_j\bar v_{j+1}$. Its real part is the quadratic form of the real symmetric matrix with $1/2$ on the two adjacent diagonals and zero elsewhere. For $s=1,\ldots,M+1$ the vector with entries $\sin((j+1)s\pi/(M+2))$, $0\le j\le M$, has eigenvalue $\cos(s\pi/(M+2))$ by the sine addition formula and zero end values at $j=-1,M+1$. The eigenvalues are distinct, giving a basis. Take for $K_M$ the square from the real unit eigenvector with largest eigenvalue, $s=1$. Then $K_M$ is even, has mass one and has mean $\lambda_M$. Rotating it gives every point of that radius and mixing rotations fills the disc. Rotation also shows that no mean lies outside. For $M=0$ only the uniform density occurs.

:::
:::
:::

::: {.step #p5-s2}

Smearing each atom by $K_M$ has controlled cost and the mean can be kept exact.

::: {.step #p5-s2-1}

Smearing means replacing a draw $w$ by $w e^{it}$ with an independent angle of density $K_M(t)$. Each moment $c_\ell$ is multiplied by the real number $\kappa_\ell=\int\cos(\ell t)K_M(t)\,dt/(2\pi)$. In particular the first moment is multiplied by $\lambda_M$.

::: pf

Independence gives the product, and evenness removes the sine term. The new density is the average of rotations of $K_M$ and has degree at most $M$. The identity $|e^{i\ell t}-1|\le\ell |e^{it}-1|$ follows by factoring a difference of powers. Squaring and averaging gives $0\le1-\kappa_\ell\le\ell^2(1-\lambda_M)$ for $\ell\ge1$. Since $|c_\ell|\le1$, [H2]{.usehyp} bounds the absolute cost change by $A_f(1-\lambda_M)$.

:::
:::

::: {.step #p5-s2-2}

Before smearing, mix an optimal law with a point mass in the direction of $m$.

::: pf

For $0<r_0\le\lambda_M$ the weight $\eta=r_0(1-\lambda_M)/[\lambda_M(1-r_0)]$ on the point $m/r_0$ lies in $[0,1]$ and makes the mean $m/\lambda_M$. For $m=0$ take $\eta=0$. This costs at most $\eta\omega$ extra. Step $\langle2\rangle1$ now restores exactly $m$. This gives the stated bound. Enlarging $M$ nests the density spaces, and $1-\lambda_M\le\pi^2/[2(M+2)^2]$. Thus the third row follows for each fixed $r_0<1$.

:::
:::
:::

::: {.step #p5-s3}

The moment lists of square-integrable densities are exactly the strictly positive matrices.

::: pf

For any probability density and nonzero polynomial $v$, its finite root set has zero angular length, so $\int |v|^2\,d\mu>0$. Conversely suppose $\mathbb T_k(c)\succ0$. For fixed $k$ choose $M\ge k$ large. By step $\langle1\rangle2$, $\kappa_\ell\to1$ for $0\le\ell\le k$, so eventually all are positive. Set $c'_\ell=c_\ell/\kappa_\ell$. The perturbed matrix tends to the given one in norm, hence is positive once the norm difference is smaller than the given least eigenvalue. By Statement 2, $c'$ has a representing law. Smearing it by $K_M$ gives exactly $c$ through order $k$, with a polynomial, hence square-integrable density. The third row and inclusion now give the infimum in the second row. For nonaffine costs Statement 4 excludes attainment. For affine costs any feasible density attains the infimum.

:::
:::

::: {.step #p5-s4}

The minimum number of atoms representing a list equals the matrix rank.

::: pf

Each atom contributes one rank-one matrix. For a singular list, equality follows from Statement 4. For a positive definite $T=\mathbb T_k(c)$ take $u=u(1)$ as in Statement 3, and subtract $tuu^*$ with $t=1/(u^*T^{-1}u)$. Conjugating by $T^{-1/2}$ leaves the identity minus the orthogonal projector onto $T^{-1/2}u$, so the remainder is positive of rank $k$. It is still constant along diagonals. Its mass $1-t$ is positive since the remainder is nonzero and positive with constant diagonal. Divide by $1-t$, apply the singular case, then restore mass and add the removed atom. At most $k+1$ atoms result. This gives the rank test for *at most* $n$ and Statement 4 supplies the roof comparison.

:::
:::

::: {.step #p5-s5}

Rounding an optimal ensemble to a regular grid changes its cost and mean by at most second order in the mesh width.

::: {.step #p5-s5-1}

Put $h=2\pi/G$. Round each angle to its two neighbouring grid angles with the linear interpolation weights. The new mean $m'$ satisfies $|m'-m|\le h^2/8$, and the new cost exceeds the old by at most $Bh^2/8$.

::: pf

At a point $a+t$ of an interval $[a,a+h]$, the endpoint displacements $-t,h-t$ have mean zero under weights $1-t/h,t/h$ and mean square $t(h-t)\le h^2/4$. Taylor's formula with bounded second derivative gives an absolute error at most $\|g''\|_\infty h^2/8$ for interpolating $g$. This also holds for a vector-valued $g$ by the integral remainder and the triangle inequality. Apply it to $f$ and to $e^{i\theta}$, whose second derivative has length one, then average the two estimates over the ensemble.

:::
:::

::: {.step #p5-s5-2}

The cost of correcting the mean is at most $\omega |m'-m|/(r_G-r_0)$.

::: pf

The grid polygon contains the centred disc of radius $r_G$ because each side is at distance $r_G$ from zero. Write $s=r_G-r_0>0$ and $\delta=|m'-m|$. If $\delta>0$, the point $m+s(m-m')/\delta$ lies in that disc, so some grid weights prepare it. Mix those weights into the rounded ensemble with fraction $\delta/(s+\delta)$. The resulting mean is $m$, and the cost increases by at most $\omega\delta/s$. With $\delta=0$ no correction is needed. Together with the preceding step this gives the displayed grid bound. Feasibility on any fixed grid is exactly membership in its convex hull.

This construction rounds and corrects any ensemble. Taking the infimum over its initial cost gives the grid estimate for any twice continuously differentiable periodic $f$. For an irregular grid with largest gap $h<\pi$, every side subtends an angle $h'\le h$ and cuts off a cap at distance $\cos(h'/2)\ge\cos(h/2)$ from the origin. Both steps therefore apply with the stated replacements when $r_0<\cos(h/2)$. Counting grid points alone gives no convergence rate. For example, include $1,-1$ and take all other points within $\pi/6$ of either one. Mean zero is feasible for every such grid, but each point costs at least $3/4$ for $f(\theta)=\cos^2\theta$, whose roof there is zero.

:::
:::
:::

::: {.step #p5-s6}

Both inverse-square orders are sharp already for $f(\theta)=\cos^2\theta$, $m=0$, whose roof is zero.

::: pf

On a regular grid with $G=4j+2$ ($j\ge1$), a pair of nearest grid antipodes misses the vertical diameter by $\pi/G$. They cost $\sin^2(\pi/G)$, the least value on the grid. For the density square from step $\langle1\rangle1$ the cost is $(1+\operatorname{Re}c_2)/2$. Here $\operatorname{Re}c_2$ is the quadratic form with entries $1/2$ at distance two from the diagonal. Even and odd indices give two separate adjacent-diagonal blocks of the kind diagonalised above. The longer block has $\lfloor M/2\rfloor+1$ entries. Its least eigenvalue $-\cos(\pi/(\lfloor M/2\rfloor+2))$ is attained on the even indices alone, which automatically gives $c_1=0$. Thus
$$
U_M=\tfrac12\left(1-\cos\frac{\pi}{\lfloor M/2\rfloor+2}\right).
$$
The formula includes $M=0,1$, when the second moment vanishes. The small-angle limits of sine and cosine give the matching orders $G^{-2}$ along the stated grids and $M^{-2}$ along all degrees.

:::
:::

::: {.step .qed}

::: pf

Statement 3 gives the first row. Steps $\langle1\rangle1$–$\langle1\rangle3$ give the density rows, step $\langle1\rangle4$ the atom row and step $\langle1\rangle5$ the grid row. The pure-state assertion is Statement 3, step $\langle1\rangle1$.

:::
:::
:::

**Closest prior results.** Sanyal, Sottile and Sturmfels, *Orbitopes*, Theorem 5.2 and equation (5.2), give exactly the moment matrix in Statement 2. Their equation (5.4) in that proof is the square factorisation of Statement 1 (Fejér–Riesz). The moment criterion is the classical Carathéodory–Toeplitz theorem. Their Corollary 5.3 treats convex hulls of trigonometric curves and Corollary 5.4 identifies the proper faces through their circle points. The roof takes a fixed-first-moment slice and minimises the linear functional of the remaining moments. These passages were read in the existing local copy in `refs/sanyal-2011-orbitopes-0911.5436/paper.txt`. [*Orbitopes*, §5.1](https://arxiv.org/abs/0911.5436)

::: check

**Check (numerical).** `test/rebit/rb-toeplitz/check_rb_toeplitz.py` writes `runs/rebit/rb-toeplitz/check.json`. On 24 random costs of degrees 2 through 5 and random interior states (seed 410276), the largest absolute difference between the matrix programme and a direct linear programme on 4096 angles was $3.380\times10^{-6}$. The grid weights matched mass and mean to $1.460\times10^{-12}$. For each case the script also lowers the grid dual plane by the interpolation error from Statement 5 and checks that the matrix value lies between this lower value and the grid cost, allowing $10^{-8}$ for numerical errors. Solver tolerances were $10^{-10}$ for the matrix programme and $10^{-9}$ for the grid programme.

For a cubic with three prescribed contacts and an added affine cost, recovery from the *optimised* matrix gave maximum root and weight errors below $1.141\times10^{-12}$ and $1.533\times10^{-13}$. The file also records the two- and four-atom solutions of the square example, the antipodal gap for the cubic, an affine cost, a pure state, a small highest harmonic, a fourth-order circle zero, and separate eigenvalue and grid checks of the two sharp error formulas.

:::

## What the qubit adds

A complex qubit has a whole sphere of pure states. Its ensemble must fix a third Bloch coordinate as well, and a circle cost needs an extension to those extra pure states. For example $f=1-n_y^2$ on the sphere restricts to the constant one on the real circle $n_y=0$. At the centre the rebit roof is one. An equal mixture of the two $y$ poles has the same centre and costs zero, the minimum on the sphere. The one-variable moment matrix therefore computes exactly the roof for ensembles of real rays.

## Proposed dictionary entries

- $m=z+ix$ is the Bloch number of $\rho=(I+zZ+xX)/2$. A pure rebit $P(\theta)$ has $w=e^{i\theta}$.
- $c_\ell(\mu)=\int e^{i\ell\theta}\,d\mu$ is a measure moment, $\widehat f_\ell=\int f(\theta)e^{-i\ell\theta}\,d\theta/(2\pi)$ a cost coefficient. Their pairing $L_c(f)=\sum_\ell\widehat f_\ell c_\ell$ is the average cost.
- $\mathbb T_k(c)=(c_{l-j})_{0\le j,l\le k}$ is the circle moment matrix. A coefficient column $q$ stands for the ordinary polynomial $q(w)=\sum_j q_jw^j$.
- $R_f(m)$ is the roof over real ensembles. Its affine circle witness is $y(u)=a+\operatorname{Re}(\bar b u)$. The Hermitian matrix $D$ represents the nonnegative difference $f-y$ by sums along its diagonals.
- $U_M$ and $V_G$ are the restricted minima over degree-$M$ densities and $G$ grid angles. Their feasibility radii in Statement 5 are $\lambda_M$ (exact density disc) and $r_G$ (inscribed grid disc). The normalised density $K_M$ attains the largest real first moment $\lambda_M$, and $\kappa_\ell$ is its $\ell$th moment. The bound uses $r_0=|m|$, $\omega=\max f-\min f$, $B=\|f''\|_\infty$ and $A_f=2\sum_{\ell=1}^k\ell^2|\widehat f_\ell|$. These approximation symbols are local to the node.

## Is this the natural form?

Each matrix entry is an average of a product $\bar w^j w^l$. Testing positivity therefore tests precisely the quantities an ensemble must average nonnegatively. On the circle these squares exhaust the nonnegative polynomial costs. The same matrix that gives the minimum then identifies its atoms whenever the optimum is singular.
