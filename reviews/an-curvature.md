# Review of an-curvature — round 1
Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5)
Verdict: ACCEPT

**The draft is complete.** All three statements are fully proved. Of the two items under "Unfinished", (a) is a proofread, done here
(step ⟨1⟩2 is right; "In words" needs one sentence corrected), and (b) is a conjecture the node never claims. I re-derived every step
and found no false statement and no gap in a proof. What is missing is the circle paragraph, supplied below.
Apply M1–M4 before the status changes. M5 is recommended; M6 is optional.

## The points the task asked to attack

1. **Test forms and the counting.** Both right. They are two separate arguments. The forms `Y_D` give (ii) and (iii): on a ray
   `(r+1)Y_D(P) = Tr(D²P)` is linear, so the pairing with `C_μ` sees only `ρ`. The count gives (iv): `r² − 1` numbers in `[0,1]` with
   sum `r − 1`; the first `r − 2` take at most `r − 2`, so the remaining `r² − r + 1` share at least 1.
2. **Is `r² − r + 1` needed?** Not for `r = 3`, where the node proves the sharp `r + 1 = 4`. For `r = 2` the two numbers agree
   (both 3). For `r ≥ 4` it is open, and the node says so. The bound (iv) is never attained for `r ≥ 3` (proof checked). My evidence
   agrees that `r² − r + 1` is an artefact of the count (M5 and "Checked").
3. **Sharpness.** The claims are right as worded: `1/(r+1)` is attained at `I/r` by the uniform law, for `λ_1` and `λ_2` in every rank
   `r ≥ 3`. The count `r − 1` is sharp too, which the node does not say (M3): the eigenvector ensemble has covariance of rank `r − 1`.
4. **Rank-deficient, degenerate, `I/r`.** H1 puts `ρ` at full rank on `V`, so for a deficient state everything is read on its support
   with `r` its rank. The smoothed roof with `ν` on a larger space is `+∞` there (`an-fieldfit`, 1(iv)). No step needs distinct eigenvalues.
5. **`r = 2` by hand.** Two poles at `I/2`: eigenvalues `1/2, 0, 0`. Uniform: `1/6` three times. The trace is `2 det ρ`, so
   `λ_1 ≥ (2/3) det ρ`, and the five-ray law attains it at every `ρ` (mean, variances and mixed moments redone by hand).
6. **Space and inner product.** Trace-zero Hermitian matrices on `V` with `Tr(XY)`, the same as in `an-fieldfit` and the dictionary.
   Step ⟨1⟩6 passes to all complex matrices and accounts for the extra zero eigenvalue on `I`.
7. **Roof or smoothed roof?** Both, by separate proofs. Statement 2 is about the smoothed roof at fixed `τ` and `ρ`; Statement 3 proves
   directly that the roof is affine on a set of dimension at least `r − 1`. What does **not** follow from either is that the
   small-curvature directions of the one tend to the flat directions of the other, which two sentences suggest (M3).
   It is true along subsequences; a proof is offered in M6.
8. **The circle.** Missing; supplied (M2). The constants improve to `det ρ` and `λ_min/2`, and equality holds at every mean.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

Every replacement below was applied to a scratch copy, where each old text occurs exactly once, and the result compiles without
errors. A long old text is abbreviated by `[...]`; the script `scratch/review-an-curvature/edits.py` holds it in full.

- **M1.** `an-fieldfit` is accepted, so its result is no longer conditional. The head, the "Unfinished" paragraph, H2 and one proof
  step change. No other sentence calls that node a draft (the "drafted plan" in "Closest prior results" is `plan/`). The title is loose:
  an ensemble *can* be perfectly narrow in `r² − r` directions.
- **M2.** The paragraph "On the circle" is missing.
- **M3.** The count `r − 1` is sharp, and the node should say so. "The trace at positive temperature of the flat directions" claims
  more than is proved. "The curvature in a direction is `τ` divided by the width" holds only along eigenvectors of the covariance.
- **M4.** `D²R_τ ≥ τ/(1 − Tr ρ²)` follows in one line from Statement 1(i), since the largest eigenvalue is at most the trace. This
  settles the proposal left "unchecked" in the `dag.md` row of `an-fieldfit`: it is true.
- **M5.** The conjecture is a statement about `I/r` alone, and step ⟨1⟩3 has a proof without coordinates. The text below proves both.
- **M7.** The probe `scratch/an-curvature/probe_testform.py`, cited under "Unfinished", is not on this machine, so its result could
  not be checked. The citation goes with M1. My `testforms.py` does the same job; copy it to `test/an-curvature/` if the node is to
  cite such evidence.

### Replacement texts

**M1 (title).** Replace

```tex
{No ensemble is narrow in many directions; the smoothed roof is nearly flat in $r-1$}{draft}
```

by

```tex
{Every ensemble is wide in at least $r-1$ directions; the smoothed roof has $r-1$ small curvatures}{accepted}
```

**M1 (depends on).** Replace

```tex
revision): convexity of the roof and an optimal finite ensemble; the second-derivative formula of \texttt{an-fieldfit} (a draft), used only as Hypothesis~H2}
```

by

```tex
revision) and Statement~3(a): convexity of the roof, an optimal finite ensemble, contact sets;
  \texttt{an-fieldfit}, Statement~2 (the second derivative of the smoothed roof), its paragraph ``One fact about $\nu$'' and its
  one-qubit paragraph; for ``On the circle'': \texttt{rb-analysis}, Statements~1 and~2}
```

**M1 (Unfinished paragraph).** Delete the whole paragraph `\paragraph{Unfinished.}` … `is not a proof.`

**M1 (H2).** Replace

```tex
\hyp{H2}{(Used only in Statement~2.) $f$ is a real continuous cost, $\tau>0$, and the conclusion of
\texttt{an-fieldfit}, Statement~2, holds: $\roof_\tau$ is twice differentiable at $\rho$ with
$D^2\roof_\tau(\rho)=\tau\,C_{p_\tau\nu}^{-1}$ on traceless directions, for a law $p_\tau\nu\in\mathcal M(\rho)$.
\texttt{an-fieldfit} is a draft; until it is accepted Statement~2 is conditional on it.}
```

by

```tex
\hyp{H2}{(Used only in Statement~2.) $f$ is a real continuous cost and $\tau>0$. By \texttt{an-fieldfit},
Statement~2, $\roof_\tau$ is then twice differentiable at $\rho$ with $D^2\roof_\tau(\rho)=\tau\,C_{p_\tau\nu}^{-1}$ on
traceless directions, where $p_\tau\nu\in\mathcal M(\rho)$ is the fitted Gibbs law and $C_{p_\tau\nu}$ is positive definite.}
```

**M1 (Statement 2, proof, step 1).** Replace

```tex
\pf By H2 the eigenvalues
```

by

```tex
\pf By \texttt{an-fieldfit}, Statement~2 (H2), the eigenvalues
```

**M3 (opening).** Replace

```tex
It reads this through the second derivative of the smoothed roof: at
temperature $\tau$ the smoothed roof has at least $r-1$ small curvatures, the trace at positive
temperature of the $r-1$ flat directions of the roof itself.
```

by

```tex
The count $r-1$ cannot be raised: the ensemble of
the eigenvectors of $\rho$ has $r$ rays, so its covariance has rank $r-1$ and it is perfectly narrow in the other $r^2-r$
directions. The second derivative of the smoothed roof turns widths into curvatures: at temperature $\tau$ at least $r-1$
curvatures of the smoothed roof are of order $\tau$. The roof itself is exactly flat in at least $r-1$ directions
(Statement~3, proved separately).
```

**M4 (Statement 2, lower bound).** Replace

```tex
In every direction $D^2\roof_\tau(\rho)\ge\tau V_\rho^{-1}\ge2\tau$.
```

by

```tex
In every direction $D^2\roof_\tau(\rho)\ge\tau V_\rho^{-1}\ge2\tau$, and also
$D^2\roof_\tau(\rho)\ge\tau/(1-\Tr\rho^2)$, which is the better bound near a pure state.
```

**M4 (its proof).** Replace

```tex
$\Var_\rho(X)\le\tfrac14(x_{\max}-x_{\rm low})^2\le\tfrac12$.
```

by

```tex
$\Var_\rho(X)\le\tfrac14(x_{\max}-x_{\rm low})^2\le\tfrac12$. Finally the largest eigenvalue of $C\ge0$ is at most
its trace, which is $1-\Tr\rho^2$ by Statement~1(i).
```

**M5 (open paragraph).** Replace

```tex
test form as in (ii) that vanishes on $r-2$ directions that do not commute.
```

by

```tex
test form that vanishes on $r-2$ directions that do not commute.

\emph{Only $I/r$ matters.} Call a form $Y\ge0$ of trace $1$ on traceless matrices a \emph{test form} if, for some Hermitian
$G$, $Y(P-I/r)=\Tr(GP)$ at every ray $P$; each $Y_D$ is one. For a test form and any $\mu\in\mathcal M(\rho)$,
$\int Y(P-\rho)\,\dd\mu=\Tr(G\rho)-Y(\rho-I/r)$. Call this $\kappa(\rho)$. It is concave in $\rho$, nonnegative at every
state (the left side is), and equal to $1/(r(r+1))$ at $I/r$ (take $\mu=\nu$). Since
$\rho=r\lambda_{\min}\,I/r+(1-r\lambda_{\min})\sigma$ with $\sigma$ a state (if $r\lambda_{\min}<1$),
$\kappa(\rho)\ge\lambda_{\min}/(r+1)$. So, as in step $\langle1\rangle4$, the conjecture holds in rank $r$ at every $\rho$ if
every $U$ of dimension $r-2$ has a test form vanishing on it. Conversely, if it holds at $I/r$, such forms exist. For
$\{C_\mu:\mu\in\mathcal M(I/r)\}$ and the set of forms $Y\ge0$ of trace $1$ that vanish on $U$ are compact and convex, and the
pairing $\int Y(P-I/r)\,\dd\mu$ is linear in each, so its least maximum over $Y$ equals its greatest minimum over $\mu$ (von
Neumann's minimax theorem). The first is the least largest variance orthogonal to $U$, at least $1/(r(r+1))$ by
assumption. So some $Y$ has $\int Y(P-I/r)\,\dd\mu\ge1/(r(r+1))$ for all $\mu\in\mathcal M(I/r)$, with equality at $\nu$. Then $\nu$ is optimal
for the cost $Y(P-I/r)$ and is carried by the contact set of a witness (\texttt{rf-duality}, Statement~3(a)). That set is
closed and $\nu$ charges every open set, so it contains every ray, and $Y$ is a test form.
```

**M3 (In words).** Replace

```tex
in at least $r-1$ directions (Statement~1), and the curvature in a direction is $\tau$ divided
by the width there.
```

by

```tex
in at least $r-1$ directions (Statement~1), and along an eigenvector of its covariance the curvature is $\tau$ divided
by the variance there.
```

**M3 (In words, end).** Replace

```tex
the order $\tau/\lambda_{\min}$ near the boundary is attained already for $f=0$.
```

by

```tex
the order $\tau/\lambda_{\min}$ near the boundary is attained already for $f=0$. These are bounds at a fixed state: they
are not uniform as $\lambda_{\min}\to0$, and they say how many curvatures are small, not that the directions in which they are small
converge to those of Statement~3.
```

**M2 (On the circle, before Check).** Replace

```tex
\paragraph{Check.} The script
```

by

```tex
\paragraph{On the circle.}
For a rebit (dictionary, ``The rebit'') the rays are the points $e^{\ii\theta}$ of the circle, a state is its mean $m=c_1$,
$\abs m<1$, with $\lambda_{\min}=\tfrac12(1-\abs m)$ and $\det\rho=\tfrac14(1-\abs m^2)$, and there are two directions, $Z/\sqrt2$ and
$X/\sqrt2$. The rebit is not an instance of H1, since only real rays are allowed, but Statement~1(i) holds with the same proof. For a law
with second coefficient $c_2$ the covariance $C_\mu$ in these directions has the two eigenvalues
\[
  \tfrac14\big(1-\abs m^2\pm\abs{c_2-m^2}\big),\qquad\text{so}\qquad
  \lambda_1^\downarrow(C_\mu)\ge\tfrac14(1-\abs m^2)=\det\rho\ge\tfrac12\lambda_{\min}.
\]
(The covariance of $(\cos\theta,\sin\theta)$ has trace $1-\abs m^2$, and the difference of its eigenvalues is the modulus of
$\E(e^{\ii\theta}-m)^2=c_2-m^2$; a unit direction halves it.) The first inequality is an equality exactly when $c_2=m^2$, and
every $m$ has such a law: the density $(1-\abs m^2)/\abs{1-\bar me^{\ii\theta}}^2$ against $\dd\theta/2\pi$, whose coefficients are
$c_\ell=m^\ell$ for $\ell\ge0$. The second is an equality only at $m=0$. The constants $\det\rho$ and $\tfrac12\lambda_{\min}$ replace the
$\tfrac23\det\rho$ and $\tfrac13\lambda_{\min}$ of Statement~1(v), because the same total variance $1-\Tr\rho^2=2\det\rho$ is shared by two
directions and not three. A law on two points has $\abs{c_2-m^2}=1-\abs m^2$: all its variance lies along the chord and none across it.

For the smoothed roof, \texttt{rb-analysis}, Statement~2, gives in the coordinate $m$ the two curvatures
$2\tau/(1-\abs m^2\pm\abs{c_2-m^2})$, with $c_2$ the second coefficient of the fitted law $p_\tau$. So one of them is at most
$2\tau/(1-\abs m^2)$, for every cost. Per unit of $\Tr\Delta^2$, as in Statement~2, both numbers double, and the bound reads
$\tau/\det\rho\le2\tau/\lambda_{\min}$. At $f=0$ and $m\ne0$ the smaller curvature is the one across $m$, equal to $\tau k/\abs m$ in the coordinate
$m$, with $I_1(k)/I_0(k)=\abs m$; since $k\approx1/(4\lambda_{\min})$ at the rim (\texttt{an-fieldfit}, ``On the circle''), it is
$\approx\tau/(2\lambda_{\min})$ per unit of $\Tr\Delta^2$, so the order $\tau/\lambda_{\min}$ is attained here too. Statement~3 becomes: through every
interior $m$ passes a chord, or a polygon, on which the roof is affine, and where the roof has a second-order expansion its smaller
curvature is zero (\texttt{rb-analysis}, Statement~1).

\paragraph{Check.} The script
```

**M3 (last remark).** Replace

```tex
$C$ wide in $r-1$ directions'' is the right shape: the positive-temperature
form of the $r-1$ flat directions of Statement~3.
```

by

```tex
$C$ wide in $r-1$ directions'' is the right shape, the
counterpart at positive temperature of the count $r-1$ in Statement~3.
```

**M5 (last remark).** Replace

```tex
on any $r-2$ given
directions.
```

by

```tex
on any $r-2$ given
directions; the concavity argument in the paragraph on $r\ge4$ then does all of $\langle1\rangle3$ without coordinates.
```
## M6 (optional). A fourth statement: the wide directions become the flat ones

This is what the opening of the draft suggests. I wrote it, so nobody else has checked it: **do not add it without a second reader.**
Place it before "In words"; the last sentence that M3 adds to "In words" must then be dropped.

```tex
\begin{statement}[4. The wide directions become flat directions]
Under H1, with $f$ a real continuous cost, let $\tau_n\downarrow0$ and let $\mu_n=p_{\tau_n}\nu$ be the fitted laws at $\rho$.
A subsequence of $\mu_n$ converges to an optimal law $\mu_*$, and along a further subsequence $r-1$ orthonormal eigenvectors of
$C_{\mu_n}$ for its $r-1$ largest eigenvalues converge. Their limits are directions of the hull $K_*$ of the rays that carry
$\mu_*$, a convex set with $\rho$ in its relative interior on which $\roof_f$ is affine.
\end{statement}
\begin{proof}
\step{1}{1} $\roof_\tau(\rho)\to\roof_f(\rho)$ as $\tau\downarrow0$.
\pf Take an optimal ensemble $\sum_ip_iP_i$ of $\rho$ and let $\mu^h$ be the mixture, with weights $p_i$, of $\nu$ conditioned on the
rays within distance $h$ of $P_i$. As $h\to0$ its mean $\rho_h$ tends to $\rho$ and its cost to $\roof_f(\rho)$. For fixed
$0<\varepsilon<1$ the matrix $\sigma_h=(\rho-(1-\varepsilon)\rho_h)/\varepsilon$ tends to $\rho$, so it is a state of full rank for small $h$, and
some law $\mu'$ of mean $\sigma_h$ has a bounded density (\texttt{an-fieldfit}, Statement~1(ii)). The law
$(1-\varepsilon)\mu^h+\varepsilon\mu'$ has mean $\rho$ and a bounded density, so
$\limsup_{\tau\downarrow0}\roof_\tau(\rho)\le(1-\varepsilon)\int f\,\dd\mu^h+\varepsilon\max f$. Let $h\to0$, then $\varepsilon\to0$. On the other
side $\roof_\tau\ge\roof_f$.
\step{1}{2} Limits of $\mu_n$ are optimal.
\pf Laws on a compact set have convergent subsequences; mean and cost pass to the limit. The cost of $\mu_n$ is at most
$\roof_{\tau_n}(\rho)$, since the relative entropy is nonnegative. Use $\langle1\rangle1$.
\step{1}{3} The directions.
\pf $C_{\mu_n}\to C_{\mu_*}$, since its entries are averages of continuous functions. A further subsequence of the $r-1$
eigenvectors converges, to orthonormal eigenvectors of $C_{\mu_*}$ with eigenvalues at least $\lambda_{\min}/(r^2-r+1)>0$
(Statement~1(iv)). The kernel of $C_{\mu_*}$ consists of the $X$ with $\Tr(X(P-\rho))=0$ at every $P$ in the support of $\mu_*$, so
these eigenvectors lie in the span of the matrices $P-\rho$.
\step{1}{4} $K_*$.
\pf The support lies in the contact set of an optimal witness, which is closed, and the roof is affine on its hull
(\texttt{rf-duality}, Statement~3(a),(b)). If $\rho$ were not in the relative interior of $K_*$, a linear function would be nonnegative on
$K_*-\rho$ and not identically zero there; its $\mu_*$-mean is zero, so it would vanish on the support, a contradiction.
\qedstep{1} \pf Steps $\langle1\rangle1$--$\langle1\rangle4$.
\end{proof}
```
## The two standards

**Elementary.** Nothing is used without being defined except the min-max principle for eigenvalues, which is linear algebra. M5 uses
von Neumann's minimax theorem, named there; it serves only the converse half of the reduction.

**From the Book.** Statement 1(ii) is the heart, and its natural form is the one in M5: a form that is affine on rays has the same
average for every ensemble, that average is concave in `ρ`, and so everything is decided at `I/r`. This replaces the eigenbasis
computation of ⟨1⟩3 by three lines. If the conjecture is proved, (iii) and (iv) merge into one line and steps ⟨1⟩6–⟨1⟩9 go. Statement 3,
step ⟨1⟩3, is also shorter by citation: the rays of an optimal ensemble lie in the contact set of an optimal witness, and the roof is
affine on its hull (`rf-duality`, Statement 3(a),(b)). The direct proof in the node is right and can stay.

**A route to the conjecture (numerical, not a proof).** Failure at `I/r` would give a Hermitian `T` on `Sym²V` with partial trace zero
for which `X ↦ Tr(T X⊗X)` is positive definite on a space of codimension `r − 2` in the trace-zero matrices. That is impossible if some
orthonormal basis makes `M_ij = ⟨e_i e_j|T|e_i e_j⟩` negative semidefinite, because the diagonal trace-zero matrices, of dimension
`r − 1`, would meet that space. A numerical search found such a basis for every `T` tried (40 for `r = 3`, 20 for `r = 4`).

## Checked

- **By hand:** every step of Statements 1–3, including the trace of `Y_D`, the bound on `g_ab`, the moments of `ν`, the passage to complex
  matrices, the count and both halves of the strictness argument (kernel dimension `2r − 2`), the five-ray law, and `1/κ = 2λ_min` up to
  exponentially small terms.
- **Author's checks rerun** in a scratch directory, so `runs/` is untouched. `check_an-curvature.py`: output identical to
  `runs/an-curvature/check.txt` in every line except the commit. `search_r4.py`: the same four ratios
  (0.200339, 0.244736, 0.212570, 0.208829).
- **Own check, `own.py`** (seed 5, nothing imported from `src/` or `test/`): 1500 exact-mean ensembles in each of the ranks 2–5, with
  `r` to `3r² − 1` rays, spectra near the boundary and `I/r`. Smallest `λ_{r−1}` over `λ_min/(r² − r + 1)`: 1.144, 2.239, 3.720, 5.440; over
  `λ_min/(r + 1)`: 1.144, 1.280, 1.431, 1.554. `λ_1 ≤ 1 − Tr ρ²` throughout. Circle: the eigenvalue formula to 2.3e-16 on 2000 laws; the
  equality law at `m = 0, 0.5, 0.9`; the `f = 0` curvature across `m` times `λ_min/τ` is 0.718, 0.550, 0.516 at `λ_min = 0.1, 0.03, 0.01`,
  tending to 1/2. Qubit at `f = 0`: the relative error is of size `e^{−1/λ_min}/λ_min`, as claimed.
- **Own check, `testforms.py`** (numerical, Clarabel, seed 11): a test form vanishing on `U` was found for every `U` tried: 40, 60 and
  12 random ones for `r = 3, 4, 5`, 20 spanned by basis matrices and one by spin matrices in each rank, and those met in one local
  search for `r = 4`. The residual was at most 2e-9. `lemma.py`: for 25 such forms at `r = 4` the average does not depend on the ensemble
  (4e-16) and is at least 1.076 times `λ_min/(r + 1)`.
- **Citations opened:** `rf-duality` 1(c),(d) and 3(a),(b); `an-fieldfit` 1(ii), 1(iv), 2 and its two paragraphs; `rb-analysis` 1 and 2;
  Yu (2013) Eqs. (1) and (4), with his factor 4. All say what the node says they say.
- **Not checked:** novelty beyond the sources the node names (it claims none); the text of M6 by anyone but me; the conjecture for `r ≥ 4`,
  which stays open.

Commands: `nice -n 10 ../../bin/light -- ../../.venv/bin/python -B <script>` in `scratch/review-an-curvature/`; the arguments are in each
script's header (`testforms.py`: `3 40 0`, `4 60 1`, `5 12 0`; `basis.py`: `3 40`, `4 20`).
