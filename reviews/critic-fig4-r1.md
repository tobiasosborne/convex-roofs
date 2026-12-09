# Round 1 review of the last three rebit figures

| Figure | Score | What the reader should see |
|---|---|---|
| Schur discs | 5/10 | A mixed state admits successive choices in unit discs. Hitting a rim ends the list. The decisive comparison currently shows two apparent rim hits. |
| Boson matrix | 7/10 | Letting entries differ along a diagonal lowers the energy. The matrix pair shows why, and the level plot shows by how much. Keep them together. |
| Cooling | 7/10 | Cooling selects one member of a whole family of equally cheap mixtures. The four corners emerge clearly. How much mass reaches each corner is harder to see. |

## Findings, ranked

1. **Blocking · Schur discs.** The middle row’s first choice has modulus 0.9216. Its centre sits 1.49 drawing points inside the rim, but the dot has radius 2.10. It visibly hits the rim in both themes, just as the four-atom row does. Meanwhile the comb omits 158 of 180 positive arc masses and scales each row to its own maximum. The two tufts read as two atoms, so both halves of the row suggest that the list should stop. Give the interior dot visible clearance and label its modulus opposite the terminal 1. Give the two densities a continuous outline on one disclosed scale that shows their tails.

2. **Blocking · Schur wording.** “The same discs for every m” fails at a pure state, which has a single ensemble and no free choices. Say “every mixed state.” The caption’s “those true discs shrink” also fails as a strict statement. In the Poisson row the three moment discs have radius 0.8375 and different centres. Their radii can stay constant, and literal nesting fails even in this picture’s data. The seed also conjugates the centre in §4. Here its formula gives 0.0825 − 0.14i for the second disc. The corrected node and the figure data give m² = 0.0825 + 0.14i. Name the right columns “rescaled choices” and label them individually. The multiplication signs between the values invite the reader to multiply three complex numbers.

3. **Blocking · Journal legibility across all three.** The SVGs are 357.17 pt wide. At the specified 4.30-inch column the 7.5 pt labels become 6.50 pt. The Schur weights and stopping text, and the boson ticks and sign key, fall to 5.63 pt. Cooling’s corner weights fall to 5.20 pt. In the greyscale column proof I could follow the shapes, but reading those decimals and signs took enlargement. Reflow at column width with the house label and tick sizes at their final physical size. The Schur figure has spare right margin, and the boson figure repeats “roof 0” three times.

4. **Blocking · Boson matrix.** The last finite point touches the roof in light and dark. At N = 48 its level is −1/47. Its centre sits 1.66 drawing points below zero, while its radius and the roof half-stroke together span 2.25. Leave paper between them, for example with a small enlargement near the large-N end as on the interactive page. The straight connector after 12 also skips odd partners and hides the paired levels. Show discrete points there or draw the missing pairs from the exact formula.

5. **Boson matrix scale.** The page discloses compression above magnitude 1. The caption implies proportional area throughout, yet the dot for 6 has only 1.84 times the area of the dot for 1. Both positive 1/3 entries at N = 3 have no sign hand. In dark mode the hands are dark. Label the main diagonal directly with its signed values and the mixture’s matching diagonal of ones, or use proportional areas and a sign readable on every nonzero entry.

6. **Cooling.** Keep the selected mixture under the coldest disc. The empty slot is useful separation, but the bottom sentence asks the reader to imagine the interval of ties. A short segment between the two endpoint labels, with a mark 35.9% of the way from the first and a leader to the selected mixture, would show exactly what cooling chose. Label the upper-right cold quadrant’s *mass* 0.479 and repeat it at the matching atom. The logarithmic spike length cannot convey that probability. This uses the same direct correspondence that makes the atom and zero in *ensemble-dual* readable. The square and peaks retain their contrast in both themes.

I compared all six PNGs with the five named earlier figures, the bosons and cooling page captures, and greyscale proofs at journal width. Independent Python calculations reproduced the Schur moments and choices, the three checkerboards from balanced occupation states, and all 16 plotted levels (maximum error below 3.0 × 10⁻¹¹). I checked the SVG positions and signs against those results. Reintegrating the fitted Gibbs densities and solving for the tied endpoint weights confirmed the printed cooling weights. At the coldest temperature, each quadrant mass is within 0.000009 of its limiting weight.

## Three changes to make first

1. Redraw the Schur middle row at journal size so the positive tails and the gap to the rim both survive. Qualify the heading for mixed states.
2. Reflow the boson panels at journal size around one numbered diagonal and a visibly positive gap to the roof at every finite point.
3. Spend the space between the cooling examples on the marked tie interval and a readable mass repeated from quadrant to atom.
