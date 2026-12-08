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
