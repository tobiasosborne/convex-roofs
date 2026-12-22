---
id: "qb-bosons"
title: "Bosons on a sphere"
status: "draft"
depends: "Dictionary §§ “The bosonic side”, “The rebit” and “The qubit”. [qb-moments]{.node} Statements 1–4. [rb-bosons]{.node} Statements 1–3, 5–6, 7.1 and 8. [fd-fock]{.node} *Lemma on finite symbols*. [bo-lift]{.node} Statements 1–3. [bo-gap]{.node} *The gap at both parities*. [bo-twobody]{.node} Statements 1–2. [bo-lastparticle]{.node} *Keep the last particle* and *Polynomial energy at the prescribed density*, with its sharpening in `nodes/bo-lastparticle-sharp.tex`."
source: "nodes/qb-bosons.md"
---

Put $N$ bosons into one spinor drawn at random from the Bloch sphere. The result is a *mixture of condensates*, and every way of preparing a qubit state gives one. Two bosons can also do what no such mixture does: in $(|01\rangle+|10\rangle)/\sqrt2$ their $Z$ outcomes are always opposite. On the circle of real spinors one matrix, constant along its diagonals, tells the mixtures from the rest at every $N$ ([rb-bosons]{.node}, Statement 1). On the sphere that matrix keeps its diagonals but loses its constancy: each entry carries a weight that depends on how far the spinor leans out of the circle. What decides membership instead is positivity after partial transposition, which suffices up to three bosons and fails at four; past that, more bosons repair it, at the rate $(2+\sqrt2)N/M$ for $M$ bosons. For energies the picture is the circle's turned about an axis. The cost $n_z^2$ has the rebit's level formula, spun around $z$. The cost $n_x^2+n_y^2$ has a level equal to its roof all along the $z$-axis and strictly below it at every interior point off the axis, however many bosons there are. The cubic $n_z^3$ has a roof that is flat on a whole cone, and there its level misses the roof by at most $(3N-2)(1+r_z)/(4(N-1)(N-2))$ (@fig-gaps). This node has not yet been reviewed.

![Left: the ball seen from the front, $z$ to the right and $x$ up. The roof of $n_z^3$ is the plane $(3r_z-1)/4$ on the shaded cone, whose apex is the south pole (dot) and whose base is the circle at height $1/2$ (thick chord, seen edge-on); every cheapest preparation of a state in the cone sits on these two pieces. The level of $n_x^2+n_y^2$ equals its roof on the $z$-axis at every $N$. Right: $N$ times the gap between roof and level against the number of bosons, from `runs/qubit/qb-bosons/levels.json`. The three curves for points of the $z$-axis are values of proved formulas (Statement 4(a), (c)); at the centre the one for $n_z^2$ is $N/(N-1)$ or $1$ by parity. The two curves for $n_x^2+n_y^2$ are numerical; the lower one falls to $0.0022$ at $N=48$, which this scale does not separate from zero; that they stay above zero is Statement 4(b).](runs/qubit/qb-bosons/gaps.svg){#fig-gaps}

::: {.hyp #H1}

$N\ge1$ bosons occupy two modes: a state is a density matrix $\Gamma$ on $\operatorname{Sym}^N\mathbb C^2$, of dimension $N+1$, with the Dicke basis $|N-j,j\rangle$ ($j$ bosons in $|1\rangle$). A condensate is $|\mathbf n;N\rangle=\psi(\mathbf n)^{\otimes N}$, a *mixture of condensates* is $\Gamma_N[\mu]=\int P(\mathbf n)^{\otimes N}\,d\mu$ for a probability law $\mu$ on the sphere (dictionary, “The qubit” and “Lift of a measure”). The one-body Bloch vector $\mathbf r(\Gamma)$ is given by $\Gamma^{(1)}=(I+\mathbf r\cdot\boldsymbol\sigma)/2$, that is $r_a=\operatorname{Tr}(\Gamma\,\mathrm d\Gamma(\sigma_a))/N$. The superscript $T_{[q]}$ transposes the first $q$ slots in the computational basis, as in [qb-moments]{.node}, [H1]{.usehyp}.

:::

::: {.hyp #H2}

A sphere polynomial $f$ of degree $k\le N$ (dictionary, “Degree on the sphere”) has exactly one Hermitian representative $K_k$ on $\operatorname{Sym}^k\mathbb C^2$ with symbol $f$ ([fd-fock]{.node}, *Lemma on finite symbols*), and $H_N$ is its average over the $k$-element sets of slots, the unique operator on $\operatorname{Sym}^N\mathbb C^2$ with symbol $f$. The *level* $L_N(f;\mathbf r)$ is the dictionary's $L_N^{\rm pol}$: the least $\operatorname{Tr}(H_N\Gamma)$ over all states with $\mathbf r(\Gamma)=\mathbf r$. The roof $R_f(\mathbf r)$ is the qubit roof of the dictionary. $\lambda_{\max}$ and $\lambda_{\rm low}$ are the extreme eigenvalues of a Hermitian matrix.

:::

## Which symmetric states are mixtures of condensates

::: {.statement title="1. Partial transposes up to three bosons, extensions beyond"}

Under [H1]{.usehyp}:

(a) every mixture of condensates has $\Gamma^{T_{[q]}}\succeq0$ for $0\le q\le N$;

(b) for $N\le3$ the converse holds: every state on $\operatorname{Sym}^1\mathbb C^2$ is a mixture of condensates, and a state on $\operatorname{Sym}^2\mathbb C^2$ or $\operatorname{Sym}^3\mathbb C^2$ is one exactly when $\Gamma^{T_{[1]}}\succeq0$;

(c) at $N=4$ there is a state with $\Gamma^{T_{[q]}}\succeq0$ for every $q$ that is not a mixture of condensates;

(d) a state on $\operatorname{Sym}^N\mathbb C^2$ is a mixture of condensates exactly when, for every $M\ge N$, it is the $N$-boson marginal of a state on $\operatorname{Sym}^M\mathbb C^2$. One such extension at a single $M$ already gives a law $\mu$ with the same one-body Bloch vector and
$$
 \|\Gamma-\Gamma_N[\mu]\|_1\le\min\Bigl\{2,\ (2+\sqrt2)\frac NM\Bigr\};
$$ {#eq-qbb-extension}
for $M\ge2$ last-particle rounding of the extension gives one.

:::

::: proof

::: {.step #s1}

A mixture of condensates passes every partial transpose.

::: pf

For $P=|\psi\rangle\langle\psi|$ the operator $(P^{\otimes N})^{T_{[q]}}$ is the projector onto $\bar\psi^{\otimes q}\otimes\psi^{\otimes(N-q)}$ ([qb-moments]{.node}, Statement 1, step $\langle1\rangle1$). An average of projectors is positive.

:::
:::

::: {.step #s2}

Up to three bosons the partial transpose decides.

::: pf

A state on $\operatorname{Sym}^N\mathbb C^2$ and a list of sphere moments through degree $N$ are the same data: $\Gamma=L(P^{\otimes N})$ entry by entry, and the list is possible, that is the moments of a law $\mu$, exactly when $\Gamma=\Gamma_N[\mu]$ ([qb-moments]{.node}, Statement 1 and its proof, using [fd-fock]{.node}). At $N=1$ the only datum is $|\mathbf r|\le1$, and every point of the ball is a mixture of the two ends of a diameter. At $N=2$ the moment matrix $M_1(L)$ is congruent to $\Gamma^{T_{[1]}}$, and $M_1(L)\succeq0$ suffices ([qb-moments]{.node}, Statements 1–2). At $N=3$ the two tests $\Gamma\succeq0$ and $\Gamma^{T_{[1]}}\succeq0$ suffice together ([qb-moments]{.node}, Statement 2), and the first holds for every state.

:::
:::

::: {.step #s3}

At four bosons it does not.

::: pf

The list of [qb-moments]{.node}, Statement 3, step $\langle1\rangle1$, gives a state on $\operatorname{Sym}^4\mathbb C^2$ with all three cut matrices positive (the state of Tura et al. 2018, Example E.1), and step $\langle1\rangle2$ there shows that no law has that list.

:::
:::

::: {.step #s4}

One extension to $M$ bosons gives the bound @eq-qbb-extension.

::: pf

At $M=1$ also $N=1$, and $\Gamma$ is itself a mixture of condensates by (b). Let $M\ge2$ and let $\Gamma_M$ be a state on $\operatorname{Sym}^M\mathbb C^2$ with $\Gamma_M^{(N)}=\Gamma$. Round it by keeping the last particle ([bo-lastparticle]{.node}, *Keep the last particle*, with any pure split). The law $\mu$ of the reported ray has mean $\Gamma_M^{(1)}=\Gamma^{(1)}$. The sharpening (`nodes/bo-lastparticle-sharp.tex`, Statement 4) with $r=2$, $M$ bosons and $k=N\le M$ gives $\|\Gamma_M^{(N)}-\Gamma_N[\mu]\|_1\le\min\{2,(2+\sqrt2)N/M\}$.

:::
:::

::: {.step #s5}

The mixtures of condensates on $\operatorname{Sym}^N\mathbb C^2$ form a closed set.

::: pf

They are the convex hull of the compact set of condensate projectors ([bo-lift]{.node}, Statement 2, step $\langle1\rangle2$), and in finite dimension the convex hull of a compact set is compact.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle3$ give (a)–(c). For (d), a mixture $\Gamma_N[\mu]$ is the marginal of $\Gamma_M[\mu]$. Conversely, extensions for every $M$ give by step $\langle1\rangle4$ mixtures of condensates converging to $\Gamma$, and step $\langle1\rangle5$ puts $\Gamma$ among them.

:::
:::
:::

Positive results are known past three bosons when the rank is small. Eckert, Schliemann, Bruß and Lewenstein, Theorem 6.2, show that a state on $\operatorname{Sym}^N\mathbb C^2$ with $\Gamma^{T_{[1]}}\succeq0$ and rank at most $N$ is a mixture of condensates. At four bosons Tura et al. (2012), Theorem 1, show the same for a state with $\Gamma^{T_{[1]}}\succeq0$ and $\Gamma^{T_{[2]}}\succeq0$ when $\Gamma^{T_{[1]}}$ has rank at most four (a case they credit to Eckert et al.) or $\Gamma^{T_{[2]}}$ has rank at most three. Part (d) is the repair of [qb-moments]{.node}, Statement 4, read state by state rather than cost by cost, and with a rate.

## What the Toeplitz matrix becomes

Use the circular modes of [rb-bosons]{.node}, [H1]{.usehyp}: $|\pm\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2$, the eigenvectors of $Y$; index an occupation by its number $j$ of plus signs; $b_{N,j}=2^{-N}\binom Nj$, $a_{N,j}=\sqrt{b_{N,j}}$, $D_a=\operatorname{diag}(a_{N,0},\ldots,a_{N,N})$. For a state $\Gamma$ put $G=D_a^{-1}\Gamma D_a^{-\dagger}$, as there.

::: {.statement title="2. The same diagonals, weighted by the height out of the circle"}

Under [H1]{.usehyp}, for every probability law $\mu$ on the sphere and $0\le j\le l\le N$, the matrix $G$ of $\Gamma_N[\mu]$ has
$$
 G_{jl}=\int(1+n_y)^j\,(1-n_y)^{N-l}\,\zeta^{\,l-j}\,d\mu,\qquad
 \zeta=n_z+i\,n_x,\qquad G_{lj}=\overline{G_{jl}} .
$$ {#eq-qbb-circular}

(a) For $N\ge2$ the main diagonal of $G$ is constant exactly when $\mu$ lives on the circle $n_y=0$. Then every diagonal is constant and $G=\mathbb T_N(c)$ with $c_\ell=\int\zeta^\ell d\mu$.

(b) The $k$-boson marginal averages $G$ along its diagonals with the weights of [rb-bosons]{.node}, Statement 2, for every state. On a mixture of condensates it turns @eq-qbb-circular at $N$ into @eq-qbb-circular at $k$.

(c) The mixtures of condensates span the Hermitian matrices on $\operatorname{Sym}^N\mathbb C^2$. They form a convex set of dimension $N(N+2)$, against $2N$ for the mixtures of real condensates, so, up to a factor, the only linear equation on $G$ that all of them satisfy is $\operatorname{Tr}\Gamma=1$, which every state satisfies.

:::

::: proof

::: {.step #p2-s1}

A condensate has the amplitude $\sqrt{\binom Nj}\,\alpha_+^j\alpha_-^{N-j}$ on the occupation $j$, where $\alpha_\pm=\langle\pm|\psi\rangle$.

::: pf

The occupation vector is the normalised sum of its $\binom Nj$ words ([rb-bosons]{.node}, [H1]{.usehyp}), and each word has amplitude $\alpha_+^j\alpha_-^{N-j}$ in $\psi^{\otimes N}$.

:::
:::

::: {.step #p2-s2}

$2|\alpha_\pm|^2=1\pm n_y$ and $2\alpha_-\overline{\alpha_+}=n_z+in_x$.

::: pf

$2|\alpha_\pm|^2=2\langle\pm|P|\pm\rangle$, and $\langle\pm|X|\pm\rangle=\langle\pm|Z|\pm\rangle=0$, $\langle\pm|Y|\pm\rangle=\pm1$. Next $2\alpha_-\overline{\alpha_+}=2\langle-|P|+\rangle=\langle-|\mathbf n\cdot\boldsymbol\sigma|+\rangle$, and $Z|+\rangle=|-\rangle$, $X|+\rangle=i|-\rangle$, $Y|+\rangle=|+\rangle$.

:::
:::

::: {.step #p2-s3}

The formula @eq-qbb-circular.

::: pf

Divide the entry of the projector by $a_{N,j}a_{N,l}=2^{-N}\sqrt{\binom Nj\binom Nl}$. For $j\le l$ this leaves $2^N\alpha_+^j\alpha_-^{N-j}\overline{\alpha_+}^{\,l}\,\overline{\alpha_-}^{\,N-l}=(2|\alpha_+|^2)^j(2|\alpha_-|^2)^{N-l}(2\alpha_-\overline{\alpha_+})^{l-j}$. Insert step $\langle1\rangle2$ and integrate.

:::
:::

::: {.step #p2-s4}

Part (a).

::: pf

For every state $\sum_jb_{N,j}G_{jj}=\operatorname{Tr}\Gamma=1$, so a constant main diagonal is $1$. Then $G_{00}+G_{NN}=\int\bigl((1-n_y)^N+(1+n_y)^N\bigr)d\mu=2$. The odd powers of $n_y$ cancel in the integrand, which is therefore at least $2+N(N-1)n_y^2$. Hence $n_y=0$ almost surely. Conversely at $n_y=0$ every weight in @eq-qbb-circular is one and $\zeta=e^{i\theta}$, which is [rb-bosons]{.node}, Statement 1.

:::
:::

::: {.step #p2-s5}

Part (b).

::: pf

Step $\langle1\rangle1$ of [rb-bosons]{.node}, Statement 2, counts words and uses no property of $G$. Inserting @eq-qbb-circular into its average, for $p\le q$,
$$
 \sum_{t=0}^{N-k}b_{N-k,t}(1+n_y)^{p+t}(1-n_y)^{N-q-t}=(1+n_y)^p(1-n_y)^{k-q},
$$
by the binomial theorem applied to $(1+n_y)+(1-n_y)=2$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle3$–$\langle1\rangle5$ give the formula and (a)–(b). For (c), a Hermitian $K$ with $\operatorname{Tr}(KP^{\otimes N})=0$ for every $P$ has symbol zero, hence is zero ([fd-fock]{.node}, *Lemma on finite symbols*), so the condensate projectors span. The trace-one Hermitian matrices of size $N+1$ have real dimension $(N+1)^2-1=N(N+2)$, while a positive Toeplitz $G$ with $c_0=1$ is fixed by the complex numbers $c_1,\ldots,c_N$.

:::
:::
:::

**What survives and what does not.** The bookkeeping survives: one matrix, the same index for the $Y$-number, marginals as weighted averages along diagonals (b), and the circle as the place where the weights are all one (a). The main diagonal of $G$ even keeps a probabilistic reading: $b_{N,j}G_{jj}=\binom Nj\int\bigl(\tfrac{1+n_y}2\bigr)^j\bigl(\tfrac{1-n_y}2\bigr)^{N-j}d\mu$, so the $Y$-numbers of a mixture of condensates, and by a rotation the numbers along every axis, are a mixture of binomial laws. The middle Dicke state of [bo-gap]{.node} fails this along $z$, where its count is fixed. What does not survive is the test. On the circle a state is a mixture of real condensates exactly when $G$ is Toeplitz and positive: one linear condition and one positivity, at every $N$. On the sphere the linear condition is gone (c), positivity of $G$ holds for every state, and the replacement is Statement 1: the partial transposes, each an index swap of one word matrix ([qb-moments]{.node}, the display after Statement 1), sufficient through three bosons and not at four.

## Level against roof

::: {.statement title="3. The level rises to the roof at rate $1/N$, and for quadratics at the rate of their spread"}

Under [H1]{.usehyp}–[H2]{.usehyp}, with $N\ge k$:

(a) $L_N(f;\mathbf r)\le L_{N+1}(f;\mathbf r)\le R_f(\mathbf r)$, with equality $L_N=R_f$ on the sphere $|\mathbf r|=1$;

(b) $0\le R_f(\mathbf r)-L_N(f;\mathbf r)\le\tfrac12\bigl(\lambda_{\max}-\lambda_{\rm low}\bigr)(K_k)\cdot\min\{2,(2+\sqrt2)k/N\}$ at every $\mathbf r$, for $N\ge2$ (at $N=1$ the cost is affine and the gap is zero);

(c) for $k=2$ write $f=\mathbf n^{\mathsf T}C\mathbf n+\mathbf b\cdot\mathbf n+c$ with $C$ real symmetric. Then the two-body excitation norm of [bo-twobody]{.node} is $t(K_2)=\lambda_{\max}(C)-\lambda_{\min}(C)$, and
$$
 0\le R_f(\mathbf r)-L_N(f;\mathbf r)\le\frac{\lambda_{\max}(C)-\lambda_{\min}(C)}{N-1}.
$$ {#eq-qbb-spread}
For $f=n_z^2$ at $\mathbf r=0$ and even $N$ this is an equality;

(d) let $f$ be as in (c) and $\mathbf r$ interior. If $L_N(f;\mathbf r)=R_f(\mathbf r)$ for a single $N\ge2$, then at every point $\mathbf n$ in the support of every cheapest law the form $C$, restricted to the plane orthogonal to $\mathbf n$, is a multiple of the identity. Unless $C$ itself is a multiple of the identity, at most four points of the sphere have this property.

:::

::: proof

::: {.step #p3-s1}

Part (a).

::: pf

The inequalities are [bo-lift]{.node}, Statement 1. If $\mathbf r=\mathbf n$ is on the sphere, the expected number of bosons in the spinor orthogonal to $\psi(\mathbf n)$ is zero, so $\Gamma$ lives on the single vector $|\mathbf n;N\rangle$ and its energy is $f(\mathbf n)$. The only law with mean $\mathbf n$ is the point mass, so $R_f(\mathbf n)=f(\mathbf n)$.

:::
:::

::: {.step #p3-s2}

Part (b).

::: pf

[bo-lastparticle]{.node}, *Polynomial energy at the prescribed density*, with $b=\min\{2,(2+\sqrt2)(r-1)k/N\}$ from the sharpening, which allows this $b$ there; here $r=2$.

:::
:::

::: {.step #p3-s3}

For a unit spinor $z$ with Bloch vector $\mathbf n$ and a unit $z^\perp\perp z$, the vector $\mathbf e=\langle z^\perp|\boldsymbol\sigma|z\rangle\in\mathbb C^3$ equals $\mathbf e_1+i\mathbf e_2$, up to a phase, with $\mathbf e_1,\mathbf e_2,\mathbf n$ orthonormal.

::: pf

At $z=|0\rangle$, $z^\perp=|1\rangle$ the vector is $(1,i,0)$. A unitary $U$ with $U|0\rangle=z$ and $U|1\rangle$ a multiple of $z^\perp$ satisfies $U^\dagger\sigma_aU=\sum_bR_{ab}\sigma_b$ for a rotation $R$ taking the $z$-axis to $\mathbf n$, so $\mathbf e$ is $R(1,i,0)^{\mathsf T}$ up to a phase.

:::
:::

::: {.step #p3-s4}

$t(K_2)=\lambda_{\max}(C)-\lambda_{\min}(C)$.

::: pf

The representative is $K_2=\sum_{ab}C_{ab}\sigma_a\otimes\sigma_b+\tfrac12\mathbf b\cdot(\boldsymbol\sigma\otimes I+I\otimes\boldsymbol\sigma)+cI$ on $\operatorname{Sym}^2\mathbb C^2$, since its symbol is $f$. At $r=2$ the orthogonal complement of $z$ is spanned by $z^\perp$, so the labelled coefficient matrix of [bo-twobody]{.node}, Statement 2, is the single number $\langle z^\perp z^\perp|K_2|zz\rangle$, and $t(K_2)$ is its largest modulus over $z$. The one-body and constant terms do not contribute ([bo-twobody]{.node}, proof of Statement 2, step $\langle1\rangle1$). By step $\langle1\rangle3$ the rest is $\mathbf e^{\mathsf T}C\mathbf e=(\mathbf e_1^{\mathsf T}C\mathbf e_1-\mathbf e_2^{\mathsf T}C\mathbf e_2)+2i\,\mathbf e_1^{\mathsf T}C\mathbf e_2$. Its modulus is the difference of the two eigenvalues of $C$ restricted to the plane orthogonal to $\mathbf n$. Those lie between $\lambda_{\min}(C)$ and $\lambda_{\max}(C)$ (Cauchy interlacing), and the plane spanned by the two extreme eigenvectors of $C$ attains both.

:::
:::

::: {.step #p3-s5}

An exact level makes $C$ a multiple of the identity on the plane orthogonal to each contact, that is to each point in the support of a cheapest law.

::: pf

$\mathbf r$ is interior, so [bo-lift]{.node}, Statement 3, applies on all of $\mathbb C^2$; since the level is exact, some optimal witness $W$ has $A=H_N-\mathrm d\Gamma(W)/N-e(W)I\succeq0$. The condensate expectation of $A$ is $f-y_W-e(W)\ge0$, and its average over a cheapest law is $R_f(\mathbf r)-\operatorname{Tr}(W\rho)-e(W)=0$. By continuity it vanishes at each point $\mathbf n$ of the support, so $A$ annihilates $z^{\otimes N}$, where $z=\psi(\mathbf n)$. Pair $Az^{\otimes N}$ with $z^\perp\otimes z^\perp\otimes z^{\otimes(N-2)}$. A term of $A$ that leaves slot $1$ or slot $2$ alone contributes a factor $\langle z^\perp|z\rangle=0$. What is left is the term of $H_N$ on the pair $\{1,2\}$, so
$$
 0=\binom N2^{-1}\langle z^\perp z^\perp|K_2|zz\rangle .
$$
By step $\langle1\rangle4$ the modulus of the matrix element is the difference of the two eigenvalues of $C$ restricted to the plane orthogonal to $\mathbf n$.

:::
:::

::: {.step #p3-s6}

At most four points have the property.

::: pf

Let $\lambda_1\ge\lambda_2\ge\lambda_3$ be the eigenvalues of $C$, not all equal. If $C$ is $c$ times the identity on a plane, interlacing gives $\lambda_1\ge c\ge\lambda_2\ge c\ge\lambda_3$, so $c=\lambda_2$. In an eigenbasis the form $C-\lambda_2I$ is $(\lambda_1-\lambda_2)x_1^2-(\lambda_2-\lambda_3)x_3^2$. Its zero set is a pair of planes, or a single plane if one coefficient vanishes. So the plane is one of at most two, and each has two unit normals.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle2$ give (a)–(b), and steps $\langle1\rangle5$–$\langle1\rangle6$ give (d). [bo-twobody]{.node}, Statement 2, bounds the gap by $t(K_2)/(N-1)$, and step $\langle1\rangle4$ evaluates it. For $f=n_z^2$, $C=\operatorname{diag}(0,0,1)$ has spread one, and [bo-gap]{.node} gives the gap $1/(N-1)$ at the centre for even $N$.

:::
:::
:::

The matrix $C$ is fixed only up to adding a multiple of $I$, since $\mathbf n\cdot\mathbf n=1$ on the sphere; its spread is not. The bound @eq-qbb-spread is uniform over the ball. Statement 4 shows how unevenly the gap is spread over it. The planes in (d) are those that cut the ellipsoids $\mathbf x^{\mathsf T}(C+tI)\mathbf x=1$ ($t$ large) in circles.

## Three costs

::: {.statement title="4. A square turned about an axis, its complement, and a cubic with a flat cone"}

Under [H1]{.usehyp}–[H2]{.usehyp}, write $r_\perp=\sqrt{r_x^2+r_y^2}$.

(a) For $f=n_z^2$, with $K_2=Z\otimes Z$: $R_f(\mathbf r)=r_z^2$, and $L_N(f;\mathbf r)=Q_N(r_z,r_\perp)$, the level of the square of [rb-bosons]{.node}, Statement 5 (with $\phi=0$, $C=1$, $s=r_z$, $v=r_\perp$). Hence $0\le r_z^2-L_N\le(1-r_z^2)/(N-1)$, and $N(r_z^2-L_N)\to1-r_z^2$ at every interior point. At the centre $L_N=-1/(N-1)$ for even $N$ and $-1/N$ for odd $N$.

(b) For $f=n_x^2+n_y^2$, with $K_2=X\otimes X+Y\otimes Y$, which is $I-Z\otimes Z$ on $\operatorname{Sym}^2\mathbb C^2$: $R_f(\mathbf r)=r_\perp^2$; the level equals the roof at every point of the $z$-axis for every $N\ge2$; at every interior point off the axis $L_N<R_f$ for every $N\ge2$. For two bosons
$$
 L_2(f;\mathbf r)=\frac{r_\perp^2}{1+\sqrt{1-|\mathbf r|^2}} .
$$ {#eq-qbb-two}

(c) For $f=n_z^3$, with $K_3=Z\otimes Z\otimes Z$: on the solid cone $r_z\le1/2$, $r_\perp\le(1+r_z)/\sqrt3$, whose apex is the south pole and whose base is the disc bounded by the circle at height $1/2$, the roof is $R_f(\mathbf r)=(3r_z-1)/4$, and the cheapest preparations are exactly the laws with mean $\mathbf r$ carried by the south pole and that circle. For $N\ge3$, everywhere on the cone,
$$
 0\le R_f(\mathbf r)-L_N(f;\mathbf r)\le\frac{(3N-2)(1+r_z)}{4(N-1)(N-2)},
$$ {#eq-qbb-cone}
with equality on the axis whenever $4$ divides $N$, and $N(R_f-L_N)\to\tfrac34(1+r_z)$ at every point of the cone with $r_\perp<(1+r_z)/\sqrt3$. On the $z$-axis the level is the lower convex hull of the $N+1$ points $(s_j,h_j)$, $s_j=1-2j/N$, $h_j=\dfrac{N^2s_j^3-(3N-2)s_j}{(N-1)(N-2)}$, evaluated at $r_z$.

:::

::: proof

::: {.step #p4-s1}

In (a) and (b) the roof is the stated convex function.

::: pf

$r_z^2$ and $r_\perp^2$ are convex on the ball and equal the cost on the sphere, so by averaging they lie below the roof. The plane $z=r_z$ through $\mathbf r$ meets the sphere in a circle, and a chord of that circle through $\mathbf r$ has both ends at height $r_z$: it attains $r_z^2$. The chord through $\mathbf r$ parallel to the $z$-axis has both ends at the transverse position $(r_x,r_y)$: it attains $r_\perp^2$.

:::
:::

::: {.step #p4-s2}

Turning about the $z$-axis changes neither level.

::: pf

$H_N=(\mathrm d\Gamma(Z)^2-NI)/(N(N-1))$ for $n_z^2$ ([bo-gap]{.node}, step $\langle1\rangle2$). On $\operatorname{Sym}^2\mathbb C^2$, $X\otimes X+Y\otimes Y+Z\otimes Z$ is twice the swap minus $I$, which is $I$; so the $H_N$ of $n_x^2+n_y^2$ is $I$ minus that of $n_z^2$. Both commute with $e^{-i\alpha\,\mathrm d\Gamma(Z)/2}$, which turns $\mathbf r(\Gamma)$ about the $z$-axis by $\alpha$. So each level at $\mathbf r$ equals the level at $(r_\perp,0,r_z)$, a real target with Bloch number $m=r_z+ir_\perp$.

:::
:::

::: {.step #p4-s3}

Part (a).

::: pf

At a real target [rb-bosons]{.node}, [H2]{.usehyp}, defines the level over all states on $\operatorname{Sym}^N\mathbb C^2$ with that marginal, and its Statement 5 computes it for the square $n_z^2$ with $K_2=Z\otimes Z$ as $Q_N(s,v)$; its roof there is $s^2$ by step 1 of that proof, which holds on the sphere. Statement 6 there gives the bound and the limit. The centre is [bo-gap]{.node}, *The gap at both parities*.

:::
:::

::: {.step #p4-s4}

Part (b).

::: pf

$H_N=(N^2I-\mathrm d\Gamma(Z)^2)/(N(N-1))$ is positive, since the eigenvalues of $\mathrm d\Gamma(Z)$ are $N-2j$. On the axis the roof is zero, and the two poles with weights $(1\pm r_z)/2$ have zero energy and the right mean. At an interior point off the axis the chord of step $\langle1\rangle1$ gives a cheapest law with two atoms $(r_x,r_y,\pm h)$, $h=\sqrt{1-r_\perp^2}$, both of positive weight. Here $C=\operatorname{diag}(1,1,0)$. On the plane orthogonal to an atom it has the eigenvalue $1$, on the horizontal direction, and the eigenvalue $h^2$, on the other. They differ by $r_\perp^2>0$, so Statement 3(d) excludes $L_N=R_f$ at every $N\ge2$.

For $N=2$ use step $\langle1\rangle2$ and take the target $(r_\perp,0,r_z)$. With $p_0,p_1,p_2$ the occupation probabilities and $q=p_0+p_2$, the energy is $2p_1=2(1-q)$, and the transverse means available at a given $q$ fill the interval from $0$ to $v_{\max}$ with $v_{\max}^2=2(1-q)w$, $w=q+\sqrt{q^2-r_z^2}$ ([rb-bosons]{.node}, Statement 5, step $\langle1\rangle3$). Since $2q=w+r_z^2/w$, this is $v_{\max}^2=2w-w^2-r_z^2$, and $q$ is feasible exactly when $(w-1)^2\le1-|\mathbf r|^2$. The least energy is at the largest $q$, that is at $w=1+\sqrt{1-|\mathbf r|^2}$, which lies between the values $|r_z|$ and $1+\sqrt{1-r_z^2}$ that $w$ takes at $q=|r_z|$ and $q=1$. There $2(1-q)=v_{\max}^2/w=r_\perp^2/w$.

:::
:::

::: {.step #p4-s5}

Part (c), the roof.

::: pf

$n_z^3-(3n_z-1)/4=(n_z+1)(2n_z-1)^2/4\ge0$ on the sphere, with equality exactly at $n_z=-1$ and $n_z=1/2$. Averaging gives $R_f(\mathbf r)\ge(3r_z-1)/4$ at every $\mathbf r$, with equality for a law exactly when it is carried by the south pole and the circle at height $1/2$. The apex $\mathbf r=(0,0,-1)$ is a pole and has only the point mass. Any other point of the cone is $p\,(0,0,-1)+(1-p)\,\mathbf q$ with $p=(1-2r_z)/3\in[0,1)$ and $\mathbf q=\bigl(r_x/(1-p),\,r_y/(1-p),\,\tfrac12\bigr)$. Since $1-p=2(1+r_z)/3$, the condition $r_\perp\le(1+r_z)/\sqrt3$ says $r_\perp/(1-p)\le\sqrt3/2$: $\mathbf q$ lies in the disc at height $1/2$, and a point of the disc is the mean of two points of its circle.

:::
:::

::: {.step #p4-s6}

Part (c), the level on the axis.

::: pf

Summing $Z_iZ_jZ_k$ over ordered triples of distinct slots gives $\mathrm d\Gamma(Z)^3-(3N-2)\,\mathrm d\Gamma(Z)$, since a repeated index leaves a single $Z$; dividing by $N(N-1)(N-2)$ gives $H_N$, diagonal with entries $h_j$. Averaging a state over the turns about $z$ keeps its energy and an axis target, and removes every coherence between Dicke states; a mixture of Dicke states has transverse mean zero ([bo-gap]{.node}, step $\langle2\rangle1$). The level is then the least $\sum_jp_jh_j$ over probability vectors with $\sum_jp_js_j=r_z$, the lower convex hull at $r_z$.

:::
:::

::: {.step #p4-s7}

Part (c), the bound @eq-qbb-cone. Put $\kappa=\dfrac{3N-2}{(N-1)(N-2)}$. A state $\Gamma$ with occupation probabilities $p_j$ and a mean $\mathbf r$ on the cone has
$$
 R_f(\mathbf r)-\operatorname{Tr}(H_N\Gamma)=\sum_jp_j(1+s_j)\Bigl[\frac\kappa4-(\kappa+1)\bigl(s_j-\tfrac12\bigr)^2\Bigr].
$$ {#eq-qbb-cone-identity}

::: pf

Since $N^2-(N-1)(N-2)=3N-2$, $h_j=s_j^3-\kappa(s_j-s_j^3)$. Step $\langle1\rangle5$ gives $s^3-(3s-1)/4=(s+1)(s-\frac12)^2$, and $s-s^3=(1+s)\bigl(\frac14-(s-\frac12)^2\bigr)$. Subtract, and use $\sum_jp_j(3s_j-1)/4=(3r_z-1)/4=R_f(\mathbf r)$. Dropping the squares leaves $\frac\kappa4\sum_jp_j(1+s_j)=\frac\kappa4(1+r_z)$, which is the bound. On the axis with $4\mid N$ the height $\frac12=s_{N/4}$ is occupied by a Dicke state. The mixture of it with the south-pole condensate, with weights $1-p$ and $p$, has mean $\mathbf r$, and in it every term with a nonzero square has $1+s_j=0$. So the bound is attained.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle7$, and the limit in (c). At the apex the gap and the limit are zero. Otherwise, if $r_\perp<(1+r_z)/\sqrt3$, the point $\mathbf q$ of step $\langle1\rangle5$ is interior. By [rb-bosons]{.node}, Statement 6, step $\langle1\rangle2$, turned about the $z$-axis, there is an $M$ such that for all large $N$ some state has mean $\mathbf q$ and occupies only heights within $(M+1)/N$ of $\frac12$. Mix it with the south-pole condensate, with weights $1-p$ and $p$. By @eq-qbb-cone-identity the gap is at least $\frac\kappa4(1+r_z)-2(\kappa+1)(M+1)^2/N^2$. With the upper bound and $N\kappa\to3$ this gives the limit.

:::
:::
:::

On the lateral surface $r_\perp=(1+r_z)/\sqrt3$ the bound @eq-qbb-cone holds, and the limit of $N(R_f-L_N)$ is not settled here.

**The numbers.** The table gives $N$ times roof minus level, rounded from `runs/qubit/qb-bosons/levels.json`. The last column is the limit $N\to\infty$: proved for $n_z^2$ (part (a)) and for $n_z^3$ (part (c)), and a sketch for $n_x^2+n_y^2$ (below).

| Cost | $\mathbf r$ | $N=2$ | $N=3$ | $N=4$ | $N=8$ | $N=16$ | $N=32$ | $N=48$ | limit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $n_z^2$ | $(0,0,0)$ | 2.0000 | 1.0000 | 1.3333 | 1.1429 | 1.0667 | 1.0323 | 1.0213 | 1.0000 |
| $n_z^2$ | $(0,0,0.5)$ | 0.5000 | 0.7500 | 1.0000 | 0.8571 | 0.8000 | 0.7742 | 0.7660 | 0.7500 |
| $n_z^2$ | $(0.6,0,0)$ | 1.6000 | 1.0000 | 1.1506 | 1.0464 | 1.0156 | 1.0058 | 1.0034 | 1.0000 |
| $n_z^2$ | $(0.3,0.4,0.2)$ | 1.2800 | 1.1200 | 0.9600 | 1.0030 | 0.9600 | 0.9680 | 0.9652 | 0.9600 |
| $n_x^2+n_y^2$ | $(0,0,0.5)$ | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| $n_x^2+n_y^2$ | $(0.3,0,0)$ | 0.0879 | 0.0499 | 0.0272 | 0.0039 | 0.0024 | 0.0023 | 0.0022 | 0.0021 |
| $n_x^2+n_y^2$ | $(0.3,0,0.4)$ | 0.0835 | 0.0469 | 0.0254 | 0.0038 | 0.0024 | 0.0023 | 0.0022 | 0.0021 |
| $n_x^2+n_y^2$ | $(0.6,0,0)$ | 0.3200 | 0.2675 | 0.2289 | 0.1298 | 0.0596 | 0.0437 | 0.0423 | 0.0400 |
| $n_x^2+n_y^2$ | $(0.9,0,0)$ | 0.4918 | 0.4924 | 0.5042 | 0.5370 | 0.5449 | 0.5064 | 0.4634 | 0.3182 |
| $n_z^3$ | $(0,0,0)$ | – | 2.2500 | 1.6667 | 1.0476 | 0.8762 | 0.8086 | 0.7882 | 0.7500 |
| $n_z^3$ | $(0,0,-0.5)$ | – | 1.1250 | 0.8333 | 0.5238 | 0.4381 | 0.4043 | 0.3941 | 0.3750 |
| $n_z^3$ | $(0,0,0.5)$ | – | 1.8750 | 2.5000 | 1.5714 | 1.3143 | 1.2129 | 1.1822 | 1.1250 |
| $n_z^3$ | $(0.4,0,0)$ | – | 1.9995 | 1.3980 | 0.8993 | 0.7988 | 0.7687 | 0.7612 | 0.7500 |
| $n_z^3$ | $(0.3,0.3,-0.2)$ | – | 1.5092 | 0.9940 | 0.6049 | 0.5528 | 0.5522 | 0.5591 | 0.6000 |

All 279 brackets are **numerical**, of width at most $5.9\times10^{-6}$; 4 are wider than $10^{-6}$, all for $n_x^2+n_y^2$. On the $z$-axis 116 of them have an exact rational value beside them, from the convex hull of Statement 4(c) and its analogue for the two quadratics, and contain it to within $10^{-9}$. Clarabel called 125 of the optimisers `optimal_inaccurate`; the brackets do not rely on its verdict. At the two targets of $n_x^2+n_y^2$ that differ by a turn about $z$ the ends of the brackets agree to $1.3\times10^{-7}$. Off the axis every bracket of $n_x^2+n_y^2$ lies strictly below the roof; the smallest gap is at least 0.000046, at $\mathbf r=(0.18,0.24,0.4)$, $N=48$. At $N=48$ the largest distance of $N(R_f-L_N)$ from the last column, over all targets of the run, is 0.021 for $n_z^2$, 0.145 for $n_x^2+n_y^2$ and 0.057 for $n_z^3$.

**The limit for $n_x^2+n_y^2$ (sketch).** Put $S,T,Y'$ for $\mathrm d\Gamma(Z)/N$, $\mathrm d\Gamma(X)/N$, $\mathrm d\Gamma(Y)/N$ and take the target $(r_\perp,0,r_z)$. On $\operatorname{Sym}^N\mathbb C^2$ one has $S^2+T^2+Y'^2=(1+2/N)I$ and $H_N=\frac N{N-1}(I-S^2)$. So every admissible state has, exactly,
$$
 R_f(\mathbf r)-\operatorname{Tr}(H_N\Gamma)=\frac{2-r_\perp^2-N\,\langle(T-r_\perp)^2+Y'^2\rangle}{N-1}.
$$
The two cheapest condensates sit at the heights $\pm\sqrt{1-r_\perp^2}$. Near either of them $[T,Y']=2iS/N$ is almost a number, and the uncertainty relation asks for $\langle(T-r_\perp)^2+Y'^2\rangle\ge2\sqrt{1-r_\perp^2}/N$ to leading order, which should be attained by a state whose two transverse spreads are made equal, one narrowed at the expense of the other (a *squeezed* state). This suggests $N(R_f-L_N)\to\bigl(1-\sqrt{1-r_\perp^2}\bigr)^2$ at every interior point, about $r_\perp^4/4$ near the axis. Two steps are missing for a proof: the error made by a state that occupies both heights, and trial states with exactly the prescribed mean. The numbers agree with the sketch where $r_\perp$ is small and are still on their way to it at $r_\perp=0.9$.

## Keeping the last particle on the sphere

*Last-particle rounding* measures $N-1$ of the bosons with the condensate measurement, which reports a random ray (the *measured ray*). It then draws a pure state from what is left in the last boson (the *reported ray*). A *pure split* writes the state as a mixture of vectors first; the law $\mu$ of the reported ray may depend on it.

::: {.statement title="5. Last-particle rounding at $r=2$"}

Under [H1]{.usehyp}, $N\ge2$, so that $\theta_N=1/(N+1)$:

(a) for every state and every pure split, the last-particle law $\mu$ has mean $\mathbf r(\Gamma)$ and $e_k=\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1\le\min\{2,(2+\sqrt2)k/N\}$ for $1\le k\le N$; the bounds of [bo-lastparticle]{.node} read $e_k\le4(k-1)/(N-1)+2\sqrt{(k-1)/(N+1)}$ and, for $k<N$, $e_k\le\min\{2,\,2k(k-1)/(N+1)+8k(k-1)/(N-1)\}$;

(b) for the middle Dicke state $|a,a\rangle$, $N=2a$, the minimiser of [bo-gap]{.node}: the reported ray is the mirror image of the measured ray in the plane $z=0$; the measured height has density proportional to $(1-t^2)^{a-1}$ on $[-1,1]$; the rounded law costs $\int n_z^2\,d\mu=1/(N+1)$, against the roof $0$ and the level $-1/(N-1)$; and $e_2=2N/(N^2-1)$, while the closest law of the same mean is at distance $1/(N-1)$;

(c) a mixture of condensates split into its condensates is rounded exactly, $e_k=0$ for every $k$. The law depends on the split: the equal mixture of the two condensates on the $y$-axis, split into its two cat vectors, has $e_2\ge1-\int n_y^2\,d\mu>0$ at every $N\ge2$.

:::

::: proof

::: {.step #p5-s1}

Part (a).

::: pf

[bo-lastparticle]{.node}, *Keep the last particle*, with $r=2$, $\theta_N=1/(N+1)$ and $M=N-1$; the sharpening (`nodes/bo-lastparticle-sharp.tex`, Statement 4) with $r-1=1$.

:::
:::

::: {.step #p5-s2}

The kept vector of $|a,a\rangle$ is $v(z)=c\,(\bar z_0\bar z_1)^{a-1}(\bar z_1,\bar z_0)$ for a constant $c$.

::: pf

Contract $|a,a\rangle$ against $z$ in all slots but the first. If the kept slot is $0$ the other slots hold $a$ ones, if it is $1$ they hold $a-1$; the two counts $\binom{N-1}a=\binom{N-1}{a-1}$ agree. This is the computation in the check of `nodes/bo-lastparticle-sharp.tex`.

:::
:::

::: {.step #p5-s3}

The mirror image and the density.

::: pf

The ray $w=(\bar z_1,\bar z_0)$ has $|w_0|^2-|w_1|^2=-(|z_0|^2-|z_1|^2)$ and $2\overline{w_0}w_1=2\bar z_0z_1$, so it is $z$ reflected in the plane $z=0$. The density $N\|v(z)\|^2$ is proportional to $|z_0z_1|^{2(a-1)}=((1-t^2)/4)^{a-1}$, where $t$ is the height of $z$, and $t$ is uniform on $[-1,1]$ under the uniform law on the sphere.

:::
:::

::: {.step #p5-s4}

The cost of the rounded law.

::: pf

Reflection keeps $n_z^2$. With $u=t^2$, $\int_{-1}^1t^2(1-t^2)^{a-1}dt\big/\int_{-1}^1(1-t^2)^{a-1}dt=B(\tfrac32,a)/B(\tfrac12,a)=\tfrac12/(a+\tfrac12)=1/(N+1)$, where $B$ is the Beta integral.

:::
:::

::: {.step #p5-s5}

$e_2=2N/(N^2-1)$.

::: pf

Both two-boson states are unchanged by turns about $z$ and by exchanging the two modes. So they are diagonal in the Dicke basis with equal entries at $|2,0\rangle$ and $|0,2\rangle$, and the entry $m$ at $|1,1\rangle$ fixes each: $\operatorname{Tr}(Z\otimes Z\,\cdot)=1-2m$. This expectation is $-1/(N-1)$ in the Dicke state ([bo-gap]{.node}) and $1/(N+1)$ in the lift of $\mu$, by step $\langle1\rangle4$. The two entries $m$ differ by $\frac12\bigl(\frac1{N-1}+\frac1{N+1}\bigr)=N/(N^2-1)$, and the trace norm of the difference is twice that. The same value is in the check of `nodes/bo-lastparticle-sharp.tex`.

:::
:::

::: {.step #p5-s6}

Part (c).

::: pf

Contracting $\psi^{\otimes N}$ leaves $\langle z|\psi\rangle^{N-1}\psi$, so each summand reports its own ray and $\mu$ is the law of the split. For the second claim, $|\pm\rangle$ are orthogonal, so $(|+\rangle^{\otimes N}\pm|-\rangle^{\otimes N})/\sqrt2$ are orthonormal and their equal mixture is that of the two condensates. The kept vector is proportional to $\alpha^{N-1}|+\rangle\pm\beta^{N-1}|-\rangle$ with $\alpha=\langle z|+\rangle$, $\beta=\langle z|-\rangle$. Its ray lies on the $y$-axis only if $\alpha\beta=0$, that is for two outcomes $z$, which have probability zero. So $\int n_y^2d\mu<1$. The operator $Y\otimes Y$ has norm one, expectation $1$ in $\Gamma^{(2)}$ and expectation $\int n_y^2d\mu$ in $\Gamma_2[\mu]$.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle6$. The closest law of the same mean is at distance $1/(N-1)$ by [bo-twobody]{.node}, Statement 1, which says that the middle Dicke state attains that radius.

:::
:::
:::

**The numbers.** From `runs/qubit/qb-bosons/rounding.json` (**numerical**; integration by Gauss–Legendre nodes in the height, 96 of them, times equally spaced phases, repeated with 160; no error or cost moved by more than $6.2\times10^{-12}$): the rounding error $e_k$, the distance $d_k$ of $\Gamma^{(k)}$ to the closest lift of a law of the same mean (one semidefinite programme at $k\le3$, by Statement 1(b)), the sharpened bound on $e_2$, and the cost of the rounded law against the roof. The first rows round the minimisers of [bo-gap]{.node}, split into Dicke states. The level states are the optimisers found by the solver, split spectrally. The last rows are the equal mixture of the two condensates on the $y$-axis, with cost $n_z^2$, in the two splits of Statement 5(c).

| State, $N$ | $e_2$ | $d_2$ | $e_3$ | $d_3$ | bound on $e_2$ | rounded cost | roof |
|---|---:|---:|---:|---:|---:|---:|---:|
| [bo-gap]{.node} minimiser, 2 | 1.3333 | 1.0000 | – | – | 2.0000 | 0.3333 | 0.0000 |
| [bo-gap]{.node} minimiser, 3 | 0.6777 | 0.3333 | 1.0165 | 0.5000 | 2.0000 | 0.3443 | 0.0000 |
| [bo-gap]{.node} minimiser, 4 | 0.5333 | 0.3333 | 0.8000 | 0.5000 | 1.7071 | 0.2000 | 0.0000 |
| [bo-gap]{.node} minimiser, 7 | 0.2865 | 0.1429 | 0.4298 | 0.2143 | 0.9755 | 0.1437 | 0.0000 |
| [bo-gap]{.node} minimiser, 8 | 0.2540 | 0.1429 | 0.3810 | 0.2143 | 0.8536 | 0.1111 | 0.0000 |
| [bo-gap]{.node} minimiser, 15 | 0.1334 | 0.0667 | 0.2001 | 0.1000 | 0.4552 | 0.0667 | 0.0000 |
| [bo-gap]{.node} minimiser, 16 | 0.1255 | 0.0667 | 0.1882 | 0.1000 | 0.4268 | 0.0588 | 0.0000 |
| level state of $n_x^2+n_y^2$ at $(0.6,0,0)$, 4 | 0.3073 | 0.1978 | 0.5916 | 0.4319 | 1.7071 | 0.5415 | 0.3600 |
| level state of $n_x^2+n_y^2$ at $(0.6,0,0)$, 8 | 0.1063 | 0.0627 | 0.1796 | 0.1116 | 0.8536 | 0.4305 | 0.3600 |
| level state of $n_x^2+n_y^2$ at $(0.6,0,0)$, 16 | 0.0282 | 0.0184 | 0.0460 | 0.0303 | 0.4268 | 0.3760 | 0.3600 |
| level state of $n_x^2+n_y^2$ at $(0.3,0,0.4)$, 4 | 0.1824 | 0.0861 | 0.3877 | 0.2549 | 1.7071 | 0.2659 | 0.0900 |
| level state of $n_x^2+n_y^2$ at $(0.3,0,0.4)$, 8 | 0.0249 | 0.0098 | 0.0415 | 0.0162 | 0.8536 | 0.1144 | 0.0900 |
| level state of $n_x^2+n_y^2$ at $(0.3,0,0.4)$, 16 | 0.0037 | 0.0033 | 0.0059 | 0.0052 | 0.4268 | 0.0908 | 0.0900 |
| level state of $n_z^3$ at $(0,0,0)$, 4 | 0.2793 | 0.0000 | 0.5997 | 0.4174 | 1.7071 | -0.1463 | -0.2500 |
| level state of $n_z^3$ at $(0,0,0)$, 8 | 0.1325 | 0.0000 | 0.2487 | 0.1317 | 0.8536 | -0.1820 | -0.2500 |
| level state of $n_z^3$ at $(0,0,0)$, 16 | 0.0646 | 0.0000 | 0.1195 | 0.0550 | 0.4268 | -0.2101 | -0.2500 |
| circular pair, split into condensates, 4 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.7071 | 0.0000 | – |
| circular pair, split into cats, 4 | 0.1832 | 0.0000 | 0.2748 | 0.0000 | 1.7071 | 0.0916 | – |
| circular pair, split into condensates, 8 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.8536 | 0.0000 | – |
| circular pair, split into cats, 8 | 0.0119 | 0.0000 | 0.0179 | 0.0000 | 0.8536 | 0.0060 | – |

The law has mass one to $9.3\times10^{-14}$ and the prescribed mean to $7.6\times10^{-15}$ in all 28 cases. For even $N$ up to 16 the values of $e_2$ and of the rounded cost agree with Statement 5(b) to $1.3\times10^{-14}$, and $d_2$ with $1/(N-1)$ to $1.5\times10^{-9}$.

## On the circle

Restrict the allowed spinors to the real ones, $n_y=0$, as in [rb-bosons]{.node}.

- *Statement 1.* On the circle one test decides at every $N$: a state is a mixture of real condensates exactly when $G$ is Toeplitz and positive ([rb-bosons]{.node}, Statement 1). No partial transpose and no extension is needed; a real product projector equals its own transpose, so the cut tests add nothing there.
- *Statement 2.* At $n_y=0$ every weight in @eq-qbb-circular is one, $\zeta=e^{i\theta}$, and the formula is [rb-bosons]{.node}, Statement 1; part (b) is [rb-bosons]{.node}, Statement 2.
- *Statement 3.* On the circle the representative of a cost is not unique: the operators invisible to real condensates have real dimension $N^2$ ([rb-bosons]{.node}, Statement 3), and the level depends on the choice. Statement 8 there bounds the gap to the sphere roof $R_F^{\mathbb C}$ of a fixed lift by $\tfrac12\epsilon_{N,k}$ times the spread of $K_k$; the sharpened rate of Statement 3(b) here, $\min\{2,(2+\sqrt2)k/N\}$, can replace $\epsilon_{N,k}$ in it. For the square, [rb-bosons]{.node}, Statement 6, gives $(1-s^2)/(N-1)$, sharper than @eq-qbb-spread away from the centre. Part (d) uses that the operator has the sphere symbol $f$; on the circle one may add a multiple of $Y\otimes Y$, and the tuned square of [rb-bosons]{.node}, Statement 7.1, does so to make the level exact at a prescribed mean.
- *Statement 4.* (a) is [rb-bosons]{.node}, Statements 5–6, turned about the $z$-axis. (b) is, after a quarter turn about $Y$, the tuned square $Z\otimes Z+Y\otimes Y$ of [rb-bosons]{.node}, Statement 7.1, at the centre. Before the turn, the cost $n_x^2+n_y^2$ is exact on the disc along the diameter $r_x=0$ and below the roof at every other interior point, at every $N\ge2$; in the ball the same holds with the same diameter, now an axis of symmetry. (After the turn this diameter is $r_z=0$, the centre's value $s=0$ in Statement 7.1.) For $N=2$ this also follows from the uniqueness in Statement 7.1 there. (c) restricted to the circle is $\cos^3\theta$; the plane $y=0$ cuts the cone in the triangle with corners $\theta=\pi$ and $\theta=\pm\pi/3$, a flat face with three corners as [rb-shape]{.node} allows for degree three. On the sphere the face is a cone over a circle, with a circle of contact points.
- *Statement 5.* On the circle real condensates cannot round the equal mixture of the two circular condensates: every circle law of mean $I/2$ is at least $1$ away at two particles ([rb-bosons]{.node}, Statement 8). On the sphere it is a mixture of two condensates, rounded exactly when split into them (Statement 5(c)).

## Prior work

Bohnet-Waldraff, Braun and Giraud (2016), Eqs. (7)–(9), define the classical spin states as the mixtures of spin coherent states, our mixtures of condensates, and their Eqs. (14), (25) and (33)–(34) give the partial-transpose tests in Pauli coordinates. Eckert, Schliemann, Bruß and Lewenstein, Theorem 6.2, prove the three-boson case of Statement 1(b) and the low-rank case quoted after Statement 1; Tura et al. (2012), Theorem 1, the four-boson rank conditions; the four-boson failure is Tura et al. (2018), Example E.1, as used in [qb-moments]{.node}, Statement 3. Lieb and Solovej, Eq. (2), write the resolution of the identity by spin coherent projections, the measurement behind last-particle rounding. Chiribella, Theorem 3, Eq. (13), and Lewin, Nam and Rougerie, Theorem 2.1, bound the distance of the marginal of an $M$-boson state from a mixture of condensates without fixing its mean; Statement 1(d) fixes the mean exactly, through `nodes/bo-lastparticle-sharp.tex`. Tóth, Moroder and Gühne, Eq. (10), write a polynomial roof as a minimum over symmetric separable states, as [bo-lift]{.node} does. That a symmetric state is a mixture of condensates exactly when it extends to every number of bosons, the first sentence of Statement 1(d), is the quantum de Finetti theorem in finite dimension; it follows from the Lewin–Nam–Rougerie bound just quoted. For the moment form of Statement 1(a)–(b), Bohnet-Waldraff, Braun and Giraud (2017) is quoted in [qb-moments]{.node}, *Prior work and checks*. All were read in `refs/`.

Tóth and Pitrik, "Quantum Fisher information and separable energy minima in spin systems", arXiv:2605.03022 (2026), take the two-body energy $-h\otimes h$ at a fixed single-particle state. On a condensate its value is $-\langle h\rangle^2$, a quadratic cost on the sphere with $C$ of rank one, whose roof is a quarter of the quantum Fisher information less $\operatorname{Tr}(\rho h^2)$. Their Eqs. (5), (6), (S74) and (S75) show that the lowest energy over all $N$-particle states with that marginal tends to this roof with error at most of order $1/N$, for the marginals of ground states of their fully connected model. That is the level-against-roof reading of Statement 3(c) for this one cost; Statement 3(c) states a bound for every quadratic and every mean. Their Eq. (10) gives the minimum over mixtures of condensates for the other sign, for one square and for a sum of two: $\langle h\rangle_\rho^2$, and $\langle h_1\rangle_\rho^2+\langle h_2\rangle_\rho^2$. On the qubit these are the roofs $r_z^2$ and $r_\perp^2$ of Statement 4(a) and (b); the levels are not there. Benavides-Riveros, Wolff, Marques and Schilling, *Phys. Rev. Lett.* **124**, 180603 (2020), arXiv:2002.06943, App. B 2, Eqs. (B9)–(B11), find the large-$N$ limit of the ensemble functional of the two-site boson interaction, which on real one-particle states is the level of $n_z^2$ tending to its roof ([rb-bosons]{.node}, *Prior work*). Local copies `refs/toth-2026-qfi-separable-energy-minima-2605.03022` and `refs/benavides-riveros-2020-bosonic-rdmft-2002.06943`.

Not found in the sources read: the reading on the sphere as levels against roofs for costs other than these two; the weighted circular formula of Statement 2 and the split between what survives and what does not; $t(K_2)$ as the spread of the quadratic form on the qubit, and the exactness condition of Statement 3(d), which says that the double excitation of [bo-twobody]{.node}, Statement 2, vanishes at every contact; the levels in Statement 4(b) and (c), including the two-boson formula, and the flat cone of $n_z^3$ with its gap; the closed forms of Statement 5(b). Each is elementary; the search for earlier statements of them was limited to `refs/` and the partial survey of `explore/prior-art/`.

::: check

**Check.** Run `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/bosons` from the repository root; the output of the last run is `runs/qubit/qb-bosons/tests.txt`. The tests start from [bo-gap]{.node}: the levels $-1/(N-1)$, $-1/N$ at the centre for $2\le N\le10$, exactly in rationals and by the semidefinite programme, and the operator identity behind them. They check marginals and symbols against labelled tensor products, the formula @eq-qbb-circular on random spinors and its constant diagonals on the circle, $t(K_2)$ against a direct maximisation for random $C$, and the turned square against two closed forms of [rb-bosons]{.node}, Statement 5. For $n_x^2+n_y^2$ they check the exactness on the axis, the two-boson formula @eq-qbb-two at random targets, the matrix element that moves two bosons (Statement 3(d)), and the gap at $N=2,3,6$. For the cubic they check the exact levels, the flat roof, and the bound @eq-qbb-cone with its case of equality, in rationals for $3\le N\le40$. For the rounding they check the middle Dicke states against Statement 5(b), the sharpened bound on a random state, and both halves of Statement 5(c). They also check that the parts of the level run cover every bracket once, and that input outside the domain is refused.

**Numerical.** `src/qubit/bosons/levels.py` writes `levels.json` and `src/qubit/bosons/rounding.py` writes `rounding.json`; `src/qubit/bosons/figure.py` draws @fig-gaps; `src/qubit/bosons/tables.py` writes the tables and every number quoted from the runs, compares the data with the proved bounds, and with `--check` confirms that this file quotes them. Each header states the question and the command. A level is bracketed below by the value of a field (a least eigenvalue, after a local maximisation over the three field components) and above by the energy of an exactly feasible state: the clipped Clarabel optimiser, with its mean restored by admixing the least weight of a two-condensate mixture. The code imports nothing from `src/qubit/moments/`.

:::

## Proposed dictionary entries

- **Circular occupation matrix.** For any state $\Gamma$ on $\operatorname{Sym}^N\mathbb C^2$, $G(\Gamma)=D_a^{-1}\Gamma D_a^{-\dagger}$ in the circular occupation basis of “Rebit condensates, $D_a$”. On mixtures of real condensates it is $\mathbb T_N(c)$ ([rb-bosons]{.node}, Statement 1); on mixtures of condensates it is @eq-qbb-circular.
- **Extension.** A state $\Gamma$ on $\operatorname{Sym}^NV$ *extends to $M$ bosons* if it is the $N$-boson marginal of a state on $\operatorname{Sym}^MV$.

## Is this the natural form?

The circle had one matrix and one test. The sphere keeps the matrix and splits the test in two. Positivity after partial transposition is the local test, exact through three bosons; extension to more bosons is the global one, exact in the limit and with an explicit rate. Statement 1(d) may be the natural sphere statement: the mixtures of condensates are the states that extend to every number of bosons, and an extension to $M$ bosons is within $(2+\sqrt2)N/M$ of one with the same mean. Whether the coefficient $2+\sqrt2$ can be lowered is the open question of the sharpening.

For energies the natural form is the spread. For a quadratic cost the worst gap over the ball is at most the spread of its quadratic form divided by $N-1$, and the square $n_z^2$ at the centre attains it. Inside the ball the gap is uneven. For $n_z^2$ it is about $(1-r_z^2)/N$, largest on the equatorial disc $r_z=0$. For $n_x^2+n_y^2$, which differs only by sign and a constant, it vanishes on the whole axis and nowhere else inside the ball. Statement 3(d) says why: two bosons can always leave a cheapest condensate together unless the quadratic form looks the same in every direction orthogonal to it. For $n_z^3$ on its cone the identity @eq-qbb-cone-identity holds the bound, the case of equality and the limit at once, and may be the natural form of that part.
