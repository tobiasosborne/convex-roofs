# Review of mc-largen — round 2
Reviewer: Claude Opus 5.5 (`claude-opus-5-5`), other provider than the author (GPT-6.2 Astra)
Verdict: ACCEPT WITH LISTED WORDING (replacements W1–W6 below)

Node read at HEAD 47440fb (469 lines), with the author's answer `reviews/mc-largen-response.md`.
No statement of the node is false, and every proof I checked closes. The author was right on both
points where it corrected my round-1 review. What remains is about **what the new statements are
worth and how they are described**:

- the novelty sentence of the headline is still one notch too strong (W1);
- Statement 10 is mainly a short corollary of Youn's theorem, and the node does not say so (W2, W3);
- the proposed next route at 32 Weyl labels is blocked for every label set. Two nearly commuting
  secant differences beat the Bell threshold, so the paragraph has to go (W4, W5);
- Statement 11's endpoints are continuity and a Fukuda–Nechita corollary (W6).

None of these needs new mathematics from the author. The replacement texts are below.

## Part 1. My round-1 findings against the revision

**(a) Wang–Jing–Zhu uniform in `m`: the author is right, and I was wrong.** In round 1 I wrote
"Nobody, including this node, has a bound on it uniform in `m`." Statement 2a now gives one in four
lines:

- `PPT₂ ⊂ {σ ≥ 0 : ‖σ^Γ‖₁ ≤ 1}`. This is WJZ Proposition S4, local copy, `paper.txt` lines 657–683;
  by Lemma S5, `‖σ^Γ‖₁ ≤ Tr ω₂ ≤ ‖ω₂^Γ‖₁ ≤ 1`.
- `2ν ≤ ‖ρ^Γ‖₁ − ‖σ^Γ‖₁ ≤ ‖(ρ−σ)^Γ‖₁`, since `‖ρ^Γ‖₁ = 1+2ν`.
- `‖X^Γ‖₁ ≤ min(d_A,d_B)‖X‖₁`, from `(Σ√p_i)² ≤ k` on pure projectors.
- `‖ρ−σ‖₁ ≤ 2√(1−F)` for `Tr σ ≤ 1`. For purifications with `‖φ‖² = s`, the trace distance is
  `√((1+s)² − 4F) ≤ 2√(1−F)`.
- Together these give `F ≤ 1 − ν²/k²`.

I re-derived each step and tested the two inequalities on 2000 random instances: worst ratio 0.585
of the bound, worst excess −0.062. All 15 WJZ SDP values of my round-1 runs (m = 2…6) lie above
`−log₂(1−ν_m²/4)`, by a factor of at least 5.26.

In the limit, `ν → 2E X_- = 0.0757960` (my own law, `limits.json`), which gives **0.0020736 ebit**.
This is the author's 0.00207357, and 9.6 times smaller than the node's 0.019953. So the novelty is
narrower than I said in round 1:

- positivity at each `m` was known (Yang et al.; WJZ);
- a uniform positive bound follows in a few lines from WJZ once the limiting law of `P^Γ` is known;
- the node's own contribution to the headline is the law, made elementary (Pauli decomposition plus
  freeness), and a constant ten times larger.

**(b) Wang–Duan's raw `E_η` strictly negative: the author is right, and I was wrong.** In round 1 I
called the m = 5 reading (−0.00044) "solver noise". I checked the author's rational certificate
independently of their sympy code (`r2_corrections.py`):

- exact `Fraction` arithmetic, a real 20×20 embedding, and LDL pivots;
- the partial transpose taken on **Bob**. The author's file transposes Alice; I mapped it by
  `V ↦ Vᵀ, F ↦ Fᵀ`, which carries the Alice-transpose dual onto WD's Eq. (13) with the same value.

The results:

- `V, F, W, X` and the slack `(W−X)^{T_B} − V − F` are all positive definite (smallest pivot
  9.8e−7);
- `Tr(W+X) = 1.00006004`;
- the scaled dual value is exactly greater than 1 (`1.000247`).

By weak duality for WD (12)–(13) (I re-derived the Lagrangian; `t ≥ 0` and `Y ≥ 0` hold on the
primal), `η ≥ 1.000247`, so the raw `E_η ≤ −0.000356`. The certified bound `max(0, E_η)` is zero, as
I said; only the attribution to noise was wrong. The draw is my own (seed 511 = 100·5 + 11, rounded
to 1e−8). The positive-measure remark follows from strict feasibility and continuity in `P`. The
side point that WJZ's remark after (S9) does not equal the raw Eq. (4) is also correct.

**Does the opening state the novelty at its true strength?** Nearly. Two things are right:

- the opening no longer claims anything about binding ("It says nothing about binding");
- it calls the lower number "a small bound from two spectral moments".

Two things are not:

- the "Closest results" paragraph (line 117) still opens with "the first proof of a positive lower
  bound uniform in growing `m`". That is literally true only because the node itself also supplies
  the WJZ route. The sentence should say what (a) shows. Exact text in W1.
- the opening's Statement-10 sentence presents a corollary as a second result. See W3.

**M2: resolved.** The law step now defines a faithful limiting trace and freeness on the spot. It
derives `P^Γ = (P + u₁Pu₁ − u₂Pu₂ + u₃Pu₃)/2` and proves freeness of the four rotated copies by a
centred-word argument. I checked that argument line by line, including the case where the cyclically
joined end factor `u_{i_k}u_{i_1}` is the identity: then `(p−½)² = ¼` and a shorter alternating word
remains. It cites FN Prop. 2.9, Eq. (2.29) for the free sum and separates almost-sure from expected
convergence (my m3). "Free" is now defined, and the spectrum figure is a good addition.

**Minors m1–m8:** all done as the response says, which I checked in the node. One item belongs to the
advisor: the suggested DAG wording for m6 should now say "0.01995 (two-moment witness; 0.0021 from WJZ
with the same law)".

## Part 2. The new section, Statements 7–11

### Statement 7 (weight bound; the irreducible twirl)

**True; proved; known in substance.** I went through the twirl lemma line by line.

- **The flat state.** Take a minimiser `ψ₀ ∈ V` and a compact group acting on `V` by local unitaries
  `U_A ⊗ U_B` that preserve `V`. The orbit consists of minimisers, because local unitaries preserve
  the entanglement entropy. The Haar average of `g|ψ₀⟩⟨ψ₀|g†` lies in the commutant on `V`, so by
  Schur it is `P_V/D`. Hence `E_F(α_V) ≤ m(V)`, and `≥` holds term by term.
- **Many copies.** On `V^{⊗h}` the product group `G^h` acts irreducibly; tensor products of irreps of
  a product group are irreducible, and the twirl of factor 1 sends `X` to `I/D ⊗ Tr₁X`. So the same
  argument applies to a correlated minimiser: `E_F(α_V^{⊗h}) = m(V^{⊗h})`. `E_C = inf_h m(V^{⊗h})/h`
  follows by Fekete, since `m` is subadditive under tensoring.
- **The formation deficit.** The deficit identity and `b ≥ δ/2` follow from the same argument on
  `V ⊗ V′` and from BHPV Eq. (13) for the flag.

This is Matsumoto–Shimono–Winter §7, Eqs. (15)–(18), local copy `paper.txt` lines 525–600. Their
hypothesis is only covariance (15), so local unitaries are a special case. Their cost chain covers
the iterate. The node credits them. Numerically, at q = 5 with three labels, I built the Weyl support
explicitly and checked:

- the covariance `(W_g ⊗ D_g)J = JW_g` (error 2e−16);
- a commutant of dimension 1;
- that averaging the 625 local unitaries on a random **correlated** two-copy input in `V ⊗ V̄` gives
  `α_V ⊗ α_V̄` to 2e−17, with orbit entropies constant to 2e−15.

The weight bound and the multiplicity bound are one-line traces.

*Worth:* a correct and clean reduction of the product-mean problem to a one-use and two-use
minimum-entropy problem. It is known.

### Statement 8 (stabiliser test for random Weyl channels)

**True; proved here; elementary counting on standard Weyl/stabiliser facts.** I checked it with my
own code, independently of `round2.py`:

- **Stabiliser formula.** It agrees with brute force over all `q(q+1)` stabiliser states at
  (q, n) = (7, 3), (11, 4), (13, 5), (13, 3), to 1e−15. The conjugate Bell output spectrum equals the
  difference histogram in all four cases.
- **The author's seeded sets at q = 1000003.** All three have distinct secant directions, with:
  - n = 16: surplus 0;
  - n = 17: surplus 0.0051449 = `(log₂17 − 4)/17`;
  - n = 32: surplus exactly 1/32, with stabiliser minimum 4.9375 = `5 − 2/32` and Bell entropy
    9.84375 = `(2 − 1/32)·5`.
- **Fresh draws.** 266 of 300 fresh 32-label sets are generic. Every generic one has surplus exactly
  1/32. The others range down to −0.141.

The proof is correct:

- outputs from the same coset of a line agree up to phase, and distinct cosets carry distinct
  characters;
- the union bound `q/(q²−3)` per pair of secants handles parallel secants;
- the qubit formula `(2 − 1/n)log₂n − 1 + 1/n` checks.

*Worth:* a necessary condition only. It says nothing about inputs that are not stabiliser states,
and Statement 9 and my check below show those matter.

### Statement 9 (positive-probability obstruction)

**True; proved here; new to my knowledge.** I checked each step:

- equidistribution of the `C(n,2)` commutation angles: the Fourier mode averages to `q^{−rank A}`;
- distinct box labels for `q > L`;
- `‖(W_i − I)B‖₂²/‖B‖₂² ≤ 2/L + (nLε)²`, from two boundary faces plus interior phases within `nLε`;
- the column-averaging step;
- `1 − |⟨x, Wx⟩|² ≤ ‖(W−I)x‖²`;
- the rank-`n` entropy bound.

*Worth:* modest. It is an honest negative result about random sets.

**The obstruction is much stronger than stated, and this changes the assessment of the next route
(see W4, W5).** Statement 9 needs *all* `C(n,2)` angles near zero, an event of small probability.
Merging just **two** pairs of Kraus outputs needs only that **two secant differences** nearly commute.
That always happens:

- **Pigeonhole.** For any label set and any pair {i,j}, the `n − 2` angles
  `2π·symp(s_i − s_j, s_k)/q` (k ∉ {i,j}) contain two within `2π/(n−2)` of each other. So some
  disjoint difference pair `z = s_i − s_j`, `z′ = s_k − s_l` has commutation angle `|θ| ≤ 2π/(n−2)`.
  This is exact, for every set and every odd prime.
- **Reduction to Harper's operator.** A symplectic change of labels sends `(z, z′)` to
  `((1,0),(0,c))`, so the pair is Clifford-equivalent to `(X, Z^c)` with `θ = 2πc/q`. The top
  eigenvector of `X + X† + Z^c + Z^{−c}` gives a joint approximate eigenvector with
  `|⟨W_z⟩|, |⟨W_{z′}⟩| ≥ 1 − ε(θ)`.
- **Entropy bound.** Pinching the Gram matrix to the two merged 2×2 blocks raises entropy. So the
  one-use output entropy is at most `log₂n − 2R(ε)/n`, with
  `R(ε) = (2−ε)log₂(2−ε) + ε log₂ε`.
- **The Bell threshold.** The Bell saving needs the one-use minimum above
  `(1 − 1/(2n))log₂n = log₂n − (log₂n)/(2n)`, i.e. `2R(ε) < (log₂n)/2`. At n = 32 that is 2.5 bits.
  The stabiliser uses 2.

**Harper numerics** (`r2_weyl.py` part C2, `r2_harper.py`; prime 3001, `c = ⌈q/(n−2)⌉`, so
`θ ≥ 2π/(n−2)` covers the worst case):

- `ε(θ)/θ` lies between 0.2435 and 0.2499 at every angle tested, from 0.002 to 0.42;
- at n = 32: `θ = 0.2115 ≥ 2π/30`, `ε = 0.0515`, merged 3.31 bits against a budget of 2.5. The
  entropy bound 4.8966 is below the threshold 4.921875;
- the same count fails the Bell test **for every label set** at every tested n:

| n | 17 | 24 | 32 | 48 | 64 | 96 | 128 | 160 | 192 | 224 |
|---|---|---|---|---|---|---|---|---|---|---|
| merged bits `2R(ε)` | 2.86 | 3.13 | 3.31 | 3.50 | 3.61 | 3.72 | 3.78 | 3.82 | 3.84 | 3.86 |
| budget `(log₂n)/2` | 2.04 | 2.29 | 2.50 | 2.79 | 3.00 | 3.29 | 3.50 | 3.66 | 3.79 | 3.90 |

At 224 this crude count stops working, which is why I state the result only up to 192. The
pigeonhole step is exact. The Harper step is numerical, at one prime; the ratio `ε/θ ≈ 1/4` is the
harmonic-oscillator value and is stable across angles.

**On the author's own example** (`r2_weyl.py` part C1, prime 1000003, explicit vectors of dimension
10⁶). I took the closest-commuting pair of secant differences and the input
`ψ = F_{z′}F_zφ₀`, where `F_z = Σ_a e^{−a²/2L²}W_z^a` and `φ₀` is a random vector.

| set | angle of the pair | one-use entropy of ψ | stabiliser min | Bell threshold |
|---|---|---|---|---|
| n = 32, seed 932 (the node's) | −1.07e−4 (pairs share a label) | **4.85147** | 4.9375 | 4.92188 |
| n = 17, seed 917 (the node's) | −5.65e−5 | **3.85218** | 3.96982 | 3.96724 |
| n = 32, seeds 1, 2, 3 | 2.5e−5 to 3.1e−5 | 4.87501–4.87502 | 4.9375 | 4.92188 |

The values agree with the exact merges: `5 − 3log₂3/32 = 4.85141` for three merged outputs and
`5 − 4/32 = 4.875` for two disjoint pairs.

So on the node's own 32-label example twice the one-use minimum is at most 9.7029, below the Bell
entropy 9.84375. The 1/32-bit margin is a margin against stabiliser inputs only and does not
survive. Typical sets are far from the pigeonhole worst case: the closest pair of differences
commutes to about 1e−4.

### Statement 10 (fixed-label Temperley–Lieb flat states)

**True; correctly proved; most of its content is a short corollary of Youn, and its lower half
follows in one line from a published estimate.** What I checked:

- **Hypotheses of Youn's Theorem 3.1** (local copy `paper.txt` lines 175–222). It is stated for every
  admissible triple and gives `‖α − γ‖ = O(N⁻¹)`, with `γ` the node's `T` (Eq. (3.1)). Admissibility
  is exactly the node's condition on `k`. Youn's Eq. (3.3) gives the constant overlap
  `√(θ/([k+1]N^r))`, so the node's exact `δ² = 2(1 − √(θ/(d_kN^r)))` is right. The `θ`-net and the
  quantum integers agree with Youn Eq. (2.9) and BC Eq. (5) (`[j] = d_{j−1}`). BCLY Lemma 4.2 gives
  `N^r[k+1]/θ = 1 + O(N⁻²)`, so in fact `δ² = O(N⁻²)`.
- **Bell extraction.** For every unit `ξ ∈ H_k`, `Tξ` lies in the subspace where the inserted letters
  are in the rank-`N^r` maximally entangled state. Discarding the exterior letters is local, and the
  fidelity is `≥ 1 − δ²`. This holds for mixed inputs by linearity and for each rung marginal of an
  `h`-copy state.
- **From extraction to cost.** The definition is `E_D` with LOCC, ≥ one-way `D_→`. The inequalities
  used are:
  - the hashing bound `D_→ ≥ S(B) − S(AB)` (Devetak–Winter Thm 10, cited);
  - `E_D ≤ E_C`, the standard order;
  - for a pure `h`-copy ray, `E_D = S(ψ_A)`;
  - after twirling or dephasing each pair, Bob's marginal is maximally mixed, and `S(AB)` is the
    joint error-label entropy. Subadditivity and monotonicity of `h₂(e) + e log₂(D²−1)` for small
    `e` bound it per pair.

  This gives the `h`-uniform bound on every supported ray, hence on `E_C` of every supported state.
- **The upper bound.** The projected-word ensemble has mean exactly `τ`. The leakage estimate
  `e′ ≤ ‖JP_k − T‖²_HS/d_k ≤ δ² + a` and the pinching estimate are correct.

**Numerics** (`r2_tl.py`). I built `H_k` from scratch by the Jones–Wenzl recursion and `α` by Youn
Eq. (2.8), for (ℓ,m,k) = (2,1,1), (1,2,1), (2,2,2), (3,1,2), (2,2,0), (3,2,1), (3,3,2) and N from 3
to 16:

- `α` is an isometry on `H_k` (error 0);
- `‖(α−γ)ξ‖²` is the same for every `ξ` and equals the closed-form `δ²` to all printed digits;
- Alice's marginal is exactly `I/d_ℓ`;
- `a = N^k/d_k − 1`;
- the measured weighted leakage stays below `δ² + a`.

The node's two bounds bracket a numerical one-use minimum and the exact average entropy of the
ensemble. Their gap, times `N²/log₂N`, is nearly constant in N for each triple, between 4.3 and
19.5 across triples, so `O(N⁻² log N)` holds with constants of that size. A selection (bits):

| (ℓ,m,k), N | `δ²` (closed form = measured) | `a` | leakage ≤ `δ²+a` | `r log₂N` | node lower | BC one-use | ensemble entropy | node upper |
|---|---|---|---|---|---|---|---|---|
| (2,2,2), 10 | 0.020101 | 0.0101 | 0.0182 ≤ 0.0302 | 3.3219 | 3.0467 | 3.2928 | 3.3924 | 3.7180 |
| (3,1,2), 10 | 0.010127 | 0.0101 | 0.0182 ≤ 0.0202 | 3.3219 | 3.1732 | 3.3073 | 3.3212 | 3.6662 |
| (2,1,1), 16 | 0.003910 | 0 | 0.0037 ≤ 0.0039 | 4.0000 | 3.9318 | 3.9944 | 3.9998 | 4.0682 |
| (3,2,1), 8 | 0.031498 | 0 | 0.0141 ≤ 0.0315 | 6.0000 | 5.4202 | 5.9542 | 5.9759 | 6.4853 |
| (3,3,2), 5 | 0.123760 | 0.0417 | 0.0681 ≤ 0.1654 | 4.6439 | 2.9546 | 4.4595 | 4.7624 | 6.4433 |

Across all 41 rows: isometry error ≤ 2.4e−15, `|τ_A − I/d_ℓ| ≤ 1.1e−16`, and `δ²·N²` settles at 1, 2 or 3 depending on the triple,
which is consistent with BCLY Lemma 4.2. Where I ran the local search (small cases),
the numerical one-use minimum lies between BC's bound and the ensemble entropy.

At the N tested the hashing lower bound is loose (BC's one-use bound is far better there, but it is
one-use only). Asymptotically everything is as claimed.

**The judgement asked for: is this a nontrivial statement about `E_C`?** No. It is the familiar
mechanism, in a robust form. Youn's Theorem 3.1 says the state is within `O(1/N)` of
(a fixed maximally entangled pair of rank `N^r`) ⊗ (the flat state of `H_k` on the exterior letters).
That exterior state is within `a = O(N⁻²)` of maximally mixed, hence nearly free. Bell pairs can be
extracted from every copy, which gives `E_D ≥ log₂N^r − O(N⁻² log N)`. The exterior admits a
near-product ensemble, which gives `E_F ≤ log₂N^r + O(N⁻² log N)`. The squeeze `E_D ≤ E_C ≤ E_F`
does the rest. Nothing about these states could have produced binding.

**Does it follow in a line from BC/BCLY/Youn?** The lower half does, with a weaker error.

- Every ensemble of `τ^{⊗h}` pulls back to inputs averaging `(I/d_k)^{⊗h}`. Its average output
  entropy is `S(Φ(I/d_k)^{⊗h}) − χ_ens ≥ h log₂d_ℓ − χ(Φ^{⊗h}) ≥ h(log₂d_ℓ − C(Φ))`. Here
  `Φ(I/d_k) = I/d_ℓ` by covariance; I checked numerically that the marginal is exactly `I/d_ℓ`.
- Youn's Remark 3.4, Eq. (3.20), gives `C(Φ) = (ℓ−r)log₂N + O(N⁻¹ log N)`
  (`(l+k−m)/2 = ℓ − r`).
- Hence `E_C(τ) ≥ r log₂N − O(N⁻¹ log N)` in one line.

What the node adds is:

- the error `O(N⁻² log N)` instead of `O(N⁻¹ log N)`;
- validity for every supported state;
- the explicit per-copy bound on every ray of `h` copies;
- the explicit ensemble for the upper bound, which I did not find in BC, BCLY or Youn.

Their one-use statements are as the node says:

- BC Prop. 4.1 and Cor. 4.2: largest Schmidt probability `≤ [k+1]/θ`, `H_min ≥ log(θ/[k+1])`. These
  are one-use and do not tensorise by themselves.
- BCLY Thm 4.3: the sharp one-use value.
- BCLY §6.3: numerics only; they found the two-channel entropy always above the sum, with the
  difference tending to zero.
- Youn Prop. 3.5: asymptotic strong additivity of `C`, `P`, `Q`, not of output entropy over `h`
  copies.

*Worth:* it settles that fixed labels cannot give an order-one gap. That is useful delimitation, the
author's own reading.

### Statement 11 (Haar supports: upper bounds; endpoints)

**True; proved; not more than bookkeeping, continuity and a corollary.**

- 0.5373521 is the upper bound of Statement 1 (`2 − 1/ln 2 = 0.5573050`) minus `c = 0.0199529`. I
  reproduce 0.5373520921 from my own `limits.json`.
- The flagged state uses the same `c` with `Z` or `Z̄` per flag letter, which is feasible since
  `‖(Z̄)^Γ‖ = ‖Z^Γ‖`.
- `U(k,t)` normalises correctly: `k` blocks of `km` eigenvalues, divided by `D = tkm`. At k = 2,
  t = ½ the arcsine average of `h₂` returns `2 − 1/ln 2`.
- `t_m → 1` is continuity of formation at fixed Alice dimension `k`. The node's explicit version is
  the Cauchy–Schwarz estimate `Σx(1−x)/D ≤ 1 − t` plus concavity, which is correct.
- `t_m → 0` is FN Thm 5.5 applied through nested Haar supports, with `v_{k,t} → 1/k`. That is the
  corollary of Statement 4's last step.

*Worth:* small. The node should say so (W6).

### The assessment paragraphs

Mostly fair:

- "Assessment of the conversions" and "design on the input": correct and fair.
- "Assessment of classical and free quantum groups" is correct: `O(N)` is reducible on `H₂`
  (antisymmetric versus symmetric traceless), so MSW does not apply to the Temperley–Lieb flat
  states, and the node rightly avoids it. The highest-weight remark is correct.
- "Invariant random supports": Schur bookkeeping, correct.

Corrections:

- **Marked open but in fact answerable.** Statement 9's closing sentence "Existence of exceptional
  good sets … remains open" is answered negatively at n = 17 and n = 32: every set fails (Part 2,
  Statement 9 above).
- **Marked open in a way that hides the answer.** The Statement-10 discussion ("Growing labels
  require control of both approximation errors") is fair, but it should note that the
  lower-bound side is already in Youn's capacity estimate.
- **Marked hopeless but open.** Nothing.
- "At the qubit half fraction an unevaluated improvement is available" is fair. My round-1 finite
  data put the direct value near 0.028–0.048 at m = 256, 512, which is not a limit.

## The bar

*"An application of rigorous large-N theory that delivers a nontrivial statement about E_C."*

- **Headline (Statements 1–2): meets it, narrowly.** The large-N input is rigorous (strong asymptotic
  freeness, FN Prop. 2.6). The conclusion is about `E_C` itself, on a family where every
  support-only bound is zero and the support has a product basis. That is not a property of
  formation in disguise. But it is a lower bound of 0.02 ebit with nothing about binding. Its
  uniformity is also obtainable from WJZ in a few lines once the same law is known.
- **Statement 10: does not meet it.** The large-N input is Youn's theorem used as a black box. The
  conclusion is that cost equals formation equals `r log₂N` to `O(N⁻² log N)`. That is the familiar
  "near-Bell-pair ⊗ nearly free remainder" squeeze, and its lower half is one line from Youn's
  Eq. (3.20). It is correct and useful delimitation, but it is not the nontrivial statement about
  `E_C` the bar asks for. It is not the node's strongest result; the headline is.

## The author's proposed next route

The proposed route is: conditioned 32-label Weyl sets, a 1/32-bit margin, and a missing
dimension-uniform entropy bound over all input rays.

**The missing bound is false, not merely missing.** For every 32-label set an input exists whose
one-use entropy is below the Bell threshold `(1 − 1/64)·5 = 4.921875`. The pigeonhole step is exact
for every odd prime; the Harper quality is computed at prime 3001 and depends only on the angle there. The input
is a joint approximate eigenvector of two nearly commuting secant differences. Pigeonhole guarantees
such a pair, and Harper's operator gives the quality. On the node's own seeded example the
explicit input reaches 4.8515. The same holds at every tested count up to 192 (Part 2,
Statement 9). Statement 9 already pointed at the right enemy, but its event (all labels nearly
commuting) is rare. The real obstruction is **pairwise near-commutation of label differences**, which
is forced. Conditioning on secant directions, or on any finite set of angle conditions compatible with
pigeonhole, cannot remove it at these counts. For larger n, families of three or more nearly commuting
differences plausibly continue the obstruction, by pigeonhole in more dimensions, but I have not
proved that.

**A better route.** The Weyl family is attractive only because it has the irreducible physical twirl
of Statement 7. Its weakness is structural: all products `W_i†W_j` commute up to scalars, so some
must nearly commute. A route worth trying keeps an irreducible local symmetry but makes the Kraus
products genuinely non-commuting. One option is Kraus sets that are orbits of a non-abelian group
acting irreducibly on the output; another is Haar-random intertwiners in a high-multiplicity
isotypic component (the node's "invariant random supports", with its multiplicity constraint).
Either way, test every candidate against two-difference merges and against local search before
proving anything, not only against stabiliser states. My `r2_weyl.py` does that in a few minutes at
`q ≈ 10⁶`.

## Blockers

None.

## Major issues (all wording; exact replacements)

The quoted old text is verbatim from `nodes/mc-largen.md` at 47440fb.

**W1. Novelty at its true strength** (Part 1 (a)).

- Line 117. Replace "To our knowledge this is the first proof of a positive lower bound uniform in
  growing $m$ for the cost of this particular random family." with:

  > Positivity at each $m$ was known (Yang et al.; Wang–Jing–Zhu). Once the limiting law of the
  > partially transposed projection is known, a uniform positive bound follows in a few lines from
  > Wang–Jing–Zhu's theorem (Statement 2a, about $0.0021$ ebit). The two-moment witness of
  > Statement 2 gives a constant about ten times larger. To our knowledge neither uniform bound has
  > appeared before.

- Line 10. After "The lower number is a small bound from two spectral moments." insert:

  > A ten times smaller uniform bound already follows from Wang–Jing–Zhu's theorem and the same law
  > (Statement 2a).

**W2. Make Statement 10 elementary** (the Elementary standard: `H_j` is used but never defined).
Line 387. Replace "Here each $H_j$ is a subspace of $(\mathbb C^N)^{\otimes j}$." with:

> Here $H_j\subseteq(\mathbb C^N)^{\otimes j}$ is the range of the Jones–Wenzl projection $p_j$:
> $p_0=1$, $p_1=I$ and $p_{j+1}=p_j\otimes I-([j]/[j+1])(p_j\otimes I)e_j(p_j\otimes I)$, where
> $e_j$ is $|\Omega\rangle\langle\Omega|$ on letters $j,j+1$ with the unnormalised
> $\Omega=\sum_i|ii\rangle$, and $[1]=1$, $[2]=N$, $[j+1]=N[j]-[j-1]$. Then $d_j=[j+1]$, and $J$ is
> $\sqrt{[k+1]N^r/\theta}\,(p_\ell\otimes p_m)T$ restricted to $H_k$ (Youn, Eq. (2.8)), with $T$
> and $\theta$ as below. The free orthogonal quantum group is the symmetry that makes these spaces
> irreducible; nothing below uses it.

I built exactly this and it reproduces every constant (`r2_tl.py`).

**W3. Say what Statement 10 is and where its lower half already is** (Part 2, Statement 10).

- Line 12. Replace the three sentences beginning "A second family gives a large-dimension upper bound
  on binding." and ending "by $O(N^{-2}\log N)$." with:

  > A second family shows where binding is absent. The fixed-label Temperley–Lieb supports of the
  > free orthogonal quantum group are, up to $O(1/N)$, a fixed maximally entangled pair of rank
  > $N^r$ times a nearly maximally mixed remainder. Statement 10 shows that distillable
  > entanglement, cost and formation all equal $r\log_2N$ up to $O(N^{-2}\log N)$. The cost lower
  > bound with the weaker error $O(N^{-1}\log N)$ already follows from Youn's capacity estimate.

- Line 408. After "Statement 10 instead uses his embedding theorem to settle formation versus cost
  for the specified flat states." insert:

  > Its lower half with error $O(N^{-1}\log N)$ is one line from Youn's Remark 3.4, Eq. (3.20).
  > Every ensemble of $\tau^{\otimes h}$ has mean output $(I/d_\ell)^{\otimes h}$, so its average
  > entropy is at least $h(\log_2 d_\ell-C(\Phi))$, with $C(\Phi)=(\ell-r)\log_2N+O(N^{-1}\log N)$.
  > The extraction argument improves the error and covers every supported state and every ray on
  > $h$ copies. The upper ensemble is not in these papers.

**W4. Statement 9's open question has a negative answer at these counts** (Part 2, Statement 9).
Line 359. Replace "Existence of exceptional *good* sets or a different joint limit remains open."
with:

> Good sets do not exist at small counts. For any labels and any pair $\{i,j\}$, two of the $n-2$
> angles $2\pi\,\mathrm{symp}(s_i-s_j,s_k)/q$ ($k\notin\{i,j\}$) lie within $2\pi/(n-2)$ of each
> other, so some disjoint pair of secant differences has commutation angle at most $2\pi/(n-2)$.
> A joint approximate eigenvector of these two Weyl operators (the top eigenvector of Harper's
> operator after a symplectic change of labels) merges two pairs of outputs. In the second review
> round this beat the Bell threshold for every label set at every tested count from 17 to 192. A
> different joint limit remains open.

**W5. Replace the "Next route" paragraph** (line 439, the whole paragraph) with:

> **Next route.** Fixed-count Weyl sets are not a promising route. Two nearly commuting secant
> differences merge two pairs of outputs, and pigeonhole guarantees such a pair in every set
> (Statement 9). On the seeded 32-label example at prime 1000003, an explicit input has one-use
> entropy about 4.8515 bits, below both the stabiliser minimum 4.9375 and the Bell threshold 4.9219.
> A useful covariant family must keep the irreducible physical symmetry of Statement 7 while
> keeping the products $W_i^\dagger W_j$ far from commuting. No such family is known here.

Also in "Unresolved / failed", "the fixed-count Weyl obstruction" may stay as written.

**W6. Say what Statement 11 is** (Part 2, Statement 11). Line 419. After "These endpoint
conclusions include the flagged states." insert:

> The half-fraction number is the upper bound of Statement 1 minus $c$. The limit $t_m\to1$ is
> continuity of formation at fixed Alice dimension. The limit $t_m\to0$ is the Fukuda–Nechita bound
> of Statement 4 applied through nested supports.

## Minor issues and nits

- **n1** (Statement 10, constants). The extraction lower bound is weak at small N. At
  (3,3,2), N = 3 it is negative (−0.08), and the gap constant in `O(N⁻² log N)` is about 4 to 20 for
  the triples I built. The statement's "with constants depending on the three fixed labels" covers
  this. A clause such as "the finite-N bounds are weak below N ≈ 10" would help a reader who tries
  numbers.
- **n2** (Statement 7). Matsumoto–Shimono–Winter need only covariance (15), not local unitaries.
  The cost formula `inf_h m(V^{⊗h})/h` is their orbit argument on `G^h`, which acts irreducibly on
  `V^{⊗h}`. One clause would say so.
- **n3** (Statement 8). "With probability tending to one" is right, but slow at the quoted prime: at
  q = 1000003 and n = 32, 266 of 300 sets were generic (about `C(496,2)/q ≈ 0.12` expected parallel
  pairs).
- **n4** (Statement 2a). The certificate's projection is my round-1 draw (seed 511 = 100·5 + 11)
  rounded to 1e−8. Saying so lets a reader connect the −0.00044 table entry to it.
- **n5** (advisor, DAG row for m6). Include the WJZ comparison: "0.01995 by a two-moment witness;
  0.0021 from WJZ with the same law; binding open."
- **n6** (process). REVIEWER.md asks for later rounds to be appended to the round-1 file. The advisor
  asked for this separate file, so I wrote here and left `reviews/mc-largen.md` unchanged.

## The two standards

**Elementary.** In the new section, the Weyl operators, the "design", the "free compression law" (by
its formula), the theta-net and the quantum integers are defined on the spot. Not defined:

- `H_j` and the Temperley–Lieb embedding (used in a statement; major, fixed by W2);
- "hashing" (one line would do: one-way distillation at rate `S(B) − S(AB)`);
- "stabiliser ray" (defined only inside a proof);
- "maximal commuting subspace" and "symplectic pairing" (Statement 8, qubit remark);
- "highest-weight summand" and "coherent-spin channels" (assessment paragraphs only).

**From the Book.** Statement 10 would be cleaner as a general lemma with a one-line instance:

> If an isometry `J` is within `δ` in operator norm of `T` = (identity on exterior letters) ⊗
> (insertion of a rank-`D` maximally entangled pair), then every state supported on `ran J` has
> `E_C ≥ E_D ≥ log₂D − h₂(δ²) − δ²log₂(D²−1)`, uniformly in the number of copies. The flat state has
> `E_F ≤ log₂D + h₂(e′) + e′ log₂ dim A` with `e′ ≤ δ² + (dim/d − 1)`.

Then Youn's Theorem 3.1 gives the Temperley–Lieb case, and the reader sees at once why no binding can
occur. Statement 7 is already in its natural form. Statement 9 is naturally stated with the
pigeonhole obstruction (W4) as its main content and the all-labels event as the extreme case.

## Checked (what I verified and how)

Everything under `bin/light`; my files are in `scratch/review-mc-largen/`.

- **Author's tests:** `bin/light -- .venv/bin/python -B -m pytest -q test/mc-largen` → 13 passed.
- **(a) WJZ chain and constant.** `r2_corrections.py` → `r2_corrections.json`:
  - 2000 random checks of `‖X^Γ‖₁ ≤ min(d_A,d_B)‖X‖₁` (worst ratio 0.585) and of
    `‖ρ−σ‖₁ ≤ 2√(1−F)` for substates (worst excess −0.062);
  - all 15 SDP rows with m = 2…6 above the bound (min ratio 5.26);
  - limit `ν = 0.0757960`, bound 0.0020736, ratio to `c` 9.62.
- **(b) WD certificate.** Same script, exact `Fraction` arithmetic, Bob-transpose convention:
  five PD matrices, `Tr(W+X) = 1.00006004`, exact scaled dual value 1.000247 > 1, raw `E_η ≤ −0.000356`.
  I re-derived weak duality for WD (12)–(13).
- **Statements 7–8.** `r2_weyl.py` parts A and B → `r2_weyl.json`, `r2_weyl.log`:
  - the author's three seeded sets and 300 fresh 32-label sets at q = 1000003 (266 generic, surplus
    exactly 1/32 on each);
  - brute force over all stabiliser states at four small (q, n);
  - explicit Bell output spectra;
  - covariance (2e−16), commutant dimension 1, and the two-copy twirl on a correlated input
    (2e−17; orbit entropy spread 2e−15).
- **Statement 9 and the next route.** By hand: every step of the box argument. `r2_weyl.py` part C
  and `r2_harper.py` → `r2_harper.json`:
  - Harper's top eigenvector at prime 3001, `ε/θ ∈ [0.2435, 0.2499]`;
  - the pigeonhole count for n = 17…224;
  - explicit 10⁶-dimensional inputs on the author's seeds 932 and 917 and on seeds 1–3, with
    entropies 4.85147, 3.85218 and 4.87501–4.87502.
- **Statement 10.** Read Youn §2, Theorem 3.1 and Eqs. (2.8)–(3.3), Corollary 3.2,
  Proposition 3.3, Remark 3.4 (3.18)–(3.21) and Proposition 3.5 (local `paper.txt` lines 40–420).
  Read BCLY Proposition 2.9, Lemmas 4.1–4.2, Theorem 4.3, Corollary 4.5 and §6 intro and §6.3
  (lines 60–80, 430–450, 795–1160, 1540–1800). Read BC Proposition 3.1, Remark 3, Theorem 3.2,
  Proposition 4.1, Corollary 4.2 and Remark 7 (lines 470–860).
  `r2_tl.py` → `r2_tl.json`, `r2_tl.log` covers 7 triples and N = 3–16 (41 rows): isometry, `δ²`
  closed form, `a`, `τ_A = I/d_ℓ`, leakage against `δ²+a`, the node's bounds, BC's one-use bound,
  a numerical one-use minimum and the exact ensemble entropy. My first run had Alice's letters in the
  wrong order (inserted before exterior), which broke (3,3,2) and the leakage column. The rerun with
  the order fixed is the one reported.
- **Statement 11.** By hand from `limits.json`: `2 − 1/ln 2 − c = 0.5373520921`. I checked the
  normalisation of `U(k,t)`, the Cauchy–Schwarz step for `t → 1` and the FN corollary for `t → 0`.
- **Twirl source.** Matsumoto–Shimono–Winter §7, Eqs. (15)–(19), local `paper.txt` lines 525–610.
- **M2 and m1–m8.** Read against the node: law step lines 56–60, Statement 2 lines 92–113,
  Statement 4 last step, Statements 5–6.
- **Not done.** I did not read `session/`. I did not re-run the author's `round2.py`; I wrote my own
  counts instead. I did not fetch new references; the three new folders the author added are the
  ones I read.
