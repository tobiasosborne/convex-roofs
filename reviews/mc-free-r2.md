# Review of mc-free (whole node, Statements 1–16) — round 2, final
Reviewer: Claude Opus 5.6 (Anthropic). Author: GPT-6.3 Astra. Reviser: Claude Opus 5.6.
Scope: `nodes/mc-free.md` at commit 94e682f, `reviews/mc-free-response.md`, the two first reviews. Line numbers are those of 94e682f.

Verdict: **ACCEPT**

The mathematics of the numbered statements stands, with one sentence of Statement 14 to be corrected (minor 1; the error was mine).
**The node stays `draft`** until a model other than Opus 5.6 has read the passages listed under "What the outside reader must read".
Reviser and reviewer of those passages are the same model, so this verdict is weak evidence about them.

## Blockers

None.

## Major issues

None. The majors of both first reviews are repaired (see "The disputed points").

## Minor issues and nits

**1. Statement 14, last sentence (line 2248): false as written, and I asked for it in round 1.** "These orders are not uniform as
$t\to0$ or $t\to1$" is wrong for the first two orders: they hold uniformly on `0 < t < 1`. Only the constant in the third is
non-uniform in the proof, and only as `t → 0`. Replace the sentence by:

> The first two orders hold uniformly in $0<t<1$. In the third, the constant given by the proof grows as $t\to0$, where
> $(M-\ell)/M$ becomes small.

and the last sentence of the step `p14-explicit` ("At fixed $t$ the numbers … and of $D$.") by:

> For the orders, put $1-2t=\cos\theta$ with $0<\theta<\pi$. The bracket in $a-t$ is $\cos\theta+\sqrt{k-1}\sin\theta$, which lies between
> $-1$ and $\sqrt k$. So $|a-t|\le1/\sqrt k$, also when $a=1$, and $|u-t|\le1/k$. By concavity $|h_2(p)-h_2(q)|\le h_2(|p-q|)$ for
> $|p-q|\le1/2$. Hence for $k\ge4$ both $\ell$ and $U$ differ from $(1-t)M+h_2(t)$ by at most
> $M/\sqrt k+h_2(1/\sqrt k)+1/((k-1)\ln2)$, for every $t$. This gives the orders of $f_1$ and of $U-\ell$, and that of $D$ since
> $2M-\ell\le2M$ and $e_\eta=O(1/k)$.

Checked at 12,000 values of `t` between `10⁻¹⁵` and `1−10⁻¹²` for seven `k` from 4 to 10⁶: no violation (`items.py`).

**2. The Aubrun–Szarek–Ye outline carries more than it should in three places outside its own paragraph.** The paragraph itself (line 793)
says that it rests on an outline that was not checked. The caution is lost or thin at line 486 (Statement 3, "What it does not say"),
at line 1542 ("typically they are not") and at line 829 ("There the finite supports are PPT and typically *not* entanglement breaking").
Two ways to repair it.

*(a) Restore the caution.* Line 488: "For large $k$ a result stated by Aubrun–Szarek–Ye with an outline of proof implies that this fails".
Line 829: "There, if that statement is right, the finite supports are PPT and typically *not* entanglement breaking, although the limiting
map is." Line 1541: "by the last paragraphs on Statement 4, which rest on an outline we have not checked, typically they are not."

*(b) Remove the dependence (recommended).* There is a short direct proof, with an explicit constant. It is **new text by me**, so it goes on
the outside reader's list. Replace the second bullet at line 821 and the paragraphs from "For small $t$ the first point" to "although the
limiting map is." by:

> For small $t$ this is what Statement 4 makes explicit, with $t_{\rm L}$ close to $1/(4k^3)$ for large $k$.
>
> In the other direction there is a direct argument, which does not use that outline. Suppose a finite support is entanglement breaking:
> $T(a)=\sum_j\operatorname{Tr}(P_ja)M_j$ with Alice rays $P_j$, $M_j\ge0$ and $\sum_jM_j=I$. Let $a_0=I$ and $a_1,\ldots,a_{k^2-1}$ be the
> basis of Statement 3. Since $\sum_{i\ge0}\operatorname{Tr}(Pa_i)a_i=kP$, one has $\sum_{i\ge0}T_{a_i}^2=k\sum_jM_jT_{P_j}$. Its normalised
> trace gives
> $$ 1+\sum_{i\ge1}\tau_{1,m}(T_{a_i}^2)\ \le\ k\max_P\lambda_{\max}(T_P) . $$
> Almost surely $\tau_{1,m}(T_{a_i}^2)\to t$ by Statement 2a. For $t<1-1/k$ the largest eigenvalue tends, uniformly in $P$, to the upper end
> $(\sqrt{1-t}+\sqrt{(k-1)t})^2/k$ of the law used in Statement 4. So if the supports are entanglement breaking in infinitely many
> dimensions, then $(k^2-1)t\le(k-2)t+2\sqrt{(k-1)t(1-t)}$, that is
> $$ t\le t_{\rm N}:=\frac{4(k-1)}{(k^2-k+1)^2+4(k-1)} , $$
> which is close to $4/k^3$ for large $k$. The power $k^{-3}$ of $t_{\rm L}$ is therefore the right one.
>
> For $k\ge17$ one has $t_{\rm N}<t_{\rm P}$. So for $t_{\rm N}<t<t_{\rm P}$, almost surely in all sufficiently large dimensions, the
> supports are PPT and *not* entanglement breaking, although the limiting map is. (Indeed $t_{\rm P}>1/(4k^2)$, and
> $(k^2-k+1)^2>k^2(k-1)^2\ge16k^2(k-1)$ for $k\ge17$.) For $k\le16$ this argument decides nothing below $t_{\rm P}$.

With (b), line 488 becomes "For $k\ge17$ it fails on a part of this range; see the end of the section on Statement 4", line 1541 "For
$k\ge17$ … on the part $t_{\rm N}<t<t_{\rm P}$, by the last paragraphs on Statement 4, they are not", and in the remark at line 2121 the two
sentences "By the outline … most of this interval." become "For $k\ge49$ one has $t_{\rm N}<1/(12k^2)$, and on $t_{\rm N}<t\le1/(12k^2)$ the
supports are almost surely not entanglement breaking in all sufficiently large dimensions, as shown after Statement 4." (The same estimate with 48 in place of 16.) This also
makes Statement 13 stronger as news: it gives additivity where the theorem of Vidal–Dür–Cirac provably does not apply. I have not searched
for this argument in print.

**3. A stale entry contradicts Statement 11** (line 1532). "For $t>t_{\rm P}$ the sign of $2f_1-f_2$ and equality $f_*=f_1$ are open here" is
no longer so between $t_{\rm P}$ and $t_{\rm I}$. Replace by:

> For $t>t_{\rm I}$ (Statement 11 of Part 2 settles $t_{\rm P}<t\le t_{\rm I}$) the sign of $2f_1-f_2$ and equality $f_*=f_1$ are open here,

**4. The opening, credit** (line 34). That the formation has a deterministic limit is `mc-edge`, Statement 5. Replace "What is added here is an
explicit fraction, and the fact that the formation, and with it the cost, has a deterministic positive limit." by:

> What is added here is an explicit fraction. That the formation itself has a deterministic limit is [mc-edge]{.node}, Statement 5.

**5. The opening, scope.** It does not say that Part 2 goes further. After the sentence ending "for every block length at once." (line 15) add:

> For $k\ge3$ Statement 13 extends this to $t\le1/(12k^2)$.

and after "are additive at every length." add:

> Statement 11 extends this one to a fraction $t_{\rm I}$ about twice as large for large $k$.

**6. Status texts** (lines 5 and 22, and the last item of "Unresolved", line 1548). After this review they should read:

> status_note: "Research draft, reviewed twice, the second time as a whole. It stays a draft until a model other than Opus 5.6 has read the passages added on 22 December 2026"

> These are draft results. The two reviews found no false numbered statement, apart from a remark on uniformity in Statement 14, now corrected. The passages added on 22 December 2026 have still to be read by a model other than the one that wrote and reviewed them.

At line 1548 replace "New in this revision and not yet reviewed." by "Added on 22 December 2026, and read so far only by the model that wrote them."
The labels "(Added in the revision, not yet reviewed.)" at lines 793 and 1709 get the same wording.

**7. Nits.** (i) Line 801: "typically entangled … around a value $m=s_0$": their approximation by a Gaussian matrix (Proposition 3.1) is for
`s/n → ∞`, and here `s/n = 1/(k²t)` stays bounded at fixed `k`. Remark 3.2 of the paper then gives constants only. The sentence "For
$t>1/(c_0k^3)$ …" survives with a smaller `c_0`; it goes away under 2(b). (ii) Line 1117: with conjugation included the fixed set is a real
algebra; "so $B$ and $C$ are unchanged" is what is needed and is right.

## The nine new passages

| # | Passage | Finding |
|---|---|---|
| 1 | Positive parts, Statement 1 | Correct. Re-derived: the cross term is `2τ(x₊y₋)+2τ(y₊x₋) ≥ 0`; tame choices are closed under real combinations and positive parts with error `2ε`; replacing factors costs `l(1+R)^{l−1}ε`. The ratio never exceeded 1 on 4000 random pairs. It also covers the clipping in 5a. |
| 2 | Conjugation, Statement 6 | Correct. `z(K̄) = z(K)`, `C_K → C_K̄`, and `B`, `C` do not depend on the choice of Hermitian basis. |
| 3 | Finite supports and entanglement breaking | **The paper says what the node reports, and it is an outline there** ("retrace the arguments"). The transfer to our supports by a local rescaling is right. The first bullet is safe, since Statement 4 proves it anyway. The second bullet is as much as the outline can carry, and only up to the value of `c_0`. The paragraph is hedged; three later sentences are not (minor 2). The conclusion itself is right for `k ≥ 17`, by the argument in 2(b). |
| 4 | 2a, positivity of `σ_ω`, clipping, "(i) gives (ii)" | Correct. Re-derived: `pq = √((1−t)/t) p`, the coefficient `c`, and `√t` at the empty word; clipping at most doubles the error. |
| 5 | Qubit example after Statement 10 | Correct. Rebuilt from the definition at `r = 1.3`, `(√13−1)/2`, `1.31`: least eigenvalue of `G` is 0.0033, 0, −0.0087, and that of the partial transpose is `(1−r)/4`. |
| 6 | Range of the second test | Correct: 0.2113 and 0.0860, that is 2.47 and 2.07 times `t_I`, and `2k²t → 1`. |
| 7 | Before Statement 13, and its last step | Correct, `k = 2` included. The two terms exceed one by at least 0.48 at `k = 2` on `[t_P, 1/k)`. At `t = 1/(12k²)` the condition is at most 0.909 for `2 ≤ k < 3000`. |
| 8 | The two remarks after Statement 13 | Correct: `r_0 > 1` exactly for `t > t_L`, and `(3−√5)/8`. The sentence on entanglement breaking rests on item 3. |
| 9 | Explicit bound in Statement 14 | The bound and its proof are correct: tangents to the concave `L_k`, the value of `a−t`, and the sign of the last logarithm for `t ≥ 1/k`. No violation at 854 points, `k` from 2 to 10⁷, 50 digits. The remark on uniformity after it is false (minor 1). |

## The disputed points: who is right

- **My reason in round 1 missed `k = 2`: the reviser is right.** It gives only `1.69/k²` there. The separate case in the node is correct.
- **"Exceeds one bit at `k = 183`": the reviser is right, I was wrong.** I had used `c = (M+ℓ)/2`. With the best `c` the bound is 0.797 at
  `t = 1/2`, `n = 2`. At `t = 1/10` it is above 1.18 for every `c` and `n`. The node claims only the second.
- **Cross–Li–Smith and Hayden–Leung–Winter:** both paragraphs are accurate, and better than the wording I proposed. The order of the first is
  between a channel and its own environment, and the phrase quoted from the second is in the source.
- **"Entanglement breaking exactly when PPT" (first review of Part 1): the reviser is right to reject it for finite supports.** It holds for the
  limiting map, which is what Statement 3 now says. For `k ≥ 17` it fails at finite size by 2(b). For `k ≤ 16` it is undecided.
- **"What is new is that supports of a small fraction are of this kind": the reviser is right.** The bounded case in Aubrun–Szarek–Ye already
  contains it, without a value. The explicit fraction is what is added.
- **Old called old, Part 1: done.** Statements 2, 3, 4 and the headline name Vidal–Dür–Cirac, Fukuda–Nechita and Nechita where they are used.
  What the headline claims as new is right after minor 4. Contact vectors and the law of two projections are defined at first use.

## What the outside reader must read

In this order of weight:

1. Lines 793–835, "How far finite supports are entanglement breaking", with Aubrun–Szarek–Ye §7.2; or the text of minor 2(b) if it is adopted.
   With it the sentences that depend on it: lines 486–489, 1539–1542, 2121–2133.
2. Statement 14: lines 2238–2249 and the step `p14-explicit` (2282–2296), with the text of minor 1.
3. Statement 1, step `positive-parts` (149–180). **Statements 1, 5 and 5a depend on it**, and through them 13 and 14.
4. Lines 2098–2104 (before Statement 13), 2135–2140 (the remark with 0.0955) and the last step of its proof (2202–2218).
5. Statement 5a, step `bounded-approximation` (970–995).
6. Statement 2a with its proof (369–440), and positivity of `σ_ω` (about 117–127).
7. Statement 3, "(i) gives (ii)" (line 576 and the lines after it).
8. Statement 6, complex conjugation (1117–1127).
9. The qubit example (1709–1727) and the range of the second test (2077–2083).

**Could the rest stand as accepted without them?** Mostly yes, with one real dependence.

- Items 1, 8 and 9 can be cut and nothing else changes. No numbered statement uses them.
- Item 2: the bounds `ℓ ≤ f_1 ≤ U` and the defect bound stand without the new display.
- Item 4: the last step of 13 is needed for the interval `1/(12k²)`, not for the sufficient condition. The two paragraphs are commentary.
- Items 6 and 7 are written-out versions of what the first review accepted in shorter form.
- **Item 3 is load-bearing.** It fills a step the first review found unexplained, so Statements 1, 5, 5a and what follows from them should
  not be called accepted before it has been read. It is one page and elementary. Item 5 is needed for 5a in the same way.

## The two standards

Elementary: met. The notions beyond the allowed list (free, contact vector, Choi matrix, partial transpose, entanglement breaking, less noisy,
relative entropy, witness) are defined at first use, and the words have a drawn qubit tree. The proofs of 12 and 15 remain dense.

From the Book: Statement 3 as an equivalence on the space of words is the natural form. Minor 2(b) would complete it: the same matrix `D`,
tested against itself, shows that finite supports do not follow the limiting map. The node is long. Two nodes, split at "Part 2", would read
better; that is for the orchestrator and not a condition.

## Checked

Commands: `nice -n 10 bin/light [-m 4] -- .venv/bin/python -B scratch/review-mc-free-r2/<script>`.

- Tests `test_free.py`, `test_part2.py`, `test_part2_fields.py`: 36 passed, 11 s.
- `items.py`: items 1, 2, 5, 6, 7 and the uniform bound of minor 1. `s14.py`: Statement 14, best `c`, the two-sided bound, the orders for `k` up to
  10¹⁰.
- `eb_bound.py`: `t_N` against `t_P` and `1/(12k²)`; the least `k` are 17 and 49, the comparison repeated in exact fractions for `k < 60`.
- `eb_bound3.py 110 80 0.9`: one random support, `k = 110`, `D = 80`, `m = 39110`, `t = 0.9 t_P`. The left side of 2(b) is 1.2250. The right side
  is 1.1717, the largest value found from 6 starts (1.1722 from 16 starts in an earlier run), a search and not a certified maximum. `k` times the least
  eigenvalue of the partial transpose is 0.054. So this support is numerically PPT and not entanglement breaking. That `t` is 2.7 times
  `1/(12k²)`, so it does not illustrate Statement 13. At `D ≤ 60` and `k ≤ 60` (`eb_bound.py`, `eb_bound2.py`) the finite-size corrections
  were still too large to show the violation.
- **Re-derived by hand:** all nine items; Statement 1's iteration and repair of prices; 2a; the necessity and the edge in 3; edges and atoms in 4;
  4a; the near-price inequality and the gap bound in 5; 5a. In round 1: Statements 10, 11, 13, 14 and the parts of 12, 15, 16 named in `mc-free-part2.md`.
- **Sources opened at the cited place:** Aubrun–Szarek–Ye (Theorem 2.3, Proposition 3.1, Remark 3.2, §7.2); Fukuda–Nechita (Eqs. (2.28), (5.2), (10.1),
  (10.2), Theorems 8.4 and 10.1, Remark 10.2); Nechita (Proposition 7.1, Corollary 7.4); Nechita–Park (Proposition 2.5, Eq. (9)); Winter
  (Corollary 4); Vidal–Dür–Cirac (Theorem, Eq. (12)); Cross–Li–Smith (Appendix J); Belzig et al. (Lemma 4.1); Hayden–Leung–Winter (question 2).
- **Only read, relying on the first review:** the split-trace and attainment steps of Statement 1, the algebra in the first steps of Statement 6,
  Statements 7, 8 and 9, and the numerical tables of Part 1.
- **Not checked:** the proof behind Aubrun–Szarek–Ye §7.2; Zhao–Chen Lemma 3, Nica–Speicher, Meckes–Meckes and Collins–Fukuda–Nechita at the cited
  places; whether the argument of 2(b) is already in print.
