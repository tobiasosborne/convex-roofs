VERDICT: ACCEPT

# Review of rb-schur — round 2
Reviewer: Muse (muse-wonder-full-1.0), different provider from the author (Astra)

The major issue is resolved, and so is every minor issue and nit from round 1.
Statement 3 is now proved on the page from the Poisson kernel, with no Brownian
input in the proof. The Brownian picture survives only as a cited remark.
I found one new minor point, about a compressed step in the new topology
argument, and it does not block acceptance because Simon remains a declared
input for exactly that topology. Under the round-2 rule this is ACCEPT.

## Round-1 findings

1. **Major (Statement 3 used undefined Brownian motion and a stopping
   theorem) — resolved.** Statement 3 is retitled "Choosing every centre
   gives the Poisson measure" and no longer names an exit experiment.
   Step `#p3-s1` expands the kernel by the geometric series, integrates
   term by term for the moments $c_\ell=m^\ell$, and reads the zero tail
   off $\Phi_n(w)=w^{n-1}(w-m)$. Step `#p3-s2` integrates the same series
   against $f$ and differentiates term by term on smaller discs, with the
   bound $|\hat f_\ell|\le\max|f|$ printed, so the harmonic cost is
   elementary. Step `#p3-s3` proves the rim limit by the arc argument and
   uniqueness by the $h+\varepsilon|m|^2$ perturbation. The words
   Brownian, martingale and stopping no longer occur in any proof.
   The exit identification is a separate remark marked "(input)", citing
   Mörters and Peres, Theorem 3.44. I read that theorem in the local copy
   (see Checked): for $d=2$ it gives density
   $(1-|x|^2)/|x-y|^2$ against the uniform distribution on the unit
   circle, which is exactly the remark's claim. The density of the
   trigonometric polynomials, the other unnamed input in the old step,
   is no longer used anywhere, because the measure is now exhibited.

2. **Minor (Statement 2 homeomorphism not taken up; topology not
   identified with Simon's) — resolved.** The statement now says
   componentwise convergence in place of "usual topology", says in one
   clause which half is proved here and which half is Simon's, and the
   `depends:` line names the $D^{\infty,c}$ definition before Theorem 2.3
   and the homeomorphism after it. New step `#p2-s4` identifies the
   collapsed product with the slice $\alpha_0=\bar m$ of
   $D^{\infty,c}$, including convergence to a finite list, and the Q.E.D.
   step now cites it. I re-read Simon at that place: the definition, the
   compactness sentence and "it is a homeomorphism if
   $M_{+,1}(\partial\mathbb D)$ is given the vague topology" are as the
   node reports.

3. **Minor (optimality claim inside the proof of Statement 4, wrong
   statement number for uniqueness) — resolved.** The claim is now a
   remark, "When the triangle is optimal", after Statement 4. It cites
   [rb-toeplitz] Statement 3 for the dual bound that the barycentric law
   attains and Statement 4 for confining every optimum to the contacts.
   I re-read both: Statement 4 of [rb-toeplitz] says a feasible measure
   is optimal exactly when it gives the contacts total mass one, under
   its hypotheses, and the remark restricts to a trigonometric
   polynomial cost, so the hypotheses match. Uniqueness of the
   barycentric weights, including zero weights on the boundary, then
   follows as stated.

4. **Minor (maximum principle unnamed; $\mathbb T_{n-1}\succ0$ line
   missing in old steps) — resolved.** Step `#p3-s1` now derives
   positive definiteness from the kernel being strictly positive
   everywhere, so $\int|q|^2\,d\mu_m>0$ for every nonzero polynomial.
   Step `#p3-s3` proves the needed disc maximum principle on the page
   and only then names it, citing Mörters and Peres, Theorem 3.5(ii) and
   Remark 3.6. I read both in the local copy: 3.5(ii) puts the maximum
   of a subharmonic function continuous on the closure on the boundary,
   and Remark 3.6 is the two-sided harmonic form, so the naming cite is
   right and is not load-bearing.

5. **Minor (house $\gamma$ collides with Simon's $\gamma$, no warning)
   — resolved.** The dictionary proposal now warns in bold that our
   $\gamma_n$ is the complex conjugate of Simon's
   $\gamma_{n-1}^{\mathrm{Simon}}$, via his Theorem 3.1. "Which
   coordinates to optimise" now translates (2.17) and (3.7) instead of
   saying "directly": substitute
   $\alpha_{n-1}=\overline{\gamma_n}$, and conjugate (3.7) using
   $c_n^{\mathrm{Simon}}=\bar c_n$ and
   $\gamma_{n-1}^{\mathrm{Simon}}=\overline{\gamma_n}$. I checked (3.7)
   and (3.13) in the local Simon text; the index shift and conjugation
   are as printed. The closing section also now says why the house
   conjugation is taken ($\gamma_1=m$ itself), which was a round-1
   suggestion.

6. **Minor (untracked scratch scripts cited as evidence) — resolved.**
   The sentence is gone. The only remaining uses of the word "scratch"
   in the node are in the response list recording the removal. The
   numerical evidence now rests only on the tracked checker and the two
   data files.

Nits, in round-1 order — all resolved:

- the measure $\mu$ is fixed before the projection in step `#p2-s1`,
  and $h=(h_1,\ldots,h_{n-1})^T$ is given in that order;
- Simon's (2.18) is now cited directly in step `#p2-s2`, and
  $\gamma_n=-\Phi_n(0)=\overline{\alpha_{n-1}}$ is displayed in
  Statement 2 itself;
- Statement 4 now says coincident draws have zero weight and need no
  direction;
- Statement 3 now puts $u_f$ on the open disc, with the limit
  $f(w_0)$ at every rim point as a separate clause;
- the checks table is labelled a selection, and the determinant-ratio
  and rim-eigenvalue rows are added (420 trials,
  $8.51\times10^{-16}$ and $8.74\times10^{-16}$, both matching
  `checks.json`);
- step `#s2` of Proof 1 now says adjoining either endpoint gives
  $\mathbb T_{n-1}$ in increasing index order, which is the stronger
  true form.

The three round-1 suggestions under "Is this the natural form?" were
also taken: the identity is displayed in Statement 2, the opening now
promises the chord-average meaning of an interior point, and Statement 2
says which half is Simon's. None of these was required.

## New findings

1. **Minor — step `#p2-s4` compresses two standard facts into single
   clauses.** The step passes from a continuous map on the product,
   constant on the collapsed fibres, to a continuous bijection from the
   quotient, and from "disjoint neighbourhoods of the first differing
   entry" to the compact-to-Hausdorff conclusion, without naming the
   quotient topology or saying why a coordinate neighbourhood is open
   at a list whose earlier entries are interior. An expert reader
   fills both lines, and Statement 2 declares Simon's Theorem 2.3 with
   its surrounding text as the input for the topology, where Simon
   asserts compactness of $D^{\infty,c}$ and calls the homeomorphism
   easy. So the claim is correctly sourced and this is presentational
   only. One clause naming the quotient topology would close it, but it
   is not required for acceptance.

No other new issue. In particular the new proofs introduce no new
undefined notion: the Laplacian is written in coordinates before use,
term-by-term differentiation is justified by a printed summable bound,
and the maximum argument uses only attainment on a closed disc and the
sign of second derivatives at an interior maximum.

## Checked (what I verified and how)

Citations read in the local sources: Mörters and Peres, Theorem 3.5,
Remark 3.6, Corollary 3.7, the harmonic-measure set-up of §3.4,
Definition 3.43, Theorem 3.44 and Remark 3.45 (text extracted from the
untrusted file `scratch/rb-schur/moerters-peres-brownian-motion.pdf`
with `bin/light -- pdftotext -layout` into
`scratch/rb-schur-review/moerters-peres.txt`; no Python read the PDF).
Theorem 3.44 there reads
$\mu_{\partial B(0,1)}(x,B)=\int_B (1-|x|^2)|x-y|^{-d}\,d\sigma(y)$
for $d\ge2$ and $x\notin\partial B(0,1)$, with $\sigma$ the uniform
distribution, so at $d=2$ the node's remark is verbatim. Simon was
re-read at the $D^{\infty,c}$ definition, Theorem 2.3 and the sentence
after it, and at (3.7), (3.12), (3.13) and Theorem 3.1.
[rb-toeplitz] Statements 3 and 4 were re-read for finding 3.

Code rerun against the revised node, all under `bin/light` with
`.venv/bin/python -I`:

- my round-1 attack, unmodified
  (`scratch/rb-schur-review/attack.py`, seed 20261209): ALL ATTACK
  SECTIONS PASSED, with the same errors as round 1 (disc boundary by
  brute-force positivity rays $5.4\times10^{-15}$;
  $\gamma_n=-\Phi_n(0)$ by weighted QR $1.2\times10^{-10}$; reverse
  root-and-weight recovery $7.3\times10^{-15}$; depth-10 tails with
  $|\gamma_j|\le0.999$ positive definite, worst eigenvalue
  $6.5\times10^{-7}$; Poisson moments, zero tail and cost series
  $3.6\times10^{-15}$; chord average $8.5\times10^{-16}$; triangle
  bijection, edge collapse and vertex limits $1.0\times10^{-8}$, with
  the two vertex limits differing by $0.976$; every entry of
  `nested-discs.json` recomputed to $3.8\times10^{-15}$);
- new round-2 checks (`scratch/rb-schur-review/attack_r2.py`, seed
  20261210), aimed at the rewritten material: the kernel partial sums
  of step `#p3-s1` against the closed form
  $(1-|m|^2)|w-m|^{-2}$, uniform in $\theta$ at four means including
  $0.97e^{-0.4i}$, within the geometric tail bound (largest
  $3.3\times10^{-4}$ at 400 terms for the near-rim mean, against a
  bound of $3.3\times10^{-4}$); the cost of the non-polynomial
  $f(\theta)=e^{0.7\cos(\theta-0.3)}+0.2\cos\theta$ by kernel
  quadrature against its Fourier series, agreeing to
  $3.3\times10^{-16}$ at three means; the rim limit of that $u_f$
  along the tangential path $(1-\delta)w_0e^{i\sqrt\delta}$
  (not only radial, as in round 1), decreasing from $0.210$ at
  $\delta=0.04$ to $8.7\times10^{-3}$ at $\delta=10^{-4}$, which is
  the "from every direction" content of step `#p3-s3`; the constant
  in the uniqueness perturbation, discrete Laplacian of $|m|^2$
  equal to $4$; and the finite shadow of step `#p2-s4`, where
  $\gamma_2$ tends to a rim point while the tail
  $\gamma_3,\ldots,\gamma_6$ is redrawn at random each time: the
  moments through $c_6$ approach those of the limiting two-atom law
  ($1.6\times10^{-4}$ at $|\gamma_2|=0.9999$), and two opposite wild
  tails at the same $|\gamma_2|=0.9999$ give moments differing by
  $4.8\times10^{-4}$, so the collapsed tail indeed carries vanishing
  weight near a terminating point;
- the author's checker,
  `bin/light -- .venv/bin/python -I test/rebit/rb-schur/check_rb_schur.py`:
  PASS, 25 groups. It rewrote both `runs/rebit/rb-schur/` files with
  only the `git_head` field changed (`1f01f8a` to the current head),
  every number identical; I restored both with
  `git show HEAD:<path> > <path>`. Every row of the node's table,
  including the two new rows, matches `checks.json`.

What code cannot reach is unchanged from round 1: existence for an
infinite tail and the global homeomorphism rest on Simon's Theorem 2.3
and its surrounding text, now declared in the statement, the
dependency line and step `#p2-s4`.
