---
id: "rb-beyond"
title: "What generalises"
status: "draft"
depends: "[rb-toeplitz]{.node} Statements 1–3, [fd-fock]{.node} Statement 1, [rf-ratio]{.node} Statements 1–2 and [rb-bosons]{.node} Statements 1 and 4. Literature inputs are identified by number below."
source: "nodes/rb-beyond.md"
---

Put a point inside the Bloch ball and draw a line through it. The two places where the line meets the sphere can prepare the point. For a quadratic cost, the cheapest direction is the same everywhere in the ball. If two directions tie, a whole circle of pure states can take part in an optimal preparation.

There is also a sphere counterpart of the rebit's moment matrix. It decides exactly which lists of quadratic moments come from ensembles. A closely related matrix test still works for cubics. At degree four a list can pass **every** partial-transpose test and still belong to no distribution on the sphere. Keeping more moments repairs the test for each given cost and state. These statements have different quantifiers. The circle gives one matrix size in advance for every cost of a given degree. This node is **not yet reviewed**.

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

In the open ball a simple lowest eigenvalue gives a unique two-atom law. A double lowest eigenvalue gives every mean-$\mathbf r$ law on a circle cut from the sphere by the plane $\mathbf r+E$, including many laws with more than two atoms. A scalar $Q$ makes every preparation optimal. For the Pauli observable $\mathbf h\cdot\boldsymbol\sigma$, its variance on a ray is $|\mathbf h|^2-(\mathbf h\cdot\mathbf n)^2$. The roof is $|\mathbf h\times\mathbf r|^2$. This is the qubit instance of the variance and Fisher-information identity in [rf-ratio]{.node}, Statement 2, whose general ratio formula is Statement 1. Osborne's rank-two $I$-tangle already uses the subtraction of the least eigenvalue and the parallel chord, in Theorem 1 and Eqs. (13), (19)–(20) of the preprint. The covariance description gives all second moments for any quadratic, including all ties.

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

This is Eckert, Schliemann, Bruß and Lewenstein, Theorem 6.2, at $N=3$ with no additional rank hypothesis. The cut has dimensions $2$ and $3$ on its support, where positive partial transpose (PPT) suffices for bipartite separability. In a product decomposition each vector lies in the totally symmetric support because the mean squared projection onto its complement is zero. A vector product across the cut has a pure first marginal. By symmetry all three marginals are that same pure state, so the vector is $\psi^{\otimes3}$ up to phase. The weights thus give the required sphere law. Necessity follows ray by ray. Degree one is just the Bloch ball, and Statement 1 covers degree two.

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

View evaluation at $x\in K$ as a vector in $U^*$. Their convex hull is compact in finite dimension and consists of finite probability averages. An integral is in this hull by separation. If a normalised rule is outside, strict separation gives a $p\in U$ with $L(p)<\min_K p$. Subtracting the constant $\min_K p$ supplies a nonnegative function to which $L$ assigns a negative value.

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

The first ternary obstruction is the sextic $x^4y^2+x^2y^4+z^6-3x^2y^2z^2$ (Motzkin, in affine form in Scheiderer's survey, Remark 1.1.2(1)). The arithmetic–geometric mean inequality on the first three terms proves nonnegativity. If it were a sum of squared cubics, setting $y=0,z=1$ would give a sum of squares identically one in $x$, so each summand before squaring would be constant there. Applying the same argument with $x=0$ leaves only the cubic monomials $x^2y,xy^2,xyz,z^3$. Their squares can give $x^2y^2z^2$ only with a nonnegative coefficient. The example concerns polynomial identities on the **whole space**.

## How adding more moments repairs the sphere test

::: {.statement title="5. A finite certificate for each polynomial roof value on the sphere"}

Fix a real sphere polynomial $f$ and a particular state $\mathbf r$ under [H1]{.usehyp}. At some finite order $j$ with $2j\ge\deg f$, minimising $L(f)$ over the lists of [H2]{.usehyp} with $L(\mathbf n)=\mathbf r$ and $M_j(L)\succeq0$ gives $R_f(\mathbf r)$. Imposing positivity of $\Gamma_{2j}$ and all its partial transposes at this order also gives the roof.

:::

::: proof

::: {.step #p5-s1}

There is an affine function $\ell$ below $f$ on the sphere with $\ell(\mathbf r)=R_f(\mathbf r)$.

::: pf

The convex hull of $(\mathbf n,f(\mathbf n))$ is compact. Its lower boundary above $\mathbf r$ is the roof and contains a finite optimal mixture. In the open ball the epigraph of this finite convex function has a supporting plane there. Its normal has a nonzero vertical component because the projected point is interior. At a boundary point the only law is the point mass. Choose a polynomial representative $F$ of $f$ on the ball and let $B$ bound the operator norm of its Hessian on the ball. Taylor's inequality at $\mathbf r$ on the sphere yields the affine lower bound
$$
 \ell(\mathbf n)=F(\mathbf r)+\nabla F(\mathbf r)\cdot(\mathbf n-\mathbf r)
                     -B(1-\mathbf r\cdot\mathbf n),
$$
since $|\mathbf n-\mathbf r|^2=2(1-\mathbf r\cdot\mathbf n)$ there.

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

**No single matrix size for all higher costs.** Scheiderer's *Spectrahedral shadows*, Corollary 4.24, covers the convex hull of the vectors of all nonconstant monomials through degree six on the closed two-dimensional disc. This compact set of moment lists cannot be obtained by a linear projection of any finite system of linear matrix inequalities. Forgetting the third coordinate of a sphere point gives exactly this disc. Consequently projecting the sphere moment body through degree six onto its first-two-coordinate moments gives that very convex hull. A projection of a projected finite matrix programme would still be one. Thus at degree six even allowing arbitrary extra matrix variables cannot encode the entire sphere moment body in a single finite programme. This is compatible with a finite certificate for each particular optimum. At degree four Statement 3 rules out the stated PPT test. Whether some other finite representation exists for degree four is left open here.

**Other compact sets.** Laraki and Lasserre (2008), Theorem 2.2, express the convex envelope of a rational function $p/q$ on a compact basic semialgebraic set, $q>0$ there, as a minimum over measures with fixed mean (after weighting by $q$). Under their Assumption 3.1, Theorem 3.2(a) gives increasing semidefinite lower bounds converging pointwise. Corollary 3.3 gives uniform convergence on compact subsets where the envelope is continuous. A redundant ball inequality ensures their assumption. Scheiderer (2000), Proposition 6.1, applies to a real set of dimension at least three described by finitely many inequalities on an affine real variety. The preordering they generate (sums of polynomial squares times square-free products of those inequalities) can omit a polynomial nonnegative on the whole variety. In particular unrestricted degrees of plain squares cannot repair every example in that dimension. The dimension in Proposition 6.1 is the real dimension of the set cut out by the inequalities.

## How it was checked

The standalone checker is `test/rebit/rb-beyond/check_rb_beyond.py`. Its header gives the command. `runs/rebit/rb-beyond/check.json` records the seed, revision, tolerances and per-case results. A sphere grid supplies a feasible linear-programming start. A constrained minimiser then varies four free atom positions and weights, with the unit norms and the mean imposed explicitly. The initialisation uses neither eigenvectors nor the closed roof. The cases include a pure state, the centre, a near-pure state, a repeated lowest eigenvalue and a scalar quadratic matrix. Independently, the matrix check measures Cartesian monomials directly on random complex spinors and constructs the partial transpose in the full computational basis, then changes coordinates with compressed Pauli products. The largest absolute roof error over 19 instances was $1.52\times10^{-14}$. The largest entry errors in the moment identity were $2.23\times10^{-16}$ for $j=1$ and $3.33\times10^{-16}$ for $j=2$. The interval obstruction, the polynomial coefficient obstruction and the four-qubit ranks and incompatible kernels are checked in exact arithmetic. The numerical minimisation by itself is not a global certificate. Independent review is pending.

## References fetched

The dated entries under “What generalises” in `refs/NEW-wave04.md` identify each local source, its version, URL and the statement read. Numbering above refers to those copies. For the 2000 paper the complete extracted text of the cached journal PDF was available. For Hilbert 1888 the modern proof and survey were read locally. The original was not read.

::: {.remark title="Is this the natural form?"}

On a circle the free second moment is a point in a disc. On the sphere it is a choice of how to distribute a fixed amount of variance among directions. Each individual direction can be realised by one chord. At higher degree the question changes from where a variance can go to whether several averages could all have come from the same pure states. The two incompatible kernels show exactly where the simplest sphere test loses that information.

:::

