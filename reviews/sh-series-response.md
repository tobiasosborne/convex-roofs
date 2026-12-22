# sh-series: response to review round 1

By Claude Opus 5.6, 2026-12-22 (not the author of the node, Opus 5.5; the same model as the round-1 reviewer).
Status stays `draft`. No statement was weakened. Two changed in substance: Eq. (sh-sharp) has a smaller constant, and
Eq. (sh-levels) has a smaller `b` and `min(d_A, d_B)`. Statement 5(i) quotes a sharper bound from an accepted node.

## Where I departed from the review's replacement texts

1. **Major 2, first sentence: false as written.** The review says the crude `C_L = (1/ln 2) Σ_{j≤L} 2^j/j` bounds the spread
   `Δ_L`, and is attained when `d_A ≥ L+1`. It bounds `|v_λ|`. Since values can be negative, the proved bound on the spread is
   `2 C_L`. At `L = 11`, `d_A = 12` the spread is `C_11 + 19109/(5544 ln 2)`, larger than `C_11`
   (`runs/sh-series/check_sh-series.txt`, part 3). The old node had the same slip. The node now says this.
2. **Major 2, "For d_A ≥ 3 the only proved bound".** This presupposes the proposed addition for `d_A = 2`. The node now says
   that for every `d_A` the bound proved there at every `L` is the crude one.
3. **Minor 5, item (5).** `L ≈ √N` gives order `(r−1)/√N`, not `√((r−1)/N)`. The choice that gives the latter is
   `L ≈ √(N/(r−1))`, for `r ≥ 2`. Corrected.
4. **Major 1, van Cleemput et al., Eq. (22).** They maximise over symmetric polynomials below any chosen measure `F`; the
   entropy is one instance. Worded so.
5. **Minor 1, notation.** `H_m` (harmonic numbers) clashes with the Hamiltonian `H_N`, and `T_L` with the node's tail `T_L(x)`.
   They are `κ_m` and `τ_L` in the node.

## Point by point

| Point | Done? | What was checked |
|---|---|---|
| Major 1 | done | Eqs. (10), (13), (15), (17), (22) read in the local PDF text; all say what the review says, apart from item 4 above. `rb-formation`, Statement 2, read and its integral and both bounds re-derived. Head and dependencies extended. |
| Major 2 | done, corrected (items 1, 2) | The script lists every `L ≤ 20` for at most two, three and four rows, and all diagrams with at most 12 boxes. Two character formulas (rim hooks, Frobenius) agree exactly for three and four rows, and at the negative value. Every number of the review agrees with the run: 9.618 at `L = 3`; 1.10, 1.86, 2.50 at `L = 20`; 2.883 to 3.034 for `d_A = 4`; 2.178 to 2.238 for `d_A = 3`; `−19109/5544`. New in the run: that is the only negative value with at most 12 boxes. |
| Minor 1 | done | See below. |
| Minor 2 | done | Step 1.4 rewritten; `L + 1/2` in Eq. (sh-sharp), steps 1.4 and 1.5; step 1.6 gets `L/(L+1/2) → 1`. The limit (sh-limit) is unchanged. Statement 3 refers to (sh-sharp) by number and needs no change. Script: sharp bound for `L ≤ 20`, and `(L+1/2) T_L(x) ≤ c_*` on a grid for `L ≤ 60`. |
| Minor 3 | done | |
| Minor 4 | done | `bo-formation`, "Why `d_A ≤ d_B` is no loss", read. Also used in Eq. (sh-levels) and step 1.3 of its proof. |
| Minor 5 | done, corrected (item 3) | Statement 4 is in `nodes/bo-lastparticle-sharp.tex`; it allows its right side as `b` in the energy bound for all `1 ≤ k ≤ N`; here `k = L+1`. `bo-rate`, Statement 1, read. The first table was not taken in. The second is in the paragraph on the circle, called numerical, from `test/sh-series/levels.py`; all ten values agree with the review's. |
| Minor 6 | done | Quoted in Statement 5(i) as Eq. (sh-tau), with the reason why the two approximation problems are the same. The short proof of the weaker bound stays. At `L = 20`: 0.00170 against 0.00190; `τ_20` itself is 0.00163. |
| Minor 7 | done | Fetched into `refs/ekert-2002-direct-estimations-quant-ph-0203016` (arXiv v1). Eq. (4) read on the page: `v = Tr V^(k) ρ^{⊗k} = Tr ρ^k`, with `V^(k)` built "by cascading k−1 swaps". The node cites it correctly. |
| Minor 8 | done | "approaching it" is gone. |
| Proposed addition | kept out, as instructed | One sentence in "What is not established" (1). Second reading below. |

**Left as the review wrote it, though it could be shorter.** In `b`, the entry `6(L+1)x` is never the smallest: with `k = L+1 ≥ 2`,
`6k·r(k−1)/(N−1) ≥ 6kr/(N−1) > (2+√2)(r−1)k/N`. The entry and its condition `N ≥ L+2` could be dropped.

**Minor 1, derivation.**
- *`S_L(θ)`.* `x(1−x) = sin²θ/4` at both eigenvalues gives the display. The sum over `j` is even in `cos θ` with nonnegative
  coefficients, so nothing cancels at the top and the degree is exactly `2⌊(L+1)/2⌋`.
- *`b_n`.* At occupation `n` Alice holds a uniformly random word, and a cycle has as expectation the probability that its letters
  agree. Inclusion and exclusion gives the finite sum in the node, for every `N ≥ L+1`. The harmonic form at `L = N−1` is by
  induction; the proof is in the node. It is the summation identity of the review's Claim A, used at fixed counts, so
  **the next reviewer should read it as new text**.
- *Fourier coefficients.* `−β_ℓ/ln 2` from the node's own step 1.2, equal to `rb-formation`'s formula.
- *Bounds.* `2/((ℓ−1)ℓ(ℓ+1)) = ∫ t^{ℓ−2}(1−t)² dt`, summed over even `ℓ > L`, gives the integral;
  `0 ≤ 1/(1+t) − 1/2 ≤ (1−t)/2` gives both bounds. The lower bound `τ_{2L}/4` is the kernel argument of step 1.5.
- *Added.* The circle form of part (ii): the Chebyshev cut is the Fourier partial sum minus `1/(ln 2 · L(L+1))`.
- *Script, part 9.* Closed form and degree for `L ≤ 20`; `b_n` exactly against words (`N ≤ 10`, every `L < N`), closed form for
  `N ≤ 60`, and swap matrices for `N ≤ 4`; Fourier coefficients to `|ℓ| = 40`; the bounds against the linear programme at nine `L`.

## The proposed addition, read a second time (not accepted, not in the node)

**Result: I found no error in Claim A or Claim B.** I am the same model as their author, so a reader of another provider should
still decide. Notation as in the review, `n = L+1`.

**Claim A, on paper.**
- *Mean over orderings.* Given the counts, the first draw is `a` with probability `α_a/n`, and the next `j` avoid it with
  probability `C(n−α_a, j)/C(n−1, j)`. Correct.
- *Summation identity.* Pascal's rule and `j C(n−1, j) = (n−1) C(n−2, j−1)` give the stated decrease. The waiting-time formula at
  `R = n−2`, `M = m−1` gives `(n−1)/m`, so the decrease is `1/m`. It holds also at `M = 0`, with position `R+1` when no card is marked.
- *Inequalities.* `H_{m−1} − ln m` rises by `1/m − ln(1+1/m) > 0`, which gives `g ≥ H(α/n)`. `H_m − ln m` falls, which gives
  `g − H(α/n) ≤ Σ_a (α_a/n)(1/α_a − 1/n) = (k−1)/n`. Correct.

**Claim B, on paper.**
- *Coefficients.* On `x + y = 1` a form of degree `n` is determined by its values, so by Claim A the coefficient of
  `x^{n−q}y^q` is `C(n,q) g(q)`. This step is implicit in the review and should be written out.
- *Closed form.* `s_{(n−p,p)}(x,y)` has coefficient 1 at `y^i` for `p ≤ i ≤ n−p`, so successive differences isolate `f^λ ln 2 · v_λ`.
  `C(n,q−1)/f^λ = q/(n+1−2q)`. With `A(m) = m H_{m−1}`, `A(m+1) − A(m) = H_m + 1` for `m ≥ 1` and `0` at `m = 0`, which gives
  `g(q) − g(q−1)` including the term `[q=1]`. Correct.
- *Sign and spread.* `q − 1 ≤ n − q`, so the difference is nonnegative. `v = 0` at `q = 0`, so the spread is `max v`. The second
  term is at most `1/n + [q=1]/(n(n−1))` and `g(q) ≤ ln 2 + 1/n`; the total is at most `ln 2 + 5/(2n)` exactly when `n ≥ 3`.
  At `n = 2` the value is 2. Correct.

**By script.** `test/sh-series/check_addition.py`, output `runs/sh-series/check_addition.txt`; it imports nothing from the node's or
the review's scripts.
- Exact: the summation identity for `n ≤ 60`; `g(α)` against all orderings for all partitions of `n ≤ 7`; `ln 2 · S_L = E g(α)` at 90
  rational spectra with up to 4 eigenvalues; the closed form of Claim B and `v_λ > 0` for `q ≥ 1`, for `L ≤ 59`.
- 50 digits: both inequalities of Claim A for all 28627 partitions of `2 ≤ n ≤ 30`; the spread bound for `L ≤ 59`.

If Claim B is accepted, "What is not established" (1) loses its last sentence and Statement 3 becomes explicit for two qubits.
The novelty of `g` as an entropy estimate is unchecked, as the review says; I searched no statistics source.

## Not checked

- Jiao et al., Lemma 18, was not reopened: its text in the node is unchanged and the reviewer read it.
- The proofs the review passed without comment (Statements 2 and 4, and steps 1.1–1.3 and 1.5 of Statement 5) were read, not
  re-derived.

## Files

`nodes/sh-series.tex`; `test/sh-series/check_sh-series.py` (extended), `levels.py`, `check_addition.py` (new);
`runs/sh-series/check_sh-series.txt`, `levels.json`, `check_addition.txt`; `refs/ekert-2002-direct-estimations-quant-ph-0203016/`;
`scratch/w7-sh-series/` (compiled copy, `main.pdf`). All three scripts pass; the node compiles alone without errors, undefined
references or overfull lines.
