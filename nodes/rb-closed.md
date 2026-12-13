---
id: "rb-closed"
title: "Closed formulas on the rebit disc"
status: "accepted"
status_note: "Round 1 accepted by Muse. Review responses below."
depends: "[rb-toeplitz]{.node}, Statements 3–4. [rf-ratio]{.node}, Statement 2. [rf-flat]{.node}, Statements 1–2. Dictionary entries on the rebit, variance, Fisher information and the entropy function."
source: "nodes/rb-closed.md"
---

For the cost $\cos^2\theta$, draw a vertical line through the state. Its two ends have the same $z$ coordinate as the state, so both cost exactly $z^2$. Mixing points with different $z$ would raise the average square. The same picture, turned on its side, gives the entropy of a $Z$ measurement. For $\cos 3\theta$ and $\cos 4\theta$, first join the lowest points of the rim. Over their polygon the roof is flat. Beyond a side, draw a line parallel to it and read the cost at either end.

Write $m=z+ix$. For the regular $k$-gon, $t_k$ is the largest projection of $m$ onto an outward side normal, with a lower cutoff at the distance of a side from the centre. The table gives the roof on the entire closed disc.

| Cost on the circle | Roof at $m$ | Picture |
|:--------------------|:------------------------|:--------------------------|
| Any quadratic $f$ | $u_f(m)-2\lvert\widehat f_2\rvert(1-\lvert m\rvert^2)$ | Parallel chords, as in @fig-closed-tilings, upper left |
| Variance of $A=a_0 I+a_z Z+a_x X$ | $(a_z x-a_x z)^2=F_Q(\rho,A)/4$ | @fig-closed-tilings, upper left, for $A=X$ |
| $\cos 3\theta$ | $4t_3^3-3t_3$ | @fig-closed-tilings, triangle |
| $\cos 4\theta$ | $8t_4^4-8t_4^2+1$ | @fig-closed-tilings, square |
| Entropy of a $Z$ measurement | $F(\lvert x\rvert)$ | @fig-closed-entropy, horizontal chords |

![A chord joins the two pure states to mix. Inside an outlined polygon, mix its corners. In the top row the quadratic, triangle and square give the first three patterns. In the bottom row the entropy chords run across the disc. The remaining quartic has two triangular faces.](rebit/figures/tilings.svg){#fig-closed-tilings}

::: {.hyp #H1}

Use the rebit $\rho=(I+zZ+xX)/2$, with $|m|\le1$. An ensemble is a probability law for a circle point $w=e^{i\theta}$ with mean $\mathbb E w=m$. The roof $R_f(m)$ is the least value of $\mathbb E f(\theta)$ over these laws. We draw $z$ to the right and $x$ up.

:::

On any chord, a prescribed mean fixes the weights. If $w_-$ and $w_+$ are its ends and $m=(1-p)w_-+pw_+$, the weight at $w_+$ is $p=|m-w_-|/|w_+-w_-|$. At a rim point only the point mass there has the required mean, since $\mathbb E|w-m|^2=1-|m|^2$.

## All quadratics from one direction

::: {.hyp #H2}

The real cost has degree at most two on the circle. Write $f(\theta)=\widehat f_0+2\operatorname{Re}(\widehat f_1w+\widehat f_2w^2)$. Its harmonic extension $u_f(m)$ is the same expression with $m$ in place of $w$.

:::

::: {.statement title="1. The quadratic roof and its parallel chords"}

Under [H1]{.usehyp} and [H2]{.usehyp},
$$
R_f(m)=u_f(m)-2|\widehat f_2|(1-|m|^2).
$$ {#eq-closed-quadratic}
If $\widehat f_2\ne0$, choose a unit direction $d$ with $\widehat f_2d^2=-|\widehat f_2|$. At every state with $|m|<1$, the unique optimal law uses the two points where $m+\mathbb R d$ meets the circle. A linear term in $f$ can tilt the roof along these chords. If $\widehat f_2=0$, every ensemble of the given mean is optimal.

:::

::: proof

::: {.step #s1}

Only the second moment can change the price at fixed mean.

::: pf

The first moment is fixed by [H1]{.usehyp}. Subtracting $u_f(m)$ from the expected cost leaves $2\operatorname{Re}(\widehat f_2\,\mathbb E[(w-m)^2])$. The modulus of $\mathbb E[(w-m)^2]$ is at most $\mathbb E|w-m|^2=1-|m|^2$. This gives the lower bound in @eq-closed-quadratic. It is the degree-two objective of [rb-toeplitz]{.node}, Statement 3, evaluated directly.

:::
:::

::: {.step .qed}

::: pf

For $\widehat f_2\ne0$, the pointwise inequality $\operatorname{Re}(\widehat f_2(w-m)^2)\ge-|\widehat f_2|\,|w-m|^2$ is an equality precisely when $w-m$ is a real multiple of $d$, including zero. The two ends of the stated chord therefore attain the bound. Any optimal law must give that line full mass, since the nonnegative difference has mean zero. The chord weights are unique. For $\widehat f_2=0$ the difference vanishes for every law. In particular, $\cos^2\theta$ has $\widehat f_0=1/2$, $\widehat f_2=1/4$, $\widehat f_1=0$. Its roof is $z^2$ and $d=i$.

:::
:::
:::

## A triangle and a square

::: {.hyp #H3}

Take $f(\theta)=\cos k\theta$, with $k=3$ or $4$. Put $\zeta_j=e^{2\pi i j/k}$, $0\le j<k$, and $b_k=\cos(\pi/k)$. The outward normals of the polygon of minima are $\zeta_j$. Projection on the $j$th normal gives $s_j=\operatorname{Re}(\bar\zeta_j m)$.

:::

::: {.statement title="2. The rim profile with a flat centre"}

Under [H1]{.usehyp} and [H3]{.usehyp}, use $t_k=\max(b_k,s_0,\dots,s_{k-1})$. Explicitly,
$$
t_3=\max\left(\tfrac12,z,\tfrac{\sqrt3\,|x|-z}{2}\right),
\qquad t_4=\max\left(\tfrac1{\sqrt2},|z|,|x|\right).
$$
The roof is $R_{\cos k\theta}(m)=\cos(k\arccos t_k)$, the corresponding polynomial in the table. Where $t_k=b_k$ the value is $-1$. The optimal laws there are precisely the mixtures of the vertices $e^{(2j+1)\pi i/k}$ with mean $m$. Where $s_j>b_k$ the unique optimal law uses the ends
$$
w_\pm=\zeta_j\left(s_j\pm i\sqrt{1-s_j^2}\right).
$$
The same ends at $s_j=b_k$ are the vertices of that side. At the rim discard zero weights and use the single point if the ends coincide.

:::

::: proof

::: {.step #p2-s1}

Each side gives a one-dimensional convex lower bound for all ensembles.

::: pf

Fix $j$ and let $S=\operatorname{Re}(\bar\zeta_j w)$. The multiple-angle identity gives $f(\theta)=T_k(S)$, where $T_3(s)=4s^3-3s$ and $T_4(s)=8s^4-8s^2+1$. On $[-1,1]$ put $H(s)=T_k(\max(b_k,s))$. To the left of $b_k$ this is $-1$, a lower bound for the cost. At $b_k$, $T_k'(b_k)=0$. To its right, $T_k''(s)$ is $24s$ or $96s^2-16$, respectively, and is positive. Thus $H$ is convex and nondecreasing. Jensen gives $\mathbb E f\ge\mathbb E H(S)\ge H(s_j)$. Taking the largest such bound gives $T_k(t_k)$.

:::
:::

::: {.step #p2-s2}

Every point inside the polygon attains the bound at its vertices.

::: pf

The line $s_j=b_k$ passes through the two minima at angles $2\pi j/k\pm\pi/k$, so consecutive side lines meet at their shared minimum. Each minimum is at angular distance at least $\pi/k$ from every normal and therefore obeys every inequality $s_j\le b_k$. These are the inward half-planes of the regular polygon, one for each edge, so their intersection is the polygon.

A mixture of the vertices costs $-1$, and equality requires $f=-1$ almost surely. This is the contact criterion of [rb-toeplitz]{.node}, Statement 4, for the horizontal plane. The triangle has unique barycentric weights. At each interior point of the square one can choose positive weights on all four corners (mix a little of the centre's uniform law into a point slightly farther out). Adding a small amount to opposite corners and subtracting it from the other two preserves the mean. On the side $s_j=b_k$, every vertex except its two ends has projection strictly below $b_k$. Giving any such vertex positive weight would put the mean projection below $b_k$.

:::
:::

::: {.step .qed}

::: pf

Beyond a side, let $\delta$ be the angle between $m$ and $\zeta_j$. Since $0<b_k<s_j\le |m|\le1$, we have $\cos\delta=s_j/|m|>\cos(\pi/k)$. Thus $\delta<\pi/k$. These open angular sectors are disjoint, so only one side is possible. The sideways coordinate satisfies $|\operatorname{Im}(\bar\zeta_j m)|\le\sqrt{1-s_j^2}$ because $|m|\le1$. Hence $m$ lies between the stated ends $w_-$ and $w_+$. Both have projection $s_j$ and cost $T_k(s_j)$ by Step 1, so mixing them attains the bound.

For $b_k<s_j<1$ the tangent to $H$ at $s_j$ lies strictly below $H$ at every other projection, by its strict curvature on $[b_k,1]$ and its constant left part. Equality in the bound therefore requires $S=s_j$ almost surely. The chord weights, or the point mass at the rim, finish the construction.

:::
:::
:::

## The entropy chord

![The two ends of each horizontal chord have the same $x$ and opposite $z$. A $Z$ measurement interchanges the probabilities at its ends, so their entropies agree. The bars give the height of the roof on each chord.](rebit/figures/entropy-roof.svg){#fig-closed-entropy}

::: {.hyp #H4}

The cost is the entropy in bits of a $Z$ measurement, $f(\theta)=h_2((1+\cos\theta)/2)$. Here $h_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ with zero endpoint terms, and $F(s)=h_2((1-\sqrt{1-s^2})/2)$ for $0\le s\le1$ (equivalently with a plus sign, since $h_2(p)=h_2(1-p)$).

:::

::: {.statement title="3. The entropy is constant along horizontal chords"}

Under [H1]{.usehyp} and [H4]{.usehyp}, $R_f(m)=F(|x|)$. Its unique optimal law is the mixture of $\pm\sqrt{1-x^2}+ix$ with mean $m$, with the point-mass convention on the rim.

:::

::: proof

::: {.step #p3-s1}

$F$ is strictly increasing and strictly convex on $[0,1]$.

::: pf

For $0<s<1$ put $q=\sqrt{1-s^2}$ and $L(q)=\tfrac12\ln((1+q)/(1-q))$. The derivative of $h_2((1+q)/2)$ with respect to $q$ is $-L(q)/\ln2$. Using $q'=-s/q$ and $L'(q)=1/(1-q^2)$ gives
$$
F'(s)=\frac{sL(q)}{q\ln2},\qquad
F''(s)=\frac{L(q)-q}{q^3\ln2}.
$$
Both are positive since $L(q)-q=\int_0^q v^2/(1-v^2)\,dv>0$. For any $0\le a<b\le1$, continuity at the endpoints lets us apply the mean value theorem on $[a,b]$. Its secant slope is a positive interior derivative. On two adjacent intervals these slopes strictly increase because $F'$ strictly increases inside $(0,1)$. This gives strict increase and strict convexity on the closed interval.

The one-sided slopes are $F'(0+)=0$ and $F'(1-)=1/\ln2$, since $L(q)=\ln((1+q)/s)$ and $s\ln(1/s)\to0$ as $s\downarrow0$, while $L(q)/q\to1$ as $s\uparrow1$.

:::
:::

::: {.step .qed}

::: pf

Write $X_w=\operatorname{Im}w$. On the circle, $f=F(|X_w|)$ by the symmetry of binary entropy. Step 1 and Jensen give
$$
\mathbb E F(|X_w|)\ \ge\ F(\mathbb E|X_w|)\ \ge\ F(|\mathbb E X_w|)=F(|x|).
$$
The chord $X_w=x$ attains both inequalities. For $x\ne0$, equality in the first inequality requires constant $|X_w|$ by strict convexity. Strict increase then makes equality in the second possible only when $X_w$ has the sign of $x$ almost surely, so $X_w=x$. For $x=0$, equality gives $F(\mathbb E|X_w|)=F(0)$, and strict increase forces $\mathbb E|X_w|=0$, hence $X_w=0$ almost surely. This gives the unique law and illustrates the constant-cost preparation of [rf-flat]{.node}, Statement 1.

:::
:::
:::

## What the qubit adds

A complex ray can leave the disc in the $y$ direction even when the ensemble mean is real. For a real observable the variance gains a square in $y$. For the entropy the transverse distance grows from $|n_x|$ to $\sqrt{n_x^2+n_y^2}$.

::: {.hyp #H5}

The qubit cost is either the variance $\operatorname{Tr}(PA^2)-\operatorname{Tr}(PA)^2$ of the real observable $A=a_0I+a_z Z+a_x X$, or the entropy in [H4]{.usehyp} of the same $Z$ measurement on the sphere. The qubit roof minimises the mean cost over probability laws on the pure Bloch sphere with mean $(z,x,0)$ in the coordinate order $(z,x,y)$. Use the symmetric-logarithmic-derivative convention for the quantum Fisher information $F_Q$.

:::

::: {.statement title="4. Variance, Fisher information and equality of the two roofs"}

Under [H1]{.usehyp} and [H5]{.usehyp}, the rebit and qubit variance roofs both equal $(a_z x-a_x z)^2=F_Q(\rho,A)/4$. For $(a_z,a_x)\ne(0,0)$, the optimal chord at every state with $|m|<1$ is parallel to $(a_z,a_x)$ in the disc. For $A=a_0I$ every law has variance zero. The two entropy roofs both equal $F(|x|)$.

:::

::: proof

::: {.step #p4-s1}

A real chord attains the variance lower bound on the whole sphere.

::: pf

At a pure Bloch point $n=(n_z,n_x,n_y)$, the scalar $a_0$ drops out. Using $n_z^2+n_x^2+n_y^2=1$ gives
$$
\operatorname{Var}_{P_n}(A)
=a_z^2+a_x^2-(a_z n_z+a_x n_x)^2
=(a_z n_x-a_x n_z)^2+(a_z^2+a_x^2)n_y^2 .
$$
Averaging and applying Jensen to the first square gives the bound $(a_z x-a_x z)^2$. When $(a_z,a_x)\ne(0,0)$, equality requires $n_y=0$ and constant $a_z n_x-a_x n_z$. These conditions pick out the stated chord, whose ends attain the bound. The scalar case follows directly. The qubit variance roof is $F_Q/4$ by [rf-ratio]{.node}, Statement 2, which also covers pure targets.

:::
:::

::: {.step .qed}

::: pf

The cost on a complex ray is $h_2((1+n_z)/2)=F(\sqrt{n_x^2+n_y^2})\ge F(|n_x|)$. Statement 3's Jensen bound still applies to $n_x$ and its real chord still attains equality.

:::
:::
:::

::: remark

Identify logical $|0\rangle,|1\rangle$ with $|00\rangle,|11\rangle$, so the target has diagonal entries $(1\pm z)/2$ and real off-diagonal entry $x/2$ in that basis. Every ensemble of this target stays in the logical span almost surely, since the mean probability outside it is zero. For a pure logical Bloch point $n$, tracing out either qubit leaves the two $Z$ probabilities $(1\pm n_z)/2$ as eigenvalues. Their entropy is therefore the pure entanglement entropy. Statement 4 gives $E_F(\rho)=F(|x|)$ on the same real chord. Equivalently, the concurrence roof $\kappa$ of [rf-flat]{.node}, Statement 2, is $2|\rho_{00,11}|=|x|$ here, as computed in [rb-formation]{.node}, Statement 1.

:::

## Prior work and checks

Uhlmann, *Roofs and Convexity*, Example 2.1, Eqs. (6)–(10), gives both the parallel-chord construction on the Bloch ball and the entropy roof of the qubit diagonal channel. Statement 3 takes its real slice and identifies the unique optimal law. Yu (2013), Eqs. (1) and (4), gives the Fisher normalisation and the general variance roof. Tóth and Pitrik, "Quantum Fisher information and separable energy minima in spin systems", arXiv:2605.03022 (2026), Eqs. (2), (5), (6) and (S74), use the same roof for the least two-body energy $-h\otimes h$ at a fixed one-particle state and show that the lowest energy of $N$ particles tends to it at rate $1/N$, for the one-particle states of ground states of their fully connected model; on the circle that is the boson reading of Statement 4 ([rb-bosons]{.node}, *Prior work*). Wootters (1998), Eqs. (8)–(10), gives formation as a function of concurrence. For real states, Statement 3 is the two-rebit formula of Caves, Fuchs and Rungta, *Found. Phys. Lett.* **14**, 199–212 (2001), arXiv:quant-ph/0009063, Eqs. (3.1)–(3.2), restricted to span$\{|00\rangle,|11\rangle\}$, where their concurrence $|\operatorname{tr}(\rho\,\sigma_y\otimes\sigma_y)|$ is $|x|$ ([rb-formation]{.node}, *Prior work*).

Statements 7–8 of [rb-shape]{.node} classify general degree-three and degree-four costs. Its Statement 4 also gives the regular polygons and quadratics. Statements 1–3 above give the value and the attaining laws directly. Two details amend §5 of the seed. At a pure target the quadratic chord law has one atom. With the axes of [H1]{.usehyp}, the entropy chords are horizontal.

::: check

**Numerical check.** `test/rebit/rb-closed/check_rb_closed.py` evaluates the four tabulated examples independently of the solvers. It compares with `runs/rebit/astra/roof.csv` and `runs/rebit/neon/roof.csv`, and checks the polygon edges, both sides of each edge and the rim. Separate tests compare rotated quadratics with a linear programme on circle-grid weights and with their exact chord construction, variance with the spectral Fisher formula, and both entropy derivatives with high-precision numerical differentiation. The quadratic cases include an affine cost and a nearly vanishing second harmonic. `runs/rebit/rb-closed/check.json` gives the command, inputs, seed, tolerances and errors.

Across the 577 states per cost in each table, the largest absolute difference from a closed formula was $4.05\times10^{-15}$. For the rotated quadratics the largest circle-grid discrepancy was $1.52\times10^{-5}$, while the constructed chords attained the formula to $8.88\times10^{-16}$.

:::

## Is this the natural form?

For a quadratic, mix equally the chord laws through $m$ in two perpendicular directions. Their squared displacements have opposite phases and the same mean magnitude $1-|m|^2$, so this mixture costs $u_f(m)$. In @eq-closed-quadratic, the term $2|\widehat f_2|(1-|m|^2)$ says exactly how much the best chord saves. For the other costs the drawing gives the shorter prescription. For a regular polygon, find the side facing the state and read the rim profile from that side outwards. For the entropy, keep $x$ fixed and read the value at either end.

## Review r1: responses

1. Statement 2 now identifies the side intersections and explains which vertices can contribute on a side. In each cap the angle bound singles out the side and the transverse bound puts the mean on its chord.
2. Statement 3 now gives the limit for the slope at zero, compares secant slopes through the endpoints, and treats equality at $x=0$ separately.
3. H5 specifies the sphere laws and their mean. The remark after Statement 4 identifies the logical basis, the reduced eigenvalues and the concurrence $\kappa=|x|$.
4. H3 and Statement 2 use $\zeta_j$ for the side normals. H4 uses the dictionary's minus-sign formula for $F$ and gives the entropy symmetry that permits either sign.
5. Statements 1 and 4 specify $|m|<1$ for the two-end chord description.
6. The Uhlmann citation now covers Eqs. (6)–(10). The reference to [rb-shape]{.node}, Statements 4 and 7–8, replaces the outdated draft note.
