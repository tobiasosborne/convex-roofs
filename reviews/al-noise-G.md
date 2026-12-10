# Review of al-noise — round 1

Reviewer: Claude Opus 5.5 (Reviewer G)
Node: `nodes/al-noise.md` at commit a0a96c8
Verdict: **FIX NEEDED**

No interval in my sample misses. Every sampled upper end is rebuilt from its stored preparation and matches the input. Every sampled full-space field survives my own search for a violating pure state. Two statements in the text are true but are not proved where the node states them, and one gold grade depends on one of them. Both fixes are a short paragraph each; the replacement text is given below. The session was wound up early, so the section "Not checked" is long and should be read.

## Blockers

None found.

## Majors

**M1. "Zero throughout 0 ≤ β ≤ 0.0354311657" needs a monotonicity step that the node does not state.** The separable-ball test (Statement 5, step 4) is applied at the two bracket points only (`hot.py`, `trial=[left-1e-9,right+1e-9]`, plus a few sample values of β). The word "throughout" needs one more line, and the line is true. With Gibbs weights p_i ∝ e^{−βE_i}, the purity P(β) = Σp_i² = Z(2β)/Z(β)² has

  d log P/dβ = 2(⟨H⟩_β − ⟨H⟩_{2β}) ≥ 0,

because the mean energy decreases as β grows. So the purity rises monotonically from 1/D at β = 0. If the ball test passes at β_inside, it passes on all of [0, β_inside]. Add this sentence, or Step 6, to Statement 5. Without it the text claims the whole interval but proves only sampled points.

**M2. The gold grade of the thermal ground weight .90 rests on a form of Statement 4 that the node does not state.** The winning lower end 3.511177 is `refit-thermal-0.9-coherent-k4-s2-j7-n10.json`. `tangent_refit.py` takes `base=max(base,alt)` with `alt` from `metric-thermal-0.9-…json` (`thermal_metric.py`). The two bases are:

| Base | Lower end before refit |
|---|---|
| Coherent (stated Statement 4) | 3.47602 |
| Metric | 3.49499 |

The refit adds about .01619 to either base. Without the metric base, the lower end would be about 3.4922. The width would then be .0866 against 2% of U = .0716, so the row would be **silver, not gold**.

`thermal_metric.py` bounds the factored charge differently from the node. The node's factored charge needs sup_x ‖Dw(x)‖² ≤ v. The code instead bounds ‖Dw(x)‖² ≤ λ_max(op + F(K)) − x*Kx for a fitted logical K. It then uses only the s²-weighted mean E[s²xx*] = V*ρV, which is fixed by the input. I checked the argument and it is valid. Step 2 of the proof already applies Cauchy–Schwarz to E[s·‖Dw(x)‖·‖F*h‖]. That leaves E[s²‖Dw(x)‖²] ≤ μλ_max − tr(K V*ρV), so the bound v·μ may be replaced by μ(λ_max − tr(Kρ_log)) with ρ_log = V*ρV/μ. Two more changes are needed:

- The code charges the E part as 2√μ·‖ρ^{1/2}E‖_F, which is the direct charge with b₀ ≤ 1. The statement instead has 2‖E‖√(μb₀(1−μ)).
- The code uses a decomposition QT = C′x + R′w₀ with a blended C′ ≠ ML and the full feature w₀ (so b₀ = 1). This is already covered by the general wording "QT(x) = Cx + Rw(x), ‖w‖² ≤ b₀", but the feature paragraph presents only C = ML.

State all three in Statement 4 (one extra sentence each) and link `thermal_metric.py` from the thermal paragraph. As written, the .90 row is gold by a proof that is not in the node.

## Minors

1. **Gurvits–Barnum is not cited.** Statement 5 step 4 says purity ≤ 1/(D−1) implies separable. This is Gurvits and Barnum, PRA 66, 062311 (2002), Corollary 3 with its Remark: the Frobenius ball ‖ρ − I/D‖₂ ≤ 1/√(D(D−1)), here D = 400. The node's own proof (block-positive Z, the Haar second moment) is correct and self-contained, but the result should be credited. I fetched the paper into `refs/gurvits-2002-separable-balls-quant-ph-0204159/`.
2. **"proves" in the hot paragraph.** The bracket uses mpmath interval arithmetic on the stored binary energies, so it is stronger than the plain binary64 label. Still, under rule 6 it is neither "certified" (no separate checker) nor a pen-and-paper proof. Suggest: "the separable ball, checked in interval arithmetic, gives zero throughout …". Line 11 also says "the new certificate" for a field; "the new field" avoids the word.
3. **The fields behind several lower ends are not stored, so they cannot be replayed without rerunning the search.**
   - The refit records keep the endpoints but not the refitted logical field `win`.
   - The atlas records keep h₀, scale and shift but not the field (it is rebuilt from seed 51).
   - `thermal-truncation.json` has `field: null`.

   Store the matrices, or at least the logical k×k ones. Then a separate checker can replay each lower end in seconds, as the upper ends already can.
4. **Slack visible in the fields** (this comes from my search, so each figure is only an upper limit on the gain):
   - The trained local field (rank 1, local 20%): no state found below +0.00484 bit.
   - Archive field 8 (Wishart 5%): +0.00971. This is the same ceiling slack I reported in al-copies.
   - The rank-2 atlas fields at 1%: +0.01869.

   If the true minima are near these values, adding them to the scalar shift raises those lower ends by the same amount. For rank 2 local 1% that is enough for absolute gold (width .0684 → about .0497).
5. **Opening section.** Each claim matches a table, but the supporting nodes are drafts, and it should say so. Details:
   - "Several random low-rank supports through rank eight" is al-copies line 16: absolute gold through rank 6 and relative gold through rank 8, on seven matched draws, one per rank. al-copies is in its round-2 review, and the sentence should say "one draw per rank".
   - "Ranks twelve to sixteen have reached silver" matches al-copies ("relative silver through rank 16").
   - "Rotated symmetric states" is al-fast §2, whose last review round is ACCEPT.
   - I did not find the source of "the small presolve blocks in the tested bound-entangled family". It is not in this node and has no link (al-race? al-fast line 531?). Add a link or drop it.
   - The rest of the paragraph agrees with this node's tables: one pure signal up to 20% on both channels; rank 2 gold at 1% on both channels; thermal .99 and .90 gold. The .90 gold depends on M2.
   - "These are performance claims for specified fixtures" is the right caveat. Keep it next to the claims, since this paragraph will be quoted.
6. Statement 7, step 2, can be shortened. Any preparation of a phase-invariant input already satisfies the diagonal-block and budget constraints directly, so the twirl is needed only for sufficiency.

## The two standards

- **Plain, self-contained language:** good, with one exception. The hot paragraph and the thermal .90 row lean on arguments that are not in the text (M1, M2).
- **Measured, proved and cited kept apart:** mostly. The "validated in binary64" label is used for the tables. Exceptions are the hot "proves" (minor 2), the missing citation (minor 1) and the opening sentence that borrows from draft nodes without saying so (minor 5).

## Checked

All scripts are in `scratch/review-al-noise-G/`, with logs.

**Upper ends: 11 preparations rebuilt (`uppers.py`, `uppers.log`).**
- I rebuilt each input from its definition: the fixture generator, the white and local channel formulas, Gibbs weights in mpmath compared against `expm(−βH)`, and the Wishart input from `fixture(400)`.
- I decoded each stored frame and made it exact with my own SVD polar. I then compared the mean with the input in trace norm and recomputed the mean entropy.
- Every case has trace distance ≤ 1e-14 and nonnegative leftover dust, and my cost is at or just below the stored U:

| Input | Trace distance | My cost | Stored U |
|---|---|---|---|
| rank 1, local 20% | 8.1e-15 | 2.1342150 | 2.1342150 |
| rank 1, white 20% | 9.9e-15 | 2.7799806 | 2.7799806 |
| rank 2, white 1% | 9.0e-15 | 3.5560697 | 3.5560697 |
| rank 2, local 1% | 8.9e-15 | 3.5157815 | 3.5157815 |
| rank 8, white 1% | 5.7e-15 | 3.3962490 | 3.3962490 |
| rank 8, local 1% | 5.7e-15 | 3.3574611 | 3.3574612 |
| rank 3, local 5% | 6.2e-15 | 3.1873722 | 3.1873722 |
| thermal .99 (5 modes) | 3.2e-15 | 3.5838473 | 3.5838473 |
| thermal .90 (16 modes) | 4.8e-15 | 3.5788306 | 3.5788306 |
| thermal .90 (8 modes) | 3.8e-15 | 3.5789715 | 3.5789715 |

**Generic full-rank draw (item c).**
- The sha256 of `generic-packed.json` matches. All 9,600 atoms are nonzero.
- The binary16 frame has Gram defect 1.4e-4 and is made exact by polar. The rebuilt mean against `fixture(400)` has trace distance 3.1e-15, and λ_min(ρ) = 3.8e-8, so the input is full rank.
- My cost is 0.5516066, at or below the stored 0.5516091, so the upper end 0.55161 is rounded upward correctly.
- The improvement over al-fast's 0.5566509 (10,457 atoms) is 0.00504 bit and is real.
- The lower end 0.03890 is inherited from al-fast and was not re-checked here.

**Lower ends: full-space fields (`lowers_full.py`, `lowers_full.json`).**
- Each field was rebuilt from its stored parameters with the node's builders (`physical`, `atlas.setup`).
- I computed tr(Wρ) with my own channel and input code.
- I minimized Φ(X)/‖X‖² − x*Wx/‖X‖² over complex 20×20 X with L-BFGS and an analytic gradient (checked by finite differences). Starts: the signal atoms, sparse Schmidt-basis states, signal-span mixtures, random states and random products, 33–36 per field.

| Field | My tr(Wρ) | Stored L | Smallest value found |
|---|---|---|---|
| Rank 1, trained local, local 20% | 2.0868083 | 2.0868083 | +0.00484 |
| Rank 1, archive field 8, Wishart 5% | 3.3258920 | 3.3258920 | +0.00971 |
| Rank 2 atlas, white 1% | 3.51060 | 3.50663 | +0.01869 |
| Rank 2 atlas, local 1% | 3.45132 | 3.44735 | +0.01869 |

No violation was found in any field. For the rank-2 fields the stored L sits .00397 below my expectation; that is the rounding pad, so the stored value is on the safe side.

**Hot ball (item 2).**
- Statement 5 step 4 checked by hand: block positivity gives ‖Z‖_F ≤ tr Z through the Haar second moment.
- It is the same as Gurvits–Barnum Corollary 3: the Frobenius norm on the 400-dimensional space, radius 1/√(400·399).
- The test is applied to the right matrix. The Gibbs input is defined as the polar of the archived eigenframe, so ‖ρ − I/D‖_F = ‖p − 1/D‖₂ exactly. Its comparison `high(rad) ≤ low(rs)` rounds outward.
- The displayed β values are rounded inward on the inside (.0354311657) and outward on the outside (.0354311678).
- The interpolation formula was checked: τ − I/D = (ρ − I/D)/a. The values .00733 and .05860 match the record.
- Whole interval: true by the monotonicity in M1, which the node must add.

**Proofs, by hand.**
- Statement 1: the cap enclosure F(z)/(1−δ²), the box radius, and the second-derivative threshold for g at q = 2^c/e².
- Statement 2: completing the square, and the cap floor.
- Statement 4: steps 1–3, including s = 0 and phase covariance. The feature algebra L*w₀ = ax, L*L = aI and ‖w‖² = 1 − a was checked on paper only.
- Statement 5: the truncation (C_d, arcsin bound, Jensen) and the ball.
- Statement 7.
- The thermal truncation numbers reproduce from C₂₀ ≈ 8.901.

**Labels, grades and rounding for every sampled row.** Lower ends are rounded down and upper ends up. All grades match their definitions:

| Row | Width | Grade |
|---|---|---|
| Rank 1, local 20% | .0474 | gold (≤ .05) |
| Rank 2, local 1% | .0684 | gold (≤ 2% of U, which is .0703) |
| Rank 8, white 1% | .2421 | silver |
| Wishart 5% | .0546 | gold (≤ 2% of U, which is .0676) |
| Thermal .99 | .0487 | gold |
| Thermal .90 | .0677 | gold (≤ 2% of U, which is .0716) |

The 8/11/11 grade counts match `portfolio.json`. `pytest test/al-noise`: 11 passed.

## Not checked (session wound up)

- **The scalar inequality of Statement 4** (b(x) ≥ x*Wx + e) for the rank-8 refit (shift 5) and the thermal .90 refit (shift 4). I wrote no search over logical x. I did not numerically check the feature identities M·w₀(x) = Q·vec(J(XX*)X) and L*w₀ = ax, nor recompute the transverse charges with my own ρ. So the lower ends of rank 8 at 1% (3.1541 and 3.0529) and of thermal .90 (3.5111) are checked only for consistency of their records, not attacked.
- **The thermal .99 lower end** (truncation at rank 6, N = 7). The field is not stored. Only the C_d arithmetic was reproduced.
- **Ground truth.** I did not run the isotropic inputs at d = 3, 5, 10, 20 (white noise with ε = t, local depolarising with ε = 2t − t²) or two-qubit inputs against Wootters.
- **Two numerical tests:** the "iff" in Statement 1 at small d, and the Statement 6 extraction.
- **The upper end of the rank-2 Wishart remainder at 1%.** Only the number [3.3796, 3.5638] was matched to its record.
- **The proof of Statement 3's budgets.** The formulas were matched against the code and through the rebuilt channel inputs above, not re-derived.
- **An independent purity evaluation at β_inside** in mpmath outside the node's code.
- **The source of the "bound-entangled family presolve blocks"** claim in the opening.

## For the coder, now

1. Add the monotonicity line to Statement 5 (M1).
2. State the fixed-mean form of the factored charge, the direct charge for E and the blended C in Statement 4, and link `thermal_metric.py` (M2).
3. Cite Gurvits–Barnum; replace "proves" and "certificate" (minors 1–2).
4. Store the refit, atlas and truncation fields (minor 3).
5. In the opening, say "one draw per rank", mark the borrowed rows as coming from draft nodes, and source or drop the bound-entangled sentence (minor 5).
6. Optional: raise the scalar shifts by the measured slack after a validated minimum (minor 4).
