# Review of qb-setup — round 1

Reviewer: GPT-6.2 Astra  
Verdict: FIX NEEDED

## Blockers

None. The support reduction and roof identity in Statement 3 hold for every continuous cost. The following corrections concern what the node tells the reader to measure, which product cases occur, and when real preparations suffice.

## Major issues

1. **Identify the effect measured on the partner.** Statement 2, lines 76–80, says to transpose in the purification basis but then calls $M_i$ the effect on the partner. In the displayed identity $M(B)$ is the transpose **of** that physical effect. For the standard Bell pair and the outcome $P_{+y}$, measuring $P_{+y}$ on the partner prepares $P_{-y}$ on the first qubit. To obtain $P_{+y}$, measure $P_{+y}^{\mathsf T}=P_{-y}$. Call the physical effect $F(B)$ and write $\sqrt\rho F(B)^{\mathsf T}\sqrt\rho=\int_B P(x)\,dq(x)$, or explicitly say “measure $M(B)^{\mathsf T}$”. Fix the label space and identify assignments equal almost surely, as in [fd-ensembles]{.node}, Statement 1. For a law whose labels are the rays themselves, its outcome must prepare the ray used as its label. For a continuous measurement the *density* of the effects has rank one almost everywhere. An event containing several outcomes can have a rank-two effect.
2. **There is no product-free two-qubit support, and the zero form has no root multiplicities.** The sentence immediately after Statement 4 (line 231) assigns all four possibilities to two qubits. Its own proof gives the correction. On a two-qubit plane the only minor is one binary quadratic. If nonzero it has two complex roots counted with multiplicity, giving a point or a chord of separable states. If identically zero the whole ball is separable. The empty intersection occurs in the displayed $2\times3$ example. In 4(c) and its proof, give multiplicities only for $q_V\ne0$. For $V=\operatorname{span}\{|00\rangle,|01\rangle\}$, $q_V\equiv0$ and every ray is a product.
3. **Restore the hypotheses of the real-roof comparisons.** Line 237 compresses three different results of [rb-real]{.node}. Its Statement 1 tests witness extension at an **interior** real mean. On the rim the roofs agree automatically and a touching plane can fail to exist. Its Statement 2 tests equality at **every** real mean simultaneously. For $g=z^2(1-y^2)$ both roofs are zero at the centre, but the equal mixture of the reflected pair at $x=0,z=1/2$ costs $1/16$, below the real roof $z^2=1/4$. Its Statement 3 assumes a **reflection-invariant quadratic**. Without this assumption $g=2yz$ has real cost identically zero and complex roof $-1$ at the centre, attained at the opposite unit vectors with $y=-z$. Both diagonal blocks $Q$ and $d$ in the quoted formula vanish. Restore the qualifications. Alternatively, for general quadratics replace $d$ in the comparison by the smallest eigenvalue of the full quadratic matrix and subtract that from the smallest planar eigenvalue, by [rb-beyond]{.node}, Statement 1.
4. **The numerical search gives upper bounds on minimum Schmidt weights.** Line 247 reports positive lower bounds and absence of product rays on the sampled larger supports. Taking the smallest evaluated value over a grid and a local search bounds the true minimum from above. Calling the figures floating point does not reverse this inequality. Report the smallest *observed* weights and that the search found no product ray, or supply independent exclusion and lower-bound arguments. For instance, three independent quadratic minors span the three monomials $s^2,st,t^2$, which rules out a common projective root for a given exact plane. The proof of the $1/4$ bound for the explicit $2\times3$ example already works.

## Minor issues and nits

- Statement 1's five-point upper bound follows from the cited result. The same accepted node, [rf-duality]{.node}, Statement 5(b,c), gives the sharp answer of **four** for the roof. For a concrete sharp example assign each sphere point the squared distance to its nearest tetrahedron vertex. A zero-cost law at the centre must use the four vertices, each with weight $1/4$. Five remains a valid general bound in the convex hull of the graph.
- Line 205 omits the factor $1/2$ in each of the three minors of the *displayed normalised* matrix. The common zeros and the Schmidt eigenvalues given there are correct.
- Line 156 needs the hypothesis that the filter is injective on $V$ for $KV$ to be a plane. Invertible local filters suffice, as in [qb-symmetry]{.node}, Statement 6. Projection onto $|0\rangle$ on the first qubit collapses the canonical support to one ray when successful. An invertible filter can also preserve its original plane. In the closing paragraph, both the restricted physical cost and the product points can depend on the embedding, as line 156 already explains.
- At line 235, uniqueness on the rim holds in both the circle and sphere problems. Only the availability of off-circle preparations for a mixed real mean is a change.

## The two standards

**Elementary.** The sphere, support, restriction and product test are introduced in matrix terms. The continuous measurement in Statement 2 needs the event-versus-density distinction in major issue 1. A face here is a set of states that a positive-weight decomposition of one of its members cannot leave. The zero-outside-mass argument in Statement 3 already explains that name.

**From the Book.** Keep the single identity $\mathbb E\|(I-UU^\dagger)\psi\|^2=0$ at the centre of the proof. Positivity forces the support, the isometry preserves every preparation and its cost, and changing the basis rotates all Bloch coordinates together. For products the single determinant versus several simultaneous minors explains exactly where the extra case arises.

## Checked

- I checked all four statements against the dictionary. Statement 1 follows from the Pauli square and the zero variance of a pure mean. Statement 2 follows from the Bell contraction with the transpose above. For Statement 3 the argument gives both directions for arbitrary measures, including optimal ones, and the coordinate change is $W^\dagger(\cdot)W$. For Statement 4 the determinant test, separable convex hulls and the $2\times3$ Schmidt spectrum check out with the qualifications above. The circle results use [rb-setup]{.node}, Statements 1–2, and [rb-real]{.node}, Statements 1–3. The real two-qubit example also agrees with [qb-formation]{.node}, “On the circle”.
- I read Halvorson, Theorem 1, Eq. (6) (measurement on events), Nielsen, Theorem 2, Eq. (2.2) (finite ensembles), Wootters 2018, Eqs. (7)–(10) (rays and weights), and Osborne, proof of Theorem 1 following Eq. (18) (the Bloch sphere of a rank-two support and its centre of mass), in the local copies. The attribution to these sources and to [fd-ensembles]{.node} is appropriate. The node claims the presentation and bookkeeping.
- I reran the author’s `runs/qubit/qb-setup/check.py` with `bin/light -- .venv/bin/python -B`, redirecting only its final JSON write to `scratch/review-qb-setup/author-check.json`. All fields except the checkout commit matched the supplied run exactly. At seed 50921 the spectrum error was $4.44\times10^{-16}$, steering error $2.00\times10^{-15}$, support residual $1.59\times10^{-15}$ and coordinate-change error $1.44\times10^{-15}$. The explicit $2\times3$ search found $0.2499999999999999$. The smallest sampled larger-support values were $0.0186966285$ and $0.0471404464$.
- Independent command from the repo root: `bin/light -- .venv/bin/python -B scratch/review-qb-setup/independent.py`. Seed 12641, 120 complex seven-outcome measurements and six-dimensional embeddings. Direct Born-rule contraction, isometric transport of a nonlinear cost, the spectrum and coordinate rotations agreed within $2.1\times10^{-15}$. A finite linear programme recovered the tetrahedron weights. Exact symbolic minors distinguished the two-, one-, all- and no-product examples. The script also checks the $y$-measurement and the two real-roof counterexamples. It imports no project code.

## Round 2

Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5), 2026-12-22. Final round.  
Verdict: ACCEPT (five minors; the replacement texts below need no further review)

I opened round 1 and the response together with the node, so this is not a blind review. The derivations below are my own. I did not use `scratch/review-qb-setup-r2/`.

### Blockers

None.

### Major issues

None. Statements 1–4 are true as stated and their proofs suffice.

### Minor issues, with replacement text

1. **A local unitary is not the only filter whose push is a rotation** ("What carries over", the sentence "A local unitary is the case in which the push is a rotation."). Read as a characterisation it is false. $\operatorname{diag}(2,1)\otimes\operatorname{diag}(\tfrac12,1)$ is not unitary, and it fixes $|00\rangle$ and $|11\rangle$, so its push on the sphere of span$\{|00\rangle,|11\rangle\}$ is the identity. Replace the sentence by: "For a local unitary the push is a rotation. Other filters can act as a rotation too: $\operatorname{diag}(2,1)\otimes\operatorname{diag}(\tfrac12,1)$ is the identity on span$\{|00\rangle,|11\rangle\}$."
2. **"some line under the circle cost"** ("On the circle", first bullet). The object in [rb-real]{.node}, Statement 1, is an affine function $L(u)=a+\operatorname{Re}(\bar bu)$ of two coordinates, a plane over the disc and not a line. Replace "exactly when some line under the circle cost that touches the real roof at $m$ extends to a plane under the cost on the whole sphere, possibly tilted in $n_y$" by "exactly when some affine function of $(z,x)$ that is below the cost on the circle and equals the real roof at $m$ stays below the cost on the whole sphere after a multiple of $n_y$ is added to it". In the last sentence of the bullet replace "such a plane" by "such a function".
3. **Statement 4(b) covers pure states, its proof cites a rank-two statement.** In step $\langle1\rangle3$ replace "so its rays lie in $V$ by Statement 3(b)" by "so its rays lie in $V$ ([rf-duality]{.node}, Statement 1(b), at any rank)".
4. **Halvorson has the measures, not the roof** ("Prior work"). The paragraph after his Eq. (2) considers all measures with barycentre $\rho$. The infimum over them is Shirokov's Eq. (10). Replace "A preparation as a probability measure on pure states with barycentre $\rho$, and the roof as the infimum over such measures, are in Halvorson (the paragraph after his Eq. (2)) and in Shirokov" by "Measures with barycentre $\rho$ in place of finite ensembles are in Halvorson (the paragraph after his Eq. (2)). The roof as the infimum over such measures on pure states is in Shirokov". The rest of the sentence stays.
5. **Osborne's paragraph** is the second after Eq. (18), "For the rank-2 density operator $\rho$, the state-space of the system …". Replace "the paragraph after Eq. (18)" by "the second paragraph after Eq. (18)".

### Round-1 findings

- **Major 1 (which effect is measured): resolved.** With $\Psi=\sum_a\sqrt{s_a}e_a\otimes e_a$ and $F$ on the partner, the first qubit is left in $\sqrt\rho\,F^{\mathsf T}\sqrt\rho$, transposed in the basis $e_a$. This is [fd-ensembles]{.node}, Statement 1, with $F=M^{\mathsf T}$. $P_{+y}$ on the partner of the Bell pair leaves $P_{-y}$. The phase $e^{-i\varphi}$ of the latitude example is right. Label identification, the a.s. condition for rays as labels, and rank one for the density only are all stated.
- **Major 2 (products on a two-qubit plane): resolved.** One binary quadratic, so one, two or all; the empty case is given only for the larger system. Multiplicity is claimed only for $q_V\not\equiv0$.
- **Major 3 (real against complex roofs): resolved.** The three bullets match [rb-real]{.node}, Statements 1, 2 and 3, by number and by hypothesis (interior mean; all real means at once with $n_y\to-n_y$ symmetry; symmetric quadratic). The general quadratic formula follows from [rb-beyond]{.node}, Statement 1, and [rb-real]{.node}, Statement 3, since the real roof sees only $y=0$. Only the wording in minor 2 is left.
- **Major 4 (search gives upper bounds): resolved.** The text says upper bounds. The added exclusion test is sound: a common zero $(s,t)$ of all minors would put $(s^2,st,t^2)\ne0$ in the kernel of the coefficient matrix, so three independent rows exclude it.
- **Minors: all applied.** Four points suffice by [rf-duality]{.node}, Statement 5(b), and the tetrahedron price needs all four.

### The two standards

**Elementary.** Nothing is used undefined. **From the Book.** Statement 3(b) is the node, and one identity proves it. I would not change the statements.

### Checked

- Every step of Statements 1–4 by hand, against [fd-ensembles]{.node}, Statement 1, and [rf-duality]{.node}, Statements 1 and 5. In 3(c), $P(O_W\mathbf n)=W^\dagger P(\mathbf n)W$ gives both formulas with the direction stated.
- Independent script, no project imports: `nice -n 10 bin/light -- .venv/bin/python -B scratch/review-qb-r2/setup_check.py` (seed 4242). 200 random five-outcome measurements on the partner: event identity, rank, total and inverse formula to $3.1\times10^{-15}$. Rotation in 3(c) to $1.9\times10^{-15}$ on 100 unitaries. Exact symbolic minors of the four examples and of the real plane of "On the circle". On 300 random two-qubit planes the roots of $q_V$ are products and $c=|q_V|$, to $4.4\times10^{-16}$. Linear programmes for $z^2(1-y^2)$ give $0,0$ at the centre and $0.2500016$ against $0.0625$ at $(0,1/2)$. The general quadratic saving holds on 12 random cases to $1.8\times10^{-3}$, the size of the grid error. The filter of minor 1 has logical matrix $I$.
- The author's `check.py`, rerun with only its output path changed, reproduces `runs/qubit/qb-setup/check.json` in every field except the commit. The numbers quoted in the node match the file (among them $2.0\times10^{-15}$, $1.6\times10^{-15}$, $0.105$, $0.229$, $3.8\times10^{-15}$, $0.0187$, $0.0471$).
- Read locally: Shirokov, Eq. (10); Bohnet-Waldraff et al., Eqs. (7)–(8); Osborne, proof of Theorem 1; Halvorson around Eq. (2). Not read by me: Nielsen (quant-ph/9909020), Theorem 2, whose folder is missing from this checkout, and Wootters 2018 beyond locating Eqs. (7)–(10). Round 1 records both as read.
