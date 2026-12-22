# Prior work for seven draft nodes of wave 7

Reader: Claude Opus 5.6, 2026-12-22. Not reviewed. Scope: only what the nodes themselves say was not read or not
searched. Flags: **[read]** the statement was read in the full text now under `refs/` (statements, not proofs, unless
said); **[abstract]** only the publisher's abstract page was read; **[second-hand]** known through another paper;
**[reader]** my own comparison, a short check that nobody has reviewed. "Not found" means not found in about 20
standard web searches and the reference lists of the papers read. The citation index of Semantic Scholar refused
requests (rate limit), so forward citations are essentially unchecked.

| Question | Answer | Node text to change |
|---|---|---|
| 1. mean entropy given the type | not found; its case `N=0` and the method at `N=0` are in print | `bo-sectors`, yes |
| 2. selection under a fixed mean | selection rule not found; the constant `τ` under a mean constraint is in print for martingale transport; Hwang not obtained | `qb-cooling`, yes |
| 3. Sedykh; Rhie | Sedykh's full texts not obtained, abstracts very close to half of Statement 7; Rhie confirmed, and the node's example is Rhie's | `qb-hull`, yes, two places |
| 4. `k` bosons, one-particle state kept exactly | not found | `fd-field`, `bo-lastparticle-sharp`, small additions |
| 5. pair operator; frequency | not found, one search each | `bo-twoqubit` none; `bo-omega`, one sentence |

## 1. `bo-sectors`, Statement 3

**Is the formula in arXiv:2512.22942? No [read: abstract, Sections I, II.A, start of III].** Chakraborty, Hackl and
Kieburg take a chain of `V` spins 1/2, draw a random state *inside* the subspace of total spin `J`, `J_z=0`, cut the
chain into two parts, and give the entropy up to constant order as `V→∞`. The fixed spin is that of the whole chain, and the
cut divides the spins. In the node the fixed type is that of Alice's halves of `N` copies of one pair state `P`, and the entropy is
that of `P`. The two agree in neither the ensemble nor the entropy.

**What it cites.**
- Bianchi and Donà, arXiv:1904.08370 **[read: main text formulas, Appendix A to (A20), Appendix B]**, and Bianchi, Donà and Kumar,
  arXiv:2405.00597, Eqs. (43)–(47), (98)–(100) **[read]**. A space `⊕_r H_r⊗K_r` of dimension `D` with `d_r=dim H_r`, `b_r=dim K_r`:
  the mean entropy of a random state is `Σ_r (d_r b_r/D) φ_r`, `φ_r=Ψ(D+1)−Ψ(b_r+1)−(d_r−1)/(2b_r)` for `d_r≤b_r`. This is
  Page's formula in each sector plus the entropy of the sector weights. It is a finite sum of harmonic numbers over
  sectors, and it looks like the node's formula, but it is a different quantity: the state is random in the whole sum, and nothing is
  conditioned on a type of many copies.
- Patil, Hackl, Fagan and Rigol, arXiv:2305.11211, Eq. (30) **[read]**: the same formula for total spin 0.

**A closer paper, not named by the node or its review.** G. von Gersdorff, *Revisiting the Page curve and its moments. A combinatorial
approach*, arXiv:2606.30941 (June 2026) **[read: Sections 1–3.1, 4]**. It computes `∫Tr(ρ_A^q)` for one random state by Schur–Weyl
duality.
- Eq. (19) at the identity permutation is a sum over types `μ` of `f_μ C_μ(n)C_μ(m)/H_μ`. Since
  `dim U_μ=C_μ/H_μ` and `f_μ=N!/H_μ`, each term is `N! dim U^A_μ dim U^B_μ`, and by Eq. (11) the total is `N! D_N`. So the
  ratio of a term to the total is the node's `Pr(λ)=d_λ/D_N` **[reader]**. The paper does not call it a probability.
- Eqs. (26)–(27) give the power moment as one finite sum, continued to real `q`; its derivative at `q=1` is Page's formula (Section 4).
  The node's `G(q)`, step ⟨1⟩3, at the empty type (`N=0`) is exactly this sum **[reader:** compared numerically with 30 digits for
  `2≤a≤5`, `a≤b≤a+3` and three real `q`; 48 cases, no mismatch; the script was not kept**]**.
- There is no moment or entropy conditioned on a type.

**Meaning for the node.** Statement 3, and its two-qubit case, were not found. What is known is the case `N=0` and, there, the route
"power moment, then derivative at 1" (also Bianchi and Donà, Eqs. (A14)–(A20), with Laguerre polynomials). New as far as these
searches go: the condition on `λ`, and the reading of the weights `p_j` as the law of the next box.

**Replacement in `nodes/bo-sectors.tex`.** Replace "We did not find $\Pr(\lambda)=d_\lambda/D_N$ displayed in the sources read, but it is one line from them." by

```tex
We did not find $\Pr(\lambda)=d_\lambda/D_N$ stated as a probability in the sources read. It is the ratio of one term to the total in
von Gersdorff (arXiv:2606.30941), Eqs.~(11) and~(19) at the identity permutation.
```

Replace "Lahiry gives no formula for a given prior and type. We found none in a short search (two queries), which does not show that it is new." by

```tex
There the sum $G(q)$ of step $\langle1\rangle3$ is von Gersdorff's Eq.~(27), which he also continues to real $q$ and
differentiates at $q=1$; Bianchi and Don\`a (arXiv:1904.08370), Eqs.~(A14)--(A20), do the same with Laguerre polynomials.
Lahiry gives no formula for a given prior and type. The mean entropies ``at fixed spin'' in the literature are a different quantity:
Bianchi, Don\`a and Kumar (arXiv:2405.00597), Eqs.~(43)--(47) and~(98)--(100), Patil et al.\ (arXiv:2305.11211), Eq.~(30), and
Chakraborty, Hackl and Kieburg (arXiv:2512.22942) draw a random state \emph{inside} a sector of a spin system and cut the system in two.
Here $P$ is random in $V$ and the type is measured on $N$ copies of it. We did not find \eqref{eq:bos-t}, or its two-qubit case, in
these papers or in three further searches, which does not show that it is new.
```

## 2. `qb-cooling`, Statements 3 and 4

**Hwang 1980: not obtained.** Project Euclid returned a robot check for both the article page's PDF and the older download link; I
did not try to get around it. His follow-up (Proc. AMS 82, 1981) also came back as a web page, not a paper. A second paper now describes
the 1980 result in the same way as De Bortoli and Desolneux do: Ievlev, arXiv:2608.02626, introduction **[read]**, says that Hwang "gives a
classical weak-convergence formulation of Laplace's method and identifies the limit under smooth compact minimizer-manifold
hypotheses". Hwang stays **[second-hand]**; no theorem number can be given.

**The nearest result under a constraint on the mean, not named by the node.** H. De March, *Entropic approximation for
multi-dimensional martingale optimal transport*, arXiv:1812.11104, Theorem 5.5, Corollary 5.6, Remark 5.13 **[read; not the proof]**. In martingale
transport the law of `Y` given `X=x` must have mean `x`. For each `x` this is the constraint of the node. As `ε→0` the laws given `x`
concentrate near finitely many points whose hull contains `x`. Under strong assumptions, among them second derivatives of the gap
bounded above and below up to slowly varying factors, and affinely independent contacts (hypotheses (iii), (iv)), the duality gap is `(d/2)ε+o(ε)`. De March says that the
regularity hypotheses "are impossible to check at the current state of the" art (Remark 5.7).
- It matches the term `τ` of Statement 4 in `∫f p_τ dν=R_f+τ+o(τ)`: half the dimension of the sphere, which is two **[reader]**.
- It has no selection. With affinely independent contacts the mean fixes the weights. The node's Statement 4 has content exactly when they
  are dependent.
- Eq. (5.7), called formal by its author, contains `ln(λ_0/λ_i)` and a ratio of determinants of second derivatives, the same ingredients as `H_A`.

Carlier, Malamut and Sylvestre, arXiv:2511.16211 **[read: Section 5]**, treat transport with general moment constraints: Proposition 5.1
(limits of minimisers are minimisers; no selection) and Proposition 5.3 (`0≤` error `≤Cε ln(1/ε)`; no sharp constant).

**Meaning for the node.** The limit law as the minimiser of `Σw_j log(w_j/A_j)` at a fixed mean, and the expansion
with the constant `H_A(w*)`, were not found in five searches (absence is weak evidence). The equipartition term under a mean constraint is not new in
kind. The rate `ατ log(1/τ)` with `α` set by the directions across the contact set is already credited correctly (Carlier–Pegon–Tamanini;
Nutz–Zhong).

**Replacement in `nodes/qb-cooling.md`, "Prior work".** Replace "We could not obtain the text and know it only through De Bortoli and Desolneux (arXiv:2110.12922), who say" by

```
We could not obtain the text (two attempts at the publisher's site). We know it through Ievlev (arXiv:2608.02626), introduction, and through De Bortoli and Desolneux (arXiv:2110.12922), who say
```

Insert after the paragraph "*Small-temperature limits of entropic optimal transport.*":

```
*A fixed mean in transport.* In martingale transport the law of the second variable given the first, $x$, must have mean $x$, which is our constraint for each $x$. De March (arXiv:1812.11104), Theorem 5.5, shows under strong regularity assumptions, with the contacts affinely independent, that the duality gap at temperature $\varepsilon$ is $\frac d2\varepsilon+o(\varepsilon)$. This is the term $\tau$ in $\int f\,p_\tau d\nu$ of Statement 4, where $d=2$. There the mean fixes the weights, so nothing is selected. His Eq. (5.7), a formal estimate, has the logarithms of weights and determinants that make up $H_A$. Carlier, Malamut and Sylvestre (arXiv:2511.16211), Propositions 5.1 and 5.3, allow general moment constraints and prove that limits are minimisers and that the error is at most $C\varepsilon\log(1/\varepsilon)$, without a selection rule.
```

Replace "We have not found the selection rule for a fixed mean in print. The search was short, and we make no claim of priority." by

```
We have not found the selection rule for a fixed mean in print, in two short searches (the second on 2026-12-22, five queries). We make no claim of priority.
```

## 3. `qb-hull`

### Sedykh and Statement 7

**No full text.** Math-Net.Ru lists PDFs for the papers in Russian journals, but each of six requests (five papers) returned a web page. For the two
Moscow Mathematical Journal papers it links only an abstract. None of these is on the arXiv; the two Sedykh papers there (math/0208218, dg-ga/9611007) are about convex curves. No later survey with
the statement was found. What can be read are the abstracts on the journal's Math-Net pages **[abstract]**:

- **"On the topology of singularities of Maxwell sets", Mosc. Math. J. 3 (2003) 1097–1112.** This is the closest. Setting:
  a generic family of smooth functions and its *global minima*. "In particular, the Euler number of every odd-dimensional
  manifold of singularities of a given type is a linear combination of the Euler numbers of even-dimensional manifolds of singularities of
  higher codimensions." The coefficients are universal. As an application, "many-dimensional generalizations of the classical Bose formula".
- "A Complete System of Linear Relations…", Funct. Anal. Appl. 38 (2004) 298–301: the same for fronts, and "there are no other universal
  linear relations".

**The dictionary [reader].** The planes under `f` are the global minima of the family `n ↦ f(n)−b·n`, with `b` in three-dimensional space.
The planes of `𝒯` are those `b` with two or more minima or one degenerate minimum, that is, the Maxwell set with its closure. In the
generic case the strata are: two contacts (surfaces), three contacts and one degenerate contact (curves), four contacts, and one
degenerate plus one nondegenerate contact (points). The same list of contacts is in Bogaevsky, arXiv:math/0302173, Introduction **[read]**, for
compact hypersurfaces in four-dimensional space.

**Is Statement 7 a case?** In part, probably; this is not established.
- `a_3=a_1+2v_4` has Sedykh's form. If four curves of triangles end at each plane with four contacts, and one curve of triangles
  and one of `𝒯_1` end at each of the `w` planes with one degenerate and one other contact, then `2a_3=4v_4+w` and `2a_1=w`, which gives it. The
  local picture is the node's own unproved sketch after Statement 5. **[reader]**
- `χ(𝒯)=1` and `χ(𝒯_2)=1+2a_1+v_4` have a constant that comes from the ball and the sphere. Such a relation is not among
  universal linear relations between strata. It may be in the "generalizations of the Bose formula", whose text we do not have.
- The general form, `Σ(k−2)χ(𝒯_k)=0` for every cost under [H3] with finite contact sets, needs no genericity, and Sedykh's results as
  abstracted do.

**The circle.** Bose's formula (1932), for an oval with no four points on a circle: `s−t=2`, with `s` the number of circles of
curvature and `t` the number of circles touching at three points, all inside the oval; the same outside. Quoted in Akopyan, Glazyrin, Musin and Tarasov,
arXiv:0906.3823, Section 2 **[read]**; Bose himself **[second-hand]**. It has the form of the node's circle case `#𝒯_1=2+Σ(r_j−2)` with triangles only.

**Replacement in `nodes/qb-hull.md`, "Counting".** Replace the last two sentences ("Relations between the numbers of strata … known relations.") by

```
Statement 7 is close to work of Sedykh that we know only from abstracts. "On the topology of singularities of Maxwell sets", Mosc. Math. J. 3 (2003), 1097–1112, treats the global minima of a generic family of smooth functions, and the planes under $f$ are the global minima of the family $\mathbf n\mapsto f(\mathbf n)-\mathbf b\cdot\mathbf n$. The abstract says that the Euler number of each odd-dimensional set of singularities of a given type is a universal linear combination of those of the even-dimensional sets of higher codimension, and it announces generalisations to many dimensions of Bose's formula. The relation $a_3=a_1+2v_4$ has this form and is probably a case of it. We could not obtain the text, so we have not checked this, nor whether the generalised Bose formula contains $\chi(\mathcal T_2)=1+2a_1+v_4$. We claim neither as new. Bose's formula itself (1932, as quoted by Akopyan and others, arXiv:0906.3823, Section 2) says that the circles of curvature inside a generic oval outnumber the inscribed circles touching it three times by two. It has the form of the case of triangles on the circle. What Statement 7 adds to the abstracts is that @eq-hull-count needs no genericity.
```

In the next paragraph replace "We have not found Statements 5, 6(b) and 7 for roofs." by

```
We have not found Statements 5 and 6(b) for roofs, nor Statement 7 in the language of roofs.
```

### Rhie, arXiv:astro-ph/0305166 [read in full, 5 pages]

**Confirmed.** The conclusion: "we have shown via explicit constructions that the maximum number of images of the
n-point gravitational lens is no less than 5(n − 1)". For `n=2,3` the numbers 5 and 10 are quoted as known. For more masses Rhie puts a small mass at
the centre of `n≥3` equal masses on a circle and counts `5n` images for the `n+1` masses. The argument is a perturbation at lowest order, not a full proof
with error bounds. That `5n−5` is the maximum is only conjectured there; it is Theorem 1 of Khavinson and Neumann.

**The node's example is Rhie's [reader].** `H=0` in the paragraph on `5k−10` reads
`ζ̄=((1+ε)ζ^m−εA)/(ζ(ζ^m−A))`. With `ζ=√(1+ε) z` it is Rhie's lens, Eq. (9) with the source at the centre, for `m` masses on the circle,
`ε'=ε/(1+ε)` and `a^m=A(1+ε)^{−m/2}`. The node must say so. The node's count by changes of sign is its own.

**Replacement.** Replace "That B3 is attained for every $n>1$ is due to Rhie, as Khavinson and Neumann report (§6). We have not read Rhie's paper." by

```
That B3 is attained for every $n>1$ is due to Rhie, arXiv:astro-ph/0305166, and the example is Rhie's: after rescaling $\zeta$, $H=0$ is the lens equation (9) there, $m$ equal masses on a circle and a small one at the centre. Rhie counts the images to lowest order in the small mass; the count by changes of sign is ours.
```

## 4. `fd-field` and `bo-lastparticle-sharp`

**Not found:** a finite-`N` bound for the `k`-particle state of `N` bosons, by a mixture of condensates whose mean is exactly the one-particle state.

- Jeronimo, Wu and Xu, arXiv:2608.02590, Theorem 4.1 **[read]**: nothing about the mean. The proof bounds one test operator at a time and
  obtains the mixture by duality (Lemma 4.2), so it does not name a mixture, and its mean is not controlled. None of the titles in its reference
  list points to an exact mean.
- The only citing paper found: Zeiss and Berta, *The Power of PPT in Quantum de Finetti Theorems*, arXiv:2612.25029 **[read: statements]**. Best
  mixtures, mean not prescribed. Corollary 3: if the `n`-boson state has positive partial transpose across every cut, the two-particle state is within
  `Θ(n^{−4})` of a mixture for `d≥3`, and exactly a mixture for `d=2`. Theorem 4, for two parties
  and three or more particles kept, in dimensions where such entanglement exists: without that condition the order is `Θ(1/n)`. The proofs
  are in a longer paper that was not read.
- Navascués, Owari and Plenio, arXiv:0906.2731, Theorem 2, Eq. (7) **[read]**: from `N` bosonic copies of `B`,
  `(N ρ_AB+ρ_A⊗I)/(N+d)` is separable. This keeps the state of `A` exactly and changes that of `B`, so it is not a mixture of condensates
  with the prescribed mean. It is the nearest exact statement.
- Berta, Borderi, Fawzi and Scholz, arXiv:1810.12197, Theorem 2.3 **[read]**, and Zeiss and Berta, Section 5.5: linear constraints imposed on *every*
  member of the mixture. This is a different condition. With the one-particle state as the constraint, every member would have to be `ρ`.
- The classical finite theorem of Diaconis and Freedman (1980) was not read. From memory, unchecked: it draws from the empirical
  distribution, which keeps the mean exactly. If the nodes want a classical ancestor of the exact mean, this is the one to open.

**Replacement in `nodes/fd-field.tex`.** Replace "In partial searches the cited nodes did not find \eqref{eq:fdfield-gap}, at fixed density, for $k\ge3$." by

```tex
Navascu\'es, Owari and Plenio (arXiv:0906.2731), Theorem~2, keep the state of one of two parties exactly and change that of the other. In Berta,
Borderi, Fawzi and Scholz (arXiv:1810.12197), Theorem~2.3, a linear constraint holds for every member of the mixture, which is a different condition.
If the $N$-boson state also has positive partial transpose across every cut, Zeiss and Berta (arXiv:2612.25029), Corollary~3, state an error of order $N^{-4}$
for two particles, again with the mean not prescribed. In partial searches, by the cited nodes and again on 2026-12-22, we did not find
\eqref{eq:fdfield-gap}, at fixed density, for $k\ge3$.
```

**Replacement in `nodes/bo-lastparticle-sharp.tex`.** Replace "What is added here is the exact mean." by

```tex
What is added here is the exact mean, for which we found no earlier bound with $k\ge3$. The nearest is Navascu\'es, Owari and Plenio (arXiv:0906.2731),
Theorem~2, which keeps the state of one of two parties exactly and changes that of the other.
```

## 5. `bo-twoqubit` and `bo-omega`

One search each, as asked.

- **`bo-twoqubit`.** No source for the yield, or any entropy of `N` copies, as a function of `D†D`. The nearest hits write the
  state of a *pair* taken from a symmetric state through collective spin operators (search summaries only, not opened). The node already says
  "Two short web searches found no source"; "Three" is now right. No other change.
- **`bo-omega`.** Nothing on second derivatives of the entanglement of formation or on a frequency. Replace
  "No literature search was made for \eqref{eq:bom-roof}." by

```tex
One short web search found no source for \eqref{eq:bom-roof}; this is not a claim that none exists.
```

## Not done

- Hwang (1980), Sedykh (2003, 2004, 2011, 2012), Bose (1932) and Diaconis–Freedman (1980) were not read. A library copy of Sedykh 2003 would settle
  whether the generic half of Statement 7 is known.
- Of the new papers only the parts named above were read, and no proofs except Rhie's argument.
- Forward citations were not available from an index.

## Rows for `refs/README.md`

| Folder | Paper | Used by | What was read |
|---|---|---|---|
| `chakraborty-2025-entropy-nonabelian-sectors-2512.22942` | A. Chakraborty, L. Hackl, M. Kieburg, "Random matrix prediction of average entanglement entropy in non-Abelian symmetry sectors", arXiv:2512.22942 | `bo-sectors` | abstract, Sections I, II.A, start of III |
| `patil-2023-average-entropy-su2-2305.11211` | R. Patil, L. Hackl, G. R. Fagan, M. Rigol, "Average pure-state entanglement entropy in spin systems with SU(2) symmetry", arXiv:2305.11211 | `bo-sectors` | Eq. (30) and the text around it |
| `bianchi-2024-nonabelian-symmetry-resolved-2405.00597` | E. Bianchi, P. Donà, R. Kumar, "Non-abelian symmetry-resolved entanglement entropy", arXiv:2405.00597 | `bo-sectors` | Section 2.3, Eqs. (43)–(51), (98)–(100) |
| `bianchi-2019-page-curve-center-1904.08370` | E. Bianchi, P. Donà, "Typical entanglement entropy in the presence of a center: Page curve and its variance", arXiv:1904.08370 | `bo-sectors` | Eqs. (A14)–(A20), (B5)–(B13) |
| `vongersdorff-2026-page-curve-combinatorial-2606.30941` | G. von Gersdorff, "Revisiting the Page curve and its moments. A combinatorial approach", arXiv:2606.30941 | `bo-sectors` | Sections 1–3.1, 4 |
| `demarch-2018-entropic-martingale-ot-1812.11104` | H. De March, "Entropic approximation for multi-dimensional martingale optimal transport", arXiv:1812.11104 | `qb-cooling` | Theorem 5.5, Corollary 5.6, Remarks 5.7–5.13; not the proof |
| `carlier-2025-weak-ot-moment-constraints-2511.16211` | G. Carlier, H. Malamut, M. Sylvestre, "Weak optimal transport with moment constraints: constraint qualification, dual attainment and entropic regularization", arXiv:2511.16211 | `qb-cooling` | Section 5, Propositions 5.1–5.3 |
| `ievlev-2026-laplace-stratified-minima-2608.02626` | P. Ievlev, "Laplace asymptotics near stratified minimum sets", arXiv:2608.02626 | `qb-cooling` | the paragraph on Hwang in the introduction |
| `rhie-2003-lenses-5n-5-astro-ph-0305166` | S. H. Rhie, "n-point Gravitational Lenses with 5(n−1) Images", arXiv:astro-ph/0305166 | `qb-hull` | all |
| `bogaevsky-2003-convex-hulls-hypersurfaces-math-0302173` | I. A. Bogaevsky, "Singularities of convex hulls of smooth hypersurfaces", arXiv:math/0302173 | `qb-hull` | Introduction |
| `akopyan-2009-extremal-spheres-0906.3823` | A. Akopyan, A. Glazyrin, O. R. Musin, A. Tarasov, "The Extremal Spheres Theorem", arXiv:0906.3823 | `qb-hull` | Sections 1, 2, statement of Theorem 3.1 |
| `zeiss-2026-ppt-definetti-2612.25029` | J. A. Zeiss, M. Berta, "The Power of PPT in Quantum de Finetti Theorems", arXiv:2612.25029 | `fd-field` | Section 1 in part, Theorem 4, Corollary 3, Section 5.5; not the proofs |
