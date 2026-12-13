---
id: "rb-formation"
title: "The entanglement of formation on a circle"
status: "accepted"
depends: "The dictionary sections on the rebit and entanglement. [rf-flat]{.node}, Statement 1 and hypothesis H4. [rb-toeplitz]{.node}, Statement 3. [bo-formation]{.node}, Statements 1–2 and *Two-qubit check*. [in-wootters]{.node} and [in-ecost]{.node}. For comparison, [rb-bosons]{.node}, Statement 9."
source: "nodes/rb-formation.md"
---

Draw a horizontal line through the state in @fig-formation-chords. At one end Alice is more likely to measure $0$ than $1$. At the other end the probabilities are exchanged. Their entropy is the same. Mixing the ends in any proportion changes the bias of Alice's measurement while keeping the entanglement of formation constant. The height $x$ of the line determines how many Bell pairs per copy it costs to prepare that state.

![Left, each chord joins two pure states with the same entanglement. Along the black chord only the mixing weights change. Right, the length of each bar gives the formation cost on the chord at the same height.](rebit/figures/entropy-roof.svg){#fig-formation-chords}

There are two ways to approach the same roof with a finite matrix. Keeping the first $k$ Fourier modes approximates the cost on the rim, then solves its mixing problem exactly. With $N$ bosons, Alice measures a permutation type and keeps the entanglement that this measurement yields. The largest errors on the disc fall as $k^{-2}$ and $(\log N)/N$, respectively. For the bosons the logarithm counts information still carried by two ordinary integer labels.

## Two endpoints prepare the state

::: {.hyp #H1}

Identify one logical qubit with the complex span $V$ of $|00\rangle$ and $|11\rangle$ in two physical qubits $A,B$. The target $\rho=(I+zZ+xX)/2$ on $V$ has Bloch number $m=z+ix$ with $|m|\le1$. Use $h_2(t)=-t\log_2t-(1-t)\log_2(1-t)$ with zero endpoint terms.

:::

::: {.statement title="1. The chord of equal entanglement"}

Under [H1]{.usehyp} the pure rebit at angle $\theta$ has entanglement $f(\theta)=h_2((1+\cos\theta)/2)$. Its roof over real rays and the ordinary two-qubit entanglement of formation over complex rays agree:
$$
R_f(m)=E_F(\rho)=F(|x|),\qquad
F(s)=h_2\!\left(\frac{1+\sqrt{1-s^2}}2\right).
$$
For $a=\sqrt{1-x^2}>0$, put weights $(1+z/a)/2$ and $(1-z/a)/2$ at $a+ix$ and $-a+ix$. This attains both minima. For $a=0$ the two ends coincide.

:::

::: proof

::: {.step #s1}

Reading Alice's qubit gives the rim cost.

::: pf

The pure vector is $\cos(\theta/2)|00\rangle+\sin(\theta/2)|11\rangle$. Tracing out Bob leaves the probabilities $\cos^2(\theta/2)$ and $\sin^2(\theta/2)$ on Alice's diagonal. Their entropy is $f(\theta)=F(|\sin\theta|)$.

:::
:::

::: {.step #s2}

The two ends also minimise the mean concurrence among complex preparations.

::: pf

Every ray in a preparation lies in $V$ almost surely, since the nonnegative weight outside $V$ has zero mean. The dictionary entry *Concurrence* gives $c(P)=2|\det Z|$ for a two-qubit ray with coefficient matrix $Z$ (hypothesis H4 in [rf-flat]{.node}). For $\alpha|00\rangle+\beta|11\rangle$, the matrix is diagonal, so $c(P)=2|\alpha\beta|$. The triangle inequality bounds its mean below by twice the modulus of the mean off-diagonal entry, namely $|x|$. Both ends of the proposed chord have concurrence $|x|$, and their stated weights give mean $m$. The endpoint cases include the product-state mixture at $x=0$ and a single Bell ray at $|x|=1$.

:::
:::

::: {.step .qed}

::: pf

$F$ is increasing and convex. For $0<s<1$ and $v=\sqrt{1-s^2}$ its derivatives are $F'(s)=s\,\operatorname{atanh}(v)/(v\ln 2)$ and $F''(s)=(\operatorname{atanh}(v)-v)/(v^3\ln 2)>0$, with continuity of $F$ at both ends. The entropy of a complex ray is likewise $F(2|\alpha\beta|)$, since Alice's two probabilities are $|\alpha|^2,|\beta|^2$. Jensen's inequality gives the lower bound. The real endpoints of step $\langle1\rangle2$ attain it with constant concurrence and the entropy from step $\langle1\rangle1$. This is the flat-ensemble rule of [rf-flat]{.node}, Statement 1.

:::
:::
:::

## Keeping finitely many Fourier modes

The entropy bends sharply near the product states at $\theta=0,\pi$. These two points tell us exactly how much the discarded modes can matter anywhere in the disc. The logarithm in the local expansion led to a guess of order $(\log k)/k^2$ in §5 of `explore/rebit/rebit.md`. The even coefficients decay cubically and their signs agree at the product states, giving order $1/k^2$ with an explicit leading constant.

::: {.hyp #H2}

Use the ordinary Fourier partial sum $f_k(\theta)=\sum_{|\ell|\le k}\widehat f_\ell e^{i\ell\theta}$, with $\widehat f_\ell=(2\pi)^{-1}\int_0^{2\pi} f(\theta)e^{-i\ell\theta}\,d\theta$, integer $k\ge1$, and $d=2\lfloor k/2\rfloor$.

:::

::: {.statement title="2. The exact uniform error of the cost and its roof"}

Under [H1]{.usehyp}–[H2]{.usehyp}, $\widehat f_0=2-1/\ln2$. All odd coefficients vanish. For even $\ell\ne0$,
$$
\widehat f_\ell=-\frac{1}{|\ell|(\ell^2-1)\ln2}.
$$
The worst absolute error is the same for the cost on the circle and its roof on the disc:
$$
T_k=\max_\theta |f_k(\theta)-f(\theta)|
=\max_{|m|\le1}|R_{f_k}(m)-R_f(m)|
=\frac{1}{\ln2}\int_0^1\frac{t^d(1-t)}{1+t}\,dt .
$$
With $A_d=1/[2(\ln2)(d+1)(d+2)]$, one has $A_d\le T_k\le A_d(1+2/(d+3))$. In particular $k^2T_k\to1/(2\ln2)$. Even the smallest uniform error over all degree-$k$ trigonometric polynomials lies between $T_{2k}/4$ and $T_k$.

:::

::: proof

::: {.step #p2-s1}

The logarithm in the derivative gives a rational formula for each nonconstant coefficient.

::: pf

Evenness turns the coefficient into $\pi^{-1}\int_0^\pi f(\theta)\cos(\ell\theta)\,d\theta$. Period $\pi$ kills the odd modes. On $(0,\pi)$ put $b(\theta)=\ln\cot(\theta/2)$. Then $f'=\sin\theta\, b(\theta)/\ln2$ and $b'=-1/\sin\theta$. For odd $q>0$,
$$
I_q=\int_0^\pi b(\theta)\cos(q\theta)\,d\theta
=\frac1q\int_0^\pi\frac{\sin(q\theta)}{\sin\theta}\,d\theta=\frac{\pi}{q}.
$$
The boundary term vanishes because $\sin(q\theta)$ times the endpoint logarithm tends to zero. The sine ratio equals $1+2\sum_{j=1}^{(q-1)/2}\cos(2j\theta)$. For even $\ell>0$, integrating $f\cos(\ell\theta)$ by parts gives $-(I_{\ell-1}-I_{\ell+1})/(2\pi\ell\ln2)$, as claimed.

:::
:::

::: {.step #p2-s2}

Every discarded coefficient has the same sign at $\theta=0$.

::: pf

The coefficients are absolutely summable, so their series converges uniformly to a continuous function with the same coefficients as $f$. To see that coefficients determine a continuous function, average it against translates of $K_M(\theta)=M^{-1}|\sum_{j=0}^{M-1}e^{ij\theta}|^2$ (the Fejér kernel), using $d\theta/(2\pi)$. The average depends on finitely many coefficients. The kernel is nonnegative, integrates to one and tends uniformly to zero away from $\theta=0$ modulo $2\pi$ by the geometric sum. Uniform continuity therefore gives convergence of these averages to the function.

The triangle inequality on the discarded series is an equality at $\theta=0,\pi$. Summing the absolute coefficients by the identity below gives $T_k$:
$$
\frac{2}{(2j-1)(2j)(2j+1)}=\int_0^1 t^{2j-2}(1-t)^2\,dt .
$$
Sum the nonnegative integrands over $2j>d$ as a geometric series. Summing instead over all $j\ge1$ and using $f(0)=0$ gives $\widehat f_0=(\ln2)^{-1}\int_0^1(1-t)/(1+t)\,dt=2-1/\ln2$. Finally $0\le 1/(1+t)-1/2\le(1-t)/2$ gives both asserted bounds on the integral.

:::
:::

::: {.step #p2-s3}

Minimising over ensembles preserves the uniform error here.

::: pf

Every average cost changes by at most $T_k$, so its minimum changes by at most $T_k$. A pure state has only its point mass as a preparation. At $m=1$ it attains the full error. In fact $f_k$ takes its minimum $T_k$ at both product states since its nonconstant coefficients are negative. Their mixtures attain $R_{f_k}=T_k$ all along $x=0$, where $R_f=0$. [rb-toeplitz]{.node}, Statement 3, computes $R_{f_k}$ exactly with one positive moment matrix $\mathbb T_k(c)$ of size $k+1$ and first moment $c_1=m$.

:::
:::

::: {.step .qed}

::: pf

For the best uniform error, average with the signed kernel $2K_{2k}-K_k$ (the de la Vallée Poussin kernel) and subtract that average from evaluation at zero. This functional has absolute value at most four times the uniform norm. The coefficient of $K_M$ at $\ell$ is $\max(1-|\ell|/M,0)$ by counting terms. Hence the functional kills every frequency through $k$, assigns weights between zero and one to the next $k$, and weight one beyond $2k$. On $f$ all surviving coefficients have the same sign, so its absolute value is at least $T_{2k}$. Apply it to $f$ minus any degree-$k$ polynomial. The upper bound comes from $f_k$ itself. Step $\langle1\rangle1$ gives the nonconstant coefficients, step $\langle1\rangle2$ gives the constant coefficient and the sharp tail asymptotic, and step $\langle1\rangle3$ shows that the roof attains the same error.

:::
:::
:::

## What Alice can read with $N$ pairs

::: {.hyp #H3}

A particle is a whole $AB$ pair. At integer $N\ge1$ allow every density matrix $\Gamma$ on the symmetric subspace of $V^{\otimes N}$ with first marginal $\rho$. Alice measures the permutation type of her $N$ qubits, indexed by $j=0,\ldots,j_*$ with $j_*=\lfloor N/2\rfloor$. The corresponding permutation factor has dimension $f_j=\binom Nj-\binom N{j-1}$, with $\binom N{-1}=0$. Its yield is $\log_2 f_j$ ebits. $L_N^S(\rho)$ is the least mean yield per pair.

:::

::: {.statement title="3. The finite level and the information in its labels"}

Under [H1]{.usehyp} and [H3]{.usehyp}, let $p_n$ be the probability of occupation $n$, the number of logical ones. The level minimises $\sum_{n=0}^N p_n b_n$ over the stated $\Gamma$, where
$$
b_n=\frac{1}{N}\sum_{j=0}^{\min(n,N-n)}
\frac{f_j}{\binom Nn}\log_2 f_j .
$$
Equivalently, minimise over probabilities $p_n$ subject to
$$
\sum_{n=0}^N (1-2n/N)p_n=z,\qquad
|x|\le\frac{2}{N}\sum_{n=0}^{N-1}\sqrt{(n+1)(N-n)p_np_{n+1}} .
$$
Real and complex feasible matrices give the same minimum. Write $D=(j_*+1)(N+1-j_*)$. Then
$$
0\le F(|x|)-L_N^S(\rho)\le\frac{\log_2 D}{N},\qquad
1-L_N^S(\rho_{m=i})\ge\frac{\log_2(j_*+1)}{2N}.
$$
Here $\rho_{m=i}$ denotes the Bell ray with $x=1,z=0$. Thus the worst-case gap on the disc is of order $(\log N)/N$, and the gap vanishes identically all along $x=0$. For Alice's qubit, $\delta_N^S=(\log_2 D)/N$.

:::

::: proof

::: {.step #p3-s1}

Occupation and permutation type determine the yield.

::: pf

The occupation vector $|n\rangle$ is the equal superposition of $|w\rangle_A|w\rangle_B$ over the binary words $w$ with $n$ ones. Tracing out Bob leaves Alice uniform on these words and kills the matrix elements between different occupations. As counted in *Two-qubit check* in [bo-formation]{.node}, each spin multiplet of spin $N/2-j$ contains one state of weight $n$ when $j\le n\le N-j$. Subtracting successive weight-space dimensions gives the multiplicity $f_j$. Conditional on $n$, type $j$ therefore has probability $\pi_{j|n}=f_j/\binom Nn$ in that range. This gives $b_n$. The $Z$-mean reads the diagonal occupations. The collective $X$ flips one bit and has adjacent matrix element $\sqrt{(n+1)(N-n)}$, by counting the $N-n$ possible flips from each weight-$n$ word and normalising both occupation vectors. Positivity gives $|\Gamma_{n,n+1}|\le\sqrt{p_np_{n+1}}$, hence the bound on $|x|$. Conversely, the real amplitudes $\sqrt{p_n}$ attain its positive endpoint and $(-1)^n\sqrt{p_n}$ attain the negative endpoint. Mixing their projectors realises every $x$ in between with the same $p_n$. Each mixture is real symmetric in the occupation basis, so its $Y$-mean vanishes because the collective $\mathrm d\Gamma(Y)$ is purely imaginary and antisymmetric. On the rim each one-pair marginal is pure, forcing each slot into that ray and hence the whole state into its condensate. This also explains why using $V$ throughout gives the same level as restricting to the support of $\rho$.

:::
:::

::: {.step #p3-s2}

Let $w\in\{0,1\}^N$ be the word obtained by measuring every logical pair in the basis $|00\rangle,|11\rangle$, and let $H$ denote Shannon entropy in bits. Then $H(w)\ge NF(|x|)$ for every feasible $\Gamma$.

::: pf

By step $\langle1\rangle1$, a particular word with $n$ ones has probability $p_n/\binom Nn$. Exchange symmetry gives every slot the same marginal $\rho$. Read the bits in order. A prefix of zero probability contributes nothing because its unnormalised conditional block is positive semidefinite with trace zero. After any prefix of positive probability, let the next logical qubit have probability $q$ of one and $X$-mean $v$. Positivity of its two-by-two density matrix gives $|v|\le2\sqrt{q(1-q)}$, hence $h_2(q)\ge F(|v|)$. Averaging over the preceding outcomes restores the original marginal of this slot, so the mean of $v$ is $x$. Convexity of $v\mapsto F(|v|)$ bounds the mean conditional entropy below by $F(|x|)$. The entropy of a whole word is the sum of these conditional entropies, by factoring its probability and taking the logarithm.

:::
:::

::: {.step #p3-s3}

The entropy missing from the word after counting the yield fits into two labels.

::: pf

Words of weight $n$ are equally probable by step $\langle1\rangle1$, giving $H(w)=H(n)+\sum_n p_n\log_2\binom Nn$. The same step gives $Nb_n=\log_2\binom Nn-H(j|n)$, where the last entropy is evaluated at that $n$. Subtraction gives the exact accounting identity
$$
H(w)-N\sum_n p_n b_n=H(n,j).
$$
For each $j$ there are $N-2j+1$ possible values of $n$, so there are $\sum_{j=0}^{j_*}(N-2j+1)=D$ possible pairs of labels and $H(n,j)\le\log_2 D$. Each summand is the dimension of the spin-$N/2-j$ factor counted in step $\langle1\rangle1$, so $\log_2 D$ is also $N\delta_N^S$ in the dictionary. Apply step $\langle1\rangle2$ to the accounting identity and minimise over feasible states. The opposite inequality $L_N^S\le E_F$ is [bo-formation]{.node}, Statement 1. At $x=0$ the mixture of the two end occupations has the prescribed $z$ and zero yield.

:::
:::

::: {.step .qed}

::: pf

At the Bell ray the unique condensate gives equiprobable words, so step $\langle1\rangle3$ gives $N(1-L_N^S)=H(n,j)\ge H(n)$. The largest occupation probability is $2^{-N}\binom N{j_*}$. For $N=2j_*$ it equals $\prod_{j=1}^{j_*}(1-1/(2j))\le(j_*+1)^{-1/2}$ by taking logs and using $\sum_{j=1}^{j_*}1/j\ge\ln(j_*+1)$. For $N=2j_*+1$ it is the even value times $(2j_*+1)/(2j_*+2)$. Each term $-\log_2 p_n$ is therefore at least $\tfrac12\log_2(j_*+1)$. Averaging gives the asserted lower bound.

:::
:::
:::

::: remark

[bo-formation]{.node}, Statement 1, gives $E_F=\lim_{N\to\infty}L_N^S=\sup_N L_N^S$. For $d_A=2$, its Statement 2 bounds the gap by $(3+\sqrt{r-1})u+(r+1)u^2$, where $r=\operatorname{rank}\rho$ and $u=(\log_2 N/(N-1))^{1/3}$ for $N\ge2$. On the open disc the coefficients are $4$ and $3$. On this logical span, [rb-bosons]{.node}, Statement 9, obtains the same worst-case order and the same Bell-ray lower bound by estimating the yield at each occupation. Counting the two labels in Statement 3 gives the smaller uniform upper bound $(\log_2 D)/N$, including at mixed targets.

:::

## Two approximations at the same matrix size

At $k=N$ the circle moment matrix and the logical occupation matrix both have $N+1$ rows. The Fourier roof lies above the true roof along the product-state diameter. An interval for the exact roof is $R_{f_k}(m)\pm T_k$. The boson measurement gives a lower bound with an operational meaning at each finite $N$. The rates compare the errors at that matrix size. At $N=1,2$ every permutation factor has dimension one and the yield is zero everywhere.

For the mixed state $m=0.8i$ the exact roof is $F(0.8)=h_2(1/5)$, about 0.721928 bits. For the Bell ray $m=i$ it is one bit. The last column is the worst Fourier error over the entire disc. All table entries are numerical, rounded from `runs/rebit/rb-formation/check.json`.

| $N=k$ | $L_N^S$ at $0.8i$ | $L_N^S$ at $i$ | Fourier error $T_k$ |
|-----:|---------------:|------------:|----------------:|
| 2 | 0.00000 | 0.00000 | 0.07641 |
| 3 | 0.08128 | 0.16667 | 0.07641 |
| 4 | 0.14018 | 0.25414 | 0.02832 |
| 8 | 0.31629 | 0.50140 | 0.00885 |
| 16 | 0.46761 | 0.68881 | 0.00249 |
| 32 | 0.57403 | 0.81339 | 0.00066 |
| 48 | 0.61682 | 0.86346 | 0.00030 |

::: check

**Check.** `bin/light -- .venv/bin/python -I test/rebit/rb-formation/check_rb_formation.py` compares the formula and the costs of the recorded ensembles with the 577 entropy rows of `runs/rebit/core/roof.csv`. The largest discrepancy from a stored roof was $9.33\times10^{-15}$ bits. Direct quadrature through frequency 64 tests the coefficient formula to $1.43\times10^{-15}$. Sampling 16,385 angles tests the uniform error against the independent tail integral, including consecutive even and odd cutoffs.

The level check uses the occupation probabilities in Statement 3, implementing the adjacent square-root constraints with ordinary second-order cones. The 5,242 existing entropy levels in `runs/rebit/rb-bosons/levels.json` satisfy both bounds to the stated numerical tolerance. The 48 independent interior solves and the endpoint calculations give a largest absolute difference from the stored midpoints of $8.52\times10^{-9}$ bits per pair, rounded (tolerance $10^{-7}$). Additional checks include the exact three-pair value on $z=0$ from the opening calculation in [bo-formation]{.node}, the two-label entropy identity, and the spin-flip concurrence on sampled complex states. Parameters, errors and seed are in `runs/rebit/rb-formation/check.json`.

:::

## Preparing many copies

::: {.hyp #H4}

Use the usual complex local operations and classical communication between Alice and Bob. $E_C$ is the infimum of asymptotic rates of Bell pairs consumed per target copy as the preparation error tends to zero. Here $n_{\rm uses}$ counts independently requested copies of $\rho$.

:::

::: {.statement title="4. Formation already gives the preparation rate"}

Under [H1]{.usehyp} and [H4]{.usehyp}, for every positive integer $n_{\rm uses}$,
$$
E_F(\rho^{\otimes n_{\rm uses}})=n_{\rm uses}F(|x|),\qquad E_C(\rho)=F(|x|).
$$
More generally $E_F(\rho\otimes\sigma)=E_F(\rho)+E_F(\sigma)$ for every finite-dimensional bipartite companion $\sigma$, with the bipartition grouping Alice's systems and Bob's systems.

:::

::: proof

::: {.step #p4-s1}

Discarding Bob's logical share measures the logical bit.

::: pf

Identify $|aa\rangle$ with $|a\rangle$ for $a=0,1$. On this span $\operatorname{Tr}_B(|aa\rangle\langle bb|)=\delta_{ab}|a\rangle\langle a|$. Even with an attached system, the output is a mixture of Alice's basis states tensored with conditional states of that system. This is precisely the entanglement-breaking restriction in Vidal, Dür and Cirac, Example 1, Eqs. (7)–(10). Their theorem, Eq. (12), gives the companion identity in Statement 4 ([in-ecost]{.node}).

:::
:::

::: {.step .qed}

::: pf

For $n_{\rm uses}\ge2$, use step $\langle1\rangle1$ with companion $\rho^{\otimes(n_{\rm uses}-1)}$ and induct from the single-copy value. Hayden, Horodecki and Terhal, Theorem 1, Eq. (7), identify $E_C$ with $\lim_{n_{\rm uses}\to\infty} E_F(\rho^{\otimes n_{\rm uses}})/n_{\rm uses}$ ([in-ecost]{.node}). Here every term of the sequence equals the single-copy value in Statement 1.

:::
:::
:::

The operational conclusion concerns formation under the operations in [H4]{.usehyp}. An exact preparation at finite block length, or a protocol restricted throughout to real operations, asks a separate question. Additivity here uses the specified support on at least one factor. Distilling Bell pairs from the outputs can give a smaller rate even on this disc. On the diameter $\rho=(I+(1-2p)X)/2$ with $0<p<1/2$, Vidal, Dür and Cirac, Eqs. (2)–(4), give $E_D=1-h_2(p)<E_C$. The boson number $N$ counts pairs in a symmetric extension with one fixed marginal, while $n_{\rm uses}$ in Statement 4 counts target copies in the preparation task.

**Prior work.** Caves, Fuchs and Rungta, "Entanglement of formation of an arbitrary state of two rebits", *Found. Phys. Lett.* **14**, 199–212 (2001), arXiv:quant-ph/0009063, Eqs. (3.1)–(3.2), give $E=h_2\bigl((1+\sqrt{1-C^2})/2\bigr)$ with $C=|\operatorname{tr}(\rho\,\sigma_y\otimes\sigma_y)|$ for every real two-rebit state. On the span of [H1]{.usehyp}, $\sigma_y\otimes\sigma_y|00\rangle=-|11\rangle$ and $\sigma_y\otimes\sigma_y|11\rangle=-|00\rangle$, so it acts as $-X$ on the logical qubit and $C=|x|$: the real minimum in Statement 1 is their formula restricted to this span. Their ensemble with every member of preconcurrence $\operatorname{tr}(\tau)$ (their Eqs. (2.18)–(2.24)) consists, on the circle, of the two chord ends. Statement 1 adds the equality with the complex minimum and the drawing; the closed form is theirs. Local copy `refs/caves-2000-two-rebits-quant-ph-0009063`. Wootters (1998), Eqs. (6)–(10), expresses two-qubit formation in terms of concurrence ([in-wootters]{.node}). Vidal, Dür and Cirac (2002), Example 1 and Eq. (12), give additivity on this logical span. Hayden, Horodecki and Terhal (2001), Theorem 1, Eq. (7), identify the asymptotic preparation cost with formation per copy in the limit ([in-ecost]{.node}). Matsumoto and Hayashi (2007), Lemma 1, identify the maximally entangled permutation factor of rank $f_j$ in each measured type of a condensate ([in-mh]{.node}). For this circle cost, Statement 2 computes the exact tail integral $T_k$ and shows where its full error survives taking the roof. Statement 3 counts the occupation and permutation type together to bound the lost yield by $(\log_2 D)/N$ on the whole disc.

## What the qubit adds

A relative complex phase fills in the logical Bloch ball. The transverse coordinate becomes a vector $(x,y)$ of length $s=\sqrt{x^2+y^2}=2|\rho_{00,11}|$. A phase rotation on one physical qubit brings it to $(s,0)$ and preserves entanglement. The same two endpoints at $z=\pm\sqrt{1-s^2}$ then give $E_F=E_C=F(s)$ on the entire logical span. A larger physical support needs its own argument for additivity.

## Is this the natural form?

For preparation, a chord with constant concurrence gives the answer at once. For the finite measurement, the same count gives $H(w)=N\sum_n p_n b_n+H(n,j)$. It says exactly where the bits go, including for correlated bosons. The bounds fix the worst-case order of the finite-level error. Its leading constant and its dependence on a general fixed mixed state remain undetermined here.

## Review r1: responses

1. The comparison with the general formation bounds and the occupation estimate in [rb-bosons]{.node}, Statement 9, follows Proof 3. Statement 3 identifies the upper bound with $\delta_N^S$.
2. Proof 3 defines the measured word, its law and its entropy in bits. Exchange symmetry fixes each slot's marginal, and conditioning uses only prefixes of positive probability.
3. The concurrence formula cites the dictionary and hypothesis H4 of [rf-flat]{.node}. The occupation count cites *Two-qubit check* in [bo-formation]{.node}. The front matter identifies [rb-toeplitz]{.node}, Statement 3, as the moment programme and [rb-bosons]{.node}, Statement 9, as a comparison.
4. The prior-work remark attributes the formation formula, additivity, preparation rate and permutation yield. Proof 2 names both averaging kernels where their formulas appear.
5. Statement 4 and its hypothesis and proof use $n_{\rm uses}$ for requested copies. Occupation keeps $n$, and the largest type index in Statement 3 is $j_*$.
6. Proof 3 gives the zero $Y$-mean of the real mixtures that realise the full interval of $X$-means.
7. Proof 2 closes by citing its three numbered steps. The other proofs use the same hierarchical step references.
8. The Fourier discussion identifies §5 of `explore/rebit/rebit.md` as the source of the logarithmic guess.
9. The optional pre-review note has been removed. The orchestrator owns the draft-to-accepted status update. The numerical results retain their original run provenance.
