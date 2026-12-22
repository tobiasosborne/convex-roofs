# Review of bo-toeplitz — round 1
Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5; judged before reading the attack or the response)
Verdict: FIX NEEDED

Statements 1–5 are true as stated, with the constants as printed. Both majors are in the paragraph "On the circle";
one line in the proof of Statement 5 gives a wrong reason for a true inequality (m1). Every repair is given as
replacement text, so round 2 need only read those passages.

## Blockers
None.

## Major issues

**M1. "On the circle", last paragraph: a false sentence.** The node says that for
`½((|+⟩⟨+|)^{⊗N} + (|−⟩⟨−|)^{⊗N})` every law on the circle has two-particle *trace distance* at least one. It is wrong in
two ways.
- `rb-bosons`, Statement 8, bounds the full trace *norm* by one, and the trace distance is half of that (so used in
  `bo-lastparticle`: "trace norm 4/3 … trace distance 2/3"). Counterexample: the uniform circle law has two-particle
  marginal `diag(1/4, 1/2, 1/4)` in the circular basis, against `diag(1/2, 0, 1/2)` for the state. The difference has
  trace norm 1, so the trace distance is 1/2.
- The kets `|±⟩` are defined neither in the node nor in `dictionary.tex`. With the usual meaning, `(|0⟩ ± |1⟩)/√2`, both
  rays lie on the rebit circle, and the law with weight ½ on each reproduces the state exactly. The claim needs the
  eigenvectors of `Y`, the convention of `rb-bosons`, H1.

The text in M2 repairs both.

**M2. "On the circle", "Blurring the state has no circle form for N ≥ 2": overclaimed, and the main statement on the
circle is missing.** It is true that real condensates do not form a measurement. The two conclusions drawn from it are
not true in general: that the left side of the sandwich bounds "a qubit roof at `Nm/(N+2)`, not the rebit roof", and that
Statement 2 only brackets a qubit roof. For the harmonic extension `F` of a circle cost `f` the two roofs are equal. That
is the last part of `rb-bosons`, Statement 8 (step ⟨1⟩3), the statement the paragraph cites. So Statements 1 and 2 do
bracket the rebit roof of *every* continuous circle cost, with `θ_N = 1/(N+1)`. `CLAUDE.md` asks for exactly this
sentence, and `b_N` on the circle is not written out anywhere.

*Replace the whole paragraph beginning `\emph{Blurring the state has no circle form for $N\ge2$.}` by:*

```latex
\emph{Blurring the state: choose the right cost on the sphere.} Real condensates do not make a
measurement: for every positive measure $\mu$ on the circle,
$\int\ket{\theta;N}\bra{\theta;N}\dd\mu=D_a\mathbb T_N(c)D_a^\dagger$ (\texttt{rb-bosons},
Statement~1, without the normalisation $c_0=1$), and this is a multiple of $I$ only if
$\mathbb T_N(c)$ is a multiple of $D_a^{-2}=\operatorname{diag}(1/b_{N,j})$, which is constant
along its diagonal only for $N\le1$. (For the uniform measure the average is
$\operatorname{diag}(b_{N,j})$; \texttt{runs/bo-toeplitz/check-exact.txt}.) So a real bosonic state
is measured with all condensates, the outcomes leave the circle, and for a general cost on the
sphere Statements~1 and~2 speak of the qubit roof, which can lie strictly below the rebit roof
(\texttt{rb-real}, Statement~1). One extension of the cost removes the difference. Let $f$ be any
continuous cost on the circle. To a ray with Bloch vector $(n_x,n_y,n_z)$ assign $u=n_z+\ii n_x$ and
the law $\pi_u$ on the circle with density $(1-\abs u^2)/\abs{e^{\ii\theta}-u}^2$ against
$\dd\theta/2\pi$ (the point mass at $u$ if $\abs u=1$); its Bloch number is $u$. Put
$F=\int f\,\dd\pi_u$, the harmonic extension of \texttt{rb-bosons}. Then $F=f$ on the circle and
$\osc F=\osc f$; $F$ is continuous, also at the circle, because the mean of
$\abs{e^{\ii\theta}-e^{\ii\varphi}}^2$ under $\pi_u$ is $2-2\operatorname{Re}(u\,e^{-\ii\varphi})$, which
tends to zero as $u\to e^{\ii\varphi}$. Replacing each ray of a sphere law of mean $\rho$ by its
$\pi_u$ gives a circle law with Bloch number $m$ and the same cost, so
$\roof_F(\rho)=\roof^{\R}_f(m)$ (\texttt{rb-bosons}, Statement~8, step $\langle1\rangle3$). For
$\abs m<1$, Statements~1 and~2 with $r=2$ therefore read
\[
 \begin{gathered}
 \roof^{\R}_f\Big(\frac{Nm}{N+2}\Big)\ \le\ L_N^T(F;\rho)\ \le\ \roof^{\R}_f(m)+\varepsilon_N
 \qquad(N\ge1),\\
 \roof^{\R}_f(m)\ \le\ L_N^T(F;\rho)+\frac{\osc f}{N+1}+\hat m_F\Big(\frac1{N+1}\Big)
 \qquad(N\ge2),
 \end{gathered}
\]
with $\varepsilon_N$ and $\hat m_F$ formed from a modulus of $F$ on the sphere. This bounds the cost,
not the state: last-particle rounding still leaves the circle. With
$\ket\pm=(\ket0\pm\ii\ket1)/\sqrt2$, the eigenvectors of $Y$ (not of $X$), the real state
$\frac12\big((\ket+\bra+)^{\otimes N}+(\ket-\bra-)^{\otimes N}\big)$ has marginal $I/2$, and every law on
the circle with this mean has a two-particle marginal at trace norm at least one from it (\texttt{rb-bosons}, Statement~8).
```

*Two sentences earlier in the section change with it.* In its first paragraph, replace "For a cost on the sphere the
sandwich at a rebit target is the qubit one (`$r=2$`): the blurred state has Bloch number `$Nm/(N+2)$`, and the roofs are
qubit roofs." by "For a cost on the sphere the sandwich at a rebit target is the qubit one (`$r=2$`): the blurred state has
Bloch number `$Nm/(N+2)$`, and the roofs are qubit roofs, equal to rebit roofs for the extension chosen below." Replace
"The circle separates the two halves of the sandwich (this reading is ours, not reviewed separately)." by "The two halves
of the sandwich behave differently on the circle."

## Minor issues and nits

**m1. Statement 5, step ⟨1⟩4: the printed reason does not give the upper bound.** From `(2i−1)² ≤ (2i−1)(2i+1)` one gets
only `a_m² ≤ ∏(2i−1)(2i+1)/(2i)²`, which is 0.75 at `m = 1`, against the claimed `1/(2m+1)` = 0.333. The bound is true; the inequality
needed is on the denominator. The first inequality is also empty at `i = 1`. *Replace the sentence "From … telescope to"
by:* "From `$(2i-1)^2\ge(2i-2)2i$` for `$i\ge2$` (keeping the factor `$\frac14$` at `$i=1$`) and
`$(2i)^2\ge(2i-1)(2i+1)$` for `$i\ge1$`, the products telescope to".

**m2. `N ≥ 2` is not needed in Statement 2.** At `N = 1` nothing is measured: `D_0 = 1`, `z` has law `ν`, `S(z) = Γ = ρ`,
and steps ⟨2⟩1–⟨2⟩3 hold word for word, with `E χ = 1/r = 1 − θ_1`. So Statement 4(ii) should not say that the full bound
"needs `N ≥ 2`". *Replace there* "(the full \eqref{eq:bot-twosided} needs `$N\ge2$`)" *by* "(\eqref{eq:bot-twosided} is
stated for `$N\ge2$`, the range of \texttt{bo-lastparticle})". Extending Statement 2 to `N = 1` is optional.

**m3. Rank and the choice of `V`.** The level depends on the space on which `T_N(f)` is formed: at a pure state `Q_0` it is
`f(Q_0)` for `V = supp ρ` and `B_Nf(Q_0)` for any larger `V`. So `L_N^T(f;·)` jumps where the rank drops, although both
bounds survive. *Add after \eqref{eq:bot-round}:* "The proofs of the lower side, of \eqref{eq:bot-round} and of the bound
`$b_N$` never use that `$\rho$` has full rank on `$V$`. They hold on any space `$V\supseteq\supp\rho$`, with `$r=\dim V$`
and the operators formed on that `$V$`; the level itself depends on this choice."

**m4. Statement 3 can use the accepted sharpening.** `nodes/bo-lastparticle-sharp.tex`, Statement 4 (accepted 2026-12-09),
allows `min{2, (2+√2)(r−1)k/N}` in place of `min{2, 2k(k−1)θ_N + 4rk(k−1)/(N−1)}`, linear in `k` instead of quadratic. *Add
after \eqref{eq:bot-poly}:* "By \texttt{bo-lastparticle-sharp}, Statement~4, the second minimum may be replaced by
`$\min\{2,(2+\sqrt2)(r-1)k/N\}$`, which is linear in `$k$`."

**m5.** "On the circle", linear cost: "zero only at the centre" is false for a single `b` (take `b` orthogonal to `m`).
*Replace by* "zero for every `$b$` only at the centre".

**m6.** Statement 2, step ⟨2⟩1: "given `z`, this is the same conditional law" is too strong, since the law of `w` depends on
the decomposition. *Replace by* "given `$z$`, the mean of `$P_w$` is the same, and only this mean is used below"
(`bo-lastparticle`, remark "Other decompositions").

**m7.** Check, "A general qutrit": it cites `al-grid`, Statement 4, which is an unreviewed draft. Nothing rests on it, because any
ensemble of mean `σ` gives the upper bound. Add "(draft; only the ensemble is used, not its covering radius)".

**m8. For the orchestrator.** The `dag.md` row lists only `bo-lastparticle` as a dependency. The proofs also use `fd-fock`,
`bo-lift` (Statement 1), `rf-duality` (Statement 1) and `rf-continuity`; Statement 5 is not in the row's one-line statement.

## The two standards
**Elementary.** Undefined: `|±⟩` (M1). `Beta(a,b)` is used in Statements 4 and 5 and in the dictionary without a definition;
add at its first use "(the law on `[0,1]` with density proportional to `u^{a−1}(1−u)^{b−1}`, of mean `a/(a+b)`)". Everything
else is in the dictionary or defined on the spot.

**From the Book.** The sandwich (Statement 1) is the natural statement, and its proof is short. One definition can be
simplified: `m̂_f(t)` is the least concave function on `[0,1]` that is at least `m_f(√t)`. (The supremum of `E φ(X)` over
`E X ≤ t`, with `φ` nondecreasing, is the concave majorant of `φ` at `t`.) With this definition \eqref{eq:bot-mhat} needs one line: its right side
is, for each `h`, a concave function of `t` above `m_f(√t)`. The same holds for the equality when `m_f(√·)` is concave. I would adopt it;
it is not required.

## Checked

**By hand, every step.** Statement 1: `T_N(y_W)` from the slot permutations, the Husimi mean, the Beta law, `ε_N`. Statement 2: both
convex splittings, with `η_N` and `η̃_N` exactly the least admissible weights; the identity ⟨2⟩2; the comparison ⟨2⟩3.
Statement 3: `a_k`, the factor `κ`, the sharp case. Statement 4: the limit, the Gamma value, the ratio. Statement 5: the order
statistics, the coin argument, both bounds (m1).

**The points raised in the task.**
- *Exact mean, and its cost in `λ_min`.* Last-particle rounding has mean exactly `ρ` by (bolp-mean), and `b_N` contains no
  `λ_min`. `λ_min` enters only `η_N`, `η̃_N` and the condition `(N+r)λ_min ≥ 1` of the shifted marginal.
- *Rank-deficient `ρ`.* The bounds hold, also with `V` larger than the support (m3).
- *Smallest `N`.* Statement 1 holds from `N = 1`; so does Statement 2, although it claims only `N ≥ 2` (m2).
- *Continuous, not Lipschitz.* `m̂_f(t) → 0` uses only `m_f(h) → 0`; tested on Hölder costs below.
- *`b_N` on the circle.* Missing and partly denied (M2).

**Dependencies.** `fd-fock` (Eq. fdf-moment, step ⟨2⟩2 of the decomposition, Eq. fdf-roofs), `bo-lift` Statement 1,
`bo-lastparticle` (first statement, bolp-channel, the energy statement), `rf-duality` Statement 1, `rf-continuity` (part
without H3), and `rb-bosons` Statements 1, 3 are used as stated there. `rb-bosons` Statement 8 is not (M1, M2).

**Citations opened in `refs/`.** Chiribella Thm. 3, Eq. (13); Lewin–Nam–Rougerie Thm. 2.2, Eq. (2.8), and Eqs. (2.2)–(2.4);
Lieb–Solovej p. 2 and Eq. (4); van Cleemput et al., Result 1 (no rate); Tóth–Pitrik Eq. (S74): all as cited. Aschieri's
Prop. 11, Eq. (4.4) was read in the arXiv version of that chapter (2508.19968), where number and formula agree; the thesis itself was
not opened. The statement "not found in the sources read" was not tested by a new search.

**Own scripts** (`scratch/review-bo-toeplitz/`, importing nothing from `src/` or `test/`; numerical unless marked exact; each
under `nice -n 10 bin/light -- .venv/bin/python`):
- `check_levels.py`: `f = ±dist(·,Q_0)^{2a}`, `a` from 0.02 to 0.5, `r` = 2–5, `N` = 1–30, `ρ_δ` from rank one to
  `I/r`; level (convex envelope of the sector values) and roof in closed form. No violation of the left side of the sandwich, `−ε_N`, `b_N`,
  `η_N osc f` or the shifted bound. The largest `(R−L)/b_N` is 0.9555. The limit value of 4(ii) agrees for `r` = 2, 3, 5 and
  `N` = 1, 4, 30. Statement 5 (symmetry, monotonicity, closed form, both bounds): exact, `N ≤ 40`.
- `check_round.py`: last-particle rounding of condensates and of random pure and mixed states, `r = 2` (`N` = 1, 2, 3, 6) and `r = 3`
  (`N` = 1, 2, 4), seed 7, costs including `dist^{0.1}`. The smallest slack of \eqref{eq:bot-round} is 0.194, `N = 1`
  included. The identity ⟨2⟩2 holds to 3e-16. The errors of the mean (1.2e-3) and of `E dist²` (6e-4) are those of the sampling at
  `r = 3`. Statement 3: largest `‖T_N(f) − H_N‖/(a_kκ)` is 0.874; at `k = 1` the value `2(r−1)/(N+r)` is reproduced.
- `check_circle.py`: the two displays of M2 for three circle costs (one Hölder-½), three targets, `N` = 2, 4, 8: all 27 hold.
  The modulus of `F` was sampled, so this supports the text above; its proof is in that text. The LaTeX of M2 compiles with `nodes/macros.tex`.

**Author's scripts, rerun.** All three pass, and their text outputs equal the files in `runs/bo-toeplitz/` apart from the header
line. They write to `scratch/bo-toeplitz/` by default; `runs/` was not touched.

**Numbers compared with `runs/bo-toeplitz/`.** 0.557 and 0.594; −0.0231, 0.391 and 0.0588 at `N = 30`; 0.13995 and 0.3145; 427
programmes with 3 flagged; 0.571, 0.659, 0.742; 0.15728 and 0.15628: all agree.

**After judging:** I read `reviews/bo-toeplitz-attack.md` and `-response.md`. The attack found no false statement. Neither file
notices M1, M2 or m1, all of which are in text added in answer to the attack.

## Round 2
Reviewer: Claude Opus 5.6 (the round-1 reviewer). Read: the change in 516c512, the sentences around it, the head, the
opening, "On the sphere" and the closing remarks.
Verdict: ACCEPT

M1 and M2 are repaired, and the round-1 texts are in the right places. One old sentence now contradicts the circle paragraph (n1), and one
of my own round-1 texts was imprecise (n2). No blockers, no majors.

### Minor issues, with replacement text

**n1. "On the sphere", last sentence: it still says that the circle lacks one half of the sandwich.** *Replace* "Unlike the
circle, the sphere has both halves of the sandwich, because its condensates do make a measurement
(\texttt{bo-lastparticle}, step `$\langle1\rangle1$` of the first proof)." *by* "On the sphere both halves of the sandwich hold for
every continuous cost, because all condensates together make a measurement (\texttt{bo-lastparticle}, step
`$\langle1\rangle1$` of the first proof); on the circle the left half, as a bound on the rebit roof, uses the harmonic
extension above."

**n2. The note after \eqref{eq:bot-poly} (my text m4).** The display has only one minimum, not two. At `k = 1` that minimum is
zero, and the replacement would be worse. For `2 ≤ k < N` the replacement is valid and never larger, since
`4rk(k−1)/(N−1) > 4(r−1)k/N` (both may be capped at 2). *Replace the sentence by* "By \texttt{bo-lastparticle-sharp}, Statement~4, for `$2\le k<N$` the
minimum may be replaced by `$\min\{2,(2+\sqrt2)(r-1)k/N\}$`, which is never larger and is linear in `$k$` below its cap; at `$k=1$` the minimum is
zero."

**n3. The note on larger `V`.** True, and in the right place. The cost must live on the larger space too. *Replace* "and the
operators formed on that `$V$`;" *by* "`$f$` a continuous cost on the rays of `$V$` and the operators formed on that `$V$`;".

**n4. Circle paragraph, the equality of roofs.** Only one direction is argued. *Replace* "gives a circle law with Bloch
number `$m$` and the same cost, so" *by* "gives a circle law with Bloch number `$m$` and the same cost, and a circle law is
itself a sphere law, with the same cost since `$F=f$` there; so".

**n5. Remark "What is established", on landing.** *Replace* "``Established'' means proved in this node, not yet reviewed."
*by* "``Established'' means proved in this node.", and set the status in the head to `accepted`.

**Optional.** The left half on the circle has a direct reading, worth one sentence after the display: "The left inequality is
one experiment: measure `$\Gamma$` with all condensates and draw a point of the circle from `$\pi_u$` at the outcome; the law
of that point has Bloch number `$Nm/(N+2)$` and cost `$\Tr(T_N(F)\Gamma)$`."

### Checked
- **Uniform-measure clause.** Right: `𝕋_N(c) = I` for the uniform measure, so the average is `D_aD_a† = diag(b_{N,j})`.
- **`bo-lastparticle-sharp`, Statement 4.** It covers `1 ≤ k ≤ N` and may be used as `b` in (bolp-energy), whose right side is
  `bκ`. So its use here is justified, with n2.
- **The bracket, second derivation.** For feasible `Γ`, `Tr(T_N(F)Γ) = ∫F p_Γ dν = ∫f dλ`, where `λ = ∫π_u p_Γ dν` is a circle
  law. Its Bloch number is the Husimi mean of `n_z + i n_x`, which is `Nm/(N+2)`. This gives the left half with no roof on the
  sphere. For the upper half, last-particle rounding of `Γ` followed by `π_u` is a circle law of Bloch number `m` and cost at most
  `Tr(T_N(F)Γ) + b_N`.
- **The bracket, an example** (`scratch/review-bo-toeplitz/check_circle2.py`, new code, numerical levels). `f = cos 2θ`, so
  `F = n_z² − n_x²`, with rebit roof `2z² − 1`, exact modulus `4h√(1−h²)` up to `h = 1/√2` and 2 beyond, and
  `T_N(F) = 4(J_z² − J_x²)/((N+2)(N+3))`. By hand at `N = 1`: `T_1(F) = 0`, so the left half reads `2z²/9 − 1 ≤ 0`. At `N = 2`,
  `m = 0`: the state `(|01⟩+|10⟩)/√2` gives the level `−1/5`, against the roof `−1`. For `N` = 1 to 24 and seven targets, up to
  `|m| = 0.995`, all three inequalities hold; the smallest slack is 0.071. The direct form was confirmed to rounding on a random
  real state at `N = 3`.
- **Remaining sentences.** The head, the opening and "Is this the natural form?" say nothing that contradicts the circle
  paragraph; only n1 does.
- **Novelty.** The node calls nothing new outright; it says "not found in the sources read (a partial search)". I found nothing
  against that in `explore/prior-art/`, `refs/README.md` or the reviews of `bo-rate`, `al-grid` and `rf-fisher`. I made no new
  literature search.
