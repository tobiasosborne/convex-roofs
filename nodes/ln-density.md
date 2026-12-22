---
id: "ln-density"
title: "Formation, cost and density in Lean"
status: "draft"
depends: "[ln-core]{.node}. The text is `explore/book/BOOK.md`, Sections 4 and 7, `explore/book/copies.md` and `explore/book/density.md`, Section 1."
source: "nodes/ln-density.md"
---

This node lists what is proved in Lean 4 about the cost of many pairs at a given density, in `lean/ConvexRoofs/Density/` and `lean/ConvexRoofs/Coins.lean`. Each statement is given in words, with its Lean name. **No reviewer has compared the Lean statements with the text yet.** Lean checks the proofs. It does not check that a definition says what the words say.

**What is missing.** The equality $E_*=E_C$ is not proved here. The inequality $E_*\le E_C$ is (Statement 4). The parts for the other direction are Statements 11 to 13, and the last two steps are open. Also open: the first half of [bk-onepure]{.node}. The plan is in `waves/wave-08-tasks/lean-density-report.md`.

## How the objects are written

A *site* is one pair, with a finite set $\iota$ of basis states. A vector of a finite set $S$ of sites is a function $\chi:(S\to\iota)\to\mathbb C$. The reduced matrix of site $k$ is $\chi_k$, and the *density* is the average $\frac1{|S|}\sum_k\chi_k$. Logarithms are natural. Nothing depends on the base, except the constant $\log(N+1)$ in Statement 10, which scales with it.

| Lean | Meaning |
|---|---|
| `AdditiveCost ι` | a cost $F$ of vectors for every finite set of sites: $F(z\chi)=\lvert z\rvert^2F(\chi)$, additive on tensor products of unit vectors, independent of the names of the sites, and at most $Cn$ in absolute value on unit vectors of $n$ sites |
| `site k ω`, `density ω` | reduced matrix, density |
| `F.eStar ρ` | $E_*(\rho)$, the infimum of $F(\chi)/n$ over $n\ge1$ and unit vectors $\chi$ of $n$ sites with density $\rho$ |
| `F.formation ρ` | $E_F(\rho)$, the roof of $F$ for one site |
| `F.copies ρ n` | the roof of $F$ at $\rho^{\otimes n}$ |
| `F.eCost ρ` | $E_C(\rho)$, the infimum over $n\ge1$ of `F.copies ρ n / n` |
| `F.block T` | the same cost, with a block of the sites $T$ regarded as one site |
| `entanglement α β` | the entropy of entanglement, a site being one pair with basis states $\alpha\times\beta$ |

::: {.hyp #H1}

$F$ is an additive cost and $\rho$ is a state of one site, that is, positive semidefinite with trace one. It may be singular.

:::

## The theorems

**1. The entropy of entanglement is an additive cost** (`Density/Entropy.lean`, `EntropyCost.lean`). For a unit vector it is the von Neumann entropy of Alice's reduced matrix, and also of Bob's. It is nonnegative and at most $n\log|\alpha|$ on $n$ pairs. `entanglement`, `entanglement_eq_entropy_alice`, `entanglement_eq_entropy_bob`, `entanglement_nonneg`, `entanglement_le`. It is a continuous function of the vector. `continuous_entanglement` in `EntropyContinuous.lean`. So all statements below hold for it.

**2. The block construction** (`Density/Least.lean`). Let $\chi_i$ be finitely many unit vectors, of $n_i$ sites, with density $\rho_i$, and $p_i$ probabilities. Then $E_*(\sum_ip_i\rho_i)\le\sum_ip_iF(\chi_i)/n_i$. `eStar_mix_le`. The density is met exactly, by a few further sites in pure states. This uses that a positive matrix on $\iota$ whose trace is an integer $k\ge|\iota|$ is a sum of $k$ projectors on unit vectors. `exists_unit_cov_of_trace` in `UnitSum.lean`.

**3. Convexity, and mixtures** (`Density/Formation.lean`). $E_*$ is convex. `convexOn_eStar`. If $\omega$ is a state of $n$ sites with density $\rho$, then $n\,E_*(\rho)$ is at most the roof of $F$ at $\omega$. `card_mul_eStar_density_le_roof`.

**4. Density, cost, formation** (`Density/Formation.lean`, `Limit.lean`). Under H1, $E_*(\rho)\le E_C(\rho)\le E_F(\rho)$, and $E_C(\rho)$ is also the limit of `F.copies ρ n / n`. `eStar_le_eCost`, `eCost_le_formation`, `tendsto_copies`.

**5. If copies are cheaper, some pure state is** (`Density/Formation.lean`). If $E_C(\rho)<E_F(\rho)$, then for some $n\ge1$ there is a unit vector $\chi$ of $n$ sites with density exactly $\rho$ and $F(\chi)<n\,E_F(\rho)$. `exists_vector_of_eCost_lt`. This is the second half of the theorem of `BOOK.md`, Section 7. The first half is not formalised.

**6. $E_C$ is convex** (`Density/Convex.lean`), for every additive cost. `eCost_mix_le`.

**7. The universal property** (`Density/Pure.lean`, `Universal.lean`). For a unit vector $\chi$ of the sites $T$, the least cost per block at the block density $|\chi\rangle\langle\chi|$ is $F(\chi)$. `eStar_block_proj`. Call a family of functions $G$, one for the states of each finite set of sites, *extensive* if $|S|\,G(\rho)\le G(\omega)$ whenever $\omega$ is a state of the blocks $S$ with block density $\rho$. Then the family $E_*$ is extensive, equals $F$ on pure states, and is the greatest extensive family that is at most $F$ on pure states. `extensive_eStar`, `le_eStar_of_extensive`, together `eStar_universal`.

**8. Correlations never help** (`Density/Correlation.lean`). Let $\omega$ be a state of the sites $T$ with reduced matrices $\omega_t$. As states of one block, $E_*(\bigotimes_t\omega_t)\le E_*(\omega)$. `eStar_tprod_le`. For states $\rho_t$ of one site, $E_*(\bigotimes_t\rho_t)\le\sum_tE_*(\rho_t)$. `eStar_tprod_le_sum`. For equal states there is equality, $E_*(\rho^{\otimes n})=n\,E_*(\rho)$ for $n\ge1$. `eStar_tpow`. These are statements about $E_*$. For $E_C$ they would follow from $E_*=E_C$.

**9. The entropy of entanglement to first order** (`Density/EntropyTangent.lean`). Let $\psi$ be a unit vector with Alice's matrix $\tau$, which may be singular, and $g(\psi)=-2(\log\tau\otimes1)\psi$. For every $\eta$ and $\delta>0$ and all small real $\varepsilon$, $F(\psi+\varepsilon\eta)\le F(\psi)+\varepsilon\operatorname{Re}\langle\eta,g(\psi)\rangle+\delta|\varepsilon|$. `entanglement_le_tangent`. And $g(\psi\otimes\varphi)=g(\psi)\otimes\varphi+\psi\otimes g(\varphi)$. `entropyTangent_tens`. This is a step towards the first half of [bk-onepure]{.node}.

**10. Coins** (`Coins.lean`). Let $\rho$ be a state on the span of $|00\rangle$ and $|11\rangle$, $s=2|\langle00|\rho|11\rangle|$, $h$ the entropy of a coin and $E(s)=h\bigl(\tfrac12(1+\sqrt{1-s^2})\bigr)$.
(a) $E$ is convex and increasing on $[0,1]$. `E_convexOn`, `E_monotoneOn`. (b) The roof of the entanglement at $\rho$, over vectors in this span, is $E(s)$. `roof_coinCost`. (c) Let $N\ge1$ bosonic pairs have density $\rho$, and let $K$ be the number of pairs found in $|11\rangle$. The least mean of $\log\binom NK$ over all such states lies between $N\,E(s)-\log(N+1)$ and $N\,E(s)$. `coins`. The least mean is an infimum in Lean, and that it is attained is not proved. The lower bound holds for every state of $N$ pairs with density $\rho$, bosonic or not. `le_meanLogChoose`. For any state of $N$ pairs the entropy of the word of $N$ results is at least $\sum_kE(2|c_k|)$, with $c_k$ the off-diagonal entry of the state of pair $k$. `sum_sites_le_entropy`.

The remaining statements are made for the proof of $E_C\le E_*$.

**11. The entropy of a part** (`Density/Mixed.lean`, `EntropyParts.lean`). For a positive matrix $\theta$ of many pairs let $h(\theta)$ be the entropy of Alice's part, extended by $h(c\theta)=c\,h(\theta)$. Then $h=F$ on pure states; $h(\omega)+h(\tau)\le h(\omega+\tau)$; the cost of a vector of several blocks is at most the sum of $h$ over the reduced matrices of the blocks; and to replace one pair, with probability $s$, by a fresh pair in the state $\rho$ costs at most $\delta(s)=h_2(s)+2s\log|\alpha|$, where $h_2(s)$ is the entropy of a coin with bias $s$. The bound does not depend on the number of pairs, and $\delta(s)/\sqrt s\to0$ as $s\to0$. These four properties are the structure `PartCost`, and `aliceEntropy` proves them. On the way: concavity, the mixing bound and subadditivity of the von Neumann entropy. `sum_entropyHom_le`, `entropy_sum_le`, `entropyHom_le_sum_site`.

**12. A map close to the identity** (`Density/Kraus.lean`). Let $\omega$ be a state of the sites $I$ whose reduced matrices are all equal to $\rho$. There is a constant $c>0$ such that for all $t>0$ with $ct^2\le\frac12$ there are finitely many matrices $K_a$ for which $\Lambda(X)=\sum_aK_aXK_a^\dagger$ has two properties. $\Lambda(\rho^{\otimes I})=(1+t)\rho^{\otimes I}-t\omega$. If site $i$ is in the state $X$ and all others are in the state $\rho$, then after $\Lambda$ the site $i$ is in the state $(1-ct^2)X+ct^2\rho$. `exists_kraus`. The state changes to first order in $t$ and one site sees only the second order.

**13. Many refreshed pairs** (`Density/Noise.lean`). If each of $N$ pairs of a state $\theta$ is replaced by a fresh pair with probability $q$, one after the other, $h$ grows by at most $N\delta(q)$. `PartCost.h_noisyAll_le`.

## What it says on the circle

On the circle the pure states of a qubit are $\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle$. With $|0\rangle,|1\rangle$ read as $|00\rangle,|11\rangle$ the cost is the entropy of the coin with bias $\sin^2\frac\theta2$, and $s=2|\langle00|\rho|11\rangle|$ is the distance of $\rho$ from the diameter through the two product states. Statement 10(b) says that the roof depends on this distance only and has the value $E(s)$. It is reached on the chord through $\rho$ parallel to the diameter, whose ends have the same $s$. Lean treats complex amplitudes, so $s$ is there the distance from the axis of the ball. On this span the entropy of a word of results is additive over pairs in the form of `sum_sites_le_entropy`, so correlated pairs cannot be cheaper: $E_*=E_C=E_F=E(s)$ for vectors in this span. The last sentence follows from Statement 10 and is not a Lean theorem.

## Is this the natural form?

The theorems on $E_*$ use only that the cost is additive on products, bounded per site and independent of the names of the sites. So they are stated for `AdditiveCost`, and entanglement enters once, as the instance. In Statement 2 the three quantities of a vector, the sum of its reduced matrices, its number of sites and its cost, add under tensor products. The block construction is then a statement about sums, and no large tensor product is written down. Statement 7 is a short description of $E_*$ that does not mention an infimum.

## Prior work

Statement 5 with ensembles in place of one pure state is close to Shirokov, quant-ph/0308168, Theorem 2; see [bk-onepure]{.node}. Convexity of $E_C$ is due to Donald, Horodecki and Rudolph; the local source has not been read for this node. The lower bound in Statement 10 is Vidal, Dür and Cirac, quant-ph/0112131, Eqs. (16) and (19), repeated. The argument for which Statements 11 to 13 are made is the one of Schmitt, arXiv:2612.24962, Lemma 1.2, with the sites refreshed one after the other. That $E_*=E_C$ follows from this and other preprints of December 2026 is explained in `BOOK.md`, Section 7. For what was read of these papers see `waves/wave-08-tasks/prior-report.md`. We did not find Statement 7 in print.

## Checked how

22 December 2026. `bin/roofs-lean gate` on `Coins` and all modules of `Density/`: builds, no `sorry`, `axiom` or `native_decide`. `#print axioms` for 42 names, among them every theorem named above: each rests on `propext`, `Classical.choice` and `Quot.sound` only. Not done: the comparison of the Lean statements with this text by a second reader. It belongs in `reviews/ln-density.md`.
