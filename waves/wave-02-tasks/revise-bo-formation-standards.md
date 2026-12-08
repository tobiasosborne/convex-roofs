# Task: revise the accepted node `bo-formation` to meet the two standards — wave 2

(Same author as `revise-bo-lastparticle-standards.md`; do that one first, since this node uses its
Statement 1.)

`nodes/bo-formation.tex` was **accepted** (`reviews/bo-formation.md`); its mathematics is not in
question. Its standards reader: `reviews/bo-formation-standards.md` — **Standards: FIXES NEEDED**
(scripts in `scratch/review-bo-formation-standards/`). Act on it.

1. **Limit without the rate (B1, B2).** Prove lim L_N^S = E_F by fixing k, letting N → ∞ in the block
   bound (gap ≤ δ_k^S + terms → 0), then k → ∞; sup = lim because every L_N^S ≤ E_F. Fekete is then
   not needed for the headline; keep superadditivity only where it is still used (say where, or move
   it to a remark). The rate becomes a corollary with its proof unchanged. Use the reader's proposed
   statement (with d_A ≤ d_B by relabelling) after checking the one-line justification.
2. **Closing remark (B3, B4):** say exactly what the headline needs (operator inequality,
   one-condensate bound, last particle); present "gap ~ log N/N" as a numerical observation with the
   cases computed; compare honestly with the Husimi route, which gives O(√(log N/N)) at fixed ρ but
   is not uniform in the eigenvalues. **Check the reader's numbers** (0.520 vs 0.622 at N = 512 for
   ρ_{4/5}) yourself before quoting them, and do not state the Husimi bound as proved unless the node
   proves it.
3. **Opening (E1–E3, E14):** define the types (3), (2,1) for qubits in total-spin language; say why a
   type is worth log₂ f^λ bits before it is used; name L_3^S(Bell) = 1/6 as the theorem's smallest
   case with the three-line N = 3 calculation; the Bell yields per pair at N = 8, 128, 2048 (check
   them, and add the check to `test/bo-formation/`).
4. Fix the clash at line 66 (dictionary: `d_λ` is the sector dimension; use `f^λ` as the dictionary
   says, or add the right word); explain the duality step in the two-qubit check; apply the other
   line-level repairs where right; keep it lean; declined items in a closing "Changes after the
   standards reading" remark.
5. Do not weaken or change any statement's truth; keep every `\label`.

Accepted version: `git show HEAD:nodes/bo-formation.tex`. Write only `nodes/bo-formation.tex`,
`test/bo-formation/`, `scratch/bo-formation/`. Compile the node alone without warnings; compile
`nodes/main.tex` in a scratch copy with no undefined references. No commits.
