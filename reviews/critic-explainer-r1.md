# Copies are sites · round 1

**6/10 · Fix needed.** The flag areas make the factor of four visible. Selecting four of the eight rungs reveals information that every triple misses. The main obstacle to learning from these experiments is that several headlines claim more than the experiment or its accepted node establishes.

## Blockers and replacement copy

1. **§7 promises a universal jump.** “For the entanglement of formation it must jump, at every fixed number of copies.” “That angle depends on the number of copies and shrinks as it grows.” The accepted statements control the entropy **slack above the summed supporting plane**. A nonnegative quadratic coefficient permits a higher-order descent. A sufficient radius gives a lower bound on the distance to a cheaper vector. The quoted tiny numbers are bounds for particular two-copy examples. Monotone shrinkage of the actual distance is unproved. Rectangularity in Hastings’ setting establishes failure of the square hypothesis. Flatness needs its own argument. [mc-fluct, Statements 2–3a](../nodes/mc-fluct.md)

   > At each fixed copy count, no direction lowers the slack to second order at a product of one-copy contacts. A Schmidt amplitude opening at first order adds a positive quadratic logarithm. If all factors are stiff for the one-site slack, or all are square invertible on their active spaces, cheaper vectors stay a positive angle away. The bound depends on the copy count. A uniform bound and the general flat, noninvertible case remain open. On two antisymmetric rungs a separate estimate gives 3/256 radians for orders 1 through 2.

2. **§6 conflates a trial, an optimum and a change of minimiser.** “Two copies of one simple state can be priced exactly, and binding arrives by a jump.” “Its two sites are correlated, and that pays back more.” At qutrit order 1 the trial costs 2.9183 bits against 2. The grey interval remains open at many finite orders. The proposed jump concerns the optimising **vector**. The price is continuous in the order. [mc-renyi, Statements 5–9 and numerical comparison](../nodes/mc-renyi.md)

   > At positive finite orders the singlet product is locally strict away from equivalent products. Above the trial crossing the leg-pair vector costs less than two bits, proving binding. Searches at dimensions 3–8 suggest this vector takes over at the crossing. The global minimum is known at infinite order, and for qutrits through order four. Only at infinite order does this product lose local stability.

   Fig. 8 says “the price rises along the whole family shown.” At order 1 it falls from 2.91830 at 0.95532 rad to 2.90104 at 1.05 rad. The plot clamps both to a fictitious plateau at +0.42. Replace with “The sampled curve stays above two bits away from the product on this interval.” Scale the axis to the data or explicitly mark values off scale.

3. **§6 prints narrower intervals than were proved.** At d = 7 and p = 4, “Binding … 0.1851 to 0.3225” rounds **both** endpoints inward from 0.18507859… and 0.32251054…. The known infinite-order formula also appears as a four-decimal number followed by “exactly”. The run specification distinguishes exact formulas, floating evaluations and outward rounding. [Run specification](../runs/mc-renyi/README.md)

   > The proved interval rounds outward to 0.1850 through 0.3226 bits per site. At infinite order the exact cost is log₂(2d/(d−1)) ≈ 1.2224 bits for d = 7.

   Apply directed rounding to every printed inequality, including the three-copy witness and the flag lower bound. Keep ordinary rounding for measurements labelled approximate.

4. **§10 overextends a refereed result and omits part of a conditional input.** “Zero binding is known … on antisymmetric supports (Matsumoto and Yura)” would settle §6’s open ordinary-entropy case in higher dimensions. Their support is the totally antisymmetric subspace of d−1 particles with d levels each, split one system against the remaining d−2. “No demo can compute such a state” and “Nobody can write down its optimal preparation” turn a practical limitation and an unknown into impossibilities. [mc-ladder, Statement 6](../nodes/mc-ladder.md) · [mc-meanfield, Statements 4–5](../nodes/mc-meanfield.md)

   > For two antisymmetric qutrits, additivity is refereed. The general Matsumoto–Yura family has d−1 particles with d levels. Hastings and Shor give unconditional existence of binding. Conditional on the unrefereed Shou–Gorshkov Theorem 1.1 **and its Bell-input comparison in Propositions 4.2–4.3**, a particular state has a formula and a positive lower bound. Its dimensions preclude assembling its matrix here. Its optimal preparation is unknown.

5. **Introduction and §1 confuse an ensemble, a ray and a marginal.** “All together by a pure state of all n copies” cannot prepare a mixed target without a draw. “Entangling the rungs … raises the on-site part” fails when Bob alone entangles his sites and Alice stays pure. At s = 1 and t = π/4 the third column has exactly zero weight, yet the card reports on-site 1.300, correlation 0.093 and price 1.208 for it. The true surviving ray has price 2. [mc-ladder, Statements 1–3, 9](../nodes/mc-ladder.md)

   > A joint preparation draws a pure ladder at random. The average of the drawn projectors is the n-copy target. Every preparation has mean on-site cost at least nE_F. A strict saving requires the mean correlation to exceed the on-site penalty. On this dial the middle rays entangle the rungs when s < 1 and t > 0.

   Collapse the pure endpoint to its one distinct ray or suppress zero-weight columns before normalisation.

6. **§2 mistakes an attaining measurement for a necessary basis.** “A preparation whose atoms all have a definite swap sign must use (01 + 10)/√2 and (01 − 10)/√2.” The odd sector is one-dimensional. The even sector also contains 00 and 11. Rotating 00 into the symmetric unlike-letter vector preserves the fair ensemble mean and every sign. [mc-ladder, Statement 10](../nodes/mc-ladder.md)

   > On this fair-bit target, reading the sign first costs at least half a bit per block. The displayed refinement reaches the bound. The two unlike-letter outcomes each cost one bit and together occur half the time.

7. **§5 calls a worst-orientation gap the gap of a ray.** “On a pure pair … the inequality becomes” the triangle formula. At the centre, a diagonal maximally entangled vector and a trace-zero maximally entangled vector have the same Schmidt triple. Their actual slacks are 0 and 3 bits. Moreover the aligned centre has overlap 1 with Φ and the other aligned contacts have overlap 8/9. An optimal ensemble at the specified mean 8/9 can give the centre no positive weight. [mc-ladder, Statement 12](../nodes/mc-ladder.md)

   > At fixed Schmidt weights the triangle displays the smallest possible slack over local orientations. Alignment maximises the plane through |Tr M| ≤ Σ√μᵢ. Equality in the triangle holds at the centre and the three permutations of (2/3,1/6,1/6). The nine-ray preparation at this target uses the latter type.

8. **§8 drops two quantifiers.** “In n it is not [exact]; and the two limits do not commute.” The house support is itself additive, and the iterated Schur limits coincide at zero cost. “A chosen source reaches it with two bosons” follows a claim about all mixed house states off axis, but the explicit construction is at s = ½. [bo-limits, Statements 2–3](../nodes/bo-limits.tex) · [sh-rates-2, Statement 6(ix)](../nodes/sh-rates.tex)

   > Mean field in the site direction can fail. The two orders of the Schur limits give E_C and zero respectively, so they differ exactly when E_C > 0. For mixed house states off axis the infimum of distillation rates over sources requires exponentially many bosons to reach E_C. At s = ½, one choice attains it with two bosons for every block length.

9. **§9 mislabels the finite shells.** “Shells of sizes 1, 3, 9, 27, …” are shells *starting* at those radii, each of length 2s per side. “Swings between 0 and ½” describes limiting extrema. The default window already displays 18/34 > ½, and radius 1 gives 2/2. [mc-infinite, Statement 2 and its shell example](../nodes/mc-infinite.md)

   > A shell starting at s contains s pairs on each side. The centred density peaks at s/(2s−1) and returns to zero at radius 3s−1. Its upper limit is ½ and its lower limit is zero.

## Ranked findings

1. **§5 is the weakest demo for its stated idea.** The reader can test one rung. Goal 4 asks what disqualifies a *block* preparation. Keep the triangle as a first step. Then let the reader tilt a two-rung ray, plotting its actual entropy and summed plane against tilt. Show their signed difference and identify the tested family. The 21 searches leave the all-rays qutrit question open.
2. **Goal 7 has no interactive demonstration of minimising over preparations.** §9 teaches boundary entropy exceptionally well, but every tested source has E_C = 0. At the §1 state with s = 0.6, let readers switch between the optimal chord draws and Bell-sign draws of the same target. Alice sees 0.469 versus 1 bit per rung. Explain that the theorem applies even to decompositions with mixed outcomes and guarantees a pure preparation attaining the minimum almost surely.
3. **§§6–7 need local definitions at the controls.** Mark the trial crossing “candidate costs tie”. Identify the product orbit as independent rotations of the two occupied planes. Give the laboratory’s state explicitly as the uniform mixture on the antisymmetric support. Averaging the rotated copies of a trial vector gives the required target, which is why its cost can bound the roof. At the exact soft threshold the quadratic coefficient vanishes and a higher-order term already binds. Offer a threshold preset and a tilt control. Show how opposite tilt signs cancel coherence while weights preserve the target. Identify Wang’s two unchecked predictions separately (all dimensions through order 2, and the three-qutrit infinite-order value).
4. **§3 explains mixtures but hides the prescribed state.** Specify the diagonal marginal (I+mZ)/2. A pure |+⟩ also has m = 0 and forbids the all-up/all-down mixture. Show the diagonal example’s two mixture components with weights (1±m)/2. With the antiferromagnet at m = ±1, the label takes log(0) and Chromium reports an invalid SVG coordinate. Draw zero separately and call the plotted sizes a sample. Distinguish this one-site constraint from §1, where the full block average must equal the target and product atoms may have correlated labels.
5. **§§1, 2, 4 and 10 teach through operations.** Start §1 at zero tilt so the reader creates the first correlation. In §2 put each outcome’s weight beside its price. In §4 show the even-parity words on the telling four. Code distance eliminates off-diagonal entries. The absence of a parity check on three or fewer sites gives uniform triples. In §10 the off-diagonal word labels are transposed relative to “copy 1 →, copy 2 ↓”. Exchange them. Both long integers and the quoted sizes check. The bounds 3.9·10⁴ and 7.8·10³² optimise separately. Output 183 is sharp for the cited asymptotic Bell test. Output 182 comes from a different, unrefereed construction. Restore the referee’s two named numerical checks for Dong and Fang’s independent preprint dependency. The footer should also credit the table’s literature quotations. [Referee wording](../explore/two-qubit-cost/referee.md)
6. **§8 needs a visible distinction between a limit and the finite reading.** At the opening ring the limiting value is 0.750 but the finite yield is at most about 0.690. Even above the dashed line, at n = 1, N = 8, S = 1, the finite cap is log₂(8!)/16 < 1. Draw a sequence of points along a fixed ray. Label the source plot’s chord and Bell endpoints with the actual draws. For two bosons each irreducible swap representation has dimension one, so the Schur yield is zero even when distillation is positive. Showing this would distinguish the two readings.
7. **Interaction and legibility.** All 43 non-link controls responded to mouse and keyboard. On the emulated phone, vertical drags in §§5 and 8 cancel after about 20 px and scroll the page. Reserve the handle for two-dimensional touch. In §5 Right moves the dot left. Light-mode ochre text on paper measures 3.58:1. Captions saying “lighter” (§5) and “darker” (§8) reverse meaning in dark mode. Give the shading an explicit key. Leave space for §1’s clipped right-edge values at high s. The house typography, direct labels, phone stacking and flag-table reflow work in both themes.

**Numerical spot checks.** Selected browser readings below agree with independent calculations to the displayed precision. Costs are in bits.

| Demo and setting | Reading |
|---|---|
| 1 · s = 0.6, t = π/4 | On-site excess 0.5310, correlation 0.2165, price 1.2525 |
| 2 · Sign first | On-site 1, correlation ½, block price ½ |
| 3 · Antiferromagnet, n = 9, m = 0.37 | Power and mixture 0.1369, exact minimum ≈ 0.0367 |
| 4 · First four rungs | Alice’s entropies 3 and 4, correlations 1 and 0 |
| 5 · Product corner | Entropy 0, highest plane −0.4150, gap 0.415 |
| 6 · d = 8, infinite order | Trial and minimum ≈ 1.193, binding ≈ 0.4037 |
| 7 · Order 2 | Quadratic coefficient −0.285, saving 0.000176 at tilt 0.05 |
| 8 · Bell-source weights 0, 0.579, 1 | Rates 0.2946, 0.3546, 0.5944. The N = 3 joint and summed yields match 5/24 and 1/3 |
| 9 · Reflected, radius 243 | One-sided 243 cuts over 243 sites, centred zero over 486 |
| 10 · Fair flag | Two unlike words each weigh ¼, total probability ½, guaranteed saving Δ/4 per site |

**Checked.** All 38 repository tests and the single-file check passed. In headless Chromium at 1280×800 and 390×844, light and dark, no outside requests or horizontal page overflow occurred. The independent audit matched 142 displayed quantities to the stated precision across the ten demos, including extrema, and mapped all 300 search dots to the six run files. Agreement to nearest decimal is weaker than a certified interval. [Calculations](../scratch/critic-explainer/audit_values.py) · [Values](../scratch/critic-explainer/numbers.json) · [Gesture traces](../scratch/critic-explainer/gestures.json) · [Phone in dark mode](../scratch/critic-explainer/screens/phone-dark-09.png) · [Endpoint reproductions](../scratch/critic-explainer/probes.json)

## Five changes first

1. Rewrite §7 around the slack, the radius hypotheses and the open cases.
2. Separate §6’s witness, optimum and numerical transition and render honest bounds and the full tilt curve.
3. Correct the scope and endpoint errors in §§1–3 and 8–10, beginning with antisymmetric additivity.
4. Give §5 a genuine two-rung test and §9 a switch between preparations of the same target.
5. Fix vertical touch, arrow direction, zero-gap plotting and high-value labels and test those states in both themes.
