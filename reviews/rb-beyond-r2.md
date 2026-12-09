VERDICT: ACCEPT

# Review of rb-beyond — round 2

Reviewer: Gemini 4 Neon (third provider; author Astra, round-1 reviewer fresh Opus)
Verdict: ACCEPT (no blockers or major issues remain; every round-1 finding is resolved)

**Summary.** I audited the revised node `nodes/rb-beyond.md` against every round-1 finding, checked the
newly fetched Horodecki (1996) source locally (along with the key cited results of Eckert et al.,
Tura et al. 2018, Blekherman–Smith–Velasco, Laraki–Lasserre, and Scheiderer 2000/2006/2009/2016),
attacked Statements 1–3 with fresh independent code in `scratch/rb-beyond-review-r2/` (no imports
from `src/` or the author's checker), and reran `test/rebit/rb-beyond/check_rb_beyond.py`. Nothing
false was found. Every round-1 finding is resolved, including the opening rewrite.

## Round-1 findings: status

- **Major 1 (opening) — resolved.**
  - *(a) What replaces the Toeplitz matrix on the sphere:* Answered explicitly in bold in paragraph 2:
    the ensemble's $2j$-boson state partially transposed on the first $j$ bosons (conjugating half
    the copies of each pure spinor), which after a fixed change of basis becomes the matrix of
    averages of pairwise products of a real polynomial basis through degree $j$ (Statement 2).
  - *(b) Where one fixed-size matrix stops being enough:* "Quantifiers" is gone. The ladder is
    explicit and exact: circle exact at every degree; sphere tests exact through degree 3
    (Statements 1–3, with Eckert et al., Theorem 6.2, for cubics); at degree 4 *this* test fails on
    the explicit Tura et al. four-boson state (Statement 3); whether another fixed-size SDP works at
    degrees 4–5 is explicitly marked "open here"; from degree 6 on no fixed-size SDP exists
    (Scheiderer, *Spectrahedral shadows*, Corollary 4.24); for each individual polynomial cost and
    state on the sphere some finite order is exact (Statement 5, from Scheiderer 2006,
    Corollary 3.4).
  - *(c) General compact sets and proved / read / open labels:* Answered in paragraph 3 via
    Statement 4 (exactness of one moment matrix iff nonnegative costs in the span are sums of
    squared moduli) and Laraki–Lasserre, Theorem 3.2(a) (converging lower bounds on compact sets cut
    out by finitely many polynomial inequalities after adding a containing ball). Every claim is
    marked proved here (by Statement number), read (with source and theorem/corollary number), or
    open (see Minor 1 and Nit 1 below for two tiny polish points).
- **Minor 1 (Statement 3, step 1: $2 \otimes 3$ PPT theorem) — resolved.**
  M., P. and R. Horodecki (1996), arXiv:quant-ph/9605038v2, is now fetched locally under
  `refs/horodecki-1996-separability-quant-ph-9605038/`, indexed in `refs/NEW-wave04.md`, and cited
  by Theorem 3 and the remark following its proof. Checked locally: Theorem 3 (p. 8) states that a
  state on $\mathbb C^2 \otimes \mathbb C^2$ or $\mathbb C^2 \otimes \mathbb C^3$ is separable iff
  $\varrho^{T_2} \ge 0$, and the Remark immediately after its proof confirms that partial
  transposition on the first space ($\Lambda \otimes I$) is equivalent. The node's symmetry step
  (a pure product vector in $\operatorname{Sym}^3(\mathbb C^2)$ has a pure first marginal, hence by
  symmetry all three 1-qubit marginals are that same pure state, forcing $\psi^{\otimes 3}$ up to
  phase) is elementary and airtight. Eckert et al., Theorem 6.2, also checked locally, gives the
  $N=3$ symmetric result directly without a rank hypothesis.
- **Minor 2 ("Other compact sets", Scheiderer 2000 Prop. 6.1 & qutrits) — resolved.**
  Now states "**always omit some polynomial** nonnegative on the whole set defined by the
  equations" at arbitrarily high degree, applies it cleanly to pure qutrit states ($P^2 = P$,
  $\operatorname{tr} P = 1$ on $3\times 3$ Hermitian matrices, real dimension 4 in the three
  amplitude-ratio charts, no inequalities), identifies the exact step of Statement 5 that stops, and
  explicitly leaves finite-order attainment of individual qutrit roof values open. Confirmed against
  `refs/scheiderer-2000-regular-functions/paper.txt`, Proposition 6.1 (lines 1430–1455).
- **Minor 3 (Statement 5, step 1: supporting plane and boundary separation) — resolved.**
  Explains why $\ell \le f$ on the sphere ($\ell \le R_f$ on the closed ball and $R_f = f$ at pure
  points) and separates the boundary $|\mathbf r| = 1$ Taylor construction into its own paragraph.
- **Minor 4 (Elementary standard: missing definitions) — resolved.**
  Finite semidefinite representation and its preservation under projection are defined explicitly on
  the spot (line 300); compact basic semialgebraic set is phrased as a compact set cut out by
  finitely many polynomial inequalities $g_i(x)\ge 0$ with Assumption 3.1 spelled out (line 304);
  strict separation in Statement 4, step 1 cites the elementary nearest-point argument of
  `[rb-toeplitz]`, Statement 2, step $\langle 1\rangle 3$ (checked locally).
- **Minor 5 (Remark after Statement 1: Pauli variance and factor of 4 in $F_Q$) — resolved.**
  Gives $\dot{\mathbf r} = 2\mathbf h\times\mathbf r$, notes $\dot{\mathbf r}\perp\mathbf r$ so
  $L = \dot{\mathbf r}\cdot\boldsymbol\sigma$ solves $(\rho L + L\rho)/2 = \dot\rho$, and yields
  $F_Q = \operatorname{tr}(\rho L^2) = |\dot{\mathbf r}|^2 = 4|\mathbf h\times\mathbf r|^2$,
  matching `[rf-ratio]`, Statement 2 (checked by hand and numerically).
- **Nit 6 (Motzkin affine form) — resolved.**
  Explicitly notes that setting $z = 1$ recovers the affine form in Scheiderer's survey, Remark
  1.1.2(1) (confirmed locally in `refs/scheiderer-2009-positivity-guide/paper.txt`, lines 103–106).
- **Nit 7 & natural-form suggestion — resolved.**
  Uses the house heading `## Is this the natural form?` and gives the Blekherman–Smith–Velasco
  least-degree geometric explanation (Theorem 1.1 and Remarks 4.6–4.7, confirmed locally), defining
  algebraic degree and least degree on the spot in elementary terms.
- **Nit 8 (Saved run / dirtying `runs/`) — resolved.**
  `test/rebit/rb-beyond/check_rb_beyond.py` now writes to stdout (with `--json` for the full report)
  and does not overwrite `runs/rebit/rb-beyond/check.json`. The recorded `head` (`bec7931`) contains
  the checker (from `ae7623f`, mathematically identical; only the stdout/flag refactor was committed
  with the refreshed JSON in `977f0c7`).

## Blockers

None.

## Major issues

None.

## New findings (minor issues and nits)

1. **Minor — opening omits the dimension $\ge 3$ / qutrit sentence.** Round 1's Major 1(c)
   suggested including a sentence in the opening noting that in real dimension three and above
   (already for a qutrit's pure states) the sum-of-squares route of Statement 5 is closed by
   Scheiderer (2000), Proposition 6.1. That material is thoroughly and accurately presented in
   "Other compact sets" (line 306), and the opening does not overclaim, so this is minor only.
2. **Nit — inline citation for the circle in paragraph 2.** The sentence "On the circle one positive
   Toeplitz matrix recognises the possible moments at every degree" omits an inline `[rb-toeplitz]`
   citation (it is cited at line 128), unlike the other claims in the opening.
3. **Nit — remark on $\Gamma_{2j}\succeq 0$ vs $M_j\succeq 0$ (no change needed).** Line 101 notes
   that for a law both $\Gamma_{2j}$ and $\Gamma_{2j}^{T_{1\dots j}}$ are positive and $M_j\succeq 0$
   tests the second condition. That is true; in fact, on $\operatorname{Sym}^{2j}(\mathbb C^2)$,
   factoring any degree-$2j$ binary form over $\mathbb C$ into two degree-$j$ factors shows that
   $\Gamma_{2j}^{T_{1\dots j}}\succeq 0$ automatically implies $\Gamma_{2j}\succeq 0$ (whereas the
   converse fails, e.g. $|D_2^4\rangle$).
4. **Nit — draft wording.** Line 4 (`status: "draft"`) and line 310 ("This revision is a draft
   awaiting the second review.") will naturally be updated when the orchestrator marks the node
   accepted.

## The two standards

**Elementary.** Every notion beyond linear algebra, probability, basic quantum mechanics and Fock
space (partial transpose, symmetric extension, finite semidefinite representation, polynomial
inequalities and Assumption 3.1, nonsingular surface, algebraic degree / least degree) is now
defined on the spot in elementary terms, with jargon avoided ("preordering" is replaced by "sums of
squares times products of distinct $g_i$"). Register matches `rebit/summary.md`.

**From the Book.** Statements 1–5 are tight, natural, and cleanly proved; the revised opening puts
the picture, the replacement for Toeplitz, and the exactness ladder up front; the closing
minimal-degree explanation unites the circle and sphere pictures cleanly.

## Checked

All independent code lives in `scratch/rb-beyond-review-r2/` (no imports from `src/` or from
`test/rebit/rb-beyond/check_rb_beyond.py`), run with `bin/light -- .venv/bin/python -I <script>`:

- **Statement 1 (`attack_s1_quadratic.py`).**
  - 65 LP instances over a 25,000-point golden-spiral sphere grid (6 generic, 5 double
    $\lambda_{\min}$, 2 scalar $Q$, each at $|\mathbf r| \in \{0, 0.25, 0.65, 0.90, 0.98\}$):
    0 instances below the closed formula; max $|{\rm LP} - {\rm formula}| \in [2.03\times 10^{-4},
    4.06\times 10^{-4}]$.
  - Double $\lambda_{\min}$ (10 cases at $|\mathbf r| \in \{0.25, 0.65\}$): 4 active LP atoms each
    time, max distance from the plane $\mathbf r + E$ is $7.91\times 10^{-4}$. Explicit 3-atom and
    5-atom laws on the circle $(\mathbf r + E)\cap S^2$ with mean $\mathbf r$ attain the exact roof
    to $0.0$ and $4.44\times 10^{-16}$.
  - Grid refinement at $|\mathbf r| = 0.95$ (6 cases: 4 generic + 2 double $\lambda_{\min}$): max
    gap shrinks from $+4.02\times 10^{-3}$ ($N = 2{,}500$) to $+1.04\times 10^{-3}$ ($10{,}000$),
    $+1.09\times 10^{-4}$ ($40{,}000$) and $+6.22\times 10^{-5}$ ($100{,}000$); min gap stays
    positive ($+6.38\times 10^{-9}$ at $100{,}000$).
  - Covariance chord mixture construction over 10 random $(\mathbf r, D)$: max error
    $1.11\times 10^{-15}$.
  - Direct $2\times 2$ matrix check of the Pauli SLD equation $(\rho L + L\rho)/2 = -i[A,\rho]$ and
    $F_Q = \operatorname{tr}(\rho L^2) = 4|\mathbf h\times\mathbf r|^2 = 4 R_{\operatorname{Var}}$
    (including $|\mathbf r| \in \{0, 1\}$): max SLD error $2.48\times 10^{-16}$, max $F_Q$ error
    $3.55\times 10^{-15}$.
  - Circle reduction $c_2 = m^2 + (1-|m|^2)\gamma_2$ and eigenvalues $(1\pm|\gamma_2|)/2$ over 10
    cases: max error $1.11\times 10^{-16}$.
- **Statement 2 (`attack_s2_moment_pt.py`).**
  - Built the change-of-basis matrix $A$ explicitly from Pauli products on $\operatorname{Sym}^j$
    for $j = 1, 2$ and **$j = 3$** (dimensions 4, 9, 16; full ranks 4, 9, 16; singular values in
    $[1.4142, 1.4142]$, $[1.0000, 2.0000]$, $[0.8368, 2.2533]$).
  - Verified $L(hh^\dagger) = A\Gamma_{2j}^{T_{1\dots j}} A^\dagger$ on single rays with random
    global phases, random probability laws, and arbitrary signed (non-positive) linear rules: max
    errors $6.66\times 10^{-16}$ / $3.33\times 10^{-16}$ / $1.46\times 10^{-14}$ ($j=1$),
    $2.22\times 10^{-15}$ / $4.44\times 10^{-16}$ / $1.42\times 10^{-14}$ ($j=2$), and
    $3.11\times 10^{-15}$ / $9.99\times 10^{-16}$ / $2.49\times 10^{-14}$ ($j=3$).
  - Verified Dicke $|D_2^4\rangle$ has $\Gamma_4\succeq 0$ with $\lambda_{\min}(\Gamma_4^{T_{12}})
    = -1/3$, while across 5 random $v\in\operatorname{Sym}^4$, $\min\langle v|\Gamma_4|v\rangle$
    subject to $M_2\succeq 0$ lies in $[1.88\times 10^{-9}, 1.98\times 10^{-8}]$.
- **Statement 3 (`attack_s3_quartic.py`).**
  - Built $G$ directly from Tura et al. (2018) Eq. (105) in the 16-dimensional 4-qubit basis in
    exact SymPy arithmetic (without using the node's $B_k$ formula).
  - Exact 1-qubit marginal $= I/2$ (Bloch vector $(0,0,0)$), trace $= 1$. Exact 3-qubit marginal is
    PSD (rank 4/4) and PPT (rank 6/6 on $1|2$).
  - Exact PSD and ranks verified across **all 16** partial-transpose subsets of $\{0,1,2,3\}$:
    ranks $\{0: 5,\, 1: 7,\, 2: 8,\, 3: 7,\, 4: 5\}$.
  - Kernels of $G^{T_1}$ (on $\operatorname{Sym}^1\otimes\operatorname{Sym}^3$) and $G^{T_{12}}$
    (on $\operatorname{Sym}^2\otimes\operatorname{Sym}^2$) derived directly in 16D match the node's
    $p_1 = u - 3/7 + (\sqrt{105}/21)t^3$ and $p_2 = 1 - 3u + u^2$ identically.
  - Exact elimination: $\operatorname{rem}(3(7u-3)^2 - 35u^3, u^2 - 3u + 1) = 35u - 15$,
    $p_2(3/7) = -5/49$, $f(\text{south pole}) = 1$.
  - Exact $5\times 5$ symbol $F_4$ of $f = (|p_1|^2 + p_2^2)/(1+u)^4$ matches homogeneous spinor
    evaluation to $8.88\times 10^{-16}$, with $\operatorname{Tr}(F_4 G) = 0$.
  - $\min_{S^2} f = 8.643856\times 10^{-5}$ (polished from 50k grid $8.999888\times 10^{-5}$);
    degree-4 all-cuts PPT SDP at $\mathbf r = 0$ gives $-1.99\times 10^{-9}$ (zero); 50k-grid LP
    upper bound on $R_f(0)$ is $5.167414\times 10^{-4}$; bonus degree-6 all-cuts PPT SDP lifts the
    lower bound from $0$ to $5.110445\times 10^{-4}$.
- **Author's checker.** Reran `bin/light -- .venv/bin/python -I test/rebit/rb-beyond/check_rb_beyond.py`
  (and `--json` diffed against `runs/rebit/rb-beyond/check.json`): every number reproduced bit for
  bit (only `"head"` differed), and `runs/rebit/rb-beyond/check.json` was not modified.
- **Local literature verified directly.** Horodecki et al. (1996) Theorem 3 + remark; Eckert et al.
  (2002) Theorem 6.2; Tura et al. (2018) Example E.1 Eq. (105); Blekherman–Smith–Velasco Theorem
  1.1 and Remarks 4.6–4.7; Scheiderer (2000) Proposition 6.1 and Theorem 6.2; Scheiderer (2006)
  Corollary 3.4; Scheiderer (2009) Remark 1.1.2(1); Scheiderer (2016) *Spectrahedral shadows*
  Corollary 4.24; Laraki–Lasserre (2008) Assumption 3.1, Theorem 3.2(a) and Corollary 3.3;
  Tóth–Moroder–Gühne Observation 1; internal nodes `[rb-toeplitz]`, `[fd-fock]`, `[rf-ratio]`,
  `[rb-bosons]`.
