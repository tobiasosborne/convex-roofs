# Review of al-noise — round 2 (final)
Reviewer: Claude Opus 5.6 (fresh; same family as the author of the revision)
Verdict: ACCEPT

The node and its code were read before the round-1 review and the response, and Statement 4 was derived first. No statement is
false and no endpoint I tested misses. M1 and M2 of round 1 are resolved. Five minors follow, each with its replacement text.
Minors 1 and 2 (a closer prior result; status sentences that are now out of date) should go in with the acceptance.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**1. The closest prior result for one signal ray is Example 4, not Example 3, and Statement 7 has an uncredited one.**
Eisert, Brandão and Audenaert, Example 4, Eqs. (50)–(53), treat the witness $aI-b|\phi\rangle\langle\phi|$ itself and reduce its
conjugate function to a maximum over the Schmidt coefficients. That is Statement 1 with one column. Example 3, which the node cites, is
about the partial transpose $|\phi\rangle\langle\phi|^\Gamma$. Statement 7 is an instance of Vollbrecht and Werner, Eq. (41). Both sources were read
in `refs/`. In "Prior work", replace everything from "For one signal ray" to "(their Eq. (37))." by:

> For one signal ray the field is priced in the Schmidt probabilities alone. This is known: Eisert, Brandão and Audenaert
> (quant-ph/0607167), Example 4, Eqs. (50)–(53), reduce the conjugate function of the witness $aI-b|\phi\rangle\langle\phi|$ to a maximum
> over Schmidt coefficients. Statement 1 treats a field of any rank, at the price of one more variable, the direction $u$. Statement 7 is
> an instance of Vollbrecht and Werner (quant-ph/0010095), Eq. (41): for an input and a cost with a common symmetry, only the average
> of the pure states over the symmetry has to give the input.

**2. Status sentences that are out of date.** `al-copies` was accepted on 2026-12-22 (`reviews/al-copies-r3.md`), and its table has ranks 5, 6, 8, 12, 16, 32 and 64.

- Opening, replace "Without noise, random low-rank supports … after its second review." by:
  > Without noise, random low-rank supports are gold at ranks five, six and eight and silver at ranks twelve and sixteen in [al-copies]{.node} (accepted), with **one draw per rank**.
- Opening, replace "(a draft, revised after its first review)" by "(accepted after two rounds of review)".
- Below the thermal table, delete "Form (c) and its proof were written down after the first review and are not yet reviewed."
- After the proof of Statement 4, delete the paragraph "*Status of the proof.* …".

**3. The circle paragraph of Statement 4 says "below the cost" where the statement needs "below $b$".** For a fixed polynomial $J$ the hypothesis is
$b(x)\ge x^*Wx+e$, and $b$ is at most the cost. Replace "and (4.1) says that a first harmonic … at its value at the Bloch vector." by:

> and (4.1) says that a first harmonic $w_0+w_1\cos\theta+w_2\sin\theta$ below $b$ at every $\theta$, hence below the cost, prices the state at its value at the Bloch vector.

**4. Two terms are used without a definition.**

- In "Two enclosures", after "$\lambda_{\max}((BB^*)^{\Gamma})$", insert:
  > (the partial transpose $\Gamma$ transposes the matrix of the second party only)
- In "Other remainders", replace "The product and Wishart remainders are full rank." by:
  > The Wishart remainder is $GG^*/\mathrm{tr}\,GG^*$ with independent complex Gaussian entries in the square matrix $G$. The product remainder is a product of two such states, one for each party. Both have full rank.

**5. Nit.** The author's search for violating states had not converged on the .90 thermal field: it stopped at .0449, while mine, with the off-signal
directions rescaled, reaches .0323. The node uses neither number. In "Stored fields and their replay", after "its smallest values are no bounds on the slack and are not used", add:
> (a second search with rescaled variables went lower on the .90 field, still above zero)

## The five questions of the brief

**1. Labels.** Each claim is labelled for what it is. The tables are "validated in binary64", searches are called proposals, and slack found by search is
not used. "Certified" is not claimed for any number, "proves" is used only for proofs, and "gold" is used only by its definition. The opening
says "one random draw each" and "one draw per rank". It calls `al-copies` a draft, which was right when written and is now out of date (minor 2).

**2. M2, Statement 4.** Resolved. My derivation gives the same formula.

- For $y=sVx+h$, the one-column case of Statement 1 and a completed square give $S\ge s^2b(x)-c\|h\|^2+2s\Re\langle QT,h\rangle$, with the signs of the node.
- The two cross terms cost $s^2\|Dw\|^2/\tau+\tau\|F^*h\|^2$ and $s^2b_0/\sigma+\sigma\|E^*h\|^2$. The mean of $s^2xx^*$ is $V^*\rho V$ for every preparation, so $m$ is fixed by the input and nonnegative.
- $K$ needs only to be Hermitian with $\|Dw\|^2\le\lambda-x^*Kx$. It needs no sign and need not be optimal. The blended $C'$ needs only $V^*C'=0$, because $L^*w_0=ax$ is an identity.
- Every line of `thermal_metric.py` that enters the price matches (4.1) with $b_0=1$: the split, `ds`, `fbound`, the sign of `base`, the term $-\mathrm{tr}(K\rho)$, the factor $2\sqrt\mu$, the loss $c(1-\mu)$, and the absence of a cross trace. `tangent_refit.py` changes only $W$ and $e$.
- In both winning rows the stored $K$ is exactly zero and $C'=QML$. The gain comes from pricing $E$ on the input, as the node says.
- "The gold at .90 depends on that form" is right: [3.4922, 3.5789] has width .0866, above 2% of the upper end (.0716).

**3. M1.** Resolved. The logarithm of the purity $Z(2\beta)/Z(\beta)^2$ has derivative $2(\langle H\rangle_\beta-\langle H\rangle_{2\beta})\ge0$. The hot paragraph uses it in the right direction on
both sides of the bracket. With 50 digits, purity minus $1/399$ is $-3.7\cdot10^{-13}$ at .0354311657 and $+3.7\cdot10^{-13}$ at .0354311678, and it rises
at each of 40 steps between. The interpolated ends .00733 and .05860 are reproduced.

**4. Endpoints.** See the table below. All rows fitted the limits.

**5. Circle and prior work.** The degree $2n+1$, the example $1+\cos\theta$, the Gibbs radius and the remark that the ball test never applies on the span of
$|00\rangle,|11\rangle$ are right. `rb-formation` 1 and `rb-setup` 1 say what they are cited for. Gurvits–Barnum Corollaries 2 and 3 and the remark, and Audenaert–Braunstein Eq. (3), are cited correctly. For the rest see minors 1 and 3.

## What rests on `al-copies`

`al-copies` is accepted, so nothing here waits on it. The dependence is:

- **Rows.** The three rank-one white rows take their lower ends from `runs/al-copies/fullrank.json` (its Statement 9). Rank one with 1% local noise, 1% dephasing, and all product and Wishart rows use fields archived there. The other rank-one local and dephasing rows use its ceiling routine `local_noise.py`.
- **Statements.** The second enclosure after Statement 1 and the closing of the logical inequality in Statement 4 use its copy contractions and field refit. The low-rank correction in the numerical contract uses its Statement 6.
- **Text.** The noise-free sentence of the opening and the comparison "round four" in the paragraph on cheap floors. The rank 8, 12 and 16 preparations are stored there.
- **Not dependent.** Statements 2, 3, 5, 6 and 7. The thermal and rank-four rows below were rebuilt without its code.

## The two standards
Elementary: apart from minor 4 the terms are defined where they are used. The numerical contract is dense, but it is a record for the coder.
From the Book: the node's own remark is right. The field (4.2) is the natural statement and (4.1) is its expectation. I would not hold the node for that.

## Checked
Scripts and logs are in `scratch/review-al-noise-r2/`. They import nothing from `src/` or `test/`. Stored matrices, polynomial coefficients and frames are the inputs.

**Rows rebuilt** (`tangent.py t90 | t50 | n4 | n4l`, 11 to 30 s each). I built the copy matrices by multiplying coefficient tables, with my own feature map, scalar grid,
random generator and channel formulas. My lower ends carry no rounding or grid allowance, so they should lie slightly above the stored ones, and they do.

| Row | Lower, mine | Lower, stored | Charge, mine | Smallest entropy minus field | Upper, mine | Upper, stored |
|:---|---:|---:|---:|---:|---:|---:|
| Thermal .90 | 3.518374 | 3.511177 | .017705 | .0323 | 3.5788306 | 3.5788306 |
| Thermal .50 | 3.097963 | 3.095545 | .131220 | .1571 | 3.4718702 | 3.4718703 |
| Rank 4, white 1% | 3.375522 | 3.365952 | .070196 | .0400 | 3.5047898 | 3.5047898 |
| Rank 4, local 1% | 3.286513 | 3.277891 | .104474 | .0504 | 3.4650003 | 3.4650003 |

- Each whole-space field (4.2) has the expectation (4.1) on its input. The attacks used 12 to 24 starts at the best $\sigma$ and again at $\sigma=100$, with off-signal directions rescaled. None found a violation.
- A direct search over logical rays found $b(x)-x^*Wx-e\ge.020$, .058, .021 and .021.
- The split $QT=C'x+(FD+E)w_0$, $L^*w_0=ax$ and $\|w_0\|=1$ hold to $10^{-14}$. At .90, $\|E\|=1.168$, form (a) costs .03128 and form (b) .11860, as recorded.
- The upper ends come from the stored frames. The mean projector and the noise budgets are met to $10^{-15}$.

**Nonzero $K$ at full size** (`tangent.py t90 12 K`). My own fit gives mean square .000171 and charge .00817, a little better than the node's .000210 and .00906. The field stays valid (smallest
value .0259, expectation 3.5279). So the node's remark about the unused improvement is right.

**Rank one and two** (`rank12.py`). The white fields at 1%, 5% and 20% have expectations 3.4857891, 3.3258970 and 2.7447477, equal to the stored ends. The smallest
values found are $2.0\cdot10^{-4}$, $2.4\cdot10^{-4}$ and $2.4\cdot10^{-4}$. The rank-two atlas field at 1% gives 3.51060 (white) and 3.45132 (local), .00397 above the stored ends, which is
the recorded allowance. Its smallest value is .01869.

**Statements.** 1: both sides agree to $4\cdot10^{-11}$ on three random maps with $d=2,3$ (`small.py`). 2: square, signs and cap inequality re-derived. 3: phase average re-derived, and
used in the rank-four upper ends. 5: every step re-derived, the ray inequality tested on 20,000 random rays, and the .99 upper end (3.5838473) and tail charge (.0022099) reproduced. 6 and 7: re-derived.

**Numbers against `runs/`.** Both interval tables and all grade counts; the cheap floors at ranks 8, 12 and 16 with their times; the centre counts 5,414 and 109,938; the generic draw
(.58921, .56607, .55161, .55243, .55571, .58009, .70644); `thermal-forms.json`. All agree, with outward rounding. No replay falls short by more than $3.3\cdot10^{-9}$.

**Tests.** `test_noise.py` 11 passed (3 s), `test_replay.py` 10 passed (12 s).

**Not checked.** The validated allowances themselves (I compared their size and sign only). The compressed lower price at ground weight .99 and the entropy bound at .10. The lower ends at ranks three and eight, beyond their
records and the author's replay. The inherited lower end of the generic draw. The dephasing, product and Wishart rows beyond their records. The programs that produced the searches were not rerun.
