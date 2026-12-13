---
id: "qb-bosons"
title: "Bosons on a sphere"
status: "draft"
depends: "Dictionary §§ “The bosonic side”, “The rebit” and “The qubit”. [qb-moments]{.node} Statements 1–3. [rb-bosons]{.node} Statements 1–2, 5–6, 7.1 and 8. [fd-fock]{.node} *Lemma on finite symbols*. [bo-lift]{.node} Statements 1–2. [bo-gap]{.node} *The gap at both parities*. [bo-twobody]{.node} Statements 1–2. [bo-lastparticle]{.node} *Keep the last particle* and *Polynomial energy at the prescribed density*, with its sharpening in `nodes/bo-lastparticle-sharp.tex`."
source: "nodes/qb-bosons.md"
---

## Unfinished {.unnumbered}

Stopped on 2026-12-09 when the wave paused. Not yet reviewed; nothing here is accepted.

- **Written, with structured proofs that cite accepted nodes:** Statements 1–5 below (mixtures of condensates and the extension rate; the circular matrix on the sphere; level against roof, including $t(K_2)$ as the spread of $C$; the three costs $n_z^2$, $n_x^2+n_y^2$, $n_z^3$; last-particle rounding at $r=2$), plus the sections “On the circle”, “Prior work”, “Proposed dictionary entries” and “Is this the natural form?”. All of it is the author's text. None of it has been reviewed.
- **Not done: the numbers.** `runs/qubit/qb-bosons/` does not exist yet. The run `src/qubit/bosons/levels.py`, which writes `levels.json` at its end, was stopped after 194 of 279 level brackets. Its printed rows are kept in `scratch/qb-bosons/levels-partial-stopped.log`; they are not run data and must not be quoted. `src/qubit/bosons/rounding.py` (writes `rounding.json`) and `src/qubit/bosons/figure.py` (writes `gaps.svg`, the figure below) have not been run. The placeholders `{{TABLE}}`, `{{TABLE_NOTES}}`, `{{WIDEST}}`, `{{QUAD}}`, `{{ROUNDTABLE}}`, `{{ROUNDNOTES}}`, `{{NTESTS}}` and `{{TESTTIME}}` remain to be filled.
- **To resume:** run the two scripts as their headers say (the level run takes about 40 minutes under `bin/light`). Then run `bin/light -- .venv/bin/python -B src/qubit/bosons/figure.py` and `.venv/bin/python -B scratch/qb-bosons/tables.py`, which prints the Markdown tables and the summary numbers, and replace the placeholders. Two claims rest on those numbers and are only “numerical” until then. One is the size of the off-axis gap of $n_x^2+n_y^2$ at $N>2$ (only $L_2<R_f$ is proved). The other is the figure's curves.
- **Code:** `src/qubit/bosons/twomode.py` (library), `levels.py`, `rounding.py`, `figure.py`; tests `test/qubit/bosons/test_bosons.py`, 28 passing in under 20 s on two threads (`bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/bosons`). No import from `src/qubit/moments/`.
- **Found false during the work:** a degenerate mixture of condensates is not always rounded exactly. With its spectral split into cat vectors, $e_2>0$. Statement 5(c) therefore says “split into its condensates”, and the code takes an explicit split.

Put $N$ bosons into one spinor drawn at random from the Bloch sphere. The result is a *mixture of condensates*, and every way of preparing a qubit state gives one. Two bosons can also do what no such mixture does: in $(|01\rangle+|10\rangle)/\sqrt2$ their $Z$ outcomes are always opposite. On the circle of real spinors one matrix, constant along its diagonals, tells the mixtures from the rest at every $N$ ([rb-bosons]{.node}, Statement 1). On the sphere that matrix keeps its diagonals but loses its constancy: each entry carries a weight that depends on how far the spinor leans out of the circle. What decides membership instead is positivity after partial transposition, which suffices up to three bosons and fails at four; past that, more bosons repair it, at the rate $(2+\sqrt2)N/M$ for $M$ bosons. For energies the picture is the circle's turned about an axis. The cost $n_z^2$ has the rebit's level formula, spun around $z$. The cost $n_x^2+n_y^2$ has a level equal to its roof all along the $z$-axis and below it off the axis. The cubic $n_z^3$ has a roof that is flat on a whole cone (@fig-gaps). This node has not yet been reviewed.

![Left: the ball seen from the front, $z$ to the right and $x$ up. The roof of $n_z^3$ is the plane $(3r_z-1)/4$ on the shaded cone, whose apex is the south pole (dot) and whose base is the circle at height $1/2$ (thick chord, seen edge-on); every cheapest preparation of a state in the cone sits on these two pieces. The level of $n_x^2+n_y^2$ equals its roof on the $z$-axis at every $N$. Right: $N$ times the gap between roof and level against the number of bosons, from `runs/qubit/qb-bosons/levels.json` (numerical). For $n_z^2$ at the centre the curve is $N/(N-1)$ or $1$ by parity; for $n_x^2+n_y^2$ near the axis the gap is small at large $N$.](runs/qubit/qb-bosons/gaps.svg){#fig-gaps}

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
last-particle rounding of the extension gives one.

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

Let $\Gamma_M$ be a state on $\operatorname{Sym}^M\mathbb C^2$ with $\Gamma_M^{(N)}=\Gamma$. Round it by keeping the last particle ([bo-lastparticle]{.node}, *Keep the last particle*, with any pure split). The law $\mu$ of the reported ray has mean $\Gamma_M^{(1)}=\Gamma^{(1)}$. The sharpening (`nodes/bo-lastparticle-sharp.tex`, Statement 4) with $r=2$, $M$ bosons and $k=N\le M$ gives $\|\Gamma_M^{(N)}-\Gamma_N[\mu]\|_1\le\min\{2,(2+\sqrt2)N/M\}$.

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

Positive results are known past three bosons when the rank is small. Eckert, Schliemann, Bruß and Lewenstein, Theorem 6.2, show that a state on $\operatorname{Sym}^N\mathbb C^2$ with $\Gamma^{T_{[1]}}\succeq0$ and rank at most $N$ is a mixture of condensates. At four bosons Tura et al. (2012), Theorem 1, add the cases where $\Gamma^{T_{[1]}}$ has rank at most four or $\Gamma^{T_{[2]}}$ rank at most three. Part (d) is the repair of [qb-moments]{.node}, Statement 4, read state by state rather than cost by cost, and with a rate.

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

(c) The mixtures of condensates span the Hermitian matrices on $\operatorname{Sym}^N\mathbb C^2$. They form a convex set of dimension $N(N+2)$, against $2N$ for the mixtures of real condensates, so no linear condition on $G$ singles them out.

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

(b) $0\le R_f(\mathbf r)-L_N(f;\mathbf r)\le\tfrac12\bigl(\lambda_{\max}-\lambda_{\rm low}\bigr)(K_k)\cdot\min\{2,(2+\sqrt2)k/N\}$ at every $\mathbf r$;

(c) for $k=2$ write $f=\mathbf n^{\mathsf T}C\mathbf n+\mathbf b\cdot\mathbf n+c$ with $C$ real symmetric. Then the two-body excitation norm of [bo-twobody]{.node} is $t(K_2)=\lambda_{\max}(C)-\lambda_{\min}(C)$, and
$$
 0\le R_f(\mathbf r)-L_N(f;\mathbf r)\le\frac{\lambda_{\max}(C)-\lambda_{\min}(C)}{N-1}.
$$ {#eq-qbb-spread}
For $f=n_z^2$ at $\mathbf r=0$ and even $N$ this is an equality.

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

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle2$ give (a)–(b). [bo-twobody]{.node}, Statement 2, bounds the gap by $t(K_2)/(N-1)$, and step $\langle1\rangle4$ evaluates it. For $f=n_z^2$, $C=\operatorname{diag}(0,0,1)$ has spread one, and [bo-gap]{.node} gives the gap $1/(N-1)$ at the centre for even $N$.

:::
:::
:::

The matrix $C$ is fixed only up to adding a multiple of $I$, since $\mathbf n\cdot\mathbf n=1$ on the sphere; its spread is not. The bound @eq-qbb-spread is uniform over the ball. Statement 4 shows how unevenly the gap is spread over it.

## Three costs

::: {.statement title="4. A square turned about an axis, its complement, and a cubic with a flat cone"}

Under [H1]{.usehyp}–[H2]{.usehyp}, write $r_\perp=\sqrt{r_x^2+r_y^2}$.

(a) For $f=n_z^2$, with $K_2=Z\otimes Z$: $R_f(\mathbf r)=r_z^2$, and $L_N(f;\mathbf r)=Q_N(r_z,r_\perp)$, the level of the square of [rb-bosons]{.node}, Statement 5 (with $\phi=0$, $C=1$, $s=r_z$, $v=r_\perp$). Hence $0\le r_z^2-L_N\le(1-r_z^2)/(N-1)$, and $N(r_z^2-L_N)\to1-r_z^2$ at every interior point. At the centre $L_N=-1/(N-1)$ for even $N$ and $-1/N$ for odd $N$.

(b) For $f=n_x^2+n_y^2$, with $K_2=X\otimes X+Y\otimes Y$, which is $I-Z\otimes Z$ on $\operatorname{Sym}^2\mathbb C^2$: $R_f(\mathbf r)=r_\perp^2$; the level equals the roof at every point of the $z$-axis for every $N\ge2$; at every interior point off the axis $L_2<R_f$.

(c) For $f=n_z^3$, with $K_3=Z\otimes Z\otimes Z$: on the solid cone $r_z\le1/2$, $r_\perp\le(1+r_z)/\sqrt3$, whose apex is the south pole and whose base is the disc bounded by the circle at height $1/2$, the roof is $R_f(\mathbf r)=(3r_z-1)/4$, and the cheapest preparations are exactly the laws carried by the south pole and that circle. On the $z$-axis the level is the lower convex hull of the $N+1$ points $(s_j,h_j)$, $s_j=1-2j/N$, $h_j=\dfrac{N^2s_j^3-(3N-2)s_j}{(N-1)(N-2)}$, evaluated at $r_z$.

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

$H_N=(N^2I-\mathrm d\Gamma(Z)^2)/(N(N-1))$ is positive, since the eigenvalues of $\mathrm d\Gamma(Z)$ are $N-2j$. On the axis the roof is zero, and the two poles with weights $(1\pm r_z)/2$ have zero energy and the right mean. Off the axis, by step $\langle1\rangle2$ take the target $(r_\perp,0,r_z)$ with $r_\perp>0$. On the circle $f$ is $n_x^2=\sin^2\theta$, and $K_2$ is a real two-body representative of it. The quarter turn about $Y$ maps the circle to itself, $n_x^2$ to $n_z^2$, $K_2$ to $Z\otimes Z+Y\otimes Y$, and the target to an interior one whose $z$-coordinate $s$ is $\pm r_\perp\ne0$. By [rb-bosons]{.node}, Statement 7.1, the only real two-body representative exact at $N=2$ there is $Z\otimes Z+(1-s^2)Y\otimes Y$, which is not $Z\otimes Z+Y\otimes Y$. So $L_2<R_f$.

:::
:::

::: {.step #p4-s5}

Part (c), the roof.

::: pf

$n_z^3-(3n_z-1)/4=(n_z+1)(2n_z-1)^2/4\ge0$ on the sphere, with equality exactly at $n_z=-1$ and $n_z=1/2$. Averaging gives $R_f(\mathbf r)\ge(3r_z-1)/4$ at every $\mathbf r$, with equality for a law exactly when it is carried by the south pole and the circle at height $1/2$. A point of the cone is $p\,(0,0,-1)+(1-p)\,\mathbf q$ with $p=(1-2r_z)/3\in[0,1]$ and $\mathbf q=\bigl(r_x/(1-p),\,r_y/(1-p),\,\tfrac12\bigr)$. Since $1-p=2(1+r_z)/3$, the condition $r_\perp\le(1+r_z)/\sqrt3$ says $r_\perp/(1-p)\le\sqrt3/2$: $\mathbf q$ lies in the disc at height $1/2$, and a point of the disc is the mean of two points of its circle.

:::
:::

::: {.step .qed}

::: pf

Part (c), the level. Summing $Z_iZ_jZ_k$ over ordered triples of distinct slots gives $\mathrm d\Gamma(Z)^3-(3N-2)\,\mathrm d\Gamma(Z)$, since a repeated index leaves a single $Z$; dividing by $N(N-1)(N-2)$ gives $H_N$, diagonal with entries $h_j$. Averaging a state over the turns about $z$ keeps its energy and an axis target, and removes every coherence between Dicke states; a mixture of Dicke states has transverse mean zero ([bo-gap]{.node}, step $\langle2\rangle1$). The level is then the least $\sum_jp_jh_j$ over probability vectors with $\sum_jp_js_j=r_z$, the lower convex hull at $r_z$.

:::
:::
:::

**The numbers.** The table gives $N$ times roof minus level, rounded from `runs/qubit/qb-bosons/levels.json`. All entries are **numerical** brackets of width at most {{WIDEST}}; on the axis they also agree with the exact rational levels of Statement 4(c) and of the same convex-hull computation for $n_z^2$. The first two rows are the closed forms of [bo-gap]{.node} and [rb-bosons]{.node}, Statement 6; the others are new numbers.

{{TABLE}}

{{TABLE_NOTES}}

## Keeping the last particle on the sphere

::: {.statement title="5. Last-particle rounding at $r=2$"}

Under [H1]{.usehyp}, $N\ge2$, so that $\theta_N=1/(N+1)$:

(a) for every state and every pure split, the last-particle law $\mu$ has mean $\mathbf r(\Gamma)$ and $e_k=\|\Gamma^{(k)}-\Gamma_k[\mu]\|_1\le\min\{2,(2+\sqrt2)k/N\}$ for $1\le k\le N$; the bounds of [bo-lastparticle]{.node} read $e_k\le4(k-1)/(N-1)+2\sqrt{(k-1)/(N+1)}$ and, for $k<N$, $e_k\le\min\{2,\,2k(k-1)/(N+1)+8k(k-1)/(N-1)\}$;

(b) for the middle Dicke state $|a,a\rangle$, $N=2a$, the minimiser of [bo-gap]{.node}: the reported ray is the mirror image of the measured ray in the plane $z=0$; the measured height has density proportional to $(1-t^2)^{a-1}$ on $[-1,1]$; the rounded law costs $\int n_z^2\,d\mu=1/(N+1)$, against the roof $0$ and the level $-1/(N-1)$; and $e_2=2N/(N^2-1)$, while the closest law of the same mean is at distance $1/(N-1)$;

(c) a mixture of condensates split into its condensates is rounded exactly, $e_k=0$ for every $k$. The law depends on the split: the equal mixture of the two condensates on the $y$-axis, split into its two cat vectors, has $e_2>0$.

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

::: {.step .qed}

::: pf

Steps $\langle1\rangle1$–$\langle1\rangle4$. The value $e_2=2N/(N^2-1)$ is computed in the check of `nodes/bo-lastparticle-sharp.tex` and reproduced numerically below; the closest law is at $\varepsilon_N=1/(N-1)$ by [bo-twobody]{.node}, Statement 1, which says the middle Dicke state attains that radius. For (c), contracting $\psi^{\otimes N}$ leaves $\langle z|\psi\rangle^{N-1}\psi$, so each summand reports its own ray and $\mu$ is the law of the split. The cat vectors give the number in the table below.

:::
:::
:::

**The numbers.** From `runs/qubit/qb-bosons/rounding.json` (**numerical**; integration by {{QUAD}}): the rounding error $e_k$, the closest law of the same mean $d_k$ (an exact semidefinite programme at $k\le3$, by Statement 1(b)), the sharpened bound, and the cost of the rounded law against the roof.

{{ROUNDTABLE}}

{{ROUNDNOTES}}

## On the circle

Restrict the allowed spinors to the real ones, $n_y=0$, as in [rb-bosons]{.node}.

- *Statement 1.* On the circle one test decides at every $N$: a state is a mixture of real condensates exactly when $G$ is Toeplitz and positive ([rb-bosons]{.node}, Statement 1). No partial transpose and no extension is needed; a real product projector equals its own transpose, so the cut tests add nothing there.
- *Statement 2.* At $n_y=0$ every weight in @eq-qbb-circular is one, $\zeta=e^{i\theta}$, and the formula is [rb-bosons]{.node}, Statement 1; part (b) is [rb-bosons]{.node}, Statement 2.
- *Statement 3.* On the circle the representative of a cost is not unique: the operators invisible to real condensates have real dimension $N^2$ ([rb-bosons]{.node}, Statement 3), and the level depends on the choice. Statement 8 there bounds the gap to the sphere roof $R_F^{\mathbb C}$ of a fixed lift by $\tfrac12\epsilon_{N,k}$ times the spread of $K_k$; the sharpened rate of Statement 3(b) here, $\min\{2,(2+\sqrt2)k/N\}$, can replace $\epsilon_{N,k}$ in it. For the square, [rb-bosons]{.node}, Statement 6, gives $(1-s^2)/(N-1)$, sharper than @eq-qbb-spread away from the centre.
- *Statement 4.* (a) is [rb-bosons]{.node}, Statements 5–6, turned about the $z$-axis. (b) is, after a quarter turn about $Y$, the tuned square $Z\otimes Z+Y\otimes Y$ of [rb-bosons]{.node}, Statement 7.1, at the centre. On the disc it is exact on the diameter along $z$, and below the roof at $N=2$ at every other interior point; in the ball the same holds with the same diameter, now an axis of symmetry. (c) restricted to the circle is $\cos^3\theta$; the plane $y=0$ cuts the cone in the triangle with corners $\theta=\pi$ and $\theta=\pm\pi/3$, a flat face with three corners as [rb-shape]{.node} allows for degree three. On the sphere the face is a cone over a circle, with a circle of contact points.
- *Statement 5.* On the circle real condensates cannot round the equal mixture of the two circular condensates: every circle law of mean $I/2$ is at least $1$ away at two particles ([rb-bosons]{.node}, Statement 8). On the sphere it is a mixture of two condensates, rounded exactly when split into them (Statement 5(c)).

## Prior work

Bohnet-Waldraff, Braun and Giraud (2016), Eqs. (7)–(9), define the classical spin states as the mixtures of spin coherent states, our mixtures of condensates, and their Eqs. (14), (25) and (33)–(34) give the partial-transpose tests in Pauli coordinates. Eckert, Schliemann, Bruß and Lewenstein, Theorem 6.2, prove the three-boson case of Statement 1(b) and the low-rank case quoted after Statement 1; Tura et al. (2012), Theorem 1, the four-boson rank conditions; the four-boson failure is Tura et al. (2018), Example E.1, as used in [qb-moments]{.node}, Statement 3. Lieb and Solovej, Eq. (2), write the resolution of the identity by spin coherent projections, the measurement behind last-particle rounding. Chiribella, Theorem 3, Eq. (13), and Lewin, Nam and Rougerie, Theorem 2.1, bound the distance of the marginal of an $M$-boson state from a mixture of condensates without fixing its mean; Statement 1(d) fixes the mean exactly, through `nodes/bo-lastparticle-sharp.tex`. Tóth, Moroder and Gühne, Eq. (10), write a polynomial roof as a minimum over symmetric separable states, as [bo-lift]{.node} does. All were read in `refs/`.

Tóth and Pitrik, "Quantum Fisher information and separable energy minima in spin systems", arXiv:2605.03022 (2026), take the two-body energy $-h\otimes h$ at a fixed single-particle state. On a condensate its value is $-\langle h\rangle^2$, a quadratic cost on the sphere with $C$ of rank one, whose roof is a quarter of the quantum Fisher information less $\operatorname{Tr}(\rho h^2)$. Their Eqs. (5), (6), (S74) and (S75) show that the lowest energy over all $N$-particle states with that marginal tends to this roof with error at most of order $1/N$, for the marginals of ground states of their fully connected model. That is the level-against-roof reading of Statement 3(c) for this one cost; Statement 3(c) states a bound for every quadratic and every mean. Their Eq. (10) gives the minimum over mixtures of condensates for the other sign, $\langle h\rangle_\rho^2$. Benavides-Riveros, Wolff, Marques and Schilling, *Phys. Rev. Lett.* **124**, 180603 (2020), arXiv:2002.06943, App. B 2, Eqs. (B9)–(B11), find the large-$N$ limit of the ensemble functional of the two-site boson interaction, which on real one-particle states is the level of $n_z^2$ tending to its roof ([rb-bosons]{.node}, *Prior work*). Local copies `refs/toth-2026-qfi-separable-energy-minima-2605.03022` and `refs/benavides-riveros-2020-bosonic-rdmft-2002.06943`.

Not found in the sources read: the reading on the sphere as levels against roofs for costs other than these two; the weighted circular formula of Statement 2 and the split between what survives and what does not; $t(K_2)$ as the spread of the quadratic form on the qubit; the three costs of Statement 4 with their numbers, including the flat cone of $n_z^3$; the closed forms of Statement 5(b). Each is elementary; the search for earlier statements of them was limited to `refs/` and the partial survey of `explore/prior-art/`.

::: check

**Check.** Run `bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/bosons` from the repository root ({{NTESTS}} tests, {{TESTTIME}} on two threads). The tests start from [bo-gap]{.node}: the levels $-1/(N-1)$, $-1/N$ at the centre for $2\le N\le10$, exactly in rationals and by the semidefinite programme, and the operator identity behind them. They check marginals and symbols against labelled tensor products, the formula @eq-qbb-circular on random spinors and its constant diagonals on the circle, $t(K_2)$ against a direct maximisation for random $C$, the turned square against two closed forms of [rb-bosons]{.node}, Statement 5, the exactness of $n_x^2+n_y^2$ on the axis and its gap at $N=2$, the cubic's exact levels and its flat roof, the rounding of the middle Dicke states against the closed forms of Statement 5(b), the sharpened bound on a random state, the exact rounding of a split into condensates, and the refusal of input outside the domain.

**Numerical.** `src/qubit/bosons/levels.py` writes `levels.json` and `src/qubit/bosons/rounding.py` writes `rounding.json`; `src/qubit/bosons/figure.py` draws @fig-gaps. Each header states the question and the command. A level is bracketed below by the value of a field (a least eigenvalue, after a local maximisation over the three field components) and above by the energy of an exactly feasible state: the clipped Clarabel optimiser, with its mean restored by admixing the least weight of a two-condensate mixture. The code imports nothing from `src/qubit/moments/`.

:::

## Proposed dictionary entries

- **Circular occupation matrix.** For any state $\Gamma$ on $\operatorname{Sym}^N\mathbb C^2$, $G(\Gamma)=D_a^{-1}\Gamma D_a^{-\dagger}$ in the circular occupation basis of “Rebit condensates, $D_a$”. On mixtures of real condensates it is $\mathbb T_N(c)$ ([rb-bosons]{.node}, Statement 1); on mixtures of condensates it is @eq-qbb-circular.
- **Extension.** A state $\Gamma$ on $\operatorname{Sym}^NV$ *extends to $M$ bosons* if it is the $N$-boson marginal of a state on $\operatorname{Sym}^MV$.

## Is this the natural form?

The circle had one matrix and one test. The sphere keeps the matrix and splits the test in two. Positivity after partial transposition is the local test, exact through three bosons; extension to more bosons is the global one, exact in the limit and with an explicit rate. Statement 1(d) may be the natural sphere statement: the mixtures of condensates are the states that extend to every number of bosons, and an extension to $M$ bosons is within $(2+\sqrt2)N/M$ of one with the same mean. Whether the coefficient $2+\sqrt2$ can be lowered is the open question of the sharpening.

For energies the natural form is the spread. For a quadratic cost the worst gap over the ball is at most the spread of its quadratic form divided by $N-1$, and the square $n_z^2$ at the centre attains it. Inside the ball the gap is uneven. For $n_z^2$ it is about $(1-r_z^2)/N$, largest across the equator. For $n_x^2+n_y^2$, which differs only by sign and a constant, it vanishes on the whole axis and is small near it. A level is low where correlated states can spread their bosons more evenly than any condensate, and it is exact where the cheapest condensates are already the extreme Dicke states.
