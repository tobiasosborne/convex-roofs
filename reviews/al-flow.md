# Review of al-flow — round 1
Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5; the node was judged before `reviews/al-flow-response.md` was read)

Verdict: ACCEPT

Every numbered statement is true as stated and every step was re-derived. No blocker, no major issue. The eight minor
issues below come with exact replacement text and need no second round. M1 and M2 complete the circle paragraph, M3 is a
wrong citation, M4 is a sharper and shorter field bound (optional).

## What each statement needs from `al-entropic` (to combine the two verdicts)

**Nothing.** The verdict on `al-flow` stands whatever happens to `al-entropic`.

| Statement of `al-flow` | Needs from `al-entropic` | Needs from accepted nodes |
|---|---|---|
| Lemma (i) | nothing; the same fact is `al-entropic` 1(a), cited as a cross-reference. Proved here by a different computation, which I checked | — |
| Lemma (ii), (iii) | nothing | — ((iii) repeats a trace argument of `rf-duality`, written out here) |
| 1(a) | nothing; it overlaps `al-entropic` 2(a),(b) (Gibbs inequality, existence, uniqueness), with its own proof (steps 1.1–1.4) | — |
| 1(b)–(e) | nothing | — |
| 2(a)–(c) | nothing; in particular `E → 0` does **not** use `al-entropic` 3(a),(c) | `rf-duality` 3(c) (dual formula) |
| 2(d) | nothing; it overlaps `al-entropic` 2(c) (field bound), with its own proof | `rf-duality` 3(c), through 2(b) |
| 2(e) | nothing; its clause on laws overlaps `al-entropic` 3(c) | `rf-duality` 3(c), and 4 for the last clause |
| On the circle | nothing | `rb-analysis` 1 (step 1), 2, 3, 5; `rb-real` 1 |

The `dag.md` row gives `an-fieldfit` (a draft) as the dependency. The node does not use it. The row should read
`rf-duality; rb-analysis, rb-real (circle paragraph)`.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**M1. "On the circle": the duality used there is not the one cited.** "The proofs carry over line by line" is right for
the integrals, but Statement 2 uses `rf-duality` 3(c) and 4, which are about all complex rays of `V`. On the circle the
supporting plane comes from `rb-analysis`, Statement 1, proof step 1, and the uniqueness of its slope from the last step of
that proof. (Its argument there uses only that `f` is differentiable at the contacts.) Repair: with M2.

**M2. The circle's constants are named but not written out.** The derivation is under "Checked"; the claim
`τ ln(π/2h)` is right. Replace the text from "The proofs here carry over line by line to the circle" to "(This transfer is
part of the present draft and is not yet reviewed.)" by:

```latex
The proofs here carry over to the circle with real symmetric $W$ in place of Hermitian $W$, with two changes.
First, the duality (\texttt{rf-duality}, Statements~3(c) and~4) is replaced by the supporting plane of
\texttt{rb-analysis}, Statement~1 (first step of its proof), and the uniqueness of its slope for a
differentiable cost (last step of its proof). Second, the cap: a pure rebit at Bloch angle $t$ from a given one is
at distance $\abs{\sin(t/2)}$, so those within distance $h$ form an arc of half-angle $2\arcsin h$ and measure
$2\arcsin(h)/\pi\ge2h/\pi$. (The top eigenvector of a real symmetric $K$ is real, so the cap of Statement~1, step
$\langle1\rangle2$, is centred on the circle.) Write the mean as $m$ and the field as the slope $b_\tau$ of
\texttt{rb-analysis}, Statement~2, so that $\lambda_{\min}=(1-\abs m)/2$ and $s(W_\beta)=2\abs{b_\tau}$. Then, for
$0<h\le1$,
\[
 \mathcal G(\beta)\le m_f(h)+2\abs{b_\tau}h+\tau\ln\frac{\pi}{2h},\qquad
 2\abs{b_\tau}\le B_\circ(\tau)=\frac{2}{\lambda_{\min}}
   \Big[\osc f+m_f(\lambda_{\min}/2)+\tau\ln\frac{\pi}{\lambda_{\min}}\Big],
\]
and for Lipschitz $f$, with $L=\operatorname{Lip}(f)+B_\circ(\tau)$ and $\tau\le L$,
$E(\beta)\le\tau[1+\ln(\pi L/2\tau)]$: one real dimension instead of $2(r-1)$. The leading term $\tau\ln(1/\tau)$ is
that of \texttt{rb-analysis}, Statement~3, for Lipschitz costs. (An arc of angular half-width $h'$ has measure $h'/\pi$
there, and $h'=2h$ to first order.) For twice differentiable costs that Statement has the smaller
$\tfrac12\tau\ln(1/\tau)$.
```

**M3. Wainwright–Jordan is cited with two numberings at once.** Equations (3.41a,b) and Section 3.5 are the numbers of the
published paper (Found. Trends Mach. Learn. 1 (2008)), where the results are **Proposition 3.1** and **Theorem 3.3**.
"Prop. 2" and "Thm. 1" are the numbers of the 2003 Berkeley Technical Report 649, whose equations are (20a,b) in
Section 3.3.1. The content cited is right in both. The author's local copy is not on this machine, so I cannot say what it
printed. I fetched the published version into `refs/wainwright-2008-exponential-families/`. Replace, in the head,
`Wainwright--Jordan Sec.~3.5, Prop.~2, Eqs.~(3.41a,b), Thm.~1` by
`Wainwright--Jordan Sec.~3.5, Prop.~3.1 with Eqs.~(3.41a,b), Thm.~3.3; Brody--Hughston Eqs.~(11)--(13), (16)`
(Brody–Hughston is used in the remark and missing from the head), and in the remark "Closest prior results"
`Prop.~2,` by `Prop.~3.1,` and `Thm.~1 that` by `Thm.~3.3 that`. The accepted `rb-analysis` has the same mixed citation;
the orchestrator may want to correct it too.

**M4. (Optional, recommended.) The field bound 2(d) has a shorter proof and half the constant.** Near the top of `y_W` the
drop is quadratic in the distance, not linear: with `Q` a top eigenray of `W`, `λ_max I − W ≤ s(W)(I − Q)`, so
`y_W(P) ≥ λ_max(W) − s(W) dist(P,Q)²`. Then (writing `W` for `W_β`), using only `f ≤ max f` on the cap about `Q`,

    R_f(ρ) ≤ R_τ(ρ) = Tr(Wρ) − τ ln ∫e^{−βg_W}dν ≤ max f − [λ_max(W) − Tr(Wρ)] + s(W)h² + (r−1)τ ln(1/h²),

and Lemma (iii) with `h² = λ_min/2` gives

    s(W_β) ≤ B(τ) := (2/λ_min) [ osc f + (r−1) τ ln(2/λ_min) ].

This is half the node's second form of `B`, is never larger than its first form (as `h ≤ 1`, `m_f ≥ 0`), needs no modulus, and
tends to twice rather than four times the bound of `rf-duality` 3(d). On the circle the same proof gives
`B_∘(τ) = (2/λ_min)[osc f + ½ τ ln(π²/(2λ_min))]`. If adopted: replace the display for `B(τ)` in 2(d) by the one above; in
step ⟨1⟩3 replace everything between "\pf" and "The bound on $E$ combines" by

```latex
Write $W=W_\beta$, $s=s(W)$, and let $Q$ project on a top eigenvector of $W$. Then
$\lambda_{\max}(W)I_V-W\le s\,(I_V-Q)$, so $y_W(P)\ge\lambda_{\max}(W)-s\operatorname{dist}(P,Q)^2$. Bounding the integral
below by the cap of radius $h$ around $Q$ (Lemma (i)) and $f$ above by $\max f$ there,
\[
 \roof_f(\rho)\le\roof_\tau(\rho)=\Tr(W\rho)-\tau\ln\int e^{-\beta g_W}\,\dd\nu
 \le\max f-[\lambda_{\max}(W)-\Tr(W\rho)]+sh^2+(r-1)\tau\ln(1/h^2)
\]
(the first inequality because $D\ge0$). By Lemma (iii) the bracket is at least $\lambda_{\min}s$. Take
$h^2=\lambda_{\min}/2$ and use $\max f-\roof_f(\rho)\le\osc f$:
$\lambda_{\min}s/2\le\osc f+(r-1)\tau\ln(2/\lambda_{\min})$.
```

delete "if not, …" in H2 (nothing else needs `m_f ≤ osc f`), change "at most four times" to "at most twice" in
"Closest prior results", and adapt M2. The check then needs its column `B(tau)` recomputed. Tested in my two scripts: it
holds in all 60 circle and 16 qutrit cases.

**M5. "The certificate is about 2E" is an accident of the chosen mean.** For this cost the field is `2z₀Z + k_h/β` at large
`β` with `k_h` horizontal, and the horizontal part keeps a dual gap of the same order as `E`. My derivation:
`βG → ½ + q(1−A)`, with `A = I₁(q)/I₀(q) = r_h/√(1−z₀²)` and `r_h` the horizontal length of the mean. It gives `1.0198`
here (the run has `1.01982`) and exactly `½`, that is `G ≈ E`, for a mean on the axis (`r_h = 0`). After "is about
$2E(\beta)$ at large $\beta$" insert "(for this mean; for a mean on the $z$-axis the two agree to leading order)".

**M6. Transport remark: two words undefined, one reference incomplete, one simplification available.** Everything the
remark asserts is true, and what it calls a guess is one. (a) "squared transport distance" is not defined. Add "(the least
mean squared distance moved when $p^{\rm old}\nu$ is rearranged into $p\,\nu$)". (b) The implicit scheme is
Eberle–Niethammer–Schlichting's Eq. (3.3), so write "(their Eqs.~(1.1)--(1.3), scheme (3.3), Thm.~3.4)". (c) Their Thm. 4.8
uses the *ordinary* logarithmic Sobolev inequality, uniformly over the multiplier, plus Lemma 4.6, not a constrained one.
The same step works here. With `y_A` the fit and `γ_A ∝ e^{(y_A−f)/τ}`, `v = τ∇ln(p/γ_A)`, and since `p` and `p_β` have the
same mean, `D(p‖γ_A) = D(p‖p_β) + D(p_β‖γ_A) ≥ D(p‖p_β)`. So an ordinary inequality for every `γ_A` with one constant
implies the wanted one. After "(a constrained logarithmic Sobolev inequality)" insert ", which would follow from the ordinary
inequality for all densities proportional to $e^{(y_A-f)/\tau}$ with one constant, by the argument of their Lem.~4.6". This
stays conditional: no uniform constant is known here.

**M7. The remark "Unfinished" is out of date** once this review is recorded: delete it. In "Check", "about 95\,s" does not
match the committed run (178.9 s; 81.3 s today). Write "one to three minutes".

**M8. Small wording.** (a) Lemma (i), proof: `c = u/(1−u)` is zero at `u = 0`; say `0<u<1` (the case `h=0` is a point of
measure zero). (b) "in general as hard as the roof's certificate problem" is an unproved comparison; write "in general a
global minimisation over rays". (c) "so the equation becomes stiff": add "(explicit integration steps must shrink)".
(d) "The circle's path is not the sphere's path restricted to the circle (the circle has $\nu$-measure zero on the sphere)":
the reason is that the two means are fitted against different reference laws, so the fields differ; say that.

## The attacks asked for

- **Existence for all `β`, including negative.** Holds. Step 1.2 bounds `Φ_β` below by a constant plus `λ_min s(K)/2`, with
  `|β|` in the constant, so the minimum exists for every real `β`. The solution curve is global because uniqueness holds at
  each `β`; no continuation argument is needed.
- **Rank-deficient `ρ`.** H1 puts rays, `ν` and fields on `V = supp ρ`, and laws of mean `ρ` live there (`rf-duality` 1(b)).
  With `ν` taken on a larger space there would be no density of mean `ρ` and no path; the node does not claim one. The bounds
  are not uniform as `λ_min → 0` (`B ~ 1/λ_min`), and the node does not say they are.
- **`Π_p` with a nearly singular Gram matrix.** For finite `β` the matrix `C_β` is positive definite, since `p_β > 0` and an
  observable constant on an open set of rays is constant. So `Π_p` and `K'` are defined at every `β`, and no statement
  assumes a uniform bound. As `β → ∞` it can degenerate; the node says so. *Sketch, not needed:* for a Lipschitz cost
  `p_β ≥ e^{−1}` on a cap of radius of order `τ` about the minimum of `g_{W_β}`, which gives
  `λ_low(C_β) ≥ c τ^{2r+2}`: a power of `τ`, never exponentially small.
- **The integral at infinity.** `V ≥ 0` and `∫_β^S V = E(β) − E(S)` with `E(S) → 0` from (b)–(d). There is no exchange of
  limits and no rate for `V` is used.
- **Transport flow.** No convergence is claimed and no convexity along transport paths is assumed. The two formal identities
  are right for a smooth positive solution.

## The two standards
**Elementary.** One notion is used without definition: the transport distance (M6a), in a remark about what is *not* proved.
It carries no argument, so I count it as minor. Relative entropy, spread, observables, prediction and residual are defined on
the spot. The rest is calculus.

**From the Book.** The variable `β` and the boxed identity 2(a) are the natural form, and the closing remark says why
(`Ψ'' = −V`). The one proof I would shorten is the field bound (M4). Another route to the last clause of 2(e): by 1(a), `W_β` is
the slope at `ρ` of the convex function `R_τ`, which tends to `R_f`, and slopes converge where the limit has only one
supporting plane. It is not shorter, since it needs the convergence of `R_τ` on a neighbourhood.

**What is old is called old.** The fitted family and its derivatives (Wainwright–Jordan), the `β = 0` law (Brody–Hughston) and the
circle's path (`rb-analysis` 5) are credited. For the claim that the constrained identity and tail formula are new in general
rank I searched nothing beyond the cited sources; the node words it as "what the node adds".

## Checked

*By hand.* Lemma (i)–(iii). 1(a): both derivatives of `Φ`, the growth bound with `h = λ_min/2`, the entropy identity.
1(b): the sign of `c_β`. 1(c): orthogonality of the residual. 1(d): both forms of `V` and the case `V = 0`. 1(e). 2(b).
2(c): convexity of `ζ` at fixed `W`. 2(d): both forms of `B` and the minimiser `h = 2(r−1)τ/L ≤ 1`. 2(a), 2(e). The
equation `βW' = C⁻¹Cov(P, g_W)`, and `Ψ' = ∫fp`, `Ψ'' = −V`.

*The circle, derived separately.* `dist = |sin(t/2)| ≤ h` is `|t| ≤ 2 arcsin h`, of measure `4 arcsin(h)/2π ≥ 2h/π`. Hence
`−ζ(β) ≤ β(m_f(h)+s h) + ln(π/2h)`. The field bound takes `h = λ_min/2`, where `ln(π/2h) = ln(π/λ_min)`. Minimising
`Lh + τ ln(π/2h)` gives `h = τ/L`. Against `rb-analysis` 3: same leading term for Lipschitz costs; that Statement needs no field
bound, but `sin h/h ≥ |m|`, and gives no certificate. `rb-analysis` 2 and 5 are Statements 1(a), 1(c),(d) and 2(a) here,
as the node says.

*By machine.* My scripts import nothing from `src/` or `test/`. They are in `scratch/review-al-flow/`, each with its command in
its header and its output beside it.
- `circle.py`: costs `cos 3θ`, `|cos θ|` (a corner) and a tilted sawtooth; four means up to `|m| = 0.99`; five `β` from 0.5
  to 300 (60 cases). Largest ratio of each quantity to its bound: 2(c) 0.355, field 0.226, Lipschitz form 0.189, `E/G` 1.0 (equality
  at the centre), the M4 field bound 0.294. `K' = C⁻¹c` to 1e-6. `dE/dβ = −V` agrees except for a relative 2.4% in one
  case where `V ≈ 5e-11`, which is rounding (absolute discrepancy about 1e-12, `spot.py`). The roofs come from a linear
  programme on 4096 angles, so `E` is numerical.
- `qutrit.py`: rank 3, one smooth and one non-smooth cost, `λ_min` 0.2 and 0.03, `β` up to 60, with `ν` replaced by 60 000
  sampled rays (seed 1). For any finite reference law the identities of Statement 1 are exact, so this tests them and not
  the sampling: `dF/dβ = −V` to 1.4e-6, `K' = C⁻¹c` to 3.1e-7, the step of 1(e) to 1.3e-14 in total variation norm. Cap
  measure `h⁴` within sampling error at four radii; Lemma (ii), (iii) in 300 random cases. At `β = 60` the effective sample
  is only 72 to 150 rays, so the values of `G` there say nothing about the true measure.
- `spot.py`: `E` recomputed by another method (sphere: the angle integrated in closed form; circle: a separate Newton fit).
  Sphere `β` = 1, 10, 100: 0.169081049, 0.0474697981, 0.00498953226. Circle: 0.272319210, 0.0554976852, 0.00503963966. All
  six agree with `runs/al-flow/check.txt` to every digit shown here.
- Author's check rerun (`nice -n 10 bin/light -- .venv/bin/python -B test/al-flow/check_al-flow.py`): PASS, output identical to
  the committed file except the command line, commit and time. Numbers in the node compared with the file: 2.3e-11, 9.3e-12, 1.2e-11,
  1.9e-12, 6e-15, 0.1907, 5.0e-5, 0.49999, 1.02e-4, 2.2e-3, 8.5, 2.8e-10, 0.50004: all correct.

*Citations opened.* `rf-duality` 1(b), 3(c), 3(d), 4; `rb-analysis` 1, 2, 3, 5; `rb-real` 1; `al-entropic` 1(a): right.
Brody–Hughston (11)–(13), (16): right. Eberle–Niethammer–Schlichting (1.1)–(1.3), Thm. 3.4, Thm. 4.8: right (M6 for precision).
Wainwright–Jordan: content right, numbers mixed (M3). Neither of the last two was on this machine; I fetched both into `refs/`
(untracked), from arXiv and from the second author's page.

*Read afterwards:* `reviews/al-flow-response.md`. It reports no false statement, as here. M1–M6 are not in it.

*Replacement texts.* The node with the M2 and M4 blocks inserted compiles with `nodes/macros.tex` (`node-with-M2-M4.tex`).

*Not checked.* Rank 4 was not run. Novelty was not searched beyond the
cited sources. `al-entropic` was read only for the comparison above and is not judged here.
