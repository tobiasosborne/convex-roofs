---
id: "rb-bosons"
title: "Bosons on a circle"
status: "draft"
depends: "[rb-toeplitz]{.node} Statements 2–3, [fd-fock]{.node} Statement 1, [bo-lift]{.node} Statements 1–2, [bo-gap]{.node} Statement 1, [bo-lastparticle]{.node} Statements 1 and 3, [bo-schur]{.node} Statements 1–2 and [bo-formation]{.node} Statement 1."
source: "nodes/rb-bosons.md"
---

Two bosons can have opposite $Z$ outcomes with certainty, even though each particle separately has density $I/2$. Drawing one real orbital and putting both bosons in it can never give a negative mean product of their $Z$ outcomes. In a basis adapted to the circle, the difference between these preparations is visible in the diagonals of a single matrix. The same basis explains why specifying a cost on real orbitals alone leaves its bosonic level undetermined. **Draft, not yet reviewed.**

::: {.hyp #H1}

$N\ge1$ particles occupy two modes. A density matrix $\Gamma$ acts on the symmetric subspace of $(\mathbb C^2)^{\otimes N}$. A real density matrix means real entries in the computational occupation basis. The target marginal is $\rho=(I+zZ+xX)/2$, with $m=z+ix$ and $|m|\le1$. Use $Y=\left(\begin{smallmatrix}0&-i\\ i&0\end{smallmatrix}\right)$. In the circular modes $|-\rangle=(|0\rangle-i|1\rangle)/\sqrt2$ and $|+\rangle=\overline{|-\rangle}$, index an occupation by its number $j$ of plus signs. Its $J_y$ eigenvalue is $j-N/2$. Choose the occupation vector to be the normalised sum of its distinct words. Put
$$
 b_{n,j}=2^{-n}\binom nj,\qquad a_{n,j}=\sqrt{b_{n,j}},\qquad
 D_a=\operatorname{diag}(a_{N,0},\ldots,a_{N,N}).
$$
A binomial coefficient outside its range is zero. In a computational occupation basis $j$ will instead count ones, explicitly indicated below.

:::

::: {.hyp #H2}

For a polynomial level fix a Hermitian operator $K_k$ on $k$ symmetric particles, $1\le k\le N$. $H_N$ is its average over all sets of $k$ slots. Its real condensate expectation is the specified circle cost $f$. Unless stated otherwise, $K_k$ is real in computational occupations, so complex conjugation preserves the energy. The circle roof $R_f(m)$ needs only $f$. Write $L_N(K_k;m)$ when the choice of representative matters.

:::

## One matrix for the state and its marginals

::: {.statement title="1. The real condensate mixtures"}

Under [H1]{.usehyp} a state $\Gamma$ is a mixture of real condensates if and only if $G=D_a^{-1}\Gamma D_a^{-\dagger}$ is constant along each diagonal (Toeplitz). Equivalently $\Gamma=D_a\mathbb T_N(c)D_a^\dagger$, with $\mathbb T_N(c)\succeq0$, $c_0=1$, and $(\mathbb T_N)_{jl}=c_{l-j}$. Its marginal has Bloch number $c_1$.

:::

::: proof

::: {.step #s1}

Each circle point gives a matrix of powers of that point.

::: pf

Rotation by $\theta$ about $Y$ multiplies the $j$th circular component of $|0\rangle^{\otimes N}$ by $e^{-i(j-N/2)\theta}$. Its initial amplitude is $a_{N,j}$ by counting words. The entry $(j,l)$ of the rescaled projector is therefore $e^{i(l-j)\theta}$. Integrating gives $c_{l-j}$. Tracing a product projector down to one particle gives its original ray.

:::
:::

::: {.step .qed}

::: pf

Every $a_{N,j}$ is positive, so congruence preserves positivity in both directions. If $G$ is constant along its diagonals, $1=\operatorname{Tr}\Gamma=c_0\sum_j b_{N,j}=c_0$. Statement 2 of [rb-toeplitz]{.node} supplies a circle measure for exactly this finite list. The preceding step reconstructs $\Gamma$.

:::
:::
:::

::: {.statement title="2. The weights on each diagonal"}

Under [H1]{.usehyp}–[H2]{.usehyp}, define, for $0\le p,q\le k$,
$$
 B_{pq}^{(k)}(G)=a_{k,p}a_{k,q}
     \sum_{t=0}^{N-k} b_{N-k,t}\,G_{p+t,q+t}.
$$
These are the entries of $\Gamma^{(k)}$ in circular occupations. The polynomial level minimises
$$
 E_K(G)=\sum_{p,q=0}^k (K_k)_{qp}\, B_{pq}^{(k)}(G)
$$
over $G\succeq0$ subject to
$$
 \sum_{j=0}^N b_{N,j}G_{jj}=1,\qquad
 \sum_{j=0}^N (2j/N-1)b_{N,j}G_{jj}=0,\qquad
 \sum_{t=0}^{N-1}b_{N-1,t}G_{t,t+1}=m.
$$
The roof minimises precisely this objective under these constraints and constancy along each diagonal. On that slice the objective is $\sum_{d=-k}^k\widehat f_d c_d$. The energy can use only diagonals $|l-j|\le k$. A specified entry $(K_k)_{qp}$ uses exactly the indicated segment on diagonal $q-p$, with the displayed weights.

:::

::: proof

::: {.step #p2-s1}

Trace out the particles in the word basis.

::: pf

A word containing $j$ plus signs has overlap $\binom Nj^{-1/2}$ with its occupation vector. Thus the entry of $\Gamma$ between two *words* with counts $j,l$ is $2^{-N}G_{jl}$. In the partial trace the discarded word must be the same on the two sides. There are $\binom{N-k}{t}$ such words with count $t$. Summing their entries and taking the matrix element between normalised retained occupation vectors gives $B^{(k)}_{pq}$. Permutation symmetry gives $\operatorname{Tr}(H_N\Gamma)=\operatorname{Tr}(K_k\Gamma^{(k)})$ as in [bo-lift]{.node}, Statement 1.

:::
:::

::: {.step #p2-s2}

Read all three components of the marginal.

::: pf

The expected $Y$ on one particle is the mean of $(2j-N)/N$. In the chosen modes $Z+iX=2|+\rangle\langle-|$, so its mean is $2B_{01}^{(1)}$. These expectations and trace determine the marginal. For example $|+\rangle^{\otimes N}$ has a vanishing first off-diagonal and unit $Y$ expectation. This supplies the missing equation in seed §6.2. For computationally real states the $Y$ expectation is already zero.

:::
:::

::: {.step .qed}

::: pf

Statement 1 identifies the additional matrix constraint. On it $B_{pq}^{(k)}=a_{k,p}a_{k,q}c_{q-p}$. The energy is the integrated circle symbol by linearity, as also in [rb-toeplitz]{.node}, Statement 3. If computational reality is imposed before minimising, it means $G_{jl}=\overline{G_{N-j,N-l}}$ since conjugation interchanges the modes. For real $K_k$, averaging any feasible $\Gamma$ with its conjugate preserves the prescribed marginal and energy. Thus the unrestricted positive-matrix programme and the real-state programme give identical levels. A pure marginal forces the unique product state, since the total expected population in the orthogonal mode is zero.

:::
:::
:::

**The small matrices.** The following are $2^N\Gamma_N[\mu]$, in increasing order of $N$. The entries, including the negative-index moments $c_{-d}=\overline{c_d}$, are generated in `runs/rebit/rb-bosons/exact.json`.

$$
 2^{2}\Gamma_{2}=\begin{pmatrix}1&\sqrt{2}c_{1}&c_{2}\\\sqrt{2}c_{-1}&2&\sqrt{2}c_{1}\\c_{-2}&\sqrt{2}c_{-1}&1\end{pmatrix} .
$$

$$
 2^{3}\Gamma_{3}=\begin{pmatrix}1&\sqrt{3}c_{1}&\sqrt{3}c_{2}&c_{3}\\\sqrt{3}c_{-1}&3&3c_{1}&\sqrt{3}c_{2}\\\sqrt{3}c_{-2}&3c_{-1}&3&\sqrt{3}c_{1}\\c_{-3}&\sqrt{3}c_{-2}&\sqrt{3}c_{-1}&1\end{pmatrix} .
$$

$$
 2^{4}\Gamma_{4}=\begin{pmatrix}1&2c_{1}&\sqrt{6}c_{2}&2c_{3}&c_{4}\\2c_{-1}&4&2 \sqrt{6}c_{1}&4c_{2}&2c_{3}\\\sqrt{6}c_{-2}&2 \sqrt{6}c_{-1}&6&2 \sqrt{6}c_{1}&\sqrt{6}c_{2}\\2c_{-3}&4c_{-2}&2 \sqrt{6}c_{-1}&4&2c_{1}\\c_{-4}&2c_{-3}&\sqrt{6}c_{-2}&2c_{-1}&1\end{pmatrix} .
$$

## Which operators the circle sees

::: {.statement title="3. One number per diagonal"}

Under [H1]{.usehyp} the circle symbol of an operator $K$ on $N$ particles has coefficients
$$
 \widehat f_d=\sum_{j=0}^{N-d} a_{N,j+d}a_{N,j} K_{j+d,j}
       \qquad(0\le d\le N)
$$
in the circular basis. For a Hermitian $K$, $\widehat f_{-d}=\overline{\widehat f_d}$. Every real trigonometric polynomial of degree at most $N$ occurs. The Hermitian operators invisible to all real condensates are exactly those with every indicated sum zero. Their real dimension is $N^2$. Among computationally real symmetric operators the dimension is $N(N-1)/2$.

:::

::: proof

::: {.step #p3-s1}

Expand the symbol using the amplitudes in Statement 1. Its $e^{id\theta}$ terms have row index minus column index $d$, giving the displayed sum. The same calculation for arbitrary complex operators uses a separate sum on each negative diagonal.

:::

::: {.step #p3-s2}

Every frequency has a real representative.

::: pf

Let $A=Z+iX$. The average of $A^{\otimes d}$ over sets of $d$ distinct slots has pure-state symbol $(n_z+in_x)^d$, where $n_\alpha=\langle\alpha\rangle$ denotes the mean of the corresponding Pauli matrix. Include the identity for $d=0$. Adding a multiple of this average to its adjoint gives the required real cosine and sine coefficients. The resulting operator is real in computational occupations because $A$ is symmetric and its adjoint is its conjugate. On *all* positive $G$, the expectation of the $d$-slot average itself is
$$
 2^d B^{(d)}_{0d}(G)=\sum_{t=0}^{N-d} b_{N-d,t}G_{t,t+d}
 \quad(d\ge1)
$$
by $A=2|+\rangle\langle-|$. This choice, called the harmonic extension below, uses exactly diagonal $d$ for frequency $d$.

:::
:::

::: {.step .qed}

::: pf

Fourier coefficients determine the circle polynomial. Subtract its real dimension $2N+1$ from the Hermitian dimension $(N+1)^2$, or from the real symmetric dimension $(N+1)(N+2)/2$. On the whole complex sphere the symbol determines the operator uniquely by [fd-fock]{.node}, Statement 1.

:::
:::
:::

**Why the representative matters.** The constant circle cost $1$ has two real two-particle representatives $I$ and $I-Y\otimes Y$. At $m=0$ the first gives level $1$. The second is positive and the equal mixture of the two circular-mode condensates has zero energy at every $N\ge2$. This mixture is a real density matrix. Thus even the limiting level can depend on the representative. For $\cos^2\theta$, [bo-gap]{.node} uses $Z\otimes Z$. The harmonic extension of the *same* boundary function is $n_z^2+n_y^2/2$. These choices must be distinguished in comparing experiments.

For the harmonic extension of $\cos(k\theta)$ at $N=k\ge2$, the operator is $2^{k-1}(|+\rangle^{\otimes k}\langle-|^{\otimes k}+|-\rangle^{\otimes k}\langle+|^{\otimes k})$. Its negative eigenvector is the normalised difference of the two circular condensates. Tracing out one or more slots removes their coherence, so its one-particle marginal is $I/2$. This gives the level $-2^{k-1}$ at the centre, where an equally weighted set of the circle minima has roof $-1$.

## The checkerboard at the centre

::: {.statement title="4. Balanced occupations in circular coordinates"}

For $N\ge2$, $m=0$ and $K_2=Z\otimes Z$, the circle and sphere roofs are zero. The unique level minimiser has
$$
 L_N=\begin{cases}-1/(N-1)&N\ \text{even},\\-1/N&N\ \text{odd}.\end{cases}
$$
In its $G$, an even $N$ gives a nonzero entry exactly when both indices are even. An odd $N$ gives a nonzero entry exactly when the indices have the same parity. The roof mixture instead has constant diagonals $c_d=\cos(d\pi/2)$.

:::

::: proof

::: {.step #p4-s1}

Count the two populations in the computational basis.

::: pf

Averaging $Z\otimes Z$ on distinct slots gives $H_N=(\mathrm d\Gamma(Z)^2-NI)/(N(N-1))$. Statement 1 of [bo-gap]{.node} gives the unique minimiser at $I/2$. For $N=2h$ it has exactly $h$ ones. For $N=2h+1$ it is the equal incoherent mixture of the occupations with $h$ and $h+1$ ones. These states are real. The two real rays $\theta=\pm\pi/2$ attain zero and a squared mean is nonnegative on the whole sphere.

:::
:::

::: {.step #p4-s2}

Changing basis gives a polynomial with the parity visible.

::: pf

For $b$ computational ones, the circular occupation amplitude divided by $a_{N,j}$ is, up to the common phase $i^b$,
$$
 v_j(b)=\frac{\sqrt{\binom Nb}}{\binom Nj}
             [s^j](1+s)^{N-b}(1-s)^b.
$$
Indeed, the signs come from the intersection of the $b$ ones with the $j$ plus modes, and each intersection of size $i$ contributes $(-1)^i\binom bi\binom{N-b}{j-i}$. The occupation normalisations give the prefactor. The rescaled projector is $v(b)v(b)^T$.

:::
:::

::: {.step .qed}

::: pf

At even $N$ the polynomial is $(1-s^2)^h$. At odd $N$ the two polynomials are $(1-s^2)^h(1\pm s)$ with the same prefactor. Averaging the two projectors cancels exactly the opposite-parity entries. For the two real roof rays Statement 1 gives the stated $c_d$.

:::
:::
:::

The following are the minimisers' rescaled matrices $G$, generated in `exact.json`. The odd case has a nonzero main diagonal with unequal entries.

$$
 G_{2}=\begin{pmatrix}2&0&-2\\0&0&0\\-2&0&2\end{pmatrix} .
$$

$$
 G_{3}=\begin{pmatrix}3&0&-1&0\\0&\frac{1}{3}&0&-1\\-1&0&\frac{1}{3}&0\\0&-1&0&3\end{pmatrix} .
$$

$$
 G_{4}=\begin{pmatrix}6&0&-2&0&6\\0&0&0&0&0\\-2&0&\frac{2}{3}&0&-2\\0&0&0&0&0\\6&0&-2&0&6\end{pmatrix} .
$$

## A quadratic at every point of the disc

::: {.hyp #H3}

A real trigonometric quadratic can be written on the circle as
$$
 f(\theta)=A_0+2\operatorname{Re}(\widehat f_1 e^{i\theta})+
        C\cos^2(\theta-\phi),\qquad
 C=4|\widehat f_2|,\quad A_0=\widehat f_0-C/2 .
$$
For $C>0$ take $e^{-2i\phi}=\widehat f_2/|\widehat f_2|$. Specify the extension to the sphere by the same affine term and the square of $n_z\cos\phi+n_x\sin\phi$. For $C=0$ only the affine term remains. Take $N\ge2$ for a genuine quadratic.

:::

::: {.statement title="5. The square from two neighboring occupations or one simple root"}

Under [H3]{.usehyp} put $s+it=me^{-i\phi}$, $v=|t|$. The roof is $A_0+2\operatorname{Re}(\widehat f_1m)+Cs^2$. The level replaces $s^2$ by the following $Q_N(s,v)$. On the rim $Q_N=s^2$. In the interior, in the computational occupation basis rotated to the square axis, set
$$
 s_j=1-2j/N,\quad h_j=(Ns_j^2-1)/(N-1),\quad
 d_j=\sqrt{(j+1)(N-j)}/N\quad(0\le j<N),
$$
with $s_N=-1$, $h_N=1$. Put $u=N(1-s)/2$, $j=\min(\lfloor u\rfloor,N-1)$, $\delta=u-j$.

- If $v\le 2d_j\sqrt{\delta(1-\delta)}$, then $Q_N=(1-\delta)h_j+\delta h_{j+1}$.
- Else, for $N=2$, put $w=1-\sqrt{1-s^2-v^2}$. Then $Q_2=w+s^2/w-1$.
- For every remaining case there is an exact algebraic prescription. Form the tridiagonal matrix with diagonal $h_j-a s_j$ and neighbors $-b d_j$. Write $P(e,a,b)$ for the determinant after subtracting $eI$. Take a real solution
$$
 P=0,\qquad P_a=sP_e,\qquad P_b=vP_e
$$
with $b>0$ and $e$ the lowest eigenvalue. Then $Q_N=e+as+bv$. Such a solution exists and every selected solution gives the same value. The determinant starts from $D_0=1$, $D_1=h_0-a s_0-e$ and
$$
 D_{i+1}=(h_i-a s_i-e)D_i-b^2d_{i-1}^2D_{i-1},
 \qquad 1\le i\le N,\qquad P=D_{N+1}.
$$

This gives the value for every $m,N$ without a search over density matrices. There is a radical formula throughout the disc for $N=2$. An elementary closed form at general $N$ outside the adjacent-occupation regions is open here.

:::

::: proof

::: {.step #p5-s1}

Fix the mean along the square axis.

::: pf

Rotation about $Y$ gives coordinates $s,t$; reflecting the transverse component gives $v$. A square is convex and the two ends of the chord with first coordinate $s$ attain $s^2$. This works on both the circle and sphere. Every affine term has its prescribed one-particle mean. By Statement 4's operator identity the energy is diagonal with entries $h_j$. The two marginal observables are $S=\operatorname{diag}(s_j)$ and the symmetric matrix $T$ with neighboring entries $d_j$ and zero elsewhere. For the latter, changing one of $N-j$ zeros to a one connects the two normalised occupations with matrix element $\sqrt{(N-j)(j+1)}$ before division by $N$.

:::
:::

::: {.step #p5-s2}

First ignore the transverse constraint. Joining adjacent points $(s_j,h_j)$ by straight lines gives the lower convex hull because their values lie on a strictly convex parabola. The minimum uses masses $1-\delta,\delta$ on the two neighbors. Their only allowed coherence has magnitude at most $\sqrt{\delta(1-\delta)}$ by positivity, and every real value in that interval is possible. This gives exactly the first case, including a single occupied mode when $\delta=0$.

:::

::: {.step #p5-s3}

For two particles put $q=p_0+p_2$, where $p_i$ are the occupation probabilities. Then $p_0=(q+s)/2$, $p_2=(q-s)/2$, and the energy is $2q-1$. At fixed $q$ the greatest possible transverse mean satisfies
$$
 v_{\max}^2=2(1-q)\bigl(q+\sqrt{q^2-s^2}\bigr).
$$

::: pf

Positivity bounds each adjacent entry by the geometric mean of its two populations. The vector with amplitudes $\sqrt{p_i}$ saturates both bounds simultaneously. Mixing with the diagonal state realises the whole interval from zero to $v_{\max}$. For $q=|s|$ this is the first case. Otherwise let $w=q+\sqrt{q^2-s^2}$, increasing with $q$. The feasibility condition is $v^2\le2w-w^2-s^2$. The smallest feasible $w$ is the smaller root given in the statement, since $q=|s|$ was infeasible. Substituting $2q=w+s^2/w$ gives the result.

:::
:::

::: {.step #p5-s4}

In the interior a supporting plane gives real fields $a,b$ such that a minimising state lives on the lowest eigenspace of $H_N-aS-bT$ and $Q_N=e+as+bv$.

::: pf

The set of triples of means of $S,T,H_N$ is compact and convex. Its projection onto the first two coordinates is the entire disc (mixtures of condensates suffice). Its lower boundary therefore has a supporting affine function at every interior point, equivalently [bo-lift]{.node}, Statement 2. Equality forces support on the lowest eigenspace by positivity. Reflection taking $T$ to $-T$ leaves the spectrum invariant, so at $v>0$ an optimal field has $b\ge0$. At $b=0$ the diagonal quadratic minus a line has one minimum occupation or two adjacent ones. Step 2 lists their entire feasible domain. Outside it $b>0$.

:::
:::

::: {.step .qed}

::: pf

With $b>0$, any eigenvector of this tridiagonal matrix is determined by its first coordinate via the row equations; a zero first coordinate would give the zero vector. Every eigenvalue is simple. Differentiating the eigenvalue equation against a normalised ground vector shows $e_a=-\langle S\rangle$, $e_b=-\langle T\rangle$. Implicit differentiation of $P=0$ gives precisely the two polynomial conditions. Conversely those conditions on a simple lowest root give a state with the prescribed means and a supporting field with equal energy. Expanding successive leading determinants proves the recurrence. The rim follows from the pure marginal in Statement 2.

:::
:::
:::

**Other quadratic representatives.** At $k=2$ Statement 3 leaves one invisible real symmetric direction, spanned by $Y\otimes Y$ on the symmetric subspace. Thus *every* real quadratic representative equals the one in [H3]{.usehyp} plus $\lambda Y\otimes Y$ for a real $\lambda$. Its level is obtained by adding $\lambda(\mathrm d\Gamma(Y)^2-NI)/(N(N-1))$ to the Hamiltonian in Step 4, using the same two mean observables. At an interior point the exact value is the supporting-field expression in Step 4, with the ground space allowed to be degenerate. For a finite algebraic test, with $U$ an orthonormal basis matrix of that space, put $A=U^\dagger(S-sI)U$, $B=U^\dagger(T-tI)U$, using the signed transverse mean $t$ in the rotated basis. Accept the field if no $uA+vB$ is positive definite for real $u,v$. Indeed the convex hull of expectation pairs of $A,B$ contains $(0,0)$ precisely when no line strictly separates it from the origin. Positive definiteness is the positivity of all leading principal minors, a finite polynomial sign test in the direction $(u,v)$ (set $u=\pm1$ or $u=0,v=\pm1$). The energy is then $e+as+bt$. The neighboring-occupation formula uses $\lambda=0$.

::: {.statement title="6. The leading gap of the square"}

For [H3]{.usehyp}'s unit square, $0\le s^2-Q_N\le(1-s^2)/(N-1)$. At every fixed interior point,
$$
 \lim_{N\to\infty}N(s^2-Q_N(s,v))=1-s^2 .
$$
At the rim the gap vanishes for every $N$. The gap for the full quadratic in [H3]{.usehyp} is multiplied by $C$.

:::

::: proof

::: {.step #p6-s1}

Minimise population variance.

::: pf

With $S=\mathrm d\Gamma(Z)/N$ in the rotated basis, any feasible energy is $(Ns^2-1+N\operatorname{Var}(S))/(N-1)$. Variance is nonnegative and the real chord mixture gives energy $s^2$.

:::
:::

::: {.step #p6-s2}

At a fixed interior point, a bounded number of adjacent occupations suffices to attain the required means for all sufficiently large $N$.

::: pf

Choose an integer $M\ge2$ so that $c=v/(1-1/M)<\sqrt{1-s^2}$. Take $N$ so large that $|s|+(M+2)/N<\sqrt{1-c^2}$. In the computational basis use an equal-amplitude vector on $M$ consecutive occupations, starting at $\lfloor N(1-s)/2-(M-1)/2\rfloor$. Use also its translate one step higher. Both blocks fit by the condition on $N$. Mix them to place the mean occupation exactly at $N(1-s)/2$. Every occupied $s_j$ is within $(M+1)/N$ of $s$. Each inside edge has
$$
 2d_j=\sqrt{(1+1/N)^2-(s_j-1/N)^2}>c .
$$
Each block's transverse expectation sums $M-1$ such edges divided by $M$, hence exceeds $v$. Mixing this state with its diagonal part keeps its populations and reduces the transverse mean to exactly $v$.

:::
:::

::: {.step .qed}

::: pf

The constructed variance is at most $(M+1)^2/N^2$. Thus the lower estimate on the gap is $(1-s^2)/(N-1)-(M+1)^2/[N(N-1)]$ under the explicit condition in Step 2. Together with Step 1 it gives the limit. The strict interior hypothesis is essential.

:::
:::
:::

## Choosing a representative that attains the roof

::: {.statement title="7. One optimal lift for a prescribed mean, at every level"}

Let $\mathcal H_k(f)$ be all Hermitian $k$-particle operators with the given circle symbol, for a real trigonometric polynomial of degree at most $k$, $k\ge1$. For each $|m|\le1$,
$$
 R_f(m)=\max_{K\in\mathcal H_k(f)}L_N(K;m)\qquad(N\ge k).
$$
Here the level on the right allows all bosonic states with the specified real marginal. A single $K^*(m)$ works for all $N\ge k$. It may be chosen computationally real. Allowing all $N$-particle representatives with the same symbol gives the same maximum. This result uses Candidate 1 of Neon's `explore/rebit/ideas-neon.md`.

:::

::: proof

::: {.step #p7-s1}

An optimal circle ensemble has energy $R_f(m)$ for every representative and every lift, by Statement 2. This gives the upper bound on the maximum.

:::

::: {.step #p7-s2}

Turn the circle witness into an operator inequality.

::: pf

Statements 1 and 3 of [rb-toeplitz]{.node} give an affine $y$ with $y(m)=R_f(m)$ and $f-y=|q|^2$ on the circle, also at the rim. Take a real one-body field $W$ with symbol $y$. Write $q$ also for its coefficient column, padded to length $k+1$, and $D=\operatorname{diag}(a_{k,j})$. In the circular basis put
$$
 K^*(m)=\mathrm d\Gamma_k(W)/k+D^{-\dagger}qq^\dagger D^{-1}.
$$
The expectation of the positive term is $|q(w)|^2$, since $D^{-1}|\theta;k\rangle$ is $(1,\bar w,\ldots,\bar w^k)^T$ up to phase. If desired, average $K^*$ with its conjugate in the *computational* basis. The positive remainder stays positive and the pure real symbols agree.

:::
:::

::: {.step .qed}

::: pf

The $N$-slot average of a positive $k$-particle operator is positive on the symmetric subspace. The average of the one-body field is $\mathrm d\Gamma_N(W)/N$. Every feasible state therefore has energy at least $\operatorname{Tr}(W\rho)=y(m)$. Step 1 gives equality for this same representative simultaneously at all $N$. It supplies an admissible $N$-particle representative as well.

:::
:::
:::

**Where orthogonality holds.** With the Hilbert–Schmidt inner product $\operatorname{Tr}(AB)$ on Hermitian matrices, the *rescaled observable* $D^\dagger K D$ is orthogonal to the real vector space of Hermitian matrices constant along diagonals exactly when $K$ is invisible. This is Statement 3's diagonal-sum test. In physical coordinates the orthogonal space is taken against $D\mathbb T D^\dagger$. For instance $Y\otimes Y=\operatorname{diag}(1,-1,1)$ in the circular two-particle basis has zero circle symbol and trace one. Hence it is not orthogonal to the ordinary identity matrix. This qualifies the orthogonality claim in Neon's note.

**Erasing the gap of the square.** Fix the target longitudinal mean $s$. In computational two-particle occupations the real representative
$$
 K^*=Z\otimes Z+(1-s^2)Y\otimes Y
$$
minus its affine field with symbol $2sn_z-s^2$ equals $|g\rangle\langle g|$, with $g=(1-s)|00\rangle-(1+s)|11\rangle$. This follows by applying $Y\otimes Y$ to $|00\rangle$, $|11\rangle$ and their middle occupation. Its level is exactly $s^2$ at all $N\ge2$ by the same averaging argument. For an interior target it is the unique **real two-body** representative attaining equality simultaneously at all levels. Indeed by Statement 3 every other one differs by $\lambda Y\otimes Y$. At $N=2$ an optimal real supporting field must also support the differentiable roof $z^2$ at that interior point, so its affine function is $2sn_z-s^2$. Both distinct real chord endpoints belong to the kernel of the positive remainder, since their mixture has both weights positive and zero excess energy. Changing the coefficient of $Y\otimes Y$ destroys this property because $Y\otimes Y$ is invertible. In the full Hermitian class any multiple of $\mathrm d\Gamma_k(Y)/k$ can be added without affecting a real marginal's level. On the rim every representative is exact. There is no single real two-body choice that attains the square roof throughout the disc.

At $m=0$ the tuned symbol is $1-n_x^2$. Its Hamiltonian is $(N^2 I-\mathrm d\Gamma(X)^2)/(N(N-1))$; its zero-energy states include the two $X$ condensates. The old balanced minimiser generally moves *above* zero. In a computational occupation with $b$ ones, the two distinct-slot averages of $X\otimes X$ and $Y\otimes Y$ both equal $2b(N-b)/(N(N-1))$, since only swapping unlike bits preserves the population. Thus its tuned energy is $(N-2)/(2(N-1))$ for even $N$ and $(N-1)/(2N)$ for odd $N$. The assertion in Neon's note that the old even-$N$ checkerboard itself rises to zero holds only at $N=2$.

## What last-particle rounding gives

::: {.statement title="8. Rounding a state and rounding its measured cost"}

For a mixed rebit target, put $\theta_N=1/(N+1)$, $N\ge2$. The last-particle construction gives a law on the **sphere** with the correct mean and $k$-particle trace-norm error at most
$$
 \epsilon_{N,k}=\min\!\left\{2,\,
 \frac{4(k-1)}{N-1}+2\sqrt{\frac{k-1}{N+1}},\,
 \frac{2k(k-1)}{N+1}+\frac{8k(k-1)}{N-1}\right\},
$$
where the last entry applies only for $k<N$. There is no circle-supported version with a vanishing uniform two-particle error, even for real input states. For a fixed lift with sphere symbol $F$, the levels rise to its sphere roof $R_F^{\mathbb C}(\rho)$. In particular,
$$
 0\le R_F^{\mathbb C}(\rho)-L_N(K_k;m)
 \le \tfrac12\epsilon_{N,k}\bigl(\lambda_{\max}(K_k)-\lambda_{\min}(K_k)\bigr).
$$
For the harmonic extension of Statement 3, or the square extension in [H3]{.usehyp}, $R_F^{\mathbb C}(\rho)=R_f(m)$. The resulting uniform gap at fixed $k$ is $O(1/N)$. On a pure rebit target a polynomial level already equals the roof.

:::

::: proof

::: {.step #p8-s1}

Apply [bo-lastparticle]{.node}, Statements 1 and 3, with support dimension $r=2$. For a pure input vector $\Psi$, draw a unit orbital $u$ on the complex sphere with density $N\|(I\otimes\langle u|^{\otimes(N-1)})\Psi\|^2$ relative to uniform rays. Keep the ray of the contracted vector. For a mixed $\Gamma$, first draw a pure summand. The theorem gives mean $\Gamma^{(1)}$, expected squared ray distance $\theta_N$ from the measured orbital, and the two trace-norm bounds above. Subtracting the spectral midpoint of $K_k$ gives the factor half its spectral width. Monotonicity follows by tracing one particle from a feasible level $N+1$ state, as in [bo-lift]{.node}, Statement 1. A pure marginal is handled by Statement 2.

:::

::: {.step #p8-s2}

Real matrices can retain correlations that no circle ensemble has.

::: pf

Take the equal mixture of the two circular-mode condensates. Conjugation swaps them, so the mixture is real. Its marginal is $I/2$ and $\operatorname{Tr}(Y\otimes Y\,\Gamma^{(2)})=1$. Every real condensate has pair expectation zero. Testing the difference with this operator of norm one gives trace norm at least one, independent of $N$. There is also a direct obstruction to using the same measurement with real condensates. On $M=N-1$ measured particles every real condensate has circular diagonal $b_{M,j}$, so for $M\ge2$ no weighting of these projectors integrates to the identity, whose diagonal is constant.

:::
:::

::: {.step #p8-s3}

The measured *cost* of a rounded complex ray can nevertheless be transferred to the circle.

::: pf

For $u=n_z+in_x$ in the open disc the density $(1-|u|^2)/|e^{i\theta}-u|^2$ relative to $d\theta/(2\pi)$ has moments $u^d$ for $d\ge0$, by expanding the two geometric series in the denominator. At the rim use the point mass. Replacing a sphere ray by this circle law preserves its two projected means and the expectation of the harmonic extension $\widehat f_0+2\operatorname{Re}\sum_{d\ge1}\widehat f_d u^d$. For [H3]{.usehyp}, instead replace each ray by the endpoints of its chord of fixed longitudinal mean, choosing the transverse weights to match its projected mean. This preserves the affine and square costs. The original ensemble has zero mean $Y$, and the replacement has the same one-particle density. Conversely real decompositions are available on the sphere.

:::
:::

::: {.step .qed}

::: pf

These replacements give equality of the two roofs for the indicated extensions. For general $F$, the limiting difference from the circle roof is exactly $R_f(m)-R_F^{\mathbb C}(\rho)$, which can be strictly positive by the constant-cost example following Statement 3. No inverse eigenvalue of the marginal enters any bound.

:::
:::
:::

## The entropy level

::: {.hyp #H4}

For $f(\theta)=h_2((1+\cos\theta)/2)$, where $h_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ with zero endpoint terms, use the logical orbitals $|0\rangle=|00\rangle_{AB}$, $|1\rangle=|11\rangle_{AB}$. Take the dictionary's formation level $L_N^S$, the least expected entanglement yield per pair from the permutation measurement on Alice's $N$ qubits. Its cost operator $M_N$ depends on $N$. The entropy has no fixed finite polynomial representative: the circle symbol of any finite operator is a trigonometric polynomial, whereas the entropy has an unbounded second derivative at $\theta=0$.

:::

::: {.statement title="9. The entropy cost and the rate of its levels"}

Under [H4]{.usehyp} put $F(x)=h_2((1-\sqrt{1-x^2})/2)$ for $0\le x\le1$. Both roofs at a real target equal $F(|x|)$, with $x=\operatorname{Im}m$. The real and complex levels agree. With $\kappa=\sqrt{1+2/N}$ and $\eta=(1-1/\kappa)/2$, one has
$$
 0\le F(|x|)-L_N^S(m)\le
 \frac{\log_2((N+1)(\lfloor N/2\rfloor+1))}{N}
 +h_2(\eta)+\frac{2\eta}{\ln 2}.
$$
At $m=i$ the gap is at least $\log_2(\lfloor N/2\rfloor+1)/(2N)$. Thus the worst-case gap on the whole logical rebit disc is of order $(\log N)/N$. At $x=0$ both the level and the roof are zero. [bo-schur]{.node}, Statement 2, gives increase along multiples.

:::

::: proof

::: {.step #p9-s1}

Identify the roofs and the level in the same coordinates.

::: pf

For $0<x<1$ and $t=\sqrt{1-x^2}$, differentiation gives $F''(x)=(\operatorname{atanh}t-t)/(t^3\ln 2)\ge0$, with $F'(0)=0$ and $F'(1)=1/\ln2$ by one-sided limits. For a pure logical sphere ray the entropy is $F(\sqrt{n_x^2+n_y^2})$. Convexity and monotonicity bound every ensemble cost below by $F(|x|)$. The real chord at fixed $x$ attains it. In computational occupations, $M_N$ is real diagonal with entries
$$
 M_{jj}=\frac{1}{N}\sum_{\ell=0}^{\min(j,N-j)}
        \frac{f_\ell}{\binom Nj}\log_2 f_\ell,\qquad
 f_\ell=\binom N\ell-\binom N{\ell-1}.
$$
This is the two-qubit calculation following [bo-formation]{.node}, Statement 1. Tracing Bob out of occupation $j$ leaves Alice uniform on the strings with $j$ ones. A permutation sector of spin $N/2-\ell$ contains one vector of each weight $j$ in its range $\ell\le j\le N-\ell$ per copy. Subtracting successive weight-space dimensions gives its multiplicity $f_\ell$; the yield is $\log_2 f_\ell$. Computational conjugation therefore preserves the level. The upper bound $L_N^S\le F(|x|)$ is [bo-schur]{.node}, Statement 2. At $x=0$ a mixture of the two end occupations has zero yield and the specified mean.

:::
:::

::: {.step #p9-s2}

Bound the yield at each occupation by a binary entropy.

::: pf

The probabilities $\pi_\ell=f_\ell/\binom Nj$ telescope to one. Thus $NM_{jj}=\log_2\binom Nj-H(\pi)$, where the ordinary entropy $H(\pi)$ is at most $\log_2(\lfloor N/2\rfloor+1)$. For the binomial distribution with parameter $j/N$, the term at $j$ is a largest term (divide successive probabilities), hence is at least $1/(N+1)$. This gives $\log_2\binom Nj\ge Nh_2(j/N)-\log_2(N+1)$, including the endpoints.

:::
:::

::: {.step #p9-s3}

The transverse marginal controls the mean entropy of the occupations.

::: pf

Write $p_j=\Gamma_{jj}$ in computational occupations and use Statement 5's $s_j,d_j$, with $d_{-1}=d_N=0$. From $|\Gamma_{j,j+1}|\le\sqrt{p_jp_{j+1}}\le(p_j+p_{j+1})/2$ we obtain
$$
 |x|\le\sum_j p_j(d_j+d_{j-1})
       \le\sum_j p_j\sqrt{1-s_j^2+2/N}.
$$
The second inequality squares the sum of two square roots using $(a+b)^2\le2(a^2+b^2)$. Dividing by $\kappa$ and applying convex increasing $F$ gives
$$
 F(|x|/\kappa)\le\sum_j p_j h_2\bigl((1-|s_j|/\kappa)/2\bigr)
                  \le\sum_j p_j h_2(j/N)+h_2(\eta).
$$
For the last bound, the smaller binary probability increases from $(1-|s_j|)/2$ by at most $\eta$. Concavity of $h_2$ bounds the increment by $h_2(\eta)$, its maximum increment over such a step toward $1/2$. The derivative bound in Step 1 gives $F(|x|)-F(|x|/\kappa)\le2\eta/\ln2$. Step 2 now yields the claimed upper bound.

:::
:::

::: {.step .qed}

::: pf

Write $h=\lfloor N/2\rfloor$. Every $f_\ell$ is at most the largest binomial coefficient $\binom Nh$. For even $N=2h$, $\binom{2h}h/4^h=\prod_{j=1}^h(1-1/(2j))\le(h+1)^{-1/2}$ by taking logs and using $\sum_{j=1}^h1/j\ge\ln(h+1)$. At odd $N$ the normalised central coefficient is smaller than the preceding even one. Thus each yield per pair is at most $1-\log_2(h+1)/(2N)$. The ray $m=i$ has roof one. Finally $\eta=O(1/N)$ and $h_2(\eta)=O((\log N)/N)$, giving the matching worst-case orders.

:::
:::
:::

## Independent checks and prior work

::: check

**Check.** Run `bin/light -- .venv/bin/python -I test/rebit/rb-bosons/check_rb_bosons.py` from the repository root. `runs/rebit/rb-bosons/exact.json` contains the printed matrices, the word counts for each marginal matrix unit and harmonic diagonal through $N=8$, and the exact checkerboard energies. The checker enumerates signs of individual words and compares them with polynomial coefficients, then traces down to two slots for the energy. It also checks the tuned two-body square by symbolic multiplication and an independent two-contact quartic by exact diagonal sums and annihilation of both condensates through $N=8$.

**Numerical.** `runs/rebit/rb-bosons/levels.json` compares all five specified costs to `runs/rebit/core/roof.csv`. The polynomial lifts are the square in [H3]{.usehyp} for `sq` and the harmonic extension for `c3`, `c4` and `q4`. The entropy uses [H4]{.usehyp}. The code constructs the operators independently in computational occupations. It solves the three-variable supporting-field programme, checks a lower bound by a least eigenvalue, and clips the primal spectrum to a positive trace-one state. A convex admixture restores its mean, with weight at most $\varepsilon/(1-|m|+\varepsilon)$ when its mean error is $\varepsilon$. Neighboring feasible energies sharpen the bracket when needed. Rim values use the unique condensate. All these brackets are floating-point estimates. `runs/rebit/rb-bosons/quadratic.json` compares the square SDP with the piecewise formula. The checker differentiates the determinant recurrence for its small simple-root cases. The samples include rotated squares with affine terms, occupation degeneracies and pure targets.


The run compares 23,325 level values, using the full specification grid at $N=2,3,4,5,6,7,8,12,16$ whenever the cost is defined, and seven specified points per cost at each other sampled level through $N=48$. The widest numerical bracket is $9.15\times10^{-8}$. The 698 independent quadratic comparisons have maximum absolute midpoint error $2.70\times10^{-8}$.

The entries below are **numerical** values of roof minus level at $m=0.6e^{2\pi i(5/48)}$, rounded from the data. The leading coefficients for the three higher harmonic polynomials at general means remain open.

| Cost | $N=4$ | $N=8$ | $N=16$ | $N=32$ | $N=48$ |
|------|----------:|----------:|----------:|----------:|----------:|
| `sq` | 0.23753 | 0.10389 | 0.04898 | 0.02400 | 0.01602 |
| `c3` | 0.96993 | 0.18050 | 0.06229 | 0.02782 | 0.01791 |
| `c4` | 4.50729 | 0.67200 | 0.17207 | 0.07252 | 0.04592 |
| `q4` | 3.13347 | 0.40803 | 0.12568 | 0.05337 | 0.03389 |
| `ent` | 0.18250 | 0.13831 | 0.10016 | 0.06861 | 0.05334 |

:::

**Prior work.** Sanyal, Sottile and Sturmfels give the circle moment matrix in Theorem 5.2 and equation (5.2) of *Orbitopes*. Tóth, Moroder and Gühne give the symmetric separable search with fixed marginal in equation (10) of *Evaluating convex roof entanglement measures*. Here the change to circular occupations identifies the matrices in the first description with the states in the second, and gives their partial traces entry by entry. [*Orbitopes*](https://arxiv.org/abs/0911.5436), [Tóth–Moroder–Gühne](https://arxiv.org/abs/1409.3806)

The square in Statement 5 is the ensemble constrained search for the two-site boson interaction, after scaling and adding a constant. For left and right populations $n_L,n_R$, $n_L(n_L-1)+n_R(n_R-1)=((n_L-n_R)^2+N^2-2N)/2$. Benavides-Riveros, Wolff, Marques and Schilling give the occupation and coherence equations (A2)–(A3), the adjacent-occupation ellipses (A7)–(A8), the two-boson pure-state functional (B7)–(B8) and the large-$N$ ensemble construction (B9)–(B11). Statement 5 gives the ensemble formula directly, including the interiors of the ellipses, in the coordinates of the rebit. Wang and Mølmer's collective-spin identities, equation (10), give the pair moment used in Statement 4. All four sources were read in the existing copies in `refs/`. [Benavides-Riveros and coauthors](https://arxiv.org/abs/2002.06943), [Wang–Mølmer](https://arxiv.org/abs/quant-ph/0106145)

## What the qubit adds

The qubit has two circular polar condensates in addition to the real equator. Their equal mixture is a real matrix with $Y$-pair correlation one. It explains both the failure of circle tomography in Statement 3 and the obstruction to rounding in Statement 8. For a fixed real Hamiltonian and a real target, conjugation gives identical real and complex **levels**. Equality of the **roofs** depends on the specified sphere symbol. The harmonic, square and logical entropy extensions admit mean-preserving real replacements. A general extension can have a strictly smaller sphere roof. A complex sphere symbol fixes the operator uniquely, so the freedom used in Statement 7 disappears once that symbol is prescribed. Special fixed Hamiltonians can still have exact levels.

## Is this the natural form?

For a fixed interaction, the diagram test on $G$ places the level, the missing correlations and the circle roof in the same coordinates. For a cost specified only on the circle, the witness square in Statement 7 picks an interaction attaining the roof at the chosen mean. Keeping the two questions distinct gives a physical reading to both the checkerboard and the exact moment programme.
