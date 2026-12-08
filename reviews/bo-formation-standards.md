# The two standards: bo-formation

Reader: Claude Opus 5.5 (Anthropic), wave 2. Node read at `nodes/bo-formation.tex` as accepted
(`reviews/bo-formation.md`). The mathematics was not re-reviewed. Two small checks are in
`scratch/review-bo-formation-standards/` (`rates.py`, `bell.py`, both run with `python3 -I`).

**Standards: FIXES NEEDED**

The argument is short and elementary, and the statement leads with the right claim. Three things
keep it from the Book. (a) The proof gets the limit from the cube-root rate and then uses Fekete's
lemma, but neither is needed: fixing `k` and letting `N → ∞` gives the limit in two lines, and
`sup = lim` follows from `L_N^S ≤ E_F`. (b) The closing remark says "the gap behaves like
`log N/N`" as a fact. That is a numerical observation. The remark also leaves out that its own
Husimi-route bound has a better exponent at fixed `ρ`. (c) The opening example is the theorem's
smallest case, `L_3^S(Bell) = 1/6`, but the node never says so, and it uses permutation types before
saying what they are or why they are worth entanglement.

---

## 1. Elementary and self-contained

Line numbers are those of `nodes/bo-formation.tex`.

**E1. Lines 5–8: types used before they are defined; "dimensions 1 and 2" is ambiguous.** The
opening names the types `(3)` and `(2,1)` and "dimensions 1 and 2" before line 21 says what a type
is. `dim U_λ` is 4 and 2, `f^λ` is 1 and 2, and the reader cannot tell which is meant. For qubits,
total spin says all of this in basic quantum mechanics. *Repair:* "Alice's three qubits have total
spin 3/2 (one quartet, which every permutation of the qubits leaves alone) or total spin 1/2 (two
doublets, which the permutations mix with each other). In her maximally mixed state each value has
probability ½."

**E2. Lines 8 and 22–23: why is a type worth `log₂ f^λ` bits?** The opening says "measuring the
type yields 1/6 bit per pair". The setup says "the reading on that outcome is `log₂ f^λ` bits". The
reason only comes at line 159 (Operational reading), after the proof. Without it, `L_N^S` is an
unmotivated number. *Repair:* move the operational reading to the setup paragraph as one sentence:
"After Alice announces `λ`, she and Bob share, apart from parts they can discard, a maximally
entangled state with `f^λ` equal Schmidt weights, which is `log₂ f^λ` ebits (`bo-schur`, after
Matsumoto–Hayashi, Lemma 1)." Then line 8 reads: "Spin 1/2 leaves one ebit and spin 3/2 none, so
three pairs give ½ ebit, or 1/6 per pair."

**E3. Line 12: the smallest example of the theorem is present but never named.** A Bell pair has
rank one. Then `Sym^N V` is one-dimensional, the condensate is the only feasible state, and
`L_N^S(Bell)` is just the condensate's yield. The opening computes `L_3^S(Bell) = 1/6`
against `E_F = 1`. *Repair:* add "So `L_3^S` of a Bell pair is `1/6`, while its formation is `1`.
For a Bell pair nothing needs to be optimised, and the yield per pair is `0.50` at `N = 8`, `0.94`
at `N = 128` and `0.994` at `N = 2048` (`bell.py`). The theorem says that this gap closes for every
`ρ`." This also gives the reader a first look at the gap shrinking.

**E4. Line 66: "sector dimension" names the wrong quantity.** The dictionary's *Sector dimension*
is `d_λ = dim U_λ^A dim U_λ^B`. The node means `f^λ`. *Repair:* "each permutation dimension `f^λ`
satisfies `1 ≤ f^λ ≤ d_A^n`".

**E5. Line 22: "the permutations mix `f^λ` coordinates" is vague.** *Repair:* "`A^{⊗N}` splits into
blocks `U_λ ⊗ [λ]`. Permutations of Alice's halves act only on `[λ]`, which has dimension `f^λ`, and
no smaller subspace of `[λ]` is left fixed by all of them (dictionary, *Schur sectors*)."

**E6. Lines 73–76: "Take expectations in Γ before using symmetry" is too compressed.** *Repair:*
write the display the reviewer checked. "Applying `bo-schur` (operator) to `q = ⌊N/k⌋` groups of
`k` slots and one group of `m` slots, and taking the expectation in `Γ`, gives
`N Tr(M_NΓ) ≥ qk Tr(M_kΓ^{(k)}) + m Tr(M_mΓ^{(m)})`. Every group of `k` has the same marginal
`Γ^{(k)}`, because `Γ` is unchanged by permuting particles."

**E7. Line 82: "Measure `N−1` particles" does not say with what.** *Repair:* "Measure `N−1`
particles with the condensate measurement `D_{N−1} P_z^{⊗(N−1)} dν(z)` (dictionary, *Last-particle
rounding*)." Also say once what `θ_N` is: "the mean squared distance between the ray read from the
`N−1` particles and the ray drawn for the last one (`bo-lastparticle`)".

**E8. Line 88: `Γ_k[μ]` appears without a reminder.** *Repair:* "`Γ_k[μ] = ∫ P_w^{⊗k} dμ(w)`, the
`k`-particle mixture of condensates".

**E9. Lines 39–42: "computable".** *Repair:* add "(a semidefinite programme: a linear cost over
positive matrices under linear equality constraints)", so that the reader has a name to look up.
"One linear constraint" is `r²` real equations. Say "one matrix equation".

**E10. Lines 132–134: "superadditive" and "Fekete's lemma".** Neither is defined. Both should be
deleted (B1 below), so no repair is needed.

**E11. Lines 142–145 (remark): "spectral ensemble of the residual state" and `(1−η)ρ̄ ≤ ρ`.**
*Repair:* "mix that law, with weight `1−η`, with the eigenvectors of `(ρ − (1−η)ρ̄)/η` weighted by
their eigenvalues. `η_N` is the least `η` for which this matrix is positive semidefinite."

**E12. Lines 178–180: the concurrence detour.** "Its concurrence is `s`, so…" brings in a notion
that the check does not need. *Repair:* "`E_F(ρ_s) = F(s)` (dictionary, `in-wootters`), so
`E_F(ρ_{4/5}) = h₂(1/5) ≈ 0.72192809`."

**E13. Lines 197–205: why the script's number is the minimum.** "Its least eigenvalue plus `vs`
bounds the level below" is weak duality, and the node does not explain it. *Repair:* "For every
feasible `Γ`, `Tr(M_NΓ) = Tr((M_N − v dΓ(X)/N)Γ) + v s ≥ λ_low + v s`. The symmetrised lowest
eigenvector is feasible and attains this value, so both numbers equal `L_N^S(ρ_s)`." Also say
what "occupation reversal" is: it swaps the two logical modes.

**E14. Line 224: the `N = 3` closed form is the smallest mixed-state example, and it is hidden.**
`(1+s−√((1−s)(1+3s)))/12` is `0` at `s = 0` and `1/6` at `s = 1`, the Bell value of E3. It comes
from a three-line calculation. `M_3 = (2/9)·`(projector on `n = 1, 2`). A symmetric real vector
with weights `a, b, b, a` must satisfy `2a+2b = 1` and the coherence condition
`2√3·√(ab) + 2b = 3s/2`. Solving the quadratic gives `b = (3/16)(1+s−√((1−s)(1+3s)))` and yield
`4b/9`. I checked the algebra and the value `0.0812816` at `s = 4/5`. That the symmetric pure vector
is optimal is what the script certifies through the dual field. *Repair:* put this calculation, or
just the formula and its two end values, next to E3 in the opening.

Small items: line 30 now duplicates the dictionary's *Norms* entry (v3), so it can go. Line 68's
"also after restricting its matrix elements" mixes `C_n/n` with `M_n`, which is already
compressed. Say "`0 ≤ C_n/n ≤ log₂ d_A`, and compression keeps both bounds".

## 2. The statement from the Book

**B1. Get the limit without the rate and without Fekete.** The QED step gets `lim = E_F` from
`u → 0` in the rate, and `lim = sup` from Fekete's lemma. Both are detours.
- *Limit.* Fix `k`. In `(bof-block)`, `ε_{N,k} → 0` and `m/N ≤ k/N → 0` as `N → ∞`, so
  `limsup_N (E_F − L_N^S) ≤ δ_k^S`. Now let `k → ∞` (`bo-schur`, Statement 1).
- *Supremum.* `L_N^S ≤ E_F` for every `N` and `L_N^S → E_F`, so `sup_N L_N^S = E_F`. No
  superadditivity of the levels is used anywhere.

The proposed QED step:

> **⟨1⟩6** `(bof-limit)`. *Proof.* The upper bound is step ⟨1⟩1. Fix `k`. As `N → ∞` the right
> side of `(bof-block)` tends to `δ_k^S`, so `liminf_N L_N^S ≥ E_F − δ_k^S`. Then `δ_k^S → 0` as
> `k → ∞`. Since every `L_N^S ≤ E_F`, the limit is also the supremum.

Step ⟨1⟩5 (the choice of `k`) then serves only `(bof-rate)` and becomes the proof of a corollary.
The citation of `(eq:bo-schur-levels)` goes away.

**B2. Proposed organisation.** The node's three losses are the natural proof. Say so up front,
and put the rate after the theorem, as a corollary.

> *Why `L_N^S ≤ E_F`, and why the limit is natural.* `L_N^S` relaxes the roof twice. On one
> condensate it reads the yield instead of the entropy, and the yield is never larger
> (`bo-schur`, Statement 1). It also minimises over all bosonic states, not only mixtures of
> condensates. The theorem says that, per particle, neither relaxation costs anything in the
> limit. The bound `(bof-block)` undoes the relaxations in three steps, each with its own price:
> leftover particles (`m/N`), replacing the `k`-marginal by a mixture of condensates with mean
> exactly `ρ` (`ε`), and reading an entropy with `k` particles (`δ_k^S`).
>
> **Statement.** Label the parties so that `d_A ≤ d_B`. Then `0 ≤ L_N^S ≤ E_F` for every `N`, and
> `(bof-block)` holds for every `1 ≤ k < N`. Hence `L_N^S → E_F = sup_N L_N^S`.
>
> **Corollary (uniform rate).** `(bof-rate)`, with its uniformity in the eigenvalues.

The phrase "label the parties so that `d_A ≤ d_B`" replaces the last sentence of the closing remark
and makes the whole bound symmetric, `D = d_A² − 1` included. It needs one justification sentence.
On `Sym^N(A⊗B)` Alice's and Bob's types agree, since they agree on every condensate
(`bo-schur`, after Matsumoto–Hayashi, Lemma 1) and condensates span `Sym^N(A⊗B)`. Also
`S(ZZ†) = S(Z†Z)`. So `M_N` and `E_F` do not change when the parties are swapped.

**B3. The Husimi remark undersells its own route.** Lines 154–156 say that drawing the last
particle "avoids this correction altogether", which reads as if that route were better. It is
better only in being uniform. With `k ≈ √(N log N)` the remark's bound is
`O(√(log N/N)) + η_N log₂ d_A`, where `η_N = O(1/(Nλ_min))`. That beats the cube root at every
fixed `ρ`. For `ρ_{4/5}`, both bounds minimised over `k` (`rates.py`):

| `N` | last particle | Husimi |
|---|---|---|
| 512 | 0.622 | 0.520 |
| 2048 | 0.394 | 0.287 |
| 8192 | 0.248 | 0.158 |
| 32768 | 0.157 | 0.085 |

`dag.md` (row `bo-rate`) already records `O(√(ln N/N))` from survey §5. *Repair:* replace the
last sentence of the remark with: "At fixed `ρ` this bound is `O(√(log N/N))`, a better exponent
than `(bof-rate)`. It fails as a support eigenvalue goes to zero. Drawing the last particle's ray
trades the exponent for uniformity."

**B4. Is the closing remark "Is this the natural form?" right?** It is mostly right, with three
corrections.
- *Right:* the headline is `E_F = sup_N L_N^S = lim_N L_N^S`. The rate is a by-product of the
  route. The bound is vacuous for two qubits until about `N = 300` (block) and `N = 2700` (rate).
  The numbers `0.81` and `0.74` check against the node's own gaps. The sentence about the single
  `k` answering two questions is good.
- *Wrong:* "needs only superadditivity and the last particle". The limit needs the operator
  inequality `(bo-schur-operator)` (the block step), the one-condensate bound (`bo-schur`,
  Statement 1) and the last particle. It does not need superadditivity of the levels, or Fekete
  (B1).
- *Overclaimed:* "The gap behaves like `log N/N`" is evidence from one family plus the reviewer's
  14 states, not a theorem. `bo-rate` lists `Θ(log N/N)` only as an unreviewed derivation. Write
  "the computed gaps behave like `log N/N` (…); the cube root appears to be an artefact of the
  trace-norm route; proving the true order is `bo-rate`." The Bell condensate of E3 is consistent
  with this: `gap·N/log₂N ≈ 1.09` at `N = 2048`.
- *Missing:* the exponent comparison of B3.

**B5. Optional: what the "energy" is.** Line 29 does the qubit case through total spin. One more
sentence would cover every `d_A`. The type `λ` (at most `d_A` rows) is determined by the values of
the `d_A` Casimir operators of the unitaries of `A` acting on Alice's halves. These operators have
body order at most `d_A`. So `M_N` is a function of few-body operators, but it is not a few-body
operator itself. This was item 2 of the reviewer's Book list. Only the qubit half has been done.

I see no shorter proof than block, last particle, midpoint and condensate bound for the explicit
bound. The improvement is in organisation (B1, B2) and in honesty about rates (B3, B4).
