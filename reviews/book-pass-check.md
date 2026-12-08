Book pass: CONTENT UNCHANGED

## Unfinished

The mathematical comparison and all eleven reruns are complete. The pause interrupted the final rescan of the changing shared checkout for references in newly arriving drafts. The citation findings below cover commit 0653185 and the drafts inspected before the pause.

The verdict covers the accepted statements, including the accepted companion note. One mathematical claim in closing prose changed. The old rf-flat remark said that Statement 2 held verbatim for every complex symmetric J. The new remark correctly restricts which parts generalise. For J = I on two qubits, the product ray |00⟩ has generalised concurrence 1 and entanglement entropy 0, whereas F(1) = 1. For J = iI and that real pure state, Jρ̄J even gives −ρ. The positive expression requires Jρ̄J†. Uhlmann, *Roofs and Convexity*, Propositions 4.1–4.2, gives the general flat roof and the padded construction. [Local paper](../refs/uhlmann-2011-roofs-convexity-1108.3218/paper.pdf)

## Per node

- **fd-ensembles** — Statement 1 keeps the fixed reference support, labels, transpose basis and almost-sure qualification. Old steps 3, 1, 2 become 1, 2, 3. Step 1 computes the event matrix directly, step 2 proves support, and step 3 independently inverts the event identity. The forward pointer and the substep citing support are correct. The maximum check error rounds from 3.109 to 3.1 × 10⁻¹⁵.
- **rf-continuity** — The old Bures paragraph becomes Statement 1 and the trace-norm chain becomes Statement 2 with the same constant and sharp exponent. In ⟨2⟩2 the unitary maps the frame set onto itself, preserving the minimum for σ. The sum of squared column changes is exactly ‖√σ U − √ρ‖₂², so minimising over U proves the claim at all ranks. Powers–Størmer moves to ⟨2⟩3. All three quoted ratios match.
- **fd-fock** — Only the Check changes. The ranks, normalisations, adjoint pairing and trace multipliers reproduce exactly. The script separately asserts every entry of the displayed operator T₂(g).
- **bo-gap** — Only the Check changes. All eleven rational minima reproduce in order for N = 2 through 12.
- **bo-freebose** — Only the Check changes. Every one of the six qubit and three qutrit rows has trace-norm error below its stated bound.
- **sy-count** — The new statement order is old 2, 4, 1, 3, 5, 6, 7. The chain cites the independently proved interlacing law and majorisation criterion. All seven retain their hypotheses, normalisations and conclusions. The counts, maximum algebra error and three quoted statistical discrepancies reproduce.
- **bo-twobody** — Old Statements 2 and 1 become 1 and 2. The proofs retain their original order. Statement 2 supplies the W = 0 bound for the separation argument in Statement 1. The prescribed marginal, full trace norm, cost-dependent refinement and parity constants survive. All quoted check results match.
- **bo-schur** — Only the Check changes. The N = 6 weights and yield, nine exact block minima, 192 condensate bounds and rounded bounds on the numerical discrepancies agree with the run.
- **rf-ratio** — Only the Check changes. The three grid excesses, qutrit residuals, minimum sampled slacks and ten-case Fisher check agree with the run.
- **rf-flat** — Both statements and both proofs are identical. The closing remark corrects the false extension described above. At zero generalised concurrence the contact condition is vanishing of the quadratic form. A state of rank five already rules out four-ray decompositions. The two-qubit numerical results reproduce.
- **sh-reference** — The new leading identity is Eq. (1) of the accepted note. On the occupied reference, rank-one measurements realise every pure ensemble. Concavity lowers the mean entropy under refinement, and compactness with Carathéodory gives finite attainment in numbered Statement 1, ⟨1⟩1. This proves the claimed finite-block optimum without circularity. Koashi–Winter Theorem 1 gives Eq. (2), its two inequalities in (4)–(5), and the tensor-power equality explicitly after (5) in proving (3). The old numbered Statements 1 and 2 keep their targets. The Markdown changes concern run provenance only. All Results rows reproduce. [Local paper, p. 2](../refs/koashi-2004-monogamy-quant-ph-0310037/paper.pdf)

## Stale cross-references

- At commit 0653185, **nodes/al-grid.tex:5** names the retired rf-continuity title. Its near-singular-state estimate at **line 323** cites “Statement, Lipschitz case”. Both uses should point to Statement 2, “Corollary: trace norm”, which displays the square-root bound. The separate citation to proof step ⟨1⟩6 at line 309 remains correct.
- **nodes/an-equation.tex:6** also names the retired rf-continuity title. Its qualitative continuity claim is now in Statement 1.
- In the shared draft **nodes/nv-novelty.md**, the rf-flat correction paragraph (line 416 when inspected) still says the new remark extends Statement 2 to every complex symmetric J. It describes the old remark.
- Two draft references were already repaired when rechecked. The editor's reported **bo-lastparticle-sharp** citation to old bo-twobody Statement 2 now uses the stable equation label bo-twobody-marginal (new Statement 1). **bo-locc** initially cited fd-ensembles ⟨1⟩1 for support. Its latest inspected text cites Statement 1, whose support argument is now ⟨1⟩2.

## Minor issues

- The fd-ensembles closing sentence should keep “labelled” and “on the reference support” beside “exactly one measurement”. Splitting an outcome changes the measurement while preserving the unlabelled ray law.
- In the new sy-count introduction, choosing unit representatives gives a Gram matrix. Rephasing columns changes it by diagonal unitary conjugation, and a common unitary commuting with ρ preserves it. Statement 5 gives the precise equivalence. Naming the columns chosen by U avoids suggesting uniqueness of the ensemble from the matrix.
- The sh-reference proof is complete for the sum over outcomes in the note's definition of J. To make the dictionary's continuous-outcome convention explicit, take the effect density E with respect to the trace measure and split it pointwise into the outer products of the columns of √E. Conditional concavity then integrates, and the same finite ensemble attains the optimum.
- I ran the exact eleven scripts from 0653185 under bin/light in scratch/review-book-pass/rerun, using the repository virtual environment. Each exited zero. Every result body matches its committed runs/<id>/check.txt byte for byte. Commit and timestamp are execution metadata. The committed headers identify fc61104 with a modified script, so 0653185 is the reproducible revision. Independent checks of rotated frames, the symmetric-J counterexamples, split labels and the two-copy swap example are in scratch/review-book-pass/independent.txt.
