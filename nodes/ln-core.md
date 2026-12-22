---
id: "ln-core"
title: "The convex roof in Lean"
status: "draft"
depends: "The dictionary. The text is `explore/book/BOOK.md`, Sections 1, 2 and 5, and [rf-duality]{.node}, Statements 1–3. [bk-twocosts]{.node} for the text of Statement 8."
source: "nodes/ln-core.md"
---

A mixed state is prepared by drawing pure states at random. The roof of a cost is the least average cost. This node lists what is proved about it in Lean 4 with Mathlib v4.36.0, in `lean/ConvexRoofs/Basic.lean` and `lean/ConvexRoofs/Core/`. Each statement is given in words, with its Lean name. None of the files contains `sorry`, `axiom` or `native_decide`, and each main theorem rests on Lean's three standard axioms only: `propext`, `Classical.choice`, `Quot.sound`.

## How the objects are written

The space is $\mathbb C^\iota$ for a finite set $\iota$. A vector is a function $\psi:\iota\to\mathbb C$, of any length. Length is Euclidean: $\|\psi\|^2=\sum_i|\psi_i|^2$, in Lean `normSq ψ`. (The norm that Mathlib puts on such functions is the largest $|\psi_i|$. It is not used in any statement.) A finite family $(\psi_k)$ *prepares* the matrix $\rho=\sum_k|\psi_k\rangle\langle\psi_k|$. A *cost* is a real function $F$ of vectors with $F(z\psi)=|z|^2F(\psi)$ for all numbers $z$. So $F(0)=0$, and $F(\psi)=\|\psi\|^2f(\psi/\|\psi\|)$ for $\psi\ne0$, where $f$ is the restriction of $F$ to unit vectors. The roof is
$$R_F(\rho)=\inf\Bigl\{\sum_kF(\psi_k)\;:\;\sum_k|\psi_k\rangle\langle\psi_k|=\rho\Bigr\}.$$

| Lean | Meaning |
|---|---|
| `cov ψ` | $\sum_k\lvert\psi_k\rangle\langle\psi_k\rvert$ |
| `IsCost F` | $F(z\psi)=\lvert z\rvert^2F(\psi)$. Continuity is a separate hypothesis |
| `roof F ρ` | $R_F(\rho)$, over families of any finite number of vectors |
| `normSq ψ` | $\sum_i\lvert\psi_i\rvert^2$ |
| `expval W ψ` | the real part of $\langle\psi\rvert W\lvert\psi\rangle$ |

The squared lengths of a preparation add up to $\operatorname{tr}\rho$. If $\operatorname{tr}\rho=1$ they are probabilities, and the definition is the usual one: $R_F(\rho)$ is the infimum of $\sum_kp_kF(u_k)$ over all mixtures $\rho=\sum_kp_k|u_k\rangle\langle u_k|$, with $p_k>0$, $\sum_kp_k=1$ and unit vectors $u_k$. `roof_eq_sInf_mixtures` in `Core/Mixtures.lean`. For another positive trace divide $\rho$ and the cost by it.

::: {.hyp #H1}

$\rho$ is a positive semidefinite matrix on $\mathbb C^\iota$, of rank $r$. Its trace need not be one.

:::

::: {.hyp #H2}

$F$ is a continuous cost.

:::

Infima of real numbers in Lean have the value $0$ when the set is empty or not bounded below. Under H1 and H2 neither happens: a positive semidefinite matrix has a preparation (`exists_cov_eq`), and a continuous cost satisfies $|F(\psi)|\le C\|\psi\|^2$ (`IsCost.exists_bound`).

## The theorems

**1. Preparations** (`Core/Roof.lean`). Let $K:\mathbb C^\mu\to\mathbb C^\iota$. If the family $(\psi_k)$ prepares $KK^\dagger$, there is a family $\Xi$ that prepares the identity of $\mathbb C^\mu$, with $K\Xi_k=\psi_k$, and with $|\mu|$ further members that $K$ sends to zero. `exists_mulVec_eq_of_cov_eq`. Conversely, if $\Xi$ prepares the identity, $K\Xi$ prepares $KK^\dagger$. `cov_mulVec`.

**2. Filters** (`Core/Roof.lean`). Under H1 and H2, $R_F(K\rho K^\dagger)=R_{F\circ K}(\rho)$ for every matrix $K$, also a singular or rectangular one. `roof_mul_mul_conjTranspose`.

**3. Convexity** (`Core/Roof.lean`). Under H2, on the positive semidefinite matrices, the roof is subadditive, satisfies $R_F(c\rho)=cR_F(\rho)$ for $c\ge0$, and is convex, and $R_F(|\psi\rangle\langle\psi|)=F(\psi)$. `roof_add_le`, `roof_smul`, `convexOn_roof`, `roof_vecMulVec`. It is the largest such function: if $G$ is subadditive on the positive semidefinite matrices, $G(0)\le0$ and $G(|\psi\rangle\langle\psi|)\le F(\psi)$ for all $\psi$, then $G\le R_F$ there. This part needs nothing of $F$. `le_roof_of_subadditive`.

**4. The best preparation** (`Core/Attained.lean`). Under H1 and H2 some preparation of $\rho$ by $r^2$ vectors, some of them possibly zero, has cost $R_F(\rho)$. `exists_optimal`.

**5. Continuity** (`Core/Attained.lean`). Under H2 the roof is continuous on the positive semidefinite matrices, also at singular ones. `continuousOn_roof`.

**6. Equal means** (`Core/EqualMeans.lean`). (a) A complex square matrix of trace zero has zero diagonal in some orthonormal basis. `exists_unitary_diag_eq_zero`. (b) The numerical range $\{\langle\psi|M|\psi\rangle:\|\psi\|=1\}$ of a complex matrix is convex (Toeplitz and Hausdorff). `convex_numericalRange`. (c) A state $\rho$ of rank $r$ is a mixture $\sum_{k=1}^rp_k|u_k\rangle\langle u_k|$ of $r$ pure states, $p_k>0$, with $\langle A\rangle_{u_k}=\operatorname{tr}A\rho$ and $\langle B\rangle_{u_k}=\operatorname{tr}B\rho$ for every $k$, $A$ and $B$ being two given Hermitian matrices. `exists_mixture_equal_means`. Without normalisation: under H1 there are $r$ vectors that prepare $\rho$ with $\operatorname{tr}\rho\,\langle\psi_k|A|\psi_k\rangle=\operatorname{tr}(A\rho)\,\|\psi_k\|^2$, and the same for $B$. `exists_cov_eq_equal_means`.

**7. Duality** (`Core/Duality.lean`). Under H1 and H2,
$$R_F(\rho)=\sup\{\operatorname{tr}W\rho\;:\;W=W^\dagger,\ \langle\psi|W|\psi\rangle\le F(\psi)\text{ for all }\psi\}.$$
`isLUB_roof`, `roof_eq_sSup`. If $\rho$ is positive definite the supremum is attained. `exists_re_trace_mul_eq_roof`. If $W$ attains it, a preparation of $\rho$ is optimal exactly when $\langle\psi_k|W|\psi_k\rangle=F(\psi_k)$ for every member. `sum_eq_roof_iff`. At singular $\rho$ the supremum need not be attained. The example is in Statement 6 of [rf-duality]{.node} and is not formalised.

**8. Two costs at once** (`Core/TwoCosts.lean`). Let $f$ and $g$ be continuous costs. Under H1 there are numbers $a$, $b$ and a preparation of $\rho$ by $r^2$ vectors, some possibly zero, with $f(\psi_k)=a\|\psi_k\|^2$ and $g(\psi_k)=b\|\psi_k\|^2$ for every $k$. `exists_cov_eq_two_costs`. So every mixed state of rank $r$ is a mixture of at most $r^2$ pure states on which $f$ is constant and $g$ is constant. `exists_mixture_two_costs` in `Core/Mixtures.lean`. There is no topological hypothesis. Brouwer's theorem in the plane, which we did not find in Mathlib v4.36.0, is proved in `Core/Brouwer.lean`: a continuous map of a closed disc into itself has a fixed point, and so has a bounded continuous map of the plane into itself. `brouwer_closedBall`, `exists_fixedPoint_of_bounded`. Three costs are too many: the maximally mixed state of a qubit has no preparation in which all members have the same expectation values of the three Pauli matrices. `no_three_costs` in `Core/ThreeCosts.lean`.

**9. No crossings** (`Core/Crossings.lean`), used in 8. Let $H(c)$ be Hermitian matrices whose entries are differentiable functions of two real parameters $c$. For every $\varepsilon>0$ there is one Hermitian $X$ with $|X_{ij}|<\varepsilon$ such that, for every $c$, every eigenvalue of $H(c)+X$ belongs to one eigenvector only, up to a factor. `exists_small_shift_no_crossing`. Write the Hermitian matrices as $X_{ij}=(a_{ij}+a_{ji})+i(a_{ij}-a_{ji})$ with real numbers $a_{ij}$. Then the $a$ for which $X$ does not serve all $c$ at once form a set of volume zero. `ae_no_crossing`.

**10. Root fidelity is the best pairing** (`Core/Pairing.lean`). For positive semidefinite $\rho,\sigma$ let $\operatorname{rF}(\rho,\sigma)=\operatorname{tr}\sqrt{\sqrt\rho\,\sigma\sqrt\rho}=\operatorname{tr}|\sqrt\rho\sqrt\sigma|$, with $|A|=\sqrt{A^\dagger A}$ (`rootFid`, `rootFid_eq_trace_abs`). It is the largest value of $\bigl|\sum_k\langle\Psi_k|\Phi_k\rangle\bigr|$ over all pairs of families with the same labels that prepare $\rho$ and $\sigma$. `isGreatest_rootFid`. Every preparation $\Psi$ of $\rho$, extended by $2|\iota|$ zero vectors, has a partner $\Phi$ that prepares $\sigma$ with $\sum_k\langle\Psi_k|\Phi_k\rangle=\operatorname{rF}(\rho,\sigma)$. `exists_partner`.

**11. Fidelity is the pairing** (`Core/Pairing.lean`). Let $\iota$ be nonempty and $F$ a continuous cost with $F(\psi)>0$ for $\psi\ne0$. Put $F^*(\psi)=\max_{\varphi\ne0}|\langle\varphi|\psi\rangle|^2/F(\varphi)$, and let $S_{F^*}=-R_{-F^*}$ be the greatest average of $F^*$. For $\rho$ as in H1,
$$\max_{\sigma\ge0,\;\sigma\ne0}\frac{\operatorname{rF}(\rho,\sigma)^2}{R_F(\sigma)}=S_{F^*}(\rho),$$
the maximum being over positive semidefinite matrices. There $R_F(\sigma)>0$. `isGreatest_rootFid_sq_div_roof`, with `rootFid_sq_le_roof_mul` and `exists_rootFid_sq_eq_roof_mul`. The text also allows costs that take the value $+\infty$ and are only lower semicontinuous, that is, $F(\psi)\le\liminf F(\psi_j)$ when $\psi_j\to\psi$. That case is not formalised.

**12. No steep places** (`Core/Lipschitz.lean`). Under H2 let $F$ have at every unit vector $\psi$ a gradient of length at most $\Lambda$, as a function of real variables. Then for all states $\rho,\sigma$
$$|R_F(\rho)-R_F(\sigma)|\le\Lambda\sin A,\qquad\cos A=\operatorname{rF}(\rho,\sigma).$$
`abs_roof_sub_roof_le_of_fderiv`. It is enough that there is a vector $g$ with $\|g\|\le\Lambda$ and $F(\psi+\varepsilon\eta)\le F(\psi)+\varepsilon\operatorname{Re}\langle\eta|g\rangle+o(\varepsilon)$ for real $\varepsilon\to0$ of both signs and every $\eta$. `abs_roof_sub_roof_le`. For matrices of equal trace $t$ the bound is $\Lambda\sqrt{t^2-\operatorname{rF}(\rho,\sigma)^2}$. `abs_roof_sub_roof_le_of_trace_eq`. The bound on $\Lambda$ for the entropy of entanglement (`BOOK.md`, "Formation has no steep places") is not formalised.

## The proof of Statement 8

The proof in `BOOK.md`, Section 2, uses that half-spaces of pure states have no small holes. The Lean proof is a different one. Let $\rho\ne0$, $T=\operatorname{tr}\rho>0$, and let $n$ be the dimension.

1. For a complex number $c$ let $G_c(\psi)=\bigl|f(\psi)+i\,g(\psi)-c\|\psi\|^2\bigr|$. This is a continuous cost. It vanishes on a unit vector exactly when $f+ig=c$ there. By Statement 4 the roof is attained, and costs $G_c\ge0$ with sum zero are all zero. So the theorem says that $R_{G_c}(\rho)=0$ for some $c$. Suppose that $R_{G_c}(\rho)>0$ for every $c$.
2. By duality there is for every $c$ a Hermitian $W$ with $\langle\psi|W|\psi\rangle\le G_c(\psi)$ for all $\psi$ and $s=\operatorname{tr}W\rho>0$. Put $\eta=s/(2(T+1))$. Since $|G_c(\psi)-G_{c'}(\psi)|\le|c-c'|\,\|\psi\|^2$, the matrix $W-\eta I$ lies below $G_{c'}$ whenever $|c'-c|<\eta$, and $\operatorname{tr}(W-\eta I)\rho=s-\eta T>0$. So one matrix serves a whole neighbourhood of $c$. The matrices that serve a given $c$ form a convex set. Choose smooth functions $w_j\ge0$ of $c$ with sum one, near each point only finitely many of them nonzero, each zero outside one such neighbourhood (a smooth partition of unity). The average of the neighbourhoods' matrices with the weights $w_j(c)$ is a matrix $W_c$ that serves $c$ and depends smoothly on $c$.
3. On unit vectors $|f+ig|\le C$ for some $C$. On the disc $|c|\le C$ the continuous function $\operatorname{tr}W_c\rho>0$ has a minimum $\delta>0$. Put $e=\delta/(4(T+1))$. By Statement 9 there is one Hermitian $X$ with entries below $e/n$ such that no $W_c+X$, for any $c$, has a degenerate eigenvalue. By the Cauchy–Schwarz inequality $|\langle\psi|X|\psi\rangle|\le e\|\psi\|^2$.
4. Let $\psi_c$ be a unit eigenvector of $W_c+X$ for the largest eigenvalue. It is unique up to a phase, so $\Phi(c)=f(\psi_c)+i\,g(\psi_c)$ depends on $c$ only, and $|\Phi(c)|\le C$. The function $\Phi$ is continuous: if $c_j\to c$, every subsequence of $(\psi_{c_j})$ has a limit point, which is a unit vector with the largest expectation value of $W_c+X$, hence $\psi_c$ up to a phase, and there $f+ig$ is $\Phi(c)$.
5. By Brouwer's theorem $\Phi(c)=c$ for some $c$ with $|c|\le C$. Then $G_c(\psi_c)=0$, so $\langle\psi_c|W_c|\psi_c\rangle\le0$, and the largest eigenvalue of $W_c+X$ is at most $e$. So $\langle\psi|W_c|\psi\rangle\le2e\|\psi\|^2$ for all $\psi$. Summed over a preparation of $\rho$ this gives $\delta\le\operatorname{tr}W_c\rho\le2eT<\delta$, a contradiction. ∎

*Why two.* The Hermitian $n\times n$ matrices with a degenerate eigenvalue, $n\ge2$, have three dimensions less than all Hermitian matrices (von Neumann and Wigner). A family with two parameters can avoid them, and a family with three in general cannot. In Statement 9 this is the count of parameters: a matrix with a double eigenvalue $\lambda$ is given by $\lambda$, a two-dimensional eigenspace, and a Hermitian matrix on the other $n-2$ coordinates, which makes $n^2-3$ real numbers. With the two parameters $c$ that is one less than $n^2$, so the bad $X$ have volume zero. For real symmetric matrices the difference is two and for quaternionic ones five, which gives one and four costs. The real and the quaternionic case are not formalised. They are in [bk-twocosts]{.node}.

## What it says on the circle

For a qubit with real amplitudes the pure states are the points $\theta$ of a circle and a cost is a function $f(\theta)$. The Lean files treat complex amplitudes only.

- *Duality.* The roof at a point $x$ of the disc is the supremum of the values at $x$ of the affine functions that lie below $f$ on the rim. Inside the disc the supremum is attained. On the rim it need not be: for $f=-\sqrt{(1-z)/2}$ on $z^2+x^2=1$ the roof at $z=1$ is $0$, and no affine function below $f$ is $0$ there.
- *Two costs.* One cost can be made constant. Turn a chord about an inner point $x$ by half a turn. The difference of the costs at its two ends changes sign, so for some direction it is zero, and the two ends prepare $x$. Two costs fail already at the centre for $\cos\theta$ and $\sin\theta$, since together they fix the point of the rim.

## Is this the natural form?

Weights are absorbed in the length of the vectors, so there are no probabilities and no normalisation in the definition, and a filter is matrix multiplication. The price is that a member may be the zero vector. Statement 8 reads best as "the roof of $|f+ig-c\,\|\cdot\|^2|$ vanishes for some $c$" (`exists_roof_missCost_eq_zero`). The number $r^2$ in Statement 8 is what this proof gives and is not the best one.

## Prior work

Statements 1 to 7, 10 and 11 are known. The sources are named in `BOOK.md` and in [rf-duality]{.node}. The dimension of the degenerate matrices is due to von Neumann and Wigner. Statement 8 is a corollary of N. Kumar and M. M. Wolf, arXiv:2607.23066, Theorem 1 (read), with another proof and with fewer pure states: $r$ of them if $r$ is a prime. See [bk-twocosts]{.node}. For Statement 12 see `BOOK.md`, "Formation has no steep places". No search was made for the proof of Statement 8 given here, nor for Statement 12 in this generality.

## Checked how

- `bin/roofs-lean gate` on every module: no `sorry`, `axiom` or `native_decide`. `#print axioms`, in one file that imports all eleven modules of `Core/`, for every theorem and definition named above.
- `reviews/ln-core.md`, round 1 (GPT-6.2 Sol): Statements 1 to 11, with `no_three_costs` and the statements on mixtures, compared with the Lean text. It found no Lean statement that is wrong. Verdict FIX NEEDED for this text: Statement 11 did not say that $\iota$ is nonempty and $\sigma$ positive, the circle paragraph claimed that the dual is attained on the rim, and the proof of Statement 8 lacked its estimates. These and the minor points are repaired here.
- Not reviewed: the repairs, and Statement 12.
