# Review of sh-series — round 1
Reviewer: Claude Opus 5.6 (same family as the author, Opus 5.5)
Verdict: FIX NEEDED

**Two sentences outside the proofs are false:**

- "What is not established" (1): "`max_λ v_λ` is below 6.9" for `d_A ≤ 4`, `L ≤ 20`. At `L = 3`, `d_A = 4`, `λ = (1,1,1,1)` it
  is `(2 + 4/2 + 8/3)/ln 2 = 9.618` (major 2).
- "What is known": the sector form is called new. It is in van Cleemput–Gühne–Rico (2026), a paper the project already cites
  and this node does not (major 1).

**The draft is complete:** five statements, each with a full proof, and a check that reproduces. All five statements are true
as stated and I found no gap in a proof. The repairs concern what is claimed around them. All replacement texts are below.

The node leaves open whether the operator is positive and how large its spread is. I settle part of this under "Proposed
addition": for two qubits both follow from a closed formula, and in general the operator is **not** positive. That addition is
mine and nobody else has read it, so it needs its own check before it enters the node.

## The points the task asked to attack

1. **A smaller constant in the tail bound.** The plan's `d_A` becomes `k − 1` (node, correct) and asymptotically
   `c_* (k−1)`, `c_* = 0.2815` (node, correct, and sharp). At finite `L` the node's `c_*/L` can be replaced by
   `c_*/(L + 1/2)` at no cost (minor 2).
2. **Zero eigenvalues.** Handled correctly. `Tr[σ(I−σ)^j]` gives them weight zero, `T_L(0) = 0`, and the projector `Π_σ` in
   Eq. (sh-crude) is needed: without it each zero eigenvalue would add `1/((L+1) ln 2)`.
3. **Positivity and norm.** Statement 2 claims neither positivity nor a sharp norm, which is right. The bound
   `(1/ln 2) Σ_{j≤L} 2^j/j` is attained at a single column, so it is the exact norm when `d_A, d_B ≥ L + 1`.
   Positivity fails in general: `ln 2 · v_λ = −19109/5544 = −3.447` at `λ = (2^6)`, `L = 11`, `d_A = 6` (exact, two methods).
4. **Against `bo-schur` and `bo-formation`.** See minor 5. As proved upper bounds on the gap at `d_A = 2`, and given the spread bound of
   the proposed addition, Statement 3 beats `bo-formation` at every size I tried except `N = 100`, `r = 4`, where the node's own
   form exceeds the trivial value 1. The accepted `bo-rate` is better than both from `N = 10^3` on.

## Blockers
None.

## Major issues

**1. The closest prior result is missing, and one item called new is in it.** van Cleemput, Gühne and Rico
(arXiv:2610.37785, in `refs/`), Eq. (13) with (10), writes any symmetric polynomial of the entanglement spectrum as
`Σ_λ c_λ s_λ`. Eq. (15) reads it with `O_P = Σ_λ (c_λ/f^λ) Π_λ` on Alice's copies. Eq. (17) minimises it over the symmetric
subspace at fixed first marginal. That is Eq. (sh-sector) and the polynomial level of Statement 3, plus a partial-transpose
condition. Their Eq. (22) puts the best polynomial of degree at most `k` below the entropy, so `S_L` is an explicit feasible
point of it. `bo-formation` cites this paper for the same reason. Statement 5(i) also overlaps an accepted node,
`rb-formation`, Statement 2, which has the Fourier series, the same lower bound and a better upper bound.

Replace, in the remark "What is known, and what this node adds", everything from "New here, as far as the sources read go:"
to the end of the remark by

```tex
Van Cleemput, G\"uhne and Rico (2026, arXiv:2610.37785), Eqs.~(10), (13) and (15), read any symmetric
polynomial of the entanglement spectrum by a combination $\sum_\lambda(c_\lambda/f^\lambda)\Pi_\lambda$ of
Alice's type projectors. Their Eq.~(17) minimises it over states on the symmetric subspace with first
marginal $\rho$ (and positive partial transposes), and their Eq.~(22) maximises over all polynomials of
degree at most $k$ below the entropy. So the sector form \eqref{eq:sh-sector} and the levels of
\eqref{eq:sh-levels} are theirs in kind, and the cut entropy $S_L$ is one explicit polynomial admissible
in their Eq.~(22) at $k=L+1$. On the circle, \texttt{rb-formation}, Statement~2, has the Fourier
series of $h_2$, the lower bound of the fifth statement, part~(i), and a sharper upper bound.
Not found in the sources read: the product form $(I-F_{01})\cdots(I-F_{0j})$, which reads
$\Tr[\sigma(I-\sigma)^j]$ directly; the character formula for the $w_\lambda$ of the cut entropy; the sharp
constant $c_*(k-1)$; the obstruction on any $V$ holding a product and an entangled vector; and the
explicit error of the Chebyshev cut for every $V$.
```

Add to the head, after "Prior work:": `van Cleemput--G\"uhne--Rico (2026), Eqs.~(13), (15), (17), (22);` and add
`\texttt{rb-formation}, Statement~2` to the dependencies.

**2. A false number in "What is not established" (1).** The run file lists only `L = 1, 2, 4, 8, 12, 16, 20` for three and four
rows, so the author did not see `L = 3`. My values for `d_A = 4`, `L = 1..5`: 2.885, 5.771, 9.618, 6.883, 5.487. The claim "for `L ≥ 8` it decreases
with `L`" is false as well: for `d_A = 4` the maximum rises from 2.883 at `L = 10` to 3.034 at `L = 11`, and for `d_A = 3` from
2.178 at `L = 7` to 2.238 at `L = 8`. Replace the whole of item (1) by

```tex
(1) For $d_A\ge3$ the only proved bound on $\Delta_L(d_A)$ is the crude
$\frac1{\ln2}\sum_{j\le L}2^j/j$, which makes \eqref{eq:sh-levels} useful only for $N\gg2^L$. It is attained
when $d_A\ge L+1$: on the single column $\lambda=(1^{L+1})$ every swap acts as $-1$. In exact rationals, for
$d_A\le4$ and every $L\le20$, all $v_\lambda\ge0$, with the value $0$ only at $\lambda=(L+1)$; the largest
value is $9.618$, at $L=3$ and $\lambda=(1,1,1,1)$, and at $L=20$ the maxima are $1.10$, $1.86$, $2.50$ for
$d_A=2,3,4$, above $\log_2d_A$. The maximum is not monotone in $L$. Nonnegativity fails for more rows:
$v_\lambda\ln2=-19109/5544$ at $\lambda=(2,2,2,2,2,2)$, $L=11$. A bound of order $\log_2d_A$ at fixed
$d_A\ge3$ is not proved.
```

The numbers are in `scratch/review-sh-series/sectors.txt` and `check_neg.py`. The author's script should list every `L ≤ 20`
for three and four rows, so that `runs/sh-series/` carries them.

## Minor issues and nits

**1. No paragraph "On the circle"**, which `CLAUDE.md` requires. Insert before "Check":

```tex
\paragraph{On the circle.}
Take the pure rebits $\cos(\theta/2)\ket{00}+\sin(\theta/2)\ket{11}$ (dictionary, ``The rebit''). Alice's spectrum is
$\tfrac12(1\pm\cos\theta)$ and the entropy is $f(\theta)=h_2(\sin^2(\theta/2))$. The cut entropy is
\[
 S_L(\theta)=\frac{\sin^2\theta}{4\ln2}\sum_{j=1}^L\frac{(1+\cos\theta)^{j-1}+(1-\cos\theta)^{j-1}}{j\,2^{j-1}},
\]
a trigonometric polynomial of degree $2\lfloor(L+1)/2\rfloor$ with even frequencies only;
$S_1=(1-\cos2\theta)/(4\ln2)$. The first statement reads $0\le f-S_L\le1/((L+1)\ln2)$, with
$L\max_\theta(f-S_L)\to c_*/\ln2$. For the second and third, let $N$ bosons occupy $\ket{00},\ket{11}$, $n$ of them in
$\ket{11}$. The Hamiltonian of $S_L$ is diagonal in $n$, and at $L=N-1$ its entries are
\[
 b_n=\frac1{\ln2}\Big(H_{N-1}-\frac nNH_{n-1}-\frac{N-n}NH_{N-n-1}\Big),\qquad H_m=\sum_{i=1}^m\frac1i,
\]
(a term with $n=0$ or $n=N$ in front is absent). The level is the least $\sum_np_nb_n$ under the two constraints of
\texttt{rb-formation}, Statement~3, whose $b_n$ is the Schur yield instead. The fourth statement is one line here: by
\texttt{rb-formation}, Statement~2, $\hat f_\ell=-1/(\abs\ell(\ell^2-1)\ln2)$ at every even $\ell\ne0$, so infinitely
many Fourier coefficients are nonzero and $f$ is no trigonometric polynomial. The fifth, part~(i), is that Statement~2:
the least uniform error at degree $L$ lies between $T_{2L}/4$ and $T_L$, where
$T_L\le\frac1{2\ln2\,(d+1)(d+2)}\big(1+\frac2{d+3}\big)$ and $d=2\lfloor L/2\rfloor$.
```

I checked the displayed `S_L`, its degree (`L ≤ 8`), the `b_n` (`N ≤ 39`) and the Fourier coefficients (`ℓ ≤ 20`) numerically.

**2. `L` can be `L + 1/2` in the sharp bound.** `u ↦ y^u/u` is convex, so `y^j/j ≤ ∫_{j−1/2}^{j+1/2} y^u du/u`. In step ⟨1⟩4
write

```tex
\step{1}{4} $T_L(x)\le xE_1((L+\tfrac12)x)\le c_*/(L+\tfrac12)$ for $0<x\le1$.
\pf Put $y=1-x$. If $y=0$ then $T_L=0$. Otherwise $u\mapsto y^u/u$ is convex (its logarithm is), so its value at $j$ is at
most its mean over $[j-\frac12,j+\frac12]$, and
$\sum_{j>L}y^j/j\le\int_{L+1/2}^\infty e^{-u\ln(1/y)}\dd u/u=E_1((L+\tfrac12)\ln(1/y))$. Since
$\ln(1/y)\ge x$ and $E_1$ decreases, this is at most $E_1((L+\tfrac12)x)$. Finally
$xE_1((L+\tfrac12)x)\le c_*/(L+\tfrac12)$ by the definition of $c_*$.
```

and `(k-1)c_*/(L+\tfrac12)` in Eq. (sh-sharp) and step ⟨1⟩5. Checked on a grid for `L ≤ 60`.

**3. `Π^{(L+1)}` is used with two meanings.** In `K_L` it must project onto `Sym^{L+1}V`, or `K_L` does not act on that space;
in part (c) it projects onto `Sym^N(A⊗B)`. After the display of `K_L` add: "Here $\Pi^{(L+1)}$ is the projector onto
$\Sym^{L+1}V$; in part (c), $\Pi^{(N)}$ is the projector onto $\Sym^N(A\otimes B)$."

**4. The smaller side decides.** Alice's and Bob's types agree on `Sym^N(A⊗B)` (`bo-formation`, "Why `d_A ≤ d_B` is no loss").
So `λ` has at most `min(d_A, d_B)` rows and Statement 3 may use `Δ_L(min(d_A,d_B))`. Add this after the definition of `Δ_L`.

**5. Statement 3 and item (5) predate two accepted results.** `bo-lastparticle`, Statement 4, allows
`b ≤ (2+√2)(r−1)(L+1)/N`, linear in `L`. In Eq. (sh-levels) replace the line of `b` by

```tex
  b=\min\Big\{2,\ 2(x+\sqrt x),\ 6(L+1)x,\ (2+\sqrt2)\frac{(r-1)(L+1)}N\Big\},\quad x=\frac{rL}{N-1},
```

with "the third entry of $b$ only for $N\ge L+2$" below it, and in step ⟨1⟩3 of its proof add "and Statement 4" after "its
corollary". Replace item (5) by

```tex
(5) With bounded $\Delta_L$, the choice $L\approx\sqrt N$ in \eqref{eq:sh-levels} gives an error of order $\sqrt{(r-1)/N}$.
The Schur level has a better proved rate: \texttt{bo-rate} gives $\EF-L_N^S=O(\log N/N)$ with no
$\lambda_{\min}$. Whether the levels of the cut entropy also reach order $\log N/N$ or better is not proved.
```

Proved upper bounds on the gap at `d_A = 2`, each minimised over `L` or `k`. The first two columns use the spread bound of the
proposed addition. Numerical, `scratch/review-sh-series/bounds.txt`:

| `N`, `r` | sh-series as written | with `bo-lastparticle` 4 | `bo-formation` | `bo-formation` with it | `bo-rate` |
|---|---|---|---|---|---|
| 100, 2 | 0.739 | 0.249 | 0.997 | 0.687 | 0.370 |
| 1000, 2 | 0.251 | 0.061 | 0.494 | 0.273 | 0.054 |
| 10000, 2 | 0.098 | 0.017 | 0.232 | 0.099 | 0.007 |
| 100, 4 | 1.041 | 0.548 | 1.000 | 0.973 | 0.370 |
| 1000, 4 | 0.341 | 0.115 | 0.660 | 0.422 | 0.054 |

The levels themselves tell a different story. On `ρ_s`, `s = 0.8`, `E_F = 0.72193`, at the same matrix size `N + 1`
(numerical):

| `N` | `L_N^S` | `L_N^pol(S_{N−1})` |
|---:|---:|---:|
| 4 | 0.14018 | 0.51781 |
| 8 | 0.31629 | 0.63306 |
| 16 | 0.46761 | 0.68591 |
| 48 | 0.61682 | 0.71379 |
| 96 | 0.66468 | 0.71830 |

Both are lower bounds on `E_F`, and at every size tried the cut entropy is far closer. The node should say so, as numerical.

**6. Statement 5(i), upper bound.** Quote the sharper `T_L` of `rb-formation`, Statement 2: about 0.0017 against 0.0019 at
`L = 20`. The two problems are the same, since averaging over `θ ↦ −θ` turns a trigonometric polynomial into one in `cos θ`.

**7. Ekert et al. (2002)** is listed as fetched, but its folder is not on this machine (`refs/` is untracked). I did not check
Eq. (4). Jiao et al., Lemma 18, Eqs. (211)–(213), were read and are quoted correctly.

**8. Nit.** "approaching it" for `log₂ d_A` is an extrapolation from `L ≤ 20`; it is proved only for `d_A = 2`, by the addition.

## Proposed addition (mine, read by nobody else)

**The operator is an average over orderings, and for two qubits its spread is `1 + O(1/L)`.** Put `n = L + 1`,
`H_m = Σ_{i≤m} 1/i`, and for a list of counts `α` with sum `n`

`g(α) = H_{n−1} − Σ_{a: α_a>0} (α_a/n) H_{α_a −1}`.

*Claim A.* `ln 2 · S_L(σ)` is the mean of `g(α)`, where `α` counts the outcomes of `n` independent draws from the spectrum of
`σ`. With `H(α/n)` the Shannon entropy in nats, `H(α/n) ≤ g(α) ≤ H(α/n) + (k−1)/n`, `k` the number of nonzero counts.

*Proof.* `Tr[σ(I−σ)^j]` is the probability that the first draw differs from each of the next `j`. Given `α`, all orderings are
equally likely, so this probability is `Σ_a (α_a/n) C(n−α_a, j)/C(n−1, j)`. It remains to show
`Σ_{j≥1} (1/j) C(n−m, j)/C(n−1, j) = H_{n−1} − H_{m−1}`. At `m = 1` it is clear. Going from `m` to `m+1` lowers the left side by
`Σ_{j≥1} C(n−m−1, j−1)/(j C(n−1, j)) = (n−1)^{-1} Σ_{i≥0} C(n−m−1, i)/C(n−2, i) = 1/m`, since
`Σ_i C(R−M, i)/C(R, i) = (R+1)/(M+1)` (mean waiting time for the first of `M` marked cards among `R`). For the inequalities,
`H_{m−1} − ln m` increases with `m` and `H_m − ln m` decreases, so `0 ≤ g(α) − H(α/n) ≤ Σ_a (α_a/n)(1/α_a − 1/n) = (k−1)/n`. ∎

*Claim B.* For two rows, `λ = (n−q, q)`, `1 ≤ q ≤ n/2`, with `g(q) = g((n−q, q))` and `[q=1]` equal to 1 at `q = 1`, else 0,

`ln 2 · v_λ = g(q) + q (H_{n−q} − H_{q−1} + [q=1]) / (n (n+1−2q))`.

Hence `v_λ ≥ 0`, and `Δ_L(2) ≤ 1 + 5/(2(L+1) ln 2)` for `L ≥ 2`. At `L = 1`, `Δ_1(2) = 2/ln 2`.

*Proof.* By Claim A the coefficient of `x^{n−q}y^q` in the degree-`n` form of `ln 2 · S_L` is `C(n,q) g(q)`. The coefficient of
the Schur polynomial `s_λ` is the difference of the coefficients at `q` and `q−1`, and it equals `f^λ ln 2 · v_λ` with
`f^λ = C(n,q) − C(n,q−1)`. So `ln 2 · v_λ = g(q) + (q/(n+1−2q)) (g(q) − g(q−1))`, and
`g(q) − g(q−1) = (H_{n−q} − H_{q−1} + [q=1])/n ≥ 0`. For the upper bound, `H_{n−q} − H_{q−1} ≤ (n−2q+1)/q`, so the second term
is at most `1/n + [q=1]/(n(n−1))`. By Claim A, `g(q) ≤ ln 2 + 1/n`. The sum is at most `ln 2 + 5/(2n)` for `n ≥ 3`. ∎

With this, Statement 3 is explicit for two qubits at every `L`. Checked exactly: Claim A against enumeration of words, Claim B
for `L ≤ 39`. `g` is a known kind of unbiased entropy estimate in statistics; I have read no source, so its novelty is unchecked.

## The two standards
**Elementary.** Met. The Schmidt rank, `E_1`, the characters, the Chebyshev polynomials and the Fejér kernel are defined where
used.

**From the Book.** Statements 1 and 4 are in good form. Statement 2 would be better led by Claim A: draw `L + 1` particles,
look at the first, and count how long until its value repeats. This explains the product `(I−F_{01})⋯(I−F_{0j})`, gives the
operator without characters, and gives the spread for two qubits. Statement 5 could cite `rb-formation` for (i) and keep (ii).

## Checked
- **By hand:** every step of the five proofs, including the order of the swaps in ⟨1⟩1 of Statement 2, the kernel's Fourier
  weights and the telescoping sums in Statement 5, and `q_2` in full (coefficient 1.924, sector values −0.164 and 3.683).
- **Author's check rerun** in `scratch/review-sh-series/rerun/`: passes in 14 s, output identical to `runs/sh-series/` except the
  commit line.
- **Numbers against `runs/`:** 0.193 and 0.272; 3.5; 1.099; 0.3251 and 0.2253; −264.6 and 485.6; 4.3·10^6. All agree.
- **Own code**, nothing imported from `src/` or `test/`, each run as `nice -n 10 bin/light -- .venv/bin/python -B <file>`:
  - `check_sectors.py`: sector values for `d_A ≤ 4`, `L ≤ 20`, and all shapes with at most 17 boxes.
  - `check_neg.py`: the negative value by a second method. No negative value with exactly 3 rows (≤ 40 boxes), 4 rows (≤ 30) or
    5 rows (≤ 22). `K_2` on two qutrits from swaps has eigenvalues `0, 1.25, 4` over `ln 2`, with multiplicities 100, 64, 1.
  - `check_bounds.py`: the tables above. Its `L_N^S` agree with the table of `rb-formation`.
  - `check_occ.py`: the occupation entries on the circle.
- **Citations read:** `fd-fock` (finite symbols), `bo-lift` 1, `bo-schur`, `bo-lastparticle` 1–4, `bo-formation`, `rf-continuity`,
  `rb-formation` 2–3, van Cleemput et al. Eqs. (10)–(22), Jiao et al. For `bo-rate` I used the bound as stated in `dag.md`.
- **Not checked:** Ekert Eq. (4); the Chebyshev sector values beyond `L = 2`, except that the author's script reproduces them;
  the linear programme by a second method.

## Round 2
Reviewer: Claude Opus 5.6 (the round-1 reviewer; the reviser is another instance of the same model)
Verdict: ACCEPT

Read: the revision `4583f9a`, `reviews/sh-series-response.md`, the changed passages and what stands around them. Both majors of
round 1 are repaired. No blocker and no major issue. The minors below are small and need no further round.

**Two of my round-1 texts were wrong, and the reviser was right to depart from them.** The crude sum bounds `|v_λ|`, not the
spread; and `L ≈ √N` does not give the order `√((r−1)/N)` that I wrote.

### The departures
1. **Spread, `Δ_L ≤ 2C_L`.** Right. `|v_λ| ≤ C_L` holds with values of both signs. At `L = 11`, `d_A = 12` the maximum is
   `C_11` (`ln 2 · v = 1467392/3465`, single column) and the minimum is `−19109/(5544 ln 2)`, so the spread exceeds `C_11`. My
   round-1 run has the same two values. The constant is used in two places only: Statement 2(c), where it bounds `|w_λ|` and is
   right, and item (1). No proof uses it as a bound on the spread. "Useful only for `N ≫ 2^L`" still holds with the factor two.
2. **`L ≈ √(N/(r−1))`.** Right for `r ≥ 2`: both `1/L` and `(r−1)L/N` are then of order `√((r−1)/N)`.
3. **The proof for `b_n`.** Re-derived; correct. Distinct `n` give orthogonal words for Bob, so the operator, which acts on Alice
   only, is diagonal. Inside one `n` Bob's words are orthonormal, so Alice holds a uniformly random word. A cycle fixes a word
   exactly when its letters agree, and inclusion and exclusion gives the finite sum for every `N ≥ L + 1`. The induction holds for
   `1 ≤ m ≤ N − 1`, including `m = 1` (no marked card, position `N − 1`), and the terms with `n = 0` or `n = N` in front are absent
   as said. One fact is used without a reason (minor 2).
4. **`L + 1/2`.** Consistent. It enters Eq. (sh-sharp) and steps ⟨1⟩4–⟨1⟩6; `L/(L+1/2) → 1` keeps the limit (sh-limit).
   Statement 3 refers to (sh-sharp) by number. The remaining `c_*/ln 2` are limits of `L · max`, where the shift does not matter.
   The run file has the new bound (0.451077 at `L = 1`).

### The other questions
- **Numbers.** All numbers in the changed text are those of `runs/sh-series/`: the maxima in item (1), the value and place of the
  negative sector, the ten entries of the table, 0.00170 against 0.00190, and the ranges named in "Check".
- **Levels at `s = 0.8`.** Called numerical in the table's heading and again in item (5), which adds that the table shows no rate.
- **The proposed addition.** One sentence: a closed formula "is proposed in `reviews/sh-series.md` and is not yet accepted". It
  says no more. The circle paragraph proves the summation identity itself, so it does not lean on the addition.
- **Novelty.** Nothing that van Cleemput–Gühne–Rico or `rb-formation` contains is still called new. The sector form and the levels
  are now "theirs in kind". The list that remains is headed "Not found in the sources read". A search of the local text of the paper finds no
  swap product, power series or Chebyshev polynomial.
- **Also new and checked:** Eq. (sh-tau) against `rb-formation`, Statement 2, and the equivalence of the two approximation problems;
  `S_L^⋆ = f_L − 1/(ln 2 · L(L+1))` on the circle; the exact degree of `S_L(θ)`; Ekert et al., Eq. (4), now in `refs/`, which says what the
  node cites; `bo-rate`, Statement 1, for item (5).

### Minor issues
1. **`C_L` clashes with the dictionary.** `C_N` is the Schur yield before division by `N`, and `bo-schur` uses `C_k`, `C_l` for it. In item (1) of
   "What is not established" and in the list of local symbols replace every `C_L` by `\Xi_L`, and `C_{11}` by `\Xi_{11}`.
2. **Mean position of the first marked card.** Replace "which is $(N-1)/m$." by

   ```tex
   which is $(N-1)/m$: the $m-1$ marked cards cut the $N-1-m$ unmarked ones into $m$ gaps of equal mean length
   $(N-1-m)/m$, and the first marked card follows the first gap.
   ```
3. **(Optional.)** The reviser is right that `6(L+1)x` is never the smallest entry of `b`. It can be dropped together with the
   sentence "the third entry of $b$ only for $N\ge L+2$".
4. **For the orchestrator:** the `dag.md` row lists `fd-fock, bo-lastparticle, rb-formation`. The proofs also use `bo-lift`,
   `rf-continuity`, `bo-schur` and `bo-formation`.

### Checked
- All three scripts rerun in `scratch/review-sh-series/rerun2/`: they pass, and the outputs equal `runs/sh-series/` except for the
  commit.
- The table of levels and the sector values agree with my own round-1 scripts, which share no code with the author's.
- The node compiles alone (9 pages) with no error, undefined reference or overfull line.
- **Not checked:** the proposed addition is still unreviewed by any model but this one, and the linear programme has no second
  method.
