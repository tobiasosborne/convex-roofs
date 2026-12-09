---
id: "rb-table"
title: "The same statement four times"
status: "accepted"
depends: "[rb-shape]{.node}, [rb-toeplitz]{.node}, [rb-schur]{.node}, [rb-closed]{.node}, [rb-bosons]{.node}, [rb-formation]{.node}, [rb-analysis]{.node}, [rb-beyond]{.node}."
source: "nodes/rb-table.md"
---

At the centre of the disc, pick the cost $\cos 4\theta$. Either diagonal of the square of minima gives a fair pair of pure states. Both pairs cost $-1$. One supporting plane touches all four corners, even when the mixture uses only two. [rb-toeplitz]{.node}, Statement 4.

::: {.hyp #H1}

Write $m=z+ix$ with $z$ to the right and $x$ up. A mixture is a probability law for the rim point $w=e^{i\theta}$. Its moments are $c_\ell=\int w^\ell\,d\mu$, so $c_0=1$ and the mean is $c_1=m$. In the first two rows the cost is a real trigonometric polynomial of degree $k\ge2$. Here a positive matrix may have zero eigenvalues. For a polynomial boson level, fix $N\ge k$ and an energy operator whose expectation when all particles occupy the same rim state is $f(\theta)$. Such a product state is a real condensate. For $\cos k\theta$ with $k=3,4$ the fixed operator is the Hermitian part of $(Z+iX)^{\otimes k}$. Its expectation on identical pure qubits with Bloch vector $\mathbf n$ is the harmonic extension $\operatorname{Re}[(n_z+i n_x)^k]$.

In the entropy row, $k\ge1$ is the Fourier cutoff. The final row uses the qubit Bloch ball. Its pure states $P$ lie on the sphere, and $N$ copies give $P^{\otimes N}$. A partial transpose transposes the indicated copies in the computational basis. Sphere polynomials use the three Bloch coordinates.

:::

::: {.statement title="1. The cheapest mixture at a given mean"}

Under [H1]{.usehyp}, **the roof at $m$ is the cheapest way of mixing pure states to mean $m$**. Its height is $R_f(m)=\min_{\mu:\,c_1=m}\int f\,d\mu$. In the polynomial rows the hull, optimal moments, best plane and cheapest condensate mixture give this height. Fixed-operator levels can fall below it. The entropy row gives two limits and the sphere row gives qubit analogues at the degrees stated.

The three heights in each example are numerical roof values shown to at most six decimal places at $m=0$, $m=0.9e^{i\pi/6}$ and $m=e^{i\pi/4}$, in that order. The middle point lies beyond a side of both regular polygons. The entropy cost is $h_2((1+\cos\theta)/2)$, where $h_2$ is binary entropy in bits and $F(s)=h_2((1+\sqrt{1-s^2})/2)$.

::: {.compact-table}

| Question | Geometry | Matrices | Certificates | Bosons |
|:--------|:--------------------|:--------------------|:--------------------|:--------------------|
| What the roof is | Lift the rim to $(\cos\theta,\sin\theta,f(\theta))$. Read the bottom of its convex hull above $m$. [rb-shape]{.node}, Statement 1. | Minimise the mean cost over one positive matrix of size $k+1$. Its diagonals are constant, with entries $c_{l-j}$ (a Toeplitz matrix). [rb-toeplitz]{.node}, Statement 3. | Raise an affine plane $y$ under the rim. Its greatest height at $m$ is the roof. [rb-toeplitz]{.node}, Statement 3. The gap on the rim is a squared modulus $\lvert q(w)\rvert^2$. [rb-toeplitz]{.node}, Statement 1. | At fixed one-particle state, minimising over positive rescaled matrices gives the level. Requiring constant diagonals gives the roof. [rb-bosons]{.node}, Statement 2. |
| Where the weight sits | On a two-contact chord, polygon side or triangle the weights are unique. Inside a polygon with four or more corners the weights can vary. [rb-shape]{.node}, Statement 1. | For a given optimal moment list, the roots of the least-degree monic polynomial in its matrix kernel are exactly the occupied atoms. [rb-toeplitz]{.node}, Statement 4. If the Schur sequence first reaches the rim at $\gamma_n$, it stops there and the law has exactly $n$ atoms. [rb-schur]{.node}, Statement 2. | Every cheapest law puts its weight on zeros of $q$. There are at most $k$ contacts, and some cheapest law uses at most three points. [rb-toeplitz]{.node}, Statement 4. | Draw a contact with its mixture weight and put all $N$ particles there. Averaging these condensates gives the roof energy. [rb-bosons]{.node}, Statement 1. [rb-bosons]{.node}, Statement 2. |
| $\cos^2\theta$ | The vertical chord through $m$ has height $z^2$. Heights $0$, $0.6075$, $0.5$. [rb-closed]{.node}, Statement 1. | Only $\operatorname{Re}c_2$ enters the price $(1+\operatorname{Re}c_2)/2$. The vertical chord minimises it. [rb-closed]{.node}, Statement 1. | Subtracting the tangent plane $2z\cos\theta-z^2$ leaves $(\cos\theta-z)^2$ on the rim, as in the proof of [rb-bosons]{.node}, Statement 7.1. | At the centre the $Z\otimes Z$ level is negative while the condensate mixture costs zero. [rb-bosons]{.node}, Statement 4. |
| $\cos 3\theta$ | The roof is flat over a triangle. Beyond a side, mix the ends of the chord parallel to it. Heights $-1$, $-0.444271$, $-0.707107$. [rb-closed]{.node}, Statement 2. | Minimise $\operatorname{Re}c_3$ over the positive four-by-four Toeplitz matrix at mean $m$. [rb-toeplitz]{.node}, Statement 3. | The plane at $-1$ touches the three minima. Beyond a side the tangent to the rising profile touches the two ends of the chord. [rb-closed]{.node}, Statement 2. [rb-toeplitz]{.node}, Statement 3. | Equal weights at the three minima give condensate energy $-1$ at the centre. The harmonic extension has three-particle level $-4$ there, as computed after [rb-bosons]{.node}, Statement 3. |
| $\cos 4\theta$ | Inside the square the corners can trade weight. Beyond it one chord suffices. Heights $-1$, $-0.90755$, $-1$. [rb-closed]{.node}, Statement 2. | Minimise $\operatorname{Re}c_4$ over the positive five-by-five Toeplitz matrix at mean $m$. [rb-toeplitz]{.node}, Statement 3. | Over the square the gap is $\lvert1+w^4\rvert^2/2$. Either fair diagonal at the centre uses just two of its four zeros. [rb-toeplitz]{.node}, Statement 4. | Either fair diagonal gives energy $-1$ at the centre. The harmonic extension has four-particle level $-8$ there, as computed after [rb-bosons]{.node}, Statement 3. [rb-toeplitz]{.node}, Statement 4. |
| Entropy of $Z$ | Both ends of the horizontal chord cost $F(\lvert x\rvert)$. Heights $0$, $0.301023$, $0.600876$. [rb-closed]{.node}, Statement 3. | Keep the Fourier modes through $k$ and solve for their roof. The largest error over the disc falls as $k^{-2}$. [rb-formation]{.node}, Statement 2. | The tangent to the convex profile $F(\lvert x\rvert)$ supports the roof along the chord. Keeping $x$ fixed attains the convexity bound. [rb-closed]{.node}, Statement 3. | On the span of $\lvert00\rangle,\lvert11\rangle$ this height is the entanglement of formation. The worst gap to its $N$-pair level is of order $(\log N)/N$. [rb-formation]{.node}, Statement 1. [rb-formation]{.node}, Statement 3. |
| On the sphere | For a quadratic, draw the chord through the mean in a direction of least quadratic cost. If two directions tie for least, a whole circle can carry weight. [rb-beyond]{.node}, Statement 1. | Positivity before and after transposing one of three copies tests cubic moments exactly. At four copies even testing every cut can admit impossible quartic moments. [rb-beyond]{.node}, Statement 3. | For a given polynomial and mean, the gap above a supporting plane is a sum of squares on the sphere at some finite degree. [rb-beyond]{.node}, Statement 5. | For $2j$ copies transpose the first $j$. A choice of polynomial basis makes the result the sphere moment matrix. [rb-beyond]{.node}, Statement 2. |

:::

:::

## Reading across the table

::: proof

::: {.step #s1}

**The height.** Averages of lifted rim points give the hull. The bottom of its vertical section therefore minimises average cost. [rb-shape]{.node}, Statement 1.

::: pf
Positive Toeplitz matrices with $c_0=1$, $c_1=m$ give exactly the possible moment lists. Their minimum cost $\sum_{\ell=-k}^k\hat f_\ell c_\ell$ equals the best plane height. Multiplying the moment matrix on either side by the fixed condensate amplitudes gives the density matrix $D_a\mathbb T_N(c)D_a^\dagger$ with that very energy. [rb-toeplitz]{.node}, Statement 2. [rb-toeplitz]{.node}, Statement 3. [rb-bosons]{.node}, Statement 2.
:::
:::

::: {.step #s2}

**The weights.** The excess above the plane is $\int\lvert q\rvert^2\,d\mu=q^\dagger\mathbb T_k(c)q$. Equality puts the law on the contacts and the coefficient vector of $q$ in the matrix kernel. [rb-toeplitz]{.node}, Statement 4.

::: pf
A singular list fixes its weights. A prescribed mean can admit several optimal lists, as in the square. Schur coordinates count the occupied points, and the condensate mixture uses the same points with the same weights. A rim state has one atom. For an affine cost every feasible law is optimal. [rb-shape]{.node}, Statement 1. [rb-schur]{.node}, Statement 2. [rb-bosons]{.node}, Statement 1.
:::
:::

::: {.step #s3}

**The three polynomial examples.** The vertical chord attains the square bound. Inside either regular polygon, mix the minima. Outside, project onto the outward normal of the facing side. Both chord ends attain the tangent bound at that projection, so they minimise the corresponding moment objective. [rb-closed]{.node}, Statement 1. [rb-closed]{.node}, Statement 2. [rb-toeplitz]{.node}, Statement 3.

::: pf
The harmonic operator’s expectation in [H1]{.usehyp} follows by multiplying the single-qubit expectations. Its level at $N=k$ and $m=0$ is $-2^{k-1}$, as computed after [rb-bosons]{.node}, Statement 3. For all three examples one can also choose the operator to fit the target. Adding the positive term built from $qq^\dagger$ to the plane's field makes the level exactly $y(m)$ for every $N\ge k$. For $\cos^2\theta$ this amounts to adding $(1-z^2)Y\otimes Y$ to $Z\otimes Z$. [rb-bosons]{.node}, Statement 7. [rb-bosons]{.node}, Statement 7.1.
:::
:::

::: {.step #s4}

**The entropy.** On the rim $h_2((1+\cos\theta)/2)=F(\lvert\sin\theta\rvert)$. Convexity bounds the average below by $F(\lvert x\rvert)$, and the two ends of the horizontal chord attain it with equal entanglement. [rb-closed]{.node}, Statement 3. [rb-formation]{.node}, Statement 1.

::: pf
The matrix gives the exact roof of the truncated series. The discarded tail bounds the change in every average and a pure state attains the full error. Measuring entanglement on $N$ logical pairs gives the formation level. Its bounds recover the same chord height as $N$ grows. [rb-formation]{.node}, Statement 2. [rb-formation]{.node}, Statement 3.
:::
:::

::: {.step #s5}

**The sphere.** For a quadratic, the excess is the average of a positive quadratic form in the displacement from the mean. Its zero directions give the cheapest chords. Conversely, resolving a covariance matrix into its eigendirections constructs an ensemble of chords with exactly those second moments. [rb-beyond]{.node}, Statement 1.

::: pf
For $2j$ copies, let $G$ be the mixture matrix after transposing the first $j$ copies. In any basis of sphere polynomials of degree at most $j$, the matrix of mean products of basis functions with their conjugates is $AGA^\dagger$ for a fixed invertible $A$. A sum of squares for the supporting gap makes this test exact at a sufficient order. The cubic test works at three copies. A quartic can need more than four. [rb-beyond]{.node}, Statement 2. [rb-beyond]{.node}, Statement 3. [rb-beyond]{.node}, Statement 5.
:::
:::

::: {.step .qed}

::: pf
Steps 1–3 identify the exact circle programmes, their witnesses and their attaining mixtures. Steps 4–5 give the stated limits and degree qualifications.
:::
:::
:::

## Gaps

For the fixed harmonic extensions of $\cos 3\theta$ and $\cos 4\theta$, the gap from the geometric roof is $O(1/N)$. Its leading coefficient at general interior means is open. For $Z\otimes Z$ the corresponding coefficient is $1-z^2$. [rb-bosons]{.node}, Statement 8. [rb-bosons]{.node}, Statement 6.

At degree four on the sphere, the four-copy partial-transpose tests already give a wrong roof for some costs. [rb-beyond]{.node}, Statement 3. The finite certificate in the last row allows its degree to depend on the cost and state. The discussion after [rb-beyond]{.node}, Statement 5, leaves open whether a single finite matrix programme can describe *all* quartic sphere moment lists.

::: check

**Numerical check.** Run `bin/light -- .venv/bin/python -I test/rebit/rb-table/check_rb_table.py` from the repository root. It checks the table citations against the nodes and DAG, and the sample heights against `runs/rebit/core/roof.csv` and the closed formulas. It writes the inputs, tolerances and differences to `runs/rebit/rb-table/check.json`.

:::

## Is this the natural form?

For a polynomial the boson column uses the original mixture and its exact cost at every $N\ge k$. Cooling asks which mixture emerges when spreading weight is rewarded. At an interior mean the warm law has a smooth density. As it cools it can select particular corner weights on a flat face. [rb-bosons]{.node}, Statement 2. [rb-analysis]{.node}, Statement 2. [rb-analysis]{.node}, Statement 4.

## Review r1: what changed

Review marks and citations now point to the current results. The table identifies the fixed operators, the entropy limits and the sphere setting. Its weight row explains how a chosen moment list determines the atoms.
