# Task: exploration — what the symplectic view gives (wave 3)

You are an explorer in the research project in `/home/tobias/Projects/convex-roofs` (a shared
checkout; other agents write in it at the same time). Your output file is named at the end. Another
explorer works on the same question independently; do not read `explore/symplectic-2/` while you work.

**Read first:** `waves/wave-03.md`, section "Exploration: what the symplectic view gives" (the
question and the advisor's five leads; read it in full: it is your brief); `plan/drafts/BRIEF.md`
(the format: every claim tagged `[PROVED]` with the proof written out, `[NUMERICS]` with sizes,
seeds and script, `[CITED]` with the source read locally and its theorem number, or `[GUESS]`);
`NORTHSTAR.md`; `CLAUDE.md` ("The two standards"); `dictionary.tex` (the single database of
notation: use it, never redefine; propose new entries at the end); the accepted nodes
`nodes/bo-freebose.tex` (`Z_1` and why the Duistermaat–Heckman theorem only names it),
`nodes/sy-count.tex`, `nodes/fd-fock.tex`, `nodes/rf-duality.tex`, `nodes/fd-ensembles.tex`,
`nodes/bo-lift.tex`; `plan/plan.tex` §5 ("The Duistermaat–Heckman theorem");
`plan/drafts/astra-symplectic.md` and `explore/measures-on-cpn-2/` (unreviewed surveys) for leads.

**The question.** What is the strongest true statement about roofs, and about the entanglement of
formation, that needs the phase-space structure of the pure states? Is there a place where the
Duistermaat–Heckman theorem (in elementary terms: for the expectation values of the generators of a
group of unitaries, stationary phase is exact) does work that nothing simpler does? Work through
the advisor's five leads (Bogoliubov exactness and its converse; polynomial costs at positive
temperature via `p(∂_W) Z_1(W)`; local unitaries and the Harish-Chandra–Itzykson–Zuber integral;
other families of pure states — Slater determinants, product states — and whether the main line
holds for them with the same proofs; the warm-up as geometry without reweighting). Add your own if
better. A use that is forced is worth nothing: if none is natural, say so and why, and say what the
symplectic view does give. Be concrete: smallest cases (one qubit, two qubits, `k = 2` fermions in
`d = 4` modes), explicit formulas, numerical checks of every formula you state (scripts under
`scratch/symplectic-2-<name>/`, run with `bin/light -- /home/tobias/Projects/convex-roofs/.venv/bin/python ...`).
Define every notion from geometry in elementary terms where you use it (no jargon).

**End your file with a ranked list** of your two or three strongest statements (rank 1 = most
valuable and most likely true), each with its tag, what it would need to become a node, and an
explicit verdict on the Duistermaat–Heckman question: "does real work here" / "names a result
provable more simply" / "no use found", with the reason.

**Write only** your output file and `scratch/symplectic-2-<name>/` (and new folders under `refs/`
for sources you fetch; cite only what you read locally). No git commits, no `git add`. Never use
Claude Fable; Sonnet or Haiku subagents may fetch and read sources. No personal details in any
request to an outside service. **Reply** in 10–20 lines: the ranked list and the DH verdict.
