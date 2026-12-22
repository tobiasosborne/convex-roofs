# Review of al-entropic — round 1
Reviewer: Claude Opus 5.6 (fresh delegate, wave 7; same family as the author, Opus 5.5)
Verdict: FIX NEEDED

All five numbered statements are true as stated, and I found no gap in their proofs. The major issue is a
false claim in the commentary after Statement 4, repeated in the closing remark: that contacts "of one kind"
give a rate equal to half a unit per rising direction. A smooth qubit cost of degree 4 refutes it (M1). The
wave-5 repair of the earlier attack restricted the claim to contacts of one kind, and it is still false.
Line numbers refer to `nodes/al-entropic.tex` as reviewed.

## Blockers

None.

## Major issues

**M1. False: "When the contacts are all of one kind, the first term carries the whole τ ln(1/τ)"**
(lines 384–391; repeated at 657–662), and the heuristic coefficient at 402–405.

*Counterexample.* One qubit, `f = (z² − 1/4)²`, Bloch vector `(√3/2, 0, 0)`, so `λ_min = (1 − √3/2)/2`.

- `f ≥ 0` vanishes exactly on the two circles `z = ±1/2`. Rotations about `z` and `z ↦ −z` carry any contact
  to any other, and at each one the gap rises quadratically in exactly one direction. No contact set is more
  uniform in kind.
- `H = 0` is the optimal witness and `R_f(ρ) = 0`. On the contacts `x ≤ √3/2`, so the optimal law is unique: half
  on each of `(√3/2, 0, ±1/2)`.
- The free energy of the gap is `½ τ ln(1/τ) + O(τ)`, but **`R_τ − R_f = ¾ τ ln(1/τ) + O(τ)`**.

*Proof.* Put `q = z² − 1/4`, `R = √(1−z²) = √(3/4 − q)`, `x = R cos φ`.

- Lower bound: Statement 2(a) with `W = √τ X`. Concavity of the root gives `R ≤ √3/2 − q/√3`, and
  `1 − cos φ ≥ 2φ²/π²`, so
  `f − √τ(x − √3/2) ≥ q² + √τ q/√3 + 2√τ Rφ²/π² ≥ q²/2 − τ/6 + 2√τ Rφ²/π²`.
  The `φ` integral of the exponential is at most `C τ^{1/4} R^{−1/2}`. Since `q² ≥ (|z| − 1/2)²/4`, the `z` integral of
  `e^{−q²/2τ}(1−z²)^{−1/4}` is at most `C√τ`. So the partition integral is at most `Cτ^{3/4}`, and
  `R_τ ≥ ¾ τ ln(1/τ) − Cτ`.
- Upper bound: take `φ` uniform on `[−τ^{1/4}, τ^{1/4}]` and, independently, `|z|` uniform on an interval of length `√τ`
  about `z₀` with a fair sign. The factor `sin(τ^{1/4})/τ^{1/4} = 1 − O(√τ)` in the mean of `x` is compensated by
  `z₀ = 1/2 − O(√τ)`, which exists by continuity. The cost is `O(τ)` and the density is `πτ^{−3/4}`.

*Numerical* (`scratch/review-al-entropic/mine.py`, part I): between `τ = 10⁻¹⁰` and `10⁻¹¹` the local slope of `E/τ`
against `ln(1/τ)` is 0.7500, and that of the free energy is 0.5000.

*Why.* `ρ` lies on the boundary of the convex hull of the contact set, so the mean confines the law to part of the
contacts, and it must also narrow along them. This also refutes the heuristic at 402–405, whose value here is ½.
The accepted circle result does carry a hypothesis of this type (`rb-analysis`, Statement 4: `m` in the
two-dimensional interior of the contact polygon); line 404 drops it. Statement 4(a)–(d) is unaffected: (d)
assumes finitely many contacts.

*Repair, exact text.*

(i) Replace lines 383–391, from "constraint on the mean pushes" to "linearly.", by:
```
constraint on the mean pushes the minimiser away from the unconstrained Gibbs law of the gap. In three
cases the first term carries the whole $\tau\ln(1/\tau)$. For the corner cost of Statement~3(e)(i), where
$H=0$ and $g_H=f$, it is $2(r-1)\tau\ln(1/\tau)$. For a smooth cost with isolated nondegenerate contacts it is
$(r-1)\tau\ln(1/\tau)$, and the second term is then $O(\tau)$ by (c),(d). For $f=y_Z^2$ at $I/2$, whose contacts
form a circle, it is $\tfrac12\tau\ln(1/\tau)$, and the second term is $0$ (Statement~5(a), $p_\tau=p_H$). In these
three cases the coefficient is half the number of real directions in which the gap rises
quadratically, or the full number if it rises linearly.

This is not a general rule, even when all contacts are alike. On a qubit take $f=(z^2-\tfrac14)^2$ at Bloch
vector $(\sqrt3/2,0,0)$. The contacts are the two circles $z=\pm\tfrac12$, which the symmetries of $f$ carry
into each other; $H=0$, $\roof_f=0$, and the only optimal law is half on each of $(\sqrt3/2,0,\pm\tfrac12)$. The
free energy is $\tfrac12\tau\ln(1/\tau)+O(\tau)$, but
\[
  \roof_\tau(\rho)-\roof_f(\rho)=\tfrac34\tau\ln\tfrac1\tau+O(\tau).
\]
\emph{Lower bound.} Put $q=z^2-\tfrac14$, $R=\sqrt{1-z^2}=\sqrt{3/4-q}\le\sqrt3/2-q/\sqrt3$, $x=R\cos\phi$. Since
$1-\cos\phi\ge2\phi^2/\pi^2$ on $[-\pi,\pi]$,
\[
  f-\sqrt\tau\,(x-\tfrac{\sqrt3}2)\ \ge\ q^2+\tfrac{\sqrt\tau q}{\sqrt3}+\tfrac{2\sqrt\tau R\phi^2}{\pi^2}
  \ \ge\ \tfrac12q^2-\tfrac\tau6+\tfrac{2\sqrt\tau R\phi^2}{\pi^2}.
\]
Integrating $e^{-(\cdot)/\tau}$ over $\phi$ gives at most a constant times $\tau^{1/4}R^{-1/2}$, and then over $z$, with
$q^2\ge(\abs z-\tfrac12)^2/4$, at most a constant times $\tau^{3/4}$; use Statement~2(a) with $W=\sqrt\tau X$.
\emph{Upper bound.} Let $\phi$ be uniform on $[-\tau^{1/4},\tau^{1/4}]$ and, independently, $\abs z$ uniform on an interval of
length $\sqrt\tau$ about $z_0$, with a fair sign. Some $z_0=\tfrac12-O(\sqrt\tau)$ gives the mean of $x$ its value
$\sqrt3/2$; the cost is $O(\tau)$ and the density is $\pi\tau^{-3/4}$. Here $\rho$ lies on the boundary of the convex
hull of the contact set, and the mean also confines the law along the contact circles.
```
(ii) Replace line 393, "Neither statement holds when the contact set mixes kinds. On a qubit take", by:
```
A second way to fail is a contact set that mixes kinds. On a qubit take
```
(iii) Replace lines 402–405, from "Heuristically" to "here it is open.", by:
```
Heuristically, when $\rho$ lies in the relative interior of the convex hull of the contact set, the
coefficient is the least, over the optimal laws, of the mass of each piece of the contact set times its
number of rising directions divided by the order of the rise. On the circle \texttt{rb-analysis},
Statement~4, proves this for finitely many wells and $m$ in the interior of the contact polygon; here it is
open. On the boundary of the hull it is false: it gives $\tfrac12$ in the two-circle example above.
```
(iv) Replace lines 657–662, from "Gibbs law of that gap." to "Statement~4.", by:
```
Gibbs law of that gap. For isolated contacts of one kind the first term is the rate and depends only on
how the gap rises near its zeros (linearly: $2(r-1)\tau\ln\frac1\tau$; quadratically: $(r-1)\tau\ln\frac1\tau$); the second
term is the selection problem, and the conjecture says it is solved by minimising a relative entropy over
the optimal laws. When the kinds are mixed, or when the contacts form curves and the mean confines the law
to part of them, the second term also carries part of the rate (the two examples after Statement~4). For
mixed kinds the natural form is the circle's two-step selection of \texttt{rb-analysis}, Statement~4.
```

## Minor issues and nits

1. **The mixed example can be proved** (lines 393–402, 593–594 and 636 call it numerical). Optional. Write
   `L = ln(1/τ)`.
   - *Upper bound.* Mix the uniform law on `|z| ≤ √τ` with weight `1−m` and the cap law at the north pole with `h² = τ`
     and weight `m = s/(1−τ)`. The mean is `(0,0,s)`, the cost at most `2τ`, the entropy at most `((1+m)/2)L`.
   - *Lower bound.* Statement 2(a) with `W = ½τL Z`. The three pieces of `∫e^{−(f−W-part)/τ}dν` are at most
     `½√(πτ) e^{τL²/16} τ^{s/2}` on `|z| ≤ √3−1`, `¼τ·τ^{−(1−s)/2}` near the north pole, and `½τ·τ^{(1+s)/2}` near the
     south pole once `τL ≤ 2`. Each is `O(τ^{(1+s)/2})`.
   - So `R_τ − R_f = (½ + s/2) τ ln(1/τ) + O(τ)`. The limits of the pole masses remain numerical.
2. **Line 637 is false.** "What the sphere has that the circle has not is contact sets of different dimensions": a
   continuous cost on the circle can vanish on an arc and at a separate point, and the node itself quotes the
   two-arc example of `rb-analysis`. Replace lines 636–638, from "What the sphere has" to "orders.", by: "For a
   nonaffine trigonometric polynomial the circle has only finitely many contacts, and mixed rates come only from
   wells of different orders; on the sphere a polynomial cost can have contact sets of different dimensions."
3. **Lines 496–497, "the order-τ part of the excess is `τD(p_τν‖p_Hν)`"** is wrong: the free energy has its own
   order-τ part, `−τ ln` of a constant times `Σa_i`. Replace by: "Equivalently, in Statement~4(a) the free energy does
   not depend on the choice among optimal laws, so the selection is made by the term $\tau D(p_\tau\nu\Vert p_H\nu)$, and
   $p_H\nu$ concentrates …".
4. **Lines 507–509 (contact curves).** On M1's example the optimal law has infinite relative entropy to any density on
   the contact set, so the proposed minimiser does not exist, although `p_τν` converges by 3(c). After "on the contact
   set" insert: ", for those $\rho$ that have an optimal law with a density of finite relative entropy there".
5. **Statement 3(c), "the least and the largest value"**: the proof does not show that they are attained. Add to step
   ⟨2⟩3: "For any optimal $\mu$, $\int(f-\epsilon g)\,\dd\mu_\epsilon\le\roof_f(\rho)-\epsilon\int g\,\dd\mu$ and
   $\int f\,\dd\mu_\epsilon\ge\roof_f(\rho)$ give $\int g\,\dd\mu_\epsilon\ge\int g\,\dd\mu$; so $\mu_0$ attains the largest value."
6. **Circle, explicit form.** `CLAUDE.md` asks for the main statement written out on the circle; the node only
   describes it. After "the rays of $V$ have $2(r-1)$." (line 608) add: "Written out, with $R=\abs m<1$, $0<h\le1$,
   $s=\sin h/h\ge R$ and $m_f^{\rm ang}$ the modulus in the angle,
   $0\le\roof_\tau(m)-\roof_f(m)\le m_f^{\rm ang}(h)+\osc f\,\frac{R(1-s)}{s(1-R)}+\tau\ln\frac\pi h$."
7. **Line 609, "twice differentiable"**: `rb-analysis`, Statement 3, assumes a continuous second derivative. Write
   "twice continuously differentiable".
8. **Line 521, "twisted"**: Carlier et al., Thm. 1.1, says "infinitesimally twisted". Write that, and gloss it from
   the source together with $C^{1,1}$ ("differentiable with Lipschitz derivative").
9. **Missing source.** `refs/README.md` lists `refs/carlier-2022-entropic-ot-rate-2206.03347/`, but the directory is not
   on this machine. I checked the citations against a fresh copy from arXiv; it should be fetched again.
10. **Rank one.** After Statement 3 add: "For $r=1$ both roofs equal $f(\rho)$."
11. **`dag.md`** lists `an-fieldfit` (a draft) as the dependency. The node does not use it. It uses `rf-duality`,
    `rf-continuity`, `rf-ratio` (check only), `rb-analysis` and `rb-real` (comparison only).
12. The remark "Closest prior results" has a line 52.6 pt too wide.

## The two standards

**Elementary.** The numbered statements and their proofs use nothing undefined; weak convergence, caps and smearing
are defined on the spot. The terms used without a definition are all in remarks, and no proof rests on them:
"Laplace's method", "lower semicontinuity", "$C^{1,1}$", "twisted". A clause for each is enough.

**From the Book.** Statement 4(a) is the right centre, and Statement 2(a) gives every lower bound in the node. A
stronger organisation would state one principle: *every* field `W` gives the lower bound `Φ_τ(W)`, and a field of
order `√τ` or `τ ln(1/τ)` added to `H` sees the constraint on the mean. That proves both the ¾ of M1 and the ½ + s/2
of minor 1, which `W = H` misses. I would not hold the node for this.

## Checked

**By hand, every step.**
- *1.* The law of `u`, so `ν(B_h) = h^{2(r−1)}` is exact for this metric and not only a bound; the cap mean; the qubit
  case.
- *2.* Sign and normalisation: `ν` is a probability law, so `D ≥ 0` and `R_τ ≥ R_f`. The constants of step ⟨1⟩4 and
  of (c); uniqueness up to `cI`; `r = 1`.
- *3.* `κ` is the least admissible constant, tends to 1 as `h² → rλ_min`, and is 0 at `I/r`; the bound (a); the limit
  argument (c); `τ₀` and the `τ²` coefficient of (d); `(2r−2)!` and the `λ_min` bound of (e).
- *4.* The identity, the mixing algebra, `A` and the range of `τ`, `‖w‖² = d²/(1−d²)`, and `(r−1)!(τ/c₋)^{r−1}`.
- *5.* `Z`, the tail bound, the separation 1/8, and `α = k_y/(k_x+k_y)`. With tied optimal preparations the node
  claims no general limit, which is correct.

**Citations.** `rf-duality` 1(c), 3, 3(a); `rf-continuity`, opening; `rf-ratio` 1 (the witness of `1−x²`); `rb-analysis`
2–4; `rb-real` 1. Carlier et al.: Thm. 1.1, Cor. 2.4 with (2.12)–(2.13), Prop. 3.1 with (3.4), Example 3.3, Prop. 3.4
with (3.6), Remark 3.5. All say what the node says, apart from minors 7 and 8. On the circle the rates and the
selection rule agree with `rb-analysis`, apart from the dropped hypothesis in M1.

**My own script** (floating point; imports nothing from `src/` or `test/`):
`nice -n 10 bin/light -- .venv/bin/python -B scratch/review-al-entropic/mine.py`, output `mine.out`, 11 s.
- I: the counterexample of M1.
- II: three random qutrit states with a variance cost, `τ = 0.1, 0.03`, `ν` replaced by 200 000 sampled rays (seed 7).
  `R_τ − R_f` lies between the bounds of 3(e)(ii) and 3(a), and the field obeys 2(c), in all six cases.
- III: the conjecture with `ρ` on the boundary of the contact hull: contacts `±x, ±y, +z`, `k = (1, 4, 0.5, 2, 1)`, `I/2`.
  At `τ = 10⁻⁴` the weights are (0.1663, 0.1662, 0.3332, 0.3331, 0.0012) against the predicted
  (0.1667, 0.1667, 0.3333, 0.3333, 0). This supports the conjecture and does not prove it.

**The author's checks**, rerun from copies that write to my scratch: failures 0, and all checks passed. The summary and
wave-5 files differ from `runs/al-entropic/` only in the commit and command lines, the full output also in its run
time. Recomputed by hand from the closed forms at `τ = 0.0005`, all agreeing with `runs/`: cone at `I/2` 6.908e-3, band
1.961e-3, the 4(c) bound 5.223e-3, the 4(d) bound 3.545e-3, and the cone's limit 0.08228. The node compiles.

**Propagation.** `al-flow` uses only Statement 1(a), which is correct and which it proves again itself. M1 does not
reach it.

**Earlier attack and response**, read after judging. Its F1 (mixed kinds) is the first half of M1; the response's
"both hold for contacts of one kind" is what M1 refutes. F2–F7 are properly applied.

**Not checked.** The qutrit torus example of the attack; a proof of the conjecture; whether there is prior work on
entropic regularisation under a mean constraint beyond the sources the node cites.

## Round 2
Reviewer: Claude Opus 5.6 (the round 1 reviewer), on commit `daeb6f4`
Verdict: ACCEPT, on condition that minor 1 is applied before the status changes

M1 is repaired and both examples are proved on the page. **Statements 1–5 would stand unchanged if both examples were
deleted**: no statement or proof cites them. Only commentary and closing remarks do.

One sentence is still false as written, and it comes from my own round 1 text (iv), not from the reviser. It sits in the
closing remark, no statement uses it, and minor 1 gives the replacement, so I count it as minor.

### Minor issues, with replacement text

**1. Closing remark, lines 726–731: "For isolated contacts of one kind the first term is the rate"** is false when the gap
rises more slowly than quadratically in some direction.

*Counterexample.* `f = (z² − 1/4)² + y⁶` at `(√3/2, 0, 0)`. Its contacts are the four points `(±√3/2, 0, ±1/2)`, which the
reflections of `x` and `z` carry into each other, and `R_f(ρ) = 0`.
- The free energy is `(½ + 1/6) τ ln(1/τ) + O(τ) = ⅔ τ ln(1/τ) + O(τ)`.
- The excess is `¾ τ ln(1/τ) + O(τ)`. The lower bound is that of the two-circle example, because `f` is at least that cost
  and both roofs are 0. The upper bound uses the same trial law, on which `y⁶ = O(τ^{3/2})`.
- Numerically, the local slopes at `τ = 10⁻¹¹` are 0.7500 and 0.6667 (`scratch/review-al-entropic/round2.py`, part A).

Replace, from "For isolated contacts of one kind" to "(the two examples after Statement~4).", by:
```
For isolated contacts at all of which the gap rises linearly in every direction, or at all of which it
rises quadratically in every direction, the first term is the rate ($2(r-1)\tau\ln\frac1\tau$ and
$(r-1)\tau\ln\frac1\tau$); the second term is then the selection problem, and for quadratic rise the
conjecture says it is solved by minimising a relative entropy over the optimal laws. When the kinds are
mixed, or when the contacts form curves and the mean confines the law to part of them, the second term
can also carry part of the rate (the two examples after Statement~4). So it can at isolated contacts where
the gap rises more slowly than quadratically in some direction: for $f=(z^2-\tfrac14)^2+y^6$ at
$(\sqrt3/2,0,0)$, with four contacts, the free energy is $\tfrac23\tau\ln\frac1\tau+O(\tau)$ and the excess
$\tfrac34\tau\ln\frac1\tau+O(\tau)$, by the bounds of the two-circle example.
```

**2. "What is not established", line 652.** For the same reason, replace "When the contact set mixes kinds or contains
curves, the rate is proved only in the two examples" by "When the contact set mixes kinds or contains curves, or the gap
rises more slowly than quadratically in some direction at a contact, the rate is proved only in the examples".

**3. Two-circle example: the free energy is stated without a reason.** After "The free energy is
$\tfrac12\tau\ln(1/\tau)+O(\tau)$" insert: " (since $\tfrac14(\abs z-\tfrac12)^2\le f\le\tfrac94(\abs z-\tfrac12)^2$)".

**4. Mixed example: "with $\tau$ small" hides the end point `s → 1`.** Replace by "with $\tau\le\min(1-s,\tfrac15)$; the
constants in $O(\tau)$ then do not depend on $s$".

**5. "References fetched"** omits Cor. 2.4, which the node cites. Add "Cor.~2.4 with Eqs.~(2.11)--(2.13)" to the list; I
read it in round 1.

### The two proofs, step by step

**Two circles, rate ¾.**
- *Pointwise bound.* The tangent bound on `R` is concavity in `q`; the square leaves `−τ/6`, a factor `e^{1/6}`.
- *Integrals.* The `φ` integral is at most `½√(π/2) τ^{1/4} R^{−1/2}`. On `|z| ≤ ¾`, `R^{−1/2}` is bounded and the Gaussian
  gives `√(8πτ)`. Beyond, `q² ≥ 1/64` and `(1−z²)^{−1/4}` is integrable. No limit is exchanged: these are inequalities at
  each fixed `τ`, with constants free of `τ`.
- *Trial law.* `R` is concave in `|z|`, so at `z₀ = ½` the mean of `x` is below `√3/2`. At `z₀ = ½ − C√τ` with `C > ¼` it is
  above for small `τ`. So `z₀` exists by continuity. The density `πτ^{−3/4}` is constant on its support, so the entropy is
  exactly `¾ ln(1/τ) + ln π`.
- *Optimal law.* On the contacts `x ≤ √3/2`, with equality at two points only, so it is unique.

**Mixed example, rate ½ + s/2.**
- *Upper bound.* The mean is exact; the band costs `τ/3` and the cap at most `2τ` on average; the supports are disjoint
  for `τ < ¼`; and `(m − s) τ ln(1/τ) = O(τ² ln(1/τ))`.
- *Lower bound.* All three pieces are right, including the exponents `(1+s)/2` and `1 + (1+s)/2`. `τL ≤ 1/e` and
  `τL² ≤ 4/e²` hold for all `τ < 1`, so the constant does not depend on `s`.
- *`s → 0`.* Both proofs hold at `s = 0` and give ½.
- *`s → 1`.* The trial law needs `m ≤ 1`, that is `τ ≤ 1 − s`. This is not an artefact: at fixed `τ` Statement 3(e)(ii) makes
  the excess grow like `τ ln(1/(1−s))`, so no constant is uniform in `s` at fixed `τ`.
- *Numerical, part B.* For `τ = 10⁻¹` to `10⁻¹⁰` (`τ ≤ 1/5`) and `s` from 0 up to `1 − τ`, the remainder divided by `τ` stays
  between −0.162 and 1.386.

### The wording elsewhere

I read the head, the paragraphs after Statement 4, the conjecture remark, "What is not established", "On the circle", "On
the sphere" and the closing remark, and searched the file for the old claim.
- Apart from minors 1 and 2, nothing still says or implies it.
- "Can fail" and "can also carry" say what is proved: the examples show failure at one boundary point and a share of the
  rate in two cases. The reviser was right to weaken my "it is false".
- The two pole masses are called numerical and not proved. The conjecture and the coefficient inside the hull are called
  open. The qutrit torus is called not computed.
- The added step in 3(c), the explicit circle bound, the example `z²(1−z)` and the gloss from Def. 4.1 are correct.

### `examples.py`

Worth moving to `test/al-entropic/`. It is independent of the other two checks, takes about 4 seconds, asserts both
proved bounds against the computed `R_τ`, and is the only check of the two-circle example. My rerun reproduced
`examples.out` exactly. Two changes when moving it: the pointwise inequalities, the slopes and the free-energy column are
only printed, so assert them; and add the cost of minor 1.

### Not checked

The conjecture, the heuristic coefficient inside the hull, and the qutrit torus. Both examples have been read only by
Opus 5.6 instances, and the ¾ rate and the cost of minor 1 are my own. If a reader from another provider has time, these
half-page proofs are what to give them.
