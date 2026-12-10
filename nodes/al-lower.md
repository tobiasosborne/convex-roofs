---
id: "al-lower"
title: "Lower certificates from local information"
status: "draft"
depends: "[al-simplex]{.node}, [rf-duality]{.node}, [rf-continuity]{.node}, [bo-lift]{.node}, [bo-twobody]{.node}, [bo-gap]{.node}, [bo-lastparticle]{.node}"
source: "nodes/al-lower.md"
---

A preparation certifies the upper endpoint. The lower endpoint is the largest of the replayed bounds below. A search may propose a basis, a filter, a test observable or a two-copy field. The checked inequality holds for each such choice. Spending more time on the wrong proposal can lose time but cannot raise the certified value above formation.

::: {.hyp #H1}

The input $\rho$ is positive, of trace one, on $A\otimes B$, with local dimensions $d_A,d_B$ and support rank $r$. Write $d=\min(d_A,d_B)$, $N=d_A d_B$. Cost is the entropy in bits of the pure-state marginal unless a statement specifies another $f$. An amplitude factor $G$ denotes $GG^\dagger/\operatorname{tr}GG^\dagger$; columns reshape to $d_A$ by $d_B$ matrices. Only the square-local case is required of the numerical portfolio below. A validated upper endpoint also requires a preparation of the correct original mean.

:::

::: {.statement title="1. Marginals, local measurements and branching"}

Conditional entropy gives $E_F\ge\max(0,S(\rho_A)-S(\rho),S(\rho_B)-S(\rho))$. For each local measurement tree, $E_F(\rho)\ge\sum_j p_j L_j$, where $L_j$ is any valid bound for the normalised state at leaf $j$. For any pure cost with average local monotonicity on pure rays, its roof obeys the same tree inequality.
:::

::: proof

::: {.step #p1-s1}

Discard a classical label.

::: pf

Attach the classical preparation label to each atom. Concavity of conditional entropy, equivalently strong subadditivity as used in [al-simplex]{.node}, Statement 15, gives $S(B|A)_\rho\ge\sum_i p_i S(B|A)_{P_i}=-\sum_i p_i f_i$. Interchange the parties. Marginal Grams have side $d_A,d_B$ and the state Gram side $\min(r,N)$.
:::
:::

::: {.step .qed}

Keep a classical outcome.

::: pf

For a pure input measured on $A$, the average of the conditional $B$ marginals is the initial $B$ marginal. Concavity of entropy bounds the average new pure cost by the old one (resolve Kraus indices). Apply this to each atom of an optimal law; the conditional atom mixtures prepare the actual outputs. Iterate over the tree. Orthogonal local flags admit the reverse bound by joining optimal block preparations, hence equality on exactly flagged inputs. A failure outcome can always be assigned zero for nonnegative costs. For local pair projections evaluate each $2\times2$ block by Wootters, Eqs. (9)–(10), including its probability. Odd singleton blocks have zero cost. For a local diagonal filter retain its success probability and apply any bound to the output, including a twirl. Within a two-qubit block already valued exactly, a further measurement cannot improve its exact contribution. Keep the larger of the parent bound and the sum of improved child bounds. Averaging over a random choice of complete trees cannot exceed the best evaluated tree. With dense local bases, rotate all atoms in $O(rd^3)$ and form all pair Grams in $O(rd^2)$, followed by $O(d^2)$ four-dimensional solves. At $d=20$ there are 100 pair outcomes. For larger sectors use their own dimensions in these counts.
:::
:::
:::


::: {.statement title="2. The trace norms and every aligned twirl"}

Write $G_d(F)$ for the isotropic formation function in [al-simplex]{.node}, Statement 16. For square local spaces,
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

For any maximally entangled vector $\Phi_U=\operatorname{vec}(U)/\sqrt d$, $dP_{\Phi_U}^\Gamma$ is a unitarily conjugated swap of operator norm one. Thus $d\langle P_{\Phi_U},\rho\rangle\le\|\rho^\Gamma\|_1$. Twirling after this alignment preserves the overlap and decreases formation by Statement 1. On a rotated isotropic state choose the true axis: its twirl lower bound already equals formation, including the zero branch. Hence the trace-norm sandwich is exact. For the Werner test minimise the candidate swap expectation $w=d\langle\Phi_U,\rho^\Gamma\Phi_U\rangle$. Its scalar bound is $F_2((-w)_+)$, where $F_2(c)=h_2((1-\sqrt{1-c^2})/2)$. In the entangled Werner family $\rho^\Gamma$ is scalar plus a **negative** multiple of a maximally entangled projector in the rotated axes. Its lowest vector recovers those axes. Analogously the top vector finds the entangled isotropic axis. Reshape an approximate eigenvector and take its polar factor; evaluate the true candidate overlap or swap. On the antisymmetric endpoint in $d>2$, the Werner bound gives one bit whereas the partial transpose norm is $1+2/d$ and the realignment has norm $1+2/d$ (realign $(I-S)/[d(d-1)]$, with singular values $1/d$ and $1/[d(d-1)]$ on the complement). Thus isotropic domination does not extend to Werner. Dense trace norms cost $O(N^3)$ time and $O(N^2)$ space, side 400 at $d=20$. Factor overlaps cost $O(rd^2)$ for fidelity and $O(rd^3)$ for the rotated swap. A trial axis remains valid even when no symmetry exists.
:::
:::
:::


::: {.statement title="3. Convex comparisons and logarithms of product tests"}

If $f(P)\ge\phi(c(P))$ with $\phi$ increasing convex, and $\widetilde c$ is convex with $\widetilde c(P)\le c(P)$, then $R_f(\rho)\ge\phi(\widetilde c(\rho))$. A separate family for entropy takes any positive definite $T$ with $\langle ab|T|ab\rangle\le1$ for every unit product vector. Then $W=\log_2 T$ is a globally feasible formation field. In particular every $Y\succeq0$ with $T=I-Y^\Gamma>0$ supplies a valid field. Every state with negative partial transpose has a strictly positive bound in this family.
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

Dephase a pure atom in its Schmidt basis to obtain the separable $\eta$. Then $D_2(P\|\eta)=S(P_A)$. Measure in the eigenbasis of $T$, with probabilities $p_j,q_j$ from $P,\eta$ and eigenvalues $t_j>0$. Data processing and the classical log-sum inequality give $S(P_A)\ge\sum p_j\log_2(p_j/q_j)\ge\sum p_j\log_2 t_j-\log_2\sum q_jt_j\ge\operatorname{tr}P\log_2 T$. Data processing is Ruskai, Theorem 6, using a measurement isometry and tracing out; singular states follow by regularisation on the support. On a product vector $Y^\Gamma$ has the nonnegative expectation of $Y$ on $a\otimes\bar b$. If $P_-$ is the negative spectral projector of $\rho^\Gamma$, choose $Y=tP_-$. At $t=0$ the lower field has value zero and derivative $-\operatorname{tr}\rho^\Gamma P_-/\ln2>0$. This detects all NPT states without deciding separability. For $T=(I+(2^\alpha-1)P_\xi)/(1+(2^\alpha-1)\nu_{\max})$, $\alpha\ge0$, the same argument gives the explicit field $\alpha P_\xi-\log_2[1+(2^\alpha-1)\nu_{\max}]I$. Optimising it is a scalar binary relative entropy whenever the target overlap exceeds $\nu_{\max}$. For a fixed direction $Y$ the eigenbasis of $Y^\Gamma$ serves every admissible step size. One $O(N^3)$ eigensolve followed by scalar evaluations prices an entire line of fields. For $d=20$ this is again a 400-dimensional spectral problem.
:::
:::
:::


::: {.statement title="4. What a support alone can certify"}

Let $P_V$ project onto the range of the input. Every pure member has largest Schmidt **probability** at most $h_1(V)=\sup_{a,b}\langle ab|P_V|ab\rangle\le\min(1,\lambda_{\max}(P_V^\Gamma))$. If $h$ is a certified upper bound, the entropy floor is $-k h\log_2 h-(1-kh)\log_2(1-kh)$, $k=\lfloor1/h\rfloor$. For a general Schur-concave pure cost evaluate it on this same packed probability vector.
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

Replace product vectors by unit Schmidt-rank-at-most-$j$ vectors. Their maximum squared overlap with a fixed atom is the sum of its first $j$ Schmidt probabilities by singular-value truncation and Cauchy–Schwarz. This gives $h_j(V)$. Given spectral bounds $lI\preceq P_V^\Gamma\preceq uI$, one upper bound is $\min(1,j h_1,[(j+1)u-(j-1)l]/2)$: the positive and negative traces of the transposed test sum to at most $j$ in absolute value and differ by one. Given any list of partial-sum bounds, the least concave majorant of their pointwise minimum (include $0,1$ at the endpoints and truncate by one) also bounds all partial sums; its differences form a dominating vector. The full-support bound is zero exactly. A support SVD costs $O(Nr^2)$ for $r\le N$, the dense transposed eigensolve $O(N^3)$; an overreported or numerically ambiguous rank requires an enclosing larger support or dropping the bound.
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
Take the maximum over trials $z$ and the elementary floor $-\alpha$. One target SVD and its overlap cost $O(d^3+rd^2)$, each extra tangent $O(d)$. To converge subdivide the sorted simplex by longest-edge bisection into shrinking simplices (or use a uniformly refined simplicial grid). On each cell take the minimum entropy at its vertices and an upper overlap using componentwise maxima of $p$ there. Their difference bounds the entire cell. Continuity and compactness make the maximum enclosure error tend to zero; point values supply upper prices. This exponential fallback involves $d-1$ real coordinates, independently of support rank. Restricting to the actual support can improve pricing; the full-space floor always remains valid.
:::
:::

::: {.step .qed}

Specify the scope of the maximally correlated proposal.

::: pf

For $W=\sum M_{ij}|a_i b_i\rangle\langle a_j b_j|$, $M\succeq0$, the objective at fixed singular amplitudes $s$ is maximised on a diagonal amplitude matrix, up to phases and permutations. Indeed its diagonal vector lies in the convex hull of all phase-permuted $s$: each real linear functional on that diagonal is bounded by the singular-value trace inequality, and its maximum is attained by such a diagonal. The quadratic form of $M$ is convex, hence some extreme diagonal attains the maximum. If $M$ has nonnegative entries after a diagonal phase change, align phases and optimise over unsorted probabilities. Otherwise a phase maximisation remains. For indefinite $M$ the reduction to diagonal rays is false: $W=-P_{\rm MC}$ has price zero on an off-diagonal product ray, whereas every correlated diagonal ray costs at least one after subtracting its field. More generally $W=cI+BB^\dagger$ admits $e(W)=-c+\min_{\|u\|=1}e(|Bu\rangle\langle Bu|)$ since the quadratic form is the supremum of its rank-one components. A proposed $u$ alone gives the wrong side of this last minimisation; a uniform net with field error at most $2\|B\|^2 h$ at chord radius $h$ yields a valid floor for low column rank.
:::
:::
:::


::: {.statement title="6. Two-copy tangents and an eigenvalue certificate"}

On $\operatorname{Sym}^2 V$ let $M$ be the compression of the operator swapping the two $A$ factors, and write $H^{(2)}=(H\otimes I+I\otimes H)/2$ on the same space. For any Hermitian $H$,
$$ q_H=\lambda_{\max}(M-H^{(2)})+\operatorname{tr}H\rho,\qquad
 E_F(\rho)\ge-\log_2\min(1,q_H). $$
A certified upper eigenvalue bound suffices. For another pure cost one may use any verified scalar minorant by a two-copy polynomial, with the corresponding sign of its extreme eigenvalue.
:::

::: proof

::: {.step #p6-s1}

First take a tangent, then optimise its scale.

::: pf

For marginal purity $q$, entropy exceeds $-\log_2 q$. The symbol of $M$ on $z^{\otimes2}$ is $q(z)$ by expanding the partial trace. Thus any preparation has average purity at most $q_H$. Jensen gives the stated result. Equivalently a tangent at $q_0>0$ has slope $-1/(q_0\ln2)$ and intercept $-\log_2 q_0+1/\ln2$. Taking the field $-H/(q_0\ln2)$ and the two-boson lower price yields the same bound after maximising in $q_0$ at $q_H$. $H$ can be fitted freely. For a top eigenvector the supporting linearisation of $\lambda_{\max}$ has derivative minus its first marginal, so $\rho$ minus that marginal is a subgradient for minimisation in $H$. A trial step need only improve a **checked** upper cap. The dense dimension is 3 at rank two, 528 at rank 32 and 80,200 at rank 400.
:::
:::

::: {.step .qed}

Account for missing spectral directions.

::: pf

A trial Ritz maximum is a lower bound for the maximum; its residual guarantees an eigenvalue nearby, which need not be the extreme eigenvalue. An exact eigenvector of $\operatorname{diag}(1,10)$ with eigenvalue one already refutes that stopping rule. For small sizes verify $bI-M+H^{(2)}\succ0$ by interval Cholesky or validate a full approximate orthogonal diagonalisation by its residual and orthogonality defect. Alternatively split into a verified trial subspace and its complement with diagonal block upper bounds $a,c$ and cross-block norm upper bound $s$. Completing the quadratic form gives $(a+c+\sqrt{(a-c)^2+4s^2})/2$ as a global upper bound. An inexpensive complement bound is $1-\lambda_{\min}(H)$ from $\|\mathrm{Swap}_A\|=1$; it can be too loose to help. Lanczos may propose a better subspace or a shift but must still discharge the complement or the positivity test. Dense storage grows as $O(r^4)$ and diagonalisation as $O(r^6)$. The reference contracts pairs of amplitudes over one local index, multiplies the resulting $r^2$ by $d^2$ matrices, then symmetrises. The two products cost $O(r^2d^3+r^4d^2)$ before the eigensolve. At rank 400 even one dense complex matrix of this order is about 103 GB. A matrix-free multiplication can lift the symmetric coefficient matrix into two physical copies by successive support embeddings, swap indices and project back, using $O(d^4+Nr+r^2)$ space and $O(N^2r+Nr^2)$ work. This changes neither the direction nor the need for the spectral certificate.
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

Subtract the continuity inequality. For entropy, [rf-continuity]{.node}, Statements 1–2 and [al-simplex]{.node}, Statement 2, allow $(\log_2d+3\sqrt{2d})\sqrt t$ with the full trace norm. Winter, Corollary 4, gives $v\log_2d+(1+v)h_2(v/(1+v))$ with $\delta=\|\rho-\sigma\|_1/2$ and $v=\sqrt{\delta(2-\delta)}$. The reference may take the smaller valid bound. Given two explicit states one dense difference eigensolve costs $O(N^3)$; factors permitting a particular purification give the upper distance $2\sqrt{1-|\langle\psi|\varphi\rangle|^2}$ by contractivity under partial trace. The continuity shift can exhaust the entire lower value.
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

Let $W$ be any Hermitian field, $\lambda>\lambda_{\max}(W)$, and $b$ an upper bound on the product maximum of $(\lambda I-W)^{-1}$. Every ray with largest Schmidt probability $p$ satisfies $y_W\le\lambda-p/b$. Any collection of such lines bounds the entire entropy-versus-field graph; optimise the slope of a lower field after constructing the lines.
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

On a cell $p\in[l,h]\subset[1/d,1]$ use the packed entropy at $h$ from Statement 4 and the smallest of the lines at $l$, including the constant $\lambda_{\max}(W)$. For slope $\alpha\ge0$, the minimum of these cellwise lower prices plus $\alpha\operatorname{tr}W\rho$ is valid. The check costs one dense spectral bound per pole and scalar cell evaluations. A small grid on the hardest full-rank draw gave zero. This family therefore contributes no improvement there in the recorded run.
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

## First numbers for the race

On the coder's full-rank $20\times20$ Wishart draw, the trace-norm test gives 0.0053464 bits and the logarithmic product test gives 0.0389059 bits against the recorded upper cost 1.1251450. Neither reaches silver. On the locally rotated $d=10,F=2/3$ isotropic fixture the lower side recovers 2.0011260. At $d=20$ the rotated isotropic and Werner values are recovered to within $10^{-8}$ bit in the replay arithmetic. At $d=20,r=32,64$ the unshifted two-copy purity floors are 1.95837 and 1.27737 bits against 3.14022 and 2.83381. These comparisons use a rotated copy of the coder's preparation in the symmetric cases and the same seeded state in the random cases. The benchmark distinguishes transported numerical upper costs from validated lower-field evaluations. [Reference rows](../runs/al-lower/bench.json) · [Longer checks](../runs/al-lower/extra.json)

| Random $d,r$ | Best new lower | Previous lower in ladder | Coder upper |
|---|---:|---:|---:|
| 20, 400 | 0.03891 | 0.00000 | 1.12514 |
| 3, 9 | 0.02739 | 0.00000 | 0.07980 |
| 5, 25 | 0.03715 | 0.00000 | 0.13269 |
| 10, 100 | 0.03868 | 0.00000 | 0.36713 |
| 20, 2 | 3.19035 | 3.45165 | 3.59419 |
| 20, 4 | 3.08956 | 3.11398 | 3.54154 |
| 20, 8 | 2.85276 | 2.86946 | 3.43161 |
| 20, 16 | 2.48467 | 2.51089 | 3.32353 |
| 20, 32 | 1.95838 | 0.00000 | 3.14022 |
| 20, 64 | 1.27738 | 0.00000 | 2.83381 |

The preceding table reports each new replay independently. The race keeps an earlier lower bound whenever it is larger. The per-method values and timings, including zeros, are in the linked reference rows.

## What an entropy minorant loses before pricing

::: {.statement title="9. The preparation itself limits every minorant certificate"}

Fix any preparation $(p_i,z_i)$ of the actual input, with actual upper cost $U$. On each leaf of a cover use a minorant $m_C\le f$ on that leaf. For a common field and a lower bound $L$ obtained by taking the smallest of the leaf prices,
$$ U-L\ \ge\ \sum_i p_i[f(z_i)-m_{C(i)}(z_i)] $$
for **every** assignment of each atom to a leaf containing it. This holds for any pure cost, including after any further relaxation of the prices.
:::

::: proof

::: {.step .qed}

Average the pricing inequalities.

::: pf

$L-\operatorname{tr}W\rho\le m_{C(i)}(z_i)-y_W(z_i)$ for each $i$. The field cancels on averaging. Comparing methods that use different minorants requires computing their respective losses. At fixed purity $q$, the largest possible universal minorant is the least entropy of a probability vector with that purity. Its exact value can be computed without a mesh: enumerate supports with $u$ equal large and $v$ equal small probabilities. The constraints give $x=(1+\sqrt{v[(u+v)q-1]/u})/(u+v)$ and $y=(1-ux)/v$; keep feasible pairs and uniform supports. Indeed a minimiser exists, and on its positive support the gradients of mass and purity are independent unless it is uniform. Lagrange multipliers give $\ln p=a+bp$, with at most two positive roots. This argument also handles a third moment: dependence of the three constraint gradients forces at most two values, and independence gives $\ln p=a+bp+cp^2$, at most three by Rolle's theorem. For an affine purity minorant the exact lower convex envelope joins $(1/k,\log_2 k)$. At fixed pair sum $s$ the derivative of $H+b\sum p^2$ along a pair is $2b(2x-s)-\log_2(x/(s-x))$. For $s/2<x<s$ the ratio of the logarithm to $2x-s$ increases strictly (power series of $\operatorname{arctanh}$); an interior unequal stationary point is a maximum. Every minimiser is therefore uniform on its positive support; adjacent chords of the convex function $-\log_2 q$ give the stated polygon.
:::
:::
:::


The advisor measured purity-only losses of 0.089 and 0.268 bits on two $d=10$ preparations (full rank and rank eight). Both exclude 0.05 bit on those preparations even with exact pure pricing. The advisor's table bins purities; the enumeration above removes the binning. Two draws do not establish a probabilistic impossibility for all larger dimensions. [Measurement](../explore/lower-bounds/advisor-atom-loss.md)

::: {.statement title="10. Full-marginal Gibbs minorants with second- and third-order loss"}

Write $D=\sigma-\tau$, $\tau>0$, $\operatorname{tr}\tau=1$, $A=-\operatorname{tr}\sigma\ln\tau$, and $g=\sum_{ij}|\widetilde D_{ij}|^2(\ln t_i-\ln t_j)/(t_i-t_j)$ in an eigenbasis of $\tau$ (diagonal limit $1/t_i$). The following are entropy lower bounds in **nats**:
$$A-g,\qquad A-\ln(1+\operatorname{tr}D^2\tau^{-1}),\qquad A-c(\eta)g\quad(-\eta\tau\preceq D\preceq\eta\tau,\ 0\le\eta<1),$$
where $c(\eta)=\int_0^1(1-s)/(1-s\eta)\,ds$. Their losses are at most $g$, $\ln(1+\operatorname{tr}D^2\tau^{-1})$, and $[c(\eta)-c(-\eta)]g$, respectively. For $\eta\le1/2$ the last loss is at most $4\eta g/9$; $g\le\|D\|_F^2/\lambda_{\min}(\tau)$. Divide by $\ln 2$ for bits. A regional upper bound on the subtracted quantity gives an affine minorant suitable for one-copy pricing.
:::

::: proof

::: {.step #p10-s1}

Compute the exact remainder.

::: pf

The Gibbs identity is $S_{\rm nat}=A-D_{\rm rel}(\sigma\Vert\tau)$. Twice differentiating $\operatorname{tr}X\ln X$ along the segment gives $D_{\rm rel}=\int_0^1(1-s)g_{\tau+sD}(D,D)\,ds$. Indeed $D\ln_X[H]=\int_0^\infty(X+t)^{-1}H(X+t)^{-1}dt$ and $\operatorname{tr}X D\ln_X[H]=\operatorname{tr}H$. Use a limit at a singular endpoint. If $X\succeq a\tau$, then $g_X\le a^{-1}g_\tau$: vectorize the two resolvents, use order of tensor products of positive operators and change $t=au$. The reversed order gives the reverse inequality. Globally $a=1-s$ suffices; on the region sandwich the Hessian between the factors $(1\pm s\eta)^{-1}$. Their integrated difference is at most $2\eta\int_0^1s(1-s)ds/(1-\eta^2)$. In particular the first minorant is exactly Muse's logarithm tangent and is first-order tight, with leading loss $g/2$.
:::
:::

::: {.step .qed}

Verify the other Gibbs subtraction.

::: pf

In eigenbases of $\sigma,\tau$, with eigenvalues $p_i,t_j$, relative entropy is the average of $\ln(p_i/t_j)$ with weights $p_i|\langle i|j\rangle|^2$. Jensen bounds it by $\ln\operatorname{tr}(\sigma^2\tau^{-1})=\ln(1+\operatorname{tr}D^2\tau^{-1})$. All three minorants see the eigenvectors as well as the spectrum. In the first one, $g$ equals $\operatorname{tr}\sigma D\ln_\tau[\sigma]-1$; the quadratic part lifts to $\sum w_{ij}E_{ij}\otimes E_{ji}$ on the two $A$ systems, compressed to the symmetric square of the support. A tangent of the convex scalar $-\ln(1+x)$ also converts the second minorant to two-copy form. These are formation-specific arguments.
:::
:::
:::


::: {.statement title="11. A certified tree on reduced matrices, with a uniform price error at singular atoms"}

Let the support be any $V\subseteq A\otimes B$, and let $e(W)=\min_{z\in V,\|z\|=1}[S(\sigma_z)-y_W(z)]$. Cover the attainable reduced matrices by leaves. On leaf $C$ choose **one matrix** $T_C>0$ with $\sigma\preceq T_C$ throughout the leaf. Typically $T_C=M_C+(h_C+\delta)I$ where the trace-one Hermitian centre $M_C$ satisfies $\|\sigma-M_C\|_{\rm op}\le h_C$, and $\delta>0$ handles singular endpoints. On a nonempty leaf this is positive definite. Set $K_C=-\log_2 T_C$. With intervals $l_j\le a_j=\operatorname{tr}\sigma X_j\le u_j$, any real multipliers $\mu_j$ give the lower price
$$b_C=\lambda_{\min}\!\left(\Pi[(K_C+\textstyle\sum_j\mu_jX_j)\otimes I]\Pi-W\big|_V\right)-\sum_j\max(\mu_jl_j,\mu_ju_j).$$
Keep the maximum of this, the same expression at $\mu=0$, the parent floor, and any independently validated two-copy floor for the leaf. The minimum over live leaves is a valid global price. If $\operatorname{tr}T_C\le1+\beta$ on every live leaf, that minimum is within $\log_2(1+\beta)$ of the exact global price, up to spectral enclosure error. Empty leaves can be discarded by proof or retained if their positive bracket meets the same trace budget.
:::

::: proof

::: {.step #p11-s1}

Bound the loss at every marginal, including the boundary.

::: pf

Logarithm is operator monotone by its resolvent integral. Thus $S(\sigma)\ge-\operatorname{tr}\sigma\log_2 T_C$ (regularize singular $\sigma$). Their difference is $\log_2\operatorname{tr}T_C-D_2(\sigma\Vert T_C/\operatorname{tr}T_C)$, where $D_2$ here denotes relative entropy in bits. Nonnegativity follows by scalar Jensen in the eigenbases. Consequently this affine minorant has loss at most $\log_2(1+d(h_C+\delta))$ even when the tail contains exact zeros. For a positive reference with $\|\sigma-\tau\|_F\le h$ and $\lambda_{\min}\tau\ge a$, Statement 10 gives the alternate affine subtraction $h^2/(a\ln2)$ from the cross entropy, a quadratic regional rate. In the regime of one large Schmidt weight and a diffuse tail, directions within a small-eigenvalue space receive larger curvature weights; a large top eigenvalue alone gives no uniform lower bound on $a$.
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

Use an orthonormal traceless Hermitian coordinate system, and bisect one interval at a time. Half the Euclidean box diagonal bounds the operator radius. Discard boxes when an upper endpoint for $\lambda_{\min}(M_C)+h_C$ is negative. Otherwise enlarge the shift by its verified numerical error. Alternatively take the positive part of $M_C+h_C I$ plus $\delta I$ and check its trace. The root $T=I$ covers the whole state space. Split the leaf with the lowest current price, retain parent floors, and interleave longest-edge uniform refinement on unresolved leaves to guarantee the rate. A child only requires one $r$-dimensional Hermitian price and one $d$-dimensional logarithm, apart from optional improvements. With $n=d^2-1$ and initial coordinate widths at most two, a uniform sufficient leaf count at bit error $\epsilon$ is $(1+2d\sqrt n/(2^\epsilon-1))^n$ up to rounding levels. At $d=20$ there are 399 coordinates. This is a sufficient count, not a lower bound on adaptive trees. Full-space marginals include all $d$-state densities; even a ball of positive matrices has covering number at least $(R/h)^n$ at sufficiently small $h$ in its own norm by volume. No generic distributional count or minutes-to-gold theorem follows. For another concave marginal cost the same certificate needs an explicit family of affine majorants with bounded regional excess; subtract that excess and the same eigenvalue proof applies.
:::
:::
:::


**Reference algorithm.** Start from the best portfolio field. Cache each leaf's validated price and its smallest-price ray; the ray gives a genuine trial upper price after evaluating its entropy. Split the least lower price, or stop when $\operatorname{tr}W\rho+\min_C b_C$ closes the required interval with the independently checked preparation. On a two-copy leaf add $\sum\mu_j\,\mathrm{lift}(\Pi[X_j\otimes I]\Pi)$ and subtract the same box maximum. For a lower purity cut $q\ge l$, subtract $s(q-l)$ with $s\ge0$. Optimising the multipliers can only improve a retained floor. An incomplete split must retain the parent until both children have bounds. Split proposals may use the marginal direction along which the atom loss is greatest. Every completed split has a replayable mathematical certificate.

::: {.statement title="12. A contact margin and an optimal field do not identify a two-copy ground space"}

On a qubit take $f=n_y^2+a n_z^2$, $0<a<1$, $\rho=I/2$. The unique symmetric-square ground ray of the exact polynomial lift at an optimal field has squared overlap $1/2$ with each contact square. Copy-cut positive-partial-transpose penalties are valid additional certificates. They need no claim about a ground-space angle.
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

For $Y\succeq0$, the partial transpose of a pure square across the copies is positive, so subtract $Y^\Gamma$ from a lower-price operator before taking its minimum. The same holds for the reduced $A$ copies. In contrast any Hermitian operator with zero expectation on all squares restricts to zero on the complex symmetric square: expand the bihomogeneous polynomial in $z,\bar z$; all coefficients vanish. In particular $\mathrm{Swap}_A-\mathrm{Swap}_B$ gives no improvement there. Lifting a fixed $k$-body minorant to $N\ge k$ by symmetrised averaging only increases its spectral floor: every $k$-body reduction is an admissible positive symmetric $k$-body density. The accepted two-body and last-particle nodes give quantitative approach to mixtures of condensates as $N$ grows; the gap node computes a parity-dependent deficit in its balanced qubit example. They imply neither contact identification at $N=2$ nor useful large-rank constants from a margin alone (al-smoothed, Statement 9). Even for entropy there is degeneracy: on the antisymmetric two-qutrit support every pure marginal has eigenvalues $(1/2,1/2,0)$ (a $3$-dimensional skew matrix is the complex cross product with its coefficient vector; its two nonzero singular values coincide). The tangent at purity $1/2$ is constant on all squares, hence scalar on the symmetric square by polarization. All noncondensates are ground vectors too. Whether a stronger quantitative estimate holds for nondegenerate generic formation instances under additional assumptions on the lifted minorant remains open.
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
| Lab $d=5,r=25$ | .12727 | .9844 | .01280 | .00401 | .00066 | .00000 |
| Lab $d=10,r=100$ | .34185 | .9571 | .08432 | .01562 | .00718 | .00177 |
| Lab $d=10,r=8$ | 2.28524 | .3848 | .27653 | .18575 | .11121 | .02735 |
| Coder $d=20,r=400$, 401 atoms | 1.12514 | .8412 | **.45689** | .06231 | **.04149** | **.02103** |
| Same state, expanded to 801 atoms | .73443 | .9075 | **.27542** | .03593 | **.02394** | **.01216** |

The earlier $0.95$–$0.98$ top weights describe the smaller full-rank draws. On the coder's full-rank $d=20$ preparation a minorant keeping two top eigenvalues passes the necessary 0.05-bit atom test; four leave more room to pay for pricing. The pricing of those eigenvalues across *all* pure states remains the unclosed part. For comparison, farthest-first grouping in marginal Frobenius norm and a grid of reference shrinkages give Muse losses of 15.862, 10.201 and 3.560 bits for 1, 16 and 64 reference groups on this draw. The logarithmic $\chi^2$ minorant gives .634, .621 and .546. With one fitted reference per atom both losses approach zero. These are fitted grouping trials, without any optimal-group-count or off-atom coverage guarantee. The code records the raw values, including roundoff near zero. [Atom checks](../src/al-lower/atom_checks.py) · [Measured losses](../runs/al-lower/atom-loss.json)

On the full-rank $20\times20$ random draw the **best replayed interval is $[0.03890592,0.73443095]$ bits**. With 400 starting rows the solver produced 401 atoms; our independent replay gives $U\le1.12514129$. With 800 starting rows and 500 iterations it produced 801 atoms in 312 seconds on two threads. The smaller preparation cost survives independent replay. The lower field closed 0.03891 bit; the larger preparation closed a further 0.39071 bit. Against the original width of 1.125145 the combined reduction is about 38.2%. The remaining 0.69553 bit is wider than silver. For the larger preparation, even the one-leading-weight tail minorant passes the necessary gold atom test; this still leaves its global pricing problem.

For the exact normalized binary input $G$, the preparation columns are $GQ$, with $Q$ the polar coisometry of the recorded frame. Thus they prepare the original $GG^\dagger$ exactly. The lower record stores $Z,t$ for the logarithmic product test. The replay **also certifies** an obstruction for every purity-only minorant: at least **0.45682 bit** on the first exact preparation, and **0.27523 bit** on the improved one. For each column it encloses its mass, entropy and purity from below. At a rounded-down purity $q_0$ it constructs a feasible two-valued spectrum, enclosing its entropy from above. Its spectrum can be continuously concentrated towards a vertex to achieve any larger purity while entropy decreases. That entropy upper bound, combined with Statement 9, gives a rigorous lower bound on the atom loss. The reference does not assume the optimiser's printed atoms prepare its input exactly. [First interval and proof records](../runs/al-lower/coder20-interval.json) · [Improved interval and proof records](../runs/al-lower/coder20-expanded-interval.json) · [Replay](../src/al-lower/primal.py)

A direct tree run on the original extracted field helps explain the remaining gap. Its norm was 82.854, the smallest input eigenvalue $3.78\,10^{-8}$ and its unshifted numerical value 1.12514. Seven longest-edge splits, eight live leaves and 2.37 seconds later, the validated price floor was still $-25.9998$ (rounded for display), leaving the zero lower bound stronger than this candidate. This is measured performance of these first splits; there is no general minutes-to-gold impossibility theorem for adaptive trees. [Tree probe](../runs/al-lower/tree-probe.json)

**One error charge for the entire preparation.** For an unnormalised amplitude column $a$ let $\Phi(a)=\|a\|^2 S(\sigma_{a/\|a\|})$, with $\Phi(0)=0$. For coefficient matrices $A,B$ of two collections of columns,
$$\left|\sum_i\Phi(A_i)-\sum_i\Phi(B_i)\right|
 \le {2\sqrt d\over e\ln2}(\|A\|_F+\|B\|_F)\|A-B\|_F.$$
To verify it, differentiate the homogeneous entropy in singular-value coordinates. Its gradient norm is $2\|a\|\sqrt{\sum_j p_j(\log_2p_j)^2}\le4\sqrt d\,\|a\|/(e\ln2)$ because $\max_{0\le x\le1}x\ln^2x=4/e^2$. Zero singular values follow by continuity of $s\log s$; at the zero column homogeneity gives derivative zero. Summing squared gradient norms on all columns and integrating along the segment proves the displayed modulus. The upper replay charges the global polar-frame residual once using this estimate. Each nominal column entropy still receives its individual spectral and scalar rounding allowance.

**Copy-space and local refinements.** The fixed-density estimate of bo-twobody, Statement 1, gives two-body trace distance $\sqrt{r-1}/(N-1)$ to some mixture with the correct mean; bo-lastparticle, Statement 1, constructs a measure with that mean. In bo-gap the balanced Dicke example attains an energy deficit $1/(N-1)$ at even $N$ and $1/N$ at odd $N$. An angle to the *optimal contact mixture* would need more. A lower price off known caps can indeed use penalties, provided their signs are backed by actual inequalities on their domain and the cap proof covers all points removed. An expectation at a trial ray gives no such exclusion. Muse's realignment estimate for a field follows immediately from the singular-value trace inequality applied to the reshuffled pure projector and field; it forgets their singular frames. The data-processing fields of Idea 5 are covered by Statement 3. For Idea 8 any PPT comparison density $\omega$ upper-bounds the entire PPT-relative-entropy lower method by $D(\rho\Vert\omega)$; for full rank take $\omega=(1-s)\rho+sI/d^2$, $s/(d^2(1-s))\ge-\lambda_{\min}(\rho^\Gamma)$. The logarithmic PPT product tests are bounded by this expression too, by the measurement argument of Statement 3. On the coder's full-rank draw the verified comparison gives $D(\rho\Vert\omega)\le0.216584$ bit at $s=0.482947$ (rounded). Even a perfect optimisation of the PPT-relative-entropy lower method would leave more than 0.90 bit against the original preparation and more than 0.51 bit against the expanded one. These bounds do not transfer to fields constrained only on separable states. [Copy-space example](bo-gap.tex) · [Fixed-density bound](bo-twobody.tex) · [Constructive measure](bo-lastparticle.tex)

The fitted two-copy reference evaluates arbitrary strictly positive spectra in proposed unitary axes, corrected by the polar factor, with explicit support compression and residual checks. It is intentionally dense for small ranks. The marginal tree can propose and verify multipliers from the violated observables of its one-copy trial eigenvector. [Fitted pricing](../src/al-lower/fitted_price.py)

::: {.statement title="13. A finite preparation for rotated symmetry lines, and transport to the actual input"}

For every integer $d\ge2$ an explicit finite list attains the formula for every isotropic and Werner state. The list can be generated one atom at a time. If the ideal template $\rho_0$ is full rank and the actual normalized amplitude factor $G$ is square, its preparation can be transported to give an explicit upper law for $GG^\dagger$. The upper cost differs from the ideal formula by at most $4\sqrt d\,\|G-\sqrt{\rho_0}\|_F/(e\ln2)$; any local axes for the template are allowed. A poor alignment simply gives a weak upper bound. This uses the formation formula for the template; transport applies to any pure cost with an appropriate homogeneous ensemble modulus.
:::

::: proof

::: {.step #p13-s1}

Build the two moments using finitely many phases.

::: pf

Choose an odd prime $q\ge d$ and $\omega=e^{2\pi i/q}$. With probability $1/(d+1)$ select a uniform computational basis ray. Otherwise choose $a,b$ uniformly modulo $q$ and the flat vector with entries $\omega^{aj+bj^2}/\sqrt d$, $0\le j<d$. The first moment is $I/d$. A fourth-order phase expectation vanishes unless $j+k=l+m$ and $j^2+k^2=l^2+m^2\bmod q$. Because $2$ is invertible, these fix both the sum and product of the pair, hence the multiset. The computational basis contribution adjusts the duplicate all-equal case. Thus $\mathbb E P^{\otimes2}=(I+\mathrm{Swap})/[d(d+1)]$. There is also a distribution on whole orthonormal bases with the same uniform-column moment: use the computational basis with weight $1/(d+1)$, otherwise multiply the Fourier basis by the random diagonal phases. For each column the extra Fourier phases cancel whenever the multiset matches.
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

For swap mean $w<0$ take $\alpha|u_i u_j\rangle+\beta|u_j u_i\rangle$, $i\ne j$ ordered uniformly in the sampled basis, with $\alpha^2+\beta^2=1$ and $2\alpha\beta=w$. The swap sectors have weights $(1\pm w)/2$; reversing $i,j$ cancels their cross term. In every basis the antisymmetric pairs form an orthonormal basis of the antisymmetric space. The symmetric off-diagonal pairs span the remainder of the symmetric space after subtracting $\sum_iP_{u_i}^{\otimes2}$; its expectation is $2\Pi_{\rm sym}/(d+1)$. Thus each sector is maximally mixed within itself. Every atom has the required binary entropy. For $0\le w\le1$ mix the $w=0$ ordered product law with the $w=1$ identical-factor law from the two-moment design. Apply the desired local unitaries to any of these preparations.
:::
:::

::: {.step .qed}

Keep the mean exactly when a fitted template is only approximate.

::: pf

Write $A_0$ for the ideal matrix of weighted columns. Then $Q_0=\rho_0^{-1/2}A_0$ satisfies $Q_0Q_0^\dagger=I$, so $GQ_0$ has exactly the input mean. Its coefficient-space distance from $A_0$ equals $\|G-\sqrt{\rho_0}\|_F$ by coisometry. Apply the joint homogeneous entropy inequality above. In our full-rank $d=20$ Werner example at most $(23^2+1)20\cdot19=201400$ columns are described by a short loop. The isotropic straight-branch example has at most $23^2+20+1=550$. Checking the ideal moment identity and the factor residual avoids visiting them. The template parameter and the recorded axes were fitted from the data (principal vector for isotropic, bottom partial-transpose vector for Werner). The mathematical field uses their exact polar factor. For arbitrary rectangular amplitudes first use a compatible full-rank square factor or an appropriately aligned purification; the square-factor residual stated here is the one the reference checks.
:::
:::
:::



On the rotated $d=20$ fixtures, replay of the finite preparations and lower fields gives **$[2.74862160,2.74862162]$** bits for isotropic and **$[0.46899559,0.46899560]$** bits for Werner, outward displayed. The stored widths before display rounding are below $6\,10^{-9}$ bit. This closes both ends on actual binary inputs, including their rounding away from exact symmetry. The receipt contains a short recipe for the transported preparation; the generator can stream its columns. For a general square amplitude gauge, try a right unitary before applying the same residual test. Both the template family and its local alignment may be guessed, since a poor guess only increases the residual allowance. [All eight verified intervals](../runs/al-lower/design-intervals.json) · [Preparation generator and check](../src/al-lower/design.py)

The same blind template fitting was tested after adding the full-rank random draw to each rotated $d=20$ fixture. At targeted half trace distance $0.001$, both intervals still reach gold: widths 0.02191 and 0.02254 bits (isotropic and Werner, rounded upward). At $0.01$ the widths are 0.21469 and 0.22218, and at $0.1$ they exceed 1.86 bits. The trace distances specify the numerical fixture construction; the intervals certify its actual normalized amplitude factors. The default reference tries both templates for a square factor when the dense dimension is at most 500. [Near-symmetry replay data](../runs/al-lower/design-noise.json)

## Implementation and replay

The one-call reference accepts a physical density or amplitude factor and either entropy or a bounded pure cost with an upper enclosure on amplitude balls. A custom lower-field callback can operate directly on the original input. The generic local-branch combiner accepts signed child lower bounds and outward probability intervals, conditional on the cost's pure-state monotonicity. [Cost protocol](../src/al-lower/costs.py)

The entry point returns an interval, the algebraic preparation, the winning lower proof and wall time, and accepts additional candidate methods. On a density it propagates square-root error for the upper law and the verified trace-distance allowance for the lower bound. On a factor the preparation acts directly on its exact normalization. [One-call entry point](../src/al-lower/interface.py)

Run the test directory with the project's light wrapper. Run the benchmark and extra timing scripts separately; rerun the independent $d=20$ certificate with `bin/light -- .venv/bin/python -B src/al-lower/primal.py` from the repository root. Append the argument `expanded` for the smaller upper endpoint; run `src/al-lower/design.py` for the finite-template intervals. The named input is the exact normalisation of the deterministic binary factor returned by the fixture generator. The compressed records contain a field direction and a coisometry proposal. Replay validates both using eigenvector and orthogonality residuals and outward scalar log intervals. This assumes ordinary binary64 kernels with the stated dot-product error model. Other benchmark upper costs imported from the solver are identified as numerical. The race and full-suite Pareto comparisons are maintained by the lab. For an independent atom-loss rerun on this state, ask the solver for its ensemble on random seed 20281610, one start, 150 iterations, 400 initial rows and one pricing round with four starts; store its JSON in `scratch/al-lower/coder20-atoms.json` before running the loss script. The expanded run uses 800 starting rows and 500 iterations on two threads with the other settings unchanged, saved as `scratch/al-lower/coder20-expanded.json`. The other three loss rows use the lab's stored marginal preparations. [Methods](../src/al-lower/api.py) · [Tree](../src/al-lower/marginals.py) · [Suite](../test/al-lower/test_bounds.py)

## On the circle and sphere

On a rebit, each leaf cuts a circle by projected one-body intervals. On a complex qubit the analogous coordinates are the three Bloch coordinates of its marginal, $\sigma=(I+n\cdot\boldsymbol\sigma)/2$, and a Euclidean Bloch ball of radius $h$ has operator radius $h/2$. Symmetric two-copy pricing already has dimension three at support rank two. The Bell counterexample in Statement 12 distinguishes positive transverse curvature on this sphere from positivity of its three-dimensional lifted operator.

The polynomial rebit baseline is rb-toeplitz, Statements 1 and 3: a nonnegative circle trigonometric polynomial factors as a modulus square, giving a Toeplitz roof certificate. For the complex two-qubit rank-two support, qb-formation, Statements 2–3, gives the exact chord and the associated plane. The general portfolio is useful where those exact reductions do not apply.

## Prior work and scope

Chen–Albeverio–Fei supply the norm comparison; Terhal–Vollbrecht, Wang and coauthors, Vollbrecht–Werner and Wootters supply the scalar mixed-state values. Ruskai supplies data processing and Winter's Corollary 4 supplies the continuity estimate. Local monotonicity and the conditional-entropy minorant are established tools. The regional global-price error in Statement 11, its one-copy baseline, the atom-loss comparison, and the explicit contact-ground counterexample are the arguments developed for this portfolio. No priority claim beyond this repository is made. The natural objects to retain are a preparation for the upper side and the checked field, branch tree or local operation for the lower side. There are no proposed changes to the common dictionary.

## For the coder, now

1. Race the trace norm, conditional entropy, and aligned Werner test first. Try the finite-template upper preparation with the fitted axes whenever the factor residual is small. Save the actual field or transformation; a fitted axis or multiplier is a proposal until replay.
2. On low support rank, race the two-copy purity polygon and its copy-cut refinements against the existing rank-two oracle. At full rank try the logarithmic PPT field; the negative partial-transpose eigenspace supplies the first improving direction.
3. For a fitted primal field compute the weighted minorant loss first. Store the split by atom into entropy loss and slack. The $d=20$ record rules out purity-only gold for this preparation; top-four plus tail purity passes this first test.
4. On the full-rank generic preparation, increasing the initial row budget from 400 to 800 reduced the certified upper end by 0.39 bit. Run another preparation size when the first row budget saturates and replay its frame.
5. Branch on the reduced matrix with the one-copy affine floor as the baseline at each node. Fit several statements' floors per leaf, keep their maximum, and process the leaf controlling the global minimum. Log live leaves, smallest checked price, incumbent pure price and seconds. Use the best independently checked preparation as the upper side. A stopped tree still supplies the minimum of its live lower floors.
