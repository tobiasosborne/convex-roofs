8/10  
CHANGES

## Cooling, round 2

The quartic roof and the four unequal-well weights now survive the original counterexamples. Three reader-facing problems remain blocking. One concerns the width of an entropy peak. The other two appear when a reader follows a corner to the end of its weight curve.

### Round 1 findings

1. **Quartic roof — resolved.** At *m* = 0.600 − 0.100i the page gives −1.046186946. An independent linear programme on 36,000 angles gives a feasible cost of −1.046186925. The page finds three contacts, and both cooling curves stay above the roof at the cold stop. [Independent comparison](../scratch/critic-web-cooling-r2/edge-cases.json)

2. **Four probabilities — resolved.** At *m* = −0.350 + 0.600i the weights sum to one and recover both coordinates of the mean. The upper corner carries 0.61746. All four weights agree with an independent calculation on the feasible interval to within 1.4 × 10⁻⁹. [Weight comparison](../scratch/critic-web-cooling-r2/edge-cases.json)

3. **Temperature controls — resolved.** The slider and both charts put hot on the left. Presses at the ends and the interior tick work with a mouse and by touch. “Cool slowly” moves the thumb right. Keyboard End reaches the cold stop. [Browser probe](../scratch/critic-web-cooling-r2/inspection.json)

4. **Well width — partly resolved, BLOCKING.** The unequal-wells comparison opens at the centre, gives the narrow pair one third, and restores the previous mean at the same temperature. That round trip makes a separate overlay unnecessary. The entropy annotation still fails on the negative real axis. Choose unequal wells, then entropy, press Shift+Left twice on the disc and End on the slider. At *m* = −0.200 the peak at π is labelled “√(τ/g″) = 0.001 wide”. At +0.200 the very same peak, rotated by π, correctly says “narrower than √τ”. Both entropy wells have divergent curvature. The calculation reads a floating-point tangent at π/2 as finite. Use the same endpoint test for both wells and check the two reflected states. [Rendered contradiction](../scratch/critic-web-cooling-r2/entropy-negative.png)

5. **Prediction and measurement — partly resolved.** The triangle interior now has the scope of Statement 4, and the measured average-cost gap has its own label. On the opening cos² chord, the key correctly calls the second price term numerical. The caption still attributes that term to the node. Have the caption use the key’s qualification. [Node, Statements 3–4](../nodes/rb-analysis.md)

6. **Following one arc — partly resolved.** Tapping or tabbing to an atom button shades its rim arc and unrolled area. The area and current weight agree as the slider moves from 9.8 to 0.0001. The square has a grouped label, separate range bars and a shared trace. Findings 8–9 affect that trace’s endpoints. [Interaction results](../scratch/critic-web-cooling-r2/links.json)

7. **Phone layout — resolved.** At 360 × 800 the drawing starts at 773 px and the temperature control stays on screen through plates 2–4 in the tested layout. The selected arc persists as the reader scrolls. A second sticky readout would use drawing space without improving this interaction.

### New findings, in priority order

8. **BLOCKING — Hovering three of the four square endpoints lights the wrong arc.** At the centre of cos 4θ, point at the four red endpoints of plate 4 from left to right. Every one selects 0.25π, including the last, which represents 1.75π. The hit test uses height alone where all four heights coincide. Use the endpoint’s column or identity, and test the highlighted angle as well as the weight. [Four mouse positions](../scratch/critic-web-cooling-r2/links.json)

9. **BLOCKING — The phone cuts off the endpoint weights.** At 360 px the centred unequal-well labels end at screen coordinates 391 and 393 px. The last digits of both probabilities are outside the viewport. Put the numbers first or split the labels across two lines, and check their bounds after choosing the cost. [Phone capture](../scratch/critic-web-cooling-r2/phone-endpoints.png)

10. **Minor — Qualify “dot area: weight”.** In the quartic counterexample the smallest weight is 0.00017. Its marker has about 14% of the largest marker’s area, though its weight is only 0.03% of the largest. Mention the minimum visible dot size in the caption. [Drawn radii and weights](../scratch/critic-web-cooling-r2/links.json)

**Checks.** Inspected desktop and 360 px Chromium in both themes and the author’s new shots. All eight Cooling tests and nine single-file checks passed. Direct comparisons of the built page against the reference files found maximum differences below 9 × 10⁻¹² for ten prices and 2 × 10⁻¹⁵ for ten roofs. [Reproducers and captures](../scratch/critic-web-cooling-r2/)
