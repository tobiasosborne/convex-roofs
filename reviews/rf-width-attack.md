# Attack on rf-width (wave 3, plan item A4)

Attacker: Claude Opus 5.5 (preparation for the review; not the verdict). Written 2026-12-08, about 11:45Z.
Files read: `nodes/rf-width.tex` (draft), `dictionary.tex`, `reviews/REVIEWER.md`,
`waves/wave-03-tasks/_reviewer-common.md`, `waves/wave-03-tasks/rf-width.md`, `nodes/rf-duality.tex`
(Statements 1, 2 and 5), `test/rf-width/check_rf-width.py`, `runs/rf-width/`, and the local copies of
Sukhorukova–Ugon–Yost (arXiv:1708.09743), Uhlmann (2010, Prop. 3.5) and Jiao–Venkat–Han–Weissman
(arXiv:1406.6956, Lemma 10). I did not read `session/` or `plan/drafts/`.

**Bottom line.** I found no false statement. Every step of (i)–(v) checks out by hand. My own code
(it shares nothing with the author's) checks them on the qubit and on four qutrit costs, including
two non-smooth ones. The Chebyshev step on rays, the concavity route
`w(ρ) ≥ 2a·t_* ≥ 2aλ_min/λ_max(σ_*) ≥ 2aλ_min` and both sharpness examples are correct. The qutrit
bump confirms `a = (1−δ)/2` and `w(ρ) = λ_min`. The findings are about citations, prior work,
notation and wording:

| # | Kind | Title |
|---|---|---|
| 1 | standards (major, rule 7) | A closer prior result is in `refs/` and not cited: Jiao et al., Lemma 10, is the one-variable form of `max_σ w = 2a` |
| 2 | constant (citation) | "At most `r²` rays" is cited to `rf-duality` Statement 1, which gives `r²+1`; the count `r²` is Statement 5(b) |
| 3 | standards | Notation clashes with the dictionary (`t_*`, `e`, `d`, `F_±`); `λ_max` is not a dictionary symbol; jargon in the last remark |
| 4 | gap (minor) | The qubit paragraph says "*The* best observable", but the node does not claim or prove uniqueness |
| 5 | standards (clarity) | The deviation sets `E_±(W)` do depend on `W`; only their hulls' intersection does not. The node is right, but should show it |
| 6 | nit | The "What is and is not established" remark says "Not settled here … It can:" |
| 7 | nit | The check's "independent" pair LP is the LP dual of the first one, so their agreement is automatic |
| 8 | nit | "First statement" is ambiguous; a comma followed by a capital "If" |
| — | From the Book | A shorter separation step; Chebyshev's criterion is an "iff" in one line; an `r²+1` total atom count |

---

## 1. Prior result not cited — standards (major, CLAUDE.md rule 7)

The remark "Closest prior results" says the node adds "the identity `max_σ w_f(σ) = 2a_f` with all
its equality cases". The local copy `refs/jiao-2015-minimax-functionals-1406.6956/paper.txt`
(Jiao, Venkat, Han, Weissman) has this at lines 1412–1425:

> Lemma 10. For any given positive integer L > 0, there exist two probability measures ν0\* and ν1\*
> on [0, 1] that satisfy […] 1) ∫ t^l ν1\*(dt) = ∫ t^l ν0\*(dt), for l = 0, 1, …, L;
> 2) ∫ t^α ν1\*(dt) − ∫ t^α ν0\*(dt) = 2E_L[x^α]_[0,1], where E_L is the distance in the uniform norm
> […] to the space poly_L […] The two probability measures […] can be understood as the solution to
> the optimization problem of maximizing ∫ t^α ν1 − ∫ t^α ν0 with the constraint that [the moments
> agree]. Wu and Yang [27] gave an explicit construction […] from the solution of the best polynomial
> approximation problem.

Replace "two laws with the same first `L` moments" by "two laws on rays with the same mean
`∫P dμ`" (the matrix entries of `P` play the role of the moments). Then this is exactly
`max_σ w_f(σ) = 2a_f`, together with the reading of the extremal pair through best uniform
approximation. The node's own last remark says it is the classical duality "distance to a subspace
= largest pairing with a unit-mass annihilating measure". So the identity is not new. What is new
is the setting (rays of `V`, a matrix-valued first moment), the reading through roofs, the equality
cases (the face `conv E_+ ∩ conv E_-`), and the transfer to a given `ρ` with `λ_min`.

*Fix:* cite Jiao et al., Lemma 10 (and, through it, Wu–Yang). Restate "what this node adds"
accordingly. Also soften "Their domain is a box or a finite set of points, which excludes the set of
rays" about Sukhorukova et al. Their §2.1 starts from an arbitrary compact `Q ⊂ R^d` (paper.txt
l. 97). The subdifferential argument, eqs. (5)–(6), works on any compact set, so the rays are not
really excluded. Only the stated setting of the theorems is a box or a finite set. I checked
Sukhorukova Thm. 2.2 and Thm. 2.3, and the sign convention of their `E^±(A)` (approximation minus
function, l. 136–140). The node quotes all three correctly.

## 2. The count `r²` is cited to the wrong statement — constant / citation

The node header says "an optimal ensemble needs at most `r²` rays", citing `rf-duality`, first
statement. Step ⟨1⟩6⟨2⟩3 says "by rf-duality, first statement, … both can be chosen with at most
`r²` rays". But `rf-duality` Statement 1(a) and (c) give **`r²+1`** (`nodes/rf-duality.tex`
l. 60, 67, 113). The count `r²` is **Statement 5(b)**: "some optimal law is an ensemble of at most
`r²` rays with independent projectors" (l. 371). Statement 5 is stated under H1 for a full-rank
mean. It applies here because the step works on `supp σ`, where `σ` has full rank. It applies to
`−f` for the highest law. So the claim in (iii) is true, but only with the right citation. With
the citation as written, the constant would be `r²+1`.
*Fix:* cite Statement 5(b), applied on `supp σ` to `f` and `−f`, in both places. The count is in
fact `rank(σ)²`.

## 3. Notation and jargon — standards

* `t_*` is already a dictionary symbol: in the two-qubit model, `F(s) = h_2(t_*)` with
  `t_* = ½(1−√(1−s²))`. The node's proposed entry says "`t_*(ρ,σ)` is local to this node" and does
  not list this clash. Its "Clashes" sentence lists only `a` and `w`.
* `e` is used for the unit eigenvector of `Q` (⟨1⟩8⟨2⟩3–4), but the dictionary uses `e(W)` for the
  minimum of `g_W`. `d` is a cost in ⟨1⟩3, but the binding clash table says "`d` is `g_{φφ}`".
  `F_±` are sets of rays in ⟨1⟩5, but the dictionary has `F_ρ` (the ray map) and `F(s)`. All three
  are local, so these are minor, but they should be declared or renamed.
* `λ_max(σ_*)` is used in (iv) and (v) without a definition. The dictionary reserves
  `λ_min` for `ρ` and writes `λ_low(H)` for other operators; it has no largest-eigenvalue symbol.
  Write `‖σ_*‖_op`, which is a dictionary norm, or propose an entry.
* The remark "Is this the natural form?" uses "signed measure", "total mass" (of a signed
  measure), "Hahn–Banach duality", "Chebyshev's alternation" and "Bloch-ball form", none of them
  defined. It is a remark, not the proof, so the harm is small. But the elementary standard asks
  for one sentence that says what a signed measure is here: `c(μ_+ − μ_-)`.
* Undefined notions in the proof itself: none found. Compactness is defined in `rf-duality`;
  `conv`, `t_*` and `E_±` are defined locally; `osc` and `supp` are in the dictionary.

## 4. "The best observable" in the qubit paragraph — gap (minor)

The paragraph after the proof says "The best observable is `y_W = −(1−δ)/2 + (1−z)/2`". The final
remark says "Uniqueness of the best observable is not claimed". The claim happens to be true. Let
`W'` be any best observable and `σ_0 = (0,0,−1+2δ)`. Every law on the circle `E_-(W)` with mean
`σ_0`, for example the uniform circle law, is a lowest law at `σ_0`. By (iii) it gives full mass
to `E_-(W')`, so the whole circle lies in `E_-(W')`. In the same way both poles lie in `E_+(W')`.
So `y_{W'} − y_W` is affine, vanishes on the circle and at a pole, and is therefore zero.
*Fix:* add this argument, or write "a best observable".

## 5. The deviation sets depend on `W` — standards (clarity), no error

I attacked the claim that the deviation sets do not depend on the best observable. The node claims
only that `conv E_+(W) ∩ conv E_-(W)` does not depend on `W`, and its proof of that is right
(⟨1⟩6⟨2⟩1–⟨2⟩4: the set equals `{σ : w(σ) = 2a}`). The sets `E_±(W)` themselves do depend on `W`.
Here is a qubit example. Let `f` be the sum of cones `max(0, 1 − 2|n − e|)` at `e = ±e_z` and at
`e = e_y`, minus the same cones at `e = ±e_x`. The supports are disjoint and `‖f‖_∞ = 1`. The point
`I/2` lies in `conv{±e_z} ∩ conv{±e_x}`, so `w(I/2) ≥ 2`, and with (ii) this gives `a = 1`. Hence
both `W = 0` and `W = ½Y` are best observables, with
`E_+(0) = {±e_z, e_y}` but `E_+(½Y) = {±e_z}`, and `E_- = {±e_x}` for both.
(`scratch/attack-rf-width/targeted.py`, part (A), checked on 2·10⁶ random rays: max and min of
`f − y_W` are `±1.000000` for both; `W = −½Y` gives max `1.5`.) Both intersections are `{I/2}`, as
(iii) says. The extremal laws at `I/2` sit on `E_+(0) ∩ E_+(½Y) = {±e_z}`.
*Suggestion:* the proposed dictionary entry "deviation sets `E_±(W)`" should say they depend on `W`.
Add this example (or a sentence) after (iii), next to "Uniqueness … is not claimed".

## 6. Self-contradictory sentence — nit

The remark "What is and is not established" says: "Not settled here: whether
`w_f(ρ) ≥ 2a_f max t_*` … can be strict, beyond the trivial cases. It can: for `f = y_Z²` …". The
example is correct. I checked `w = 1 − z²` against `2at_* = 1 − |z|` at `z = 0.2, 0.5, 0.8` by grid
LP (`targeted.py` (B): grid widths 0.96, 0.75, 0.36, exactly `1 − z²`). So the question is settled,
and the sentence should read "The bound … can be strict: for `f = y_Z²` …".

## 7. The check's pair LP is not independent — nit

The Check paragraph calls the pair LP a "second, independent linear programme". It is the LP dual
of the Chebyshev LP on the same grid, as the script's docstring says ("by LP duality the two must
agree"). So the agreement "a grid = pair LP/2" in `runs/rf-width/summary.txt` is a property of LPs,
not evidence for (iii). The evidence is `a_grid ≈ a_up` (grid against `10⁶` random rays), which the
script also reports. Say so. Minor inconsistency: the docstring gives "LP feasibility 1e-9"; the code
uses 1e-10 (`LP_OPTS`) and `TOL_LP = 1e-9`, and the node says `10^{-10}`.

## 8. Small text points — nit

* "`rf-duality`, first statement": the accepted node opens with an unnumbered "Nearest point (a
  lemma)". Write "Statement 1".
* In "Is this the natural form?", "…`\min(f-y_{W_2})\}$,` If one exchanges…" has a comma followed
  by a capital letter.

## From the Book (suggestions, not defects)

* **⟨1⟩4 can be one line.** `C_+ − C_-` is compact and convex and does not contain `0`. Apply the
  nearest-point lemma of `rf-duality` (already accepted) with `b = 0`. It gives `D` with
  `Tr(D(Y_+ − Y_-)) ≥ ‖D‖² > 0` for all `Y_± ∈ C_±`. The rest is the same shift by `cI`.
* **Chebyshev's criterion is an "iff", for free.** If `conv E_+(W) ∩ conv E_-(W)` contains some
  `σ`, then for that `W` the argument of ⟨1⟩6⟨2⟩1 gives `w(σ) ≥ 2‖f − y_W‖_∞`, and (ii) gives
  `≤ 2a`. So `W` is best. Stating "`W` is a best observable iff the two hulls meet" makes (iii)
  symmetric and is the exact quantum form of Sukhorukova Thm. 2.2. The remark "proves the needed
  half" then becomes "proves both halves".
* **Atom count.** At *some* state of largest width, a highest and a lowest ensemble together need
  at most `r²+1` rays in total, not `2r²`. Here is the argument (unproved in the node; I checked it
  only numerically). On `E_±` the objective `Σp_if(P_i) − Σq_jf(Q_j)` equals `2a` for every
  feasible pair, and the feasible pairs are cut out by `r²+1` independent linear equations (equal
  means, and `Σp = 1`). A basic solution therefore has at most `r²+1` nonzero weights. My LPs
  return exactly `5 = 2²+1` atoms for the qubit and `10 = 3²+1` atoms for each qutrit cost. This
  is the classical fact that an extremal annihilating measure has at most `dim + 1` points. It is
  optional.
* The statement is natural as it stands. With finding 1 fixed, the honest headline is "the
  classical moment-matching duality, with the mean of a random ray as the moment, and its transfer
  to a given `ρ`". The constant `λ_min` is sharp *for every* `ρ` of rank `≥ 2` (the bump is
  centred on a `λ_min` eigenvector of `ρ` itself), which is stronger than "cannot be enlarged" and
  worth one clause.

---

## Checked (what, how, numbers)

**By hand.** I checked every step of the proof.
* (i) Follows from `rf-duality` 1(b)–(d).
* (ii) ⟨2⟩2: the bound `‖W‖_op ≤ 2‖f‖_∞` holds. ⟨2⟩3: the midpoint shift is right.
* ⟨1⟩3: compactness of `conv E` and the step "mass on `E` ⇒ mean in `conv E`" are right.
* ⟨1⟩4: the separation, and `y_A ≥ ½‖D‖²` on `E_+`, are right.
* ⟨1⟩5: the three ray cases, `t < η/B`, and strict `< a` at every ray (hence for the maximum on the
  compact set of rays) are right. The cases `E_+ = ∅` and `E_- = ∅` are covered.
* ⟨1⟩6: the Markov argument for "full mass on `E_±`" is right, and so is `W`-independence through
  `{w = 2a}`.
* ⟨1⟩7: `t = 1` forces `ρ = σ_*`. `t_* ≥ λ_min/λ_max(σ_*)` holds because `σ_* ≤ λ_max(σ_*)I_V ≤
  (λ_max/λ_min)ρ` on `V`.
* ⟨1⟩8: both bump inequalities hold: `f_δ ≤ y_Q` for `q ≥ 1−δ` iff `q ≤ 1`, and the Fourier rays
  have `|⟨e|v_k⟩|² = λ_min ≤ ½ ≤ 1−δ`. `t_* = λ_min/(1−δ)` because `δ ≤ 1−δ`.
* The remark's minimax formula is right: the inner maximum is `λ_max(W_1−W_2)`, and
  `λ_max(D) + max(g_2 − y_D) ≥ max g_2` gives the outer minimum `2a` at `W_1 = W_2`.
* The `f = 1` claim about traceless `W` is right: the numerical range of a traceless `W` contains
  `0`, so `‖1 − y_W‖ ≥ 1`.
* Working on `V`, not the ambient space, is essential, and the node does so. For `f = |⟨e_3|z⟩|²`
  on `C³` and `ρ` supported on `span(e_1,e_2)`, `w(ρ) = 0` while the ambient `a > 0`.

**Author's script.** I ran
`bin/light -- .venv/bin/python test/rf-width/check_rf-width.py` (38 s, "all checks passed").
`runs/rf-width/summary.txt` was byte-identical to the committed one, and the JSON differed only in
`commit`. The run rewrote the author's JSON (only the `commit` field changed); I restored the
original file, and `git status` shows `runs/rf-width/` clean.

**My scripts** (`scratch/attack-rf-width/`, sharing no code with `test/rf-width/`):

* `attack.py` (`attack-qubit.json`, `attack-qutrit.json`, `attack-qutrit.txt`). It samples random
  rays as Gaussian vectors in `C^d` and works with Hermitian `W` in an orthonormal basis.
  `a_lo` comes from a Chebyshev LP with a cutting-plane loop; it is a lower bound. `a_hi` comes
  from `10⁵–2·10⁵` fresh rays plus Nelder–Mead refinement; it is a numerical upper bound. The
  pair from the LP duals is a rigorous lower bound for `w(σ_grid)`. The width at `ρ` is bracketed
  by a grid LP (lower) and the dual witnesses with refined residuals (numerical upper). The seed is
  `20261208+7`.
  * Qubit `z²`: `a ∈ [0.50000000, 0.50000000]`, pair/2 `0.5`, 5 atoms. At 6 random states the
    lower bound is confirmed with ratio `w/(2λ_min a)` from 2.01 to 3.44. The upper bound is not
    refuted (`w_lo ≤ 2a_hi`).
  * Qutrit, four costs, 6 states each with `λ_min` from 0.03 to 0.32 (24 states). For every state
    `w_lo ≥ 2λ_min a_hi` (confirmed), `w_lo ≤ 2a_hi`, and `w_hi ≥ t_*(ρ,σ_grid)·pair`, the
    rigorous form of the middle bound (not refuted). Every extremal atom sits on `E_±` to
    `≤ 3·10⁻¹²`, and every pair has 10 atoms.
    * `Tr(AP)²` with random `A`: `a ∈ [3.3796, 3.3992]`, ratios 2.17–6.13.
    * A random degree-2 cost `⟨z⊗z|K|z⊗z⟩`: `a ∈ [1.3848, 1.3990]`, ratios 2.84–8.87.
    * `min_j dist(P, Q_j)` over 4 random rays (non-smooth): `a ∈ [0.38648, 0.39088]`, ratios
      2.46–13.25.
    * `|Tr(AP)|` (non-smooth): `a ∈ [1.2401, 1.2538]`, ratios 1.67–6.68. The tightest case is the
      middle bound at `λ_min = 0.3211`, with `w ∈ [1.3443, 1.3526]` against `t_*·pair = 1.3433`.
  * The qutrit `a` brackets are about 1% wide: the cutting plane on `CP²` was stopped after 6
    rounds, which is numerical, not certified. No comparison came close enough for that gap to
    matter.
* `targeted.py` (`targeted.txt`).
  * (A) The non-uniqueness example of finding 5.
  * (B) The remark's `1 − z²` (finding 6).
  * (C) The qutrit bump with `δ = 0.3` and `Q = |e_3⟩⟨e_3|`.
    * The grid `a` is `0.35000000`, against the exact `(1−δ)/2 = 0.35`. The residual of
      `W = Q − 0.35·I` on `5·10⁵` random rays lies in `[−0.349999, 0.350000]`.
    * For `ρ = diag(0.8, 0.15, 0.05)`, `diag(0.5, 0.3, 0.2)` and `diag(0.4, 0.3, 0.3)`, the grid
      width equals `λ_min` to `4·10⁻¹³`, and the numerical upper bounds are within `2·10⁻⁴`.
    * For `r = 3` the largest-width states form the whole face `{(1−δ)Q + δτ : τ a state on Q^⊥}`.
      Two block-diagonal members have width `0.7000` (upper bounds `0.70010` and `0.70012`), while
      a coherent state with `⟨Q⟩ = 1−δ` has width in `[0.5518, 0.5708] < 0.7`. This is consistent
      with (iii), since `conv E_+` is the block-diagonal states. The node's `σ_*` is one point of
      this face, and the face does not change `t_*` (the `Q`-block binds).

**Commands.**
* `bin/light -- .venv/bin/python scratch/attack-rf-width/attack.py qubit` (72 s)
* `bin/light -- .venv/bin/python scratch/attack-rf-width/attack.py qutrit` (8 min)
* `bin/light -- .venv/bin/python scratch/attack-rf-width/targeted.py` (about 1 min)
