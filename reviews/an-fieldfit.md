# Review of an-fieldfit — round 1
Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5)
Verdict: ACCEPT

**The draft is complete:** two statements, each fully proved, with a check that reproduces. Both statements are true, with the
hypothesis of full rank written where minor 3 puts it. I re-derived every step and found no false statement and no gap. The
circle paragraph is missing; its content is already accepted in `rb-analysis`, Statement 2, and the text is supplied below.
Apply minors 1–4 before the status changes; 5–8 are small or optional.

## The points the task asked to attack

1. **Boundary and rank-deficient `ρ`.** Right. With `ν` on all of `V`, no law of mean `ρ` has a density, so the value is `+∞`.
   With `ν` on the rays of `supp ρ`, Statement 1 applies on that support, where `ρ` has full rank. The node says which is which.
   The one uncovered case is a pure state (support of dimension 1), which H1 excludes and which is trivial (minor 3).
2. **The space on which the covariance is inverted.** Trace-zero Hermitian matrices, as the dictionary has it. On all Hermitian
   matrices it is singular, since `y_I = 1` has no variance. Step ⟨1⟩2 proves it positive definite on the trace-zero ones.
3. **Sign and factor `τ`.** Right: `D m(W) = C/τ`, so `D W_τ = τ C^{-1}`, and `D R_τ = W_τ` gives `D² R_τ = +τ C^{-1}`. Confirmed on
   a qutrit in all 8 directions, including the off-diagonal ones, which the author's qubit check does not reach.
4. **Differentiability in `ρ`.** Right: the inverse function theorem on the finite-dimensional map `W ↦ m(W)`, which is a smooth
   bijection with invertible derivative.
5. **Agreement with `rb-analysis` on the circle.** Yes, after one change of units (minor 1). The boundary bound of
   Statement 1(iv) does **not** carry over: the circle has half the logarithm.

## What the other nodes use

| Node | Uses from `an-fieldfit` | As stated? |
|---|---|---|
| `al-entropic` | Nothing. Its Statement 2(a),(b) proves Statement 1(i),(ii) again, and 2(c) is Statement 1(iii) for the traceless field. It names this node once, as parallel work. | The two agree: a traceless field of spread `s` has norm at most `(r−1)s/r`, which turns 1(iii) into 2(c). |
| `al-flow` | Nothing. Its Statement 1(a) proves existence for every real `β`, and 1(b) proves the invertible covariance again. It names this node once, in a dictionary proposal. | This node covers `β > 0`. Its case `f = 0`, `τ = 1` gives `β = 0`, and `−f` gives `β < 0`. |
| `an-curvature` | Statement 2 as its Hypothesis H2, the paragraph "One fact about `ν`", and the one-qubit paragraph. | Yes, all three, and all three are right. After acceptance its H2 is no longer conditional. |

So the verdicts on `al-entropic` and `al-flow` do not depend on this one. The `dag.md` rows of both list `an-fieldfit` as a
dependency, which the files do not have. Either drop it, or let both nodes cite Statement 1(i),(ii) and delete their copies.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**1. No paragraph "On the circle"**, which `CLAUDE.md` requires. Insert before "Check":

```tex
\paragraph{On the circle.}
The rebit (dictionary, ``The rebit'') is not an instance of H1: its pure states are the real rays only, and its reference law
is $\dd\theta/2\pi$ on the circle, which has $\nu$-mass zero on the sphere. The statement there is \texttt{rb-analysis},
Statement~2, with the same proof. For $\abs m<1$ there is exactly one complex $b$ for which
$p_\tau\propto e^{(\operatorname{Re}(\bar b\,e^{\ii\theta})-f)/\tau}$ has first Fourier coefficient $c_1=m$. It is the unique
minimiser, and $b$ is the slope of the smoothed roof in $m$. The second derivative needs one more coefficient,
$c_2=\int e^{2\ii\theta}p_\tau\,\dd\theta/2\pi$. The covariance of $(\cos\theta,\sin\theta)$ has trace $1-\abs m^2$ and
eigenvalues $\tfrac12(1-\abs m^2\pm\abs{c_2-m^2})$, so the two curvatures of the smoothed roof in the coordinate $m$ are
\[
  \frac{2\tau}{1-\abs m^2\pm\abs{c_2-m^2}} .
\]
A step $\delta$ in $m$ is a matrix $\Delta$ with $\Tr\Delta^2=\abs\delta^2/2$, so per unit of $\Tr\Delta^2$, as in Statement~2,
they are twice this, and again at least $2\tau$. For $f=0$ the law is the von Mises law, $\abs m=I_1(k)/I_0(k)$ and
$\roof_\tau=\tau(k\abs m-\ln I_0(k))$. Towards the rim, with $\lambda=(1-\abs m)/2\to0$, $k\approx1/(4\lambda)$ and
\[
  \roof_\tau=\tau\Big(\tfrac12\ln\frac\pi{2\lambda}-\tfrac12+o(1)\Big),
\]
half the logarithm of the sphere, because an arc has one real dimension and a cap has two. So the lower bound of
Statement~1(iv) is a statement about complex rays and is false on the circle.
```

I checked both displays numerically: the first against finite differences for a cost with frequencies 1, 2, 3; the second down to
`λ = 5·10^{-5}` (4.677485 against 4.677510).

**2. Wainwright–Jordan is cited with numbers of another edition.** The copy in `refs/` is the published paper, and its equation
numbers are the ones the node uses. There the results are Propositions 3.1 and 3.2 and Theorems 3.3 and 3.4. The content cited
is right. In "Closest prior results" replace

- `Wainwright and Jordan (author edition), Prop.~2,` by `Wainwright and Jordan (2008), Prop.~3.1,`
- `Prop.~3 the injectivity` by `Prop.~3.2 the injectivity`
- `Thm.~1 that the mean map` by `Thm.~3.3 that the mean map`
- `Thm.~2, Eqs.~(3.43)--(3.46)` by `Thm.~3.4, Eqs.~(3.43)--(3.46)`

and in "References fetched" delete "author edition,". The line of `refs/README.md` that calls the copy an author edition with
different numbering is wrong for the file on this machine. `rb-analysis` has the same mixed citation.

**3. Full rank is missing as a hypothesis in 1(iii) and 1(v)**, which speak of the fitted field and of minimisers. Begin (iii)
with "Let $\rho$ have full rank." and (v) with "Let $\rho$ have full rank and". In (iv), after "on its own support, where it has
full rank", add "(on a support of dimension one, a pure state $P$, the only law is the point mass and the value is $f(P)$)".

**4. The symbol `R_τ` has two meanings.** The dictionary puts `ν` on the rays of `supp ρ`, so its `R_τ` is finite at every state;
the `R_τ` of 1(iv) is `+∞` on the boundary. The node says so in words. Add to Conventions: "At full rank on $V$ the two agree;
only (iv) concerns the difference, and there $\roof_\tau$ means the version with $\nu$ on the rays of $V$."

**5. "(both sides $+\infty$ when $\mu$ has no density)"** leaves out a density with `∫ p ln p dν = +∞`. Then too both sides are
`+∞`, because `ln q_W` is bounded. Write "(both sides $+\infty$ when $D(\mu\Vert\nu)=+\infty$)", and in step ⟨1⟩1 begin "If
$D(\mu\Vert\nu)=+\infty$ then also $D(\mu\Vert q_W\nu)=+\infty$, since $\ln q_W$ is bounded, and both sides are $+\infty$."

**6. One qubit at `s = 0`.** The formulas read `0/0` there. Add: "At $s=0$ they are read as limits: $\kappa=0$,
$L'(\kappa)=L(\kappa)/\kappa=1/3$, and all three curvatures are $6\tau$."

**7. The check covers one qubit only.** My qutrit run could be ported into the author's script. At `r = 2` the factor `r − 1` in the
bounds and the off-diagonal directions of a larger space are not tested.

**8. (Optional) A bound that sees the state.** The largest eigenvalue of `C` is at most its trace
`∫ Tr(P−ρ)² dμ = 1 − Tr ρ²`. So `D² R_τ ≥ τ max{2, 1/(1 − Tr ρ²)}`, which grows at the pure states while `2τ` does not. One line in
step ⟨1⟩4. This remark is mine and has had no second reader.

## The two standards
**Elementary.** Met. The Gibbs law, the smoothed minimum, the spread and the covariance are defined on the spot; the conjugate
function is mentioned only in remarks.

**From the Book.** Yes. The gap identity gives the lower bound, the form of the minimiser and its uniqueness at once, and the
only estimate needed is the cap. The remark that the roof and the smoothed roof are one family with `Λ_0 = −e` is the right
closing thought. The field bound that the review of `al-flow` (its M4) proposes for that node is exactly Statement 1(iii) here,
with the same proof, so `al-flow` can cite it.

## Checked
- **By hand:** every step. In particular the cap mass, the choice `h² = λ_min/2 ≤ 1/4`, the entropy bound in (iv), the
  equality case in (v), both derivatives in Statement 2, and all the qubit formulas and their limits.
- **Author's check rerun** in `scratch/review-an-fieldfit/rerun/`: 2 s, output identical to `runs/an-fieldfit/check.txt` except the
  commit line. I compared the run file with the bounds and formulas of the text: the spread and value bounds at the three
  temperatures, the curvatures at `s = 0.2, 0.6, 0.9`, and the boundary values at `s = 0.99` to `0.9999`.
- **Own code**, `scratch/review-an-fieldfit/check_general.py`, output `general.txt`, nothing imported from `src/` or `test/`, run as
  `nice -n 10 bin/light -- .venv/bin/python -B scratch/review-an-fieldfit/check_general.py`. Numerical, `r = 3`, a polynomial cost
  without symmetry, 50176 nodes, `τ = 0.5`:

  | spectrum of `ρ` | error in the mean | gradient | Hessian, relative | gap identity |
  |---|---|---|---|---|
  | 0.5, 0.3, 0.2 | 9e-16 | 7e-7 | 1.5e-6 | 3e-16 |
  | 0.62, 0.3, 0.08 | 4e-15 | 9e-6 | 7.5e-6 | 4e-13 |

  The bounds of (iii) and (iv), `2τ`, and the bound of minor 8 hold in both cases. The spread bound is loose there (1.6 against
  35.9, and 5.7 against 112.7), as the node allows.
- **Citations read:** Wainwright–Jordan, Sections 3.5–3.6; `rb-analysis`, Statement 2 and its proof; the passages of `al-entropic`,
  `al-flow` and `an-curvature` that name this node.
- **Not checked:** rank 4 and above numerically; costs that are continuous but not smooth, numerically (the proof does not use
  smoothness of `f`).
