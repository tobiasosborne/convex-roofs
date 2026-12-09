# Task: revise `bo-limits` after its attack (wave 5, track A, vital)

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. The draft `nodes/bo-limits.tex` (an earlier Opus author's, statement C6:
`E_C(ρ) = lim_n (1/n) lim_N L_N^S(ρ^{⊗n})`, the fixed-`N` bound, the pure crossover, the
sufficient and necessary diagonals) was attacked in wave 3: `reviews/bo-limits-attack.md`, 14
findings, none against a main statement, one false sentence in a proof step. A round-1 review by
Astra was stopped before any verdict (`reviews/bo-limits.md`, ignore it).

1. Apply every finding of the attack, or decline it with a reason. Write the list (finding →
   applied / declined, one line each) to `reviews/bo-limits-response.md`.
2. Check the prior-work remarks against the local sources: Hayden–Horodecki–Terhal
   (`refs/hayden-2000-entanglement-cost-quant-ph-0008134`; the dag row `in-ecost` was corrected in
   wave 4: read it), and `nodes/nv-novelty.md` for what it says about this node.
3. Add a paragraph **"On the circle"**: what the statement becomes for the real states on
   span{00, 11}, citing `nodes/rb-formation.md` by statement number (it says what `in-ecost` gives
   for `E_C` there). Add "On the sphere" only if the qubit (rank-two states) says something the
   circle does not; otherwise one sentence saying so.
4. The file must compile in `nodes/main.tex` (do not commit the PDF). Remove any "Unfinished".

Read: `nodes/bo-limits.tex`, `reviews/bo-limits-attack.md`, `nodes/bo-formation.tex`,
`nodes/bo-lastparticle.tex`, `nodes/bo-schur.tex`, `nodes/rb-formation.md`, `dag.md` rows
`bo-limits`, `in-ecost`, `in-mh`, `reviews/REVIEWER.md`.

May write: `nodes/bo-limits.tex`, `reviews/bo-limits-response.md`, `runs/bo-limits/`,
`test/bo-limits/`, `scratch/bo-limits/`. Nothing else.

Aim for one to two hours. Reply as `_common.md` says.
