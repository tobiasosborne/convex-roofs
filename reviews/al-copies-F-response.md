# Response to review F

- Changed the frontier heading, numeric columns, figure legend and numerical claims to “validated” under the binary64 model. Corrected the three outward roundings in the smaller calculations and regenerated the figure and frontier from the records.
- Added a budget gate before constructing a copy operator. It checks the coefficient-weighted arithmetic forecast and separate losses at atoms, low-price trial rays and stress spectra. It tries guarded and lower-degree designs, then returns an independently evaluated largest-Schmidt-weight bound. The fixed historical experiments use an explicit replay option. The gate can over-reject and its success is never used as a certificate.
- The stress paragraph now reports all three guarded off-law losses and the coefficient sizes even with exact nodes. The two-qudit discussion identifies .99 as an observed warning at degree eight and distinguishes atom spectra from dominance in the density matrix.
- Named the Gauss–Radau rule and restricted its optimality claim to pointwise scalar minorants. Proved the stronger probability-list chord directly by classifying minimizers of entropy plus a positive multiple of purity. It raises the rank-64 lower endpoint from 1.35185 to 1.37979 bits, displayed downward; at rank 32 the cubic still wins.
- Added the copy vocabulary, linked the accepted sharp fragment, identified the trivial a priori bound at every winning frontier level, and explained how the three loss columns add. Corrected the column counts and degree-eight arithmetic allowances, and gave the inflated norm in the split Gram estimate.
- Scaled or alternative polynomial bases remain a possible way to reduce the arithmetic cost. The new gate uses the existing checked monomial backend. Its tests include a proposal rejected for coefficient growth and a guarded proposal rejected for a loss above 12 bits away from the atom.

# Round 3 (answer to R2-M1)

**R2-M1 is only half mended.** The cure named in the review is applied. It does not switch the
method back on, because the review's premise that the loss tests "work" is false on the frontier.

- **Done: the arithmetic test.** `safeguard.py` no longer forecasts anything; `forecast` is removed.
  A design that passes the loss tests has its native operator built, and the error computed there
  (`er`) is compared with a quarter of the width. It accepts all seven even-degree designs: at most
  1.2e-3 against .05.
- **Counterexample to "keep the loss tests: they work".** With the arithmetic error set to zero, the
  loss tests as they stand still refuse all seven designs. The cause is only the synthetic off-law
  spectra: the losses there are 1.12 to 2.90 bits, against .019 to .112 on atoms and low-price rays
  at ranks 5 to 16. Round 2 compared the forecast alone with the budget, so this did not show.
- **Default path, without `--archived`** (`screened.json`, `gate.json`): no row of the table is
  reproduced. Ranks 5 and 6 are routed to guarded degree eight: 3.44683 and 3.41075 instead of
  3.46319 and 3.42789. They keep relative gold and lose absolute gold. Ranks 8, 12, 16, 32 and 64
  reach the fallback bound. All endpoints use the same validated arithmetic as before.
- **The loss tests are unchanged**, as instructed. The decision needed: should the synthetic
  spectra warn instead of refuse? They charge the loss and ignore the field, although the endpoint
  depends on the polynomial minus the field. Without them the first proposal, with the table's own
  nodes, passes at ranks 5, 6, 8, 12 and 16 (`gate.json`, `without_offlaw`). `pricing.py` would then
  give the table's rows at ranks 5, 6 and 12. Ranks 8 and 16 also need the refitted field and
  `stream.py`, rank 32 `cubic.py`, rank 64 `purity.py`; none of these contains the gate.
- **The validated arithmetic is untouched.** `pricing.py` now uses `cuts.native`, which performs the
  same assembly. Ungated replays of eight archived cases (ranks 5, 6, 8, 12, 32, 64) agree with
  `levels.json` within 3e-13 (`scratch/al-copies-r3/replay.py`).
- **New refusal.** A copy order below the degree now raises an error. Before, `pricing.py` would have
  priced a truncated polynomial there. No recorded run did this.
- **Tests.** The ill-conditioned designs are still refused, one of them by the native error alone.
  The arithmetic, atom and ray tests accept the archived nodes at ranks 5 and 12, recomputed, and at
  all five ranks 5 to 16 from the record. The same test records that the synthetic spectra refuse
  them, so it will fail, on purpose, when that rule is changed.
- **Remaining clause of G.** The noisy-state table now says that its widths come from unrounded
  endpoints.
- **Not done.** The packed runs at ranks 8 and 16 were not replayed; `stream.py` is unchanged.

## Round 3, after the ruling: the synthetic spectra warn

The list above is the state before the ruling. Where the two differ, this section holds.

- **Condition of the ruling, checked first: it is true.** No passed gate enters the validity of an
  endpoint. In `pricing.run` the gate hands on only the nodes and the operator built from them.
  (a) The interpolant lies below the entropy for any distinct positive nodes (al-lower, Statement
  16); `entropy_coeff` refuses others. (b) The native error `er` is subtracted in full in
  `spectral_floor`, whatever its size. (c) The support-frame allowance uses the gradient of the
  entropy, so it does not depend on the coefficients. (d) The support ceiling computed for the gate
  is used only to choose synthetic spectra. The fallback bound is separate. New test: the same nodes
  with and without the gate give identical floors, and a design refused for its native error still
  gives a floor below the price of 400 sampled rays.
- **Rule changed.** Atoms, low-price rays and the computed arithmetic error can refuse. The
  synthetic spectra give a one-sentence warning, and the loss is recorded in `screened.json`.
- **Ill-conditioned designs are still refused**, by the test's own spectrum and by the native error.
  One change of outcome: the *guarded* degree-eight design of that test (native error 6e-7, 13 bits
  lost on the synthetic spectrum) is now accepted with a warning. Its endpoint would be valid and
  might be weak.
- **Default path, width .2, all seven inputs.** Reproduced: ranks 5 and 6 to 13 decimals, rank 12 to
  14. Not reproduced: rank 8 gives 3.35010 (table 3.36864), rank 16 gives 2.92565 (3.06692), rank 32
  gives .95967 (2.37502), rank 64 gives .48143 (1.37979).
- **Programs behind the other rows:** ranks 8 and 16 `stream.py` with a refitted field, rank 32
  `cubic.py`, rank 64 `ppt.py` then `purity.py`. None contains the gate; the node says so.
- **Rank 16 was asked for four copies, not five.** `pricing.py` stores the matrix densely; at five
  copies one copy of it takes 3.8 GB.
- `screened.json` was written in one run of about three minutes on a loaded machine. Its rows carry
  different commit marks because others committed meanwhile; the source did not change during it.
- **Not done.** The four other programs were not rerun.
