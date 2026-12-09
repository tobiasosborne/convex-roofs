---
id: "rb-analysis"
title: "The roof as the largest convex function below the rim cost"
status: "accepted"
status_note: "Round 1 returned ACCEPT. The author's responses follow the node."
depends: "The rebit and entropic regularisation dictionaries. The nearest-point argument of [rf-duality]{.node}, Statement 2, Step 5. [rb-toeplitz]{.node}, Statement 4. The partition formula in [bo-freebose]{.node}, “The same fixed rays at finite occupation and in the limit”."
source: "nodes/rb-analysis.md"
---

![The lower hull of the lifted rim for $f=\cos3\theta$, seen from below and then from above. The supporting plane follows one straight chord. Where the ruled surface meets the triangle the slope matches, but the bending changes abruptly.](../rebit/figures/roof-hull.svg){#fig-rb-analysis-hull}

Lay a straightedge along a chord of the roof in @fig-rb-analysis-hull. Its ends are two pure states. Moving the mean along it changes their weights and interpolates their costs exactly. Inside the triangle the straightedge can point in any direction. This gives an equation for the height of the roof, even at the edge of the triangle.

There is a second way to find the straightedge. Keep the mean fixed, spread probability over the rim, then lower the price of concentrating it. The density gathers where the supporting plane touches the rim. On a chord two narrow peaks remain. Inside the square for $\cos4\theta$ there are four. At the centre either diagonal would be an optimal preparation, yet cooling gives all four corners equal weight.

::: {.hyp #H1}

Identify $m=z+ix$ with $(z,x)$, put $u(\theta)=(\cos\theta,\sin\theta)$, and use the real Euclidean dot product. The real rim cost $f$ is continuous. A probability measure $\mu$ prepares $m$ when $c_1=\int e^{i\theta}\,d\mu=m$. Its least possible cost is $R_f(m)$.

:::

::: {.hyp #H2}

For cooling, $|m|<1$, $\nu(d\theta)=d\theta/(2\pi)$, and the search temperature $\tau$ is positive. For probability laws $\mu$ and $\sigma$, write $D(\mu\Vert\sigma)=\int p\log p\,d\sigma$ if $d\mu=p\,d\sigma$, and $+\infty$ otherwise, with $0\log 0=0$. Logarithms in $D$ and in the cooling formulas are natural, including when $f$ itself is an entropy in bits.

:::

## What the straightedge says

::: {.statement title="1. The equation, including the edge of a flat piece"}

Under [H1]{.usehyp}, $R_f$ is the largest convex function on the closed disc with rim values at most $f$. It is continuous, equals $f$ on the rim, and at every interior point is affine on a segment passing through the point in both directions. At every point where a second-order Taylor expansion exists,
$$
D^2 R_f\succeq 0,\qquad \lambda_{\rm low}(D^2R_f)=0,\qquad \det D^2R_f=0.
$$
This is the homogeneous Monge–Ampère equation on its convex branch. On an open flat piece the whole matrix vanishes.

In the dictionary’s “Touching test”, a twice differentiable function touches the graph from above or below if it agrees with the graph at the point and lies on that side in a neighbourhood. At the point of contact an upper test has positive semidefinite Hessian, and a lower test has a direction of nonpositive second derivative. These two tests hold throughout the open disc, including the sides of flat pieces. Together with equality to $f$ on the rim they characterise the roof among continuous convex functions. If $f$ is $C^1$, the slope is continuous across every interior side. Its derivative can jump there.

:::

::: proof

::: {.step #s1}

A supporting plane picks out all the ways of attaining the roof.

::: {.step #s1-1}

The possible pairs of mean and cost fill the compact convex hull $K$ of the lifted rim $(u,f)$.

::: pf

Finite averages give $K$. By affine dependence, an average in three dimensions reduces to at most four points, as in [rf-duality]{.node}, Statement 1, Step 1. Thus $K$ is the continuous image of four copies of the rim and the compact simplex of four weights. Approximating the integrals of $u$ and $f$ by finite averages puts the pair for any law in $K$. Its lowest height at each mean is therefore attained and is convex. Jensen’s inequality for a finite optimal average bounds every convex function with rim values at most $f$ by that height.
:::
:::

::: {.step #s1-2}

At each interior mean $m$, a plane $y$ supports the roof from below.

::: pf

Apply the nearest-point argument of [rf-duality]{.node}, Statement 2, Step 5, to $K$. Set $P=(m,R_f(m))$, take $P_j=(m,R_f(m)-1/j)$ just below it, and choose a nearest point $Q_j$ of $K$ to $P_j$. Then $|Q_j-P_j|\le 1/j$ and $Q_j\to P$. The inward unit normal $N_j=(Q_j-P_j)/|Q_j-P_j|$ satisfies $N_j\cdot(X-Q_j)\ge0$ for every $X\in K$, by differentiating squared distance from $P_j$ along the segment from $Q_j$ to $X$. Taking $X=P$ gives $N_j\cdot(P-P_j)\ge |Q_j-P_j|>0$, so the last component of $N_j$ is positive.

A subsequence of the unit normals converges to a unit vector $(d,s)$ with $s\ge0$. For every $(v,t)\in K$ the limiting inequality is $d\cdot(v-m)+s(t-R_f(m))\ge0$. If $s=0$, then $|d|=1$ and the inequality holds for every $v$ in the disc, the projection of $K$. The interior point $m$ can move a small distance in direction $-d$, contradicting the inequality. Hence $s>0$ and $y(v)=R_f(m)-d\cdot(v-m)/s$ is the required plane.
:::
:::

::: {.step #s1-3}

The contact hull is the region where the roof equals $y$.

::: pf

For any law of mean $v$, its excess cost over $y(v)$ is the integral of the nonnegative gap $f-y\circ u$. This vanishes exactly for laws carried by the contacts. Since a finite optimal law exists at every mean, the equality region is precisely the convex hull of those contacts. An optimal finite law at an interior mean has positive weights at two or more distinct contacts. Transferring a little weight between two of them in either direction gives the required segment through the mean. On a two-contact hull it extends to the full chord. Inside a face the plane interpolates all its corners.
:::
:::

::: {.step .qed}

The height is continuous up to the rim and takes the prescribed values there.

::: pf

For a rim point $v$, $\int|u-v|^2\,d\mu=2(1-m\cdot v)$. At $m=v$ this forces the point mass. As $m\to v$ it forces the mass outside each neighbourhood of $v$ to vanish, uniformly over feasible laws. Uniform continuity of $f$ gives continuity of the height at the rim. Finite convexity gives continuity in the interior.
:::
:::
:::

::: {.step #s2}

The segment supplies a direction for every lower test.

::: pf

A function touching from below lies below the affine height along the segment, so its second derivative there is nonpositive. An upper test lies above a supporting plane with equality at the contact, so all of its second derivatives along lines are nonnegative. At any twice differentiable point convexity and the segment give a nonnegative Hessian with a null direction.

For uniqueness let $v$ be a continuous convex competitor satisfying the tests and equal to $f$ on the rim. Step 1 gives $v\le R_f$. If $v(m)<R_f(m)$, take a plane $y$ supporting $R_f$ at $m$ and choose small $\epsilon>0$ so that $\phi(w)=y(w)+\epsilon(|w|^2-1)$ still exceeds $v(m)$ at $m$. On the rim $\phi=y\le f=v$. The negative minimum of $v-\phi$ is attained inside. Shifting $\phi$ down by the magnitude of that minimum produces a lower test with Hessian $2\epsilon I$, a contradiction.
:::
:::

::: {.step .qed}

For differentiable rim data the slope matches, even where curvature jumps.

::: pf

Any two supporting planes at $m$ agree at two distinct contacts $u_1,u_2$ of the same optimal law. Their slope difference is perpendicular to $u_2-u_1$. Since both have rim derivative $f'(\theta_1)$ at $u_1$, it is also perpendicular to the tangent there. The chord and tangent are independent, so the slopes agree. Locally the slopes are bounded by comparing with values a fixed distance away in each coordinate direction. Any limit of slopes at nearby points supports the height at $m$ and hence equals this unique slope. The two supporting inequalities at $m$ and $m+h$ now give differentiability and continuity of the gradient.

For $f=\cos3\theta$ the three minima give the flat triangle at height $-1$. Its right side is $z=1/2$. For $z\ge1/2$ the vertical chord ends both cost $4z^3-3z$. This cubic, extended by the constant $-1$ to the left of $1/2$, is a convex lower bound on the rim and hence gives the exact height on the right. At an open side point the normal second derivatives from inside the triangle and from the cap are $0$ and $12$. The two tests still apply at the join.
:::
:::
:::

## The spread on the circle at positive temperature

::: {.statement title="2. Fitting the mean, the value, and the zero-cost law"}

Under [H1]{.usehyp} and [H2]{.usehyp}, define $R_{f,\tau}(m)=\min_{c_1=m}(\int f\,d\mu+\tau D(\mu\Vert\nu))$. There is exactly one slope $b_\tau\in\mathbb R^2$ for which the density
$$
p_\tau(\theta)=\frac{\exp((b_\tau\cdot u(\theta)-f(\theta))/\tau)}{Z_\tau},
\qquad Z_\tau=\int \exp((b_\tau\cdot u-f)/\tau)\,d\nu
$$
has mean $m$. It is the unique minimiser. With $a_\tau=-\tau\log Z_\tau$,
$$
R_{f,\tau}=a_\tau+b_\tau\cdot m,\qquad
\nabla_m R_{f,\tau}=b_\tau,\qquad
D_m^2R_{f,\tau}=\tau\,\operatorname{Cov}_{p_\tau}(u)^{-1}.
$$
The intercept normalises the density. A constant added to the exponent before normalisation cancels. At $|m|=1$ the sole law is singular, and the regularised value with this fixed circle reference is infinite.

For $f=0$ write $r=|m|$ and, for $r>0$, $\phi=\arg m$. Define the modified Bessel functions needed here by $I_j(k)=\int e^{k\cos\theta}\cos(j\theta)\,d\nu$, $j=0,1$. There is one $k\ge0$ with $I_1(k)/I_0(k)=r$. The density (the von Mises law), slope and price are
$$
p_\tau(\theta)=\frac{e^{k\cos(\theta-\phi)}}{I_0(k)},\qquad
b_\tau=\tau k\,u(\phi),\qquad R_{0,\tau}=\tau(kr-\log I_0(k)).
$$
At $r=0$, $k=0$ and the law is uniform. Thus $Z_\tau=I_0(|b_\tau|/\tau)$ in the zero-intercept convention of the first display.

:::

::: proof

::: {.step #p2-s1}

Minimise a function of two real variables.

::: pf

Put $\beta=1/\tau$ and minimise $\Phi(K)=\log\int e^{K\cdot u-\beta f}\,d\nu-K\cdot m$. Differentiation gives gradient $\mathbb E u-m$ and Hessian $\operatorname{Cov}(u)$ under the normalised density. This matrix is positive definite because the density is positive on the whole circle and no nonzero linear functional is constant there. On the arc of half-angle $h=\arccos((1+r)/2)$ about the direction of $K$, $K\cdot(u-m)\ge |K|(1-r)/2$. Hence $\Phi(K)\ge |K|(1-r)/2+\log(h/\pi)-|\beta|\|f\|_\infty$. The minimum exists and is unique, with $b_\tau=\tau K$. Compactness of the circle permits all differentiations in the finite parameters. The invertible covariance and the implicit function theorem give smooth dependence on $m$ and $\beta$, including $\beta=0$ for $K$.
:::
:::

::: {.step #p2-s2}

Every feasible density pays the fitted price plus a nonnegative excess.

::: pf

For $q\,d\nu$ of mean $m$, substitute $\log p_\tau=(a_\tau+b_\tau\cdot u-f)/\tau$ to obtain $\int fq\,d\nu+\tau\int q\log q\,d\nu=a_\tau+b_\tau\cdot m+\tau D(q\nu\Vert p_\tau\nu)$. The last term is nonnegative, with equality only at $q=p_\tau$, by strict convexity of $s\log s$. The terms involving the derivative of $b_\tau$ cancel when differentiating $a_\tau+b_\tau\cdot m$ in $m$, by the fitted mean. Differentiating the mean gives $dm=\operatorname{Cov}(u)\,db_\tau/\tau$.
:::
:::

::: {.step .qed}

For zero cost the projection of the mean along the field is $I_1/I_0$.

::: pf

Rotation and reflection give this projection and zero transverse mean. Its derivative in $k$ is the variance of $\cos\theta$, strictly positive. It starts at zero and tends to one, since the exponential concentrates on every fixed arc about its unique maximum as $k\to\infty$ (compare with a smaller inner arc). Thus $r$ fixes $k$ uniquely. Adding an affine cost $c+d\cdot u$ shifts the value by $c+d\cdot m$ and the slope by $d$, and gives the same density.
:::
:::
:::

## How fast the smoothed value reaches the roof

::: {.statement title="3. An error bound at the specified mean"}

Assume [H1]{.usehyp} and [H2]{.usehyp}. Write $r=|m|$ and let $m_f^{\rm ang}(h)=\max_{|t|\le h,\theta}|f(\theta+t)-f(\theta)|$ be the angular modulus of continuity. For $0<h\le1$ with $s=\sin h/h\ge r$,
$$
0\le \mathbb E_{p_\tau} f-R_f(m)\le R_{f,\tau}(m)-R_f(m)
\le m_f^{\rm ang}(h)+(\operatorname{osc} f)\,\frac{r(1-s)}{s(1-r)}+\tau\log(\pi/h).
$$
For $C^2$ costs one may replace $m_f^{\rm ang}(h)$ by $\|f''\|_\infty h^2/6$. Both prices tend to the roof for every continuous $f$. For Lipschitz data take $h=\tau$ for small $\tau$ to obtain $O(\tau\log(1/\tau))$. For $C^2$ data, $h=\sqrt{\tau}$ gives the sharper upper bound
$$
R_{f,\tau}-R_f\le \tfrac12\tau\log(1/\tau)
+\tau\left(\log\pi+\tfrac16\|f''\|_\infty+\frac{r\,\operatorname{osc} f}{5(1-r)}\right)
$$
whenever $\tau\le1$ and $\sin(\sqrt{\tau})/\sqrt{\tau}\ge r$. For a $C^2$ cost, if a supporting gap at $m$ has only finitely many zeros and they are all quadratic with positive second derivative, the gap in regularised value is exactly $\tfrac12\tau\log(1/\tau)+O(\tau)$. These bounds concern a fixed interior mean.

:::

::: proof

::: {.step #p3-s1}

Prepare a slightly larger mean, then blur it back to $m$.

::: pf

Take an optimal law at $m$. If $r>0$, mix in the point mass at $m/r$ with fraction $r(1-s)/(s(1-r))$. This lies in $[0,1]$ and puts the new mean at $m/s$, raising cost by at most $\operatorname{osc} f$ times that fraction. At $r=0$ take the original law. Now rotate each point by an independent uniform angle in $[-h,h]$. This multiplies its mean by $s$ and hence restores $m$ exactly. The cost changes by at most $m_f^{\rm ang}(h)$, or by $\|f''\|_\infty h^2/6$ from symmetric Taylor averaging. The resulting density relative to $\nu$ is at most $\pi/h$, so its relative entropy is at most $\log(\pi/h)$.
:::
:::

::: {.step .qed}

Insert the blurred law into the minimum.

::: pf

The lower bounds follow from feasibility and $D\ge0$. Taking $h=\sqrt{\tau}$ proves convergence by continuity. For $h\le1$, $1-s\le h^2/6$ and $s\ge5/6$, giving the explicit constant. For the matching lower bound let $g=f-y$ be the supporting gap. Subtract the affine price and drop the mean constraint. With $Z_g=\int e^{-g/\tau}\,d\nu$ and $d\sigma=e^{-g/\tau}d\nu/Z_g$, the unconstrained objective is $\int g\,d\mu+\tau D(\mu\Vert\nu)=-\tau\log Z_g+\tau D(\mu\Vert\sigma)$, so its minimum at $\mu=\sigma$ gives $R_{f,\tau}-R_f\ge-\tau\log Z_g$. At quadratic zeros the integral divided by $\sqrt{\tau}$ tends to $\sum_j(2\pi g''(\theta_j))^{-1/2}$ by the angular rescaling in Statement 4, Step 2. This lower bound and the explicit upper bound give the claimed sharp leading term.
:::
:::
:::

## Which atoms survive cooling?

For a mean in a triangle, its three corner weights are fixed by the mean. A square leaves a choice. Think of one small arc around each corner. A broad well admits more probability than a narrow one at the same cost. The mean fixes how much of that preference the ensemble can use.

::: {.hyp #H3}

For the finite-well selection formula, take a supporting plane $y$ at $m$. Its gap $g=f-y$ has only finitely many zeros, at distinct angles $\theta_j$, with $u_j=u(\theta_j)$. Near each zero assume
$$
g(\theta_j+t)=c_j |t|^{d_j}(1+o(1)),\qquad c_j>0,\quad d_j>0.
$$
Write $\alpha_j=1/d_j$ and $A_j=(2\pi)^{-1}\int_{\mathbb R}\exp(-c_j |v|^{d_j})\,dv$. A nonaffine trigonometric polynomial always satisfies this hypothesis for an interior supporting plane, with positive even $d_j$, by Taylor expansion and [rb-toeplitz]{.node}, Statement 4.

:::

::: {.statement title="4. Selection by the angular widths of the wells"}

Under [H1]{.usehyp} and [H2]{.usehyp}, every weak limit of the fitted laws is optimal. Here weak convergence means convergence of the averages of every continuous function of the angle. If the optimal law is unique, the whole path converges to it.

Under [H3]{.usehyp}, if the contact hull is a chord or $m$ lies on the open side of a contact polygon, the conclusion here is convergence to the unique endpoint weights. The following value expansion requires $m$ to lie in the two-dimensional interior of the contact polygon. In that interior, among vectors $w_j\ge0$ with $\sum w_j=1$, $\sum w_ju_j=m$, make two successive choices.

1. Minimise $\sum_j\alpha_j w_j$. Call its minimum $\alpha_*$.
2. Among those minimisers, minimise $H_A(w)=\sum_j w_j\log(w_j/A_j)$, with $0\log 0=0$.

The second choice has a unique answer $w^*$. The fitted law converges to $\sum_j w_j^*\delta_{\theta_j}$ and
$$
R_{f,\tau}(m)=R_f(m)+\alpha_*\tau\log(1/\tau)+\tau H_A(w^*)+o(\tau).
$$
For quadratic wells $\alpha_j=1/2$ and $A_j=(2\pi g''(\theta_j))^{-1/2}$. Hence the first choice is automatic. The second weights each corner relative to its own angular width. Together with the unique-law cases and Statement 2 for affine costs, this determines the law selected for every trigonometric polynomial and interior mean.

:::

::: proof

::: {.step #p4-s1}

Small excess confines the law to the contacts.

::: pf

Probability measures on a compact circle are sequentially compact for weak convergence (one can extract convergent distribution functions on a dense set of angles). Both the mean and the cost pass to the limit by continuity. Statement 3 makes the limiting cost the roof. More quantitatively, off any open neighbourhood of the contact set with nonempty complement, $g$ has a positive minimum $\eta$. The mass there is at most $(\mathbb E f-R_f)/\eta$. On an open side of a polygon only its two endpoints can receive mass, since the linear functional exposing the side must have its maximum in average. Two contacts fix their weights. If there is exactly one limiting candidate, compactness yields convergence of the whole path.
:::
:::

::: {.step #p4-s2}

An arc about a zero supplies a known amount of probability at temperature $\tau$.

::: pf

Divide the circle into arcs $J_j$ by assigning each point to the nearest contact in angular distance, breaking endpoint ties arbitrarily. Write $L=\log(1/\tau)$ and
$$
M_j=\int_{J_j} e^{-g/\tau}\,d\nu,\qquad
d\sigma_j=M_j^{-1} {\bf1}_{J_j} e^{-g/\tau}\,d\nu.
$$
Substituting $\theta=\theta_j+\tau^{\alpha_j}v$ gives $M_j=\tau^{\alpha_j}(A_j+o(1))$. Indeed near the zero the rescaled integrand is bounded by $\exp(-c_j |v|^{d_j}/2)$, and outside a fixed small interval the gap is bounded below. The same integrable bound with a factor $|v|$ gives $\int |u-u_j|\,d\sigma_j=O(\tau^{\alpha_j})$.

For any feasible density with arc probabilities $w_j$ and conditional laws $\mu_j$, its regularised price minus $R_f(m)$, divided by $\tau$, is exactly
$$
\sum_j w_j\log(w_j/M_j)+\sum_{j:w_j>0}w_jD(\mu_j\Vert\sigma_j).
$$
This follows by taking the logarithm of the density on each arc. The first sum is $L\sum\alpha_jw_j+H_A(w)+o(1)$, uniformly in the probabilities because there are finitely many arcs.
:::
:::

::: {.step #p4-s3}

The small change of mean within each arc does not change either choice of weights.

::: pf

Choose $\epsilon>0$ with the disc of radius $2\epsilon$ about $m$ inside the contact polygon. If its vertices are each moved by at most $\epsilon$, their convex hull still contains the disc of radius $\epsilon$ about $m$ (take supporting lines in all directions). A mixture of the moved vertices with mean $m'$ can be corrected to $m$ by mixing in the point $m+\epsilon(m-m')/|m-m'|$ in that hull, with fraction $|m'-m|/(\epsilon+|m'-m|)$. If $m'=m$ there is nothing to correct.

For an upper bound start with $w^*$ and replace each $u_j$ by the mean of $\sigma_j$. Put $\alpha_0=\min_j\alpha_j$. Step 2 and the correction produce weights differing from $w^*$ in total by $O(\tau^{\alpha_0})$ and a mixture of the $\sigma_j$ of exactly the required mean. All conditional entropy terms vanish. Since $L\tau^{\alpha_0}\to0$ and $H_A$ is continuous on the simplex, the scaled optimum is at most $L\alpha_*+H_A(w^*)+o(1)$.

For the converse apply Step 2 to the fitted law. The upper bound and $D\ge0$ give $\mathbb E g=O(\tau L)$. Put $d=\max d_j$. On each arc $g\ge c\,\operatorname{dist}(\theta,\theta_j)^d$ for some common $c>0$, by [H3]{.usehyp} and compactness. For $d\ge1$, the mean distance to the assigned contact is at most $(\mathbb E g/c)^{1/d}$. For $d<1$ use $\operatorname{dist}\le\pi^{1-d}\operatorname{dist}^d$. Thus replacing each observation by its assigned $u_j$ changes the mean by $o(1/L)$. Apply the same correction with the original vertices to the observed arc weights. The corrected weights $\widetilde w$ are feasible and differ by $o(1/L)$ in total, so the scaled price is at least $L\sum_j\alpha_j\widetilde w_j+H_A(\widetilde w)+o(1)$ by nonnegativity of conditional entropy.

The two bounds force every limiting weight vector to attain $\alpha_*$, since $H_A$ is bounded on the simplex. Since each corrected vector has $\sum_j\alpha_j\widetilde w_j\ge\alpha_*$, every such limit also has $H_A\le H_A(w^*)$. Strict convexity of $H_A$ gives the unique limit $w^*$. The bounds now give the displayed expansion, and concentration within the arcs gives weak convergence.
:::
:::

::: {.step .qed}

For the four equal wells one can write the answer without an optimisation.

::: pf

The corners for $\cos4\theta$ are $(s,t)/\sqrt2$ with $s,t=\pm1$ and $g''=16$ at each. In the open square the two sign averages are fixed. The weights of largest entropy are the product of those two sign laws, because the relative entropy to their product is nonnegative. Thus
$$
w^*_{s,t}=\tfrac14(1+s\sqrt2\,z)(1+t\sqrt2\,x).
$$
At $m=0$ the plane is $y=-1$ and $b_\tau=0$ by quarter-turn invariance and uniqueness. Each quadrant has mass $1/4$ at every temperature. The optimal zero-temperature laws allow any mixture of the two fair diagonal pairs. Cooling selects their equal mixture. Statement 4 gives $\alpha_*=1/2$ and $H_A(w^*)=\tfrac12\log(2\pi)$ there. Directly, $R_{f,\tau}(0)=-\tau\log I_0(1/\tau)$, by the change of angle $4\theta$ and reflection of the cosine.
:::
:::
:::

::: remark

**Why continuity alone leaves the selection undecided.** Even a nonaffine continuous cost can have a diffuse limit. Take $f=(\max\{|\cos\theta|-1/2,0\})^2$ and $m=0$. Half-turn symmetry fixes $b_\tau=0$. Dominated convergence gives the uniform law on the two zero-cost arcs.

Even four *isolated* minima can fail to select one limit for a continuous cost. Put minima at the two ends of each coordinate diameter and put $t_0=e^{-6}$. Define a symmetric well about each horizontal end by prescribing the half-width of its sublevel arc at height $0<t<t_0$ to be $\sqrt t\,[2+\sin(\log\log(1/t))]$. About the vertical ends use half-width $\sqrt t$. These widths increase strictly from zero (differentiate and use $\log(1/t)\ge6$), and their arcs are disjoint. Invert them on the arcs and set the cost equal to $t_0$ elsewhere. This gives a continuous cost of mean-zero fitted slope $b_\tau=0$ by half-turn symmetry.

To see the oscillation, write $e^{-f/\tau}=\int_{f/\tau}^\infty e^{-s}\,ds$. For $s<t_0/\tau$ the arc lengths at height $\tau s$ are precisely the prescribed widths times two. The remaining integral is exponentially small. Along temperatures with $\log\log(1/\tau)=2\pi k\pm\pi/2$, the sine at $\tau s$ tends to $\pm1$ for each fixed $s>0$. After division by $\sqrt{\tau}$ the integrand is bounded on the sublevel range by a constant times $\sqrt{s}\,e^{-s}$. The horizontal-to-vertical mass ratio therefore tends to $3$ on one sequence and $1$ on the other. The cluster laws are optimal in both cases. The finite-order hypothesis rules out this oscillation for polynomial costs.

:::

## Reweighting at fixed mean

::: {.statement title="5. What decreases when the circle cools"}

Use [H1]{.usehyp} and [H2]{.usehyp}. Parameterise by inverse temperature $\beta$, starting at $\beta=0$ with the zero-cost law in Statement 2. Denote the fitted density in this parameter by $p_\beta$, and put $K(\beta)=\beta b_{1/\beta}$ for $\beta>0$. Let $\Pi_\beta f$ be the best fit of $f$ by $c+d\cdot u$ in mean square under $p_\beta\,d\nu$. Then
$$
\partial_\beta p_\beta=-p_\beta(f-\Pi_\beta f),\qquad
\frac{d}{d\beta}\mathbb E_\beta f=-\mathbb E_\beta(f-\Pi_\beta f)^2.
$$
Thus the mean cost strictly decreases for a nonaffine cost. Its excess above the roof is the integral of the residual mean square from $\beta$ to infinity. The regularised price also decreases on cooling and $D(p_\beta\nu\Vert\nu)$ increases. A density at a single angle can first rise and then fall.

:::

::: proof

::: {.step #p5-s1}

Subtract precisely the change of weights that would move the mean.

::: pf

Write $C=\operatorname{Cov}_\beta(u)$ and $v=\mathbb E_\beta[(u-m)(f-\mathbb E_\beta f)]$. Differentiate the normalised density proportional to $e^{K(\beta)\cdot u-\beta f}$. Differentiation of its fixed mean gives $C K'=v$. Thus the logarithmic derivative is $-(f-\mathbb E_\beta f-K'\cdot(u-m))$. The residual is orthogonal in mean square to $1$ and both coordinates of $u$, exactly the equations for the best affine fit. In particular the derivative preserves mass and mean. For a finite step $h>0$, multiply the old density by $\exp((K(\beta+h)-K(\beta))\cdot u-hf)$ and renormalise. The adjusting field is determined by the same two mean equations.
:::
:::

::: {.step .qed}

Only the residual contributes to the price change.

::: pf

Multiplying the path equation by $f$ and integrating uses orthogonality to turn the derivative into minus the squared residual. It vanishes only for an affine $f$, since the density is everywhere positive and $f$ is continuous. Integrate and apply Statement 3. Differentiating $D$ gives $\int(1+\log p_\beta)\partial_\beta p_\beta\,d\nu=\beta\,\mathbb E_\beta(f-\Pi_\beta f)^2$. In the derivative of $R_{f,\tau}=b_\tau\cdot m-\tau\log Z_\tau$ at fixed $m$, the terms involving $db_\tau/d\tau$ cancel because $\mathbb E_{p_\tau}u=m$, leaving $dR_{f,\tau}/d\tau=-\log Z_\tau+\mathbb E_{p_\tau}(b_\tau\cdot u-f)/\tau=D(p_\tau\nu\Vert\nu)$. For $\cos4\theta$ at the centre, take an angle of cost $-1/2$. Symmetry makes the affine fit constant, so the logarithmic derivative there is $\mathbb E_\beta f+1/2$. It starts positive and tends to $-1/2$.
:::
:::
:::

## The bending across a chord

Along a chord the height is linear. Across it the supporting plane turns. At each end its turning has to follow the bottom of a well on the rim. A shallow well lets its endpoint move farther. The same well also makes a broader peak in the warm ensemble.

::: {.hyp #H4}

For the curvature formula assume $f\in C^3$ on the circle. An interior supporting plane $y_0(v)=a_0+b_0\cdot v$ has exactly two contacts $u_j=u(\theta_j)$, with $\gamma_j=(f-y_0\circ u)''(\theta_j)>0$, $j=1,2$. Fix $m=p_1u_1+p_2u_2$ with both weights positive and sum one. Choose a unit normal $n$ and a unit tangent $e$ to the straight chord. Write $\delta=(\theta_2-\theta_1)/2$ using any lifts of the two angles.

:::

::: {.statement title="6. Curvature from the two endpoint wells"}

Under [H1]{.usehyp} and [H4]{.usehyp} there is a neighbourhood of $m$ ruled by two-contact chords, and $R_f$ is twice continuously differentiable there. At $m$,
$$
D^2 R_f=\kappa\,nn^T,\qquad
\frac1\kappa=\sin^2\delta\left(\frac{p_1}{\gamma_1}+\frac{p_2}{\gamma_2}\right).
$$
The reciprocal curvature is affine as the mean moves along a fixed chord. Let $b(s)$ follow the curve of slopes through $b(0)=b_0$ along which the two local minima of $f-b(s)\cdot u$ near the contacts have equal height. With $b'(0)=n$, their angles have opposite velocities at $s=0$ and $\theta'_1(0)/(-\theta'_2(0))=\gamma_2/\gamma_1$. With the circle reference in [H2]{.usehyp}, the corresponding fluctuation formula is
$$
\lim_{\tau\downarrow0}\frac{\tau}{\operatorname{Var}_{p_\tau}(n\cdot u)}=\kappa.
$$
A chord connecting two of three or more contacts can also prepare an optimal ensemble. The hypothesis on the *whole* contact set matters for both conclusions.

:::

::: proof

::: {.step #p6-s1}

Move the slope while keeping the two well bottoms level.

::: pf

For $b$ close to $b_0$ the two local minima $\theta_j(b)$ of $f-b\cdot u$ near the contacts vary smoothly to order two. This follows by the implicit function theorem applied to $f'-b\cdot u'=0$ with angular derivative $\gamma_j>0$. Shrink the two neighbourhoods so that the second derivatives stay positive there. Compactness gives a gap above the global minimum outside them, persisting for nearby slopes. Each local height $h_j(b)=f(\theta_j(b))-b\cdot u(\theta_j(b))$ has gradient $-u(\theta_j(b))$. Hence $h_1=h_2$ defines a smooth curve of slopes through $b_0$, normal to $u_2-u_1$ in its direction of travel. Choose its parameter $s$ so that $b'(0)=n$. Along this curve the two minima are exactly the global minima and $h_1+b\cdot v$ supports the roof on their chord.

Differentiate the angular stationarity equation. At $s=0$ it gives $\theta'_j=(n\cdot u'_j)/\gamma_j$, with $u'_j=u'(\theta_j)$. The two projections $n\cdot u'_j$ are opposite and have magnitude $|\sin\delta|$, including for a diameter. This proves the ratio.
:::
:::

::: {.step #p6-s2}

The normal speed of a point with fixed weights gives the reciprocal curvature.

::: pf

Parameterise means by $v(s,p)=p\,u(\theta_1(b(s)))+(1-p)u(\theta_2(b(s)))$. The $p$ derivative is along the chord. The normal component of the $s$ derivative at $(0,p_1)$ equals
$$
A=\sum_j p_j\,(n\cdot u'_j)^2/\gamma_j>0.
$$
The two derivatives are independent. The inverse function theorem therefore gives coordinates on a neighbourhood of $m$ covered by these chords. There the height is $h_1(b(s))+b(s)\cdot v$. Differentiation gives gradient $b(s)$ because $b'$ is perpendicular to each instantaneous chord and $\nabla h_1=-u_1(b(s))$. The directional derivative of $s$ in direction $n$ is $1/A$, and the derivative along the chord is zero. The claimed Hessian follows.
:::
:::

::: {.step #p6-s3}

The fitted slope differs from the cold supporting slope by $O(\tau)$.

::: pf

First, $b_\tau\to b_0$. Statement 2 gives the supporting slopes of the convex functions $R_{f,\tau}$. For either coordinate their projections at $m$ are squeezed between the two difference quotients to $m\pm h e_i$. Apply Statement 3 at those three points and then let $h\downarrow0$ using Step 2. Put $t=b_\tau-b_0$ and $g_t=f-y_0\circ u-t\cdot u$. Denote the local minimisers by $\theta_j(t)$, abbreviating $\theta_j(b_0+t)$ in this step. Taylor expansion gives
$$
\theta_j(t)-\theta_j=(t\cdot u'_j)/\gamma_j+O(|t|^2),\qquad
g_t(\theta_j(t))=-t\cdot u_j+O(|t|^2).
$$

In a small fixed interval about well $j$, the integral of $e^{-g_t/\tau}$ relative to $\nu$ is
$$
e^{-g_t(\theta_j(t))/\tau}\sqrt{\tau}\big((2\pi\gamma_j)^{-1/2}+o(1)\big).
$$
Indeed, scale $v=(\theta-\theta_j(t))/\sqrt\tau$. The excess exponent converges to $\gamma_jv^2/2$ and is bounded below by $\gamma_jv^2/4$ after shrinking the interval. This also gives conditional second moment $\mathbb E[(\theta-\theta_j(t))^2\mid j]=\tau(1/\gamma_j+o(1))$, and bounded rescaled moments through order four. The conditional *signed* first moment about $\theta_j(t)$ is $O(\tau)$: integrating $g_t'e^{-g_t/\tau}$ gives only endpoint terms, exponentially small relative to the well mass. Expand $g_t'$ about its zero with a uniformly bounded quadratic remainder and use the second moment. The same fixed gap estimate makes the probability outside both intervals exponentially small.

By Statement 4, Step 1, the well probabilities $P_j$ tend to $p_j>0$, since the endpoint law is unique. The ratio of well integrals is therefore bounded above and below away from zero. The integral formula gives $g_t(\theta_1(t))-g_t(\theta_2(t))=O(\tau)$. The height expansion yields
$$
|t\cdot e|=O(\tau+|t|^2).
$$
Both unperturbed endpoints have $n\cdot u_j=n\cdot m$. From the signed first and second moment estimates the conditional mean of $u$ in well $j$ is $u(\theta_j(t))+O(\tau)$. Project the fixed mean on $n$, substitute the angular expansion, and subtract $n\cdot m$. The result is
$$
0=\sum_j P_j (n\cdot u'_j)(t\cdot u'_j)/\gamma_j+O(\tau+|t|^2).
$$
The coefficient of $t\cdot n$ tends to $A>0$, and the tangential component already has the required bound. Thus $|t|\le C(\tau+|t|^2)$ for small $\tau$. Since $t\to0$, this gives $|t|=O(\tau)$. In particular both well centres move by less than their order-$\sqrt{\tau}$ widths.
:::
:::

::: {.step .qed}

Measure the width normal to the chord.

::: pf

Within well $j$ expand $n\cdot u-n\cdot m$ about its shifted centre. The constant term is $O(\tau)$, the linear coefficient tends to $n\cdot u'_j$, and the remainder is bounded by a constant times $(\theta-\theta_j(t))^2$. The moment bounds of Step 3 show that the conditional second moment of this projection, divided by $\tau$, tends to $(n\cdot u'_j)^2/\gamma_j$. The exterior probability is exponentially small. Sum with $P_j\to p_j$ and use the exact mean to get $\operatorname{Var}(n\cdot u)/\tau\to A$. This limit uses the scalar normal variance. At positive temperature the Hessian in Statement 2 uses the inverse of the full covariance matrix.
:::
:::
:::

::: remark

**Where the two-well formula fails.** At the centre of the square for $\cos4\theta$, take an optimal diagonal pair. The two endpoint curvatures are both $16$, so inserting this pair alone would give $\kappa=16$. The roof is constant in a neighbourhood. Fourfold symmetry gives $\operatorname{Var}(n\cdot u)=1/2$ at *every* temperature and in every direction there. At the side of the cubic triangle even the unique two-atom law has a plane with a third contact, and Statement 1 gives different one-sided curvatures. Both examples explain the additional hypothesis needed for candidate 4 of the wave's exploratory notes.

:::

## What was built and checked

::: check

**Numerical checks.** The independent script `test/rebit/rb-analysis/check_rb_analysis.py` imports no project solver. Run `bin/light -- .venv/bin/python -I test/rebit/rb-analysis/check_rb_analysis.py`. It writes `runs/rebit/rb-analysis/cooling.json` and `runs/rebit/rb-analysis/checks.json`. Both carry the command and source revision. The cooling table contains all five specified costs at $m=0.35+0.2i$, on the same 720 angles and 12 logarithmically spaced temperatures from $1$ to $10^{-3}$. Its `a` is the normalising intercept, `b` is the ordered real and imaginary slope pair, and `value` is the regularised price. The expected cost and the relative entropy are separate fields. Density is relative to $d\theta/(2\pi)$.

The Newton fit uses 14400 angles. Reintegrating the fitted field on 28800 shifted angles gives maximum errors $1.07\times10^{-10}$ in total mass and $4.00\times10^{-11}$ in the mean, and a maximum change $5.97\times10^{-12}$ in the partition-based price. The 720 plotted samples alone have a maximum mass discrepancy $7.83\times10^{-7}$. They are samples of the fitted density. The quadrature mass of a plotted sample is its density divided by 720. The numerical assertions and their tolerances are in the script.

The checks compare the zero-cost fit with an independent Bessel evaluation, inspect all four square weights at central and off-centre means, and distinguish wells of unequal widths and unequal orders. Finite differences check the fitted mean-cost derivative against minus the residual mean square (error $1.36\times10^{-10}$) and the movement of the two contact angles against their curvature ratio (error $7.35\times10^{-11}$). For a nonsymmetric pair of wells the chord formula gives $1.69634702$, and the measured $\tau/\operatorname{Var}(n\cdot u)$ at $\tau=10^{-5}$ is $1.69635259$. Direct grid linear programmes check the two sides of the cubic triangle. Restricting atoms to a grid gives an upper bound on the continuum roof. For each of the five costs on the grids used here, this grid error was smaller than the excess mean cost at the coldest sampled temperature. These are floating-point checks.

:::

## Closest prior results and scope

Oberman and Silvestre, *The Dirichlet problem for the convex envelope*, Definition 2.1, Theorem 2.2, §2.3 Lemma 1 and Theorem 3.2, give the upper and lower tests, their relation to convexity and the determinant, and the description by contact hulls. Statement 1 is their classical boundary-value problem on the rebit disc. The elementary edge calculation shows what a classical Hessian would miss. The local copy is `refs/oberman-2011-dirichlet-envelope-1007.0773/paper.txt`. [Paper](https://arxiv.org/abs/1007.0773)

Wainwright and Jordan, *Graphical Models, Exponential Families, and Variational Inference*, Proposition 2, equations (3.41a,b), and Theorem 1 in the local author edition, give the derivatives of the log partition and the existence of a fitted field at every interior mean. The source read here is `refs/wainwright-2008-exponential-families/paper.txt`. Statements 2 and 5 specialise those identities to the two rim coordinates and the cost. The selection rule and the transverse fluctuation calculation are derived here. Their priority is open.

For polynomial costs, [rb-shape]{.node}, Statements 1 and 4, describe the contact hulls and the triangle and square examples. The exact quadratic, cubic cosine, quartic cosine and entropy roofs are in [rb-closed]{.node}, Statements 1–3. For the entropy example, [rb-formation]{.node}, Statement 1, identifies the roof with entanglement of formation, and [rb-bosons]{.node}, Statement 9, bounds the error of its finite boson levels.

**What the qubit adds.** For a qubit the pure states form a sphere. In a field of magnitude $k$ the uniform spherical height has density $1/2$ on $[-1,1]$, so the zero-cost partition is $\sinh(k)/k$, with limiting value one at zero. This also follows by substituting eigenvalues $k,-k$ in @bo-freebose:eq-bfb-partition. On the rebit circle that height is $\cos\theta$ with density $1/(\pi\sqrt{1-h^2})$ at $-1<h<1$, giving $I_0(k)$ instead. The elementary difference is the amount of uniform measure at each height. A latitude on the sphere can carry a whole circle of optimal rays where a rebit chord has just its two ends.

**Is this the natural form?** The supporting plane determines a nonnegative function on the rim. Its zeros give the cold ensembles. The orders and widths at those same zeros determine which optimal weights cooling selects, and the two widths of an exposed chord determine how its height bends. For continuous costs the tests and the concentration bound still apply, even when individual well widths have no limiting scale.

## Review r1: responses

1. Split Statement 1, Step 1 into the hull, the supporting plane, the contacts and the rim limit. Adapted the nearest-point argument of [rf-duality]{.node}, Statement 2, Step 5, to the lifted circle and recorded that argument in the dependencies.
2. Defined touching at the contact point, imposed equality to $f$ on the rim in the characterisation, and identified the plane in the uniqueness proof as a support of $R_f$ at $m$.
3. Used $\lambda_{\rm low}$ for the least Hessian eigenvalue, $m_f^{\rm ang}$ for the angular modulus, and $\operatorname{osc} f$ for the oscillation.
4. Identified the unconstrained Gibbs minimiser in Statement 3 and differentiated the fitted price at fixed mean in Statement 5.
5. Specified the curve of equal well heights and its parameter at the point where the endpoint velocities are compared.
6. Replaced the stale shape status with numbered citations to the accepted rebit nodes and cited the spherical partition display in [bo-freebose]{.node}.
7. Defined relative entropy for a general pair of laws, restricted Statement 4’s value expansion to the two-dimensional polygon interior, and labelled the grid comparison in the check as a numerical observation.
