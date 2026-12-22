# Review of mc-free, Part 2 (Statements 10–16) — round 1
Reviewer: Claude Opus 5.6 (Anthropic). Author: GPT-6.3 Astra.
Scope: `nodes/mc-free.md` from "Part 2" on, at commit c30e031 (Part 2 is identical in today's working file), with
`src/mc-free/part2.py`, `part2_fields.py`, their tests and `runs/mc-free/part2*`. Statements 1–9 and 5a are used as reviewed
in `reviews/mc-free.md`.

Verdict: **FIX NEEDED** (no blocker; two majors)

**No numbered statement was found false.** One formula and one inequality inside the text of Statement 13 are false (major 1). The
statement survives, with a shorter proof. Both repairs below are exact text. They need no new mathematics, so checking that they were
applied is enough.

## Blockers

None.

## Major issues

**1. Statement 13: `r_0` is computed with a wrong sign, and an inequality built on it is false.**
From `x_-(t) = (√(1−t) − √((k−1)t))²/k` one gets `1 − k x_- = 2√((k−1)t(1−t)) − (k−2)t`. The last step of the proof has `+(k−2)t`.
At `k=3`, `t=1/108` the definition gives `r_0 = 1.0466` and the printed formula 1.1206.

- *Last step (`.qed`).* The printed value is an upper bound, so the conclusion holds. Without the wrong term the estimate is shorter.
  Replace everything from "For the explicit interval, use" to "The sum is below one." by:

  > For the explicit interval, $r_0=(k+1)\big(2\sqrt{(k-1)t(1-t)}-(k-2)t\big)\le2(k+1)\sqrt{(k-1)t}$. For $t\le1/(12k^2)$ this gives
  > $r_0^2/(k+1)\le4(k^2-1)t<1/3$, hence $r_0<\sqrt{k+1}$. The middle term of the condition is at most $1/\sqrt3$ and the last at most
  > $(1+\sqrt{k+1})/(12k^2)\le1/36$. The sum is below $0.94$.

- *Paragraph before the statement.* "by using $r_0\ge2(k+1)\sqrt{(k-1)t(1-t)}$" is false for every `k ≥ 3`: the correct sign gives the
  reverse inequality (`k=3`, `t=t_P`: 1.771 against 1.886). The claim it supports, that the sufficient range lies below `t_P`, is true.
  Replace the sentence "Indeed for … $(k-1)t(1-t)}$." by:

  > Indeed for $t_{\rm P}\le t<1/k$ the first two terms of the condition below already sum to at least one. If $4(k^2-2)t\ge1$, the second
  > alone does. Otherwise $\sqrt{t(1-t)}\ge1/(2k)$ and $(k-2)t\le1/(4k)$, so $r_0=(k+1)(2\sqrt{(k-1)t(1-t)}-(k-2)t)$ gives
  > $r_0^2/(k+1)\ge2/k^2$, while the second term is at least $\sqrt{1-2/k^2}\ge1-2/k^2$.

- *Test.* `test/mc-free/test_part2.py:165` uses the same wrong formula. It is harmless there (a larger `r` is allowed), but correct it.

**2. What is old, and what exactly is new, is not said where the reader meets it.** (Wording only.)

- *Statement 10.* Three ingredients are known and one is added. The text before the statement names two papers but not what they already
  contain. It also misses the closest one: Hirche–Rouzé–Stilck França say, right after their Eq. (2.9), that this order "has previously been
  defined in [19] where it was called informationally degradable". [19] is Cross–Li–Smith, arXiv:1601.05434, whose Proposition J.1 is
  the same site-by-site chain, for coherent information. Add after the sentence on Belzig et al.:

  > Three things here are known. The order itself is the *informational degradability* of
  > [Cross–Li–Smith, Appendix J](https://arxiv.org/abs/1601.05434), who use it to exchange one site at a time and prove additivity of
  > another quantity (Proposition J.1). The step from second derivatives to mutual information is Lemma 4.1, (ii) ⇒ (i), of Belzig et al.
  > The entropy inequality it feeds is that of Vidal–Dür–Cirac, Eq. (21). What we add is the test: a finite block matrix whose
  > positivity gives the order against a *measurement*, for every reference, even when the reconstruction $D_l$ is not a state.

- *Statement 13 must say how it stands to entanglement breaking.* See the next section for the check. Add after the statement:

  > For $t>t_{\rm L}$ one has $r_0>1$, so $D_P$ has a negative eigenvalue and the proof does not present the channel as a measurement
  > followed by a preparation. The theorem of Vidal–Dür–Cirac is therefore not what is applied. No step uses that the finite support
  > is entanglement breaking, or that it has positive partial transpose. By the outline in Aubrun–Szarek–Ye, §7.2 (not checked by us),
  > for large $k$ the supports are typically not entanglement breaking once $t>1/(c_0k^3)$, which includes most of this interval.

- *Statement 14 has two known halves and an unnamed predecessor.* The lower side is Belinschi–Collins–Nechita Theorem 5.2, the upper side
  is `mc-edge` Statement 8. Hayden–Leung–Winter are not mentioned in Part 2 at all, although their second closing question asks for "the
  behavior of `E_f` in the transition region", and their approximations hold "other than when `s` is almost exactly equal to
  `d_A d_B`", which is where a fixed fraction `t` lies. Add after the statement:

  > Both bounds on $f_1$ are known, the lower one from Belinschi–Collins–Nechita and the upper one from [mc-edge]{.node}, Statement 8. What
  > is noted here is that they meet at leading order. This bears on question 2 of Hayden–Leung–Winter (the formation of random states of rank
  > near $d_Ad_B$), for the uniform state on a random support and with Bob's dimension sent to infinity before Alice's.

## Does anything use entanglement breaking at finite size? (question put to me during the review)

**No.** I went through every mention of Statements 2 and 3 and of measuring and preparing in Part 2.

- *Statement 10* borrows from Statement 2 only the chain after its displayed inequality: strong subadditivity over the sites, the
  feasible one-site price, and the average of the conditional inputs. None of that needs a preparation. The displayed inequality itself is
  re-derived from `I(A:R) ≤ I(L:R)`.
- *Statement 11* takes from Statement 3 the word action, the block density and the necessity of `t ≤ t_P`. All three concern the
  limiting map, and its last sentence says "word channel".
- *Statement 13* uses the eigenvalue edge of Statement 4, moments of a uniform ray, and convergence of norms. Its reconstruction is a
  state only for `r ≤ 1`, that is `t ≤ t_L`. Beyond that it is a different certificate.
- *Statements 12 and 14–16* use neither notion. The effects in Statement 12 are only integrated against price inequalities.

The remark about Aubrun–Szarek–Ye is right as far as I can judge. §7.2 states `s_0 ≥ c n min{d_1,d_2}` with `n = d_1 d_2`; with
`d_1 = k`, `d_2 = D`, `m = D/(kt)` this is `t > 1/(c_0 k³)`. The passage to our supports by a local rescaling is correct. It rests on
their outline, which I did not check. So Statement 13 does carry more weight: at large `k` it asserts additivity where Vidal–Dür–Cirac
typically do not apply. I therefore tested it on a finite instance beyond `t_F` ("Checked", item 3), and here is the smallest example
showing that there is no contradiction.

**Smallest example (put it after Statement 10).** The node has no example in which the new test does more than the old one.

> For a qubit input let $T(a)=\tfrac{1-\lambda}2\operatorname{Tr}(a)I+\lambda a$, which shrinks the Bloch sphere by $\lambda$. Measure a
> uniform ray, $M_P=2P$, and take $D_P=I/2+r(P-I/2)$ with $r=3\lambda$. Then
> $G_{ij}=(1-r^2/3)\delta_{ij}I+\tfrac r3(\sigma_i\sigma_j-\delta_{ij}I)$, with least eigenvalue $1-r/3-r^2/3$. The measurement knows
> at least as much as the output about every reference for $r\le(\sqrt{13}-1)/2\approx1.303$, while the channel can be written as measuring
> and preparing only for $r\le1$.

## Minor issues and nits

1. **Statement 14 says nothing at the scale of the question.** Its bound on `R_K/n` at `n=2` is 2.55 bits at `(k,t)=(183,1/10)`, 1.16 at
   `(183,1/2)` and still 0.24 at `(10⁴,1/2)`. The violation of the minimum at the first point is about `2.7·10⁻⁵` bit (`mc-edge`). These are my
   evaluations of the node's formula. In "Unresolved" replace "Statements 12 and 14 exclude specific witnesses or bound their size." by:

   > Statement 12 excludes specific two-site fields. Statement 14 bounds all defects, but only usefully at very large $k$: at $k=183$ the bound
   > exceeds one bit per site.

2. **Statement 14, explicit constants** (`CLAUDE.md`, rule 5). `O_t(M/√k)` can be replaced by a bound valid for all `k ≥ 2` and `t+1/k<1`, from
   concavity of `L_k`. It also shows that the error is one-sided:

   > $$-(a-t)\log_2\frac{a(k-1)}{1-a}-\frac{1-t}{(k-1)\ln2}\ \le\ f_1-(1-t)M-h_2(t)\ \le\ \frac{1-t}k\Big[\log_2\frac{1-t}{t(k-1)}\Big]_+ ,$$
   > where $a-t=\big(1-2t+2\sqrt{(k-1)t(1-t)}\big)/k$. In particular $f_1\le(1-t)M+h_2(t)$ as soon as $t\ge1/k$.

   The other orders in the statement are right as `k → ∞` at fixed `t`. They are not uniform as `t → 0` or `t → 1`; say so.
3. **Scope of "witness".** `R_K` in Statement 12 is the two-site defect. In the introduction to Part 2 and in the paragraph before Statement 12,
   write "as witnesses for a **two-copy** formation gap", and define it once: "a field with `R_K > 0`". The same field on two sites of a
   longer block is not discussed.
4. **`t_I` is where the hand calculation stops, not where the test fails.** With the same measurement, the matrix `G` on truncated words stays
   positive up to about `1.77 t_I` for `k=2` (word lengths 3 and 4 agree) and about `1.67 t_I` for `k=3` (length 2). This is numerical. The loss
   comes from sharing the identity between neighbouring blocks by one constant `z`; a better constant gains at most about 3 percent. Add to
   "Is this the natural form?", once a run in `runs/mc-free/` backs it: "The value `t_I` belongs to this estimate. Numerically the same
   measurement passes the test further."
5. **Statement 12, second test: say what range it covers.** It ends at `(1−1/√3)/2 = 0.2113` for `k=2` and 0.0860 for `k=3`, about
   `2.5 t_I` and `2.1 t_I`. The ratio falls to 1.06 at `k=183`.
6. **Statement 13 against Statement 4.** Say that the gain is in the power of `k`: `t_L ≈ 1/(4k³)` against `1/(12k²)`. The largest `t` the
   condition allows is about `0.0955/k²` for large `k`, so 1/12 has no meaning of its own.
7. **Stale and missing pointers.** `mc-edge` was accepted on 2026-12-11, so drop "unreviewed at the time of writing" (four places in Part 2).
   "The Bell comparison after Statement 4" is now Statement 4a. "This gives alternative (i)" refers to a task text the reader does not have;
   write "This gives additivity on a larger interval". The folder is `refs/belinschi-2012-almost-one-bit-1305.1567`. Hirche et al.,
   Belzig et al. and Collins–Male are neither in `refs/` on this machine nor indexed in `refs/README.md`.

## The two standards

**Elementary.** Adequately defined: mutual information, the order itself, the compressed channel, the defect. Used without a definition,
none of them carrying a step that cannot be followed: "relative entropy" (before Statement 10), "positive unital map" (Statement 12; say "takes
positive matrices to positive operators and `I` to `I`"), "witness" (minor 3). The house disc is worked out for each statement, and I found
those values right. The qubit example above is needed as well, because on the disc the two informations are equal and nothing new shows.

**From the Book.** Statement 10 is the natural statement and its proof is short. Statement 11 is a computation with a polynomial check;
its threshold comes from the estimate (minor 4). Statement 13 becomes shorter with the repair in major 1, and is the result I would
put first in Part 2: it concerns actual states and actual cost.

**Where the node disagrees with the brief's leads.** Lead 1 (a coherent saving needs the *same* support on both sites) is false as a
principle. The node's example with two rotated word vectors is correct: the coherent term is `t cos²(2θ)`. Lead 4 (interpolation in `t`): the
node is right that monotonicity and continuity of `f_1` and `f_2` do not order the gap. Lead 5: right that fixed-length limits and
concentration do not give uniformity in `n`; Statement 13 avoids the question by working at finite size.

## The points I was asked to attack

- *Is "at least as informative" proved for every partner and every number of sites?* Yes. Statement 10 holds for every joint input with any
  finite reference, mixed inputs included. For `n` sites the reference is the remaining Alice outputs, and the argument is repeated on the
  conditional inputs. For a partner state the reference is the partner's Alice side. No tensor-product property of the order is needed.
- *From the limit model to finite size, and uniformity in the block length.* Statement 11 claims only `f_n = n f_1` at each fixed `n`, and
  that is all it proves. In Statement 13 only two one-site facts are carried back: positivity of the effects, uniformly in the ray, and
  positivity of one fixed-size block matrix. Once both hold at a given `m`, additivity is exact for all `n` and all partners at once. The
  random size from which this holds does not depend on `n`. It does depend on `t` and `k`, and the node gives no rate.
- *Nesting.* Rounding the rank up to whole Bob labels and compressing is correct, because all entries of `G` and all effects are linear
  compressions with the same `r`.
- *`O(log k/√k)`.* Correct at fixed `t`; explicit form in minor 2.

## Checked

My scripts are in `scratch/review-mc-free-2/`, share no code with `src/` or `test/`, and were run under `nice -n 10 bin/light`.

By hand: every step of Statements 10, 12, 13, 14, 15 and 16. In Statement 11: the block positivity, the reconstruction, `L`, `L'`, `Q` from
ray moments up to order four, the completeness rules, the two-by-two matrix, and the two reductions on the orthogonal complement.

1. *Statement 11 from first principles* (`words_G.py`). Letters by Gram–Schmidt, the word action, and an exact finite set of rays with the
   uniform moments up to order four; `G` is built from its definition. The effects sum to `I` and reproduce `T` to `10⁻¹⁵`. At `t = t_I` the
   least eigenvalue of `G` is 0.434 (`k=2`, lengths to 3) and 0.336 (`k=3`, lengths to 2), with `r` = 1.141 and 1.213. On 12 random inputs each
   with a three-dimensional reference, `I(L:R) − I(A:R)` was at least 0.020 and 0.0091.
2. *The five signs, for all real `k ≥ 2`* (`signs.py`). Exact arithmetic in `ℤ[√2]`, with expressions I assembled from my own reduction. All
   coefficients are nonnegative and every constant term is positive.
3. *Statement 13 at finite size beyond `t_F`* (`finite_exact.py`). A Haar support with `k=3`, `m=900`, `D=24`: `t = 0.00889`, between
   `t_F = 0.00842` and `1/108 = 0.00926`. The uniform ray is replaced by 225 weighted rays with exact moments, so the record is finite and nothing
   is asymptotic. In floating point: effects nonnegative (`r = 1.086 > 1`), sum and reconstruction to `10⁻¹⁵`, least eigenvalue of `G`
   0.308. A search for the worst input (reference dimension 2, three starts) reached at most `I(A:R)/I(L:R) = 0.33`. The qubit example matches
   the formula above; at `r = 1.3` its partial transpose has eigenvalue −0.15.
4. *Statement 13, formulas* (`finite13.py`, `repair.py`). The sign error; the range of the condition for eight values of `k`; the replacement
   inequalities on a grid, for `k` = 2 to 399 and three larger values, without failure. At sizes `m` = 270 to 640, with `r` only 3 to 10 percent
   above `r_0`, some effects were still slightly negative (−0.003 to −0.13). "Sufficiently large" is a real restriction.
5. *Statements 12, 14, 15* (`s12_14_15.py`). The first-letter operator inequality (`k=2` to length 2, `k=3` to length 1; two rays, three
   fractions); the scalar for `b ≥ b_*` on a grid to `b=400`; the explicit bounds of minor 2, without a violation.
6. *Numbers against `runs/`.* Recomputed and in agreement: `t_I` = 3/35 and 25/601; `b_*` = 11.8619 and 15.0314 and the scalars −0.102683 and
   −0.692553 at `k=183`; the Bell endpoints 0.076886, 0.012254, 0.065330, 0.052432, 0.000457 and 0.002291; the moments behind three of
   them to `10⁻¹⁴`.
7. *Author's tests.* `test_part2.py` and `test_part2_fields.py`: 27 passed in 16 s.
8. *Sources opened.* Hirche et al. (definition before Eq. (2.9), and the remark after it); Belzig et al. (Eqs. (15)–(19), Lemma 4.1);
   Collins–Male (Theorem 1.4); Belinschi–Collins–Nechita (Theorems 5.2, 6.2, Eqs. (6), (57)); Fukuda–Nechita (Proposition 2.9);
   Vidal–Dür–Cirac (Theorem, Eqs. (16)–(21)); Hayden–Leung–Winter (Theorems IV.1, V.1, closing questions); Aubrun–Szarek–Ye (Theorem 2.3,
   §7.2); Cross–Li–Smith (Appendix J). The citations in Part 2 are correct. The first three and the last were not in `refs/`; my copies are in
   `scratch/review-mc-free-2/src-pdf/`.

**Not checked.** The proof outline of Aubrun–Szarek–Ye §7.2. Winter's Corollary 4, used through Statement 4: its source is not on this
machine. The random and skew fields in `part2_fields.json`, beyond running the tests. Novelty beyond the sources above and three short web
searches, which found no earlier formula for the formation at a fixed rank fraction and no earlier use of this order for formation; that is
weak evidence.
