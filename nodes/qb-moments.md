---
id: "qb-moments"
title: "Which sphere moments can a preparation have?"
status: "accepted"
depends: "[rb-beyond]{.node} Statements 1–5, [rb-toeplitz]{.node} Statements 1–3, [rb-bosons]{.node} Statement 1, [fd-fock]{.node} Statement 1 and [bo-lift]{.node} Statement 1."
source: "nodes/qb-moments.md"
---

Put equal weights on the north and south poles of the Bloch sphere. Put them instead at opposite ends of an equatorial diameter. Both pairs prepare the centre. Draw one point and measure $Z$ on two copies of its spinor. For the poles the two outcomes always agree. For the equatorial pair they agree half the time. The two-copy matrix remembers something the centre lost.

On the circle one positive Toeplitz matrix recognises the possible moments at **every** degree ([rb-toeplitz]{.node}, Statements 1–3). On the sphere, put $2j$ bosons in the spinor at the point drawn. Average their state, then transpose the first $j$ copies. These two matrices must both be positive. The second one is the sphere moment matrix in different coordinates. Two copies settle every quadratic cost. Three copies, split one against two, settle every cubic. With four copies there is a list that passes every split yet asks for more third moment on a latitude than its radius allows.

![Left, the four-copy list forces half the mass onto each coloured latitude. From the front they appear as vertical chords, with $z$ to the right. Right, on either latitude $w=x-iy$ has fixed modulus, so the possible averages of $w^3$ fill the shaded disc. The proposed northern average (dot) fits. The southern average (diamond) lies just outside. Statement 3 gives the moments.](runs/qubit/qb-moments/latitudes.svg){#fig-required-latitudes}

## One draw, several copies

::: {.hyp #H1}

Write $(x,y,z)=(n_x,n_y,n_z)$ on the unit sphere and $P(\mathbf n)=(I+xX+yY+zZ)/2$. An ensemble is a probability law on this sphere, its mean is $\mathbf r$, and $R_f(\mathbf r)$ is the least average of $f$ among such laws. A proposed list through degree $N$ is a linear rule $L$ on the sphere polynomials of that degree, with $L(1)=1$ and $L(\bar p)=\overline{L(p)}$. In particular $x^2+y^2+z^2=1$ and all its retained multiples already hold. Write $\Gamma_N=L(P^{\otimes N})$ entry by entry. For a law this is $\int P(\mathbf n)^{\otimes N}\,d\mu(\mathbf n)$. The superscript $T_{[k]}$ transposes the first $k$ slots in the computational basis. Positive means positive semidefinite throughout.

:::

::: {.statement title="1. The balanced transpose records the averages of products"}

For $N=2j$ and a column $h$ forming a basis of sphere polynomials through degree $j$, the matrix $M_j(L)=L(hh^\dagger)$ is a fixed invertible congruence of $\Gamma_{2j}^{T_{[j]}}$ on the two symmetric blocks. Both have size $(j+1)^2$. A preparation gives positive $\Gamma_N$ and positive $\Gamma_N^{T_{[k]}}$ for every $k$. Imposing these conditions and fixing $L(\mathbf n)=\mathbf r$ therefore gives a lower bound on $R_f(\mathbf r)$ whenever $N\ge\deg f$.

:::

::: proof

::: {.step #s1}

Each partial transpose has a one-point interpretation.

::: pf

For $P=|\psi\rangle\langle\psi|$ it projects onto $\bar\psi^{\otimes k}\otimes\psi^{\otimes(N-k)}$. An average of such projectors is positive. In particular, at $k=0$ it is supported on the symmetric subspace and has trace one. These last two linear identities hold also for a proposed list.

:::
:::

::: {.step .qed}

::: pf

For the balanced split put $v=\psi^{\otimes j}$ in normalised occupations. The entries of $\bar v\otimes v$ form a basis, since $K\mapsto v^\dagger K v$ is a bijection from $(j+1)$-square matrices to degree-$j$ functions ([fd-fock]{.node}, Statement 1). Thus $h=A(\bar v\otimes v)$ for a fixed invertible $A$. Take outer products and apply $L$ to obtain $M_j(L)=A\Gamma_{2j}^{T_{[j]}}A^\dagger$ ([rb-beyond]{.node}, Statement 2). The same bijection at $N$ makes $L$ and the Hermitian trace-one $\Gamma_N$ equivalent data. Minimising $L(f)$ over a set containing every preparation gives the bound.

:::
:::
:::

## The two- and three-copy matrices

Use the normalised occupation (Dicke) basis, ordered by the number of ones. It records each symmetric tensor once. In particular the untransposed cubic needs four rows instead of eight. For a split use the two occupation counts $(i,j)$, first count slowest. Set $w=x-iy$ and $m_{kh}=L(w^k z^h)$. This $w$ is the transverse sphere coordinate. On the rebit we will use $e^{i\theta}=z+ix$. For Cartesian input the conversion is
$$
m_{kh}=\sum_{\ell=0}^k {k\choose\ell}(-i)^\ell L(x^{k-\ell}y^\ell z^h),\qquad m_{00}=1 .
$$
These moments and their conjugates suffice because $w\bar w=1-z^2$. For example $m_{11}=L(xz)-iL(yz)$. A bar over a matrix entry denotes complex conjugation.

**Two copies.** The six distinct entries $g_1,\ldots,g_6$ before occupation factors are
$$
\begin{aligned}
 g_1&=1+2m_{01}+m_{02}, & g_2&=m_{10}+m_{11}, & g_3&=m_{20},\\
 g_4&=1-m_{02}, & g_5&=m_{10}-m_{11}, & g_6&=1-2m_{01}+m_{02}.
\end{aligned}
$$
With $D_2=\operatorname{diag}(1,\sqrt2,1)$ the two matrices are
$$
4\Gamma_2=D_2
\begin{pmatrix} g_1&g_2&g_3\\ \bar g_2&g_4&g_5\\ \bar g_3&\bar g_5&g_6 \end{pmatrix}D_2 .
$$
$$
4\Gamma_2^{T_{[1]}}=
\begin{pmatrix}
 g_1&g_2&\bar g_2&g_4\\
 \bar g_2&g_4&\bar g_3&\bar g_5\\
 g_2&g_3&g_4&g_5\\
 g_4&g_5&\bar g_5&g_6
\end{pmatrix}.
$$

**Three copies.** In the following two matrices $g_1,\ldots,g_{10}$ stand for the ten entries
$$
\begin{aligned}
 g_1&=1+3m_{01}+3m_{02}+m_{03}, & g_2&=m_{10}+2m_{11}+m_{12},\\
 g_3&=m_{20}+m_{21}, & g_4&=m_{30},\\
 g_5&=1+m_{01}-m_{02}-m_{03}, & g_6&=m_{10}-m_{12},\\
 g_7&=m_{20}-m_{21}, & g_8&=1-m_{01}-m_{02}+m_{03},\\
 g_9&=m_{10}-2m_{11}+m_{12}, & g_{10}&=1-3m_{01}+3m_{02}-m_{03}.
\end{aligned}
$$
Put $D_3=\operatorname{diag}(1,\sqrt3,\sqrt3,1)$ and $D_{1,2}=\operatorname{diag}(1,\sqrt2,1,1,\sqrt2,1)$. The diagonal factors multiply on both sides.
$$
8\Gamma_3=D_3
\begin{pmatrix}
 g_1&g_2&g_3&g_4\\
 \bar g_2&g_5&g_6&g_7\\
 \bar g_3&\bar g_6&g_8&g_9\\
 \bar g_4&\bar g_7&\bar g_9&g_{10}
\end{pmatrix}D_3 .
$$
$$
8\Gamma_3^{T_{[1]}}=D_{1,2}
\begin{pmatrix}
 g_1&g_2&g_3&\bar g_2&g_5&g_6\\
 \bar g_2&g_5&g_6&\bar g_3&\bar g_6&g_8\\
 \bar g_3&\bar g_6&g_8&\bar g_4&\bar g_7&\bar g_9\\
 g_2&g_3&g_4&g_5&g_6&g_7\\
 g_5&g_6&g_7&\bar g_6&g_8&g_9\\
 \bar g_6&g_8&g_9&\bar g_7&\bar g_9&g_{10}
\end{pmatrix}D_{1,2}.
$$

To reconstruct an entry, call $H_{st}$ the matrix element of $\Gamma_N$ between two *words* (computational basis strings of length $N$) with $s,t$ ones. For $s\le t$ it is $2^{-N}L((1+z)^{N-t}(1-z)^s w^{t-s})$ since $2P_{01}=w$. Hermitian symmetry gives the other half. The occupation matrix element is $\sqrt{\binom Ns\binom Nt}\,H_{st}$. Write $d_{ij}=\sqrt{\binom ki\binom{N-k}j}$. On a $k\,|\,N-k$ split transposition exchanges the two first-block word indices, giving
$$
[\Gamma_N^{T_{[k]}}]_{(i,j),(s,t)}
      =d_{ij}d_{st}\,H_{s+j,i+t}.
$$
This explains both the repeated entries and the square roots in the displays.

::: {.statement title="2. The tests recognise every list through degree three"}

Under [H1]{.usehyp}, a degree-one list is possible exactly when $|\mathbf r|\le1$. At degree two $M_1(L)\succeq0$ suffices by itself. At degree three the two displayed tests $\Gamma_3\succeq0$ and $\Gamma_3^{T_{[1]}}\succeq0$ are together necessary and sufficient. In each case minimising $L(f)$ with the given mean gives the true roof for every cost of that degree or lower.

:::

::: proof

::: {.step #p2-s1}

At degree two all that must be placed on the sphere is the covariance.

::: pf

An average of unit vectors lies in the ball, and any point of the ball is a mixture of the ends of a diameter. At degree two choose $h=(1,x,y,z)^\mathsf T$, write $C_{ab}=L(n_an_b)$, and complete the square in the quadratic form of
$$
M_1(L)=\begin{pmatrix}
1&r_x&r_y&r_z\\ r_x&C_{xx}&C_{xy}&C_{xz}\\
r_y&C_{xy}&C_{yy}&C_{yz}\\ r_z&C_{xz}&C_{yz}&C_{zz}
\end{pmatrix}.
$$
The condition is $C-\mathbf r\mathbf r^\mathsf T\succeq0$. Its trace is $1-|\mathbf r|^2$. A chord through $\mathbf r$ in any direction realises the whole trace as variance in that direction. Mixing such chords along the eigenvectors realises every allowed covariance ([rb-beyond]{.node}, Statement 1). At $|\mathbf r|=1$ the covariance vanishes and the point mass suffices. Statement 1 here identifies this test with the two-copy partial transpose.

:::
:::

::: {.step #p2-s2}

At degree three a product across one split already puts all three bosons in one spinor.

::: pf

The first qubit and the symmetric last pair have dimensions two and three. Horodecki, Horodecki and Horodecki (1996), Theorem 3 and the remark following its proof, give a mixture of pure products across this split from the two positivity tests. Each product lies in the totally symmetric support, since its squared projection on the complement has zero average with positive weights. Its first marginal is pure, so symmetry gives that same pure marginal on every slot. A vector with these marginals belongs to the tensor product of their one-dimensional supports. It is $\psi^{\otimes3}$ up to phase.

:::
:::

::: {.step .qed}

::: pf

The products therefore give a sphere law with the specified $\Gamma_3$, hence the specified $L$ by the bijection in Statement 1. This is the $N=3$ case of Eckert et al., Theorem 6.2, and [rb-beyond]{.node}, Statement 3. Necessity follows from Statement 1 here. Since every feasible list is realised, minimising a linear cost in the list gives the roof.

:::
:::
:::

## The four-copy list that asks too much of a latitude

::: {.statement title="3. The first failure by degree, with the size of the roof gap"}

Put $a=(1+z)/2$, $b=(1-z)/2$, $d=b-3a/7$ and $c=\sqrt{5/21}$. The quartic of [rb-beyond]{.node}, Statement 3, in Cartesian coordinates is
$$
 f=a^2d^2+c^2ab^3+\tfrac c4 d(x^3-3xy^2)+(1-5ab)^2 .
$$
At $\mathbf r=0$ its four-boson minimum with all cuts positive is exactly zero. The true centre roof is in the interval
$$
       0.000511033172003\ \le R_f(\mathbf 0)\le\ 0.000511033172006 .
$$
The endpoints round outwards from rational certificates in `runs/qubit/qb-moments/exact.json`. Four is the least degree at which this family of tests at the cost's own degree can err.

:::

::: proof

::: {.step #p3-s1}

The proposed list passes the matrix tests.

::: pf

Let $v=4\sqrt{105}/175$. In each row read $m_{k0},m_{k1},\ldots,m_{k,4-k}$ from left to right. These and their conjugates specify the entire list.

| $k$ | Moments $L(w^k z^h)$ |
|---|---|
| $0$ | $1,\ 0,\ 1/5,\ 0,\ 1/25$ |
| $1$ | $0,\ 0,\ 0,\ 0$ |
| $2$ | $0,\ 0,\ 0$ |
| $3$ | $-v,\ v$ |
| $4$ | $0$ |

In the word coordinates above, $50H$ has diagonal $(7,3,2,3,7)$ and only the extra pair $50H_{14}=50H_{41}=-\sqrt{15/7}$. Multiplying by the occupation factors gives the state of Tura et al. (2018), Example E.1, Eq. (105). In particular $L(\mathbf n)=0$. At cuts $k=0,1,2$ remove the positive factors $d_{ij}$ and write $B_k[(i,j),(s,t)]=H_{s+j,i+t}$. The three matrices are positive and have ranks $5,7,8$ ([rb-beyond]{.node}, Statement 3, step $\langle1\rangle2$). The exact checker also expands $\det(\lambda I+B_k)$ for each cut. All its coefficients are nonnegative, so it has no positive real root, excluding a negative eigenvalue. Complementary cuts are related by full transposition and permutation.

:::
:::

::: {.step #p3-s2}

No distribution on these latitudes can have this list.

::: pf

The first row gives $L((z^2-1/5)^2)=0$. Every atom would have to be on the northern or southern latitude $z=\pm1/\sqrt5$, with half the mass on each since $L(z)=0$. The southern conditional average of $w^3$ would then be $L(w^3)-\sqrt5 L(zw^3)=-v(1+\sqrt5)$. But $|w|=\sqrt{4/5}$ on both latitudes and $v(1+\sqrt5)>(4/5)^{3/2}$. The purported average is larger in modulus than every value it averages.

:::
:::

::: {.step #p3-s3}

The list gives this particular cost the lowest possible relaxed value.

::: pf

Use the spinor $(1,t)/\sqrt{1+u}$ with $u=|t|^2$. The omitted south pole is obtained at infinity. Direct substitution into the Cartesian formula gives
$$
f=\frac{|u-3/7+c\,t^3|^2+(1-3u+u^2)^2}{(1+u)^4}.
$$
For cut $k$, the word-coordinate ray has components $\bar t^i t^j/(1+u)^2$. Take the coefficient columns of $u-3/7+c\,t^3$ on cut one and $1-3u+u^2$ on cut two in these monomials. They are real, and the two terms in $L(f)$ are their quadratic forms in $B_1,B_2$. This identity holds for all lists by linearity of the polynomial identity on rays. Each form is nonnegative on a feasible list, and multiplication by the matrices of step 1 sends both columns to zero. Thus $L(f)=0$ for this list and the minimum is zero.

:::
:::

::: {.step #p3-s4}

An affine lower bound and six explicit sphere points enclose the true roof.

::: pf

The cost is unchanged by turning $t$ through a third of a turn. Averaging the three rotations gives a distribution of cost $f$ and mean $(0,0,z)$. At fixed $|t|$ the only phase-dependent term in the numerator is a real multiple of $\cos(3\arg t)$, so an endpoint $+1$ or $-1$ gives its minimum. Both are represented on the real meridian by $s=c\,t$ taking either sign. Set
$$
 u=21s^2/5,\qquad Z(s)=\frac{1-u}{1+u},\qquad
 F(s)=\frac{[u(1+s)-3/7]^2+(1-3u+u^2)^2}{(1+u)^4}.
$$
A line below both meridian branches is therefore a plane below the cost everywhere. Use the exact decimals $\alpha=0.000511033172003$ and $\beta=0.000947845544494$. Multiply $F(s)-\alpha-\beta Z(s)$ by $(1+u)^4$. This rational degree-eight polynomial is positive at zero and has positive leading coefficient. Its Sturm sequence has 4 sign changes at each of $-\infty$ and $+\infty$. By Sturm's theorem the difference of these two counts is the number of distinct real roots, so there is none. The leading coefficient also checks the omitted pole after division by $(1+u)^4$. Integrating the plane proves the lower endpoint.

For the upper endpoint take $s_+=0.296247504701456$ and $s_-=-0.790070000415176$. Their heights $Z_+>0>Z_-$ have opposite signs. On each latitude use the equally weighted three rotations of the corresponding spinor. Give the northern triple total weight $-Z_-/(Z_+-Z_-)$ and the southern triple the rest. The horizontal means cancel within each triple and the chosen weights cancel the vertical mean. Substitution into $F$ gives the rational upper endpoint before rounding. The certificate stores that fraction and the weights.

:::
:::

::: {.step .qed}

::: pf

The two values differ strictly. The list is impossible, by step $\langle1\rangle2$. How far it is from possible, as measured by this cost, is step $\langle1\rangle4$. Any four-copy feasible list restricts to a feasible three-copy list by tracing out one slot, since the partial transpose on a retained slot commutes with that trace. If this cost were of degree at most three, the restriction would realise its value by Statement 2. Thus the cost really has degree four and the failure is minimal by degree. Tura et al. (2012), Theorem 1, also exclude a four-copy example of state rank at most four.

:::
:::
:::

::: remark

**Smallest by degree only.** Statement 3 claims minimality by degree and in no other sense. The number of monomials depends on the coordinates, and the gap itself scales with $f$, so neither is intrinsic. A scale-free size is the gap divided by the range of the cost, here $R_f(\mathbf0)/(\max f-\min f)$. For this cost $\max f=58/49$, at the north pole, and $\min f\approx8.64\times10^{-5}$, so the ratio is about $4.3\times10^{-4}$ (numerical). Whether another quartic has a larger normalised gap is **not decided here**.

:::

## What one more boson buys

::: {.statement title="4. Increasing the number of copies repairs the bound"}

Fix a sphere polynomial $f$ of degree $k$ and a mean $\mathbf r$. At $N\ge\max(1,k)$ let $b_N$ be the minimum with $\Gamma_N\succeq0$, $\Gamma_N^{T_{[q]}}\succeq0$ for $1\le q\le\lfloor N/2\rfloor$, and one-particle mean $\mathbf r$. Then $b_N\le b_{N+1}\le R_f(\mathbf r)$, and some finite $N$ attains the roof for this cost and state. For the quartic in Statement 3 at the centre, $b_4=0$ and $b_5\ge 0.000511023172$.

:::

::: proof

::: {.step #p4-s1}

Forgetting a particle keeps the cost and all the smaller tests.

::: pf

Trace any feasible $(N+1)$-particle state down to $N$. Symmetric support persists, and the trace commutes with transposition of retained slots. The $k$-particle marginal measures $f$ by [bo-lift]{.node}, Statement 1. Thus the trace preserves mean and objective. Conversely every law extends to every $N$ by drawing once and copying the same spinor. Requiring the smaller state to have such a larger positive state with the prescribed partial transposes is the symmetric-extension test.

:::
:::

::: {.step #p4-s2}

For this sphere, eventually even the balanced cut enforces the optimum.

::: pf

By [rb-beyond]{.node}, Statement 5, there is a finite $j$ with $2j\ge k$ at which minimising $L(f)$ over the lists with $L(\mathbf n)=\mathbf r$ and $M_j(L)\succeq0$ already gives $R_f(\mathbf r)$, for a boundary mean too. (Its proof rests on Scheiderer (2006), Corollary 3.4.) By Statement 1 every list feasible at $N=2j$ passes this test, so $b_{2j}\ge R_f(\mathbf r)$. Step 1 gives the reverse inequality. The order $j$ may depend on $f$ and $\mathbf r$.

:::
:::

::: {.step .qed}

::: pf

For $N=5$ the saved rational matrices give a short check independent of the solver. Write the numerator of $f$ in the spinor chart as $p(\bar t,t)$ so the denominator is $(1+u)^4$. Form the coefficient matrix of
$$
 (1+u)p(\bar t,t)-a_5(1+u)^5-\beta_5(1-u)(1+u)^4
$$
in $\bar t^i t^j$. Here $a_5=0.000511023172$ and $\beta_5$ is the saved rational slope. Pairing this matrix with the word matrix $H$ gives $L(f-a_5-\beta_5z)$. The certificate writes the pairing as the sum of three nonnegative traces. For each of cuts one and two, take the rational matrix $Q$ given in `levels.json` (`five_particle_witness`). Its blocks group indices $(i,j)$ by $j-i$ modulo three. Subtract each $Q_{(i,j),(s,t)}$ from coefficient $(s+j,i+t)$, which removes $\operatorname{tr}(QB_k)$ from the pairing. All matrices here are real symmetric, so the same contraction applies to Hermitian lists. The remainder pairs with $H\succeq0$. The checker verifies positive leading principal minors of every block of $Q$ and of the three remaining blocks on indices $i$ modulo three, using exact arithmetic in $\mathbb Q(\sqrt{105})$. Thus $L(f)\ge a_5$ at zero mean, also at all subsequent levels by step 1.

:::
:::
:::

**Results.** Numerical minima are from `runs/qubit/qb-moments/levels.json`. The bounds in the last column were checked independently in exact arithmetic. The ensemble giving Statement 3's upper bound is feasible in every row.

| Copies | Clarabel objective | What exact arithmetic gives |
|---:|---:|---|
| 4 | $-5.52\times10^{-11}$ | $b_4=0$ |
| 5 | $0.0005110336$ | $0.000511023172\le b_5\le 0.000511033172006$ |
| 6 | $0.0005110346$ | the same bounds, by tracing down to five |
| 7 | $0.0005110380$ | the same bounds, by tracing down to five |

The fifth copy closes the gap to within $0.000000010000006$. Clarabel reports `optimal_inaccurate` in the last three rows, and its displayed objectives slightly exceed the feasible ensemble cost. The exact interval describes their precision. The seven-copy value lies about $5\times10^{-9}$ above the certified upper end, so nothing in this column is informative below that size and only the exact column counts. A status `optimal` would not change this: the reviewer's separate formulation returned $0.00051103464$ with that status at six copies, also above the certified upper end (`reviews/qb-moments.md`, minor 5). Whether the fifth copy attains the roof *exactly* is open here.

## On the circle

Restrict the allowed pure points to $y=0$. Fixing only the mean $r_y=0$ still permits points off the circle. Write $\zeta=z+ix=e^{i\theta}$, $c_\ell=L(\zeta^\ell)$ and $m=r_z+ir_x$. In Statement 1 the $N$-copy matrix in the circular occupation basis becomes $D_a\mathbb T_N(c)D_a^\dagger$, with $(\mathbb T_N)_{ij}=c_{j-i}$ and $(D_a)_{ii}=2^{-N/2}\sqrt{\binom Ni}$ ([rb-bosons]{.node}, Statement 1). In the computational basis each real one-point projector equals its transpose on every individual slot. The positive Toeplitz condition is sufficient by [rb-toeplitz]{.node}, Statements 1–2.

Statement 2 is a claim through degree three. On the circle its analogue holds at *every* degree. On lists of circle polynomials $P$ is real symmetric as a matrix of polynomials, so no partial transpose changes $\Gamma_N$, and the one matrix $\mathbb T_N(c)\succeq0$ with $c_1=m$ gives the roof programme. In Statement 3 the same Cartesian cost restricted to $(\sin\theta,0,\cos\theta)$ has its exact roof over real preparations already at $\mathbb T_4\succeq0$, by [rb-toeplitz]{.node}, Statement 3. The impossible list even has $L(y^2)=2/5$, as its $L(w^2)=0$ and $L(z^2)=1/5$ show. In Statement 4 every feasible circle list has a representing law and therefore extensions to every higher order. All those circle bounds equal the first.

## Prior work and checks

Bohnet-Waldraff, Braun and Giraud (2016), Eqs. (7)–(9), identify classical spin states with probability mixtures of coherent states and give their sphere moments. Their Eqs. (14), (25), (33)–(34) relate the Pauli-coordinate matrices to partial transposition on balanced and general splits. The low-dimensional sufficiency theorems are Horodecki et al. (1996), Theorem 3, and Eckert et al. (2002), Theorem 6.2. The four-particle state and rank obstruction are due to Tura et al., as cited in Statement 3. That its list has no representing law is theirs too: they present the state in Example E.1 as PPT-entangled (positive after every partial transposition, yet not a mixture of product states), so it is not a mixture of $\psi^{\otimes4}$. The two-latitude argument of Statement 3, step $\langle1\rangle2$, is our own short proof of this fact, as is the kernel argument of [rb-beyond]{.node}, Statement 3, step $\langle1\rangle3$. Tóth, Moroder and Gühne (2015), Observation 1 and Eqs. (9)–(10), already formulate polynomial roofs by optimising over symmetric separable copies at fixed marginal. These numbered references and Scheiderer's corollary were read in `refs/`.

The same authors' "Entanglement and the truncated moment problem", *Phys. Rev. A* **96**, 032312 (2017), arXiv:1704.02277, states Statements 1 and 2 for separability in the language of moments. Its Sec. IV C finds that positivity of the sphere moment matrix $M_k(y)$ "turns out to be equivalent to the positivity of the partial transpose of $\rho$ with respect to the $k$ first qubits" (Statement 1). Its Sec. V, Theorem 3 and Eq. (39), turn the three-qubit theorem of Eckert et al. into a necessary and sufficient condition for a degree-three moment list to have a representing measure on the unit sphere, a result the authors say "does not appear to have been known previously in the tms literature" (Statement 2). The same section records, citing Tura et al. (2012), that "for four qubits there exist entangled symmetric states with a positive partial transpose", the premise of Statement 3. Its Sec. III C, Theorem 2, and Sec. III D give the hierarchy of moment matrices with flat extensions; Tóth and Gühne, "Entanglement and permutational symmetry", *Phys. Rev. Lett.* **102**, 170503 (2009), arXiv:0812.4453, define the PPT symmetric extension of a symmetric $N$-qubit state in their closing discussion of fully PPT states. Statement 4 is that extension hierarchy with a cost and a fixed mean. Local copies `refs/bohnet-waldraff-2017-truncated-moment-1704.02277` and `refs/toth-2009-permutational-symmetry-0812.4453`. The 2016 paper above is *Phys. Rev. A* **94**, 042343 (2016), arXiv:1606.07635.

The moment-matrix facts on the sphere are therefore in print, for separability. What is added here is to read these tests as the sphere counterpart of the rebit Toeplitz roof, print their entries in the same Bloch moments a preparation measures, and quantify what the first failure costs. The latitude obstruction, centre-roof bracket and five-copy bound concern the particular quartic taken from [rb-beyond]{.node}, Statement 3.

`src/qubit/moments/sphere.py` accepts a Hermitian polynomial representative on normalised occupations, a real mean in the closed ball, and $N$ at least the representative's degree. It also builds $\Gamma_N$ directly from the $m_{kh}$ and rejects an incomplete list. `compute.py` first checks the pure state, centre and interior quadratic cases against [rb-beyond]{.node}, Statement 1. The largest observed absolute error is $1.08\times10^{-8}$ for the requested solver tolerance $10^{-10}$. It then solves the quartic programmes and proposes the rational witnesses. `certificate.py` imports no solver code. It reconstructs the quartic, the impossible list, the rational plane and the two triples, and checks the five-copy matrix inequality. Both scripts give their reproduction commands in their headers. In the same directory, `latitudes.py` draws @fig-required-latitudes from the exact list. `test/qubit/moments/test_moments.py` additionally checks all cuts against explicit tensor products of complex spinors, the sign of $Y$ on a pure cubic, and a cubic with a zero-cost equatorial preparation.

## Proposed dictionary entries

Keep $\Gamma_N$ for the symmetric boson matrix of a list or preparation. Use **$M_j(L)=L(hh^\dagger)$** for the sphere moment matrix in a stated degree-$j$ basis $h$, as in [rb-beyond]{.node}, Statement 2. Its basis-independent positivity condition is $\Gamma_{2j}^{T_{[j]}}\succeq0$. Here $j$ is the degree in each factor of a product, while $N$ counts bosons. For the odd cubic use $\Gamma_3^{T_{[1]}}$ directly.

## Is this the natural form?

Two descriptions earn their place. In occupation coordinates it takes one index swap to write down any partial transpose. In ordinary moments the same failure can be seen on the sphere. All the points would sit on two latitudes, and the southern one would need to carry more third moment than its radius permits.
