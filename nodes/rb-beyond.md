---
id: "rb-beyond"
title: "What generalises"
status: "accepted"
depends: "[rb-toeplitz]{.node} Statements 1–3, [fd-fock]{.node} Statement 1, [rf-ratio]{.node} Statements 1–2 and [rb-bosons]{.node} Statements 1 and 4. Literature inputs are identified by number below."
source: "nodes/rb-beyond.md"
---

Draw a chord through a point inside the Bloch ball. Mixing the pure states at its ends prepares that point. For a quadratic cost the cheapest chord direction works throughout the ball. If two independent directions tie for cheapest, a whole circle of pure states can take part in an optimal mixture (Statement 1).

On the circle one positive Toeplitz matrix recognises the possible moments at every degree. **On the sphere its place is taken by the ensemble's $2j$-boson state, partially transposed on the first $j$ bosons.** This conjugates half the copies of each pure spinor. Choose a real polynomial basis through degree $j$. After a fixed change of basis the matrix entries are the averages of its pairwise products (Statement 2). The tests are exact through degree three (Statements 1–3, using Eckert et al., Theorem 6.2, for cubics). At degree four the four-boson state of Tura et al. passes every partial-transpose test and gives zero for a cost strictly positive on the sphere (Statement 3).

Whether another fixed-size semidefinite programme recognises every sphere moment list through degree four, or through degree five, is open here. From degree six on, Scheiderer's *Spectrahedral shadows*, Corollary 4.24, rules out such a programme. For **each polynomial cost and state**, some finite order does give the sphere roof (Statement 5, from Scheiderer 2006, Corollary 3.4). On any compact set one moment matrix is exact precisely when every nonnegative cost in the span of those products is a sum of squared moduli of linear combinations of the chosen functions (Statement 4). On compact sets cut out by finitely many polynomial inequalities, adding a containing ball gives matrix lower bounds rising to the polynomial roof (Laraki and Lasserre, Theorem 3.2(a)).

## Where the variance can go

::: {.hyp #H1}

A qubit ray is $P=(I+\mathbf n\cdot\boldsymbol\sigma)/2$, with $\boldsymbol\sigma=(X,Y,Z)$ and $|\mathbf n|=1$. An ensemble of the state with Bloch vector $\mathbf r$ is a probability law on this sphere with $\mathbb E\mathbf n=\mathbf r$, $|\mathbf r|\le1$. Its cost is $\mathbb E f(\mathbf n)$, and $R_f(\mathbf r)$ is the least such cost.

:::

::: {.statement title="1. The quadratic roof and every attaining law"}

Under [H1]{.usehyp} take $f(\mathbf n)=a+\mathbf b\cdot\mathbf n+\mathbf n^\mathsf T Q\mathbf n$, where $a,\mathbf b,Q$ are real and $Q$ is symmetric (its symmetric part always suffices). Put $\delta=1-|\mathbf r|^2$. The full set of possible second moments is
$$
 C=\mathbb E(\mathbf n\mathbf n^\mathsf T)
   =\mathbf r\mathbf r^\mathsf T+\delta D,\qquad
 D\succeq0,\quad D=D^\mathsf T,\quad \operatorname{tr}D=1 .
$$
For $\delta>0$ the parameter $D$ is unique for each $C$. At $\delta=0$ the whole parameter set represents the single moment $\mathbf r\mathbf r^\mathsf T$. Write $E$ for the lowest eigenspace of $Q$. Then
$$
 R_f(\mathbf r)=a+\mathbf b\cdot\mathbf r+\mathbf r^\mathsf TQ\mathbf r
                  +\delta\,\lambda_{\min}(Q).
$$
A law of mean $\mathbf r$ attains this value exactly when it gives full mass to $(\mathbf r+E)\cap S^2$.

:::

::: proof

::: {.step #s1}

Every preparation spends the same total variance.

::: pf

The covariance $C-\mathbf r\mathbf r^\mathsf T$ is positive because its quadratic form in a direction $\mathbf v$ is $\mathbb E\big[(\mathbf v\cdot(\mathbf n-\mathbf r))^2\big]$. Its trace is $\mathbb E|\mathbf n-\mathbf r|^2=1-|\mathbf r|^2$. At the boundary this expectation vanishes, forcing $\mathbf n=\mathbf r$ almost surely.

:::
:::

::: {.step #s2}

One chord puts all this variance in any chosen unit direction $\mathbf v$.

::: pf

In the open ball, the intersections are $\mathbf r+t_\pm\mathbf v$, where $t_\pm=-\mathbf r\cdot\mathbf v\pm\sqrt{(\mathbf r\cdot\mathbf v)^2+\delta}$ and $t_-<0<t_+$. Give the minus endpoint weight $t_+/(t_+-t_-)$ and the plus endpoint the remaining weight. Their mean displacement is zero and their mean squared displacement is $-t_-t_+=\delta$. Their covariance is $\delta\,\mathbf v\mathbf v^\mathsf T$. Diagonalise any proposed $D$ and mix the corresponding chords with its eigenvalues as weights. All have the same mean, so their covariances add with exactly those weights. This proves sufficiency.

:::
:::

::: {.step .qed}

::: pf

Write $\lambda=\lambda_{\min}(Q)$. The excess over the displayed roof is exactly $\mathbb E[(\mathbf n-\mathbf r)^\mathsf T(Q-\lambda I)(\mathbf n-\mathbf r)]$. The integrand is nonnegative, with zeros precisely where $\mathbf n-\mathbf r\in E$. Step 2 supplies an attaining chord in any unit direction in $E$. Step 1 covers a pure input. This also proves the full equality criterion.

:::
:::
:::

In the open ball a simple lowest eigenvalue gives a unique two-atom law. A double lowest eigenvalue gives every mean-$\mathbf r$ law on a circle cut from the sphere by the plane $\mathbf r+E$, including many laws with more than two atoms. A scalar $Q$ makes every preparation optimal. Osborne's rank-two $I$-tangle already uses the subtraction of the least eigenvalue and the parallel chord, in Theorem 1 and Eqs. (13), (19)–(20) of the preprint. The covariance description gives all second moments for any quadratic, including all ties.

For the Pauli observable $A=\mathbf h\cdot\boldsymbol\sigma$, the pure-state variance is $|\mathbf h|^2-(\mathbf h\cdot\mathbf n)^2$, so its roof is $|\mathbf h\times\mathbf r|^2$. To check the factor of four in the Fisher information, the rotation generated by $A$ has velocity $\dot{\mathbf r}=2\mathbf h\times\mathbf r$. Since this velocity is perpendicular to $\mathbf r$, $L=\dot{\mathbf r}\cdot\boldsymbol\sigma$ solves $(\rho L+L\rho)/2=\dot\rho$. Thus $F_Q=\operatorname{tr}(\rho L^2)=|\dot{\mathbf r}|^2=4|\mathbf h\times\mathbf r|^2$, as in [rf-ratio]{.node}, Statement 2 (the general roof formula is Statement 1).

**Back on the circle.** Use coordinates $(z,x)$ and $w=z+ix$. For $\mathbf r=(\operatorname{Re}m,\operatorname{Im}m)$ the same chord proof works in the plane. Since $c_2=\mathbb E w^2$, applying the quadratic form $(z+ix)^2$ to the second moment gives
$$
 c_2=m^2+(1-|m|^2)\gamma_2,\qquad
 \gamma_2=D_{zz}-D_{xx}+2iD_{zx}.
$$
Every $|\gamma_2|\le1$ occurs. The two eigenvalues of the real trace-one matrix reconstructed from $\gamma_2$ are $(1\pm|\gamma_2|)/2$. The boundary of this parameter disc consists of the individual chord directions. At a pure input $c_2=m^2$ for every parameter.

## The matrix that takes the place of Toeplitz

On the rim, write down $1,\bar w,\ldots,\bar w^k$ as a column $h$. The average outer product $hh^\dagger$ has entry $c_{l-j}$ in row $j$, column $l$. A function on the sphere needs two coordinates even locally. The convenient list now comes from writing out a pure-state projector.

::: {.hyp #H2}

Degree on the sphere means total degree in the three real Bloch coordinates, with polynomials identified if they agree on the sphere. Equivalently it counts factors of the entries of $P$, since those entries and the coordinates are affine functions of one another. A proposed list through degree $N$ is a linear rule $L$ on these restricted polynomials, with $L(1)=1$ and $L(\bar p)=\overline{L(p)}$. Write $\Gamma_N=L(P^{\otimes N})$ entry by entry. It has trace one and support in the symmetric subspace. By [fd-fock]{.node}, Statement 1, $K\mapsto\operatorname{Tr}(K P^{\otimes N})$ is a bijection onto functions of degree at most $N$. Thus $\Gamma_N$ and $L$ determine one another even before a measure has been found.

:::

::: {.statement title="2. The balanced partial transpose is the sphere moment matrix"}

For an integer $j\ge1$ let $h$ be a column consisting of any basis of the complex sphere functions of degree at most $j$. Under [H2]{.usehyp} with $N=2j$ there is an invertible, state-independent matrix $A$ such that
$$
 M_j(L):=L(hh^\dagger)=A\,\Gamma_{2j}^{T_{1\ldots j}} A^\dagger .
$$
Here the partial transpose transposes only the first $j$ tensor factors in the computational basis. Its matrix on the right is written in the product of the two symmetric occupation bases, of dimension $(j+1)^2$ in total. For a law, both $\Gamma_{2j}$ and $\Gamma_{2j}^{T_{1\ldots j}}$ are positive. Positivity of $M_j$ tests the second of these two conditions. Other cuts can be tested too.

:::

::: proof

::: {.step #p2-s1}

Write the projector in a basis in which its entries are the functions we want.

::: pf

For $P=|\psi\rangle\langle\psi|$ with unit spinor $\psi=(\psi_0,\psi_1)$ let $v=\psi^{\otimes j}$. Its occupation coordinate $v_s=\sqrt{\binom js}\psi_0^{j-s}\psi_1^s$ counts strings with $s$ ones. Put $g_{st}=\bar v_s v_t$. Then $\sum K_{st}g_{st}=v^\dagger K v$. By the bijection in [fd-fock]{.node}, Statement 1, these $(j+1)^2$ entries form a basis, so $h=Ag$ for a fixed invertible $A$. The complex conjugate in the first factor is the bra copy (the antiparticle in the doubled Fock notation). The two copies have opposite phases, which cancel.

:::
:::

::: {.step .qed}

::: pf

For one ray the partial transpose of $P^{\otimes 2j}$ is the projector onto $\bar v\otimes v=g$. The occupation basis vectors are real, so taking the partial transpose before or after their embedding gives the same supported block. Multiplying $h=Ag$ by its adjoint and applying $L$ proves the identity by linearity. For a measure both matrices are averages of positive rank-one matrices. The same one-ray argument proves necessity on every cut. A different choice of $h$ gives a congruence, which preserves positivity. Bohnet-Waldraff, Braun and Giraud give the redundant Pauli-coordinate version in Eqs. (14), (25), and the all-cuts version in Eqs. (33)–(34).

:::
:::
:::

**The smallest sphere matrix.** With $j=1$ and $h=(1,n_x,n_y,n_z)^\mathsf T$, $M_1$ has first row $(1,\mathbf r^\mathsf T)$, first column its transpose, and lower block $C$. Positivity means $C-\mathbf r\mathbf r^\mathsf T\succeq0$ by completing the square. The sphere equation gives $\operatorname{tr}C=1$. Statement 1 therefore makes this single moment matrix exact at degree two. For the rebit, [rb-toeplitz]{.node}, Statements 1–3, give an exact matrix at *every* degree, also visible directly in the condensate basis in [rb-bosons]{.node}, Statement 1.

## The first impossible sphere moments

::: {.statement title="3. Three copies suffice for cubics. Four copies can give a false quartic roof"}

For degree three, $\Gamma_3\succeq0$ and $\Gamma_3^{T_1}\succeq0$ exactly characterise sphere moment lists under [H2]{.usehyp}. For degree four, even the simultaneous conditions $\Gamma_4\succeq0$, $\Gamma_4^{T_1}\succeq0$ and $\Gamma_4^{T_{12}}\succeq0$ can admit an impossible list. This gives a strict error for a quartic roof at the centre of the ball.

:::

::: proof

::: {.step #p3-s1}

A symmetric three-qubit state passing the one-against-two test is a mixture of condensates.

::: pf

This is Eckert, Schliemann, Bruß and Lewenstein, Theorem 6.2, at $N=3$ with no additional rank hypothesis. To see the three-copy argument directly, group the last two qubits. Their symmetric subspace has dimension three, so the state lives on a $2\otimes3$ system. By M., P. and R. Horodecki (1996), Theorem 3 and the remark following its proof, a positive partial transpose (PPT) on the first factor makes this state a mixture of pure product vectors across the cut. Each product vector lies in the totally symmetric support because the mean squared projection onto its complement is zero. Its first marginal is pure. By symmetry all three marginals are that same pure state, so the vector is $\psi^{\otimes3}$ up to phase. The weights thus give the required sphere law. Necessity follows ray by ray. Degree one is just the Bloch ball, and Statement 1 covers degree two.

:::
:::

::: {.step #p3-s2}

An explicit four-copy list passes both inequivalent cuts.

::: pf

Take the state $G$ of Tura, Aloy, Quesada, Lewenstein and Sanpera (2018), Example E.1, Eq. (105). In the normalised occupation basis $s=0,\ldots,4$, $50G$ has diagonal $(7,12,12,12,7)$ and its only off-diagonal entries are $(1,4)$ and $(4,1)$, both $-2\sqrt{15/7}$. Its one-body mean is zero by the reflected diagonal and vanishing nearest off-diagonals.

Here are small determinants for checking positivity. Divide entry $(s,t)$ of $50G$ by $\sqrt{\binom4s\binom4t}$ to get $H$. Its diagonal is $(7,3,2,3,7)$ and its two off-diagonals are $-\sqrt{15/7}$. On a $k\,|\,4-k$ cut, label rows by $(i,j)$, $0\le i\le k$, $0\le j\le4-k$. After partial transpose and positive diagonal rescaling, entry $(i,j),(s,t)$ is
$$
 B_k[(i,j),(s,t)]=H_{s+j,i+t}.
$$
Indeed, the normalised occupation with $i+j$ ones has amplitude $\sqrt{\binom ki\binom{4-k}j/\binom4{i+j}}$ on the two block occupations. Transposing the first block exchanges $i$ and $s$. The remaining row and column factors are positive.

For $k=0$ the only coupled block has leading minors $3,132/7$ and all singletons are positive. For $k=1$ the three blocks have successive leading minors $(7,5,0)$, $(3,5)$ and $(2,5,75/7)$. For $k=2$ these lists are $(7,5,0)$, $(3,5,25/7)$ and $(2,27/7,25/7)$. For reproducibility, numbering pairs lexicographically from zero, the block orders are $(0,5,3),(1,6),(2,7,4)$ at $k=1$ and $(0,4,8),(1,5,6),(2,7,3)$ at $k=2$. Positive leading minors through the next-to-last pivot and a final nonnegative pivot give positivity by elimination. The three ranks are $5,7,8$. The other cuts agree by permutation or full transposition. The 2012 construction of Tura et al. uses numerical steps following Eq. (8). Their Theorem 1 also excludes any such entangled four-copy example of state rank at most four.

:::
:::

::: {.step #p3-s3}

The two kernels require incompatible places for a sphere atom.

::: pf

For $\psi=(1,t)/\sqrt{1+|t|^2}$ put $u=|t|^2$. After the same rescalings the partially conjugated ray has coordinates $\bar t^i t^j/(1+u)^2$. A kernel vector of $B_k$ must annihilate this column almost surely in any representing law because the integral of the squared overlap is zero. Multiplying by the explicit blocks in Step 2 gives the two kernel overlaps, up to their common denominator $(1+u)^2$,
$$
 p_1=u-3/7+(\sqrt{105}/21)t^3,\qquad p_2=1-3u+u^2 .
$$
The second overlap at the omitted pole $t=\infty$ is $1$ after normalisation. At a finite common zero, taking absolute squares of the first equation requires $3(7u-3)^2-35u^3=0$. Reducing this polynomial modulo $u^2-3u+1$ leaves $35u-15$. Its root $3/7$ does not solve the quadratic. Hence there is no possible atom.

:::
:::

::: {.step .qed}

::: pf

For a concrete cost take $f=(|p_1|^2+p_2^2)/(1+u)^4$, extended to the omitted pole by continuity. Each summand is the squared overlap of a vector with $\bar\psi^{\otimes k}\otimes\psi^{\otimes(4-k)}$ after fixed basis scalings, hence a polynomial of degree at most four in $P$. The phase of $\psi$ drops out of each square. Step 3 makes $f$ strictly positive on the compact sphere. Step 2 gives a feasible PPT list at $\mathbf r=0$ assigning $f$ value zero, since both overlaps are in the corresponding kernels. Every feasible all-cuts list assigns each square a nonnegative value. Thus the relaxed minimum is zero while the true roof is at least $\min_{S^2} f>0$. This also establishes that the cost really needs degree four. Its value at degree three would be determined by the marginal, which passes the exact cubic test.

:::
:::
:::

## What survives on a compact set

::: {.hyp #H3}

Let $K$ be a nonempty compact subset of a real Euclidean space. Work with functions restricted to $K$, so every polynomial identity on $K$ is already imposed. Take a finite column $h$ of independent continuous complex functions whose span contains $1$. Let $U$ be the real span of the real and imaginary parts of the products $h_s\bar h_t$. The cost and the coordinates whose means are prescribed must belong to $U$ for this choice of truncation. Extend a real rule $L$ on $U$ complex linearly.

:::

::: {.statement title="4. When one moment matrix recognises every law"}

Under [H3]{.usehyp}, every rule of mass $L(1)=1$ passing $L(hh^\dagger)\succeq0$ has a representing probability law if and only if every $p\in U$ nonnegative on $K$ is a sum of squared moduli of linear combinations of the entries of $h$, as functions on $K$.

:::

::: proof

::: {.step #p4-s1}

A list is possible exactly when it assigns a nonnegative average to every nonnegative function in $U$.

::: pf

View evaluations at points of $K$ as vectors in $U^*$. Their convex hull is compact in finite dimension and consists of finite probability averages. If a normalised rule $L$ lies outside the hull, take the hull point nearest to $L$. The plane through that point perpendicular to the segment from $L$ puts the whole hull on the far side, by [rb-toeplitz]{.node}, Statement 2, step $\langle1\rangle3$. Its normal gives a $p\in U$ with $L(p)<\min_K p$. An integral cannot satisfy this inequality. Subtracting the constant $\min_K p$ supplies a nonnegative function to which the outside rule assigns a negative value.

:::
:::

::: {.step #p4-s2}

The matrix tests exactly a closed cone of squares.

::: pf

Any finite sum of these squares has the form $h^\dagger B h$ for a positive Hermitian $B$, and diagonalising $B$ gives the converse. Its $L$-value is $\operatorname{Tr}(B L(hh^\dagger))$. To see closedness, choose a probability law $\nu$ on finitely many points for which $J=\int hh^\dagger d\nu$ is positive definite. Such points exist because the evaluation columns span the basis dimension by independence. For a convergent sequence $h^\dagger B_i h$, its $\nu$-averages are bounded, so $\lambda_{\min}(J)\operatorname{Tr}B_i\le\operatorname{Tr}(B_iJ)$ bounds the positive matrices. A subsequence converges to a positive Gram matrix for the limit.

:::
:::

::: {.step .qed}

::: pf

If squares exhaust all nonnegative functions, the two steps give sufficiency. Otherwise separate a nonnegative $p$ outside the closed cone of squares. The separating rule is nonnegative on squares and negative on $p$. Its mass is nonnegative since $1$ is a square. Add a sufficiently small positive multiple of evaluation at any point and normalise to get a mass-one rule with the same strict violation. Step 1 rules out a measure.

:::
:::
:::

On the circle, $h=(1,\bar w,\dots,\bar w^k)$ produces all frequencies through $k$ in its products, and [rb-toeplitz]{.node}, Statement 1, factors every nonnegative cost in that space. On a set specified also by inequalities $g\ge0$, true laws satisfy the extra tests $L(g\,hh^\dagger)\succeq0$ whenever these products are retained. Even on $[-1,1]$, the list $L(1)=1,L(x)=0,L(x^2)=2$ passes the ordinary matrix test on $(1,x)$. It gives $L(1-x^2)=-1$. Blekherman, Smith and Velasco give the projective counterpart of this duality in Remark 4.7 and the classification for quadratic costs on a real projective variety in Theorem 1.1.

**Hilbert's degree count.** For homogeneous polynomials (forms) of even degree $2k$ on the whole real space, equality between nonnegativity and sums of squares of degree-$k$ forms holds in the binary case, the quadratic case, and the ternary quartic case (also trivially in one variable). This is Hilbert's 1888 classification as recovered by Blekherman, Smith and Velasco, Theorem 1.1 and Example 5.5. For ordinary polynomials homogenisation adds one variable, so the corresponding exceptional quartics are *bivariate*. A general function of degree four **on** the two-sphere can contain odd and lower terms. Hilbert's ternary quartic theorem applies to homogeneous even quartics and does not give a four-copy sphere test.

The first ternary obstruction is Motzkin's sextic $x^4y^2+x^2y^4+z^6-3x^2y^2z^2$. Setting $z=1$ gives the affine polynomial in Scheiderer's survey, Remark 1.1.2(1). The arithmetic–geometric mean inequality on the first three terms proves nonnegativity. If it were a sum of squared cubics, setting $y=0,z=1$ would give a sum of squares identically one in $x$, so each summand before squaring would be constant there. Applying the same argument with $x=0$ leaves only the cubic monomials $x^2y,xy^2,xyz,z^3$. Their squares can give $x^2y^2z^2$ only with a nonnegative coefficient. The example concerns polynomial identities on the **whole space**.

## How adding more moments repairs the sphere test

::: {.statement title="5. A finite certificate for each polynomial roof value on the sphere"}

Fix a real sphere polynomial $f$ and a particular state $\mathbf r$ under [H1]{.usehyp}. At some finite order $j$ with $2j\ge\deg f$, minimising $L(f)$ over the lists of [H2]{.usehyp} with $L(\mathbf n)=\mathbf r$ and $M_j(L)\succeq0$ gives $R_f(\mathbf r)$. Imposing positivity of $\Gamma_{2j}$ and all its partial transposes at this order also gives the roof.

:::

::: proof

::: {.step #p5-s1}

There is an affine function $\ell$ below $f$ on the sphere with $\ell(\mathbf r)=R_f(\mathbf r)$.

::: pf

The convex hull of $(\mathbf n,f(\mathbf n))$ is compact. Its lowest point above $\mathbf r$ gives the roof and a finite optimal mixture. At an interior $\mathbf r$ the closed region on or above the roof has a supporting plane at that point. The normal has a nonzero vertical component because $\mathbf r$ is interior. The plane is therefore the graph of an affine $\ell\le R_f$ on the whole closed ball. At each pure point the point mass is the only law, so $R_f=f$ there and the plane lies below $f$ on the sphere.

For a boundary state $|\mathbf r|=1$, construct the touching plane directly. Choose a polynomial representative $F$ of $f$ and let $B$ bound the operator norm of its Hessian on the ball. Taylor's inequality gives
$$
 \ell(\mathbf n)=F(\mathbf r)+\nabla F(\mathbf r)\cdot(\mathbf n-\mathbf r)
                     -B(1-\mathbf r\cdot\mathbf n),
$$
as an affine lower bound on $f(\mathbf n)$, since $|\mathbf n-\mathbf r|^2=2(1-\mathbf r\cdot\mathbf n)$ for unit $\mathbf n$. It attains $f(\mathbf r)=R_f(\mathbf r)$.

:::
:::

::: {.step #p5-s2}

The nonnegative gap has a finite sum of squares on the sphere.

::: pf

Scheiderer (2006), Corollary 3.4, applies to a nonsingular affine real algebraic surface whose real points are compact. The equation $n_x^2+n_y^2+n_z^2=1$ defines such a surface (its gradient cannot vanish there, even over the complex numbers). Thus $f-\ell=\sum_i q_i^2$ in its coordinate ring, meaning equality of polynomial functions on the sphere. Pick $j$ at least as large as the degrees of these finitely many $q_i$, and large enough for $f$ itself to be retained through degree $2j$.

:::
:::

::: {.step .qed}

::: pf

Every feasible rule has $L(q_i^2)\ge0$, so $L(f)\ge L(\ell)=\ell(\mathbf r)$. An optimal measure gives a feasible rule attaining equality, even with every extra partial-transpose constraint. The order can depend on the gap $f-\ell$, hence on the cost and state.

:::
:::
:::

**What converges.** Tóth, Moroder and Gühne, Observation 1 and Eqs. (9)–(10), minimise a polynomial cost exactly over fully separable symmetric copies with prescribed first marginal and relax the separability constraint to get lower bounds. Seeking a symmetric extension means prescribing a larger state that gives the candidate back on tracing out the extra particles. Genuine condensate mixtures extend to every order and partial traces preserve the applicable PPT tests, so these lower bounds increase. Doherty, Parrilo and Spedalieri, Theorem 1, prove completeness for *bipartite* symmetric extensions of one party to all orders. To apply it here, regard one qubit as that party and the other $N-1$ qubits as the second party. A totally symmetric extension supplies the required one-party extensions. In the limit separability across that cut and total symmetric support force a mixture of $\psi^{\otimes N}$, by the pure-marginal argument of Statement 3. For optimised values, compactness of the nested sets of extendible $N$-copy marginals gives the limit optimum. Statement 5 supplies the stronger pointwise finite certificate specifically on the sphere. The untransposed boson programme alone can have a strict gap at every finite order even for $n_z^2$ at the centre, as in [rb-bosons]{.node}, Statement 4.

**The same facts for separability.** Bohnet-Waldraff, Braun and Giraud, "Partial transpose criteria for symmetric states", *Phys. Rev. A* **94**, 042343 (2016), arXiv:1606.07635, Eqs. (14) and (25), write the balanced partial transpose in Pauli coordinates. Their "Entanglement and the truncated moment problem", *Phys. Rev. A* **96**, 032312 (2017), arXiv:1704.02277, Sec. IV C, identify it with the moment matrix $M_k(y)$ of the sphere (Statement 2); Sec. V, Theorem 3 and Eq. (39), restate the three-qubit case (Eckert et al., Theorem 6.2) as a necessary and sufficient condition for a degree-three moment list on the unit sphere, a result that "does not appear to have been known previously in the tms literature" (Statement 3, degree three); the same section notes that "for four qubits there exist entangled symmetric states with a positive partial transpose", citing Tura et al. (2012). Their Sec. III C, Theorem 2, and Sec. III D give the hierarchy of moment matrices with flat extensions, and Tóth and Gühne, "Entanglement and permutational symmetry", *Phys. Rev. Lett.* **102**, 170503 (2009), arXiv:0812.4453, define the PPT symmetric extension of a symmetric $N$-qubit state (in their closing discussion of fully PPT states). All of these concern separability and carry no cost. What this node adds is their use for a roof: the quadratic roof of Statement 1, the quartic cost of Statement 3 and the finite order of Statement 5 for one cost and one mean. Local copies `refs/bohnet-waldraff-2016-partial-transpose-1606.07635`, `refs/bohnet-waldraff-2017-truncated-moment-1704.02277`, `refs/toth-2009-permutational-symmetry-0812.4453`.

**No single matrix size from degree six on.** A finite semidefinite representation describes the allowed lists $x$ by one condition. There must exist extra variables $y$ for which a fixed-size matrix $A(x,y)$, affine in $x$ and $y$, is positive semidefinite. Several matrix conditions fit as blocks of one matrix. Forgetting some coordinates of $x$ still gives a representation of this kind, because those coordinates can join $y$.

Now drop the third coordinate of each sphere point. The image is the entire closed disc, so keeping only moments in the first two coordinates gives exactly the disc's moment lists. Scheiderer's *Spectrahedral shadows*, Corollary 4.24, says that all disc moments through degree six have no finite semidefinite representation. Any such representation of the sphere moments through degree six or higher would give one for those disc moments by forgetting coordinates. At degrees four and five the existence of another finite programme for the whole sphere moment body remains open here. Statement 3 rules out the four-copy PPT test at degree four.

**Other compact sets.** Suppose a compact set $K$ is cut out by finitely many polynomial inequalities $g_i(x)\ge0$. For a rational cost $p/q$ with $q>0$ on $K$, Laraki and Lasserre (2008), Theorem 2.2, express its convex envelope as the least average cost over measures with the prescribed mean. Their Assumption 3.1 asks for a polynomial $u=s_0+\sum_i s_i g_i$, with each $s_i$ a sum of squares, for which $\{x:u(x)\ge0\}$ is compact. Add $R^2-|x|^2\ge0$ for a ball containing $K$ and $u$ can be that very polynomial. Theorem 3.2(a) then gives increasing semidefinite lower bounds converging to the envelope at each mean. Corollary 3.3 gives uniform convergence on compact subsets where the envelope is continuous.

Scheiderer (2000), Proposition 6.1, gives a limit to the squares argument. Start with a set defined by polynomial equations and impose finitely many inequalities $g_i\ge0$ on it. If the set left over has real dimension at least three, sums of squares times products of distinct $g_i$ **always omit some polynomial** nonnegative on the whole set defined by the equations. This remains true with squares of arbitrarily high degree. For example, a qutrit's pure states are the Hermitian matrices $P$ satisfying $P^2=P$ and $\operatorname{tr}P=1$. These equations suffice, and the set has real dimension four (where the first amplitude is nonzero, its two complex amplitude ratios give local coordinates, and similarly in the other two charts). With no inequalities, the permitted expressions are just sums of squares of polynomial functions on this set. Some nonnegative qutrit polynomial has no such expression at any degree. The proof of Statement 5 therefore stops at the squares step. Whether each qutrit roof value is attained at a finite order is a separate question left open by Proposition 6.1.

## How it was checked

The standalone checker is `test/rebit/rb-beyond/check_rb_beyond.py`. The command in its header prints the maximum errors. Adding `--json` prints the full report. The saved run in `runs/rebit/rb-beyond/check.json` records the seed, revision, tolerances and per-case results. A sphere grid supplies a feasible linear-programming start. A constrained minimiser then varies four free atom positions and weights, with the unit norms and the mean imposed explicitly. The initialisation uses neither eigenvectors nor the closed roof. The cases include a pure state, the centre, a near-pure state, a repeated lowest eigenvalue and a scalar quadratic matrix. Independently, the matrix check measures Cartesian monomials directly on random complex spinors and constructs the partial transpose in the full computational basis, then changes coordinates with compressed Pauli products. The largest absolute roof error over 19 instances was $1.52\times10^{-14}$. The largest entry errors in the moment identity were $2.23\times10^{-16}$ for $j=1$ and $3.33\times10^{-16}$ for $j=2$. The interval obstruction, the polynomial coefficient obstruction and the four-qubit ranks and incompatible kernels are checked in exact arithmetic. The numerical minimisation by itself is not a global certificate. The first independent review reproduced these numbers and both quartic kernel polynomials. This revision is a draft awaiting the second review.

## References fetched

The dated entries under “What generalises” in `refs/NEW-wave04.md` identify each local source, its version, URL and the statement read. Numbering above refers to those copies. For the 2000 paper the complete extracted text of the cached journal PDF was available. For Hilbert 1888 the modern proof and survey were read locally. The original was not read.

## Is this the natural form?

On the sphere each chord puts the available variance in one direction. For a quadratic cost, choosing the cheapest direction settles the roof. For the quartic in Statement 3, each of two averages requires every atom to lie in its own zero set. The zero sets miss each other.

There is a geometric reason the circle goes further. Give each pure point new coordinates by listing its monomials through degree $j$. For every $j$ the circle traces a curve of the least possible algebraic degree in its span. The sphere traces a surface of least degree only at $j=1$, the test for quadratic costs. Here degree counts the intersections left by a general linear equation on a curve, or two on a surface, over the complex numbers and including points at infinity. The least degree is one plus the dimension of the span minus that of the curve or surface. Blekherman, Smith and Velasco, Theorem 1.1 and Remarks 4.6–4.7, identify this least-degree condition with exactness of the moment matrix for costs through degree $2j$. The projective circle and sphere have no real points at infinity, so their real points are exactly the pure points used here. The exact cubic test uses a different cut, one boson against two.

## Review r1: responses

- **Major 1 (opening).** The chord picture now leads to the sphere matrix, the proof through degree three and the explicit four-copy failure. The opening distinguishes the open degrees four and five for other fixed-size programmes, the obstruction from degree six on, and the finite order for each individual sphere roof. It gives the criterion for one matrix on a compact set and the convergence result for polynomial inequalities.
- **Minor 1 (cubic proof).** Statement 3 cites the local Horodecki Theorem 3 for the $2\otimes3$ cut and explains why its product vectors are three copies of one spinor. Eckert et al., Theorem 6.2, gives the symmetric three-qubit statement directly.
- **Minor 2 (higher dimension).** The discussion of Scheiderer (2000) states that every such choice of inequalities misses some nonnegative polynomial, even with no degree bound. It applies the proposition to pure qutrits and identifies the step of Statement 5 that fails to transfer.
- **Minor 3 (supporting plane).** Statement 5 traces the interior supporting plane to the pure points, where the roof equals the cost. The Taylor bound treats a boundary mean separately.
- **Minor 4 (definitions).** The text spells out a finite lifted matrix test, the hypotheses on the polynomial inequalities and the boundedness certificate in Laraki and Lasserre. Statement 4 gives the nearest-point separation argument and its reference.
- **Minor 5 (variance).** The Bloch velocity gives the Fisher information and the factor of four directly.
- **Nit 6 (Motzkin).** Setting $z=1$ now identifies the precise affine form read in the survey.
- **Nit 7 and the natural-form suggestion.** The closing discussion uses the house heading and gives the least-degree explanation for the even-degree moment tests.
- **Nit 8 (saved run).** The saved revision contains the checker that generated the record. A normal run now prints the maxima and leaves the record intact.

