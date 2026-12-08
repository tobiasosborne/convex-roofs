# Book pass, wave 3: what changed in each node

Editor: Claude Opus 5.5 (fresh delegate). Every change below is a reordering, a new headline, a
rewording, or the rule-6 move of Check numbers into `runs/<id>/`. Unless an entry says
**content changed**, the set of claims in each statement is the same as at `HEAD` (63998a5 at the
start of this pass); a checker can diff each file against `git show HEAD:nodes/<id>.tex`.

Statements are numbered by order of appearance in the node (the node files do not number them).
Proof steps are written <level>number.

Rule 6, common to every node: the node's check script now ends with a `write_run(main)` block
(template `scratch/book-pass/run_block.py`) that echoes its console output and writes it to
`runs/<id>/check.txt` with a header: question, exact command, parameters and seeds,
`git rev-parse --short HEAD` (flagged when the script differs from that commit), time, Python and
library versions. No computation in any script was changed. Every script was rerun under
`bin/light` and every assertion passed.

Out of scope by the orchestrator's message (binding): rf-duality, bo-lift, bo-formation (and
bo-lastparticle) were not touched.

## fd-ensembles

- Statement 1, old headline "Ensembles as measurements", new headline "Ensembles are measurements
  on a purification". Old order: (a) bijection (q,P) <-> M by the boxed event identity
  (eq:fd-event); (b) measuring M^T on the partner of the standard purification gives label law q,
  event state ∫_B P dq / q(B), conditional state P(x) q-a.s.; (c) ray-law paragraph (eq:fd-ray).
  New order: (b) first, with the boxed identity as the description of what the measurement
  prepares; then (a) as "every labelled decomposition arises in this way from exactly one
  measurement"; then (c) unchanged. The claims (a), (b), (c) are word-for-word the same apart
  from the joining sentences; same hypotheses, same purification, same transpose basis.
- Proof of Statement 1: old step <1>3 (partner measurement computation) is now <1>1; old <1>1
  (rays lie in V a.s.) is now <1>2; old <1>2 (event matrix determines both descriptions, with
  sub-steps <2>1–<2>3 unchanged) is now <1>3. Internal reference in <2>1 updated
  (<1>1 -> <1>2). The new <1>1 adds the clause "once (eq:fd-event) holds (step <1>3)"; the QED
  names which steps give the preparation rule and which the bijections.
- Statements 2 and 3, their proofs, examples and the prior-work remark: unchanged.
- "Is this the natural form?": one opening sentence added saying the node leads with the
  operational picture.
- Rule 6: there was no Check paragraph; a short "Check (numerical)" paragraph is added before
  "Proposed dictionary entries", naming `runs/fd-ensembles/check.txt` and quoting only the
  tolerance (2e-12) and the largest discrepancy (3.1e-15). Script: module-level code wrapped in
  `main()`; docstring names the runs file.
- Statement numbers used by other nodes (Statement 1, 2, 3) are unchanged; sh-reference's
  pointer to the old headline is updated in sh-reference.

## rf-continuity

- Old: one statement "Continuity in the state and in the cost" = (a) continuity on the whole
  state space incl. rank drops; (b) the cost bound |R_f − R_g| ≤ ‖f−g‖∞ with equality of the sup;
  (c) under H3, |ΔR| ≤ K_f‖√σ−√ρ‖₂ ≤ K_f‖σ−ρ‖₁^{1/2}, every rank, no dimension factor; (d) the
  exponent 1/2 optimal for the trace norm, even for one 1-Lipschitz qubit cost. After it, an
  unnumbered paragraph: (e) |ΔR| ≤ K_f d_B(σ,ρ), by step <2>1 with the list (Uv_i), and the
  remark that in the example of step <1>6 both |ΔR| and d_B are of order √t.
- New: Statement 1 "The roof is Lipschitz in the Bures distance" = (e) as the boxed headline
  (moved up from the paragraph; same constant K_f, same hypothesis H3, "every rank, no dimension
  factor" as in (c)), then (a) and (b) verbatim, introduced by "Without H3". Statement 2
  "Corollary: trace norm" = (c) and (d) verbatim. The paragraph after them keeps only the √t
  sentence.
- Proof: level-1 steps <1>1–<1>6 keep their numbers. Inside <1>5: <2>1 unchanged; new <2>2
  "The roof changes by at most K_f d_B" carries the argument of the old paragraph for (e)
  (written out: list (Uv_i) for σ and (v_i) for ρ; v ↦ Uv maps the set of lists onto itself;
  minimise over U; U = I gives d_B ≤ ‖√σ−√ρ‖₂, which the dictionary already records from this
  node); old <2>2 (Powers–Størmer) is now <2>3. No external node cites these sub-steps.
- Prior-work remark: "estimate ... its sharp exponent" -> "estimates ... their sharp exponent".
- "Is this the natural form?": three sentences added at the start on why the Bures form leads.
- Rule 6: Check paragraph no longer \input's test/rf-continuity/rf-continuity-output.txt (file
  deleted: it duplicated numbers outside runs/); it names `runs/rf-continuity/check.txt` and
  quotes the three numbers it needs (max column ratio 0.316, max square-root ratio 0.996, boundary
  ratio 0.707106781187). The rerun output is identical to the deleted file.

## sy-count

- Order of blocks, old -> new (statement headlines; their text is unchanged unless noted):
  old: [H1–H3] S1 "Which weights" · [H4] S2 "The qubit chain" · "Two and three arrows" · remark
  "Which rays lie over a weight list?" · S3 "Corollary for three levels" · "Counting by successive
  block spectra" · S4 "The weight density for any spectrum" · S5 Gram class · DH paragraph · signed
  formula remark · S6 "Picking a ray" · "What the weight law gives" · S7 one recorded weight · …
  new: [H1–H3] new paragraph "The Gram matrix" · [H4] **S1 "The qubit chain"** (old S2) · "Two
  and three arrows" · remark (rays) · "Counting by successive block spectra" · **S2 "The weight
  density for any spectrum: the chain generalised"** (old S4; headline extended, statement text
  unchanged) · **S3 "Which weights"** (old S1) · **S4 "Corollary for three levels"** (old S3) ·
  S5–S7 and everything after unchanged and in the same order.
- New paragraph "The Gram matrix" (before H4): defines G (entries √(p_i p_j)<z_i|z_j>, diagonal =
  weights) and says that under H2 the random ensemble has G = U diag(s) U*, citing step <1>1 of
  "Which weights". This is the definition formerly first met inside that proof, moved forward
  because the qubit chain and the general law now precede it; no new claim.
- Qubit chain, proof step <1>1: "The weight criterion is the preceding statement" -> "is the
  statement ``Which weights'' below, whose proof does not use this one". Step <1>3 already cited
  the general proof by name ("below, which does not use the present statement"); unchanged.
  Hence no circularity: S2 and S3 are proved without S1.
- "Is this the natural form?": opening sentences added (qubit chain leads; the interlacing law is
  its first generalisation; majorisation is the support of that law).
- Rule 6: Check paragraph no longer quotes console lines; it names `runs/sy-count/check.txt` and
  quotes 559 / 246 / 3.19e-16 and the three largest discrepancies (2.71, 2.47, 2.40 SE), all in
  that file. The old paragraph's numbers 2.09 SE (two/three-label weights) and 1.69 SE (qutrit)
  are dropped, being in the file. Script: guard body moved to main(); rerun output agrees with
  every number the old paragraph quoted.

## bo-twobody

- Old order: S1 "Two-body error" (eq:bo-twobody-gap: 0 ≤ R_f − L_N^pol ≤ t(K₂)/(N−1) ≤
  √(r−1)/(N−1)·inf_W‖K₂ − ½dΓ(W)‖_op, with the definition of t, r = 1, the Z⊗Z attainment at
  even N, 1/N at odd N, open for r ≥ 3) · paragraph "The unconstrained estimate" (eq:bo-twobody-jwx)
  and its proof · "Proof at fixed density" (of S1) · S2 "Two particles with the prescribed one-body
  density" (eq:bo-twobody-marginal, ε_N = √(r−1)/(N−1), equivalence (a) ⇔ (b) ⇔ (b′), t-bound not
  equivalent, attainment by the balanced qubit at even N) · its proof · remarks.
- New order: **S1 = old S2**, headline "Two particles with the prescribed one-body density: a
  fixed-density de Finetti bound" · **S2 = old S1**, headline "Two-body error: the
  cost-dependent refinement" · one sentence "The proof of Statement 1 uses the energy bound of
  Statement 2 at W = 0, so Statement 2 is proved first." · unconstrained estimate and its proof
  (unchanged) · "Proof of Statement 2 at fixed density" (old "Proof at fixed density", unchanged)
  · "Proof of Statement 1" (old proof of S2, unchanged) · remarks.
- Wording inside S1 (old S2): (i) "where D_W = ½dΓ(W)|_{Sym²V}" added at its first use, since the
  definition used to come earlier (in the proof of old S1, step <1>1); (ii) "The sharper bound with
  t(K)" -> "… with t(K) of Statement 2". No claim changed.
- "Is this the natural form?": "A sharper presentation would lead with Statement 2 …" -> "The node
  therefore leads with Statement 1 …".
- **Cross-reference to fix (not my file):** `nodes/bo-lastparticle-sharp.tex` line 117 cites
  "bo-twobody, Statement~2" for the marginal bound; after this pass that is **Statement 1**.
- Rule 6: Check paragraph now names `runs/bo-twobody/check.txt` ("the numbers below are quoted
  from that file"); every number it quotes (1.67e-16, 1.414213562, 1.14e-4, 0.656401, 0.213861)
  is in the rerun file. Script: guard body moved to main().

## rf-flat

- No reordering: the node already runs witness -> contact set -> optimal laws, as the wave-2
  report's Book sentence wants. Statements 1 and 2 and their proofs: unchanged.
- **Any symmetric J: not stated** (it does not cost nothing). Checked by reading the proof with
  c(P_z) = |<z|J|z̄>|/‖z‖² for a complex symmetric J on C^d: for κ > 0, steps <1>2, <1>3, <2>1 go
  through word for word if ρ̃ is read as Jρ̄J† (R² = ττ† = √ρ Jρ̄J† √ρ; equals Jρ̄J only for real J
  such as Y⊗Y), with ≤ r rays instead of four. Not word for word: step <1>1 (c = 2|det Z| and the
  entropy F, hence the formation part); at κ = 0 the contact rays are {<z|J|z̄> = 0}, not product
  rays; step <2>2 uses the 4×4 matrix ½(1 1;1 −1)⊗(1 1;1 −1), which for rank r needs a real
  orthogonal matrix with equal-modulus entries of size ≥ r (pad with zero columns to a Sylvester
  size 2^k ≥ r; Uhlmann Props. 4.1–4.2).
- **"Is this the natural form?" remark corrected (not a statement):** the accepted sentence said
  "Statement 2 holds verbatim for … J any complex symmetric matrix …: only step <1>1 … is specific
  to two qubits". That is too strong for the reasons just listed (H4's ρ̃ = Jρ̄J, "at most four
  rays", product rays at κ = 0, the 4×4 mixing). It is replaced by the precise account above.
  Flagged for the checker: this changes a claim in a remark, not any statement.
- Rule 6: Check paragraph no longer quotes console lines; it names `runs/rf-flat/check.txt` and
  quotes "9 ensembles, ranks 1–4, largest witness difference 9.11e-15" and keeps the formation
  values 0.241244369, 0.092083355, 0.000000000 and the deviation 4.86e-15, all in that file.
  Script docstring names the runs file.

## sh-reference (.tex, and .md for rule 6 only)

- New leading statement, unnumbered, "The finite-block identity":
  E_F(ρ^{⊗n}) + J(Aⁿ|Rⁿ)_{ρ_AR^{⊗n}} = n S(ρ_A), under H1, J as in the dictionary. Tagged
  "[Cited, read locally: Koashi–Winter, Thm. 1, Eqs. (2)–(5)]". It is the note's Eq. (1)
  (`nodes/sh-reference.md`, "Statement", tagged [Cited, read locally] there), not a new claim of
  the .tex. Its proof (steps <1>1, <1>2, QED) is the note's own argument, section "What the
  classical correlation measures" (rank-one refinement lowers mean conditional entropy by
  concavity; rank-one reference measurements prepare exactly the pure ensembles by the event
  identity; so the minimum in J is E_F), written as Lamport steps; it cites Statement 1, step
  <1>1 of the same node for the event identity and finite attainment. The paragraph after it
  states the limit E_C = S(ρ_A) − C_cr^{R→A}, pointing to the note's Eq. (3) for its citations
  (the dictionary already records it).
- Statements "1." and "2." keep their numbers and text (the companion note links to them by
  number, so the new statement is deliberately unnumbered). Their proofs are unchanged.
- Header: dependency on fd-ensembles Statement 1 renamed to its new headline; Koashi–Winter
  Thm. 1, Eqs. (2)–(5) added.
- "Is this the natural form?": "A better arrangement would lead with the finite-block identity …,
  then give the sector formula …" -> "The node now leads with the finite-block identity …; a
  further step would give the sector formula of Statement 2 next …". Statements 1 and 2 were not
  swapped (numbers are cited by the note).
- Rule 6: the Check sentence (in the remark "Closest prior results and check") names
  `runs/sh-reference/check.txt`; quoted numbers 0.0000000000 / 0.5000000000 unchanged and in the
  file. In the note: the two "[Raw output]" links now point to `../runs/sh-reference/check.txt`
  (were `../scratch/sh-reference/check.txt`, untracked scratch), and one sentence after the
  reproduce command says the Results numbers are quoted from that file. The rerun output is
  byte-identical to the old scratch file. No other change to the note.

## fd-fock, bo-gap, bo-freebose, bo-schur, rf-ratio (rule 6 only; no reordering asked)

No statement, proof, headline or remark changed in these five nodes. Only the Check paragraph:

- **fd-fock** ("Exact check"): "Run `bin/light … check_fd_fock.py` from the repository root" ->
  the script (exact arithmetic) writes `runs/fd-fock/check.txt`; "every number below is in that
  file, except the operator T₂(g), which the script asserts exactly". All quoted numbers (ranks
  4, 9, 16, 36; c = 1/6, 1/30, 1/140, 1/90; 1/3; 2/5 + 2i/15; multipliers) are in the file.
  `pytest test/fd-fock` still passes (the write_run block runs only under `__main__`).
- **bo-gap**: headline "Check." -> "Check (exact)."; one sentence names `runs/bo-gap/check.txt`;
  "the minima were" -> "the minima there are"; the eleven minima are in the file.
- **bo-freebose**: "Run …" -> the script writes `runs/bo-freebose/check.txt`; "The script prints
  the values, sizes and tolerances when run" -> "The values, sizes and tolerances are in that file;
  in every row of both comparisons the trace-norm distance lies below the bound (eq:bfb-bound)"
  (true of every row of the file: trace norm ≤ 2TV ≤ bound).
- **bo-schur**: one sentence names `runs/bo-schur/check.txt` and says the paragraph's numbers are
  quoted from it (7, 25, 27, 5 / 64; 0.404285984077; δ₆ = log₂16/6 = 2/3; 6.021e-16 < 6.1e-16;
  6.106e-16 < 6.2e-16; 192 bounds).
- **rf-ratio**: one sentence names `runs/rf-ratio/check.txt` and says the numbers are quoted
  from it (2.135e-4, 2.762e-5, 8.590e-5; 9.087e-16, 8.882e-16, 2.665e-15; 6.102e-5, 3.508e-3;
  1.277e-15 in 10 cases).

Scripts: each guard body moved into `main()` where needed, `write_run(main)` appended, docstring
names the runs file. No computation changed; every rerun reproduced the numbers the nodes quoted.

## Not done (out of scope by the orchestrator's message): Book changes proposed for later

Read from `git show HEAD:nodes/<id>.tex`; both files are being revised for the two standards now,
so these should be applied on top of that revision.

- **rf-duality.** Split the first statement "Graph, witnesses and optimal laws". New Statement 1
  (the node's own content): optimal laws are exactly the laws of mean ρ carried by the contact
  set C(H) of some, equivalently every, optimal witness H (normalised, e(H) = 0, H on V = supp ρ);
  every optimal H has 0 ≤ M I_V − H ≤ (osc f/λ_min) I_V, sharp in every rank (the example
  f = max(0, 1 − Tr(QP)/λ_min)); an optimal ensemble with ≤ r² rays with independent projectors,
  and all r² needed for some cost at each r. New Statement 2, tagged cited (Carrijo–Cardoso–Avelar
  2021, p. 3 after Eq. (4); Uhlmann 2010, Prop. 3.5 for the graph hull): the graph hull and the
  duality R_f(ρ) = max{Tr(Hρ) : Tr(HP) ≤ f(P) on rays of V} = max_W{Tr Wρ + e(W)}, attained on V,
  with the ambient supremum possibly not attained (keep that hypothesis and the qubit example).
  The proofs stay in their present order (the contact criterion needs the duality), as in
  bo-twobody: "Statement 1 uses Statement 2, which is proved first". The qubit opening becomes the
  smallest case of Statement 1 (H = 2sZ − s²I, contact = the rim of the disk). Statement "Which
  feasible laws are extreme?" unchanged. Rule 6: the Check paragraph and
  test/rf-duality/rf-duality-output.txt (still tracked) -> runs/rf-duality/check.txt as done for
  rf-continuity here.
- **bo-lift.** Make the closing remark's two-line form the statement. With
  G_N(W) = H_N − dΓ(W)/N, whose condensate symbol is f − y_W:
  R_f(ρ) = max_W{Tr Wρ + min_z s_N(G_N(W))(z)} and L_N^pol(f;ρ) = max_W{Tr Wρ + λ_low(G_N(W))},
  both attained, "min over condensates" versus "min over all bosonic states"; and, because f is a
  polynomial (differentiable on the rays of V) so the optimal witness W* on V is unique up to
  multiples of I_V, the level is exact iff f − y_{W*} − e(W*) is the symbol of a positive operator
  at level N (eq:bo-lift-test), with the gap bound eq:bo-lift-gap. The present Statement 1 (the
  constrained search, condensate mixtures) becomes the first step / a lemma; the uniqueness keeps
  its hypothesis (false for f = |n_z| and for ambient witnesses: wave-2 report, false claim 6).
  bo-twobody cites "bo-lift, Statement 1 (the constrained search only)": its header would need
  the new number. Rule 6 for test/bo-lift as here.
