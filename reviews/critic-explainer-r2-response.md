# Copies are sites · response to round 2

Answer to `reviews/critic-explainer-r2.md` (NOT READY, 8/10). The page is
`print/out/artifacts/manycopy-explainer.html`, rebuilt from `manycopy/web/`. I checked every finding
and every one of the 27 replacements against the accepted node it cites before changing anything. I
also reproduced the critic's numbers:

- the §7 counterexample: the entropy falls by 0.00133411 bits at t = 0.001, with slope −(0.6/√2) log₂9 = −1.34488528;
- +0.30289659 bits at t = 1, p = 3;
- 1559/81840000 at m = 0.99, n = 1024;
- 1.54×10⁻¹⁰ at the Fig. 6 pointer position;
- 400 upper bounds of 1 on the n = 1, log₂N = 80 ray.

Nothing in the critique is wrong. Where I worded a replacement differently, the table says why.

**Checks.** 70 tests, all passing (62 before). `node print/check/single.mjs` holds. The Playwright pass
ran in light and dark at 1280×800 and 390×844 with no console error, no outside request and no
sideways scroll. It now also drives every state the critique reached, in all four configurations, and
saves them as `manycopy/web/shots/r2-*.png`. I looked at every changed figure in both themes at both
sizes.

## Corrections before publication

| # | Finding | Verdict | What changed | Test |
|---|---|---|---|---|
| 1 | §7: the logarithmic rise belongs to the slack, not the entropy | Done; right (mc-fluct St. 2: the expansion is of G = s − ⟨K⟩, and g₁ = 0 only for G at a product of contacts) | Replacement 9, plus one sentence that teaches the counterexample: "The entropy alone can fall at first order; the slack cannot." The conditional radius, copy-count dependence and open flat case stay as they were. | `fluct.test.mjs`: the critic's example (a new Schmidt weight sin²t/2 opens while the entropy falls; −0.00133411 at t = 0.001; slope −1.34488528) |
| 2 | §7, Fig. 9: two angle ranges; [p*, p₀]; 3/256 rounded up | Done, and a little further | Replacements 11, 12 and 13 (3/256 = 0.01171875). The figure itself now ends at π/4, the slider's end and the limit of the pair mixing (s ≤ ½), so "every selectable tilt" and the plot agree. The caption says why it stops there. The lead reads "For a Rényi price of some orders it can". The magnified panel is added (finding in "Browser" below). | `fluct.test.mjs`: negative on all of [0, π/4] at p = 3; +0.30289659 at t = 1 (off the figure); p* < 3 < p₀; 3/256 exact |
| 3 | §8, Fig. 11: NaN from N = 2^L overflow; caption false at N = 1; accessible name | Done | `pureLevel` no longer forms N above L = 40. `capFromLog2N(L, n) = (L − log₂e + (L + log₂e)2^−L)/(2n)` is the critic's bound. I rederived it: ln k ≤ ∫ₖ^{k+1} ln x dx gives ln N! ≤ N ln N − N + 1 + ln N. Below L = 40 the computation over N is kept. Replacements 14, 15 and 16 are applied. The ray legend says "upper bounds (dots), Bell lower bounds (rings)". At N = 1 the caption reads "upper bound 0.000 … lower bound 0.000", which is true. | `bosons.test.mjs`: the bound lies above the exact cap for L ≤ 60 and within (L + 2)2^−L of it. Every point of every selectable ray (S = 0.05, 0.5, 0.99, 1; n = 1…40; log₂N = 0…80; over 10⁵ points) is finite, with 0 ≤ Bell lower ≤ upper ≤ limit ≤ S and upper within log₂e/(2n) of the limit. The n = 1, L = 80 ray has 400 upper bounds of 1. N = 1 gives 0, 0, 0. In the browser: 400 dots, none non-finite, in all four configurations. |
| 4 | Literal overstatements in §1, §5, §6, §10 and Fig. 12 | Done | Replacements 1, 2, 4, 7, 8, 17 and 22. In no. 22 I wrote "Hastings' random construction, with Shor's equivalence, proves that such states exist", because Shor's paper is an equivalence, not a construction. It also says the two deterministic-algorithm preprints do not say where "sufficiently large" begins (mc-meanfield: "Neither algorithm supplies its starting threshold"). | `page.test.mjs` (round-2 test) |
| 5 | §3 Fig. 4 and §5 Fig. 6: near-zero values | Done | **Fig. 4:** the log scale now starts at 10⁻⁵. The least positive gap any setting can show is 1559/81840000 ≈ 1.905×10⁻⁵ at \|m\| = 0.99, n = 1024, so a fixed floor covers every setting. Exact zero keeps its own row. The two thresholds (`GAP_FLOOR`, `GAP_ZERO`) now live in `meanfield.mjs` with a test. **Fig. 6 and Fig. 6b:** "0" is printed only at analytic contacts (the two contact buttons, and the product at θ = 0), with the sub-line "exactly: a contact" or "a product of contacts". A value below 10⁻¹³ reads "\|·\| < 10⁻¹³, rounding level". A value below 10⁻⁶ carries "computed, error below 10⁻¹³". The critic's pointer reading now shows 1.54×10⁻¹⁰ with that note. | `meanfield.test.mjs`: every positive gap ≥ 10⁻⁵; the zero row holds exactly the analytic zeros (J = −1, or \|m\| = 1). `fmt.test.mjs`: the slacks are within 10⁻¹⁴ of their analytic values at the contacts, at the two-rung products and next to the centre (against the exact quadratic term); the three kinds of readout. |

## The new experiments and §9

| Finding | Verdict | What changed |
|---|---|---|
| Fig. 6b: "0.0010" describes the random sweep only; samples are not a bound; a negative float would need verification | Done | Replacements 3, 5 and 6. The README now says the 200-seed sweep is random seeds only and that the one-rung preset reaches 9.88×10⁻⁸. |
| Fig. 13b: cite Statement 9 at the figure; print the weights there | Done differently (computed, not typed) | The caption prints the probabilities from `chain.mjs` for all three preparations: 0.5/0.5; 0.8/0.2; and 0.25, 0.34, 0.16, 0.25 at s = 0.6, t = π/4, independent of the live §1 dial. For the chord preparation: "On the house support formation is additive at every block length, F_n = n F(s) (mc-ladder, Statement 9), so the cost is F(0.6), and independent chord draws attain the least density." Test: `prep.test.mjs`. |
| §9: restore the universal almost-sure bound for the upper density; stationarity only adds the ordinary limit | Done; right (mc-infinite, proof of St. 2: "the event {s̄_A < E_C} has zero probability", for every decomposition; St. 3 for stationary laws) | Replacement 18, worded as "In every preparation, even one whose outcomes are mixed states, almost every draw has density at least the cost. When the law of the draws is unchanged by a shift along the ladder, the density is moreover an ordinary limit, almost surely." The definition paragraph now says the density is the upper limit "since the ratio need not settle", and the shell sentence ends "which is why the density is defined by the upper limit". The claim box cites "Statement 2 and its proof" for the universal bound and Statement 3 for the ordinary limit. I also removed a round-1 test entry that banned the universal sentence. |

## Round-one disposition

| R1 | Remaining note | Done |
|---|---|---|
| 1 §7 | entropy/slack wording; tilt ranges | Corrections 1–2 |
| 2 §6 | "modulo its orbit" in the closing claim | Replacement 8 |
| 4 §10 | narrow the opening survey sentence | Replacement 22 (adapted, above) |
| 5 §1 | "the draw is a … probability law" | Replacement 1 |
| 7 §5 | the aligned centre contact in the claim box | Replacement 4 |
| 3, 6, 8, 9 | passed | — |

## Browser and presentation

| Finding | Done | How |
|---|---|---|
| Fig. 13b phone legend 19 px outside the figure | Yes | Replacement 21. The legend lies inside the figure at both widths (checked). I also draw the "mean of this preparation" label last, so its halo keeps it readable over the draws. |
| Fig. 6b keeps a 639-unit viewBox after a resize | Yes | `initTwoRung` returns its draw, and the section redraw calls both figures. Checked: 639 → 358 at 390 px. |
| Fig. 9 at p*: the dip is never sampled | Yes, the inset | A lower panel shows the first 0.006 rad at the current order, on a linear scale fitted to the curve, in a unit 10^e (`unitTicks`, tested). It always draws (no layout jump). At p* it shows the dip, the zero crossing at t ≈ 0.0049 (accent dot) and the tilt marker when the tilt is inside it. At other orders it shows the quadratic start. Looked at in all four configurations. |
| Define "atom" and "contact" at first use | Yes | Replacement 2 for atoms. In §5: "A pure pair at which the plane meets the cost (slack 0) is a contact; here the contacts are the aligned pairs at the centre and at the permutations of (2/3, 1/6, 1/6)." §7 now says "a product of contacts (§5)". |

Two small fixes found while looking at the pictures:

- The Fig. 9 caption printed vv's weight as "0.0000" at small tilts; it now uses significant digits.
- The Fig. 6b slider readout had three decimals for a step of 0.0025; it now has four.

## The 27 replacements

| No. | Place | Applied |
|---|---|---|
| 1 | §1 law and outcome | Verbatim |
| 2 | §1 atom | Verbatim |
| 3 | §5 numerical evidence | Verbatim |
| 4 | §5 aligned centre contact | Verbatim (and "contact" defined in the prose) |
| 5 | Fig. 6b scope of the minimum | Verbatim |
| 6 | Fig. 6b conditional negative reading | Verbatim |
| 7 | §6 finite orders | Verbatim |
| 8 | §6 modulo the orbit | Verbatim |
| 9 | §7 slack expansion | Verbatim, plus "The entropy alone can fall at first order; the slack cannot." |
| 10 | §7 smooth expansion | Verbatim (mc-fluct St. 4: h(u) = \|u\|^{2p} is C² at zero) |
| 11 | §7 order range | Verbatim (St. 4: "arbitrarily local binding throughout [p*, p₀]") |
| 12 | Fig. 9 slider domain | Verbatim, and the plot now has the same range |
| 13 | §7 3/256 | Verbatim |
| 14 | Fig. 11 ring sentence | Verbatim |
| 15 | Fig. 11 plotted quantities | Verbatim |
| 16 | Fig. 11 accessible name | Verbatim |
| 17 | Fig. 12 λ* ≈ | Verbatim |
| 18 | §9 lead | Same content, plainer: "In every preparation, even one whose outcomes are mixed states, …" |
| 19 | Fig. 13b dial probabilities | Computed from `chain.mjs` rather than typed; all three preparations print theirs |
| 20 | Fig. 13b cost theorem | Same content, with F_n = n F(s) written out and Statement 9 cited |
| 21 | Fig. 13b phone legend | Verbatim |
| 22 | §10 scope and provenance | Adapted: Shor's part is an equivalence; the starting sizes are unknown |
| 23 | Fig. 6 log₂3 − 1/3 ≈ | Verbatim |
| 24 | Fig. 10 p* ≈ | Verbatim |
| 25 | Fig. 10 p₀ ≈ | Verbatim |
| 26 | §7 claim p₀ ≈ | Verbatim |
| 27 | Fig. 9 moved weight | Verbatim |

## Not done

Nothing.

One remark on the brief's test for Fig. 11: an upper bound "never below the limit" cannot hold. Since
log₂N! ≤ N log₂N, the finite cap lies at or below γ/2 everywhere. It equals the limit only where both
are S, or at N = 1 where both are 0. The test therefore checks 0 ≤ Bell lower bound ≤ upper bound ≤
limit ≤ S, and that the upper bound is within log₂e/(2n) of the limit.
