# Review of sy-count — round 1
Reviewer: Claude Opus 5.5 (Anthropic), as a delegate; author GPT-6.2 Astra (OpenAI).
Verdict: FIX NEEDED

Short form: every statement in the node is true as far as I could test, and every proof step I
checked holds. I found no blocker. Two things keep this from ACCEPT. First, the general orbit
statement is proved in symplectic language that the reader is never given. Second, the node never
says whether the Duistermaat–Heckman theorem was needed, and that verdict is the reason the
advisor created the node. Both can be fixed without new mathematics. The node already contains the
elementary proof, in the qubit case.

## Blockers
None.

## Major issues

1. **The orbit statement ("The weight law on an orbit") and its proof are not elementary.**
   - *Where:* lines 172–292.
   - *What is wrong:* the proof rests on Duistermaat–Heckman Prop. 3.2 / Eq. (3.6) / Cor. 3.3 and
     on the fixed-point formula of Christandl–Doran–Kousidis–Walter, Thm. 4.1 / Eq. (4.1). It uses
     notions that are not defined on the spot in terms of linear algebra and probability, and that
     are not in `dictionary.tex`:
     - the volume element $\omega^D/((2\pi)^DD!)$, a top power of a 2-form; "a signed area on each
       tangent two-plane" does not tell the reader what $\omega^D$ is;
     - the torus acting "effectively";
     - the reduced space and its "inherited area form" $\omega_p$, with the "reduced volume"
       $\omega_p^{D-m+1}/((2\pi)^{D-m+1}(D-m+1)!)$;
     - "regular value" in DH's sense (the node does define "regular diagonal");
     - the fixed-point formula: isotropy weights, "renormalisation" (polarisation), and translated
       products of "ray measures";
     - Heckman's chambers ("cones cut out by the spans of $m-2$ independent edge directions").

     The statement itself also defines $B_s$ as a symplectic volume. Under CLAUDE.md, an undefined
     notion that the argument needs is a major issue.
   - *What would fix it:* the elementary route is already in the node. The proof of "Qubit density
     for any number of labels" deletes one label at a time and uses two facts:
     - Cauchy interlacing, through the cofactor identity;
     - the squared Gaussian fractions are uniform on the simplex.

     The same argument works for any spectrum. Under Haar, the nested spectra of the leading
     $k\times k$ blocks of the Gram matrix are uniform on the interlacing region (the
     Gelfand–Tsetlin pattern). The weights are the increments of the block traces. So:
     - $B_s(p)$ is, up to the stated constant, the volume of the interlacing patterns with
       prescribed block traces;
     - the region is cut out by inequalities that are linear in $(p,s)$, which gives joint
       piecewise polynomiality on each multiplicity pattern;
     - the degree count is (number of free pattern entries) $-(m-1)=D-m+1$.

     The signed-cone formula (Eq. `sycount-cones`) and the DH reading become a remark with
     citations. If the author keeps the present proof instead, each notion in the list above needs
     a definition in matrix terms with the $m=2$ example (Archimedes: $p_1$ uniform while the
     latitude circles shrink).

2. **No plain answer to "is the Duistermaat–Heckman theorem used naturally here?".**
   - *Where:* the whole node, and the closing remark.
   - *What is missing:* the advisor's amendment (wave-02.md) and the `sy-dh` row of `dag.md` make
     this node the candidate for "a use of the theorem that is not forced". The row is closed only
     when the node decides. Every explicit formula in the node is proved without DH:
     - two labels, three labels and any number of qubit labels: Gaussian fractions and interlacing;
     - the three-level spectrum: by rescaling;
     - the normalisation $v(s)$: by a Laplace transform;
     - D4: by unitary invariance.

     DH enters only in two places:
     - to *name* $B_s$ as the volume of the reduced space, together with the degree bound in $p$;
     - through the CDKW fixed-point formula, which is DH §4 (exact stationary phase), for the signed
       cones.

     My tests show the signed cones are also reproduced by the HCIZ-type Laplace identity and by
     interlacing.
   - *What would fix it:* add a short paragraph, "Where the Duistermaat–Heckman theorem enters",
     that says this plainly. The striking content DH explains is the qubit one: the density is
     constant while the fibre circles shrink, and in general it equals the volume of the reduced
     space. No proof step in the node needs the theorem. A suggested verdict for the advisor is in
     "The two standards" below.

## Minor issues and nits

1. **Line 2.** The header says `fd-ensembles` is a draft; it is accepted. Only Statement 2 /
   Eq. (`fd-finite`) of `fd-ensembles` is used, and the node uses no more than that node states (I
   checked: the formula for $y_i$ in Eq. `sycount-diag` is `fd-finite` verbatim).

2. **"Volume of the ensembles with given weights" (remark "Counting a fibre").** The brief asked for
   this to be made exact. The remark gestures at it but never states the precise fact.
   - The precise fact: a labelled ensemble determines its Gram matrix up to conjugation by diagonal
     phases. Two ensembles give the same class exactly when they differ by a unitary on $V$ that
     commutes with $\rho$.
   - Consequence: the fibre of ensembles over $p$ is the fibre of Gram classes times a copy of the
     commutant group of $\rho$, and the latter is the same for every $p$. So "volume of ensembles
     with weights $p$" equals $B_s(p)$ times a constant.
   - Say that as a numbered claim. The sentence "The physical rays still carry an orientation" is
     unclear: delete it or explain it.

3. **Check script coverage.** `test/sy-count/check_sy-count.py` covers less than the node claims.
   - It does not test the orbit statement (signed cones, $v(s)$, repeated or padded spectra).
   - It does not test the qubit density for $m\ge4$ against Haar sampling. "Four-label chain" checks
     only the total mass.
   - It does not test D4 for rank $r\ge3$.

   All three pass in my scripts (below). Port the Laplace test (`cones_laplace.py`) and the $m=4,5$
   cell test into the check.

4. **Lines 374–379 (three-level spectrum).** This is a claim outside any statement or proof. Make
   it a corollary with a two-step proof. It is correct: I checked it against Haar sampling.

5. **Proof of the orbit statement, step ⟨1⟩3.** Its sub-step ⟨2⟩1 has a `\pf` after the display
   that proves a different claim (the extension to repeated entries). Split it into its own step.

6. **Notation overloads inside the node.**
   - $b=s_2$ against $b_i$, the coordinate vectors (and, in the D4 proof, the label vectors).
   - $t$ is used for the Laplace parameter, the $t_{ij}$, $u+v$, and $1-3s_3$.
   - $d$ is used for the lengths $d_k$ and for $u-v$; the dictionary reserves $d$ for
     $g_{\phi\phi}$.
   - $D$ is a count of pairs; the dictionary has $D_N$.
   - $B_s$ and $T_q$ sit next to the dictionary's $B_N$ and $T_N$, and $h$ next to the radius $h$.

   Rename the local ones, or declare them local at first use.

7. **Prior work, stated more plainly.**
   - D4 for every $m\ge r$ is Goldstein et al., Lemma 1, Eq. (37), translated: their environment
     basis is the frame, of any dimension $\ge r$. Say "not new; self-contained proof here".
   - The Haar law of the diagonal of a fixed-spectrum Hermitian matrix has an elementary
     literature that the node does not mention: projections of orbital measures, the uniform
     measure on Gelfand–Tsetlin patterns, and the one-weight marginal as a Curry–Schoenberg
     B-spline, i.e. a divided difference of $(s_a-x)_+^{m-2}$. The brief itself suggested a
     divided-difference form.
   - The qubit chain picture is the volume of a space of spatial polygons; DH for the bending flows
     gives the uniform law of the diagonals.

   These pointers are from my memory and not in `refs/`. Read them before citing, or record them as
   missing.

8. **Nielsen.** The two folders hold byte-identical files: `md5sum` of `paper.txt` is
   1f2a410178a305de2a86b6672b752d1e in both. The node cites by theorem number, and the numbers
   match:
   - Thm. 1: majorisation iff unitary-stochastic, which is the diagonal form of Schur–Horn;
   - Thm. 2, Eq. (2.2): the unitary freedom;
   - Thm. 3, Eqs. (2.3)–(2.5): the majorisation criterion through $p_i=\sum_j|u_{ij}|^2\lambda_j$.

   Name one folder (`nielsen-1999-ensemble-probabilities-quant-ph-9909020`, the one
   `fd-ensembles` uses).

9. **"Check (numerical)" paragraph.** It types the script's output by hand into the node; CLAUDE.md
   rule 6 asks that numbers come from `runs/` or be quoted as script output with the command. The
   numbers do reproduce exactly (below).

10. **Proposed dictionary entries.** Majorisation, Haar-random isometry/frame and Born selection are
    already in dictionary v2. Propose only the new ones (diagonal moment map, DH measure), and only
    if Major 1 keeps them.

11. **Closing remark "Is this the natural form?".** It is thin. It should carry the Major 2 verdict
    and the interlacing / Gelfand–Tsetlin restatement.

12. **Lines 133–136, R=0 three labels.** "The triangle density 2 acquires Jacobian 4" is right:
    $p=(1-w)/2$ in two coordinates. Say "the factor $(1/2)^{-2}$" so the reader does not hunt for
    it.

## The two standards

**Elementary.** These parts meet the standard:
- the majorisation statement, with its T-transform-style Schur–Horn proof;
- the two- and three-label qubit statement and its proof (Gaussian fractions, the cofactor identity,
  Bloch triangles);
- the any-$m$ qubit chain;
- D4, with the strictness proof.

Haar measure (H2), majorisation and Born selection are defined on the spot.

The orbit statement does not meet the standard. Its undefined notions are listed in Major 1: the
power $\omega^D$ as a volume element, effective torus action, reduced space and its form
$\omega_p$, DH's regular values, the fixed-point formula (isotropy weights, polarisation, ray
measures), and Heckman's chambers. "Moment map" is explained adequately: the diagonal entries as
linear readings. "Uniqueness of the invariant probability on a transitive orbit" is acceptable.

**From the Book.** The natural statement is the one the node proves for the qubit, stated
generally:
- The Gram matrix of a Haar-random $m$-outcome ensemble is a Haar-random Hermitian matrix with
  spectrum $s$.
- Its nested leading-block spectra are uniform on the interlacing polytope.
- The weights are the increments of the block traces.
- So "how many ensembles have weights $p$" is the volume of a polytope cut out by linear
  inequalities in $(p,s)$.

For a qubit this reads beautifully. An ensemble with weights $p$ is a chain of Bloch arrows of
lengths $p_1,\dots,p_m$ ending at $\mathbf r$. Under Haar, the lengths $d_k$ of its partial sums are
uniform on the set allowed by the triangle inequalities. The node proves exactly this (density
$\operatorname{vol}(C)/(2^{m-2}v(s))$). It should be the headline of the qubit section, with the
three-label tent $[H-L]_+/(abR)$ as its first case.

The majorisation proof is the Book one. The D4 proof (unitary invariance of the frame, then a
least-squares residual to show strictness) is short and clean. "Exactly when" is right in both
directions:
- an affine $f=\Tr(WP)$ has cost $\Tr(W\rho)$ on every ensemble;
- otherwise the residual $g$ of the $L^2(\mu)$ fit is continuous and not identically zero, the
  Scrooge law has full support, and $(1-g/\|g\|_\infty)\mu$ lowers the cost by
  $\int g^2\,\dd\mu/\|g\|_\infty>0$.

**Is DH natural here? Forced, as used.** The theorem names the weight density, as a reduced volume
that is piecewise polynomial of degree $D-m+1$. It is not a proof step a reader would reach for.
Every formula in the node comes from interlacing, Gaussian simplex fractions or a Laplace
transform. The one genuinely DH-flavoured fact is the Archimedes phenomenon: the density does not
see the size of the fibre (constant density on $[b,a]$ while the latitude circles shrink; uniform
partial-sum lengths in the qubit chain). The node proves even that elementarily.

My recommendation to the advisor: count `sy-count` as a true, elementary statement about step 1,
with DH as its name. It is not the non-forced use the user asked for; `bo-freebose`'s $Z_1$ remains
the candidate for that.

## Checked (what I verified and how)

All scripts are in `scratch/review-sy-count/` and were run with
`bin/light -- .venv/bin/python scratch/review-sy-count/<file>`.

- **Author's check.** I ran `bin/light -- .venv/bin/python test/sy-count/check_sy-count.py`
  (4.4 s). Its output reproduces the node's numbers exactly:
  - constructed 559, rejected 246 (15 beyond $k=1$), max error 3.19e-16;
  - weights 1.88 / 1.73 / 2.09 / 1.51 SE, Scrooge ≤ 2.71 SE;
  - four-label masses 0.03091 vs 0.03072 and 0.06154 vs 0.06250.
- **Every step by hand.**
  - Gram-matrix step: $Y=\sqrt\rho J^*$, with $YY^*=\rho$ and $Y^*Y=U\operatorname{diag}(s)U^*$.
  - Necessity: the coefficients lie in $[0,1]$ and sum to $k$.
  - Sufficiency: the rotation fraction $(p_1-s_{j+1})/(s_j-s_{j+1})$; the replaced entry
    $s_j+s_{j+1}-p_1$ lies in $[s_{j+1},s_j]$, so sorting is kept; both cases $k<j$ and $k\ge j$
    of the reduced majorisation hold.
  - The three-label Jacobian $\partial(w_a,w_0)/\partial(u,v)=-(u-v)/(abR)$, and the
    normalisation $\int\!\!\int 2(u-v)/(abR)=1$.
  - The symmetric form: the eight upper-minus-lower differences are $2p_1,2p_2,2p_3,2b,2R$ and
    $2(a-p_i)$.
  - $R=0$: density $8$ on the medial triangle of area $1/8$.
  - The pair latitude formula, with a pole at $p_1=a$.
  - Laplace normalisation: $\det[(e^{-ts_j})^i]=e^{-th\cdot s}\prod_{i<j}(1-e^{-t(s_i-s_j)})$,
    and $\varepsilon_q$ is the sign of the permutation.
  - Qubit $v(s)=(ab)^{m-2}R/((m-1)!(m-2)!)$ from the general $v$, and the ratio identity
    $v_{k-1}/v_k=(k-1)(k-2)(u'v')^{k-3}(u'-v')/((uv)^{k-2}(u-v))$.
  - The $R=0$ step: $w_0\sim\mathrm{Beta}(m-2,2)$ and $y=aw_0$.
  - The interlacing inequalities turned into the chain conditions (Eq. `sycount-chain`).
- **Signed-cone formula and $v(s)$, including repeated and padded spectra (`cones_laplace.py`,
  `cones_laplace2.py`).** For strictly increasing $\theta$, each cone has the exact Laplace
  transform $e^{-\theta\cdot q}/\prod_{E_q}(\theta_j-\theta_i)$. I compared $v(s)^{-1}$ times the
  signed sum with $\E_{\rm Haar}e^{-\theta\cdot p}$.
  - Spectra: (.5,.3,.2), (.4,.4,.2), (.4,.3,.3), (.7,.3,0), (.5,.5,0), (.6,.4,0,0), (.5,.3,.2,0),
    (.4,.3,.3,0), (.5,.5,0,0), (.4,.3,.2,.1), (.6,.4,0,0,0) and (.4,.4,.2,0,0), with 3 values of
    $\theta$ each and $2\times10^5$ draws.
  - All within 2.4 SE except one 3.11 SE, for (.6,.4,0,0). Re-run at $10^6$ draws:
    −1.07 and −0.65 SE (relative error about 5e-4).
- **Pointwise tree / fibre-volume construction, step ⟨2⟩2 (`cones_pointwise.py`).**
  - $m=3$, $(a,b)=(.7,.3)$: $\sum_q\varepsilon_qT_q(p-q)$ against $[H-L]_+/2$ at 30 random $p$;
    max difference 1.7e-16.
  - $m=4$: against $\operatorname{vol}_2(C)/4$ at 8 random $p$; agreement within MC error (about
    1%).
- **Qubit density for $m=4,5$ against Haar (`qubit_chain.py`).** $a=.8,.65,.5$, with the $R=0$
  formula at $a=.5$; $4\times10^5$ Haar draws against $2\times10^6$-point integration of
  $\operatorname{vol}(C)/(2^{m-2}v)$.
  - Four test functions: two cells, $p_1p_2$ and $p_1^3$.
  - All |z| ≤ 1.9. Total masses 0.995–1.010.
- **Three-level remark against Haar (same script).** $s=(.5,.3,.2)$, $(.45,.45,.1)$ and
  $(.6,.2,.2)$, two cells each.
  - One cell at 3.13 SE. Re-run at $4\times10^6$ draws against the exact value $0.22449$:
    −1.51 SE (`rerun_degenerate.py`).
  - The $a=b$ case is exactly $p=a-(a-c)w$ with $w$ uniform on the simplex.
- **D4 for a qutrit, $s=(.55,.3,.15)$, $m=3,4,6$ (`scrooge_qutrit.py`).** Born-selected rays
  against $r\int\Tr(\rho Q)\phi(F_\rho Q)\,\dd\nu$, with 4 test functions; all |z| ≤ 2.0.
- **Strictness example.** Bloch vector $(.3,0,.5)$, $f=\Tr(ZP)^2$: the roof is $r_z^2=0.25$ (a
  horizontal chord); the Scrooge cost is $0.4493\pm0.0004$, so strict. The Scrooge barycentre is
  reproduced.
- **Citations read locally.**
  - Nielsen 1999: Thms. 1–3 and Eqs. (2.2)–(2.5) match. The two folders are identical.
  - Duistermaat–Heckman 1982: Prop. 3.2 / Eq. (3.6) (density equals reduced volume at regular
    values, with $\mathrm{vol}(T)=1$) and Cor. 3.3 (polynomial of degree $\le n-l$ on each
    component of regular values) match, with $n=D$ and $l=m-1$. §4, Thm. 4.1 is the
    exact-stationary-phase formula behind CDKW's Thm. 4.1.
  - Heckman 1982: Lemma 2.6 (homogeneous polynomial of degree $m-n$ on the subcones) and Eq. (2.10)
    match, in his notation, with $D$ vectors in dimension $m-1$. Thm. 6.4 / Eq. (6.11) is the
    orbital projection, as cited.
  - Christandl–Doran–Kousidis–Walter 2014: Thm. 4.1 (the Heckman formula with renormalised
    weights and sign $(-1)^{n_p}$), Eq. (4.1) (cone pushforwards) and Eq. (2.3) (orbit volume
    $\prod(\hat\lambda_j-\hat\lambda_k)/(k-j)$) match.
  - Goldstein et al. 2011: Lemma 1 / Eq. (37) ($\E\mu_1^{\psi,b}=\mathrm{GAP}(\rho_1)$ for a
    uniform orthonormal basis of the environment) matches.
  - Wootters 2018: Eqs. (10)–(11) (the distortion map and its density) and Eq. (18) (Scrooge
    density, $n!/(\lambda_1\cdots\lambda_n\,[\sum x_j/\lambda_j]^{n+1})$) match. The node's qubit
    form $2/(ab[x/a+(1-x)/b]^3)$ is Eq. (18) at $n=2$.
- **Not read:** `session/` and `plan/drafts/`, as the rules require.

# Review of sy-count — round 2
Reviewer: Claude Opus 5.5 (Anthropic); author GPT-6.2 Astra (OpenAI).
Verdict: ACCEPT

Both round-1 majors are fixed. The general weight law now has a complete elementary proof by
deleting one coordinate at a time: Gaussian simplex fractions, the cofactor identity and an exact
Jacobian. It covers repeated and padded spectra. The node gives a plain verdict on
Duistermaat–Heckman (forced; no proof step needs it). I checked every step of the new proof by hand
and tested the main statement on 13 spectra (distinct, repeated, padded, `m = 3, 4, 5`), together
with the signed-cone remark and the one-weight spline. I found nothing false. On the disputed point
about the fibres, the author is right (see minor 2 of round 1 below). Only minor issues remain.

## Round-1 issues
- **Major 1 (general law not elementary): fixed.** The statement "The weight density for any
  spectrum" is proved without symplectic notions, in five steps:
  1. Conditionally on the spectra of all larger leading blocks, the eigenbasis of the current block
     is Haar-random. This holds because conjugation by `V ⊕ I` preserves those spectra and the Haar
     law. So the deleted coordinate is a uniform unit vector. Its squared projections onto the
     eigenspaces then have the Dirichlet density with exponents `n_i − 1`.
  2. The cofactor identity `Σ w_i/(z − λ_i) = Π(z − η_j)/Π(z − λ_i)` is right, and so are the
     residues.
  3. The Jacobian from roots to residues is `Δ(η)/Δ(λ)`. I re-derived it: roots to coefficients
     gives `Δ(η)`, evaluation at `λ_1, …, λ_{h−1}` gives `Δ(λ_1, …, λ_{h−1})`, and the denominators
     give `Δ(λ_1, …, λ_{h−1})Δ(λ)`.
  4. The ratio identity with `A(n) = Π_{l<n} l!` holds:
     `A(n)/A(n−1) = (n−1)!`, `A(n_i−1)/A(n_i) = 1/(n_i−1)!`, and the exponents satisfy
     `(n_i−1)(n_l−1) − n_i n_l = −(n_i + n_l − 1)`.
  5. The telescoping to `1/v(s)` is right. The count `D` of free entries is right, and so is the
     claim that every row `k < m` has a free entry, so fixing the row sums removes exactly `m − 1`
     coordinates.

  The qubit chain is now the headline, with `v(s)` matching the general formula. That formula gives
  `R(ab)^{m−2}/((m−1)!(m−2)!)`, and `(ab)^{m−2}/((m−1)!(m−2)!)` at `R = 0`. The `R = 0` bookkeeping
  is right: the entry of row `m − 1` is forced to `a`, giving `ℓ_{m−1} = p_m` and `j = m − 3`.
- **Major 2 (no plain DH verdict): fixed.** The paragraph "Where the Duistermaat–Heckman theorem
  enters" says that the theorem only names `B_s(p)` as a reduced volume: "No proof step requires
  the theorem; its use for this count is forced." That is the verdict the `sy-dh` row needs.
- **Minor 1 (header): fixed.**
- **Minor 2 (exact fibre volume): the author is right.** My round-1 sentence "the fibre of ensembles
  over `p` is the fibre of Gram classes times a copy of the commutant group" is false pointwise.
  - The new Gram-class statement shows that the ensembles over one Gram class form one orbit of
    `C(ρ)`, the unitaries on `V` commuting with `ρ`. It is a quotient of `C(ρ)` by the stabiliser,
    the elements fixing every labelled ray, and that stabiliser varies.
  - For a qubit with `a > b`, the eigenbasis ensemble is fixed by every diagonal unitary, so its
    orbit is a point. A generic chord is fixed only by common phases, so its orbit is a circle.
  - The round-1 description holds only off a null set of classes. There the stabiliser is the
    common phases: for `m > r` generic rays force a scalar, and for `m = r` a unitary with
    non-orthogonal eigenvectors must be scalar.
  - The node's choice is the right one: it states the exact correspondence (Gram class ↔ commuting
    unitary) and does not claim a product.
- **Minor 3 (check coverage): fixed.** The script now covers six orbit spectra (interlacing
  mass, cells and a signed Laplace transform), chains with `m = 4, 5`, the qutrit Scrooge law with
  `m = 3, 4, 6`, and both corollaries.
- **Minor 4: fixed** (the three-level statement is now a corollary). **Minor 5:** the proof it
  referred to was replaced.
- **Minor 6 (notation): partly fixed.** `D`, `v(s)`, `B_s(p)` and `ℓ_k` are declared local. `t`
  is still used for the exponential sum in ⟨1⟩1, the Laplace parameter and the `t_ij`; `h` is
  the number of levels, against the dictionary's radius. Nit.
- **Minor 7 (prior work): partly fixed.** D4 is now credited to Goldstein et al., Lemma 1 /
  Eq. (37), for every `m ≥ r`, as "derived directly". For interlacing arrays, splines and polygons
  the node says the sources are not local and makes no priority claim. See minor 3 below.
- **Minors 8, 9, 11, 12: fixed.** One Nielsen folder is named. The check output is quoted with its
  command and seed. The closing remark carries the interlacing restatement. The factor
  `(1/2)^{-2}` is stated.
- **Minor 10 (dictionary proposals): not fixed.** See minor 5 below.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
1. **Gram-class proof, QED step.** "An independent Haar draw from this group gives the invariant
   orientation law of mass one" is undefined and not needed for the statement. Either delete it, or
   state and prove the precise claim. The precise claim: the law of the ensemble is invariant under
   `C(ρ)`, because `WY = √ρ(JW^*)^*` and `JW^*` has the law of `J`. So, conditional on the Gram
   class, the ensemble is a fixed representative moved by a Haar element of `C(ρ)`. Add one
   sentence saying that the stabiliser is the common phases for almost every class.
2. **Step ⟨1⟩5 (piecewise polynomial), one sentence missing.** The subdivided simplices must stay
   nondegenerate throughout a piece. They do, because fixed vertex–facet incidences fix the face
   lattice and hence every face's dimension. Say so. The argument is otherwise correct. The
   right-hand sides are homogeneous linear in `(p, s)`, so each piece is in fact homogeneous of
   degree `q`.
3. **Say "known" plainly (rules 7–8).** The uniformity of the interlacing array under Haar
   conjugation and the B-spline law of one diagonal entry are classical. From my memory, not
   checked locally: Baryshnikov (2001) for the former, Curry–Schoenberg for the latter. Fetch them
   into `refs/` and write "known; self-contained proof here" instead of "no priority claim". No
   proof step rests on them, which is correct.
4. **Ordering.** Step ⟨1⟩3 of the qubit chain uses "the independent interlacing argument below".
   That is logically fine, since the general proof does not use the qubit statement, but the reader
   must jump ahead. Either put the general statement first and present the qubit chain as its
   first case, or cite it by name.
5. **Dictionary.**
   - Drop the proposed entries "diagonal moment map" and "Duistermaat–Heckman measure". They are
     now used only in the naming paragraph, which defines them on the spot.
   - Statement 1 restates majorisation, which `dictionary.tex` already defines (rule 3); refer to
     it.
6. **The one-weight spline needs distinct `s_i`.** This excludes padding whenever `r ≤ m − 2`,
     the usual case. Say so in the text. The natural form is the divided difference with repeated
     nodes, and the Hermite–Genocchi proof given extends to it. Optional.
7. **The DH paragraph** should say which normalisation of the orbit volume makes its total `v(s)`
   (Christandl et al., Eq. (2.3)), so that "its natural volume … is `B_s(p)`" is exact and not just
   true up to a constant. Nit.
8. **Title.** "Counting qubit preparations by their Bloch arrows" is narrower than the node, which
   covers every spectrum. Nit.

## The two standards
**Elementary.** The proofs use these notions:
- Haar probability (H2);
- majorisation (dictionary);
- uniform simplex fractions from Gaussians;
- Cramer's rule (the cofactor identity);
- Vandermonde determinants;
- interlacing, defined on the spot;
- Fubini;
- volumes of polytopes;
- `L²` least squares (D4).

All are defined or standard linear algebra and probability. The Gelfand–Tsetlin pattern, the
B-spline, the moment map and the reduced space are named only in passing. "Reduced space" and
"natural volume" occur only in the naming paragraph, which is explicitly not a proof step. It
passes.

**From the Book.** Yes, with the reordering of minor 4. The natural statement is the one the node
now leads with: the nested block spectra of the Gram matrix of a Haar ensemble are uniform on the
interlacing polytope, the weights are increments of the row sums, and "how many ensembles have
weights `p`" is the slice volume `B_s(p)/v(s)`. For a qubit this is a chain of Bloch arrows whose
partial-sum lengths are uniform under the triangle inequalities, the Archimedes phenomenon made
explicit. The DH verdict (forced) is right. The proof by one-coordinate deletion is the shortest
clean one I know.

## Checked
- **Author's check.** `bin/light -- .venv/bin/python test/sy-count/check_sy-count.py` (17 s)
  reproduces every quoted line:
  - constructed 559 / rejected 246 / 15 / 3.19e-16;
  - six orbit spectra 2.47 SE and 2.12 SE;
  - chain `m = 5`, `a = .8`: 2.06 SE and 1.97 SE;
  - qutrit `m = 4`: 0.19189 vs 0.19425 (1.69 SE);
  - two/three labels ≤ 2.09 SE; Scrooge ≤ 2.71 SE; corollaries 2.40 SE and 0.88 SE.
- **By hand.**
  - The general proof, steps ⟨1⟩1–⟨1⟩5, as listed under major 1. I also checked one repeated case
    by hand: `λ = (.4, .4, .2)` gives root density `(.4 − η)/.02` on `(.2, .4)`, which integrates
    to 1.
  - The qubit-chain interlacing to triangle inequalities, the Jacobian `1/2` per row, and `v(s)`
    against the general formula.
  - The eight-term `min` form of `[H − L]_+`, and the `R = 0` density 8.
  - The three-level rescaling.
  - The Gram-class correspondence in both directions.
  - The signed-cone Laplace computation (Vandermonde with `x_j = e^{−ts_j}`; the `t → ∞` limit for
    repeated spectra).
  - D4 (`E c_i = r/m`, independence of row length and direction after right randomisation; the
    residual measure `(1 − g/‖g‖_∞)μ`).
  - The spline via Hermite–Genocchi.
- **Interlacing array, reviewer script**
  `bin/light -- .venv/bin/python scratch/review-rf-flat-sy-count-r2/count_r2.py` (seed 9090,
  41 s). For each spectrum I compared Haar draws (60 000 per spectrum) with box-rejection samples
  from the interlacing polytope in the node's free coordinates. Spectra: (.5,.3,.2), (.4,.4,.2),
  (.4,.3,.3), (.7,.3,0), (.5,.5,0), (.6,.4,0,0), (.5,.3,.2,0), (.4,.4,.2,0), (.4,.3,.2,.1),
  (.5,.5,0,0), (.35,.35,.15,.15), (.4,.4,.2,0,0) and (.3,.25,.2,.15,.1).
  - The polytope volume equals `v(s)` within 1.93 SE in every case, for example 1.50408e-5 vs
    1.5e-5 and 1.41626e-7 vs 1.42222e-7.
  - Means, second moments and a cross moment of the free entries agree within 2.59 SE (max over
    17 statistics, at `m = 5`).
  - The weight windows `{p_j < c}` and `{p_1, p_2 < c}` agree within 2.18 SE.
- **Signed-cone remark** (`cones_laplace_r2.py`, seed 9191; `cones_rerun.py`, seed 9292). For
  random increasing `θ`, I compared `v(s)^{-1} Σ_u sign(u) e^{−θ·u}/Π_{unequal pairs}(θ_j − θ_i)`
  with Haar `E e^{−θ·p}` (2·10⁵ draws) on 10 spectra including repeated and padded ones. All
  agree within 1.6 SE except (.6,.4,0,0) at −2.6 SE. A re-run with 1.2·10⁶ fresh draws gave
  +0.05, −0.32 and −0.30 SE (relative error ≤ 3e-4). Round 1 saw the same one-off on that
  spectrum.
- **One-weight spline** (`count_r2.py` part 3). Exact CDF against `2·10⁵` Haar draws at five
  quantiles, for s = (.5,.3,.2), (.45,.3,.15,.1), (.6,.4,0) and (.4,.3,.2,.1,0): max |z| = 2.14.
  The total mass is 1.000000.
- **References (local).**
  - DH (3.6) and Cor. 3.3 (l. 368, 439).
  - Christandl et al. Thm. 4.1 / Eq. (4.1) (l. 1072, 1090), which needs finitely many fixed points
    (true: the distinct permutations of `s`).
  - Heckman Thm. 6.4 / Eq. (6.11) (l. 819–821).
  - Goldstein et al. Lemma 1 / Eq. (37) (l. 490–492).
  - Nielsen Thm. 3 / Eq. (2.3) (l. 91–98).

  All are present as cited; round 1 checked their content. No proof step rests on a source that is
  not local.
- Not read: `session/`, `plan/drafts/`.
