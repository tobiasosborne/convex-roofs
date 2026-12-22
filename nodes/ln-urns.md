---
id: "ln-urns"
title: "Bosons, chords and two urns in Lean"
status: "draft"
depends: "[ln-core]{.node} (the definition of the roof and its duality). The text is [bk-urns]{.node}, Statements 3 and 4, and [bk-chords]{.node}, Statements 1, 2 and 4."
source: "nodes/ln-urns.md"
---

Draw two particles from an urn that holds $N$ bosons and measure the same observable on both. This node lists what is proved about the two ways of drawing in Lean 4 with Mathlib v4.36.0, in `lean/ConvexRoofs/Urns/`. Each statement is given in words, with its Lean name. None of the files contains `sorry`, `axiom` or `native_decide`, and each listed theorem rests on Lean's three standard axioms only: `propext`, `Classical.choice`, `Quot.sound`. No reviewer has yet compared the Lean statements with this text.

## How the objects are written

One particle has the space $\mathbb C^\iota$, $\iota$ a finite set. A vector of $N$ particles is a function on the configurations $x=(x_1,\dots,x_N)$, $x_i\in\iota$. An operator is a matrix whose rows and columns are configurations. `cov`, `roof`, `expval` and `normSq` are those of [ln-core]{.node}.

| Lean | Meaning |
|---|---|
| `site A i` | the matrix $A$ acting on particle $i$ |
| `avg N A` | $\bar A=(A_1+\dots+A_N)/N$ |
| `condensate N u` | $u^N=u\otimes\dots\otimes u$ |
| `IsSymm Ψ` | $\Psi$ does not change when particles are permuted |
| `IsBose G` | $G$ is positive semidefinite, has trace one, and each of its columns is a symmetric vector |
| `density G` | the one-particle density matrix $\rho$, averaged over the particles |
| `mean G X`, `variance G X` | the real part of $\operatorname{tr}GX$, and $\operatorname{tr}GX^2-(\operatorname{tr}GX)^2$ |
| `sqCost A` | the cost $f(u)=\sum_k\langle A_k\rangle_u^2$ of a unit vector, extended by $F(zu)=\lvert z\rvert^2f(u)$ |
| `withReplacement A G` | $\sum_k\langle\bar A_k^2\rangle_G$ |
| `withoutReplacement A G` | $\sum_k$ of the mean of $\langle(A_k)_i(A_k)_j\rangle_G$ over the pairs $i\ne j$ |
| `bosonLevel N A ρ` | $L_N(\rho)$, the infimum of `withoutReplacement A G` over the states $G$ of $N$ bosons of density $\rho$ |

Three lemmas say that these are the usual objects. $\operatorname{tr}\rho A=\operatorname{tr}G\bar A$ for every $A$ (`trace_density_mul`). For bosons the density matrix of each single particle is $\rho$ (`IsBose.density_apply`). Every state of $N$ bosons is a mixture of pure states of $N$ bosons (`IsBose.exists_cov`).

::: {.hyp #H1}

$G$ is a state of $N\ge1$ bosons with one-particle density $\rho$. $A$ and $A_k$ are Hermitian, with finitely many $k$.

:::

A *preparation* of $\rho$ below is a finite family of unit vectors $\psi_k$ with weights $p_k\ge0$ and $\sum_kp_k|\psi_k\rangle\langle\psi_k|=\rho$.

## The theorems

**1. The spin identity** (`Spin.lean`). For $N\ge1$ bosons on a qubit, $\bar X^2+\bar Y^2+\bar Z^2=1+\frac2N$ on symmetric vectors. `IsSymm.sum_avg_pauli_sq`, and `IsBose.sum_mean_avg_pauli_sq` for states. The proof uses $X\otimes X+Y\otimes Y+Z\otimes Z=2\,\mathrm{SWAP}-1$.

**2. Chords** (`Chords.lean`). Under H1 on a qubit, let $r$ be the Bloch vector of $\rho$ and $|r|<1$. There is one preparation of $\rho$, by six unit vectors, such that for all Hermitian $A$ at once
$$\operatorname{Var}_G(\bar A)=\Bigl(1+\frac2{N(1-|r|^2)}\Bigr)\operatorname{Var}\langle A\rangle_\psi .$$
`IsBose.exists_chord_ensemble`.

**3. Which covariances occur** (`Chords.lean`). For every state $\rho$ of a qubit, pure ones included, the covariance matrices of the Bloch vector over the preparations of $\rho$ are exactly the real matrices $P\ge0$ with $\operatorname{tr}P=1-|r|^2$. `covariance_iff`.

**4. Quadratic costs on a qubit** (`Chords.lean`). For $f(v)=v\cdot Kv+k\cdot v$ on the sphere, $K$ real symmetric, the roof at a state with Bloch vector $r$ is $f(r)+(1-|r|^2)\lambda$, with $\lambda$ the least eigenvalue of $K$. `roof_quadratic_eigenvalues`. The version `roof_quadratic` takes $\lambda$ as the least value of $v\cdot Kv$ on unit vectors.

**5. The nearest condensate** (`Nearest.lean`, `Squares.lean`). (a) A symmetric vector orthogonal to $u^N$ for every $u$ is zero. `IsSymm.eq_zero_of_condensate`. (b) For $N\ge1$ every symmetric $\Psi\ne0$ has a unit vector $u$ for which $|\langle u^N|\Psi\rangle|$ is greatest, and this overlap is not zero. `IsSymm.exists_nearest`. (c) For such $u$ and every matrix $B$, $\langle u^N|\bar B\Psi\rangle=\langle u|B|u\rangle\,\langle u^N|\Psi\rangle$. `nearest_avg`. (d) For such $u$ and Hermitian $A$, $\operatorname{Re}\bigl(\langle u^N|\bar A^2\Psi\rangle/\langle u^N|\Psi\rangle\bigr)\ge\langle A\rangle_u^2$. `sq_expval_le_of_nearest`.

**6. Two urns** (`TwoUrns.lean`). Let $\rho$ be a state, $N\ge2$, and $f=\sum_k\langle A_k\rangle^2$. Then
$$L_N(\rho)\le R_f(\rho)\le\sum_k\langle\bar A_k^2\rangle_G\quad\text{for every state }G\text{ of }N\text{ bosons of density }\rho .$$
`two_urns`. The second inequality holds for every $N$. `roof_sqCost_le`.

**7. The gap** (`TwoUrns.lean`, `Pairs.lean`). In the setting of 6,
$$0\le R_f(\rho)-L_N(\rho)\le\frac{\operatorname{tr}(\rho\sum_kA_k^2)-R_f(\rho)}{N-1}.$$
`roof_sub_bosonLevel_le`. For every preparation of $\rho$, $\operatorname{tr}(\rho\sum_kA_k^2)$ minus its cost is the mean over the preparation of $\sum_k\operatorname{Var}_\psi(A_k)$. `mean_sub_cost_eq`. The bound comes from an identity: $\sum_k\langle\bar A_k^2\rangle_G$ is $\frac1N\operatorname{tr}(\rho\sum_kA_k^2)$ plus $1-\frac1N$ times the mean without replacement. `withReplacement_eq`.

**8. One ensemble for all squares** (`OneEnsemble.lean`). Under H1, in every finite dimension, there is one preparation of $\rho$ such that for all Hermitian $A$ at once $\sum_kp_k\langle A\rangle_{\psi_k}^2\le\langle\bar A^2\rangle_G$. `IsBose.exists_one_ensemble`.

**9. The three-point inequality** (`ThreePoint.lean`). Let $\varphi$ be twice continuously differentiable on the line with $\varphi$ and $\varphi''$ convex. For $a,c\ge0$ with $a+c\le1$,
$$\tfrac12[\varphi(a+c)+\varphi(a-c)]\le(1-a)\varphi(0)+a\varphi(1)+\tfrac{c^2}2[\varphi(1)+\varphi(-1)-2\varphi(0)].$$
`three_point`. The mirror image for $a\le0$ is `three_point_neg`. For $\varphi$ convex on $[-1,1]$ the case $a=0$ implies all others, with no derivative. `three_point_of_even`.

**10. Two bosons on a qubit** (`TwoBosons.lean`). For $N=2$ there is one preparation of $\rho$, by eight unit vectors, with $\sum_kp_k\varphi(\langle A\rangle_{\psi_k})\le\langle\varphi(\bar A)\rangle_G$ for all Hermitian $A$ and all $\varphi$ as in 9 at once. `two_bosons`. There $\varphi(\bar A)$ is Mathlib's functional calculus. `two_bosons_outcomes` says the same with the probabilities of the measurement results written out.

## Where the proofs differ from the text

- Statement 8 is proved here from Statement 6 by separating two convex sets of real matrices: the second moments of the preparations, a compact set, and the matrices below $\operatorname{Re}\operatorname{tr}G\bar T_i\bar T_j$, for a spanning family $T_i$ of the Hermitian matrices. [bk-urns]{.node} obtains it, with an upper bound as well, from its Statement 1 and without the duality of the roof.
- Mathlib v4.36.0 has the compactness of convex hulls for finite sets only, as far as we found. `isCompact_convexHull_of_finiteDimensional` proves it for compact sets in finite dimension, from Carathéodory's theorem.
- Statement 10: instead of the exact formula for $P_+$, each of the two outer results is shown to have probability at least $c^2/2$. The basis in which $\Psi$ is diagonal is found for two levels directly.

## What is not formalised

- [bk-urns]{.node}: Statement 1 (nearest pairs), the bound for two different particles in Statement 2, the upper bound and the case of two observables in Statement 3, the sharpness of the constants, that $L_N$ is attained, Statement 5 (smooth functions) and Statement 6 (only squares).
- [bk-chords]{.node}: the second half of 2(a), 2(c) to 2(e), Statement 3 (the window), Statement 5 (three and more bosons) and Statement 6 (three levels and more).

## What it says on the circle

The Lean files treat complex amplitudes only. The house example is still covered by its simplest cost, $f=x^2=\langle X\rangle^2$. Statement 4 with $K=\operatorname{diag}(1,0,0)$, $k=0$ gives the roof $x_0^2$ at the point $(x_0,z_0)$ of the disc, and the best preparation is the chord $x=x_0$, which is real. Statements 6 and 7 with the one observable $X$, $X^2=1$, then read
$$x_0^2\le\langle\bar X^2\rangle_G,\qquad0\le x_0^2-L_N\le\frac{1-x_0^2}{N-1}.$$
These two lines are read off from the theorems and are not Lean statements of their own. For two real squares and real preparations, Statement 6 fails from $N=3$ on ([bk-chords]{.node}, Statement 2(e)).

## Is this the natural form?

For Statements 1 to 5, 9 and 10 we have no better form. Statements 6 to 8 are weaker than the text now offers: Statement 3 of [bk-urns]{.node} gives one preparation with a bound on both sides, and 6 to 8 follow from it. That is the form to formalise next. Statement 5 is most of what it needs.

## Prior work

See [bk-urns]{.node} and [bk-chords]{.node}, "What was already known". We made no search for earlier formalisations.

## Checked how

`bin/roofs-lean gate` on the eleven modules of `lean/ConvexRoofs/Urns/`: no `sorry`, `axiom` or `native_decide`. The axioms of the theorems named in this node were printed with `#print axioms`. The orchestrator read the statements against [bk-urns]{.node} and [bk-chords]{.node}. A fresh reviewer has not.
