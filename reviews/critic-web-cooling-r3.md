8.5/10  
CHANGES

## Cooling, final review

1. **Quartic roof — resolved.** At the former counterexample the roof agrees with the independent 36,000-angle linear programme to within 0.000000021. Both cold curves stay above it. [Numerical comparisons](../scratch/critic-web-cooling-r3/edge-cases.json)
2. **Four probabilities — resolved.** The unequal-well weights recover the chosen mean and agree with the independent four-corner calculation.
3. **Temperature controls — resolved.** Mouse, touch and keyboard reach the labelled temperatures. Both charts run hot to cold.
4. **Well width — partly resolved, blocking.** At both real means ±0.2 the entropy wells are logarithmic and the new caption correctly withholds a quadratic width. The five polynomial examples passed the grid check. Between grid points the same caption makes a false claim. At the cold stop choose unequal wells, then entropy. On the disc press Shift+Right ten times, then Shift+Up and Shift+Down once each. The new mean has imaginary part −0.00054945. Its entropy contacts satisfy sin θ = Im *m*, so both lie away from the singularities at 0 and π. Both wells are smooth, with independently evaluated gap curvature 10.387. The page labels one “well not a parabola.” Its fixed difference steps cross the nearby singularity. Reserve that sentence for real-axis entropy and omit the width whenever the numerical check is inconclusive. [Keyboard reproduction](../scratch/critic-web-cooling-r3/nearby.json) · [Node, Statement 4, Step 2](../nodes/rb-analysis.md#p4-s2)
5. **Prediction and measurement — resolved.** The chord caption and key both qualify the second price term as numerical.
6. **Following one arc — partly resolved.** A chosen atom keeps its shaded arc and matching weight through cooling. The new label interaction below can select a different atom.
7. **Phone layout — resolved.** The temperature control stays visible through the plots. Touch selection persists.
8. **Square end dots — resolved.** At the centre, each of the four dots selects its own angle across the plates. Tabbing to the four atom buttons does likewise. [Interaction checks](../scratch/critic-web-cooling-r3/coverage-run.txt)
9. **Phone endpoint weights — resolved.** Both centred unequal-well probabilities fit at 320, 360 and 390 px in both themes.
10. **Dot area — resolved.** The caption explains the minimum visible dot size.

**New, blocking.** For the square at *m* = 0.69 + 0.64i, hover “at 1.75π” under 0.05. Plate 2 lights 1.25π and reports shaded area 0.001. Round 2 lit 1.75π and reported 0.047. This regressed on desktop and at both phone widths. Give each two-line label its contact identity and use it for hovering either line. [Before and after](../scratch/critic-web-cooling-r3/label-hover.json)

**README open items.** The quartic’s overlapping legend obscures “uniform,” whose density the caption gives explicitly. The square’s shared trace represents four equal probabilities, with separate selectable dots. Neither changes the reading.

All four round-2 probes, nine Cooling tests and nine single-file checks passed. I inspected the supplied shots and the built page on desktop and phone in both themes. [Probe outputs and captures](../scratch/critic-web-cooling-r3/)
