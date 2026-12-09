VERDICT: FIX NEEDED

# Review of rb-schur — round 1
Reviewer: Muse (muse-wonder-full-1.0), different provider from the author (Astra)

No numbered statement is false. Statements 1, 2 (bijection part), 3 (Poisson and harmonic parts)
and 4 are proved on the page, and every number in `runs/rebit/rb-schur/` that I recomputed is
right. One major issue remains, and it is about the elementary standard, not about truth.
Under the round-1 rule a major issue means FIX NEEDED.

## Blockers

None.

## Major issues

1. **Statement 3, proof step ⟨1⟩2 (`#p3-s2`): Brownian motion and the stopping theorem are used
   with no definition, no named hypothesis and no citation.** The step needs all of these:
   continuous paths, independent increments with a fixed positive chance of length over two in
   unit time, rotational symmetry so that every positive power of an increment has mean zero,
   the bounded-time stopping theorem for "this martingale" (the word *martingale* is never
   defined), bounded convergence, and density of the trigonometric polynomials in the
   continuous circle functions. None of this is defined on the spot, and the front matter
   lists no probability input, unlike the Simon input that Statement 2 declares. This breaks
   the elementary and self-contained standard (`CLAUDE.md`, "The two standards"), and rule 5
   (every assumption a named hypothesis). The mathematics is correct — I checked the exit
   moments against the Poisson density by quadrature — so the fix is presentational: either
   add a named input hypothesis that lists exactly the Brownian properties used, with a local
   probability source read and cited, or restate Statement 3 as the self-contained part
   (centre choice, Poisson density, harmonic cost, which steps ⟨1⟩1 and ⟨1⟩3 do prove) and
   move the Brownian exit identification to a remark marked as an input. The density of
   trigonometric polynomials in the same step should also be named or cited (Simon uses the
   same density just before his Theorem 2.3).

## Minor issues

2. **Statement 2: the homeomorphism is never taken up in the proof, and the node's topology is
   not identified with Simon's.** The statement gives the collapsed product of closed discs
   "its usual topology" and cites Simon "immediately after Theorem 2.3". What Simon actually
   has is the space $D^{\infty,c}$ of terminated sequences, defined just *before* Theorem 2.3
   with the topology of componentwise convergence, and the sentence after the theorem that
   the bijection is a homeomorphism for the vague topology. The claim is true and the source
   supports it, but the proof steps and the Q.E.D. step address only the bijection. Fix: add
   one proof step that identifies the collapsed product with Simon's $D^{\infty,c}$, says
   "usual topology" means componentwise convergence, and cites that definition plus the
   sentence after Theorem 2.3; add both to the `depends:` line.

3. **Statement 4, Q.E.D. step: an optimality claim appears only inside the proof, with the
   wrong statement number for half of it.** "If one supporting plane below the cost touches
   at $w_1,w_2,w_3$, their barycentric law is optimal throughout $T$ by [rb-toeplitz],
   Statement 3. If these are all its contacts, the law is the unique optimum there." No cost
   or optimality is in Statement 4 itself. Optimality does follow from the dual of
   [rb-toeplitz] Statement 3, but uniqueness (an optimal law must sit on the contacts) is
   [rb-toeplitz] Statement 4, and it is given no justification here. The claim is true. Fix:
   move it to a remark after Statement 4, cite Statement 3 for optimality and Statement 4
   for uniqueness, or delete it.

4. **Statement 3, steps ⟨1⟩1 and ⟨1⟩3: two small unproved inputs.** Step ⟨1⟩3 ends "The
   maximum principle gives uniqueness", but no maximum principle is stated, proved or cited,
   and the statement's definite article ("*the* function … with boundary values $f$ and zero
   Laplacian") rests on it. Step ⟨1⟩1 reads the parameters off the monic polynomial
   $w^{n-1}(w-m)$ through Statement 2, which needs $\mathbb T_{n-1}\succ0$ for the Poisson
   moments; that follows from the density being positive everywhere, but the line is missing.
   Fix: cite or prove the maximum principle for this case (or drop uniqueness, which the
   cost formula does not need), and add the positivity line.

5. **The name "Schur parameters" collides with Simon's own $\gamma$, and the dictionary
   proposal does not warn about it.** Simon's Schur parameters in his §3 satisfy
   $\gamma_n^{\text{Simon}}=\alpha_n$ (his Theorem 3.1) for *his* moments
   $\int e^{-in\theta}\,d\mu$. The house $\gamma_n$ therefore equals
   $\overline{\gamma_{n-1}^{\text{Simon}}}$, not $\gamma_{n-1}^{\text{Simon}}$. The ingredients
   are all in proof step ⟨1⟩2 of Statement 2, and the proposed dictionary entry
   $\gamma_n=\overline{\alpha_{n-1}}$ is correct, but a reader who opens Simon's §3 will meet
   the same letter with the conjugate value. The same translation is glossed over in "Which
   coordinates to optimise", where Simon's (2.17) and (3.7) are said to give the moment
   formulas "directly" — they do, after conjugating by $\alpha_{n-1}=\bar\gamma_n$. Fix: add
   the one warning sentence to the dictionary proposal and the translation phrase in that
   section.

6. **Checks section, last paragraph: untracked scratch scripts are cited as evidence.** "The
   independent Schur calculations in `scratch/ideas-neon/…` were also rerun. They agree …"
   Scratch is untracked, so a reader of the repository cannot rerun them; I confirmed the
   files exist today but did not rely on them. The tracked checker already covers these
   claims. Fix: delete the sentence, or mark it as a private cross-check with no evidential
   role.

## Nits

- Statement 2, proof step ⟨1⟩1: the ordering of the coefficient column $h$ in
  $h_0+a^*h+c_n=0$, $ah_0+Ah+b=0$ is not stated (it must be $(h_1,\dots,h_{n-1})^T$), and the
  step never says "let $\mu$ be a given measure" before projecting in $L^2(\mu)$.
- Statement 2, proof step ⟨1⟩2: Simon's (2.18), $\alpha_n=-\overline{\Phi_{n+1}(0)}$, is the
  one-line cite for the sign and conjugation; the node derives it from (2.15) and (2.17)
  instead. Either is fine, but (2.18) is already in the node's reference list.
- Statement 4: "the average of its doubled direction" — for the pairs with $w=v$ the
  direction is undefined; they carry weight zero, as the proof notes. Say so in the
  statement.
- Statement 3: "the function on the disc with boundary values $f$" — the series defines
  $u_f$ on the open disc, with limit $f(w_0)$ at rim points, as step ⟨1⟩3 proves. Say that.
- Checks table: it prints 7 of the 25 comparison groups in `checks.json`. The rim-eigenvalue
  and determinant-ratio groups, which the text mentions, have no row. Add them, or say the
  table is a selection.
- Statement 1, proof step ⟨1⟩2: adjoining the right endpoint gives literally the same
  matrix $\mathbb T_{n-1}$ (entries $c_{l-j}$ for $1\le j,l\le n$), not only "an identical
  matrix up to ordering". The stronger phrase is shorter.

## Checked (what I verified and how)

I read the node against `dictionary.tex` §"The rebit", [rb-toeplitz] Statements 2, 3 and 4 in
full, `explore/rebit/rebit.md` §4, and the local Simon copy at (2.8), (2.10), (2.12), (2.15),
(2.17), (2.18)–(2.20), Theorem 2.1, the $D^{\infty,c}$ definition and injectivity argument
before Theorem 2.3, Theorem 2.3 and the homeomorphism sentence after it, Theorem 3.1, and
(3.7) and (3.12). The citations match by number, except as noted in findings 2, 3 and 5. The
convention $\gamma_n=\overline{\alpha_{n-1}}$ is right: Simon's (2.17) at $z=0$ gives
$\bar\alpha_{n-1}=-\Phi_n(0)=\gamma_n$, his (2.8) moment is the conjugate of the house moment,
and his (3.13) $\alpha_0=c_1^{\text{Simon}}=\bar m$ matches $\Phi_1(w)=w-m$. The seed's
Proposition C centre $b^*A^{-1}a$ is indeed false and the node's correction is right: at
$m=(1+i)/2$ the seed gives $\bar m^2=-i/2$, the node gives $m^2=+i/2$, and the direct
$2\times2$ determinant $\det\mathbb T_2=(1-|m|^2)^2-|c_2-m^2|^2$ confirms the node.

My own code is `scratch/rb-schur-review/attack.py` (no imports from `src/`; run with
`bin/light -- .venv/bin/python -I scratch/rb-schur-review/attack.py`; seed 20261209). It
builds Gram matrices by explicit loops and attacks each statement by a route the author's
checker does not use:

- the disc of Statement 1 is the exact positivity boundary: along random rays from the
  printed centre, bisection on the smallest eigenvalue of $\mathbb T_n$ finds the boundary
  at the printed radius $R_n$ (25 atomic prefixes, degrees 2–7; largest error
  $5.4\times10^{-15}$), so centre and radius are confirmed together, not through the Schur
  complement formula;
- from 30 random atomic laws (1–7 atoms), $\gamma_n=-\Phi_n(0)$ with $\Phi_n$ from a weighted
  QR on the atoms, Simon's $\alpha_{n-1}=\bar\gamma_n$, the last parameter
  $(-1)^{n-1}\prod w_j$, and $\alpha_0=\bar m$ (largest errors $1.2\times10^{-10}$);
- backwards: 25 random parameter lists ending on the rim (1–6 entries) built into moments by
  the disc recursion and independently by Simon's recursion (2.17) in $\alpha=\bar\gamma$
  agree to $7.3\times10^{-15}$; the roots of the final $\Phi_n$ lie on the circle, the
  solved weights are positive and give back every moment and the mean $\gamma_1$, and three
  further moments forced by the support polynomial match the recovered atoms — so every
  finite choice in the product of discs does give a law of the stated mean, with the stated
  atom count;
- long interior tails at depth 10, including $|\gamma_j|$ up to $0.999$, keep every Gram
  matrix positive definite (worst smallest eigenvalue $6.5\times10^{-7}$), the radius equals
  $\prod(1-|\gamma_j|^2)$ at each step, and carrying the same tail to a different mean $m$
  stays positive definite — the checkable finite content of "the same space over every mixed
  state" (the infinite tail itself is Simon's Theorem 2.3, as the node says);
- the Poisson density by 8192-point quadrature has moments $m^\ell$, zero tail parameters,
  and cost equal to the printed series at four means including $0.95e^{1.1i}$ (largest error
  $3.6\times10^{-15}$); a finite-difference Laplacian of $u_f$ is $2.2\times10^{-10}$ at
  step $10^{-3}$, and $|u_f(rw_0)-f(w_0)|$ decreases like $1-r$ along a radius;
- $\gamma_2$ equals the chord-direction average both for a smooth density on a 1024-point
  grid, by the literal double sum, and as $d^2$ for 20 random two-point chords (largest
  error $8.5\times10^{-16}$);
- for 30 random triangles the forward map, the reciprocal-weight inverse, $\gamma_3=w_1w_2w_3$,
  the collapse of each open edge to the opposite dual vertex, and congruence of the two
  triangles all hold (largest error $1.0\times10^{-8}$, from skinny triangles); at a vertex,
  two interior paths with weight ratios $1{:}4$ and $4{:}1$ at distance $10^{-8}$ give
  $\gamma_2$ values on the opposite dual side differing by $0.976$, which confirms the
  node's correction that no bijection of the closed triangles exists;
- every centre, radius, moment, parameter and stopping flag in
  `runs/rebit/rb-schur/nested-discs.json` recomputed from the file's own locations and
  weights — for the two Poisson mixtures by angular quadrature of the mixed density itself,
  not by the moment shortcut $\sum p_i a_i^\ell$ — agrees to $3.8\times10^{-15}$; the
  terminal parameter of "Four pure states" has modulus 1, and no earlier one does;
- at $m=0$, $s_3=0$ and $c_3=(1-|\gamma_2|^2)\gamma_3$ exactly, and with $\gamma_3=1$ the
  average of $\cos3\theta$ at $\gamma_2=\pm0.6$ is $0.64$ against $1$ at the midpoint, the
  printed failure of affinity.

I reran the author's checker,
`bin/light -- .venv/bin/python -I test/rebit/rb-schur/check_rb_schur.py`: PASS, 25 groups.
It rewrote the two `runs/` files with only the `git_head` metadata field changed
(`752d947` to the current head); every number was byte-identical, and I restored both files
with `git show HEAD:<path> > <path>`. Every row of the node's checks table (trials and
largest errors, and the tolerance $2.00\times10^{-10}$) matches `checks.json`. The checker
itself is honest: its forward construction, direct atom integration and least-squares
projection are three separate routes, and it refuses malformed, indefinite and terminated
prefixes, as the node claims.

What checks cannot reach: the existence of a law for an infinite interior tail, and the
homeomorphism. Both are Simon inputs (Theorem 2.3 and the text around it), read locally and
correctly reported, subject to finding 2. The finite half of Statement 2 is proved on the
page from Statement 1 and [rb-toeplitz] Statements 2 and 4, and my root-and-weight recovery
above confirms it independently.

## Is this the natural form?

Largely yes, and it is the memorable form. One disc per moment, the radius
$\prod(1-|\gamma_j|^2)$ as the freedom that remains, the rim as "the preparation is already
determined", and $\gamma_2$ as an average of doubled chord directions: each of these is a
picture a reader keeps. The dual-triangle statement, with its honest boundary behaviour, is
the right correction of the seed's candidate, and printing the seed's centre error with the
explicit counterexample $m=(1+i)/2$ is exactly right.

Three changes would make it more memorable still, none of them required for correctness.
First, display $\gamma_n=-\Phi_n(0)$ in Statement 2 itself, not only in its proof: it is the
one identity that ties the disc picture to Simon, and it makes the convention
$\alpha_{n-1}=\bar\gamma_n$ a one-line consequence instead of a derivation. Second, the
opening chord picture motivates only the rim of the second disc; one sentence there could
promise the chord-average formula of Statement 4, which is the form of $\gamma_2$ a reader
will actually remember. Third, Statement 2 could say in one clause which half is proved here
and which half is Simon's — finite tails from Statement 1 and [rb-toeplitz], infinite tails
and the topology from Theorem 2.3 — since the node is otherwise careful about that line. The
closing "Is this the natural form?" remark is the thinnest part of the node: it does not say
why the house takes $\gamma_n$ conjugated against Simon's $\alpha_{n-1}$ (because the house
moment is $\int e^{+i\ell\theta}$, so that $\gamma_1=m$ itself, not $\bar m$), which is the
one convention choice a future reader will wonder about.
