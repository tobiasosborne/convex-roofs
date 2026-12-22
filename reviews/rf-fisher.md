# Review of rf-fisher, round 1
Reviewer: Muse (muse-wonder-full-1.0)
Verdict: FIX NEEDED

## Blockers (the statement is false, or the proof has a gap with no visible repair)

None. Every numbered statement (Statements 1 to 4) is true, so far as I could break it, and each proof is complete on the page given the accepted nodes it cites (`rf-ratio` Statements 1 and 2, `bo-lift` Statements 1 and 3, `bo-twobody` "Two-body error: the cost-dependent refinement", `bo-gap` "The gap at both parities"; all `accepted` in `dag.md`, and the statement titles and numbers match the files). My own numerical checks are listed under Checked. The two major issues below are in "On the circle" and in the remark "Closest prior results", not in the numbered statements, and both have visible repairs.

## Major issues (numbered; each: where, what is wrong or missing, what would fix it)

1. **"On the circle" says the optimal condensates are equally weighted. In general they are not.**
   Where: `nodes/rf-fisher.tex`, paragraph "On the circle", the sentence "two equally weighted condensates, at the two ends of that chord, carry the least quantum noise".
   What is wrong: the optimal law is the two ends of the chord through the state parallel to `(a_z,a_x)` (`rb-closed`, Statement 4), with the weights that put the mean at the state. Equal weights hold only when the state is the midpoint of its chord. Counterexample, checked numerically (Checked, item C): `A = Z` (`a_z=1, a_x=0`) at the disc point `(z,x) = (0.2, 0.3)`. The chord is `x = 0.3`, its ends have `z = +/-sqrt(1-0.09) = +/-0.9539`, and mean `z = 0.2` needs weights `0.6048` and `0.3952`. Equal weights give mean `z = 0`, a different state. The opening example (`rho = (I+s sigma_z)/2`, `A = sigma_x`) is the special case where the state is the midpoint, so "equally likely" is right there and wrong as the general circle form of Statements 1 and 2.
   Fix: drop "equally weighted", or say "with the two weights that put the mean at the state; equal exactly when the state is the midpoint of the chord, as in the opening example".

2. **The remark "Closest prior results" understates what Toth and Pitrik (2026) already have, so its last list overstates what is new in Statement 3(b).**
   Where: `nodes/rf-fisher.tex`, remark "Closest prior results", second half, and "References fetched".
   What I verified in `refs/toth-2026-qfi-separable-energy-minima-2605.03022/paper.txt` (v3), by number:
   - Eq. (3) (in the proof of Theorem 1, and Table I line (a)): `max <h(x)h>` over `Sep_2(rho)` equals the max over `SymSep_2(rho)` and equals `<h^2>_rho - F_Q/4`, for arbitrary local dimension (text after Eq. (2): "The result holds for arbitrary local dimension"). With `Tr(K_A omega) = Tr(rho A^2) - Tr((A(x)A) omega)` this is Statement 2(b), exactly as the remark says. The proof there (the display before Eq. (3)) is the node's step <1>3 and <1>4 argument in another dress: apply Yu's roof formula to the two marginal decompositions separately. No ground state and no graph enters Eq. (3) itself; the ferromagnetic sign `J_1 = -J < 0` of Theorem 1 only says that this max is the separable energy minimum. So Statement 2(b) has no wider hypothesis than Toth and Pitrik; what the node adds in Statement 2 is (a) (already Toth, Moroder and Guhne 2015, Observation 1, Eq. (7), as the remark says), the full minimiser set in (c), and the counterexample in (d).
   - Eq. (6) with Eqs. (S62), (S63), (S74), (S77) (SM4): `F_Q^(N)` is `4(<h^2>_rho - C_N(rho))` with `C_N` the max mean bond correlation over `D_N(rho)`, all `N`-particle states with one-particle marginal `rho` (defined after Eq. (S48) in SM3). So the least within-noise over all `N`-particle states, not only bosonic ones, lies in `[(1-1/N) F_Q/4, F_Q/4]` (Eq. (6)) and increases with `N` (Eq. (S77), proved by tracing out one particle of the `N+1` optimiser, Eqs. (S78) to (S80)). This matches the remark. Two qualifications the remark should keep sharp: (i) as *stated*, their Theorem 2 is only for `rho` the marginal of the zero-temperature ground-state ensemble of the complete-graph ferromagnetic model, and there `rho` itself depends on `N`; the SM4 argument (Eqs. (S67) to (S73): quantum Fisher information monotone under partial trace, applied to a permutation-invariant optimiser of `C_N(rho)`, plus `E_g <= E_symsep`) indeed uses only a permutation-invariant state with marginal `rho`, so it gives the bound for every `rho`, but that is a re-reading of their proof, correctly flagged in the node as "our reading", and the unconditional all-`rho` statement on the page is the node's, through `bo-lift` and `bo-twobody`. (ii) Eq. (6) covers only the least-noise line of Statement 3(b). The largest-noise line of Statement 3(b) is the antiferromagnetic direction and is not in Eq. (6) or (S77).
   - What the remark misses: Toth and Pitrik also give the spectral-range form of the error, main text after Eq. (6) ("The absolute error is at most `[lambda_max(h_1)-lambda_min(h_1)]^2/N`") and Eqs. (S61) and (S74). For the noise that is `F_Q/4 - L_N^all <= (range of A)^2/(4N)`, over all `N`-particle states. So a `t`-type constant is in print there too, with `1/N` in place of the node's `1/(N-1)`, and over a larger set of states. The remark's closing list ("Not found in the sources read: ... the bosonic constant `t/(N-1)`") is therefore wrong as stated for full-rank `rho`, where `A_V = A` and their `t/N` is smaller. What the node's constant still has is: the compressed range `t = (a_+ - a_-)^2/4` of `A_V` in place of the ambient range (a real difference when `rho` is rank-deficient and the `V`-to-`ker rho` blocks of `A` are large; at the extreme `A_V = 0` the node gives `t = 0`, exactness, where the ambient-range bound says nothing); the statement for every `rho` without the ground-state restriction; the strictness criterion of Statement 3(c); and the largest-noise line. Checked item D gives numbers for both comparisons.
   - Table I line (c) (`D_2`, `d=2`: `<h_1^2>_rho - I_WY(h_1)`; also Eq. (S76)) is the value of Statement 4, over all two-particle states, as the remark says. The remark says "their derivation, in their SM2, was not read here": in fact SM2 has no derivation; Eq. (S40) says "proved for two qubits in Ref. [26]", which is Toth and Pitrik, arXiv:2605.03027 (2026), and that paper is not in `refs/`. So the claim "in Statement 4, that a two-boson state attains the value of Table I(c)" is new *in the sources read* rests on not having read the one source that proves Table I(c). The node does prove attainment by a symmetric two-boson state (Statement 4, step <1>5, checked in item B), and that proof is its own; the novelty sentence just needs to name the unread source honestly.
   Fix: add Eqs. (S61) and the sentence after Eq. (6) to the remark and to "References fetched"; restate the closing list so that for Statement 3(b) it claims only the compressed `A_V` range, the all-`rho` form, strictness in (c), and the largest-noise line; say that Table I(c) is Eq. (S40), proved in their Ref. [26] (arXiv:2605.03027), which was not fetched or read, in place of "their derivation, in their SM2, was not read here".

With these two repairs, what the node still has beyond Toth and Pitrik (2026), Yu (2013) and Toth and Petz (2013) is, by my reading: the between/within split of Statement 1(a) with its exact `1/N` and the full interval of Statement 1(c) as one statement (its two ends are Yu Eq. (4) and Yu Eqs. (13) to (14), the second being Toth and Petz Theorem 1 in Yu's attribution); the minimiser characterisation of Statement 2(c) including the `omega_*` example and uniqueness for simple spectrum; Statement 2(d); the bosonic reading of Statement 3 with the `A_V` constant, all `rho`, the commuting criterion in 3(c) including the `[A,rho] != 0` with no drop case, and the largest-noise line with the balanced-qubit values of 3(d); and in Statement 4 the proof that a two-*boson* state attains the Table I(c) value, with the closed form `|a x r|^2/(1+sqrt(1-|r|^2))`. Yu (2013), Eq. (4) (with `F` of his Eq. (1), optimal ensemble his Eq. (8)) is the value `F_Q/4` for every finite rank, which Toth and Petz (2013) have only for rank 2 with zero-diagonal `A` (their Theorem 2) plus Conjecture 1; the node in fact takes the value and all optimal laws from the accepted `rf-ratio`, not from Yu, which the head and step <1>4 of Statement 1 say correctly.

## Minor issues and nits

- Statement 4, step <1>4: the substitution `q = (u + x^2/u)/2` divides by `u`. The case `u = 0` (then `q = x = z = 0` and the bound is trivial) and the fact `u >= |x|` (needed for "as `q` grows with `u`") are not stated. Both are one-line repairs; the algebra itself is right (checked symbolically by hand and numerically, item B). Step <1>5: "`q <= 1` because `u_* <= 1+sqrt(1-x^2)`" needs the one-line computation that at `u = 1+sqrt(1-x^2)` one gets `q = 1`. `sign(z)` at `z = 0` is harmless since then `1-q = 0`, but the proof does not say so.
- Statement 2, step <1>1: "every `omega` in `Sep(rho,rho)` is a finite mixture" is shown by decomposing the factors of a mixture, which assumes the mixture was finite to start with. If `Sep` is read as allowing limits, the Caratheodory compactness argument given in the same step for the `Gamma_2[mu]` side also closes this side; one clause saying so would finish it.
- Statement 3, step <2>3: "every atom `z` is a contact" uses that every atom of the eigenbasis ensemble has positive mass. True here (`p_i = <u_i|rho|u_i> >= lambda_min > 0` on `V`, `rf-ratio` Statement 1), but not said.
- "Proposed dictionary entries" (i) to (iii) do not include the `K_A` on `H (x) H` amendment that `reviews/rf-fisher-response.md` promises ("Dictionary amendment proposed below"). H2 states the convention and the conversion `F_Q(rho,A_V)/4 = F_Q(rho,A)/4 - Tr(rho Lambda)` correctly (verified in item B), so the node is unambiguous on its own; the proposal should still be listed for the orchestrator.
- The head of the node cites `bo-twobody`, `bo-gap`, `rb-closed` and `rb-bosons`; the `dag.md` row lists only `bo-lift, rf-ratio, in-yu`. For the orchestrator, not the author.
- Statement 4 states its assumptions inline ("Let `rho = ...` be any qubit state") rather than as a named hypothesis. It is unambiguous; a label would match rule 5 exactly.
- In the remark "Closest prior results", the largest-value end of Statement 1(c) is credited to Yu Eqs. (13) to (14). Yu's own text credits the maximum ("the variance is its own concave roof") to Toth and Petz [6]. Naming Toth and Petz Theorem 1 there would be more exact.

## The two standards

Elementary: the notions used beyond linear algebra, probability, basic quantum mechanics and Fock space are: Caratheodory's theorem (Statement 2, step <1>1: named, and the exact form used, "a mixture of at most `d+1`", is stated in brackets, but it is not defined or proved on the spot); partial transposition (Remark (4) and the Check: the phrase "states that stay positive under partial transposition" is used without saying what the partial transpose is; it is one line to define on `V (x) V`); the Wigner-Yanase skew information (defined by its formula at first use in the Example, name given in passing: this meets the standard); "Sylvester solve" in the Check paragraph (jargon for solving the `rho X + X rho` equation, which the node itself states elementarily in H3). Everything else (separable, contact, symbol, witness, Dicke states, spin-one `J_i`) is in `dictionary.tex` or defined inline. Caratheodory and partial transposition should each get their one-line definition; I count them minor here only because the first is stated in the form used and the second occurs only in an open-problem remark, not in any proof.

From the Book: the natural form is the one the closing remark itself names, the single line `Var_Gamma(dGamma(A)/N) = Var_rho(A) - (1-1/N) n(Gamma)` for every bosonic state, with three nested intervals for `n`. The node reaches it only as Statement 1(a) plus Statement 3(a) plus a remark. Promoting that line to the headline, with Statements 1 to 3 as its three intervals, would be shorter to state and would make Statement 2 visibly a lemma about the middle interval. Statement 4's proof is already the Book proof for two bosons (one positivity bound, one substitution). I would not restate any numbered statement; the repair in major issue 1 is exactly the circle form of this headline.

## Checked (what you verified and how, including numbers and commands)

My own scripts, importing nothing from `src/` or `test/`: `scratch/review-rf-fisher/check.py`, `check2.py`, `check3.py`. Commands: `bin/light -- /usr/bin/python3 /home/tobiasosborne/Projects/convex-roofs/scratch/review-rf-fisher/check.py` (likewise `check2.py`, `check3.py`). Note: in this checkout `.venv/bin/python` has no numpy (`.venv/lib/python3.12/site-packages/` is empty but for the virtualenv shim) and no SDP solver is installed, so I used the system python3 (numpy 1.26.4, scipy 1.11.4) under `bin/light`, and I could not rerun the author's two check scripts. Their outputs are present: `runs/rf-fisher/check_rf-fisher.txt` has 130 `[ok]` lines as the node claims, and `runs/rf-fisher/check_rf-fisher_w5.txt` matches the wave-5 numbers quoted in the node. `F_Q/4` in my scripts is the eigenbasis sum `(1/2) sum (s_a-s_b)^2/(s_a+s_b) |A_ab|^2` (Yu Eq. (1) divided by 4), independent of the node's `X` construction, which I then solve for separately.

A. Statements 1 and 2 (`check.py`, all pass). Random complex qubit, qutrit and rank-2 qutrit, random 5-atom laws built as isometry-rotated eigenensembles (mean `rho` to `1e-9`): Statement 1(a) by explicit tensors at `N = 1,2,3` (errors below `1e-9`), 1(b) including the constant `1/2` in `K_A` and the sum `Var_rho(A)`; the `X`-eigenbasis law has mean `rho`, cost `F_Q/4` to `1e-9`, and `y_A = lambda` on each ray (Statement 2, step <1>5, max error `1.3e-15`); the zero-diagonal law of step <1>5 rebuilt by the proof's own induction at `d = 2,3` has `y_A = a` on every ray to `5.6e-16` and mean `rho`, so the top of the interval in 1(c) is attained. Statement 2: the product formula of step <1>3 on random couplings (Sinkhorn couplings of two random ensembles, 3 qutrit cases) and no value below `F_Q/4`; antisymmetric weight of `rho (x) rho` equals `(1-Tr rho^2)/2`; Statement 2(d) at `s = 0.2, 0.6, 0.8` gives `0.020204, 0.2, 0.4` against `s^2 = 0.04, 0.36, 0.64`, and `F_Q/4 = s^2` there; for an `X` with spectrum `(1,1,-1/2)` the `omega_*` of Statement 2(c) has value `F_Q/4` (agreement to 9 digits) and antisymmetric weight `0.0286 > 0`, so it is a minimiser that is no `Gamma_2[mu]`.

B. Statements 3 and 4 (`check2.py`, `check3.py`). Statement 4: the closed form equals `I_WY` and `F_Q/4 = |a x r|^2` on 4 random complex qubits (agreement to `1e-9`); pure symmetric-state searches (scipy SLSQP, multi-start, exact marginal constraints) never went below the formula (two searches stopped `0.019` and `0.013` above it, a local-minimum artefact of my search, not of the node, since attainment is exact next): the attainment vector of step <1>5, built directly at `(x,z) = (0.3,0.4), (0,0.6), (0.5,0), (0,0), (0.6,0.8)`, has marginal `rho` to `3e-16` and value `z^2/u_*` to `1e-9` in every case, including the pure and centre edges. Statement 3: strictness at `N=2` for `rho=(I+sZ)/2`, `A=X` (`L_2 = 1-sqrt(1-s^2) < s^2`, inside the bound of 3(b)); `lambda_low(G)` at the `rf-ratio` witness `W` (with `e(W) = 0` confirmed on a Bloch-sphere grid, min `f-y_W = 8e-5` at grid resolution) is `-0.247, -0.160, -0.120` at `N = 2,3,4` for `s = 0.8` and `-0.076, -0.025, -0.009` for `s = 0.3`, so step <2>5 holds and no optimal witness passes the `bo-lift` Statement 3 test; the commuting case of <1>6 has `K_Z >= 0` (least eigenvalue `0`) so no drop is possible; the rank-2 qutrit edge case of 3(c) with `A_V = diag(1,-1)`, nonzero `V`-to-`ker rho` blocks, has `[A,rho] != 0`, `[A_V,rho_V] = 0` and `F_Q/4 = Tr(rho Lambda) = 0.358` to `1e-9`, and the decomposition `K_2 = K_{A_V} + (Lambda (x) I + I (x) Lambda)/2` holds on `V (x) V` to `2.2e-16` (also the `B = Pi_V A^2 Pi_V` form of step <1>3, to `1.1e-16`), so `n(Gamma) >= F_Q/4` for every bosonic `Gamma` there: no drop, as claimed. Balanced qubit 3(d): explicit middle Dicke states (even `N`) and the equal mixture of the two middle Dicke states (odd `N`) give largest noise `2, 4/3, 4/3, 6/5` at `N = 2,3,4,5`, matching `1+1/(N-1)` and `1+1/N`. Pure `rho` with the same `A_3`: `F_Q/4 = Var_rho(A) = 0.49`, the `t = 0` parenthetical of 3(b). I did not independently reproduce the author's SDP values of `L_N^pol` for `N >= 3` (no SDP solver in this checkout); the bounds, monotonicity and strictness of 3(b) and 3(c) are checked above at the level of the proof's own quantities (`lambda_low(G)`, explicit states, and the `t(K_2)` computation, whose step `(Q_z (x) Q_z) K_2 (z (x) z) = -w (x) w` I also verified by hand). No constant in 3(b) involves `lambda_min` or `r` except through `a_+ - a_-`, as stated; the near-pure and rank-deficient cases above are the places a hidden `lambda_min` would have shown.

C. On the circle (`check2.py`). `F_Q/4 = (a_z x - a_x z)^2` of `rb-closed` Statement 4 on three random disc points and observables (to `1e-9`), and the cost on `P(theta)` is `(a_z sin(theta) - a_x cos(theta))^2`. `K_X = Z (x) Z + Y (x) Y` on symmetric vectors, so the node is right that `K_A` is the `lambda = C` case of `rb-bosons` "Other quadratic representatives" and that `rb-bosons` Statements 5 and 6 (for `lambda = 0`) do not apply; at the centre `K_A >= 0` with roof `0` saves nothing where `rb-bosons` Statement 4 (`bo-gap`) saves `1/(N-1)`. The counterexample for major issue 1: chord weights `0.6048/0.3952` at `(z,x)=(0.2,0.3)`, `A=Z`.

D. Prior art, read locally by number. Toth and Pitrik (2026) v3: Theorem 1 and Eq. (2), the proof display and Eq. (3), Theorem 2 and Eqs. (5), (6) with the spectral sentence after Eq. (6), Table I lines (a) and (c) with caption, Eq. (A3), SM2 Eqs. (S39) to (S42), SM3 Eq. (S48) and the definition after it, Eqs. (S49), (S50), SM4 Eqs. (S60) to (S80). Constants compared in `check2.py`: full rank, their noise-gap bound is `t/N` against the node's `t/(N-1)` (at `N=2`: `0.5 t` against `1.0 t`), and their `F_Q` bound is `F_Q/(4N)`; in my rank-deficient example `t_ambient = 1.6695`, `t_V = 1.0000`, so at `N=2` their spectral bound `0.8348` still beats the node's `1.0000`, while for `A_V = 0` the node's `t_V = 0` is exact and theirs is not: neither constant dominates, which is what the repaired remark should say. Yu (2013): Eqs. (1), (4), (8), (13), (14) read in `refs/yu-2013-qfi-convex-roof-variance-1302.5311/paper.txt`; Eq. (4) is all ranks. Toth and Petz (2013) (`refs/toth-2013-variance-qfi-extremal-1109.2831/`): Theorem 1 (variance is its own concave roof), Theorem 2 (rank 2, zero-diagonal `A`), Conjecture 1, located by number. Toth, Moroder and Guhne (2015): Observation 1, Eq. (7), and Eq. (10) located by number; the node cites Eq. (7) correctly for Statement 2(a). I did not read `session/`, per the brief. The attack `reviews/rf-fisher-attack.md` and response `reviews/rf-fisher-response.md` were read after judging the statements; findings 1 to 6 there are all correctly applied in the present text (the `bo-lift` Statement 3 citation, the H2 space convention, the `[A_V,rho]` edge case, the `min{Var,t}` line, the `A_V - (i/2)L` remark, the real/complex qutrit distinction, which my item B Example check confirms: for a jointly real qutrit the `sqrt(rho)` vector is symmetric with marginals `rho` and value `I_WY = 0.712223 < F_Q/4 = 0.932304`; for a random complex qutrit `||F Psi - Psi|| = 0.684`, not symmetric).

Unverified, stated plainly: the author's SDP numbers in the Check paragraph (including monotonicity of `L_N^pol` as numbers, the PPT relaxation values, and "minimum over all two-particle states equals `L_2^pol`") were not rerun, for the environment reason above; none of them is used in any proof, and the node marks them numerical and the PPT question open, which is the right strength.

## Round 2

Reviewer: Claude Opus 5.6 (a different model from the author, same family and provider), 2026-12-22. Final round.

Verdict: **ACCEPT**, with minors 1–4 to be applied before the status changes. Every numbered statement is true
and proved, given the accepted nodes it cites, and both round-1 majors are resolved in substance. Minors 1 and 2
correct two sentences that are false about what a source contains. I count them as minor because no statement,
proof or number depends on them, the node nowhere uses the word "new", and the exact replacement text is below.

Order of reading: the round-1 review and the author's response were on my screen before I had finished judging the
statements, so the judgement was not blind. The derivations and scripts under "Checked" are my own.

### Blockers

None.

### Major issues

None.

### Round-1 findings

| Finding | Resolved? |
|---|---|
| Major 1, weights on the chord | Yes. Re-derived: ends at `y_± = a_0 ± sqrt(\|a\|² − F_Q/4)`, weights as displayed, equal exactly when `Tr(ρA) = a_0`, spread `\|a\|²(1 − \|m\|²)`. `rb-closed` Statement 4 and the paragraph after its H1 say what is cited. At `(0.2, 0.3)`, `A = Z`: 0.6048, 0.3952. |
| Major 2, what Tóth and Pitrik have | Yes for 2(b), 3(b) and Table I(c). Two sentences about the 2022 paper are still false (minors 1, 2). |
| Minors and nits | All applied; the declined "headline" form is a fair decision. The `dag.md` dependencies remain for the orchestrator. |

### The rewritten "Closest prior results", against the local sources

Right, by equation number:
- **2209.09925:** Observation 1 and Eq. (64); Eq. (63); the Cauchy–Schwarz proof, Eqs. (65)–(71); Observation 2, Eq. (72);
  Example 1, Eqs. (73)–(77) (2 against 1); Eqs. (61)–(62); Eqs. (1), (3), (4) as the lead quotes them.
- **2605.03022:** Eq. (3) and the display before it; "arbitrary local dimension"; the sentence after (S42); `D_N(ρ)` after
  (S48); Eq. (6) with (S62)–(S63); (S61), (S74); (S77)–(S80); Table I(c) with (S40), (S76); Table II(b) with (S100);
  Theorem 2 restricted to the ground-state marginal.
- **The re-reading of (S67)–(S73) for every `ρ`** is correct; I give a short proof below.
- **The comparison of constants** is correct, including the example `diag(0.6, 0.4, 0)`: at `ε = 0.1`, `F_Q/4 = 1.0004`.

### Minor issues, with replacement text

1. **False: "was not found in their Sections 4–5".** The PPT relaxation of the *whole* `Sep(ρ,ρ)` is in Section 5 of the
   2022 paper: just before Observation 5, Eq. (134), they define `D_GMPC,PPT(ρ,σ)²` by optimising over PPT states
   instead of separable ones. With `σ = ρ` and one observable this is the relaxation of Remark (4). Replace
   "`partial transposition, with equality for two qubits; the relaxation of the whole $\Sep(\rho,\rho)$ in Remark~(4) was not found in their Sections~4--5, the parts read.`" by
   ```tex
   partial transposition, with equality for two qubits. The relaxation of the whole
   $\Sep(\rho,\rho)$ in Remark~(4) is theirs too: it is their $D_{\rm GMPC,PPT}(\rho,\sigma)^2$,
   introduced just before Observation~5, Eq.~(134), at $\sigma=\rho$ with one observable. Whether
   it equals $\FQ/4$ for $d\ge3$ was not found in their Sections~4--5.
   ```

2. **False: "(Tóth and Pitrik 2022, Eq. (81), has only the inequality)".** Their Example 5, Eqs. (113)–(116), also in
   Section 5, has the strict drop with numbers: for a qubit with `|r| = 1/2` and `H = σ_z ⊥ r`, `1 − √3/2 ≈ 0.1340` over
   all couplings against `1/4` over separable ones. That is Statement 2(d) at `s = 1/2`. Observation 9 with
   Eqs. (158)–(161) adds that all optimal couplings are entangled when `F_Q/4` exceeds the skew information. In the
   list "Not found in the sources read", replace "`an explicit entangled coupling below $\FQ/4$ as in Statement~2(d) (T\'oth and Pitrik 2022, Eq.~(81), has only the inequality);`" by
   ```tex
   the explicit vector $\Psi$ of Statement~2(d) with its value for every $s$ (the strict drop itself is
   in print: T\'oth and Pitrik 2022, Example~5, Eqs.~(113)--(116), have $1-\sqrt3/2$ over all couplings
   against $1/4$ over separable ones, which is Statement~2(d) at $s=\tfrac12$, and their
   Observation~9, Eqs.~(158)--(161), says that all optimal couplings are entangled when $\FQ/4$
   exceeds the skew information);
   ```
   and, in the same list, "`T\'oth and Pitrik 2022, Sections~4--5;`" by "`T\'oth and Pitrik 2022, Sections~4--5 and Section~7 up to Eq.~(161);`".

3. **The symmetric form is older than 2022.** Tóth and Petz (2013), which the node lists as read, has it in Eq. (67): four
   times the variance roof is `2 inf ⟨(A⊗1 − 1⊗A)²⟩` over symmetric separable states with marginal `ρ` (the roof is their
   Eq. (50)). Eqs. (69)–(71) are the symmetric PPT relaxations, and Table I tests them against `F_Q` for `d = 2, 3, 4`.
   After "`their Eq.~(63) is the same minimum over symmetric separable states`" insert
   ```tex
   , already in T\'oth and Petz (2013), Eq.~(67), for four times the roof of the variance (their
   Eq.~(50)), which Yu then identified with $\FQ$; their Eqs.~(69)--(71) and Table~I relax it to
   symmetric states that stay positive under partial transposition and find agreement with $\FQ$
   numerically for $d=2,3,4$
   ```

4. **Statement 2(b) is not called old where the reader meets it.** The boxed display, the head, and the paragraph after the
   proof ("and yet the least value of `K_A` is the same over the larger set") carry no credit. It comes only in the remark,
   some 200 source lines later. Three edits:
   - title: `\begin{statement}[2: separable couplings; (b) is T\'oth and Pitrik (2022), Observation~1]`
   - head, after "`T\'oth--Moroder--G\"uhne (2015), Observation~1, Eq.~(7)`": add "`; T\'oth--Pitrik (2022), Observation~1, Eq.~(64) (Statement~2(b); reproved here)`"
   - after "`at least as costly as the optimum.`": add "`This equality is T\'oth and Pitrik's (2022, Observation~1, Eq.~(64)), who call the minimum over couplings a quantum Wasserstein self-distance; the proof above is given to keep the node self-contained and because (c) needs it.`"

   Elsewhere, for the orchestrator: `nodes/nv-novelty.md`, table row `rf-fisher`, credits 2(b) only to the 2026 paper and
   still lists "the bosonic constant `t/(N−1)`" without its restriction to rank-deficient `ρ`. The `dag.md` row names the
   2022 paper without saying that the displayed minimum is its result. `summary/summary.tex` does not state 2(b).

5. **The lead reaches Statement 4 as well.** Step ⟨1⟩1 makes every qubit pair jointly real, so the quoted De Palma–Trevisan
   result plus the node's Example would give Statement 4 too. After "`real pair in every dimension, and it agrees with the value $1-\sqrt{1-s^2}$ of Statement~2(d).`" add
   ```tex
   Since a rotation makes every qubit pair jointly real (Statement~4, step $\langle1\rangle1$), it would
   also give Statement~4; the proof of Statement~4 here does not use it.
   ```

6. Statement 4, last sentence: "a factor that runs from `1/2` at the centre" describes the reciprocal. Replace
   "`divided by $1+2\sqrt{\det\rho}$, a factor that runs from $\tfrac12$ at the centre of the ball to $1$ on the sphere.`" by
   "`divided by $1+2\sqrt{\det\rho}$, which runs from $2$ at the centre of the ball to $1$ on the sphere.`"

7. Nits.
   - Steps ⟨1⟩4 and ⟨1⟩5 of Statement 4 lack the `\pf` that separates claim from justification.
   - "Checked numerically on 2000 random states" rests on a script in untracked `scratch/`; move it to `test/rf-fisher/`.
   - `check_rf-fisher.py` overwrites its tracked output on every run; the wave-5 script's `--write-runs` switch is better.
   - The classical spread `(a_z² + a_x²)(1 − |m|²)` is the `L = 1` case of Tóth and Pitrik (2026), Eq. (A3).

### The two standards

**Elementary:** met. Carathéodory's theorem, the partial transpose and the skew information are defined where used.

**From the Book:** the lower line of 3(b) has a better bound with a five-line proof, which also removes the need to re-read
(S67)–(S73). This is a suggestion for the advisor. It is my derivation, reviewed by nobody, and it is not a condition of
acceptance. For any permutation-invariant `Γ` with marginal `ρ`, bosonic or not,

`n(Γ) ≥ (1 − 1/N) F_Q(ρ,A)/4`.

Proof. Let `G = A_1 − (1/(N−1)) Σ_{i≥2} A_i`, so `Tr(ΓG) = 0`. Expanding,
`V := Tr(ΓG²) = (N/(N−1)) (Tr(ρA²) − Tr(A⊗A Γ^(2))) = (N/(N−1)) n(Γ)`. With the dictionary's `L`,
`F_Q = Tr(ρL²) = i Tr(ρ[A,L]) = i Tr(Γ[G,L_1])`, because the other terms of `G` commute with `L_1`. By Cauchy–Schwarz
`F_Q ≤ 2 sqrt(V) sqrt(Tr(ΓL_1²)) = 2 sqrt(V F_Q)`, so `F_Q ≤ 4V`. ∎

It needs no property of Fisher information under partial trace. The value of the bound is Tóth and Pitrik's (Eq. (6)).

### Checked

- **Statement 4, by hand, every step:** the reduction to `A = X`; `K_X = 2 − 2J_x²`; the `J_x` eigenvectors and the entries of
  `J_z`; `z² ≤ 2(1−q)u`, hence `(u−1)² ≤ 1 − |r|²`; monotonicity of `g`; the bound `z²/u_*`; attainment (`p_±`, norm, all three
  means); the trace identity for the skew information. No error.
- **Statements 1–3, by hand, every step,** with the cited statements of `rf-ratio`, `bo-lift` (1, 3), `bo-twobody` and
  `bo-gap` opened. They say what is used, including full mass on eigenrays, uniqueness for simple spectrum, `e(W) = 0`,
  labelled-tensor `t(K_2)`, and "some" replaceable by "every" witness.
- **Author's scripts, which round 1 could not run.** `check_rf-fisher.py`: 130 `[ok]`, output identical to
  `runs/rf-fisher/check_rf-fisher.txt` except the commit hash. `check_rf-fisher_w5.py`: all pass, identical except the commit
  hash and the command line. The first script overwrote its tracked output when I ran it. I restored the committed
  content, and `git status` shows `runs/rf-fisher/` unchanged.
- **Numbers in the Check paragraph against `runs/`, all agree:** `ω_*` value 0.124332376510 and weight 0.134; 0.17278 against
  0.29957; `λ_low` −0.147, −0.090, −0.063; 0.240, 0.305, …, 0.344 at `s = 0.8`; 0.0198 to 0.00047 at `s = 0.2`; PPT
  −0.9e-7 and −2.8e-7; `4.4e-9`.
- **My `check_r2.py`** (seed 424242; imports nothing from `src/` or `test/`; level minima by the dual in the field `W`, no SDP).
  Statement 4 on 12 random qubits: largest error 2.7e-15. Its attaining vector at 9 points, including the rim, the
  centre and `z = 0`: 3.3e-16. Statement 3(b), both lines and monotonicity, and the re-read `(1 − 1/N)F_Q/4`, at
  `N = 2, 3, 4, 5, 8`: hold. Statement 2: 60 random couplings, none below `F_Q/4`; `ω_*` for a double eigenvalue has value
  `F_Q/4` and antisymmetric weight 0.148.
- **That script prints one FAIL, and it is mine, not the node's.** In a nearly commuting case at `N = 8` the drop is about 6e-8,
  under my cutoff of 1e-7. `strict_r2.py` settles it in 40-digit arithmetic: a bosonic state with the exact marginal has
  `n(Γ) = 0.00175723397 < F_Q/4 = 0.00175728683`, so Statement 3(c) holds there.
- **The inequality above:** 200 random bosonic states of qubits and qutrits, largest ratio 0.776 (≤ 1 required).
- **Remark (1), numerical only** (`gap_r2.py`): `(N−1)(F_Q/4 − L_N)` for `N = 40, 80, 160` is 0.00042, 0.00041, 0.00041 at `s = 0.2`;
  0.0418, 0.0408, 0.0404 at `s = 0.6`; 0.199, 0.167, 0.163 at `s = 0.8`. It appears to level off at a positive value, which
  supports exact order `1/N` at these three states, `s = 0.2` included. At `s = 0.95` it is still falling at `N = 160`.
- The node compiles alone: no errors, undefined references or overfull boxes.

Commands: `nice -n 10 bin/light -- .venv/bin/python -B scratch/review-rf-fisher-r2/<script>.py`, outputs beside the scripts.

Not checked: arXiv:2605.03027 and De Palma–Trevisan (not in `refs/`); the qutrit PPT question, still open; Sections 6 and 8–10
of the 2022 paper, beyond a keyword search; the replacement texts above, which I have not compiled.
