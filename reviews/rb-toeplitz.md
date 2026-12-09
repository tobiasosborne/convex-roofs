VERDICT: ACCEPT

# Review of rb-toeplitz — round 1

Reviewer: Gemini 4 Neon (High)
Target: `nodes/rb-toeplitz.md` (author: Astra), `test/rebit/rb-toeplitz/check_rb_toeplitz.py`, `runs/rebit/rb-toeplitz/check.json`

Every core theorem, proof step, algebraic convention, constant, rate bound, and citation in `nodes/rb-toeplitz.md` is mathematically sound and independently verified. No blockers or major proof gaps remain; the findings below are minor fixes and nits that can be applied cleanly without a second review round (note especially Finding 1, a mandatory one-word fix to Statement 1, and Finding 2, a dictionary symbol clash).

## Blockers

None.

## Major issues

None.

## Findings (minor issues and nits)

1. **[minor] Statement 1, line 28 — missing "nonnegative" in the zero-count sentence.**
   - *What is wrong:* The first sentence of Statement 1 quantifies over *any* real trigonometric polynomial $t$ of degree at most $k$ (with $t \ge 0$ on one side of the equivalence). The second sentence then states: "A nonzero $t$ has at most $k$ distinct circle zeros." Taken literally, this is false: for every $k \ge 1$, $t(\theta) = \cos(k\theta)$ has degree $k$, is nonzero, and has $2k$ distinct circle zeros ($\theta_j = (2j+1)\pi/(2k)$, $j = 0, \dots, 2k-1$). The QED step proves the bound only for a nonzero *nonnegative* $t$, via its square-root factor $q$.
   - *Fix:* Change the second sentence to: "A nonzero **nonnegative** $t$ has at most $k$ distinct circle zeros."

2. **[minor] Hypothesis `[H3]` (line 325), Statement 5 (lines 344, 349), Proof 5 (lines 405, 450, 454), and "Proposed dictionary entries" (lines 501–507) — dictionary symbol clash (`\omega`) and redundant proposals.**
   - *What is wrong:* `[H3]` defines $\omega = \max f - \min f$. In `dictionary.tex`, oscillation is already defined as $\operatorname{osc} f = \max f - \min f$ (line 56), $\omega$ is reserved for the harmonic frequency (line 330), and the binding clash table (line 395) explicitly states "$\omega$ is a frequency" (`CLAUDE.md` rule 3). In addition, "Proposed dictionary entries" (lines 501–507) re-proposes $m$, $c_\ell$, $\widehat f_\ell$, $\mathbb T_k(c)$, $R_f(m)$, and $y(u)$, all of which are already present in `dictionary.tex` § "The rebit" (lines 348–380); note also that `dictionary.tex` calls $c_\ell$ "Fourier coefficients of a measure" rather than "moments".
   - *Fix:* Replace $\omega$ throughout `[H3]` and Statement 5 by $\operatorname{osc} f$. Trim "Proposed dictionary entries" to genuinely new entries only (e.g., $L_c(f)$ and $D$, if desired globally), cite `dictionary.tex` § "The rebit" in `depends:`, and mention once in `[H1]` that $c_\ell$ are the Fourier coefficients (moments) of $\mu$.

3. **[minor] Statements 1 & 2 (lines 28, 79) and Statement 5 table Rows 2 & 4 (lines 336, 338) — unquantified $k$ and edge-case omissions in the table.**
   - *What is wrong:*
     - Statements 1 and 2 do not cite `[H2]` and do not quantify $k$ (both statements and proofs work for any integer $k \ge 0$).
     - In Statement 5, Row 4 allows "At most $n \ge 1$ atoms with free positions" under `[H3]` ($r_0 = |m| < 1$), and its Value column describes $n \ge 3$ and $n = 2$ without noting that $n = 1$ is infeasible whenever $|m| < 1$.
     - In Statement 5, Row 2's Value column reads "Infimum $R_f(m)$. An affine cost attains it." without noting in the table itself that a nonaffine cost does *not* attain the infimum (proved in Step ⟨1⟩3 and Statement 4).
   - *Fix:* Add "for an integer $k \ge 0$" to Statements 1 and 2; add "$n = 1$ is infeasible for $|m| < 1$" to Row 4; add "not attained for nonaffine costs" to Row 2.

4. **[minor] Statement 5 (lines 329–353) and Proof 5 Step ⟨1⟩6 / QED (lines 462–485) — Step ⟨1⟩6 proves sharpness claims not stated in Statement 5 and omitted from QED.**
   - *What is wrong:* Step ⟨1⟩6 proves two exact formulas for $f(\theta) = \cos^2\theta$ at $m = 0$ — $V_G = \sin^2(\pi/G)$ for $G = 4j+2$ and $U_M = \frac12(1 - \cos(\pi/(\lfloor M/2\rfloor + 2)))$ — establishing sharpness of both inverse-square rates. Statement 5 calls both rates "analytic upper bounds" without stating sharpness, and the QED step (line 481) does not cite Step ⟨1⟩6.
   - *Fix:* Add one sentence to Statement 5 stating that both $O(M^{-2})$ and $O(G^{-2})$ orders are sharp for $f(\theta) = \cos^2\theta$ at $m = 0$, and cite Step ⟨1⟩6 in the QED step (or move Step ⟨1⟩6 into a remark/example after the proof).

5. **[minor] Proof 2 Step ⟨1⟩2 (lines 103–128) and Proof 5 Steps ⟨1⟩1, ⟨1⟩2, ⟨1⟩5 (lines 357–382, 384–409, 433–460) — missing level-2 `Q.E.D.` steps and implicit cone convexity.**
   - *What is wrong:* Each of these four composite steps opens level-2 child steps (`⟨2⟩1`, `⟨2⟩2`) without a `::: pf` block or a closing `::: {.step .qed}` (`⟨2⟩Q.E.D.`), departing slightly from the house format (`print/FORMAT.md`, lines 121–135; `print/test/fixtures/native/fixture.md`, lines 42–63). In Proof 2 Step ⟨1⟩2, convexity of the cone $K$ is claimed in the step header while Steps ⟨2⟩1–⟨2⟩2 prove compactness of $B$ and closedness of $K$, leaving the one-line check that $s_1 b_1 + s_2 b_2 \in K$ (from convexity of $B$) implicit.
   - *Fix:* Add a brief `::: {.step .qed}` to each of the four level-2 subproofs, and include the one-line check of convexity of $K$ in Proof 2 Step ⟨1⟩2.

6. **[minor] Proof 5 Step ⟨1⟩5, ⟨2⟩2 (line 456) — "ensemble" vs "probability measure" for general $C^2$ costs.**
   - *What is wrong:* Line 456 states: "This construction rounds and corrects any ensemble. Taking the infimum over its initial cost gives the grid estimate for any twice continuously differentiable periodic $f$." In `dictionary.tex` (line 86), an *ensemble* means a finitely supported measure, whereas $R_f(m)$ is defined over all probability measures (for non-polynomial $f$, equivalence with finite ensembles is in `[rf-duality]{.node}`, which is not cited here).
   - *Fix:* Say "any probability measure" (the linear-interpolation pushforward of Step ⟨2⟩1 applies verbatim to any probability measure $\mu$ on the circle).

7. **[nit] Statement 1 Step ⟨1⟩2 (line 51) — reality of $C$.**
   - *What is wrong:* States that $t(\theta_0+u)$ has leading term $Cu^s$ with real $C \ne 0$, without explicitly writing why $C$ is real.
   - *Fix:* Add "(real since $C = \lim_{u\to0} t(\theta_0+u)/u^s$ and $t$ is real)".

8. **[nit] Statement 2 Step ⟨2⟩1 (line 113) — "one fewer positive weight".**
   - *What is wrong:* If $t = \min_{\alpha_i>0} p_i/\alpha_i$ is attained at more than one index, more than one weight drops to zero.
   - *Fix:* Write "at least one fewer positive weight".

9. **[nit] Statement 3 (line 162), Statement 4 (line 245), Proof 4 Step ⟨1⟩2 (line 268), and draft markers (lines 4–5, 331).**
   - *Details:*
     - Statement 3 (line 162): write "Hermitian $D \succeq 0$" explicitly (even though $v^*Dv \ge 0$ for all complex $v$ implies $D = D^*$).
     - Statement 4 (line 245): "no optimal measure at an interior mean has a density" — this actually holds throughout the closed disc (at $|m|=1$ only the point mass is feasible anyway).
     - Proof 4 Step ⟨1⟩2 (line 268): "Statement 2, step ⟨2⟩1" is clearer as "Statement 2, step ⟨1⟩2, ⟨2⟩1".
     - `depends:` (line 6) vs `dag.md`: `rb-toeplitz` proves duality self-containedly and only cites `[rf-duality]{.node}` in a comparison remark (line 235); align `depends:` and `dag.md` once accepted, and remove the draft notice "All statements in this node are **not yet reviewed**." (line 331).

10. **[nit] "Closest prior results" (line 487) and numerical check coverage.**
    - *Details:* Every citation to Sanyal–Sottile–Sturmfels (*Orbitopes*, Theorem 5.2, eqs. (5.2) and (5.4), Corollaries 5.3 and 5.4) matches `refs/sanyal-2011-orbitopes-0911.5436/paper.txt` accurately. Naming *Pisarenko's method* (for Statement 4's kernel atom recovery) and the *Fejér–Korovkin kernel* (for Statement 5's extremal density $K_M$) once in passing — without citing unread sources — would help readers look up those classical constructions. Also note that `test/rebit/rb-toeplitz/check_rb_toeplitz.py` solves the primal SDP via SCS and checks the $\cos^2\theta$ density eigenvalue formula, but does not directly solve the matrix dual SDP of Statement 3 or the degree-$M$ density SDP of Statement 5 for $r_0 > 0$; both were verified independently in this review.

## The two standards

- **Elementary and self-contained:** Passes with distinction. No undefined advanced notion is used: positive semidefiniteness ($\succeq 0, \succ 0$) and semidefinite programmes are defined on the spot; Vandermonde independence is written via the explicit product determinant; angular length replaces Lebesgue measure; Fejér–Riesz and Carathéodory–Toeplitz are proved from scratch using only polynomial factorisation, Carathéodory weight reduction, and nearest-point separation in $\mathbb R^{2k+1}$, and named once in passing in "Closest prior results". Concrete small examples ($\cos^2\theta$ at $m=0$, the $k=2$ disc slice, $\cos 3\theta$, $\cos 4\theta$, and $1-n_y^2$ on the Bloch sphere) anchor every statement.
- **From the Book (Is this the natural form?):** Yes — the five-statement progression is remarkably clean and close to inevitable. Two highlights deserve mention: (i) proving both classical circle lemmas completely elementarily without functional analysis (no weak-* compactness or Riesz representation), and (ii) using the single extremal density $K_M$ (Fejér–Korovkin) in Statement 5 to establish simultaneously the exact feasibility disc $\lambda_M = \cos(\pi/(M+2))$, the quantitative $O(M^{-2})$ smearing bound with exact mean restoration, and the elementary deconvolution proof that $\mathbb T_k(c) \succ 0$ is realised by a polynomial (hence $L^2$) density.
  - One structural improvement worth considering if the node is ever polished for the paper: Statement 5 Step ⟨1⟩4 (the 5-line rank-reduction proving that the minimum number of atoms representing a feasible list $c$ equals $\operatorname{rank}\mathbb T_k(c)$) belongs naturally inside Statement 4 right beside the singular uniqueness result, leaving Statement 5 purely focused on the table of five restricted programmes and their rates. Keeping Statement 3's short self-contained duality proof (rather than importing `[rf-duality]{.node}`) is the right choice for the rebit paper.

## Checked

1. **Line-by-line proof verification** of all five statements, including:
   - Statement 1: degree stripping, reciprocal pairing $p(w) = w^{2d}\overline{p(1/\bar w)}$, circle-root even-multiplicity expansion $t(\theta_0+u) = Cu^s + O(u^{s+1})$, complementary factor $Q^\sharp(w) = w^d\overline{Q(1/\bar w)}$, and sign-changing counterexample $\cos(k\theta)$ to the literal second sentence.
   - Statement 2: index convention $[\mathbb T_k(c)]_{jl} = c_{l-j}$ and $L_c(|v|^2) = v^*\mathbb T_k(c)v$, compactness of $B$ via Carathéodory reduction in $\mathbb R^{2k+1}$, closedness of $K$ including $c_0 = 0$, nearest-point separation giving $h(y) = (x-c)\cdot y \ge 0$ on $K$ and $h(c) = -\|x-c\|^2 < 0$.
   - Statement 3: primal attainment, boundary singleton $\int |w-m|^2 d\mu = 1 - |m|^2 = 0$, dual diagonal-sum convention $\sum_{j=0}^{k-\ell} D_{j+\ell,j} = \widehat{(f-y)}_\ell$ with $u(w) = (1,\bar w,\dots,\bar w^k)^T$ and $\mathbb T_k(c) = \int uu^* d\mu$, interior supporting plane, and explicit boundary witness $y(e^{i(\theta_0+t)}) = f(\theta_0) + f'(\theta_0)\sin t - \frac{\pi^2}{4} B_0(1-\cos t)$.
   - Statement 4: complementary slackness $\mathbb T_k(c^*)q = 0$, minimal monic kernel polynomial $h$, invertibility of the two $r \times r$ linear systems $\sum_{j=0}^{r-1} c_{j-l}h_j = -c_{r-l}$ and $\sum_{i=1}^r p_i w_i^\ell = c_\ell$, $\cos 3\theta$ open-triangle gap, and $\cos 4\theta$ family $c_2 = i(4p-1)$.
   - Statement 5: tridiagonal spectrum $\lambda_M = \cos(\pi/(M+2))$, smearing bound $0 \le 1-\kappa_\ell \le \ell^2(1-\lambda_M)$, mixing weight $\eta = r_0(1-\lambda_M)/[\lambda_M(1-r_0)]$, $L^2$-density deconvolution, Carathéodory–Fejér subtraction $T - t u(1)u(1)^*$, Taylor interpolation error $\|g''\|_\infty h^2/8$ and inscribed-disc mean correction for regular and irregular grids ($h < \pi$), and both exact sharp formulas for $\cos^2\theta$ at $m=0$.
2. **Citations** verified locally against `refs/sanyal-2011-orbitopes-0911.5436/paper.txt` (lines 961–1065: Theorem 5.2, eq. (5.2), Corollary 5.3, eq. (5.4), Corollary 5.4).
3. **Existing check script re-run** (redirecting output to `scratch/rb-toeplitz-review/rerun_check.json` so `runs/` was untouched):
   - Command: `bin/light -- .venv/bin/python scratch/rb-toeplitz-review/rerun_existing.py`
   - Result: passed; `code_sha256` and all summary values match `runs/rebit/rb-toeplitz/check.json` identically (`max_abs_lp_sdp = 3.3797121186118773e-06`, `max_lp_mean_or_mass_residual = 1.4597212327771558e-12`, `planted_atom_error = 1.140073385253264e-12`, all 24 random cases optimal), and all figures quoted in the node's Check block match `check.json`.
4. **Independent adversarial code** (`scratch/rb-toeplitz-review/attack_rb_toeplitz.py`, importing nothing from `src/`, using Clarabel for SDPs and HiGHS for LPs):
   - Command: `bin/light -- .venv/bin/python scratch/rb-toeplitz-review/attack_rb_toeplitz.py`
   - Tested: Fejér–Riesz root factorisation on constants, padded zero highest harmonics, repeated circle roots (orders 2, 4, 6) and off-circle repeated roots; $\cos(k\theta)$ counterexample ($2k$ circle zeros); both primal Toeplitz SDP and matrix dual SDP of Statement 3 directly in Clarabel for $k = 1$, $k = 2$ (vs closed form), boundary $|m| = 1$ (plus explicit Step ⟨1⟩4 witness), $\widehat f_k = 0$, repeated circle root $f = |(w-1)^2(w+1)|^2$ at $m = 0$ (verifying rank 2 and simple roots $\pm 1$ for $h$), and 25 random instances across $k = 2,\dots,6$ (max $|\text{primal} - \text{dual}| = 9.94 \times 10^{-8}$, max $|\operatorname{Tr}(TD)| = 9.95 \times 10^{-8}$); Statement 5 degree-$M$ density SDP directly in Clarabel ($M = 0,\dots,12$ matching closed formula for $\cos^2\theta$ to $< 10^{-9}$; feasibility radius $\lambda_M$ for $M = 1,2,3,5,8$; quantitative upper bound across random costs and $r_0 \in \{0, 0.4, 0.75\}$ with max $\text{err}/\text{bound} = 0.7668$); Step ⟨1⟩4 rank reduction ($k+1$ atoms for random $\mathbb T_k \succ 0$, $k = 1,\dots,5$); regular grids, irregular grids ($h < \pi$), and non-polynomial $C^2$ cost $e^{\cos\theta}$; asymmetric interior point of the $\cos 3\theta$ triangle (two-atom min $-0.568 > -1$). All checks passed.
