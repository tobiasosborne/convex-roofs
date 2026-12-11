# Copies are sites · round 2

**NOT READY · 8/10.** Both new experiments teach their intended idea, and their displayed prices check out. Several reachable outcomes still contradict the page. A new Schmidt amplitude can open while the entropy falls in §7. At order 3 the same section calls every plotted tilt negative while its own curve turns positive. A legal setting in §8 gives 388 of 400 upper bounds invalid coordinates. The fixes are local. This review covers the single-file artifact at `5a4e3eb`.

## Corrections before publication

1. **§7, the quantity with the logarithmic rise.** “If a new Schmidt component opens at first order, the entropy gains about t² log₂(1/t²) bits.” At a product of contacts the *slack* has zero linear term. The existing weights can give the entropy itself a linear term of either sign. For a concrete contact, flag the §1 state at s = 0.6 against |22⟩ with equal probabilities in orthogonal local sectors. Reading the sector preserves the states, so its optimal ensemble includes the chord ray c = (√0.9, √0.1, 0) in the correlated basis |ii⟩. From c⊗c, tilt the first rung towards (√0.1, −√0.9, 1)/√2. The new Schmidt weight is sin²(t)/2. The total entropy nevertheless **falls by 0.00133411 bits at t = 0.001**. Its derivative is −1.34488528 bits/rad. A strictly positive quadratic coefficient also settles the sign along that fixed tilt near zero. The higher-order question remains in a zero direction. The conditional radius, dependence on copy count and open flat case are now correctly stated. Keep them. [Directional expansion and hypotheses, Statements 2–3a](../nodes/mc-fluct.md#stability-of-a-product-of-contacts) · [Flag and chord, Statements 5 and 9](../nodes/mc-ladder.md)

2. **§7, Fig. 9 has two angle ranges.** At p = 3 the readout says “Slack negative for every tilt shown.” The graph extends to π/2. At t = 1 rad its slack is **+0.30289659 bits** from the displayed spectrum (1−s, s/9 repeated nine times), s = sin²(t). “Every selectable tilt” is correct because the slider ends at π/4. The one-copy field supports the rank-two example through p₀. Restrict the introductory binding statement to [p*, p₀]. Also give the certified antisymmetric radius as 3/256 rad. The readout’s “3/256 = 0.01172” rounds *up* from 0.01171875 inside an “at least” claim. [Statements 4–5](../nodes/mc-fluct.md#smooth-costs-can-bind-locally)

3. **§8, Fig. 11 loses its finite bounds.** Focus the ring. Use Shift+Left to reach n = 1 and Shift+Up to reach log₂N = 80. The ray has 400 points. From site 13 onwards Chromium reports `<circle> attribute cy: Expected length, "NaN"`. At site 13, log₂N = 1040. Forming N in binary64 overflows. At S = 1, all **400** upper bounds should be 1 on this ray. The caption also says “The finite reading at the ring is lower.” At N = 1 both yield and limit are exactly zero. The accessible name describes finite dots as proved yields, although the proof supplies bounds. [Factorial cap and scaled limit, Statements 2–3](../nodes/bo-limits.tex) · [Browser reproduction](../scratch/critic-explainer/r2/1280-light.json)

   Replace the large-N branch of `pureLevel` in `bosons.mjs` with a finite upper bound in terms of L = log₂N. One elementary choice is `Math.min(S, (L - Math.LOG2E + (L + Math.LOG2E) * 2 ** (-L)) / (2 * n))` for L > 40. Summing the integral bound for increasing log gives log(N!) ≤ N log N − N + 1 + log N. This also supplies an upper remainder, which the current truncated Stirling expression omits. Keep the small-N computation. Check the entire rendered ray, including Bell lower bounds and finite SVG coordinates.

4. **§1, §5, §6, §10 and Fig. 12 still contain smaller literal overstatements.** A draw is an outcome of a law. An aligned centre contact has overlap one, while a different centre orientation can have overlap zero. At finite Rényi order every positive weight enters the power sum. Strictness of the product is modulo its rotation orbit. The deterministic constructions in the accepted literature review include two algorithmic preprints in addition to the September formula. The exact two-boson interpolation parameter is a root whose six-decimal display is approximate. Source replacements follow below. [Fixed-target test and contacts](../nodes/mc-ladder.md) · [Orders and orbit, Statements 6–9](../nodes/mc-renyi.md) · [Construction status, Statements 4–5](../nodes/mc-meanfield.md) · [Source interpolation, Statement 6(ix)](../nodes/sh-rates.tex)

5. **§3 and §5, near-zero values.** In Fig. 4 choose the antiferromagnet, m = 0.99 and n = 1024. The caption correctly gives a gap of 1.90×10⁻⁵. The ring sits on the 10⁻⁴ tick. Interpolating the adjacent magnetisations gives the exact gap 1559/81840000. Extend the positive log scale to include the smallest plotted positive gap, keeping exact zero on its own row. In Fig. 6 a pointer move to (0.33336329, 0.33330338, 0.33333332) gives a positive slack of about 1.54×10⁻¹⁰ displayed as “0”. Reserve exact zero for analytic contacts and label tiny numerical values with their precision. [Fig. 4 ordinates](../scratch/critic-explainer/r2/plot_checks.json) · [Fig. 6 pointer readings](../scratch/critic-explainer/r2/triangle.json) · [Mean-field pair problem](../nodes/mc-meanfield.md) · [Qutrit equality cases](../nodes/mc-ladder.md)

## The new experiments

**Fig. 6b.** The state is the full-rank isotropic pair of qutrits with overlap 8/9. Its certified one-copy cost is log₂3−1/3. Two-copy additivity is **open** in the accepted record. The house-state additivity theorem requires a support on which tracing out one party breaks entanglement with an extra system. The full qutrit support fails that hypothesis. I independently grouped the 81 amplitudes by Alice and Bob, took singular values, and evaluated the full 81×81 summed plane. At θ = π/4 the entropy / plane were 2.478707 / −0.163408 for entangling the rungs, 1.729185 / 1.169925 for tilting one, and 2.312520 / 0.039945 for random seed 1. The minimum over **200 random seeds × 90 nonzero angles** was 0.001042938 bits at seed 156, θ = 1°. The one-rung preset reaches 0.000000098846 bits on that same grid. The “0.0010” therefore describes the random sweep only. These finite samples provide no all-rays lower bound. On a continuous branch the slack approaches zero as θ tends to zero. A rigorously negative ray would prove binding. A negative floating-point reading would need verification. [Statement 3a and Statement 12](../nodes/mc-ladder.md) · [All 202 minima](../scratch/critic-explainer/r2/sweep.json)

**Fig. 13b.** I reconstructed the mixtures and checked the full block average. The equally likely chord rays each have entropy h₂(0.1) = **0.468995594**. Bell signs with probabilities 0.8 and 0.2 each cost **1**. The four rotated columns have weights (0.25, 0.34, 0.16, 0.25) and block entropies (0.937991187, 1.833764907, 1, 0.937991187). Their weighted mean divided by two is **0.626237831**. The long-run means give all three printed numbers. For two independent dial redraws, the reconstructed first-240 averages were 0.6063 and 0.6386, as displayed. The chord law is a genuine minimiser. Statement 9 identifies the house cost using the one-copy chord and Vidal–Dür–Cirac additivity with any companion. The infinite-chain variational theorem then interprets that cost as the minimum mean upper density. The graph demonstrates the attainment. Cite Statement 9 at the new figure and print the weights there since the opening Fig. 1 uses four equal weights. [House-state proof](../nodes/mc-ladder.md) · [Vidal–Dür–Cirac, Example 1 and Eqs. (7)–(12)](../refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.pdf) · [Infinite-chain Statements 2–3](../nodes/mc-infinite.md)

**One missing lesson in §9.** The lead restricts its almost-sure lower bound to stationary preparations. Statement 2 proves the lower bound for the **upper density of almost every draw of every decomposition**, including mixed outcomes. Stationarity gives existence of the ordinary limit. Restoring those two sentences delivers the seventh reader goal and explains why the shell example uses a limsup. [Statement 2, conditional-event argument, and Statement 3](../nodes/mc-infinite.md)

## Round-one disposition

| R1 | Finding after exercising the revised artifact |
|---|---|
| 1 · §7 jump | Universal jump removed. Fixed n, sufficient hypotheses and open case correct. The entropy/slack wording and tilt domains still need the corrections above. |
| 2 · §6 transition | The witness, exact regimes and search evidence are distinguishable. Fig. 8 shows the downturn at order one. Restore “modulo its orbit” in the closing claim. |
| 3 · §6 rounding | Passed. Using 70-digit arithmetic and the certified purity fractions, all four printed endpoints enclosed their values in **32 nonexact rows** at dimensions 3–8. At d = 7, p = 4 the binding reads 0.1850 to 0.3226. All 300 search dots matched their run rows, the six infinite-order displays matched the exact formulas, and 42 three-copy witnesses rounded outward. |
| 4 · §10 provenance | Matsumoto–Yura scope and both conditional Shou–Gorshkov inputs are correct. Narrow the opening survey sentence. |
| 5 · §1 preparations | Joint law, target and marginal now distinguished in the second paragraph. At s = 1, t = π/4 the third column correctly says “no atom.” Correct the first paragraph’s “The draw is a … probability law.” |
| 6 · §2 swap | Passed. The sign-first price is a lower bound, attained by the illustrated refinement. Both unlike atoms have weight ¼. |
| 7 · §5 orientation | The readout and trace-zero example now distinguish orientations. Specify the aligned centre contact in the claim box. |
| 8 · §8 quantifiers | The two limit orders and the distinction between an infimum over sources and a chosen source at s = ½ are correct. Fig. 11 introduces the separate failure above. |
| 9 · §9 windows | Passed. Shell peak s/(2s−1), return to zero at 3s−1, upper limit ½ and lower limit zero agree with direct counts. |

## Browser and presentation

I operated every demo control with mouse and keyboard on the built file at 1280×800 and 390×844, light and dark. All **12 new controls** also changed the intended state with touch in all four configurations. Vertical touch drags starting on both replacement grips moved the handle with zero page scroll. No external request or horizontal page overflow occurred. The 62 tests and the single-file check pass. Independent checks covered every section. The detailed values, interval endpoints, screenshots and browser logs are saved together. [Values](../scratch/critic-explainer/r2/numbers.json) · [Intervals](../scratch/critic-explainer/r2/intervals.json) · [Screens and reproduction scripts](../scratch/critic-explainer/r2/)

The §1 dial exposes the price of correlation. The §2 sign switch raises cost from 0 to ½ bit. In §3 the ferromagnet at zero magnetisation distinguishes a single power from a mixture, and §4’s telling four rungs expose an entropy difference of one bit. In §6 changing order moves the explicit trial through two bits. In §8 the source dial separately compares distillation with the cost. In §10 the unlike flag words occupy half the square at a fair flag, giving the Δ/4 lower bound per site. The repaired §5 and §9 now carry the two lessons that previously relied on prose.

On a phone the Fig. 13b dial legend starts **19 px outside** the SVG. Shorten it to “Number = pair drawn. Arc = entangled rungs.” Fig. 6b retains a 639-unit desktop viewBox at 358 px after resizing until a tilt control is touched. Return its draw function from the initializer and include it in the section redraw. The least clear interaction is Fig. 9 at p*: the chosen tilt can have a negative readout while the main graph never samples the dip. A small magnified inset up to 0.006 rad would show the zero crossing. Define “atom” as a possible pure outcome at its first use and “contact” as a ray where the plane meets the price in §5. [Measured geometry](../scratch/critic-explainer/r2/edge_cases.json) · [Phone details, both themes](../scratch/critic-explainer/r2/new-390.jpg)

**First five changes.** Fix the §8 computation and bound labels, correct the §7 expansion, reconcile its angle ranges, restore the universal §9 upper-density statement, and correct the near-zero plot/readout in §§3 and 5.

## Exact source replacements

Each old string occurs once in the named file under `manycopy/web/` at the reviewed revision. The large-N calculation is given above. The same replacements are available as [machine-readable text](../scratch/critic-explainer/r2/replacements.json).

**1. §1 · law and outcome** · `index.html`

Old

```text
The draw is a
        <i>preparation</i>: a probability law on pure states whose average is <i>ρ</i>.
```

New

```text
The probability law for the draws is a <i>preparation</i>. The average of its pure-state projectors is <i>ρ</i>.
```

**2. §1 · define the first use of atom** · `index.html`

Old

```text
give four product atoms.
```

New

```text
give four labelled product outcomes, called atoms. At <i>s</i> = 1 their states coincide.
```

**3. §5 · numerical evidence** · `index.html`

Old

```text
A negative
          slack anywhere would prove that two copies bind.
```

New

```text
A ray with rigorously negative slack would prove that two copies bind. A negative numerical reading would need verification.
```

**4. §5 · identify the contact and show why its weight vanishes** · `index.html`

Old

```text
the centre has
        overlap 1 with Φ against the target’s 8/9, so no optimal preparation gives it weight.
```

New

```text
the aligned centre contact has overlap 1 with Φ. Every other contact has overlap 8/9, exactly the target’s overlap, so the centre contact receives zero weight in every optimal preparation.
```

**5. Fig. 6b · scope of the minimum** · `js/view-test.mjs`

Old

```text
On this family the least slack away from <i>θ</i> = 0, over ${curve.length - 1} angles, is
```

New

```text
Among the ${curve.length - 1} nonzero angles sampled on this family, the smallest computed slack is
```

**6. Fig. 6b · conditional negative readout** · `js/view-test.mjs`

Old

```text
": two copies would bind"
```

New

```text
": candidate negative slack; verify before concluding binding"
```

**7. §6 · finite orders** · `index.html`

Old

```text
large orders look only at the largest weight.
```

New

```text
larger finite orders give greater emphasis to the largest weight. Only the infinite-order price depends on that weight alone.
```

**8. §6 · local minimum** · `index.html`

Old

```text
it is a strict local
        minimum at every finite order
```

New

```text
it is a strict local minimum modulo rotations of the two occupied planes at every finite order
```

**9. §7 · slack expansion** · `index.html`

Old

```text
If a new Schmidt
          component opens at first order, the entropy gains about <i>t</i>² log₂(1/<i>t</i>²) bits, more than any
          change of order <i>t</i>². Tilts that open nothing are controlled by an inequality of Gour and Friedland.
          So no direction lowers the slack to second order. A second-order term that is zero or positive does not
          by itself rule out a descent at higher order.
```

New

```text
The summed plane cancels the entropy’s linear change at a product of contacts. A Schmidt amplitude opening at first order adds a positive term proportional to <i>t</i>² log₂(1/<i>t</i>²) to the slack. In directions with no first-order opening, the Gour–Friedland inequality gives a nonnegative quadratic coefficient. A positive coefficient keeps the slack positive along that direction near zero. A zero coefficient leaves higher orders undecided.
```

**10. §7 · the smooth expansion** · `index.html`

Old

```text
A Rényi price above order 1 has no logarithm: opening a component costs only order <i>t</i>².
```

New

```text
For finite Rényi order above 1 the entropy has an ordinary second-order expansion, even when a Schmidt amplitude opens.
```

**11. §7 · order range** · `index.html`

Old

```text
From an order <i>p</i>* on,
```

New

```text
For orders from <i>p</i>* through <i>p</i>₀, while the one-copy plane supports the price,
```

**12. Fig. 9 · slider domain** · `js/view-soft.mjs`

Old

```text
"every tilt shown"
```

New

```text
"every selectable tilt (up to π/4)"
```

**13. §7 · exact angular lower bound** · `js/view-soft.mjs`

Old

```text
`3/256 = ${fx(wedgeRadius(2), 5)}`
```

New

```text
`3/256 = ${fx(wedgeRadius(2), 8)}`
```

**14. Fig. 11 · finite ring including N = 1** · `js/view-two.mjs`

Old

```text
The finite reading at the ring is lower: the proved upper bound per site there is
```

New

```text
At the ring the yield per site has proved upper bound
```

**15. Fig. 11 · identify the quantities plotted** · `js/view-two.mjs`

Old

```text
Below: the finite readings at the points of the ray through the ring (small dots on the plane), against the limit.
```

New

```text
Below, dots give finite upper bounds along the ray through the ring. For a Bell rung, small open rings give lower bounds. The horizontal line gives the limit.
```

**16. Fig. 11 · accessible name** · `index.html`

Old

```text
Along the ray through the ring: the proved yield per site at each lattice point against the number of sites, and the limit
```

New

```text
Finite upper bounds on yield per site along the ray through the ring, the Bell lower bounds when available, and the limiting yield
```

**17. Fig. 12 · rounded root** · `js/view-two.mjs`

Old

```text
is reached exactly at <i>λ</i>* = ${fx(lstar, 6)}
```

New

```text
is reached at <i>λ</i>* ≈ ${fx(lstar, 6)}
```

**18. §9 · upper density versus ordinary limit** · `index.html`

Old

```text
For preparations that look the same after a shift along the
          ladder, almost every draw has density at least that.
```

New

```text
In every decomposition, almost every draw has upper entropy density at least the cost. When the law is unchanged by a shift of the ladder, the ordinary density limit exists almost surely.
```

**19. Fig. 13b · settings independent of the live §1 dial** · `js/view-chain.mjs`

Old

```text
with the weights of Fig. 1
```

New

```text
with respective probabilities 0.25, 0.34, 0.16 and 0.25
```

**20. Fig. 13b · identify the cost theorem** · `js/view-chain.mjs`

Old

```text
This preparation attains the cost: it is a minimiser.
```

New

```text
The house-state chord and additivity give this cost at every block length (mc-ladder, Statement 9). Independent chord draws therefore attain the minimum density.
```

**21. Fig. 13b · phone legend** · `js/view-chain.mjs`

Old

```text
atom number of each pair of rungs; a curve: the atom entangles them
```

New

```text
Number = pair drawn. Arc = entangled rungs.
```

**22. §10 · scope and provenance** · `index.html`

Old

```text
The known examples are random constructions proved to exist, or a formula
          whose matrices are far too large to assemble here, and none has a known optimal preparation. Here is how one
          is built.
```

New

```text
Hastings and Shor prove existence. Two preprints describe deterministic algorithms for sufficiently large dimensions, with the starting sizes unknown. Another preprint gives a formula whose matrices are too large to assemble here. The optimal preparation for the flagged witness below is unknown.
```

**23. Fig. 6 · exact price and its displayed approximation** · `js/view-test.mjs`

Old

```text
${fx(planePrice(), 4)} = log₂3 − 1/3
```

New

```text
log₂3 − 1/3 ≈ ${fx(planePrice(), 4)}
```

**24. Fig. 10 · exact and rounded threshold** · `js/view-soft.mjs`

Old

```text
2 ln 3/(2 ln 3 − 1) = ${fx(ps, 6)}
```

New

```text
2 ln 3/(2 ln 3 − 1) ≈ ${fx(ps, 6)}
```

**25. Fig. 10 · rounded endpoint** · `js/view-soft.mjs`

Old

```text
<i>p</i>₀ = ${fx(fieldEnd(), 3)}
```

New

```text
<i>p</i>₀ ≈ ${fx(fieldEnd(), 3)}
```

**26. §7 claim · rounded endpoint** · `index.html`

Old

```text
<i>p</i>₀ = <span id="soft-p0"></span>
```

New

```text
<i>p</i>₀ ≈ <span id="soft-p0"></span>
```

**27. Fig. 9 · rounded moved weight** · `js/view-soft.mjs`

Old

```text
take weight ${fx(Wt.moved, 4)} = 1/(4(1 − <i>s</i>))
```

New

```text
take weight 1/(4(1 − <i>s</i>)) ≈ ${fx(Wt.moved, 4)}
```
