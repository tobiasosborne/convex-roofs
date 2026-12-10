# Algorithm 1, prover round 3: `al-lower` after its first reviews, and the two places to dig

Advisor's brief (Claude Fable 5.2), 2026-12-10. Both reviews of `nodes/al-lower.md` say FIX NEEDED
with no blockers and nothing false (`reviews/al-lower-F.md`, Statements 1–8;
`reviews/al-lower-G.md`, Statements 9–13). This is fix round 1 of at most 3.

## Part 1. The fixes (answer every point in `reviews/al-lower-F-response.md` and `-G-response.md`)

1. **Readable alone.** State the inequality everything rests on (`E_F(ρ) ≥ tr(Wρ) + e(W)`) at the
   start and define, before use: field, price, `y_W`, product test, replay, aligned twirl, lift,
   condensate, contact square, gold and silver. Rename the ordinary relative entropy so that it
   does not clash with the Rényi notation. Statement 12 must be readable without the other nodes.
   Cost remarks out of proof steps and into the cost table.
2. **Statement 3 and its prior work (F, M1).** Check the reviewer's derivation: the family is the
   dual formula of Berta, Fawzi and Tomamichel (Lemma 1, after Petz) for the measured relative
   entropy, minimised over separable states (or, for `T = I − Y^Γ`, over states with positive
   partial transpose). If right, say it, cite it, and state the consequence as part of the
   statement: this family can never exceed the relative entropy of entanglement. Add the closing
   remark "Is this the natural form?" that the house rules require.
3. **Labels and rounding (G, M2; F, minor 3).** Either the intervals are enclosed by real interval
   or ball arithmetic, or they are called what they are: validated in double precision under a
   stated rounding model, by a replay that shares code with the search. Lower bounds are always
   displayed rounded down and upper bounds up.
4. **The tree (G, M3).** It is valid and it does not work: no progress at `d = 3` in 4095 splits.
   Withdraw it as a main loop; say what it is good for (`d = 2`; a final polish inside a region
   already confined by other means) and record the reviewer's counts.
5. **Near symmetry (G, M4).** Evaluate the transported preparation column by column and charge the
   modulus only for the rounding of the coisometry; restate the widths (the reviewer gets 0.064 and
   0.117 bit at distance 0.1 where the node says "above 1.86").
6. The minor points of both reviews, including the code's log test returning 0 on weakly
   entangled states and the tests that do not test the node's own claims.

## Part 2. The two places to dig

Where things stand at `d = 20` (the user's north star: "d = 20 with good certificate intervals";
gold `U − L ≤ 0.05` bit or 2 %, silver `≤ 0.2` bit or 10 %): rotated symmetric states and their
small perturbations are gold; random states of rank 2 are silver (gap 0.14); random states of rank 4
to 64 are open on the lower side (gaps 0.43 to 1.6); generic full rank is open on both sides,
`[0.039, 0.734]`. The log test is capped by the relative entropy of entanglement (at most 0.217 on
that draw); purity-based two-copy bounds are capped by the loss at the atoms; the tree on reduced
matrices does not move. So two new things are needed.

**A. Low rank: branch in the rays of the support, not in the reduced matrices.** At rank `r` the
pure states of the support form a space of `2(r − 1)` real dimensions: 2 at rank two, 6 at rank
four, 14 at rank eight, whatever `d` is. The reduced-matrix tree works in `d² − 1 = 399`. A branch
and bound over caps of rays could look like this; make it a theorem or replace it by something
better:
- *A cap bound that is an eigenvalue problem.* On the cap `{ψ : abs⟨ψ₀|ψ⟩² ≥ 1 − δ²}` every
  reduced state is within a known distance of that of `ψ₀`, so one matrix `T` dominates them all
  and `S ≥ ⟨ψ|(−log₂T) ⊗ I|ψ⟩` on the cap (your Statement 11, with the quadratic rate of
  Statement 10 where the centre's reduced state is well conditioned). Then the minimum over the cap
  of the quadratic form of `H = Π(−log₂T ⊗ I)Π − W` is at least
  `max over μ ≥ 0 of [λ_min(H − μ|ψ₀⟩⟨ψ₀|) + μ(1 − δ²)]`, an `r × r` eigenvalue problem.
- *Pruning by the margin.* Far from the contacts the slack `g_W` is well above its minimum, so
  coarse caps suffice there; the count is governed by (Lipschitz constant)/(margin), not by the
  tolerance.
- *Closing near the contacts by curvature*, as in `al-simplex`, Statement 5: positive Hessian of
  the slack at each contact, with an explicit third-order constant when the Schmidt coefficients of
  the atoms are bounded below (generic at low rank; Muse's Idea 4 names the missing constant
  `K(d, η)`: derive it).
- *The count.* Leaves as a function of `r`, the margin, the curvature and the tolerance:
  exponential in `2(r − 1)` is expected and allowed; the constants decide whether ranks 2, 3, 4
  reach gold at `d = 20` in minutes. Implement the reference, and run it on the random rank 2, 3,
  4 states at `d = 5, 10, 20` of the benchmark. This is the al-smoothed picture made into a
  certificate: the condition number of the instance is what the count depends on.
- *The field to price.* With the best field from the upper side the gap is `−e(W)`; say how the
  field is improved from the cap minima the tree finds (each is a cutting plane for the dual).

**B. High rank: what can work at all?** One or two pages, honest. The pricing problem is the
minimisation of a concave function of `K = −log₂τ` over the convex set `tr 2^{−K} ≤ 1`
(`e(W) = min_τ λ_min(Π(−log₂τ ⊗ I)Π − W)`), in `d²` real dimensions independent of the rank. What
does the theory of concave minimisation offer here (outer approximation, cuts from the atoms'
reduced states, which are the known near-minimisers)? Is there a convergent hierarchy of
semidefinite relaxations for *this* problem whose first levels are affordable at `d = 20` (the
tail minorant `m_k` passes the atom test: how would its pricing be relaxed)? What do known results
on random states say about the true value on the Ginibre full-rank draw (the upper end is still
falling as atoms are added; the coder is producing the curve), and is the relative entropy of
entanglement, which the log test can reach, expected to be close to it or far? If the conclusion
is that gold on generic full-rank states at `d = 20` is out of reach of any method we can name,
say so, with the argument, and say what the best provable statement is.

Do Part 1 completely and Part 2A to a tested reference; Part 2B is a written assessment, with
experiments only at small size. Files as before (`nodes/al-lower.md`, `src|test|runs/al-lower/`);
no commits; one heavy run at a time, and the machine is busy: stay within `bin/light` unless a
run needs more, and then use the `systemd-run` scope of the lower-bounds brief. Finish with
"For the coder, now".
