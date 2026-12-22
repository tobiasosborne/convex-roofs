# Review of al-copies — round 3 (final)
Reviewer: Claude Opus 5.6 (fresh; same family as the author of round 3)
Verdict: ACCEPT

The node and its gate code were read before the author's responses to the earlier reviews; my own computations came after them. The bodies of the earlier reviews were not read, beyond their verdict lines and the summary in `dag.md`. No statement is false and no
endpoint is wrong. R2-M1 is resolved. Seven minors follow as exact replacement text; M1 (the missing circle
paragraph) and M2 (an uncredited known inequality) are required by `CLAUDE.md` and should go in with the acceptance.

## Blockers
None.

## Major issues
None.

## Minor issues and nits

**M1. There is no paragraph on the circle.** `CLAUDE.md` asks every node for one; the only mentions of
"circle" are a contour and a remark on another node. Insert before `## Is this the natural form?`:

> ## On the circle
>
> Let the support be a real qubit and restrict the rays to real ones, $z=(\cos\frac\theta2,\sin\frac\theta2)$. The target is
> $m=z_0+ix_0$, a field is $y_W(\theta)=a+b\cos\theta+c\sin\theta$, and $\operatorname{tr}\sigma^j$ is a trigonometric
> polynomial of degree at most $j$, because $\sigma$ is quadratic in $z$. The three losses of Statement 1 become
> $$\mathbb E(f-p)+\mathbb E[p-y_W-e_p]+(e_p-\lambda_N),\qquad e_p=\min_\theta[p(\theta)-y_W(\theta)].$$
> The first is the quadrature loss of Statement 3, unchanged, since that statement sees only the Schmidt probabilities.
> The third is not needed. By [rb-toeplitz]{.node}, Statement 1, $e_p$ is the largest $t$ for which $p-y_W-t=|q(e^{i\theta})|^2$
> with $q$ of degree at most $k$. This is one semidefinite programme of side $k+1$, with no elevation in the copy number.
> The third loss appears only if one fixes the operator $K_k$ before lifting. On real rays that operator is
> not unique: $Y\otimes Y$ has expectation zero there ([rb-bosons]{.node}, Statements 3 and 7.1). The example of Statement 2 shows
> this. For every $a$ the operator $X\otimes X+aY\otimes Y$ has the circle cost $\sin^2\theta$, with minimum zero at the two poles.
> For $0<a<1$ its lowest eigenvalue on $N$ copies is negative, by at least $2(1-a)^2/[(6+2a)N]$. For $a=1$ it
> equals $I-Z\otimes Z$ on the symmetric space, and the lowest eigenvalue is zero at every $N\ge2$.

Every sentence was checked: the harmonics of $\operatorname{tr}\sigma^j$, $j\le3$, numerically; the levels
at $a=1/2$ ($-0.5,-0.0773,-0.0151,-0.0061$ at $N=2,4,8,16$) and $a=1$ (zero) numerically
(`scratch/review-al-copies-r3/higher.py`); $X\otimes X+Y\otimes Y+Z\otimes Z=I$ on symmetric pairs by hand; the two cited nodes read.

**M2. The purity polygon is a known inequality and is not credited** (rule 7). The paragraph "Improvement
from the probability constraint (proved)" proves it correctly, but a reader will take it as new. Add at the end of
that paragraph, before `[Purity chord replay]`:

> This polygon is due to Harremoës and Topsøe (IEEE Trans. Inf. Theory 47, 2944 (2001); not read here), as reported by
> Rastegin (arXiv:2305.18005), text around Eqs. (23)–(25). Berry and Sanders (arXiv:quant-ph/0305059), Theorem 1 and
> §4, give the exact minimizers of the entropy at fixed purity. The proof above is included to keep the node self-contained.

I read the two arXiv papers at those places (copies in `scratch/review-al-copies-r3/berry/`: `p.pdf` is Berry–Sanders,
`r.pdf` is Rastegin). They should move to `refs/` with rows in `refs/README.md`. The 2001 paper I did not read.

**M3. "Certificate" for double-precision results.** "Certified" is nowhere attached to a number, but three
sentences and one heading use the word for a binary64 check:
- "in the winning certificate, before" → "in the winning calculation, before"
- "The certificate for the elevated quadratic at that last side" → "The check of the elevated quadratic at that last side"
- "Thus a real spectral certificate at these sides is affordable" → "Thus a validated spectral lower bound at these sides is affordable"
- "## Certifying large operators without storing them" → "## Checking large operators without storing them"

**M4. A unit.** Tsallis-2 is unscaled, not in bits. "This places at most about .00098 bit of the .00422 width" →
"This places at most about .00098 of the .00422 width".

**M5. The synthetic spectra are described too broadly.** The fixed set starts at largest probability .4, so it is
empty at ranks 5 to 12, where the support ceiling is .28 to .39. "a fixed set of broad and near-product ones below the
validated support ceiling, and five with one large probability up to that ceiling and equal remaining ones." →
"those of a fixed set (largest probability .4, .75, .95, .99, .9999, the rest equal) that lie below the validated
support ceiling, and five more with largest probability from .05 up to that ceiling. At ranks 5 to 12 the ceiling is
below .4 and only the five remain."

**M6. The `dag.md` row is behind the node.** It gives the width at rank 64 as 1.48 (now 1.45237) and those of the
noisy states as 0.007, 0.023, 0.049 (now .00661, .01838, .04409). For the orchestrator, with the change of status.

**M7. A crash, not a wrong number.** `select` calls `radau` outside any `try`. By reading the code, its `ArithmeticError`
("unresolved quadrature rank") would stop the default path instead of moving on to the next design. It did not occur in 300 random designs.
Optional: catch it and record a refused trial.

Nit: `screened.json` and `gate.json` carry `uncommitted_source: true`, because they were written before the source was committed.

## R2-M1 and the gate
**The gate does not enter the validity of an endpoint. True, by reading and by attack.** In `pricing.run` it hands on
two things: the nodes, and the operator built from those same nodes with its error `er`. Each call of `native_error`
overwrites the previous operator, and an acceptance returns at once, so the pair cannot be mixed. All of `er` is
subtracted in `spectral_floor`. The coefficients are lower ends of interval solutions and $\operatorname{tr}\sigma^j\ge0$, so
rounding them keeps a minorant for any distinct positive nodes. The frame allowance uses the entropy's gradient and
does not see the coefficients. The support ceiling computed for the gate only picks synthetic spectra.

Attack (`attack.py`): ten designs at $d=3$ and $4$, $r=2$, including nodes $10^{-6}$, $10^{-9}$ and one ulp apart, nodes at
$10^{-12}$ and $10^{-30}$, tail weight $10^{-6}$, nodes above one. I rebuilt the exact operator with 60 digits.
- The recorded error bound exceeded the true error in every case (smallest ratio about $10^4$).
- No floor, at orders $k$ to $k+3$, exceeded the sampled entropy price; none at order $k$ exceeded the exact eigenvalue.
- Hopeless designs give hopeless but true floors ($-10^{17}$ at tail $10^{-6}$); the designs with two nodes one ulp apart or
  at $10^{-30}$ are refused by `entropy_coeff`.
- In 300 random runs of `select`, with errors drawn from $10^{-9}$, 1, NaN and infinity, the accepted nodes were always those
  of the last operator built.
- A copy order below the degree raises an error. An order equal to it is priced correctly.

The ill-conditioned designs are still refused, by their own spectrum or by the native error (the tests check both).
The text claims no more for the default path than `screened.json` shows: ranks 5, 6 and 12 reproduced, each on the first
trial; ranks 8 and 16 weaker; ranks 32 and 64 on the fallback bound.

## The two standards
**Elementary.** Copy vocabulary, field, symbol, atom loss, Takagi basis, coisometry and order interval are defined
on the spot. No undefined notion that a proof needs was found. The node is long and dense, and M1 supplies the missing small example.

**From the Book.** Statement 1 (an exact identity for the width) and Statement 3 (the best polynomial is a quadrature
rule) are the natural forms. The node holds enough for two; a split into "polynomial and copies" (1–7, 10) and "noisy pure states"
(8, 9) would read better. That is a suggestion for later, not a condition.

**Labels.** Table endpoints are called validated in binary64 and defined as such at the start; atom losses and gate losses are
called numerical; the lack of a close interval for the generic rank-400 state is stated. Prior work is named (M2 excepted): Tóth–Moroder–Gühne, Eq. (10),
and Van Cleemput–Gühne–Rico, Eqs. (17), (22), Results 1 and 5, §V, §VIII, were looked up in the local copies and say what the node reports.

## Checked
All scripts are in `scratch/review-al-copies-r3/`. Except `attack.py`, whose purpose is to test the node's code, they import nothing from `src/`.

**Two full table rows, own code** (`row.py 5 12`, 10 s; `row.py 6 10`, 86 s). Own random draw, coefficients to 80 digits, own
operator (powers of $\sigma$ as polynomial coefficients, lift by multiplying with $\|z\|^{2(N-k)}$), and a Cholesky check $10^{-6}$ below the eigenvalue.
The stored field, frame and nodes are the inputs.

| Rank, copies | Side | Recorded lower | Own value, no allowance | Difference | Recorded allowance | Price of the preparation |
|:---|---:|---:|---:|---:|---:|---:|
| 5, 12 | 1,820 | 3.4631937 | 3.4638589 | .00066522 | .00066511 | 3.4987699 |
| 6, 10 | 3,003 | 3.4278985 | 3.4290630 | .00116452 | .00116439 | 3.4735140 |

The allowances have the right sign and account for the whole difference to about $10^{-7}$. At rank 5 the identity of Statement 1 gives
.01765, .00488 and .01305 from my numbers, as in the loss table.

**Other ranks** (`higher.py`; the lower ends themselves were not rebuilt). Upper ends at ranks 8, 12, 16, 32, 64 recomputed: they agree within $10^{-8}$ and the record is the larger. At ranks 8 to 32 a
local search (at least 40 random starts plus the atoms) found no ray that contradicts a recorded lower end; the least margin is .054 bit. At rank 64 the mean purity of the
preparation, .20263, lies below the validated cap .39179, as it must.

**Statement 1, re-derived.** Compression gives monotone floors. The difference of the two $k$-body states is traceless and
the one-body and scalar parts cancel, so the error is $\frac12\operatorname{osc}(R_k)\varepsilon$. The constants match `bo-lastparticle` (first statement),
`bo-lastparticle-sharp` (Statement 4, accepted) and `bo-twobody` (first statement). On 18 random operators, $(r,k)=(2,2),(2,3),(3,2)$, the floors rise and the gap is at
most .41 of the bound.

**Statement 3, re-derived.** The error term has the sign of an odd derivative of $-x\log x$, which is positive; the
weight at zero is the integral of a square. Against a linear programme over all polynomials of degree 2, 4, 6 on a 3,001-point
grid the loss agrees within $5\cdot10^{-7}$, on the side the grid allows.

**Statements 2 and 10, on the node's example.** Both bounds hold for six values of $a$ and 40 orders up to 400; the spin formula was
checked against direct matrices up to $N=7$. The budgets 21, 100, 991 against 19, 84, 813 are reproduced.
**Cubic and polygon paragraphs.** 200 random cubics lie below the entropy term. The polygon holds on 300,000 random lists and along its extremal curves, and gives 1.3797997 at the recorded cap.

**Statements 4 to 9** were read for truth and no error was found. They were not recomputed in this round; the earlier rounds did that. The noisy-state endpoints were compared with the records only.

**Numbers against `runs/`.** The gate table and the default-path table in full (`gate.json`, `screened.json`); the loss table
(`probes.json`); the noisy-state table (`fullrank.json`); the copy budget; atom losses at ranks 12, 32, 64 and the stress numbers (`quadrature.json`); the cubic's node, ceiling and
time; the Tsallis interval. All agree, with outward rounding.

**Tests.** `test/al-copies`: 21 passed in 33 s. The three-minute default run was not repeated. `stream.py`, `ppt.py`, `cubic.py`
and the `noise*.py` programs were not rerun.
