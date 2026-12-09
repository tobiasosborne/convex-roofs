---
id: "rb-schur"
title: "Every mixed rebit has the same choice of ensembles"
status: "draft"
status_note: "not yet reviewed"
depends: "Statements 2–4 of [rb-toeplitz]{.node}, the rebit dictionary entries, and Simon, “OPUC on One Foot”, Theorems 2.1, 2.3 and 3.1."
source: "nodes/rb-schur.md"
---

Fix a point $m$ inside the disc. Draw a chord through it and put just enough weight at each end for the average to return to $m$. Turn the chord through half a turn. Its direction, counted at twice the angle, traces a whole circle. Every point on this new circle names a two-point ensemble of the original state.

The interior of the new circle has a meaning too. Choose any interior point and another whole disc of choices opens up. Keep going. A choice on the rim ends the construction and tells us how many pure states we used. Wherever we put $m$ inside the original disc, the instructions for all the choices after it are the same.

::: {.hyp #H1}

We use the rebit conventions of the dictionary. A pure state is $w=e^{i\theta}$, a probability measure $\mu$ has moments $c_j=\int w^j\,d\mu$, and its Bloch number is $m=c_1$. Thus $c_0=1$, $c_{-j}=\overline{c_j}$, and $[\mathbb T_k(c)]_{jl}=c_{l-j}$ for $0\le j,l\le k$. Write $\mathbb D$ for the open unit disc and $\partial\mathbb D$ for its rim.

:::

## One moment at a time

::: {.statement title="1. The disc of possible next moments (Proposition C, corrected)"}

Start with centre $s_1=0$ and radius $R_1=1$. At step $n\ge2$, suppose the given list through $c_{n-1}$ has $\mathbb T_{n-1}\succ0$. Form the middle block $A=\mathbb T_{n-2}$ and two columns
$$
a=(\bar c_1,\ldots,\bar c_{n-1})^T,
\qquad b=(c_{n-1},\ldots,c_1)^T.
$$
The possible $c_n$ fill the closed disc
$$
c_n=s_n+R_n\gamma_n,\qquad |\gamma_n|\le1,
\qquad s_n=a^*A^{-1}b,\quad R_n=\frac{\det\mathbb T_{n-1}}{\det A}.
$$ {#eq-next-disc}
Its interior gives $\mathbb T_n\succ0$. The radius at the next step is
$$
R_{n+1}=R_n(1-|\gamma_n|^2),\qquad
R_n=\prod_{j=1}^{n-1}(1-|\gamma_j|^2).
$$ {#eq-radius}
At a rim choice the next radius is zero and every later moment is forced. In particular
$$
\gamma_1=m,\qquad c_2=m^2+(1-|m|^2)\gamma_2\quad (|m|<1).
$$

:::

::: proof

::: {.step #s1}

Only the two corners of the moment matrix are still free.

::: pf

By [H1]{.usehyp} and [rb-toeplitz]{.node}, Statement 2, the test for a representing law is $\mathbb T_n\succeq0$. The case $n=1$ gives $|c_1|\le1$. For $n\ge2$, the consecutive blocks of sizes $1,n-1,1$ are
$$
\mathbb T_n=\begin{pmatrix}1&a^*&c_n\\a&A&b\\\bar c_n&b^*&1\end{pmatrix}.
$$
The leading principal block hypothesis gives $A\succ0$. For fixed endpoint coordinates $u,v$, the quadratic form is minimised over the middle column at $-A^{-1}(au+bv)$. Completing that square leaves the two-by-two matrix
$$
\begin{pmatrix}
1-a^*A^{-1}a & c_n-a^*A^{-1}b\\
\bar c_n-b^*A^{-1}a & 1-b^*A^{-1}b
\end{pmatrix}.
$$
Positivity, strict or weak, is equivalent to the corresponding positivity of this smaller matrix.

:::
:::

::: {.step #s2}

Both diagonal entries of the smaller matrix equal $R_n$.

::: pf

Adjoining the left endpoint to $A$ gives $\mathbb T_{n-1}$. Adjoining the right endpoint instead gives an identical matrix up to ordering. Block elimination gives their determinants as $\det A$ times the respective diagonal entries above. Hence both entries equal the positive ratio in @eq-next-disc. The two eigenvalues of the smaller matrix are $R_n\pm|c_n-s_n|$, giving the stated disc. For $n=2$ the middle block is $(1)$, so $s_2=m^2$ and $R_2=1-|m|^2$.

:::
:::

::: {.step #s3}

The loss in radius measures exactly how far out in the current disc we chose.

::: pf

The same elimination gives $\det\mathbb T_n=\det A\,(R_n^2-|c_n-s_n|^2)$. Dividing by $\det\mathbb T_{n-1}=R_n\det A$ gives @eq-radius, including zero on the rim. The initial recursion follows from $\det\mathbb T_1=1-|m|^2$. Multiplying gives the product. If $|\gamma_n|=1$, the smaller matrix has rank one, hence $\mathbb T_n$ has rank $n$. This also holds at $n=1$. Statement 4 of [rb-toeplitz]{.node} gives a unique representing measure with precisely $n$ distinct atoms for this singular list. Its higher moments are fixed.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle3$ give all possible extensions, including the first singular one.

:::
:::
:::

**How to draw the discs.** Each $c_n$ lives in its own moment plane. Given the earlier choices, draw the disc of centre $s_n$ and radius $R_n$ in that plane. Its unit-disc coordinate $\gamma_n$ records the displacement from the centre in units of that radius. The radii decrease weakly. Literal containment in one common plane can fail. For example, choosing $\gamma_2=0$ for real $0<m<1$ gives the same positive radius for the second and third discs, with distinct centres $m^2$ and $m^3$ (Statement 3 below).

**Correction to the seed.** With its displayed columns and the dictionary's first row, §4 of the seed interchanged $a$ and $b$ in the centre. Its $b^*A^{-1}a$ at $n=2$ gives $\bar m^2$. For $m=(1+i)/2$ this gives $-i/2$ in place of $i/2$. The radius recursion and the seed's separate formula for $c_2$ agree with @eq-next-disc.

## What the choices name

::: {.statement title="2. The same parameter space over every mixed state"}

For $m\in\mathbb D$, all probability measures of mean $m$ are in bijection with the same space of tails $(\gamma_2,\gamma_3,\ldots)$. Take a product of closed unit discs and identify two lists if they agree through their first rim entry. Equivalently, a tail is either infinite with every entry in $\mathbb D$, or it stops with $\gamma_n\in\partial\mathbb D$ after choosing all preceding entries in $\mathbb D$. The latter law has exactly $n$ distinct atoms. With $|m|=1$ the only law is the point mass at $m$.

Give the product its usual topology and collapse the unused tails. The correspondence is a homeomorphism when convergence of measures means convergence of their averages against every continuous cost (Simon, immediately after Theorem 2.3).

For the same measure on the same oriented circle, Simon's coefficient with index $n-1$ is $\alpha_{n-1}=\overline{\gamma_n}$, including the last coefficient of a finite law.

:::

::: proof

::: {.step #p2-s1}

The constant term of a certain monic polynomial reads off our choice.

::: pf

Subtract from $w^n$ its orthogonal projection onto $1,w,\ldots,w^{n-1}$ for the inner product $\langle u,v\rangle=\int\bar u v\,d\mu$. The result $\Phi_n$ has leading coefficient one. With $\mathbb T_{n-1}\succ0$ its coefficients are unique, even if its squared norm is zero. Write $h_0$ for its constant and $h$ for its column of intermediate coefficients. Orthogonality to the constant and to the middle powers reads
$$
h_0+a^*h+c_n=0,\qquad ah_0+Ah+b=0.
$$
Eliminating $h$ as in Statement 1 gives $R_n h_0=-(c_n-s_n)$. Hence $\Phi_n(0)=-\gamma_n$. The first case follows directly from $\Phi_1(w)=w-m$.

:::
:::

::: {.step #p2-s2}

The sign and the index follow from Simon's definitions.

::: pf

Simon's equation (2.10) defines this same $\Phi_n$. His equations (2.15), (2.17) give $\Phi_n(w)=w\Phi_{n-1}(w)-\bar\alpha_{n-1}\Phi_{n-1}^*(w)$, where the star reverses and conjugates the coefficients, so $\Phi_{n-1}^*(0)=1$. Thus $\bar\alpha_{n-1}=-\Phi_n(0)=\gamma_n$. In particular $\alpha_0=\bar m$. His moment in (2.8) integrates $e^{-in\theta}$, the conjugate of ours. His Schur parameter with index $n-1$ equals his $\alpha_{n-1}$ by his Theorem 3.1.

:::
:::

::: {.step #p2-s3}

A last rim entry counts atoms, and every allowed infinite tail occurs.

::: pf

For $n$ distinct atoms the functions $1,w,\ldots,w^{n-1}$ are linearly independent on the support by the Vandermonde determinant. The monic $\Phi_n(w)=\prod_{j=1}^n(w-w_j)$ vanishes there (also Simon, (2.12)). Thus $\mathbb T_{n-1}$ is positive definite and $\mathbb T_n$ is singular. By Statement 1 the first rim entry is precisely $\gamma_n$ and the converse also holds. In particular
$$
\gamma_n=-\Phi_n(0)=(-1)^{n-1}\prod_{j=1}^n w_j.
$$ {#eq-last-parameter}
For infinite support we invoke Verblunsky's theorem as given by Simon, Theorem 2.3 and the injectivity immediately preceding it. Every infinite sequence of coefficients in the open disc specifies exactly one such measure. Simon's Theorem 2.1 also gives the finite stopping rule. Conjugate his coefficients entry by entry and fix the first to our $\gamma_1=m$. All the tail choices in the statement are then available, independently of $m$. To carry an ensemble from one mixed rebit to another, replace the first entry by the new mean and keep the tail. This preserves the number of distinct atoms for every finitely supported ensemble.

:::
:::

::: {.step .qed}

::: pf

The finite discs and the cited correspondence give the asserted bijection. A first rim choice at $n=1$ fixes the one-atom law.

:::
:::
:::

## The ensemble at the centre

::: {.hyp #H2}

The cost $f$ is real and continuous on the pure-state circle. Its Fourier coefficients are $\hat f_\ell=(2\pi)^{-1}\int f(\theta)e^{-i\ell\theta}\,d\theta$.

:::

::: {.statement title="3. Choosing every centre gives the Brownian exit law"}

For $|m|<1$, walk at random by planar Brownian motion starting at $m$ and stop on first reaching the circle. The exit point has precisely the ensemble $(m,0,0,\ldots)$. Its moments and its probability per unit angle are
$$
c_\ell=m^\ell\quad(\ell\ge0),\qquad
d\mu_m(\theta)=\frac{1-|m|^2}{|e^{i\theta}-m|^2}\,\frac{d\theta}{2\pi}.
$$
Its expected cost is the harmonic extension of $f$, the function on the disc with boundary values $f$ and zero Laplacian, given by
$$
u_f(m)=\hat f_0+2\operatorname{Re}\sum_{\ell\ge1}\hat f_\ell m^\ell .
$$
In particular this ensemble is uniform at $m=0$.

:::

::: proof

::: {.step #p3-s1}

The geometric series gives a positive density with the claimed moments.

::: pf

Writing $w=e^{i\theta}$, the displayed kernel equals $1+\sum_{j\ge1}(m^j\bar w^j+\bar m^j w^j)$, an absolutely and uniformly convergent series on the circle at each fixed $m\in\mathbb D$. Integrate against $1,w,w^2,\ldots$ to get the mass and the moments. For these moments the monic $w^{n-1}(w-m)$ is orthogonal to each $w^j$, $0\le j<n$, because $c_{n-j}-m c_{n-1-j}=0$. Its constant is $-m$ for $n=1$ and zero thereafter. Statement 2 identifies the parameters. This law is the Poisson measure of the disc.

:::
:::

::: {.step #p3-s2}

A Brownian exit point has the same moments.

::: pf

Write $B_t$ for planar Brownian motion, $B_0=m$, with independent standard real and imaginary Brownian increments, and $\tau$ for its first exit time from the open disc. Continuity gives $|B_\tau|=1$ when $\tau<\infty$. Each unit of time has a fixed positive probability of an increment of length greater than two, independently of the past. Such an increment forces exit if the path is still inside at the start of the interval. Thus $\tau$ is finite almost surely.

For every integer $j\ge1$, rotational symmetry makes every positive complex power of a centred Brownian increment have expectation zero. Expanding $(B_t+(B_{t+h}-B_t))^j$ shows that the conditional expectation of $B_{t+h}^j$ is $B_t^j$. The bounded-time stopping theorem for this martingale at $t\wedge\tau$ gives $\mathbb E B_{t\wedge\tau}^j=m^j$. The stopped values have modulus at most one, so bounded convergence gives $\mathbb E B_\tau^j=m^j$. Moments of opposite sign are their conjugates. Trigonometric polynomials are uniformly dense in the continuous circle functions, hence the exit law is the measure in the first step.

:::
:::

::: {.step #p3-s3}

Averaging a continuous cost gives its boundary values back at the rim.

::: pf

Integrate the series in step $\langle1\rangle1$ against the bounded continuous cost of [H2]{.usehyp}. Its expectation is the stated real part of a power series (plus a constant), harmonic in $m$. As $m$ approaches a rim point $w_0$, the kernel tends uniformly to zero outside any fixed arc about $w_0$. On that arc continuity makes $|f(w)-f(w_0)|$ arbitrarily small. Since the kernel has mass one, $u_f(m)\to f(w_0)$. The maximum principle gives uniqueness.

:::
:::

::: {.step .qed}

::: pf

The density, the exit experiment and the zero tail describe the same ensemble and hence the same cost.

:::
:::
:::

## The direction of a chord, and the triangle it draws

::: {.statement title="4. The first free parameter is an average of chord directions"}

Take two independent draws $w,v$ from an ensemble with $|m|<1$. Give their chord weight $|w-v|^2$. The average of its doubled direction is
$$
\gamma_2=\frac{\mathbb E[(w-v)^2]}{\mathbb E|w-v|^2}
=\frac{\mathbb E[(-wv)|w-v|^2]}{\mathbb E|w-v|^2}.
$$
For a two-point ensemble, $\gamma_2=d^2$ where $d$ is either unit direction along the chord. Each such unoriented line through $m$ gives precisely one ensemble on this parameter rim.

Let $T$ be a triangle with distinct vertices $w_1,w_2,w_3$ on the circle. For $m$ inside it take its unique barycentric law, with weights $p_1,p_2,p_3$. The map $m\mapsto\gamma_2$ takes the **interior** of $T$ bijectively onto the interior of the triangle with vertices $v_k=-w_iw_j$ opposite index $k$, where $\{i,j,k\}=\{1,2,3\}$. This second triangle is congruent to the first, and $\gamma_3=w_1w_2w_3$ throughout the interior. Each open edge of $T$ maps to one vertex of the second triangle. At an original vertex $\gamma_2$ is undefined, with the entire opposite dual side as its set of limits.

:::

::: proof

::: {.step #p4-s1}

Independence gives the difference moments, and the circle supplies the direction.

::: pf

The numerator is $2(c_2-m^2)$ and the denominator is $2(1-|m|^2)>0$. Their ratio is $\gamma_2$ by Statement 1. On the circle $(w-v)^2=(-wv)|w-v|^2$, including the case $w=v$. For distinct points the ratio $(w-v)^2/|w-v|^2$ is the square of a unit direction. On a two-point support all nonzero pairs give the same one. Conversely Statement 2 says $|\gamma_2|=1$ forces two atoms. The line through the mean with direction $d$, where $d^2=\gamma_2$, fixes its two intersections with the circle, and the mean fixes their weights.

:::
:::

::: {.step #p4-s2}

Inside a triangle, the new weights are reciprocals of the old ones, scaled by the squared side lengths.

::: pf

Let $L_k=|w_i-w_j|^2$ denote the squared length of the edge opposite $w_k$. Group the ordered pairs in the chord average. The barycentric weight of $v_k$ is
$$
q_k=\frac{p_i p_j L_k}{\sum_{a<b}p_a p_b|w_a-w_b|^2}
=\frac{L_k/p_k}{\sum_{b=1}^3 L_b/p_b}\qquad(p_1p_2p_3>0).
$$
Thus the inverse has $p_k=(L_k/q_k)/\sum_b(L_b/q_b)$. Also $v_k=-(w_1w_2w_3)\bar w_k$. A reflection followed by a rotation carries the three original vertices to the new ones, so the latter have unique barycentric coordinates too. Equation @eq-last-parameter fixes $\gamma_3$.

:::
:::

::: {.step #p4-s3}

The boundary loses a choice.

::: pf

On the open edge opposite $w_k$, only the pair $(i,j)$ and its reverse carry nonzero weight in step $\langle1\rangle1$, so $\gamma_2=v_k$ and the sequence stops. At $w_k$ it stops already at $\gamma_1$. As $p_k\to1$ the other two weights tend to zero. The reciprocal formula gives $q_k\to0$. Varying the ratio of the two small weights gives every ratio for the two remaining $q$'s, including its endpoint limits. Thus every point of the opposite dual side, and only those points, is a limit. In particular two distinct means on the same open edge disprove a bijection of the closed triangles as proposed in candidate 5.

:::
:::

::: {.step .qed}

::: pf

The chord formula and its barycentric inverse give the interior bijection and its full boundary behaviour. If one supporting plane below the cost touches at $w_1,w_2,w_3$, their barycentric law is optimal throughout $T$ by [rb-toeplitz]{.node}, Statement 3. If these are all its contacts, the law is the unique optimum there. The geometry above also applies to the chosen three-point law when there are extra contacts.

:::
:::
:::

## Which coordinates to optimise

The $\gamma$'s describe how many choices remain. To price an ensemble, the moments have a different advantage. For a trigonometric polynomial of degree $k$, its average is the linear function $\sum_{\ell=-k}^k\hat f_\ell c_\ell$, and one positive matrix describes the feasible lists ([rb-toeplitz]{.node}, Statement 3). In disc parameters the same average is a polynomial in the coordinates **and their conjugates**. Indeed Simon's recursion (2.17) builds the coefficients of $\Phi_n$ polynomially from the choices, and $\int\Phi_n\,d\mu=0$ gives $c_n$ recursively in them up to the stopping step. Simon (3.7) gives the triangular moment formula directly. For a finite law, its last monic polynomial vanishes on the support, so multiplying it by successive powers of $w$ supplies the remaining moments.

Even fixing the mean leaves a nonlinear objective. At $m=0$ we have $c_2=\gamma_2$ and @eq-next-disc gives $s_3=0$, $c_3=(1-|\gamma_2|^2)\gamma_3$. Hold $\gamma_3=1$ and vary $\gamma_2$ along a real diameter inside the disc. The average of $\cos3\theta$ is $1-\gamma_2^2$. At the two choices $\gamma_2=\pm t$ it equals $1-t^2$, whereas the midpoint choice gives one. Quadratic costs at fixed $m$ are an exception since $c_2$ is affine in $\gamma_2$.

## Checks and figure data

All numerical results here come from `runs/rebit/rb-schur/checks.json`. To regenerate both data files from the repository root, run `bin/light -- .venv/bin/python -I test/rebit/rb-schur/check_rb_schur.py`. The checker implements the finite matrix test, a separate polynomial recursion and direct integration on atoms. Its random seed is 472910. It tests 60 random lists through degree 7, puts trial moments inside, on and outside their discs, and compares the signs of the smallest eigenvalues. Other trials use one through seven distinct atoms, a repeated preparation of the same atom, the pure-state limit, and the cubic cost's failure of affinity. Poisson quadrature uses 4096 equally spaced angles at each test mean.

| Numerical comparison | Trials | Largest absolute error |
|---|---:|---:|
| Moment disc against monic polynomial recursion | 420 | $5.19\times10^{-16}$ |
| Conditional radius against product of earlier factors | 420 | $8.19\times10^{-16}$ |
| Disc parameter against a direct least-squares projection | 392 | $5.86\times10^{-15}$ |
| Four extrapolated moments against the generating atoms | 98 | $7.11\times10^{-16}$ |
| Reconstructed moment against the chosen point in the dual triangle | 100 | $8.91\times10^{-16}$ |
| Parameters recovered from angular quadrature against zero | 21 | $1.01\times10^{-14}$ |
| Parameter recovered at a nearly pure mean against its input | 1 | $4.20\times10^{-11}$ |

The recorded absolute tolerance is $2.00\times10^{-10}$. Recovering a parameter divides by the disc radius, which explains the larger error near a pure state. The checker rejects malformed, indefinite or numerically singular prefixes before computing a new free parameter. The exact termination rule is Statement 2. The independent Schur calculations in `scratch/ideas-neon/explore_ideas.py` and `scratch/ideas-neon/verify_all.py` were also rerun. They agree on the triangle interior, terminal atom products and the chord average for a smooth density. Independent review of this node is pending.

The picture data in `runs/rebit/rb-schur/nested-discs.json` follow three ensembles of the same state through the second, third and fourth choices. One stays at the centres, one mixes two Poisson laws, and one reaches the rim at the fourth choice. For every step the file gives the centre, radius, moment, normalised parameter and stopping flag. The underlying weights and locations specify each ensemble beyond the displayed moments as well.

## What the qubit adds

On the Bloch sphere a qubit ensemble fixes the means of three real coordinates. On a single great circle two coordinates make one complex number $w$ of unit modulus. The identity $\bar w^j w^l=w^{l-j}$ is what made the middle block of every matrix another matrix of exactly the same kind. On the sphere, for example, the squared coordinate $z^2$ already varies along the surface. The circle proof applies to ensembles on a chosen great circle. For ensembles on the whole sphere the higher moments include products of different coordinates, so the single sequence of scalar discs above does not describe them.

## Prior work and references fetched

The coefficient parametrisation is classical. Simon's (3.7) already displays the product of the preceding radius factors and Theorem 2.3 supplies the global correspondence. Fixing the first coefficient reads it as a family of ensembles for each rebit. The elementary matrix elimination gives the centre in the house convention, and the two-draw calculation reads the first free parameter directly from an ensemble. The local copy of Barry Simon, “OPUC on One Foot”, is in `refs/simon-2005-opuc-one-foot/` (`paper.pdf`, `paper.txt`, `abstract.txt`). Equations (2.8), (2.10), (2.12), (2.15), (2.17)–(2.20) and (3.7), Theorems 2.1, 2.3 and 3.1. [arXiv:math/0502485](https://arxiv.org/abs/math/0502485)

## Proposed dictionary entries

In the existing entry for $\gamma_n$, the convention can now be given explicitly as $\gamma_n=\overline{\alpha_{n-1}}$ for Simon's measure on the same circle.

## Is this the natural form?

To list the ensembles of a fixed state, each new disc answers one question about a preparation. Its rim says that the preparation is already determined. For the roof, moments keep the physical operation of mixing visible. If we toss a coin between two preparations, their moments and their prices average with that very coin.
