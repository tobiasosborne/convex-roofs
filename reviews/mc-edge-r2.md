# Review of mc-edge — round 2
Reviewer: Claude Opus 5.5 (author GPT-6.2 Astra; node at 54c2067, round 1 against 824433c)
Verdict: ACCEPT WITH LISTED WORDING

**For `mc-free`:** the revision changes no statement of `mc-edge` in substance (checked block by
block, below). Statements 1, 5, 6, 9, 11 and 13 stand as reviewed in round 1.

## Blockers

None.

## Major issues

None. Round 1's one major issue (notions used without definition, and a technical opening) is
closed: every item on its list now has a definition with a smallest example in the new "Tools"
section, and the opening is in plain words.

## Round-1 findings against the response

| Round 1 | Response | Status |
|---|---|---|
| Major 1: Haar measure, nets, strong convergence, principal angles and the block law, two-projection law, free compression, stationary phase | "Tools" after H2, and the net is defined in Statement 1 | **Closed.** Each definition is correct (see "New material" below). Freeness is now defined (Tools) before its first use (matrix saddle). One example lacks its conclusion: wording W2. |
| Major 1: technical first paragraph | rewritten | **Closed**, with two strength edits and one dropped consequence restored: wording W1. |
| Minor 1: mark exact, cited and heuristic paragraphs | labels in both saddle sections | **Closed.** I checked each label against its content. The only heuristic steps are the stationary-contribution prediction of the one-copy edge and the order-`N` reduction of the matrix saddle, and both are labelled. Every (exact) paragraph is an identity or an inequality that I re-derived (for example, the stationary equation gives `∫[1+s(x−z)]⁻¹dμ = 1 − D/N` and hence `g(w) = −(1−t)s`). |
| Minor 2: size of the Statement 14 gain; threshold | gain stated; "−5.9·10⁻⁴ at `k = 182`" called an interior peak; new interval exclusion | **Closed, and the author is right against me.** See the next section. |
| Minor 3: lead C, additive against relative reading | paragraph after Statement 3 | **Closed.** Both readings are now stated, and the example refutes exactly the additive one. |
| Minor 4: degree count in Statement 7 | new step `numerator-degree`; Chen–Garza-Vargas–van Handel Lemma 7.1 named | **Closed.** I re-derived the count. Each Weingarten term `∏(N+c_i)⁻¹`, `|c_i| ≤ l ≤ p`, becomes `k^{−l}y^l/∏(1 + c_i y/k)`. Each linear factor occurs at most `p` times, so the denominator divides `g_j = ∏_{v≤p}(1 − v²y²/k²)^p`, of degree `2p²`. Normalisation gives `y^n`. Cycles (`m = 1/y`) and the binomial moments (a polynomial in `N = k/y`) only lower the top power. So the top degree is at most `2p² + l + n ≤ 2p² + p + n ≤ Q`. Negative powers cancel because a Laurent polynomial bounded on `y = 1/m → 0` has none. |
| Minor 5(a): the four intersection dimensions and the block law | added to the band lemma's proof | **Closed.** The dimensions `(D+m−N)_+, (D−m)_+, (m−D)_+, (N−D−m)_+` follow from the kernels of the two row blocks of a Gaussian basis matrix and of their adjoints. I checked each. The single-orbit argument for the conditional law is right. |
| Minor 5(b): the constant is qualitative | value 3.46·10⁻¹² bit stated, against 3.95·10⁻⁴ from Statement 8 | **Closed.** I recomputed it from the statement's own recipe (`j = 19`, `h = 2⁻¹⁹`, `s = 7.276·10⁻¹²`, `e = 2.765·10⁻¹¹`): gap 3.4560·10⁻¹² bit, equal to `checks.json` `ensemble_gap`. |
| Minor 5(c): why Statement 8's argument stops at `k = 2` | opening of the Statement 11 section | **Closed.** The cap probability `η^{k−1}` (squared overlap ~ Beta(1, k−1)) against the edge mass `h^{3/2}` is correct. |
| Minor 6: continuity of `f_1` in `t` | own step `one-copy-price-continuity` | **Closed.** The net, penalty, iteration count and polynomial degree depend only on `k`, the list size and the price bound. So `f_1` is a uniform limit of functions continuous in `t`. |
| Minor 7: factor 2 in `C_t` | sharper `C_t/2` noted, `C_t` kept | **Closed.** Also, `z ≥ a/2` is now `z ≥ 1/2`, which is what `x(1−x) ≥ a(1−a)` needs. Correct, since `δ ≤ (a − 1/2)/2`. |
| Minor 8: duplicate reference folders | one folder per arXiv id | **Closed.** All 30 distinct `../refs/` links in the node resolve to existing files. |
| Minor 9: closest prior for Statement 5 | new paragraph after Statement 5 | **Closed.** Fukuda–Nechita 2014 Proposition 4.4 (Rényi additivity bound through a tensor-power quantity) and Theorem 5.5 (strong convergence of `C_n^Γ`) exist and are described fairly. |
| Two standards: `f_n` as the dual in the limiting algebra; Statements 7 and 10 to an appendix; band estimate as a lemma | "Is this the natural form?" extended; proofs of 7 and 10 moved to the end; Lemma (Bob's reading on a top band) | **Closed.** For the cited companion, see item (4) below. |

## The disputed point: the dimension threshold of Statement 14

**The author is right, and I was imprecise in round 1.** I wrote that "the best gain at `k = 182` is
still negative (−5.9·10⁻⁴ bit)". That is the gain at the **interior peak**, maximised over the
window `0.01 ≤ t ≤ 0.6`. Over all fractions, the supremum of the gain is 0, which is not attained:
the gain tends to 0 from below as `t ↓ 0` (Bell input and trial), and also as `t ↑ 1` (there
`a = 1` and the gain is `−L_d(p) → 0`). My conclusion, that the threshold stays at 183, was right,
but in round 1 it rested on the window alone. The revision now proves it for every fraction.

**The new claim is verified independently.** The claim is: for every integer `2 ≤ k ≤ 182` and
every `t ∈ (0, 1)`, `G_k(t) = 2L_k(a) − L_{k²}(β) ≤ 0`, strictly below `1 − 1/k`.

- *Identity.* `L_j(x) = log₂ j − D(x‖1/j)/ln 2`, so `(ln 2)G_k = D(β‖1/d) − 2D(a‖1/k)`. ✓
- *Small `t ≤ 1/(16d)`, by hand.* Both diagonal entries are at most `1/d + t`: for `ℓ` this is
  `(d−4)t ≤ d − 2`. Also `√v ≤ t√(d−1)/d ≤ t/2`, since `(d−2)² ≥ 0`. So `β ≤ 1/d + 3t/2` (largest
  row sum), and with `β ≥ b ≥ 1/d` the χ² bound gives `D(β‖1/d) ≤ 9dt²/(4(1 − 1/d)) ≤ 3dt² ≤ 3t/16`.
  On `[u, a]`, `x(1−x) ≤ a(1−u)` gives `2D(a‖u) ≥ (a−u)²/[a(1−u)]`. And `a − u = t(1−2u) +
  2√(tu(1−t)(1−u)) ≥ 2√(tu(1−t)(1−u))` gives `≥ 4t(1−t)/(ka)`. This exceeds `2t` because
  `ka ≤ (1 + √(kt))² ≤ 25/16 < 2(1 − t)`. ✓
- *`t ≥ 1 − 1/k`.* `a = 1`, `G = −L_d(β) ≤ 0`. ✓
- *Leaf bound.* `a(t) = sin²(α + γ)` with `sin²α = t`, `sin²γ = 1/k`, which increases up to
  `t = 1 − 1/k`. `L_j` decreases on `[1/j, 1]`. `b` and `ℓ` increase in `t`. The top eigenvalue of
  a nonnegative symmetric 2×2 matrix increases with its entries. So `2L_k(a(l)) − L_d(β_+)` bounds
  `G` on `[l, r]`. ✓
- *Interval computation, sharing no code with the author's.*
  `scratch/review-mc-edge/r2_threshold_iv.py` runs adaptive bisection with mpmath interval
  arithmetic (outward rounding, 100 bits). My leaf bound differs in detail from the node's: it
  uses the exact maximum of `t²(1−t)` on the leaf instead of `r√(1−l)`. Over
  `[1/(16k²), 1 − 1/k]`, every `k` from 2 to 182 closes. That is 27 014 leaves in all, at most
  2049 per `k` (at `k = 182`), and depth at most 16. The largest leaf upper bound over all `k` is
  **−1.857·10⁻⁷ bit** (`k = 182`, a leaf at the small-`t` end). This margin is about 10²³ times the
  rounding error. Negative control: the same checker fails at `k = 183` (a leaf near `t = 0.126`
  with upper bound `+6.5·10⁻¹⁵`) and at `k = 184`, as it must. Output:
  `scratch/review-mc-edge/r2_threshold_iv.jsonl`.
- *Floating-point landscape* (`r2_threshold_scan.py`). A grid over all of `(0, 1)`, log-spaced
  near 0, for `k ≤ 200`. The first `k` with a positive supremum is 183 for both the Bell input and
  the trial. The interior peaks at `k = 183` are 1.7743·10⁻⁴ and 2.1791·10⁻⁴, matching
  `threshold.json`.
- The other direction (gain > 0 at `k = 183`, `t = 1/10`) is the rational-interval sign I
  verified in round 1. The new sentence "the Bell probability increases by 2.99·10⁻⁶ and the
  entropy decreases by 3.54·10⁻⁵ bit" matches my 60-digit values.

So "the smallest Alice dimension for which this trial gives a strictly positive gain remains 183"
is now proved over all fractions, and I have checked it independently.

## New material in the revision

- **Tools.** Each definition is correct, and each example is the smallest one:
  - Haar measure: left-invariance suffices for uniqueness; the example is the uniform phase in
    dimension one.
  - Nets: a grid on `[0, 1]`.
  - Strong convergence: the definition is correct, and so is the faithfulness remark. The
    single-entry diagonal example is the smallest case, but the text never says what it shows
    (W2).
  - Principal angles: `λ = ‖Qv‖²` for an eigenvector `v` of `PQP`. The line in `C²` with phases
    `(e^{iφ}cos θ, e^{iψ}sin θ)` is the smallest case of the block-rotation law.
  - Freeness and free compression: the definition is right, and `τ(pq) = ts` follows from it.
  - Two-projection law: at `s = t = 1/2` the corner law is arcsine, `1/(π√(x(1−x)))`. This agrees
    with the node's own density `√((a−x)(x−1+a))/(2πt x(1−x))` at `a = 1`, `t = 1/2`.
  - Merging saddles: `x³/3 − zx` has stationary points `±√z`, which merge at `z = 0`. Correct.
- **First paragraph.** It is plain and nearly at the proved strength. Three edits are needed
  (W1). The convergence statements need "as Bob's dimension grows". The one-copy separation is a
  statement about limits, and "already costs" can be read at finite size. And the old paragraph's
  link to entanglement cost was dropped: an order-one saving on any fixed block gives ordinary
  binding (Statement 6). That link is the node's main connection to `E_C`, so it belongs in the
  headline.
- **Exact / cited / heuristic labels.** Correct (see the table). The pair section between the two
  labelled sections is unlabelled. It is all finite Haar algebra, and its one forward-looking
  sentence is established by the labelled series route, so no change is needed.
- **Degree count of Statement 7.** Correct as a separate step (see the table).
- **Band estimate as a lemma.** It is stated at the strength proved: uniform over the band, and
  simultaneous for a finite list of directions. The proof of Statement 11 now cites it.
- **Moving the long proofs changed no statement.** I extracted every statement and hypothesis
  block from both versions and diffed them (`r2` scratch `extract_statements.py`). Only three
  changed:
  - Statement 1 spells out "δ-net";
  - H2 says "uniformly distributed unitary (Haar measure)";
  - Statement 11's last sentences replace "makes no claim to sharpness" with the two numerical
    gaps.

  A sentence-level diff that is insensitive to moves (`r2_sentence_diff.py`) shows the proofs of
  Statements 7 and 10 unchanged apart from the new degree step and the Lemma 7.1 citation. The
  anchors `#full-edge-proof`, `#complement-edge-proof` and `#threshold-check` exist. The forward
  references ("used in Statements 11 and 14") are correct. Two passages new to this check are
  also correct: the first-trace-moment formulas `(Am² + Bm)/D²` and `(Am² + Bmk)/D²`, which I
  re-derived from `E(P⊗P) = A·I + B·Swap`, and the threshold section.

## (4) The citation of `mc-free`

`mc-edge` mentions `mc-free` in exactly one place, the remark "Is this the natural form?". There
it is called "the companion draft", and the next sentence says "The companion's Statement 1 is
unreviewed". The formula quoted matches `mc-free` Statement 1 (`f_n = sup τ_n(H)` over `H ≤ C_K`
in `𝒜_n`). No statement, proof or numerical claim of `mc-edge` uses it. It is a plain link, not
in `depends:`, so the dependency graph has no cycle (`mc-free` depends on `mc-edge`, not the
reverse).

## Listed wording (old text → new text)

**W1 (first paragraph, sentences 3–4).** Old:

> For any fixed number of copies, the least average entanglement needed for preparation tends to the same value whether the subspaces are identical, complex conjugates or independently drawn. Preparing one uniform state already costs strictly more than its cheapest vector throughout the range up to the rank fraction where that vector’s limiting cost first reaches zero.

New:

> As Bob’s dimension grows, for any fixed number of copies, the least average entanglement needed for preparation tends to the same value whether the subspaces are identical, complex conjugates or independently drawn. So if preparing some fixed number of copies together saved a fixed amount per copy in this limit, the many-copy cost would stay below the one-copy cost by at least that amount. In the same limit, preparing one uniform state costs strictly more than its cheapest vector throughout the range up to the rank fraction where that vector’s cost first reaches zero.

**W2 (Tools, Strong convergence).** Old:

> A diagonal matrix with one entry one and all others zero has vanishing limiting trace but norm one.

New:

> For example, the diagonal matrix with a single entry one and all others zero has normalised trace tending to zero but norm one: it tends to zero in trace but not strongly.

**W3 (after Statement 14, "The gain is small" paragraph).** Old:

> The supremum over *all* fractions is zero as $t\downarrow0$.

New:

> The supremum over *all* fractions is zero, approached as $t\downarrow0$ and as $t\uparrow1$.

**W4 (optional, Unresolved / failed, "Review status" bullet; the advisor may prefer their own
status line).** Old:

> The revised degree count and the integer threshold check following the two edge proofs are the main items for re-review.

New:

> Round 2 checked the revised degree count and reproduced the threshold exclusion below 183 with independent interval arithmetic.

## The two standards

**Elementary.** Met after W1 and W2. Every notion that round 1 listed is now defined where it is
first needed, or in Tools before it.

**From the Book.**
- Statement 11 now reads as the natural argument: a lemma ("every ray in a narrow top band reads
  at least `r_0 + 3d_0/4`") followed by a counting proof.
- The threshold proof is clean. The identity `(ln 2)G = D(β‖1/d) − 2D(a‖1/k)` makes both
  analytic ends one-line χ²-type estimates, and monotonicity reduces the middle to a finite
  certificate.
- Placing the proofs of Statements 7 and 10 last makes the main line (Statements 5, 6, 8, 11, 14)
  readable on its own.

**Against the user's bar.** Unchanged from round 1. No statement changed. The closest to the bar
is still Statements 5–6: they reduce the binding question to a deterministic free-probability
question, and give `lim sup E_C ≤ inf f_n/n`. W1 restores that consequence to the headline.

## Checked (what I verified and how)

- **Author's tests:** `bin/light -- .venv/bin/python -B -m pytest -q test/mc-edge` gives
  **18 passed** in 7.9 s.
- **Statement blocks unchanged:** `python3 -I scratch/review-mc-edge/extract_statements.py
  node_r1.md node_r2.md` (snapshots of 824433c and 54c2067 in the scratch folder).
- **Moved and changed text:** `python3 -I scratch/review-mc-edge/r2_sentence_diff.py node_r1.md
  node_r2.md`, which lists 104 removed and 215 added sentences
  (`r2_sentence_diff.txt`). I read each addition.
- **Threshold, rigorous:**
  `bin/light -- .venv/bin/python -I scratch/review-mc-edge/r2_threshold_iv.py 2 182`, written to
  `r2_threshold_iv.jsonl`: all 181 dimensions verified, worst leaf bound −1.857·10⁻⁷ bit. The
  negative control at 183 and 184 fails, as it should.
- **Threshold, landscape:**
  `bin/light -- .venv/bin/python -I scratch/review-mc-edge/r2_threshold_scan.py`: the first
  positive `k` is 183 for both inputs; for `k ≤ 182` the supremum is approached only at the
  ends.
- **Statement 11's constant:**
  `bin/light -- .venv/bin/python -I scratch/review-mc-edge/r2_s11_constant.py` gives 3.4560·10⁻¹²
  bit (`checks.json`: 3.4560227994·10⁻¹²).
- **By hand:**
  - the threshold's analytic ends and its leaf bound;
  - the degree count;
  - the intersection dimensions and the single-orbit law;
  - the continuity step;
  - the sharper `C_t/2` and `z ≥ 1/2`;
  - every Tools definition and example, including the arcsine law at `s = t = 1/2`;
  - the first-trace-moment formulas;
  - the exact/heuristic labels against content.
- **References:** all 30 `../refs/` links resolve. Fukuda–Nechita 2014 Proposition 4.4 and
  Theorem 5.5 read in `paper.txt`. `mc-free` Statement 1 read for the quoted formula.

**Not checked:** I did not run the author's `src/mc-edge/threshold.py` generator or integer
checker (I checked the claim with my own code instead; the author's tests include their
certificate test). I did not re-read Chen–Garza-Vargas–van Handel Eq. (7.2) this round (round 1
confirmed it is quoted correctly). I did not check the proof of `mc-free` Statement 1, which is
under separate review and is not used here. Unchanged proofs were not re-reviewed beyond
confirming they are unchanged.
