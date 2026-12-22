---
id: "ln-core"
title: "The convex roof in Lean"
status: "draft"
depends: "The dictionary. The text is `explore/book/BOOK.md`, Sections 1, 2 and 5, and [rf-duality]{.node}, Statements 1–3."
source: "nodes/ln-core.md"
---

A mixed state is prepared by drawing pure states at random. The roof of a cost is the least average cost. This node lists what is proved about it in Lean 4 with Mathlib v4.36.0, in `lean/ConvexRoofs/Basic.lean` and `lean/ConvexRoofs/Core/`. Each statement is given in words, with its Lean name. None of the files contains `sorry`, `axiom` or `native_decide`, and each listed theorem rests on Lean's three standard axioms only: `propext`, `Classical.choice`, `Quot.sound`.

## How the objects are written

The space is $\mathbb C^\iota$ for a finite set $\iota$. A vector is a function $\psi:\iota\to\mathbb C$, of any length. A finite family $(\psi_k)$ *prepares* the matrix $\rho=\sum_k|\psi_k\rangle\langle\psi_k|$. In the usual words, the state $\psi_k/\|\psi_k\|$ occurs with weight $\|\psi_k\|^2$. A *cost* is a real function $F$ of vectors with $F(z\psi)=|z|^2F(\psi)$. So it is given by its values on unit vectors, $F(\psi)=\|\psi\|^2f(\psi/\|\psi\|)$, and $\sum_kF(\psi_k)$ is the average of $f$. The roof is
$$R_F(\rho)=\inf\Bigl\{\sum_kF(\psi_k)\;:\;\sum_k|\psi_k\rangle\langle\psi_k|=\rho\Bigr\}.$$

| Lean | Meaning |
|---|---|
| `cov ψ` | $\sum_k\lvert\psi_k\rangle\langle\psi_k\rvert$ |
| `IsCost F` | $F(z\psi)=\lvert z\rvert^2F(\psi)$. Continuity is a separate hypothesis |
| `roof F ρ` | $R_F(\rho)$, over families of any finite number of vectors |
| `normSq ψ` | $\lVert\psi\rVert^2$ |
| `expval W ψ` | the real part of $\langle\psi\rvert W\lvert\psi\rangle$ |

::: {.hyp #H1}

$\rho$ is a positive semidefinite matrix on $\mathbb C^\iota$, of rank $r$. Its trace need not be one.

:::

::: {.hyp #H2}

$F$ is a continuous cost.

:::

Infima of real numbers in Lean have the value $0$ when the set is empty or not bounded below. Under H1 and H2 neither happens: a positive semidefinite matrix has a preparation (`exists_cov_eq`), and a continuous cost satisfies $|F(\psi)|\le C\|\psi\|^2$ (`IsCost.exists_bound`).

With weights and unit vectors the definition is the usual one: for $\operatorname{tr}\rho=1$, $R_F(\rho)$ is the infimum of $\sum_kp_kF(u_k)$ over all mixtures $\rho=\sum_kp_k|u_k\rangle\langle u_k|$, with $p_k>0$, $\sum_kp_k=1$ and unit vectors $u_k$. `roof_eq_sInf_mixtures` in `Core/Mixtures.lean`.

## The theorems

**1. Preparations** (`Core/Roof.lean`). If the family $\psi$ prepares $KK^\dagger$, there is a family $\Xi$ that prepares the identity, with $K\Xi_k=\psi_k$, and with further members that $K$ sends to zero. `exists_mulVec_eq_of_cov_eq`. Conversely $K\Xi$ prepares $KK^\dagger$. `cov_mulVec`.

**2. Filters** (`Core/Roof.lean`). Under H1 and H2, $R_F(K\rho K^\dagger)=R_{F\circ K}(\rho)$ for every matrix $K$, also a singular or rectangular one. `roof_mul_mul_conjTranspose`.

**3. Convexity** (`Core/Roof.lean`). Under H2 the roof is subadditive, homogeneous and convex on the positive semidefinite matrices, and $R_F(|\psi\rangle\langle\psi|)=F(\psi)$. `roof_add_le`, `roof_smul`, `convexOn_roof`, `roof_vecMulVec`. It is the largest such function: if $G$ is subadditive, $G(0)\le0$ and $G(|\psi\rangle\langle\psi|)\le F(\psi)$, then $G\le R_F$. `le_roof_of_subadditive`.

**4. The best preparation** (`Core/Attained.lean`). Under H1 and H2 some preparation of $\rho$ by $r^2$ vectors, some of them possibly zero, has cost $R_F(\rho)$. `exists_optimal`.

**5. Continuity** (`Core/Attained.lean`). Under H2 the roof is continuous on the positive semidefinite matrices, also at singular ones. `continuousOn_roof`.

**6. Equal means** (`Core/EqualMeans.lean`). (a) A complex square matrix of trace zero has zero diagonal in some orthonormal basis. `exists_unitary_diag_eq_zero`. (b) The numerical range $\{\langle\psi|M|\psi\rangle:\|\psi\|=1\}$ of a complex matrix is convex (Toeplitz and Hausdorff). `convex_numericalRange`. (c) A state $\rho$ of rank $r$ is a mixture $\sum_{k=1}^rp_k|u_k\rangle\langle u_k|$ of $r$ pure states, $p_k>0$, with $\langle A\rangle_{u_k}=\operatorname{tr}A\rho$ and $\langle B\rangle_{u_k}=\operatorname{tr}B\rho$ for every $k$, $A$ and $B$ being two given Hermitian matrices. `exists_mixture_equal_means`, and `exists_cov_eq_equal_means` without normalisation.

**7. Duality** (`Core/Duality.lean`). Under H1 and H2,
$$R_F(\rho)=\sup\{\operatorname{tr}W\rho\;:\;W=W^\dagger,\ \langle\psi|W|\psi\rangle\le F(\psi)\text{ for all }\psi\}.$$
`isLUB_roof`, `roof_eq_sSup`. If $\rho$ is positive definite the supremum is attained. `exists_re_trace_mul_eq_roof`. If $W$ attains it, a preparation of $\rho$ is optimal exactly when $\langle\psi_k|W|\psi_k\rangle=F(\psi_k)$ for every member. `sum_eq_roof_iff`. At singular $\rho$ the supremum need not be attained. That is Statement 6 of [rf-duality]{.node} and is not formalised.

**8. Two costs at once** (`Core/TwoCosts.lean`). Let $f$ and $g$ be continuous costs. Under H1 there are numbers $a$, $b$ and a preparation of $\rho$ by $r^2$ vectors, some possibly zero, with $f(\psi_k)=a\|\psi_k\|^2$ and $g(\psi_k)=b\|\psi_k\|^2$ for every $k$. `exists_cov_eq_two_costs`. So every mixed state of rank $r$ is a mixture of at most $r^2$ pure states on which $f$ is constant and $g$ is constant. `exists_mixture_two_costs` in `Core/Mixtures.lean`. There is no topological hypothesis: Brouwer's theorem in the plane, which Mathlib lacks, is proved in `Core/Brouwer.lean` (`brouwer_closedBall`, `exists_fixedPoint_of_bounded`).

**9. No crossings** (`Core/Crossings.lean`), used in 8. Let $H(c)$ be Hermitian matrices that depend differentiably on two real parameters $c$. For every $\varepsilon>0$ there is one Hermitian $X$ with entries below $\varepsilon$ such that no $H(c)+X$, for any $c$, has a degenerate eigenvalue. `exists_small_shift_no_crossing`. In the natural parametrisation of Hermitian matrices by $\mathbb R^{n^2}$, almost every $X$ will do. `ae_no_crossing`.

**10. Root fidelity is the best pairing** (`Core/Pairing.lean`). For positive semidefinite $\rho,\sigma$ let $\operatorname{rF}(\rho,\sigma)=\operatorname{tr}\sqrt{\sqrt\rho\,\sigma\sqrt\rho}=\operatorname{tr}|\sqrt\rho\sqrt\sigma|$ (`rootFid`, `rootFid_eq_trace_abs`). It is the largest value of $\bigl|\sum_k\langle\Psi_k|\Phi_k\rangle\bigr|$ over all pairs of families with the same labels that prepare $\rho$ and $\sigma$. `isGreatest_rootFid`. Every preparation of $\rho$, extended by zero vectors, has a partner that prepares $\sigma$ and reaches this value. `exists_partner`.

**11. Fidelity is the pairing** (`Core/Pairing.lean`). Let $F$ be a continuous cost with $F(\psi)>0$ for $\psi\ne0$, $F^*(\psi)=\max_{\varphi\ne0}|\langle\varphi|\psi\rangle|^2/F(\varphi)$, and $S_{F^*}=-R_{-F^*}$ the greatest average of $F^*$. For $\rho$ as in H1,
$$\max_{\sigma\ne0}\frac{\operatorname{rF}(\rho,\sigma)^2}{R_F(\sigma)}=S_{F^*}(\rho).$$
`isGreatest_rootFid_sq_div_roof`, with `rootFid_sq_le_roof_mul` and `exists_rootFid_sq_eq_roof_mul`. The text also allows costs that take the value $+\infty$ and are only lower semicontinuous. That case is not formalised.

## The proof of Statement 8

The proof in `BOOK.md`, Section 2, uses that half-spaces of pure states have no small holes. The Lean proof is a different one, and shorter.

1. For a complex number $c$ let $G_c(\psi)=\bigl|f(\psi)+i\,g(\psi)-c\|\psi\|^2\bigr|$. This is a continuous cost. It vanishes on a unit vector exactly when $f+ig=c$ there. Since a best preparation exists, the theorem says that $R_{G_c}(\rho)=0$ for some $c$. Suppose it does not.
2. By duality there is for every $c$ a Hermitian $W$ with $\langle W\rangle\le G_c$ and $\operatorname{tr}W\rho>0$. If $W$ is lowered by a small multiple of the identity it also serves all nearby $c$. The matrices that serve a given $c$ form a convex set. So a partition of unity gives a family $W_c$, smooth in $c$.
3. The Hermitian matrices with a degenerate eigenvalue have codimension three (von Neumann and Wigner), and $c$ has two real parameters. So a small constant $X$ removes all degeneracies from $W_c+X$. The top eigenvector $\psi_c$ is then unique up to a phase, and $f(\psi_c)+i\,g(\psi_c)$ is continuous in $c$, and bounded.
4. By Brouwer's theorem some $c$ satisfies $f(\psi_c)+i\,g(\psi_c)=c$. So $G_c(\psi_c)=0$ and $\langle W_c\rangle\le0$ on the top eigenvector of $W_c+X$. The largest eigenvalue of $W_c+X$ is therefore at most the size of $X$. But it is at least $\operatorname{tr}(W_c+X)\rho/\operatorname{tr}\rho$, and $\operatorname{tr}W_c\rho$ has a positive lower bound on the disc of possible values $c$. For small $X$ this is a contradiction. ∎

The number two is the codimension of the degenerate matrices less one. For real symmetric matrices the codimension is two and the same argument gives one cost. For quaternions it is five, which gives four. The last two sentences are not formalised.

## What it says on the circle

For a qubit with real amplitudes the pure states are the points $\theta$ of a circle and a cost is a function $f(\theta)$. The Lean files treat complex amplitudes only. Statement 7 on the circle says that the roof at a point $x$ of the disc is the greatest value at $x$ of an affine function that lies below $f$ on the rim. Statement 8 needs complex amplitudes: on the circle one cost can be made constant, by the chord through $x$ whose ends have equal $f$, and two in general cannot.

## Is this the natural form?

Weights are absorbed in the length of the vectors, so there are no probabilities and no normalisation in the definition, and a filter is matrix multiplication. The price is that a member may be the zero vector. Statement 8 reads best as "the roof of $|f+ig-c|$ vanishes for some $c$" (`exists_roof_missCost_eq_zero`).

## Prior work

Statements 1 to 7, 10 and 11 are known. The sources are named in `BOOK.md` and in [rf-duality]{.node}. The codimension of the degenerate matrices is due to von Neumann and Wigner. For Statement 8 see the node [bk-twocosts]{.node}. No search was made for the proof given here.

## Checked how

`bin/roofs-lean gate` on every module: no `sorry`, `axiom` or `native_decide`. `bin/roofs-lean audit` for the axioms. The comparison of the Lean statements with this text is in `reviews/ln-core.md`.
