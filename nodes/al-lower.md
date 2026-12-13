---
id: "al-lower"
title: "Lower certificates from local information"
status: "accepted"
depends: "[al-simplex]{.node}, [rf-duality]{.node}, [rf-continuity]{.node}, [bo-lift]{.node}, [bo-twobody]{.node}, [bo-gap]{.node}, [bo-lastparticle]{.node}"
source: "nodes/al-lower.md"
---

For a Hermitian **field** $W$ on the support, write $y_W(z)=\langle z,Wz\rangle$ and call $e(W)=\min_{\|z\|=1}[f(z)-y_W(z)]$ its **price**. Every preparation, a list of probabilities and unit rays (atoms) with mean $\rho$, costs at least $\operatorname{tr}W\rho+e(W)$ by averaging the defining inequality. Consequently
$\operatorname{tr}W\rho+e(W)\le E_F(\rho)\le\sum_i p_i S((P_i)_A).$
The field $W+e(W)I$ is globally feasible, meaning its value on every ray is at most the pure cost. A minorant is any function with this property, including nonlinear ones. A **product test** bounds the largest expectation on unit product rays $a\otimes b$. An aligned twirl applies local unitaries and averages the state under $U\otimes\bar U$ (isotropic) or $U\otimes U$ (Werner), using uniform unitary measure. Its formation formula bounds that of the input.

A cover is a collection of regions whose union contains every allowed ray. A leaf is a current terminal region or measurement outcome. On two copies a condensate is $z\otimes z$ and an operator's symbol is its expectation on these vectors. A lift represents a polynomial by that symbol. A contact square is the condensate made from a minimizing ray of $f-y_W$. A Ritz value is an eigenvalue after compression to a trial subspace. A two-copy lower price is a lower bound from the full lifted operator's smallest eigenvalue. A coisometry satisfies $QQ^\dagger=I$; for full row rank the polar coisometry is $(QQ^\dagger)^{-1/2}Q$.

A receipt saves the choices needed to recompute an endpoint; replay checks the inequality on the specified input. All numerical replays here are **validated in binary64 under the stated dot-product error model**, with shared code between search and replay. Scalar interval evaluations and spectral residuals are described below. Imported solver costs and search diagnostics are numerical. Absolute gold and silver widths are 0.05 and 0.2 bit. The benchmarking convention also accepts relative widths up to 2% and 10% respectively (relative to the upper endpoint $U$).

::: {.hyp #H1}

The input $\rho$ is positive, of trace one, on $A\otimes B$, with local dimensions $d_A,d_B$ and support rank $r$. Write $d=\min(d_A,d_B)$, $N=d_A d_B$. Cost is the entropy in bits of the pure-state marginal unless a statement specifies another $f$. An amplitude factor $G$ represents the state $GG^\dagger/\operatorname{tr}GG^\dagger$; columns reshape to $d_A$ by $d_B$ matrices. Only the square-local case is required of the numerical portfolio below. A validated upper endpoint also requires a preparation of the correct original mean.

:::

::: {.statement title="1. Marginals, local measurements and branching"}

Conditional entropy gives $E_F\ge\max(0,S(\rho_A)-S(\rho),S(\rho_B)-S(\rho))$. For each local measurement tree, $E_F(\rho)\ge\sum_j p_j L_j$, where $L_j$ is any valid bound for the normalised state at leaf $j$. For any pure cost satisfying $f(z)\ge\sum_j p_j f(z_j)$ for every local measurement on a pure input, its roof obeys the same tree inequality.
:::

::: proof

::: {.step #p1-s1}

Discard a classical label.

::: pf

Attach the classical preparation label to each atom. Concavity of conditional entropy, equivalently strong subadditivity as used in [al-simplex]{.node}, Statement 15, gives $S(B|A)_\rho\ge\sum_i p_i S(B|A)_{P_i}=-\sum_i p_i f_i$. Interchange the parties.
:::
:::

::: {.step .qed}

Keep a classical outcome.

::: pf

For a pure input measured on $A$, the average of the conditional $B$ marginals is the initial $B$ marginal. Concavity of entropy bounds the average new pure cost by the old one (resolve Kraus indices). Apply this to each atom of an optimal law; the conditional atom mixtures prepare the actual outputs. Iterate over the tree. Orthogonal local flags admit the reverse bound by joining optimal block preparations, hence equality on exactly flagged inputs. A failure outcome can always be assigned zero for nonnegative costs. For local pair projections evaluate each $2\times2$ block by Wootters, Eqs. (8)–(10), including its probability. Odd singleton blocks have zero cost. For a local diagonal filter retain its success probability and apply any bound to the output, including a twirl. Within a two-qubit block already valued exactly, a further measurement cannot improve its exact contribution. Keep the larger of the parent bound and the sum of improved child bounds. Averaging over a random choice of complete trees cannot exceed the best evaluated tree.
:::
:::
:::


::: {.statement title="2. The trace norms and every aligned twirl"}

Write $h_2$ for binary entropy, $F_* =4(d-1)/d^2$ and $\gamma=(\sqrt F+\sqrt{(d-1)(1-F)})^2/d$. The isotropic formation function is
$G_d(F)=\begin{cases}
0&F\le1/d,\\
h_2(\gamma)+(1-\gamma)\log_2(d-1)&1/d<F\le F_*,\\
\log_2 d+d(F-1)\log_2(d-1)/(d-2)&F>F_*,\ d>2 .
\end{cases}$ For square local spaces,
$$ E_F(\rho)\ge G_d(\Lambda/d),\qquad \Lambda=\max(\|\rho^\Gamma\|_1,\|\mathcal R\rho\|_1). $$
This dominates every aligned **isotropic** bound and is exact on its whole locally rotated isotropic family. An aligned Werner bound gives another field and can exceed this one.
:::

::: proof

::: {.step #p2-s1}

Identify the scalar function.

::: pf

Partial transpose transposes the $B$ indices, and realignment sends entry $(ij,kl)$ to entry $(ik,jl)$. For a pure Schmidt probability vector $p$ both trace norms equal $s=(\sum_i\sqrt{p_i})^2$: the eigenvalues of the partial transpose are $p_i,\pm\sqrt{p_ip_j}$ and the singular values of the realignment are $\sqrt{p_ip_j}$. Local unitaries act by left and right unitaries on the two reshufflings. Convexity of both norms gives $\Lambda\le\sum w_i s_i\le d$; the partial transpose has trace one, hence $\Lambda\ge1$. Chen–Albeverio–Fei, Theorem, Eqs. (6)–(7), give the **lower convex envelope** on $[1,d]$ of $h_2(\gamma)+(1-\gamma)\log_2(d-1)$, $\gamma=(\sqrt{s}+\sqrt{(d-1)(d-s)})^2/d^2$. The envelope is $G_d(s/d)$; the tangent branch at $F=4(d-1)/d^2$ for $d>2$ is part of it. The original paper's general-dimensional explicit branch used an assumption addressed by Wang et al., Appendix D, as recorded in [al-simplex]{.node}. The same theorem uses the smaller local dimension for rectangular systems.
:::
:::

::: {.step .qed}

Recover or search the axes.

::: pf

For any maximally entangled vector $\Phi_U=\operatorname{vec}(U)/\sqrt d$, $dP_{\Phi_U}^\Gamma$ is a unitarily conjugated swap of operator norm one. Thus $d\langle P_{\Phi_U},\rho\rangle\le\|\rho^\Gamma\|_1$. Twirling after this alignment preserves the overlap and decreases formation by Statement 1. On a rotated isotropic state choose the true axis: its twirl lower bound already equals formation, including the zero branch. Indeed, writing the state $aI+(F-a)P_\Phi$, $a=(1-F)/(d^2-1)$, its partial transpose is $aI+(F-a)\mathrm{Swap}/d$. Summing the absolute eigenvalues with multiplicities $d(d\pm1)/2$ gives $dF$ for $F\ge1/d$. Below the threshold the state is separable, so both norms are at most one by convexity and the partial transpose has trace one. Hence the sandwich is exact, including two-qubit Werner states, locally equivalent to isotropic ones. For the Werner test minimise the candidate swap expectation $w=d\langle\Phi_U,\rho^\Gamma\Phi_U\rangle$. Its scalar bound is $F_2((-w)_+)$, where $F_2(c)=h_2((1-\sqrt{1-c^2})/2)$. In the entangled Werner family $\rho^\Gamma$ is scalar plus a **negative** multiple of a maximally entangled projector in the rotated axes. Its lowest vector recovers those axes. Analogously the top vector finds the entangled isotropic axis. Reshape an approximate eigenvector and take its polar factor; evaluate the true candidate overlap or swap. On the antisymmetric endpoint in $d>2$, the Werner bound gives one bit whereas the partial transpose norm is $1+2/d$ and the realignment has norm $1+2/d$ (realign $(I-S)/[d(d-1)]$, with singular values $1/d$ and $1/[d(d-1)]$ on the complement). Thus isotropic domination does not extend to Werner. A trial axis remains valid even when no symmetry exists.
:::
:::
:::


::: {.statement title="3. Convex comparisons and logarithms of product tests"}

If $f(P)\ge\phi(c(P))$ with $\phi$ increasing convex, and $\widetilde c$ is convex with $\widetilde c(P)\le c(P)$, then $R_f(\rho)\ge\phi(\widetilde c(\rho))$. A separate family for entropy takes any positive definite $T$ with $\langle ab|T|ab\rangle\le1$ for every unit product vector. Then $W=\log_2 T$ is a globally feasible formation field. In particular every $Y\succeq0$ with $T=I-Y^\Gamma>0$ supplies a valid field. Every state with negative partial transpose has a strictly positive bound in this family. Its unrestricted supremum is $\min_{\sigma\ {\rm separable}}D_M(\rho\|\sigma)$, the measured relative entropy of entanglement. It is at most the ordinary relative entropy of entanglement $E_R=\min_{\sigma\ {\rm separable}}D(\rho\|\sigma)\le E_F$. Restricting to $I-Y^\Gamma$ gives the measured minimum over positive-partial-transpose (PPT) comparison states. Here $D(\rho\|\sigma)=\operatorname{tr}\rho(\log_2\rho-\log_2\sigma)$, infinite if support inclusion fails.
:::

::: proof

::: {.step #p3-s1}

Apply the scalar inequality before or after mixing.

::: pf

For any law, $\sum p_i f_i\ge\sum p_i\phi(c_i)\ge\phi(\sum p_i c_i)\ge\phi(\tilde c(\rho))$. Jointly convex monotone comparisons of several statistics work by the same argument. The pure inequality is essential: positivity of a map on states alone does not establish one. For example the overlap with a target of Schmidt probabilities $\nu$ is at most $(\sum_i\sqrt{p_i^\downarrow\nu_i^\downarrow})^2$ by the singular-value trace inequality. Any affine minorant of the pure entropy as a function of that upper overlap works if its slope is nonnegative.
:::
:::

::: {.step .qed}

Measure a product test in its eigenbasis.

::: pf

Dephase a pure atom in its Schmidt basis to obtain the separable $\eta$. Then $D(P\|\eta)=S(P_A)$. Measure in the eigenbasis of $T$, with probabilities $p_j,q_j$ from $P,\eta$ and eigenvalues $t_j>0$. Data processing and the classical log-sum inequality give $S(P_A)\ge\sum p_j\log_2(p_j/q_j)\ge\sum p_j\log_2 t_j-\log_2\sum q_jt_j\ge\operatorname{tr}P\log_2 T$. For the pinching in the measurement basis, average the conjugates by powers of the diagonal clock unitary. Joint convexity (Ruskai, Theorem 7) and unitary invariance give data processing. Mix each singular input with $\epsilon I/N$ and pass to the limit by support inclusion and $x\log x\to0$. On a product vector $Y^\Gamma$ has the nonnegative expectation of $Y$ on $a\otimes\bar b$. If $P_-$ is the negative spectral projector of $\rho^\Gamma$, choose $Y=tP_-$. At $t=0$ the lower field has value zero and derivative $-\operatorname{tr}\rho^\Gamma P_-/\ln2>0$. This detects all NPT states without deciding separability. For $T=(I+(2^\alpha-1)P_\xi)/(1+(2^\alpha-1)\nu_{\max})$, $\alpha\ge0$, the same argument gives the explicit field $\alpha P_\xi-\log_2[1+(2^\alpha-1)\nu_{\max}]I$. Optimising it is a scalar binary relative entropy whenever the target overlap exceeds $\nu_{\max}$. For a two-qubit pure target tested against itself this gives $-\log_2\nu_{\max}$. Strict positivity is a mathematical statement about the family. Bisection of the line derivative proposes arbitrarily small steps; the replay can still return zero below its rounding allowance.

Berta–Fawzi–Tomamichel, Lemma 1, Eq. (4) (after Petz), and Theorem 2 identify measured relative entropy with the supremum over $T>0$ of $F(T,\sigma)=\operatorname{tr}\rho\ln T+1-\operatorname{tr}\sigma T$ in nats. The minimax interchange for any compact convex comparison set $C$ follows directly. For $a<\inf_C\sup_T F$, a finite list $T_j$ covers $C$ by the open sets $F(T_j,\sigma)>a$. The compact convex image $(F(T_j,\sigma))_j$ is disjoint from the negative orthant translated by $a\mathbf1$. Strict separation gives nonnegative weights of sum one with $\inf_C\sum p_j F(T_j,\sigma)>a$. Concavity in $T$ supplies one test $\sum p_jT_j$ at this level. The opposite inequality is immediate. Optimizing positive scalar multiples yields $\sup_T[\operatorname{tr}\rho\log_2T-\log_2\max_C\operatorname{tr}\sigma T]$. For separable $C$ the normalization is the product maximum. For PPT $C$, SDP duality gives $I-T=A+B^\Gamma$, $A,B\succeq0$, at normalization at most one (strict primal point $I/N$). At optimum one may increase $T$ to $I-B^\Gamma$ by log monotonicity. Conversely every such positive test is PPT-normalized. Dividing arbitrary $T>0$ by $\lambda_{\max}(T^\Gamma)>0$ gives the normalized boundary of this subfamily; every member can be increased to that boundary by scaling. Pinching gives $D_M\le D$. Mixing Schmidt-dephased comparisons and applying joint convexity gives $E_R\le E_F$. [Local variational formula](../refs/berta-2017-variational-1512.02615/paper.txt)

For a fixed direction $Y$ the eigenbasis of $Y^\Gamma$ serves every admissible step size.
:::
:::
:::


::: {.statement title="4. What a support alone can certify"}

Let $P_V$ project onto the range of the input. Every pure member has largest Schmidt **probability** at most $h_1(V)=\sup_{a,b}\langle ab|P_V|ab\rangle\le\min(1,\lambda_{\max}(P_V^\Gamma))$. If $h$ is a certified upper bound, the entropy floor is $-k h\log_2 h-(1-kh)\log_2(1-kh)$, $k=\lfloor1/h\rfloor$. For a pure cost decreasing under majorization (Schur-concave) evaluate it on this same packed probability vector.
:::

::: proof

::: {.step #p4-s1}

Exchange the two maxima.

::: pf

For any product ray the largest squared overlap with a unit vector of $V$ is its projector expectation. Reversing the order of the maxima gives the largest Schmidt probability. Product tests on $P_V$ become product tests on $P_V^\Gamma$ after conjugating the second vector. Among probability vectors capped at $h$ the packed vector majorises all others, since its first $j$ entries sum to $\min(jh,1)$. Concavity and permutation invariance of entropy prove the bound, including $0\log 0=0$.
:::
:::

::: {.step .qed}

Keep more partial sums if available.

::: pf

Replace product vectors by unit Schmidt-rank-at-most-$j$ vectors. Their maximum squared overlap with a fixed atom is the sum of its first $j$ Schmidt probabilities by singular-value truncation and Cauchy–Schwarz. This gives $h_j(V)$. Given spectral bounds $lI\preceq P_V^\Gamma\preceq uI$, one upper bound is $\min(1,j h_1,[(j+1)u-(j-1)l]/2)$: the positive and negative traces of the transposed test sum to at most $j$ in absolute value and differ by one. One valid choice for any list of partial-sum bounds is the following. The least concave majorant of their pointwise minimum (include $0,1$ at the endpoints and truncate by one) also bounds all partial sums; its differences form a dominating vector. The full-support bound is zero exactly.
:::
:::
:::


::: {.statement title="5. Exactly reducible fields and a finite price enclosure"}

For $W=\alpha P_\xi$, $\alpha\ge0$, let $t_i$ be the descending Schmidt amplitudes of $\xi$. Then
$$ e(W)=\min_{p_1\ge\cdots\ge p_d\ge0,\ \sum p_i=1}
       \big[H(p)-\alpha(\sum_i t_i\sqrt{p_i})^2\big]. $$
This is an exact reduction; a local minimum of the remaining scalar-vector problem gives an **upper** price. There is a cheap certified floor and an arbitrarily accurate finite lower test. The reduction holds for any pure cost depending only on the Schmidt probabilities.
:::

::: proof

::: {.step #p5-s1}

Align a ray and enclose a simplex.

::: pf

The maximum possible overlap is attained by aligning both Schmidt bases, by the singular-value trace inequality. For $\alpha<0$ a product vector orthogonal to the target gives $e=0$ for entropy in local dimension at least two. For $\alpha\ge0$ and positive $z_i$, Cauchy–Schwarz gives $(\sum_i t_i\sqrt{p_i})^2\le(\sum_i t_i z_i)\sum_i t_i p_i/z_i$. Entropy minus this linear upper field is concave, hence takes its minimum at a vertex. The sorted simplex has vertices uniform on the first $j$ coordinates: the mixture weights for any $p$ are $j(p_j-p_{j+1})$, $p_{d+1}=0$. Therefore a certified price is
$$ \min_{1\le j\le d}\left[\log_2j-
 \frac{\alpha}{j}\left(\sum_i t_i z_i\right)\left(\sum_{i\le j}t_i/z_i\right)\right]. $$
Take the maximum over trials $z$ and the elementary floor $-\alpha$. To converge subdivide the sorted simplex by longest-edge bisection into shrinking simplices (or use a uniformly refined simplicial grid). On each cell take the minimum entropy at its vertices and an upper overlap using componentwise maxima of $p$ there. Their difference bounds the entire cell. Continuity and compactness make the maximum enclosure error tend to zero; point values supply upper prices. This exponential fallback involves $d-1$ real coordinates, independently of support rank. Restricting to the actual support can improve pricing; the full-space floor always remains valid.
:::
:::

::: {.step .qed}

Specify the scope of the maximally correlated proposal.

::: pf

For $W=\sum M_{ij}|a_i b_i\rangle\langle a_j b_j|$, $M\succeq0$, the objective at fixed singular amplitudes $s$ is maximised on a diagonal amplitude matrix, up to phases and permutations. Indeed its diagonal vector lies in the convex hull of all phase-permuted $s$: each real linear functional on that diagonal is bounded by the singular-value trace inequality, and its maximum is attained by such a diagonal. For $d=2$ the extreme candidate diagonals are $(s_1 e^{i\theta_1},s_2 e^{i\theta_2})$ and their swaps. The quadratic form of $M$ is convex, hence some extreme diagonal attains the maximum. If $M$ has nonnegative entries after a diagonal phase change, align phases and optimise over unsorted probabilities. Otherwise a phase maximisation remains. For indefinite $M$ the reduction to diagonal rays is false: $W=-P_{\rm MC}$ has price zero on an off-diagonal product ray, whereas every correlated diagonal ray costs at least one after subtracting its field. More generally $W=cI+BB^\dagger$ admits $e(W)=-c+\min_{\|u\|=1}e(|Bu\rangle\langle Bu|)$ since the quadratic form is the supremum of its rank-one components. A proposed $u$ alone gives the wrong side of this last minimisation; a uniform net with field error at most $2\|B\|^2 h$ at chord radius $h$ yields a valid floor for low column rank.
:::
:::
:::


::: {.statement title="6. Two-copy tangents and an eigenvalue certificate"}

On $\operatorname{Sym}^2 V$ let $M$ be the compression of the operator swapping the two $A$ factors, and write $H^{(2)}=(H\otimes I+I\otimes H)/2$ on the same space. For any Hermitian $H$,
$$ q_H=\lambda_{\max}(M-H^{(2)})+\operatorname{tr}H\rho,\qquad
 E_F(\rho)\ge-\log_2\min(1,q_H). $$
A certified upper eigenvalue bound suffices. For any pure cost $f\ge a-bq$, $b\ge0$, averaging gives $R_f\ge a-bq_H$.
:::

::: proof

::: {.step #p6-s1}

First take a tangent, then optimise its scale.

::: pf

For marginal purity $q$, entropy exceeds $-\log_2 q$. The symbol of $M$ on $z^{\otimes2}$ is $q(z)$ by expanding the partial trace. Thus any preparation has average purity at most $q_H$. Jensen gives the stated result. Equivalently a tangent at $q_0>0$ has slope $-1/(q_0\ln2)$ and intercept $-\log_2 q_0+1/\ln2$. Taking the field $-H/(q_0\ln2)$ and the two-boson lower price yields the same bound after maximising in $q_0$ at $q_H$. $H$ can be fitted freely. For a top eigenvector the supporting linearisation of $\lambda_{\max}$ has derivative minus its first marginal, so $\rho$ minus that marginal is a subgradient for minimisation in $H$. A trial step need only improve a **checked** upper cap.
:::
:::

::: {.step .qed}

Account for missing spectral directions.

::: pf

A trial Ritz maximum is a lower bound for the maximum; its residual guarantees an eigenvalue nearby, which need not be the extreme eigenvalue. An exact eigenvector of $\operatorname{diag}(1,10)$ with eigenvalue one already refutes that stopping rule. For small sizes verify $bI-M+H^{(2)}\succ0$ by interval Cholesky or validate a full approximate orthogonal diagonalisation by its residual and orthogonality defect. Alternatively split into a verified trial subspace and its complement with diagonal block upper bounds $a,c$ and cross-block norm upper bound $s$. Completing the quadratic form gives $(a+c+\sqrt{(a-c)^2+4s^2})/2$ as a global upper bound. An inexpensive complement bound is $1-\lambda_{\min}(H)$ from $\|\mathrm{Swap}_A\|=1$; it can be too loose to help. Lanczos may propose a better subspace or a shift but must still discharge the complement or the positivity test.
:::
:::
:::


::: {.statement title="7. Nearby states and subproblems"}

If $|R_f(\rho)-R_f(\sigma)|\le m_f(\|\rho-\sigma\|_1)$ and $L_\sigma$ has a proof, then $L_\sigma-m_f(t)$ is a lower bound whenever $t\ge\|\rho-\sigma\|_1$. Multiple such comparisons may be maximised. Exact local support compression preserves formation.
:::

::: proof

::: {.step #p7-s1}

Transfer a known interval.

::: pf

Subtract the continuity inequality. For entropy, [rf-continuity]{.node}, Statements 1–2 and [al-simplex]{.node}, Statement 2, allow $(\log_2d+3\sqrt{2d})\sqrt t$ with the full trace norm. Winter, Corollary 4, gives $v\log_2d+(1+v)h_2(v/(1+v))$ with $\delta=\|\rho-\sigma\|_1/2$ and $v=\sqrt{\delta(2-\delta)}$. The reference may take the smaller valid bound. The continuity shift can exhaust the entire lower value.
:::
:::

::: {.step .qed}

Apply a local isometry first.

::: pf

Any pure atom in a law of $\rho$ belongs to the tensor product of its marginal supports: its expected positive weight outside either local range is zero. Compression and expansion give inverse correspondences of preparations preserving nonzero Schmidt probabilities. Local flag branching from Statement 1 also permits hidden-basis searches, provided the actual outcome probabilities and conditional states are recomputed. Approximate block structure warrants a lower bound from the actual measurement even when exact equality of the original and dephased roofs cannot be asserted.
:::
:::
:::


::: {.statement title="8. Resolvent comparison with a Schmidt coefficient"}

Let $W$ be any Hermitian field, $\lambda>\lambda_{\max}(W)$, and $b$ an upper bound on the product maximum of $(\lambda I-W)^{-1}$. Every ray with largest Schmidt probability $p$ satisfies $y_W\le\lambda-p/b$. Any collection of such lines bounds all points $(y_W(z),S((P_z)_A))$; optimise the slope of a lower field after constructing the lines.
:::

::: proof

::: {.step #p8-s1}

Use a weighted inner product.

::: pf

For a closest product ray $a\otimes b'$ to $z$, squared overlap equals $p$. Weighted Cauchy–Schwarz bounds it by $\langle ab'|(\lambda I-W)^{-1}|ab'\rangle(\lambda-y_W)\le b(\lambda-y_W)$. Partial transposition supplies $b$ as in Statement 4. For a known non-product target class of Schmidt rank $j$ replace $p$ by the sum of the largest $j$ probabilities and use a rank-$j$ numerical radius upper bound.
:::
:::

::: {.step .qed}

Price the field conservatively.

::: pf

On a cell $p\in[l,h]\subset[1/d,1]$ use the packed entropy at $h$ from Statement 4 and the smallest of the lines at $l$, including the constant $\lambda_{\max}(W)$. For slope $\alpha\ge0$, the minimum of these cellwise lower prices plus $\alpha\operatorname{tr}W\rho$ is valid.
:::
:::
:::


## Cost of one candidate at local dimension 20

Here $N=d^2=400$, $r\le400$ and $N_2=r(r+1)/2\le80200$. A dense $400\times400$ complex matrix occupies 2.56 MB; each cubic-size kernel has dimension factor $400^3=64\,000\,000$ before arithmetic and replay constants. An SDP solver or a long search can call these kernels repeatedly.

| Family | Applicability | Principal work per candidate |
|---|---|---|
| Marginal and conditional entropy | Formation; pure local monotonicity suffices for the branching inequality | Two $20$-level marginal spectra and the smaller global or Gram spectrum of size $\min(r,400)$; forming the latter costs $O(Nr\min(r,N))$. |
| Partial transpose and realignment | The formation comparison of Statement 2; other costs require their own convex scalar minorant | One $400$-dimensional Hermitian eigensolve or SVD per norm, after forming the density. A local twirl with a supplied axis only needs amplitude contractions. |
| Support and majorization | Formation or an explicitly bounded Schur-concave pure cost | One thin $400\times r$ SVD followed by a $400$-dimensional bound for the partial transpose of the range projector. At full support the elementary cap is one and gives zero. |
| Convex statistics, logarithmic product fields | General convex-increasing comparison; the logarithmic field uses entropy data processing | One $400$-dimensional diagonalisation for a fixed positive direction, reused for all step sizes. Derivative search incurs additional cubic kernels. |
| Rank-one and correlated fields | Schmidt-invariant costs permitting coefficient-space minimisation; the displayed formulas use entropy | A $20$-dimensional target SVD and $O(400r)$ for overlap, then $O(20)$ per tangent. Complete coefficient-space subdivision is exponential in 19 variables. |
| Two-copy entropy or polynomial minorants | Every pure cost with an explicit symbol minorant on copies | At $r=32,64$ the symmetric dimensions are 528 and 2080. At full rank a dense operator takes approximately 103 GB; matrix-free Ritz proposals require a separate checked lower spectrum bound. |
| Local projections, filters and branching | Roof of a pure cost monotone on average locally; Wootters leaves use formation | Basis rotation $O(rd^3)$, then $10^2$ two-qubit outcome blocks. Each uses a four-row amplitude matrix. Any heuristic may provide the directions and all actual outcome probabilities enter the replay. |
| Continuity and finite template preparations | Any proved roof modulus; the finite designs here are specific to formation | One $400$-dimensional spectral distance calculation in general. With aligned square amplitude factors a Frobenius residual costs $O(N^2)$ after fitting the axes; the structured preparation stays implicit. |
| Support-ray caps | Any roof with a valid cap minorant; the amplitude and spectral bounds here use formation | One $d$-dimensional SVD per center, $O(d^3+rd^2+r^2)$. The optional eigenvalue cap also forms the $r$-dimensional compression. |
| Whole-spectrum moment floor | Any cost admitting a trace-polynomial minorant; the Hermite construction uses formation | The lift has side $\binom{N+r-1}{r-1}$ at copy order $N$. The full spectrum is checked. At $d=20,r=4,N=14$ this is 680. |

The trace norms take $O(N^3)$ operations and $O(N^2)$ memory. With factors, a supplied twirl axis costs $O(rd^2)$ for fidelity and $O(rd^3)$ for swap. A support SVD costs $O(Nr^2)$ for $r\le N$; an unresolved rank requires an enclosing larger support or dropping the bound. Pair-block Grams add $O(rd^2)$ after basis rotation. The dense two-copy construction costs $O(r^2d^3+r^4d^2)$ before its $O(r^6)$ eigensolve. A matrix-free application uses $O(d^4+Nr+r^2)$ storage and $O(N^2r+Nr^2)$ arithmetic by embedding two copies, swapping indices and projecting back. With purifications a feasible full trace-distance upper bound is $2\sqrt{1-|\langle\psi|\varphi\rangle|^2}$ by partial-trace contractivity.

## First numbers for the race

The resolvent grid returned zero on the full-rank draw. [Stored value and timing](../runs/al-lower/extra.json)

On the solver's full-rank $20\times20$ Wishart draw, the trace-norm test gives at least 0.00534 bit and the logarithmic product test gives at least 0.03890 bit against a recorded upper cost below 1.12515. Neither reaches silver. On the locally rotated $d=10,F=2/3$ isotropic fixture the lower side exceeds 2.00112. At $d=20$ the rotated isotropic and Werner values are recovered to within $10^{-8}$ bit in the replay arithmetic. At $d=20,r=32,64$ the unshifted two-copy purity floors are 1.95837 and 1.27737 bits against upper costs below 3.14023 and 2.83382. These comparisons use a rotated copy of the solver's preparation in the symmetric cases and the same seeded state in the random cases. The benchmark distinguishes transported numerical upper costs from validated lower-field evaluations. [Reference rows](../runs/al-lower/bench.json) · [Longer checks](../runs/al-lower/extra.json)

| Random $d,r$ | Best new lower | Previous lower in ladder | Solver upper |
|---|---:|---:|---:|
| 20, 400 | 0.03890 | 0.00000 | 1.12515 |
| 3, 9 | 0.02739 | 0.00000 | 0.07981 |
| 5, 25 | 0.03714 | 0.00000 | 0.13269 |
| 10, 100 | 0.03867 | 0.00000 | 0.36714 |
| 20, 2 | 3.19035 | 3.45165 | 3.59419 |
| 20, 4 | 3.08956 | 3.11397 | 3.54155 |
| 20, 8 | 2.85276 | 2.86945 | 3.43162 |
| 20, 16 | 2.48466 | 2.51089 | 3.32354 |
| 20, 32 | 1.95837 | 0.00000 | 3.14022 |
| 20, 64 | 1.27737 | 0.00000 | 2.83381 |

The rank-64 two-copy entry comes from `extra.json`, key `boson64`. The preceding table reports the individual replays. The race keeps an earlier lower bound whenever it is larger. The per-method values and timings, including zeros, are in the linked reference rows.

## What an entropy minorant loses before pricing

::: {.statement title="9. The preparation itself limits every minorant certificate"}

Fix any preparation $(p_i,z_i)$ of the actual input, with actual upper cost $U$. On each leaf of a cover use a minorant $m_C\le f$ on that leaf. For a common field and a lower bound $L$ obtained by taking the smallest of the leaf prices,
$$ U-L\ \ge\ \sum_i p_i[f(z_i)-m_{C(i)}(z_i)] $$
Equivalently, putting $\widetilde m(z)=\min_{C\ni z}m_C(z)$ gives $L\le R_{\widetilde m}(\rho)\le\sum_i p_i\widetilde m(z_i)$, since the shifted field lies below every regional minorant there. The displayed loss holds for **every** assignment of each atom to a leaf containing it. This holds for any pure cost, including after any further relaxation of the prices.
:::

::: proof

::: {.step .qed}

Average the pricing inequalities.

::: pf

$L-\operatorname{tr}W\rho\le m_{C(i)}(z_i)-y_W(z_i)$ for each $i$. The field cancels on averaging. Comparing methods that use different minorants requires computing their respective losses. At fixed purity $q$, the largest possible universal minorant is the least entropy of a probability vector with that purity. Its exact value can be computed without a mesh: enumerate supports with $u$ equal large and $v$ equal small probabilities. The constraints give $x=(1+\sqrt{v[(u+v)q-1]/u})/(u+v)$ and $y=(1-ux)/v$; keep feasible pairs and uniform supports. Indeed a minimiser exists, and on its positive support the gradients of mass and purity are independent unless it is uniform. Lagrange multipliers give $\ln p=a+bp$, with at most two positive roots. This argument also handles a third moment: dependence of the three constraint gradients forces at most two values, and independence gives $\ln p=a+bp+cp^2$, at most three by Rolle's theorem. For an affine purity minorant the exact lower convex envelope joins $(1/k,\log_2 k)$. At fixed pair sum $s$ the derivative of $H+b\sum p^2$ along a pair is $2b(2x-s)-\log_2(x/(s-x))$. For $s/2<x<s$ the ratio of the logarithm to $2x-s$ increases strictly (power series of $\operatorname{arctanh}$); an interior unequal stationary point is a maximum. Every minimiser is therefore uniform on its positive support; adjacent chords of the convex function $-\log_2 q$ give the stated polygon.
:::
:::
:::


The stored atom-loss measurement found purity-only losses of 0.089 and 0.268 bits on two $d=10$ preparations (full rank and rank eight). Both exclude 0.05 bit on those preparations even with exact pure pricing. That table bins purities; the enumeration above removes the binning. Two draws do not establish a probabilistic impossibility for all larger dimensions. [Measurement](../explore/lower-bounds/advisor-atom-loss.md)

::: {.statement title="10. Full-marginal Gibbs minorants with second- and third-order loss"}

Write $D=\sigma-\tau$, $\tau>0$, $\operatorname{tr}\tau=1$, $A=-\operatorname{tr}\sigma\ln\tau$, and $g=\sum_{ij}|\widetilde D_{ij}|^2(\ln t_i-\ln t_j)/(t_i-t_j)$ in an eigenbasis of $\tau$ (diagonal limit $1/t_i$). The logarithmic correction $\ln\operatorname{tr}\sigma^2\tau^{-1}$ is the Petz Rényi divergence of order two. The entropy lower bounds in **nats** are
$$A-g,\qquad A-\ln(1+\operatorname{tr}D^2\tau^{-1}),\qquad A-c(\eta)g\quad(-\eta\tau\preceq D\preceq\eta\tau,\ 0\le\eta<1),$$
where $c(\eta)=\int_0^1(1-s)/(1-s\eta)\,ds$. Their losses are at most $g$, $\ln(1+\operatorname{tr}D^2\tau^{-1})$, and $[c(\eta)-c(-\eta)]g$, respectively. For $\eta\le1/2$ the last loss is at most $4\eta g/9$; $g\le\|D\|_F^2/\lambda_{\min}(\tau)$. Divide by $\ln 2$ for bits. A regional upper bound on the subtracted quantity gives an affine minorant suitable for one-copy pricing.
:::

::: proof

::: {.step #p10-s1}

Compute the exact remainder.

::: pf

The Gibbs identity in nats is $S_{\rm nat}=A-D_{\rm rel}(\sigma\Vert\tau)$. Twice differentiating $\operatorname{tr}X\ln X$ along the segment gives $D_{\rm rel}=\int_0^1(1-s)g_{\tau+sD}(D,D)\,ds$. Indeed $D\ln_X[H]=\int_0^\infty(X+t)^{-1}H(X+t)^{-1}dt$ and $\operatorname{tr}X D\ln_X[H]=\operatorname{tr}H$. Use a limit at a singular endpoint. If $X\succeq a\tau$, then $g_X\le a^{-1}g_\tau$: vectorize the two resolvents, use order of tensor products of positive operators and change $t=au$. The reversed order gives the reverse inequality. Globally $a=1-s$ suffices; on the region sandwich the Hessian between the factors $(1\pm s\eta)^{-1}$. Their integrated difference is at most $2\eta\int_0^1s(1-s)ds/(1-\eta^2)$. In particular the first minorant is exactly the logarithm tangent in the exploratory note and is first-order tight, with leading loss $g/2$.
:::
:::

::: {.step .qed}

Verify the other Gibbs subtraction.

::: pf

In eigenbases of $\sigma,\tau$, with eigenvalues $p_i,t_j$, relative entropy is the average of $\ln(p_i/t_j)$ with weights $p_i|\langle i|j\rangle|^2$. Jensen bounds it by $\ln\operatorname{tr}(\sigma^2\tau^{-1})=\ln(1+\operatorname{tr}D^2\tau^{-1})$. All three minorants see the eigenvectors as well as the spectrum. In the first one, $g$ equals $\operatorname{tr}\sigma D\ln_\tau[\sigma]-1$; the quadratic part lifts to $\sum w_{ij}E_{ij}\otimes E_{ji}$ on the two $A$ systems, compressed to the symmetric square of the support. A tangent of the convex scalar $-\ln(1+x)$ also converts the second minorant to two-copy form. These are formation-specific arguments.
:::
:::
:::


::: {.statement title="11. A validated tree on reduced matrices, with a uniform price error at singular atoms"}

Let the support be any $V\subseteq A\otimes B$, and let $e(W)=\min_{z\in V,\|z\|=1}[S(\sigma_z)-y_W(z)]$. Cover the attainable reduced matrices by leaves. On leaf $C$ choose **one matrix** $T_C>0$ with $\sigma\preceq T_C$ throughout the leaf. Typically $T_C=M_C+(h_C+\delta)I$ where the trace-one Hermitian centre $M_C$ satisfies $\|\sigma-M_C\|_{\rm op}\le h_C$, and $\delta>0$ handles singular endpoints. On a nonempty leaf this is positive definite. Set $K_C=-\log_2 T_C$. With intervals $l_j\le a_j=\operatorname{tr}\sigma X_j\le u_j$, any real multipliers $\mu_j$ give the lower price
$$b_C=\lambda_{\min}\!\left(\Pi[(K_C+\textstyle\sum_j\mu_jX_j)\otimes I]\Pi-W\big|_V\right)-\sum_j\max(\mu_jl_j,\mu_ju_j).$$
Keep the maximum of this, the same expression at $\mu=0$, the parent floor, and any independently validated two-copy floor for the leaf. The minimum over live leaves is a valid global price. If $\operatorname{tr}T_C\le1+\beta$ on every live leaf, that minimum is within $\log_2(1+\beta)$ of the exact global price, up to spectral enclosure error. Empty leaves can be discarded by proof or retained if their positive bracket meets the same trace budget.
:::

::: proof

::: {.step #p11-s1}

Bound the loss at every marginal, including the boundary.

::: pf

Logarithm is operator monotone by its resolvent integral. Thus $S(\sigma)\ge-\operatorname{tr}\sigma\log_2 T_C$ (regularize singular $\sigma$). Their difference is $\log_2\operatorname{tr}T_C-D(\sigma\Vert T_C/\operatorname{tr}T_C)$. Nonnegativity follows by scalar Jensen in the eigenbases. Consequently this affine minorant has loss at most $\log_2(1+d(h_C+\delta))$ even when the tail contains exact zeros. For a positive reference with $\|\sigma-\tau\|_F\le h$ and $\lambda_{\min}\tau\ge a$, Statement 10 gives the alternate affine subtraction $h^2/(a\ln2)$ from the cross entropy, a quadratic regional rate. In the regime of one large Schmidt weight and a diffuse tail, directions within a small-eigenvalue space receive larger curvature weights; a large top eigenvalue alone gives no uniform lower bound on $a$.
:::
:::

::: {.step #p11-s2}

Show why a finite one-copy eigenproblem suffices for convergence.

::: pf

The multiplier terms are nonpositive on the leaf after subtracting their box maximum. This gives regional validity on every condensate. For the converse use $\omega=T_C/\operatorname{tr}T_C$. For **every** pure $z$ anywhere, $-\operatorname{tr}\sigma_z\log_2\omega-y_W(z)\ge S(\sigma_z)-y_W(z)\ge e(W)$. The unconstrained eigenvalue at $\mu=0$ is therefore at least $e(W)-\log_2\operatorname{tr}T_C$. The same argument applies to a cross entropy with a uniform quadratic regional subtraction. Taking the minimum proves the rate without any SDP dual attainment, two-copy spectral gap, or approximate purity of a relaxed optimiser.
:::
:::

::: {.step .qed}

Construct and refine the cover.

::: pf

Use an orthonormal traceless Hermitian coordinate system, and bisect one interval at a time. Half the Euclidean box diagonal bounds the operator radius. Discard boxes when an upper endpoint for $\lambda_{\min}(M_C)+h_C$ is negative. Otherwise enlarge the shift by its verified numerical error. Alternatively take the positive part of $M_C+h_C I$ plus $\delta I$ and check its trace. The root $T=I$ covers the whole state space. The count below assumes longest-edge uniform refinement interleaved with lowest-price splits, retention of parent floors, and pricing in the support of dimension $r$. Each such child requires one Hermitian eigenvalue and one $d$-dimensional logarithm. The reference instead bisects the longest coordinate of the lowest-floor box and prices in ambient dimension $d_A d_B$. With $n=d^2-1$ and initial coordinate widths at most two, a uniform sufficient leaf count at bit error $\epsilon$ is $(1+2d\sqrt n/(2^\epsilon-1))^n$ up to rounding levels. At $d=20$ there are 399 coordinates. This is a sufficient count, not a lower bound on adaptive trees. Full-space marginals include all $d$-state densities; even a ball of positive matrices has covering number at least $(R/h)^n$ at sufficiently small $h$ in its own norm by volume. No generic distributional count or minutes-to-gold theorem follows. For another concave marginal cost the same certificate needs an explicit family of affine majorants with bounded regional excess; subtract that excess and the same eigenvalue proof applies.
:::
:::
:::


**Reduced-marginal reference algorithm.** Start from the best portfolio field. Cache each leaf's validated price and its smallest-price ray; the ray gives a genuine trial upper price after evaluating its entropy. Split the least lower price, or stop when $\operatorname{tr}W\rho+\min_C b_C$ closes the required interval with the independently checked preparation. On a two-copy leaf add $\sum\mu_j\,\mathrm{lift}(\Pi[X_j\otimes I]\Pi)$ and subtract the same box maximum. For a lower purity cut $q\ge l$, subtract $s(q-l)$ with $s\ge0$. Optimising the multipliers can only improve a retained floor. An incomplete split must retain the parent until both children have bounds. Split proposals may use the marginal direction along which the atom loss is greatest. Every completed split has a replayable mathematical certificate. The reference actually bisects the longest coordinate of the lowest-floor box with FIFO ties. It uses $d-1$ independent diagonal and real/imaginary off-diagonal entries, including the dependent last diagonal in the radius, and prices in ambient dimension $d_A d_B$. The displayed uniform count applies to orthonormal coordinates and explicit uniform refinement. On two-qubit rank-one fields with slopes 0.5, 1.5, 3, 4095 splits left price gaps about 0.14, 0.18, 0.18 bit. On two qutrit fields the same budget with or without multiplier cuts produced exactly the root floor, with gaps about 1.216 and 0.211 bit. Seven splits at $d=20$ also gave no improvement. Use this implementation for small qubit examples or final refinement inside an already confined marginal region. It failed as a general lower-bound loop. [Independent probe](../reviews/al-lower-G.md)

::: {.statement title="12. A contact margin and an optimal field do not identify a two-copy ground space"}

On a qubit take $f=n_y^2+a n_z^2$, $0<a<1$, $\rho=I/2$. Here $n_i=\langle z,\sigma_i z\rangle$ are Bloch coordinates. At $W=0$ the two rays with $n_x=\pm1$ minimize $f$. The lowest eigenvector of the symmetric two-copy operator whose expectation on $z\otimes z$ equals $f(z)$ has squared overlap $1/2$ with each minimizing ray squared. Penalties from a positive operator partially transposed across the two copies (copy cuts) are valid additional certificates. They need no claim about a ground-space angle.
:::

::: proof

::: {.step #p12-s1}

Compute the ground vector.

::: pf

The antipodal $x$ rays achieve zero and $W=0$ is optimal. The true slack has strictly positive transverse curvature and positive margin off their neighbourhoods. On the symmetric Bell basis the lift $Y\otimes Y+a Z\otimes Z$ has eigenvalues $-1+a,1+a,1-a$. The first belongs to $\Phi^+$, whose squared overlap with each $|\pm x\rangle^{\otimes2}$ is $1/2$. Testing its ground projector separates every mixture of contact squares from the ground state by at least $1/2$ in trace distance. Even the gap $2(1-a)>0$ does not imply the proposed conclusion.
:::
:::

::: {.step .qed}

Describe what additional copy information buys.

::: pf

For $Y\succeq0$, the partial transpose of a pure square across the copies is positive, so subtract $Y^\Gamma$ from a lower-price operator before taking its minimum. The same holds for the reduced $A$ copies. In contrast any Hermitian operator with zero expectation on all squares restricts to zero on the complex symmetric square: expand the bihomogeneous polynomial in $z,\bar z$; all coefficients vanish. In particular $\mathrm{Swap}_A-\mathrm{Swap}_B$ gives no improvement there. Lifting a fixed $k$-body minorant to $N\ge k$ by symmetrised averaging only increases its spectral floor: every $k$-body reduction is an admissible positive symmetric $k$-body density. The accepted two-body and last-particle nodes give quantitative approach to mixtures of condensates as $N$ grows; the gap node computes a parity-dependent deficit in its balanced qubit example. They imply neither contact identification at $N=2$ nor useful large-rank constants from a margin alone (draft al-smoothed, Statement 9). Even for entropy there is degeneracy: on the antisymmetric two-qutrit support every pure marginal has eigenvalues $(1/2,1/2,0)$ (a $3$-dimensional skew matrix is the complex cross product with its coefficient vector; its two nonzero singular values coincide). The tangent at purity $1/2$ is constant on all squares, hence scalar on the symmetric square by polarization. All noncondensates are ground vectors too. Whether a stronger quantitative estimate holds for nondegenerate generic formation instances under additional assumptions on the lifted minorant remains open.
:::
:::
:::

## What survives the atom test

Let $p_1\ge\cdots\ge p_d$ be the Schmidt probabilities and $t=1-\sum_{i\le k}p_i$. A minorant adapted to a spread-out tail is
$$m_k=-\sum_{i\le k}p_i\log_2p_i-t\log_2t-t\log_2\left(\sum_{i>k}p_i^2/t^2\right).$$
For $t=0$ use the exact entropy. **Proof.** Grouping the tail is the entropy chain rule. Its residual loss is exactly $t[H(v)-H_2^{\rm Renyi}(v)]$ for $v_i=p_i/t$, nonnegative by applying Jensen to $-\log$ on a draw from $v$. It vanishes for a flat tail. Replacing the order-two entropy by Statement 9's exact minimum at the tail purity improves it. This estimate is independent of basis and is valid for formation. Verified eigenvalue intervals from each marginal cell and interval arithmetic on the displayed expression give a constant cell minorant, with a fallback of zero when the interval for $t$ contains zero. Use it with one-body multipliers; retain the affine cross-entropy bound to ensure the global convergence rate. A polynomial lower approximation of $-x\log_2 x$ can also see every eigenvalue: $x\sum_{j=1}^k(1-x)^j/(j\ln2)$ lies below it, with total error $\le d/[(k+1)\ln2]$ by summing the geometric tail. This needs up to $k+1$ copies and has a poor uniform degree at $d=20$.

Here are **numerical** weighted losses from actual preparations, in bits. Each entry is an obstruction for that minorant on that law, before any spectral relaxation.

| Preparation | Cost | Mean top weight | Exact fixed-purity loss | Keep top 1 + tail purity | Keep top 2 | Keep top 4 |
|---|---:|---:|---:|---:|---:|---:|
| Race suite $d=5,r=25$ | .12727 | .9844 | .01280 | .00401 | .00066 | .00000 |
| Race suite $d=10,r=100$ | .34185 | .9571 | .08432 | .01562 | .00718 | .00177 |
| Race suite $d=10,r=8$ | 2.28524 | .3848 | .27653 | .18575 | .11121 | .02735 |
| Solver $d=20,r=400$, 401 atoms | 1.12514 | .8412 | **.45689** | .06231 | **.04149** | **.02103** |
| Same state, expanded to 801 atoms | .73443 | .9075 | **.27542** | .03593 | **.02394** | **.01216** |

The earlier $0.95$–$0.98$ top weights describe the smaller full-rank draws. On the solver's full-rank $d=20$ preparation a minorant keeping two top eigenvalues passes the necessary 0.05-bit atom test; four leave more room to pay for pricing. The pricing of those eigenvalues across *all* pure states remains the unclosed part. For comparison, farthest-first grouping in marginal Frobenius norm and a grid of reference shrinkages give losses for the first Gibbs minorant of 15.862, 10.201 and 3.560 bits for 1, 16 and 64 reference groups on this draw. The logarithmic $\chi^2$ minorant gives .634, .621 and .546. With one fitted reference per atom both losses approach zero. These are fitted grouping trials, without any optimal-group-count or off-atom coverage guarantee. The code records the raw values, including roundoff near zero. [Atom checks](../src/al-lower/atom_checks.py) · [Measured losses](../runs/al-lower/atom-loss.json)

On the full-rank $20\times20$ random draw the **best validated interval in our stored records is $[0.03890592,0.73443095]$ bits**. With 400 starting rows the solver produced 401 atoms; our binary64 replay gives $U\le1.12514129$. With 800 starting rows and a requested 500-iteration phase budget it used 750 total iterations and produced 801 atoms in 312 seconds on two threads. The final search found a ray at reduced cost $-0.479$ bit (rounded), with stationarity residual $1.2\,10^{-3}$. Its cost survives the shared-code replay. The lower field closed at least 0.03890 bit; the larger preparation closed a further 0.39071 bit. Against the original width of 1.125145 the combined reduction is about 38.2%. The remaining 0.69553 bit is wider than silver. For the larger preparation, even the one-leading-weight tail minorant passes the necessary gold atom test; this still leaves its global pricing problem.

For the exact normalized binary input $G$, the preparation columns are $GQ$, with $Q$ the polar coisometry of the recorded frame. Thus they prepare the original $GG^\dagger$ exactly. The lower record stores $Z,t$ for the logarithmic product test. The replay also validates an obstruction for every purity-only minorant: at least **0.45682 bit** on the first exact preparation, and **0.27523 bit** on the improved one. For each column it encloses its mass, entropy and purity from below. At a rounded-down purity $q_0$ it constructs a feasible two-valued spectrum, enclosing its entropy from above. Take the vertex of its largest coordinate: $p(s)=(1-s)p+s e_1$. The initial entropy slope is $-\log_2p_1-H(p)\le0$ and concavity makes it decrease. Purity has slope $2[p_1(s)-\sum p_i(s)^2]/(1-s)\ge0$ for $s<1$ and ends at one. That entropy upper bound, combined with Statement 9, gives a validated lower bound on the atom loss under the rounding model. Consequently every purity-only lower bound on this input is at most **0.45920 bit**, independent of the preparation used to search for it. Gold against a future upper cost depends on the still unknown formation value. The reference does not assume the optimiser's printed atoms prepare its input exactly. [First interval and proof records](../runs/al-lower/coder20-interval.json) · [Improved interval and proof records](../runs/al-lower/coder20-expanded-interval.json) · [Replay](../src/al-lower/primal.py)

A direct tree run on the original extracted field helps explain the remaining gap. Its norm was 82.854, the smallest input eigenvalue $3.78\,10^{-8}$ and its unshifted numerical value 1.12514. Seven longest-edge splits, eight live leaves and 2.37 seconds later, the validated price floor was still $-25.9998$ (rounded for display), leaving the zero lower bound stronger than this candidate. This is measured performance of these first splits; there is no general minutes-to-gold impossibility theorem for adaptive trees. [Tree probe](../runs/al-lower/tree-probe.json)

**One error charge for the entire preparation.** For an unnormalised amplitude column $a$ let $\Phi(a)=\|a\|^2 S(\sigma_{a/\|a\|})$, with $\Phi(0)=0$. For coefficient matrices $A,B$ of two collections of columns,
$$\left|\sum_i\Phi(A_i)-\sum_i\Phi(B_i)\right|
 \le {2\sqrt d\over e\ln2}(\|A\|_F+\|B\|_F)\|A-B\|_F.$$
To verify it, differentiate the homogeneous entropy in singular-value coordinates. Its gradient norm is $2\|a\|\sqrt{\sum_j p_j(\log_2p_j)^2}\le4\sqrt d\,\|a\|/(e\ln2)$ because $\max_{0\le x\le1}x\ln^2x=4/e^2$. Zero singular values follow by continuity of $s\log s$; at the zero column homogeneity gives derivative zero. Summing squared gradient norms on all columns and integrating along the segment proves the displayed modulus. The upper replay charges the global polar-frame residual once using this estimate. Each nominal column entropy still receives its individual spectral and scalar rounding allowance.

**Copy-space and local refinements.** The fixed-density estimate of bo-twobody, Statement 1, gives two-body trace distance $\sqrt{r-1}/(N-1)$ to some mixture with the correct mean; bo-lastparticle, Statement 1, constructs a measure with that mean. In bo-gap the balanced Dicke example attains an energy deficit $1/(N-1)$ at even $N$ and $1/N$ at odd $N$. An angle to the *optimal contact mixture* would need more. A lower price off known caps can indeed use penalties, provided their signs are backed by actual inequalities on their domain and the cap proof covers all points removed. An expectation at a trial ray gives no such exclusion. The realignment estimate for a field follows immediately from the singular-value trace inequality applied to the reshuffled pure projector and field; it forgets their singular frames. Statement 3 includes the fields obtained by measuring in a test eigenbasis. Any PPT comparison density $\omega$ upper-bounds the entire PPT-relative-entropy lower method by $D(\rho\Vert\omega)$; for full rank take $\omega=(1-s)\rho+sI/d^2$, $s/(d^2(1-s))\ge-\lambda_{\min}(\rho^\Gamma)$. The logarithmic PPT product tests are bounded by this expression too, by the measurement argument of Statement 3. On the solver's full-rank draw the validated comparison gives $D(\rho\Vert\omega)\le0.216584$ bit at $s=0.482947$ (rounded). Even a perfect optimisation of the PPT-relative-entropy lower method would leave more than 0.90 bit against the original preparation and more than 0.51 bit against the expanded one. These bounds do not transfer to fields constrained only on separable states. [Copy-space example](bo-gap.tex) · [Fixed-density bound](bo-twobody.tex) · [Constructive measure](bo-lastparticle.tex)

The fitted two-copy reference evaluates arbitrary strictly positive spectra in proposed unitary axes, corrected by the polar factor, with explicit support compression and residual checks. It is intentionally dense for small ranks. The marginal tree can propose and verify multipliers from the violated observables of its one-copy trial eigenvector. [Fitted pricing](../src/al-lower/fitted_price.py)

::: {.statement title="13. A finite preparation for rotated symmetry lines, and transport to the actual input"}

For every integer $d\ge2$ an explicit finite list attains the formula for every isotropic and Werner state. The list can be generated one atom at a time. If the ideal template $\rho_0$ is full rank and the actual normalized amplitude factor $G$ is square, its preparation can be transported to give an explicit upper law for $GG^\dagger$. The upper cost differs from the ideal formula by at most $4\sqrt d\,\|G-\sqrt{\rho_0}\|_F/(e\ln2)$; any local axes for the template are allowed. A poor alignment simply gives a weak upper bound. This uses the formation formula for the template; transport applies to any pure cost with an appropriate homogeneous ensemble modulus.
:::

::: proof

::: {.step #p13-s1}

Build the two moments using finitely many phases.

::: pf

Choose an odd prime $q\ge d$ and $\omega=e^{2\pi i/q}$. With probability $1/(d+1)$ select a uniform computational basis ray. Otherwise choose $a,b$ uniformly modulo $q$ and the flat vector with entries $\omega^{aj+bj^2}/\sqrt d$, $0\le j<d$. This is a weighted complex projective 2-design, a finite measure reproducing the first two uniform projector moments. Klappenecker–Rötteler, Construction I and Theorem 3, describe quadratic-phase bases in odd prime-power dimension and identify complete mutually unbiased bases as 2-designs. Here the prime phases are restricted to $d$ entries with a compensating basis weight, including composite $d$. Terhal–Vollbrecht's isotropic optimal law twirls one ray; only two projector moments are needed to make it finite. [Klappenecker–Rötteler](../refs/klappenecker-2005-designs-quant-ph-0502031/paper.txt) The first moment is $I/d$. A fourth-order phase expectation vanishes unless $j+k=l+m$ and $j^2+k^2=l^2+m^2\bmod q$. Because $2$ is invertible, these fix both the sum and product of the pair, hence the multiset. The computational basis contribution adjusts the duplicate all-equal case. Thus $\mathbb E P^{\otimes2}=(I+\mathrm{Swap})/[d(d+1)]$. There is also a distribution on whole orthonormal bases with the same uniform-column moment: use the computational basis with weight $1/(d+1)$, otherwise multiply the Fourier basis by the random diagonal phases. For each column the extra Fourier phases cancel whenever the multiset matches.
:::
:::

::: {.step #p13-s2}

Prepare the isotropic state.

::: pf

Identify an amplitude matrix with its vector and write $|\Phi\rangle=\mathrm{vec}(I)/\sqrt d$. On the curved branch use $A=bI+(a-b)P$ where $a=\sqrt{\gamma(F)}$, $b=\sqrt{(1-a^2)/(d-1)}$. All $A$ have the desired cost and $\Phi$ overlap $F$. Partial transpose of the second factor of the moment identity gives $\mathbb E|\mathrm{vec}(P)\rangle\langle\mathrm{vec}(P)|=(I+dP_\Phi)/[d(d+1)]$. Expanding the quadratic expectation of $A$ therefore gives exactly the isotropic state. On the straight branch mix the transition-point law with $P_\Phi$. Below $1/d$, interpolate the product laws at $F=1/d$ and $F=0$. At zero choose $|u_i\rangle\langle u_j|$ with $i\ne j$ uniform in a sampled basis. Its mean is $(I-P_\Phi)/(d^2-1)$: the sum over all matrix units of their vector projectors is the identity, and the diagonal-unit sum follows from the same moment formula.
:::
:::

::: {.step #p13-s3}

Prepare the Werner state.

::: pf

For swap mean $w<0$ take $\alpha|u_i u_j\rangle+\beta|u_j u_i\rangle$, $i\ne j$ ordered uniformly in the sampled basis, with $\alpha^2+\beta^2=1$ and $2\alpha\beta=w$. The swap sectors have weights $(1\pm w)/2$; reversing $i,j$ cancels the cross term between the symmetric and antisymmetric components. In every basis the antisymmetric pairs form an orthonormal basis of the antisymmetric space. The symmetric off-diagonal pairs span the remainder of the symmetric space after subtracting $\sum_iP_{u_i}^{\otimes2}$; the subtracted sum has expectation $2\Pi_{\rm sym}/(d+1)$. Thus each sector is maximally mixed within itself. Every atom has the required binary entropy. For $0\le w\le1$ mix the $w=0$ ordered product law with the $w=1$ identical-factor law from the two-moment design. Apply the desired local unitaries to any of these preparations.
:::
:::

::: {.step .qed}

Keep the mean exactly when a fitted template is only approximate.

::: pf

Write $A_0$ for the ideal matrix of weighted columns. Then $Q_0=\rho_0^{-1/2}A_0$ satisfies $Q_0Q_0^\dagger=I$, so $GQ_0$ has exactly the input mean. Its coefficient-space distance from $A_0$ equals $\|G-\sqrt{\rho_0}\|_F$ by coisometry. Apply the joint homogeneous entropy inequality above. In our full-rank $d=20$ Werner example at most $(23^2+1)20\cdot19=201400$ columns are described by a short loop. The isotropic straight-branch example has at most $23^2+20+1=550$. Checking the ideal moment identity and the factor residual avoids visiting them. The template parameter and the recorded axes were fitted from the data (principal vector for isotropic, bottom partial-transpose vector for Werner). The mathematical field uses their exact polar factor. For arbitrary rectangular amplitudes first use a compatible full-rank square factor or an appropriately aligned purification; the square-factor residual stated here is the one the reference checks.
:::
:::
:::



On the rotated $d=20$ fixtures, binary64 replay of the finite preparations and lower fields gives **$[2.74862160,2.74862162]$** bits for isotropic and **$[0.46899559,0.46899560]$** bits for Werner, outward displayed. The stored widths before display rounding are below $6\,10^{-9}$ bit. This closes both ends on actual binary inputs, including their rounding away from exact symmetry. The receipt contains a short recipe for the transported preparation; the generator can stream its columns. For a general square amplitude gauge, try a right unitary before applying the same residual test. Both the template family and its local alignment may be guessed, since a poor guess only increases the residual allowance. [Eight validated intervals](../runs/al-lower/design-intervals.json) · [Preparation generator and check](../src/al-lower/design.py)

For the rotated $d=20$ fixtures mixed with full-rank noise, we streamed the transported preparation and evaluated every column. The following **validated width upper bounds** are displayed upward.

| Target half trace distance | Isotropic, 550 columns | Werner, 201400 columns |
|---:|---:|---:|
| 0.001 | 0.000010 | 0.000030 |
| 0.01 | 0.000872 | 0.002147 |
| 0.1 | 0.064177 | 0.116791 |

At 0.1 both reach silver; both smaller perturbations reach absolute gold. For a generated binary frame $\widehat Q$, accumulate its Gram matrix and bound $\|\widehat Q\widehat Q^\dagger-I\|$ by the residual plus the sum of batch multiplication and addition errors. Its polar is an exact coisometry and lies within that defect in operator norm. Stream the columns of $G\widehat Q$, the SVD residuals and homogeneous entropies; add the single joint modulus for all numerical errors. Rounded phases can be arbitrary proposals. Batched log evaluation uses $2\operatorname{atanh}u=2\sum_{k=0}^{17}u^{2k+1}/(2k+1)+R$, $|u|\le1/3$, $|R|\le2|u|^{37}/[37(1-u^2)]$ after binary exponent extraction. The receipt specifies the deterministic batch size. The Werner cost took 68–73 seconds per input, the isotropic cost under 0.2 second. The front end streams by default when the design has at most 4096 columns and the coarse width exceeds $10^{-8}$ bit; the configurable column budget or an explicit direct-template option handles longer lists. The cheaper root-distance formula remains a fallback. [Results](../runs/al-lower/design-noise.json) · [Streaming replay](../src/al-lower/direct.py)

## Pricing on the rays of a low-rank support

::: {.statement title="14. A support cap has a spectral floor and a second-order amplitude floor"}

Let $V:\mathbb C^r\to A\otimes B$ be an isometry onto the support. Identify $Vz$ with its amplitude matrix $A_z$, set $\sigma_z=A_z A_z^\dagger$, and write $g(z)=S(\sigma_z)-y_W(z)$. A cap centered at $c$ consists of $\sin\angle(c,z)=\sqrt{1-|\langle c,z\rangle|^2}\le\delta$. Its real dimension is $n=2(r-1)$. The following lower bounds hold on the entire cap.

1. With $T=\sigma_c+\delta I$, put $H=V^\dagger[(-\log_2T)\otimes I]V-W$. For each $\mu\ge0$ a lower bound is $\lambda_{\min}(H-\mu P_c)+\mu(1-\delta^2)$. If $\sigma_c\succeq aI>0$, one may instead use $T=\sigma_c$ and subtract $2\delta^2/(a\ln2)$.
2. Write $b=V^\dagger\operatorname{vec}(U\operatorname{diag}(-s_i\log_2s_i^2)R^\dagger)$ for $A_c=U\operatorname{diag}(s_i)R^\dagger$, using zero at $s_i=0$. Set $v=\|(I-P_c)(b-Wc)\|$, $D^2=2\delta^2/(1+\sqrt{1-\delta^2})$, $B=\min(1,s_1+D)$ and $k=3+\ln B^2$. A second floor is
$g(c)-2\delta v-D^2\max\{0,g(c)+\lambda_{\max}W+(k-1)/\ln2\}.$
It has quadratic error at stationary centers, including centers with a singular marginal.
:::

::: proof

::: {.step #p14-s1}

Spectral floor.

::: pf

The trace distance between the pure projectors is $\sin\angle(c,z)$, by diagonalizing their two-dimensional difference. Partial trace contracts trace distance, and a trace-zero Hermitian difference has operator norm at most half its trace norm. Hence $\sigma_z\preceq T$. Operator monotonicity of log gives the quadratic minorant, and $\langle z,P_c z\rangle\ge1-\delta^2$ proves the multiplier bound. Moreover the supremum in $\mu$ gives the *exact constrained Rayleigh minimum*: minimize $\operatorname{tr}HX$ over density matrices with $\operatorname{tr}P_cX\ge1-\delta^2$. A rank-$k\ge2$ extreme point would admit a nonzero Hermitian perturbation on its range satisfying both linear equalities ($k^2>2$). Small perturbations of either sign remain feasible. Thus an extreme optimum is pure. Strict feasibility gives SDP duality for $0<\delta<1$; the two endpoint values follow directly or by a limit. For the quadratic variant, tracelessness implies $\|\sigma_z-\sigma_c\|_F^2\le2\delta^2$ and Statement 10 bounds the relative entropy loss.
:::
:::

::: {.step .qed}

Amplitude floor.

::: pf

The scalar function $-s^2\ln s^2+ks^2$ has second derivative $2(k-3-\ln s^2)\ge0$ and nonnegative first derivative on $[0,B]$. Its sum over singular values is convex there. To see this, extend the scalar function linearly beyond $B$ and express it as a supremum of affine supports with nonnegative slopes. Sorting slopes and aligning singular vectors maximizes their linear functional by the singular-value trace inequality. This expresses the matrix function as a supremum of affine functionals and gives a supporting plane in any SVD, including repeated and zero singular values. Subtract the quadratic term again. For phase-aligned $z$ this yields
$S(\sigma_z)\ge S(\sigma_c)+2\operatorname{Re}\langle b,z-c\rangle-(k-1)\|z-c\|^2/\ln2.$
The unit norm identity $2\operatorname{Re}\langle c,z-c\rangle=-\|z-c\|^2$ accounts for the $-1$. Subtract the exact quadratic expansion of $y_W$. The radial part of $b-Wc$ is $g(c)c$ and the orthogonal part of $z$ has length at most $\delta$, proving the formula.
:::
:::
:::

::: {.statement title="15. Stopping, contact closure and the number of support boxes"}

For square local spaces and fixed $r$, the best-first support tree gives a valid lower price at every stop and converges to $e(W)$ as its budget grows. Suppose that outside specified contact neighborhoods $g\ge e(W)+m$ with $m>0$. There the mesh cost is controlled by $m$. At a center with smallest Schmidt **amplitude** $s_{\min}>0$, a validated tangent-Hessian floor $h>0$ and gradient norm upper bound $b_0$ close a whole geodesic ball of radius $t_0=\min(s_{\min}/4,h/(2K),1/4)$ at price $g(c)-b_0^2/h$. An explicit choice of $K$ is given below.
:::

::: proof

::: {.step #p15-s1}

A finite atlas.

::: pf

Use the largest coordinate $z_j$ as pivot and write $z=(1,u)/\sqrt{1+\|u\|^2}$ in that chart, up to permutation and phase. Each complex $u_k$ lies in the unit disk. Cover its real coordinates by dyadic boxes in $[-1,1]^n$. For box midpoint $u_0$ and half-width vector $h_C$, project the raw vector $(1,u)$ perpendicular to $(1,u_0)$. Its projected norm is at most $\|h_C\|$, and its norm is at least $\sqrt{1+\sum_k\min_C |u_k|^2}$. The ratio capped at one bounds the sine radius. Drop a box only when it is disjoint from a required disk. Replace a parent atomically by its feasible children with floors at least its own. The minimum live floor is always valid, and each evaluated center is a feasible trial ray even if a different chart owns it.
:::
:::

::: {.step #p15-s2}

Count and margin.

::: pf

Let $J=4\sqrt d/(e\ln2)+2\|W\|$ and $C=\log_2d+2\|W\|+2/\ln2$. The homogeneous entropy gradient bound above gives $2v\le J$. The coefficient of $D^2$ in Statement 14 is at most $C$. Thus every center floor loses at most $J\delta+2C\delta^2$ relative to its center. For $t>0$ use
$a(t)=\min\{1,t/(2J),\sqrt{t/(4C)}\},\qquad N(t)=r\,2^{n\max(0,\lceil\log_2(\sqrt n/a(t))\rceil)}.$
After this uniform refinement each floor is at least $e(W)-t$. Each full cycle of $n$ longest-edge splits halves all widths. Lowest-first expansion suffices: for a requested level below $e(W)$ all lower-floor boxes have bounded depth, hence only finitely many can be expanded. The convergence assertion uses exact arithmetic. In binary64 a midpoint can round to an endpoint. The current reference can then raise a chart-precision exception, including when a large budget is requested without a target. A finite-precision implementation can return the minimum of the live floors retained before that split. The argument gives a uniform bound of $2N(t)$ on tree nodes up to that stopping level, apart from batched overshoot. For centers with slack at least $e(W)+m$, radius $a(m)$ suffices to prune against the true minimum. An incumbent $e(W)+\xi$ suffices for literal pruning with $a(m-\xi)$ when $\xi<m$.
:::
:::

::: {.step #p15-s3}

A third derivative that remains usable at small Schmidt values.

::: pf

Along a unit-speed great circle $A(t)=A_c\cos t+A_v\sin t$ with $v\perp c$, use the Hermitian dilation $X=\left(\begin{smallmatrix}0&A\\A^\dagger&0\end{smallmatrix}\right)$. Its eigenvalues are $\pm s_i$ (and possible zeros on unused rectangular directions, for this derivative take square equal local dimensions). Then $S=\frac12\operatorname{tr}\phi(X)$, $\phi(x)=-x^2\ln(x^2)/\ln2$. Up to $t\le s_{\min}/4$, all singular amplitudes exceed $\alpha=s_{\min}/2$ by the perturbation bound $|s_i(A)-s_i(B)|\le\|A-B\|$. On $|x|<\alpha$ replace the even function by one with
$\phi''(x)=\phi''(\alpha)+[2(1-u^2)+5(1-u^2)^2]/\ln2,\quad u=x/\alpha.$
Its integral from zero to $\alpha$ equals $\phi'(\alpha)$; choose the integration constant to match the value at $\alpha$. Its third derivative agrees at the junctions. On $[-2,2]$ one may bound derivatives one through three by $M_1=18/\ln2,\ M_2=(16+4|\ln\alpha|)/\ln2,\ M_3=25/(\alpha\ln2)$. The first bound on the inner interval follows from $\phi'(\alpha)$ and $\alpha M_2$, or directly integrating the displayed quartic (there $|\ln\alpha|\alpha\le1/e$).

For Hermitian $X$ in its eigenbasis, the second trace derivative has coefficients $\phi'^{[1]}(x_i,x_j)$ and the third repeated derivative has coefficients $2\phi'^{[2]}(x_i,x_j,x_k)$ multiplying $Y_{ij}Y_{jk}Y_{ki}$. Here brackets are divided differences, with derivative limits at coincident nodes. For a monomial these identities follow by differentiating each matrix factor and cycling the trace. Uniform polynomial approximation of $\phi'''$ and integration three times extends them to this $C^3$ function. The coefficients have absolute values at most $M_2,M_3$, by the integral mean-value formulas. The absolute-value cyclic sums are bounded by products of Frobenius norms by Cauchy–Schwarz, also for mixed directions by differentiating with different increments. Each of $X',X'',X'''$ has Frobenius norm $\sqrt2$. The scalar field along the great circle has third derivative at most $8\|W\|$ by its frequency-two expansion. Thus
$K=\sqrt2 M_3+3M_2+\sqrt d\,M_1+8\|W\|$
bounds the absolute third derivative of $g$. In terms of a probability floor $\eta$ this scales as $1/\sqrt\eta$ at fixed $d,W$.
:::
:::

::: {.step .qed}

Closing a cap.

::: pf

Taylor expansion along each radial geodesic gives $g(t)\ge g(c)-b_0t+(h-Kt)t^2/2$. Completing the square gives the claimed floor. The code computes the real $2(r-1)$ tangent Hessian. In the Schmidt axes put $E=U^\dagger A_v R$, $J_v=E\,\mathrm{diag}(s)+\mathrm{diag}(s)E^\dagger$. Its directional value is
$2\sum_{ij}(-\log_2 s_i^2)|E_{ij}|^2-2g(c)-2\langle v,Wv\rangle
-\sum_{ij}|(J_v)_{ij}|^2\,\frac{\log_2 s_i^2-\log_2 s_j^2}{s_i^2-s_j^2}.$
Indeed $\sigma'=J_v,\ \sigma''=2(A_v A_v^\dagger-\sigma_c)$ and the derivative of log has the displayed divided differences (also from its resolvent integral). Polarization gives the matrix, with interval divided differences bounded upward in the subtracted positive Gram. An anchor is a candidate stationary ray where the tangent Hessian has a verified positive lower bound. Failed curvature tests drop this optional floor.

For a concrete condition-dependent count suppose the union of balls of radii $t_j/2$ covers the low-slack set $\{g<e+m\}$, and the closures on the **full** balls of radii $t_j$ are at least $e-\epsilon$. Taking $\delta_0=\min(a(m),\min_j\sin(t_j/2))$ and replacing $a(t)$ by $\delta_0$ in $N(t)$ bounds the uniform pre-closure cost. A near center's whole box is then inside its outer ball by the angular triangle inequality. If anchors are exact stationary minima, this count is independent of tolerance. For numerical anchors the residual cost is explicit: $b_0^2/h$ plus center rounding. Without these margin and containment hypotheses only the uniform $N(\epsilon)$ bound is asserted.
:::
:::
:::

**Implementation and field improvement.** The binary support basis is interpreted as the polar factor of $G R^{-1}$ for the computed triangular QR factor $R$. Validate its distance to the nominal $Q$ via $\|G-QR\|/\sigma_{\min}(R)$, $Q^\dagger Q-I$ and polar correction. This keeps the exact input range. At each center the SVD is a proposal: use the exact polar frames with the printed singular values as a nearby amplitude, and apply the convex supporting plane *there*. Its distance to the physical center and the frame defects pay for the value and linear terms. No derivative of log at zero enters. In curvature replay the same perturbation changes the ambient second trace derivative by at most $M_3$ times the dilation displacement per pair of unit directions, and its direction slots by $M_2$ times their displacements; the additional radial term uses $M_1,M_2$. The implementation adds the corresponding Frobenius and arithmetic allowances before the Hessian eigenvalue test. The complete finite master gives an upper law via polar coisometry and a candidate dual field. A ray of small slack adds the constraint $\langle z,Wz\rangle\le S(\sigma_z)$ to that master. Re-solving improves its sampled dual model; keep the best validated endpoint over fields since the new field needs fresh global pricing. With exact complementary master multipliers and an exact law, $\operatorname{tr}W\rho=U$ so the whole gap is $-e(W)$. The replay uses the actual trace and preparation cost separately. [Support atlas and cap floors](../src/al-lower/support_caps.py) · [Curvature closure](../src/al-lower/cap_curvature.py) · [Master and replay](../src/al-lower/cap_benchmark.py)


::: {.statement title="16. A whole-spectrum polynomial floor can close the root"}

For distinct positive trial numbers $t_1,\ldots,t_j$, let $p$ have degree at most $2j$, with $p(0)=0$ and the same value and first derivative as $\phi(x)=-x\log_2x$ at every $t_i$. For any support isometry and Hermitian field, the least eigenvalue of the $N$-copy symmetric lift of $\operatorname{tr}p(A_z A_z^\dagger)-y_W(z)$ is a global price floor for $N\ge2j$. It can be installed on **every** cap before the first split. Any heuristic may select the nodes or field. This bound uses all Schmidt probabilities and depends on no lower bound for the smallest one.
:::

::: proof

::: {.step #p16-s1}

Scalar minorant.

::: pf

Confluent interpolation leaves error $\phi^{(2j+1)}(\xi)x\prod_i(x-t_i)^2/(2j+1)!$. Indeed subtract a suitable multiple of that monic polynomial to produce an additional zero at $x$, then apply repeated Rolle including the derivative conditions. The derivative of order $2j+1$ is positive on the positive half-line. At the endpoint zero, continuity suffices for Rolle’s theorem; every derivative in the remainder is evaluated in the interior. Thus $p\le\phi$ on all $x\ge0$. Rounding each coefficient downward preserves this inequality. On any fixed compact positive interval the product-of-distances remainder explains the advantage of matching several spectral scales. Tightness depends on the nodes and on spectra away from the contact rays. A node near zero can make the interpolant fall steeply elsewhere. On the weakly entangled two-qubit cases in the round-two review the resulting roof floors were vacuous.
:::
:::

::: {.step #p16-s2}

Constructing the lift without physical copies.

::: pf

Every real-valued polynomial of bidegree $(k,k)$ is the expectation of a unique Hermitian matrix on $z^{\otimes k}$: the occupation monomials identify its entries. Its least eigenvalue bounds the price from below. Write $A(z)=\sum z_i V_i$ with $V_i$ the support amplitude matrices. For the $k$th moment form the alternating product of $k$ factors $A,A^\dagger,A,\ldots$. Its Frobenius norm squared is $\operatorname{tr}(AA^\dagger)^k$. Collect its matrix coefficients $C_{ab}$ at monomials $z^a\bar z^b$ by multiplying one factor at a time. In the squared norm, $\operatorname{tr}C_{ab}^\dagger C_{uv}$ contributes to row $a+v$, column $b+u$. Divide by the occupation weights $\sqrt{\binom{k}{a+v}\binom{k}{b+u}}$: coordinates of $z^{\otimes k}$ in the orthonormal symmetric basis are $\sqrt{\binom k\alpha}\,z^\alpha$. This gives the Hermitian matrix of the exact symbol. Its dimension is $\binom{r+k-1}{k}$. Raising an order from $n$ to $n+1$ adds its entry $M_{\alpha\beta}$ at $(\alpha+e_i,\beta+e_i)$ with weight $\sqrt{(\alpha_i+1)(\beta_i+1)}/(n+1)$ for each $i$. This is the compression of $M\otimes I$ to the symmetric subspace, a positive unital map. It preserves expectations on $z^{\otimes n}$ when raised to $z^{\otimes(n+1)}$ and contracts the operator error. Sum the lifted moments with their signed coefficients and subtract the lifted field. Every condensate expectation dominates the lowest eigenvalue; any validated spectral lower enclosure suffices.
:::
:::

::: {.step .qed}

Arithmetic and stop.

::: pf

The reference constructs each polynomial operator for the exact *binary* near-isometry $Q$ before transferring its entropy back to the exact support. Even on this slightly unnormalized amplitude the scalar minorant holds. The ambient function $-\sum s_i^2\log_2s_i^2$ has gradient singular values $-2s_i(\ln s_i^2+1)/\ln2$ and norm at most $10\sqrt d+10$ for $\|A\|_F\le1.01$. This pays for $\|V-Q\|$ once. Each coefficient multiplication propagates its Frobenius residual and the dot-product error; each Gram entry uses $\|C_i\|e_j+\|C_j\|e_i+e_i e_j$ plus product and accumulation rounding. The assembled matrix receives the Frobenius norm of the entrywise error. Signed polynomial coefficients multiply these bounds by their absolute values. A complete spectral frame residual then encloses the smallest eigenvalue. The degree-four alternative recovers the same operator from an overdetermined list of symbol evaluations; a validated least singular value of the sampling matrix converts their residuals to a Frobenius coefficient error. Sampling alone would supply no lower endpoint. [Exact coefficient contractions](../src/al-lower/moment_caps.py) · [Sampling-frame cross-check](../src/al-lower/polynomial_price.py)
:::
:::
:::

**Nine matched draws.** The input is the normalized binary Wishart factor from seed $20261210+1000d+r$, using the deterministic complex Wishart generator in the benchmark; rank three extends the same convention. “Cap L” uses no polynomial floor. At rank four we stopped that tree after 34,996 splits. “Polynomial L” uses degree eight and 14 copies (side 15, 120, or 680). “Seconds” is the measured proposal-plus-price time for the polynomial, excluding the separately computed upper law. All endpoints are validated binary64, outward displayed. The tests compare the contracted symbols with the Schmidt power sums and exercise both boundary and positive-curvature examples.

| $d$ | $r$ | Cap L | Splits | Cap seconds | Polynomial L | U | Width at most | Polynomial seconds |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 1.63613 | 254 | 0.05 | 1.66890 | 1.68146 | 0.01256 | 0.60 |
| 5 | 3 | 1.32202 | 29597 | 2.14 | 1.34057 | 1.37202 | 0.03144 | 1.94 |
| 5 | 4 | 0.25056 | 34996 | 4.43 | 1.33266 | 1.36375 | 0.03109 | 6.23 |
| 10 | 2 | 2.50887 | 382 | 0.11 | 2.52852 | 2.54894 | 0.02042 | 0.94 |
| 10 | 3 | 2.44134 | 60637 | 7.16 | 2.46561 | 2.49129 | 0.02567 | 1.97 |
| 10 | 4 | 1.12441 | 34996 | 7.66 | 2.37704 | 2.42409 | 0.04705 | 3.55 |
| 20 | 2 | 3.55496 | 382 | 0.37 | 3.57936 | 3.59419 | 0.01483 | 1.72 |
| 20 | 3 | 3.51904 | 98205 | 52.39 | 3.54969 | 3.56902 | 0.01932 | 3.47 |
| 20 | 4 | 2.11570 | 34996 | 16.77 | 3.51936 | 3.54228 | 0.02292 | 3.17 |

For comparison an early fixed-node degree-four trial gave only 2.79505 bit at $d=20,r=4$ even at order 18; fitting the spectral nodes matters. [Fixed-node trial](../runs/al-lower/caps-polynomial.json) Every row reaches absolute gold using the whole-spectrum floor. The rank-four $d=20$ run reached gold already at degree six and 14 copies. Degree eight reduced the width below 0.023 bit. Using the best of these portfolio floors at the root requires **zero splits** to return gold on all nine draws. Without that floor, rank two reached gold in 254–382 splits, rank three required 29,597–98,205, and rank four missed silver on all three within the displayed tree budget. The nine positive-Hessian anchors on each rank-three draw improved zero leaf floors: their validated radii were smaller than the terminal mesh. Here the observed gain came from the amplitude tangent and then the polynomial, independently of the curvature asymptotics. The timings exclude upper-frame fitting. Use the root-replay data to time pricing with saved inputs. This is one seed per size and does not establish a typical-instance probability or an iteration bound at larger rank. [Cap receipts and timings](../runs/al-lower/support-caps.json) · [Polynomial proposals and levels](../runs/al-lower/caps-moments.json) · [Node fitting and replay](../src/al-lower/moment_benchmark.py)

## High rank and the full-rank Ginibre draw

**A concave minimization in $d^2$ real variables.** Put $K=-\log_2\tau$ and $H(K)=V^\dagger(K\otimes I)V-W$. Minimize $\lambda_{\min}H(K)$ over $\operatorname{tr}2^{-K}\le1$. This equals $e(W)$ as an infimum: on each ray minimizing cross entropy gives $S(\sigma_z)$ by $D(\sigma_z\|\tau)\ge0$, with a positive approximation for a singular optimizer. Normalizing $2^{-K}$ only decreases $K$. Eigenvalue minimization commutes with the infimum over $K$. The feasible set is convex since the trace exponential is convex (its second directional derivative is an integral of squared Hilbert–Schmidt norms); the objective is concave by the Rayleigh formula.

A convergent outer approximation can use only finite-dimensional linear cuts. Smooth $\sigma$ to $(1-\eta)\sigma+\eta I/d$ for $0<\eta<1$. Then $0\preceq K\preceq bI$, $b=\log_2(d/\eta)$, and the extra cross entropy is at most $c_\eta=-\log_2(1-\eta)$ by log monotonicity on the support. Start with a bounded coordinate box containing this matrix interval. Add cuts $0\le v^\dagger K v\le b$ and tangent halfspaces $\varphi(K_0)+\langle\nabla\varphi(K_0),K-K_0\rangle\le1$ for $\varphi=\operatorname{tr}2^{-K}$. Every smoothed feasible $K$ satisfies each cut. A concave function on a compact polytope attains its minimum at a vertex. The **least lower eigenvalue enclosure over all vertices minus $c_\eta$** is a price floor. Compactness proves convergence for nested dense tests (any limit point outside violates a cut strictly), followed by $\eta\downarrow0$. A reduced state from a trial atom supplies a feasible $K$ and an upper price. Its tangent can add a valid outer cut. Removing a region merely because it lacks trial atoms would invalidate the lower bound. Vertex enumeration and the ambient 400 real coordinates at $d=20$ leave no demonstrated advantage over searching the rays at low rank. At rank 400 the ray dimension is 798; neither cover has a usable measured count here.

**A genuine hierarchy, and what its first levels cost.** Statement 16 already prices a spectral polynomial through symmetric copies. More generally the lower polynomials $x\sum_{j=1}^k(1-x)^j/(j\ln2)$ converge uniformly for $x\in[0,1]$ after summing over at most $d$ eigenvalues, with error at most $d/[(k+1)\ln2]$. Here is also a convergent moment construction for the *ordered-tail* minorant $m_k$, whose small loss was measured above. Introduce the real and imaginary parts of $z$ and of a $d\times d$ unitary $U$, and ordered Schmidt probabilities $p_i$. Impose $\|z\|=1$, $U^\dagger U=I$, $\sigma_z U=U\operatorname{diag}(p)$ and $p_1\ge\cdots\ge p_d\ge0$, with $\sum p_i=1$. These polynomial constraints on a compact box describe exactly the desired graph, including degeneracies. The function $m_k$ on the ordered simplex is continuous at zero tail because the normalized tail entropy correction is bounded by $t\log_2 d$. Use polynomial minorants with verified uniform error there. For example extend the function to the enclosing cube by nearest-point projection onto the ordered simplex, then form its tensor Bernstein polynomial. Subtract a uniform error bound obtained from interval subdivision of the cube; near $t=0$ use the explicit tail bound. Projection onto a simplex cut by order inequalities is piecewise affine. Continuity and uniform convergence allow error tending to zero. At fixed $k$ this prices $m_k-y_W$; increasing $k$ to $d$, or using the full entropy polynomial, prices $g$ itself.

For completeness a moment SDP can enforce these constraints without presuming exactness at any finite order. Affinely rescale the real cube to $[0,1]^s$. At order $\ell$ introduce moments through degree $2\ell$, with constant moment one, absolute moment bounds one and a positive semidefinite moment matrix. Require the functional to be nonnegative on every box Bernstein basis monomial $\prod x_i^{a_i}(1-x_i)^{b_i}$ within degree, and impose the same inequalities after multiplication by each graph inequality; impose zero for graph equalities times all admissible monomials. True evaluation at any feasible point meets all constraints. Optimizing the polynomial objective gives a lower bound (numerically, use a validated dual-feasible value). To see convergence take a diagonal subsequence of optimizers, possible because all moments are bounded. The limit functional is nonnegative on every polynomial positive on the cube: the coefficients of a fixed polynomial in increasing tensor Bernstein degrees converge uniformly to its values at the grid (for a monomial these coefficients are falling-factorial ratios). Apply this also to a nonnegative polynomial plus a positive constant tending to zero. The functional has sup-norm at most one by testing $\|p\|_\infty\pm p$ and extends by polynomial density to integration against a probability measure. The localizing constraints, tested against nonnegative continuous functions by the same approximation, place that measure on the graph. Its objective cannot be smaller than the graph minimum. This is a Bernstein/Handelman-type linear hierarchy on the cube with localizing products. The argument above proves convergence directly from Bernstein approximation and uses only the linear moment constraints. The positive semidefinite block is optional for convergence. No low-order accuracy guarantee follows.

For $d=20,r=400$ the first symmetric sides are 400, 80,200 and 10,746,800. Even degree four at native copy order has side $\binom{403}{4}>10^9$ and a single unstructured two-copy dense complex matrix needs about 103 GB. The explicit ordered graph starts with $2r+2d^2+d=1620$ real coordinates, giving $\binom{1622}{2}=1,314,631$ monomials already through degree two. Restricting to symmetric polynomials or enforcing moment identities for $p$ alone reduces variables but can require powers through $d$ to fix the spectrum. The first, one-body levels omit the correlations which $m_k$ was designed to retain. The atom test establishes necessary accuracy for the minorant; it gives no upper bound on this relaxation loss. Neither hierarchy has a demonstrated gold full-rank level within minutes.

**What random-state theory predicts.** Lancien *et al.*, Supplement A, Theorem 1 (A1), concentrate formation near $\log_2d-1/(2\ln2)$ for induced states with environment size $s\le C d^2 t^2/\log^2 d$ at error $t$. This restriction is decisive: it does not yield a small additive tolerance on the square Ginibre ensemble $s=d^2$. Theorem 2 (A2) treats ordinary relative entropy of entanglement for $C d\log(1/t)/t^2\le s\le d^2$, concentrating around $2\log_2d-\log_2s+s/(2d^2\ln2)$. At $s=d^2$ the displayed center is exactly $1/(2\ln2)$, about 0.721 bit. The concentration about it is asymptotic. The unspecified constants and tail probability do not enclose this particular $d=20$ draw. No equality with the measured relative entropy follows. In the overlapping asymptotic range, e.g. $s$ of order $d^2/\log^3 d$ at fixed error, the two concentrations imply a growing separation between formation and $E_R$ with high probability. At $s=d^2$ the cited results do not settle whether the separation on the draw is small or large. [Primary paper, Supplemental Theorems 1–2](../refs/lancien-2016-monogamy-1604.02189/paper.txt)

The full-rank result from the replayed files is **$[0.03890592,0.73443095]$ bits**. The upper end fell with preparation size; the 801-atom search still exhibited a negative reduced cost. The 0.216584-bit comparison ceiling applies to fields normalized on **PPT** states. Its comparison density is only shown PPT. Using the separable comparator $I/400$ instead gives $E_R\le\log_2 400-S(\rho)$, numerically about 0.7213 on this input. Another admissible comparator is the mixture of the Schmidt-dephased atoms of any preparation. A finite-basis measurement can only lower quantum relative entropy by pinching. The unrestricted product-test supremum equals the **measured** separable minimum, which may fall below $E_R$. None of these ceilings is an attained lower endpoint. Current evidence gives no full-rank route to gold on this draw and no impossibility theorem for a better lower field or a cheaper upper law. [Current interval](../runs/al-lower/coder20-expanded-interval.json) · [PPT comparison](../runs/al-lower/extra.json)

## Implementation and replay

The one-call reference accepts a physical density or amplitude factor and either entropy or a bounded pure cost with an upper enclosure on amplitude balls. A custom lower-field callback can operate directly on the original input. The generic local-branch combiner accepts signed child lower bounds and outward probability intervals, conditional on the cost's pure-state monotonicity. [Cost protocol](../src/al-lower/costs.py)

The entry point returns an interval, the algebraic preparation, the winning lower proof and wall time, and accepts additional candidate methods. On a density it propagates square-root error for the upper law and the verified trace-distance allowance for the lower bound. On a factor the preparation acts directly on its exact normalization. [One-call entry point](../src/al-lower/interface.py)

Run the test directory with the project's light wrapper. Run the benchmark and extra timing scripts separately; rerun the stored $d=20$ endpoints with `bin/light -- .venv/bin/python -B src/al-lower/primal.py` from the repository root. Append the argument `expanded` for the smaller upper endpoint; run `src/al-lower/design.py` for the finite-template intervals. The named input is the exact normalisation of the deterministic binary factor returned by the fixture generator. The compressed records contain a field direction and a coisometry proposal. Replay validates both using eigenvector and orthogonality residuals and outward scalar log intervals. This assumes ordinary binary64 kernels with the stated dot-product error model. Other benchmark upper costs imported from the solver are identified as numerical. The portfolio comparisons and full-suite Pareto tables are in [al-race]{.node}. For an independent atom-loss rerun on this state, ask the solver for its ensemble on random seed 20281610, one start, 150 iterations, 400 initial rows and one pricing round with four starts; store its JSON in `scratch/al-lower/coder20-atoms.json` before running the loss script. The expanded run uses 800 starting rows and 500 iterations on two threads with the other settings unchanged, saved as `scratch/al-lower/coder20-expanded.json`. The other three loss rows use the stored marginal preparations from the portfolio benchmark. [Methods](../src/al-lower/api.py) · [Tree](../src/al-lower/marginals.py) · [Suite](../test/al-lower/test_bounds.py)

## On the circle and sphere

For a two-component Schmidt vector, purity specifies the unordered pair and hence its entropy; the atom obstruction from purity alone vanishes. For a commuting two-level marginal the metric in Statement 10 is the classical sum $\sum_i D_{ii}^2/t_i$. On the real projective circle, three uniformly spaced ray angles modulo $\pi$ reproduce its second projector moment by cancellation of the second and fourth angular harmonics (the real moment differs from the complex one). On a rebit, each leaf cuts a circle by projected one-body intervals. At support rank two the support caps are discs on its Bloch sphere. On a complex qubit the analogous coordinates are the three Bloch coordinates of its marginal, $\sigma=(I+n\cdot\boldsymbol\sigma)/2$, and a Euclidean Bloch ball of radius $h$ has operator radius $h/2$. Symmetric two-copy pricing already has dimension three at support rank two. The Bell counterexample in Statement 12 distinguishes positive transverse curvature on this sphere from positivity of its three-dimensional lifted operator.

The polynomial rebit baseline is rb-toeplitz, Statements 1 and 3: a nonnegative circle trigonometric polynomial factors as a modulus square, giving a Toeplitz roof certificate. For the complex two-qubit rank-two support, qb-formation, Statements 2–3, gives the exact chord and the associated plane. The general portfolio is useful where those exact reductions do not apply.

Reproduce the cap ladder with `cap_benchmark.py --limit 35000`, then `cap_benchmark.py --replay --r 3 --limit 350000`. Run `moment_benchmark.py` for rank four, and `--r 2 --degrees 8` or `--r 3 --degrees 8` for those ranks. The fast replay `moment_benchmark.py --root-replay` uses the saved nodes, fields and frames. Run each under `bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python` with script paths under `src/al-lower/`. The roof entry point accepts `options["support_caps"]` with a logical Hermitian field and the same tree options. On rounded density input, `hermitian_part=True` selects the computed Hermitian part as the physical matrix, conditional on positivity, and reports its distance from the input. [Root replays](../runs/al-lower/caps-root-replay.json)

## Prior work and scope

Chen–Albeverio–Fei supply the norm comparison; Terhal–Vollbrecht, Wang and coauthors, Vollbrecht–Werner and Wootters supply the scalar mixed-state values. Ruskai supplies data processing and Winter's Corollary 4 supplies the continuity estimate. Local monotonicity and the conditional-entropy minorant are established tools. Statement 16 combines ordinary confluent Hermite interpolation and the occupation-basis lift of bo-lift with explicit low-rank contraction and spectral-error bounds. Its architecture is older. Tóth, Moroder and Gühne (arXiv:1409.3806), Eq. (10), write the roof of a polynomial cost as a minimum over symmetric, fully separable states of $N$ copies with one-copy marginal $\rho$. Van Cleemput, Gühne and Rico (arXiv:2610.37785) put a polynomial under the entropy (Eq. (22)), relax the $k$-copy problem with the marginal fixed to a semidefinite programme on the symmetric subspace with partial-transpose constraints (Eq. (17)), prove convergence (Results 1 and 5), and reduce the matrix side to $\binom{k+r-1}{k}$ at rank $r$ (§V); they fit the polynomial on a grid of spectra and subtract a grid error computed numerically (§VIII), and solve with an interior-point solver at its default tolerances (App. I). What Statement 16 has beyond them is the eigenvalue form without partial-transpose constraints, the proved minorant, and the binary64 replay; the lower bound from a field below the cost is Audenaert and Braunstein (quant-ph/0303045), Eq. (3), and Eisert, Brandão and Audenaert (quant-ph/0607167), Eq. (23). The regional global-price error in Statement 11, its one-copy baseline, the atom-loss comparison, and the explicit contact-ground counterexample are the arguments developed for this portfolio. No priority claim beyond this repository is made. The natural objects to retain are a preparation for the upper side and the checked field, branch tree or local operation for the lower side. There are no proposed changes to the common dictionary.

## Is this the natural form?

For the logarithmic family the natural object is the measured relative entropy to a specified compact convex comparison set. This identifies the best achievable value before choosing a search strategy. For pricing on a low-rank support the natural decision is whether a single root floor closes the actual interval. A whole-spectrum polynomial can do that even when the cap tree alone requires tens of thousands of regions. The tree remains a convergent fallback for a field or pure cost whose global floor is too weak.

## For the coder, now

1. On a low-rank input save the physical factor, an upper coisometry and the field in its specified support basis. Price a degree-six or degree-eight Hermite minorant of the *whole Schmidt spectrum*, then raise the copy order within the symmetric dimension budget. For the $d=20,r=4$ fixture, degree eight at order 14 gives $[3.51936,3.54228]$ in the binary64 model. Verify the smallest eigenvalue and the coefficient error before shifting the field. [Reference](../src/al-lower/moment_caps.py)
2. At ranks two and three try the cheap support caps as well. Split the least lower price and retain the parent until both children have bounds. Curvature can be tested at stationary candidates. Track the number of floors it actually improves. Send new low-slack rays back to the finite master. Preserve the best lower endpoint across fields. [Search](../src/al-lower/support_caps.py)
3. At full rank race trace norms, conditional entropy, aligned Werner, and the logarithmic PPT test. For a fitted template call the direct streamed upper evaluation when the coarse root-distance allowance dominates the width. The reduced-marginal tree is for qubit examples or tightly pre-confined regions. [Template replay](../src/al-lower/direct.py)
4. On the full-rank draw, collect more upper atoms and replay the resulting frame. Every purity-only lower endpoint is at most 0.45920 bit on this input. Keeping the top four probabilities passes the atom-loss screen, but pricing that function at rank 400 remains open. Report the validated interval separately from search estimates and family ceilings.
