# Task: review round 2 of `bo-limits` (Astra) — wave 5, vital

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` and rule 9 of
`CLAUDE.md` (round 2 is final for an ordinary node; this node is vital, so a third round is possible
only if round 2 still finds a blocker).

You reviewed `nodes/bo-limits.tex` in round 1 (`reviews/bo-limits.md`: FIX NEEDED, three majors). The
Opus author revised it: `reviews/bo-limits-response.md`, section "Round 2" (all majors and minors
applied; the Hoeffding rewrite stays declined; Statement 5's step ⟨1⟩3 replaced by your proof through
`bo-schur`; a new script `test/bo-limits/weights_bo-limits.py` checks all 2032 weights one by one,
about 8 minutes; "On the sphere" now cites `qb-formation`). Diff: `git diff e0e6ab0 373aba9 -- nodes/bo-limits.tex`.

**Your job.** Check that each round-1 finding is resolved, and that the revision introduced nothing
false (the definition of `γ_*` and the bounds `2E_C ≤ γ_* ≤ log₂ r + 2 log₂ min(r_A, r_B)`; the
`E_C = 0` case; the one-boson remark as written; the fillings and Lemma III.1, Eq. (16) of
Christandl–König–Mitchison–Renner in `refs/`). Rerun `check_bo-limits.py` and `circle_bo-limits.py`
under `bin/light` (the 8-minute weights script only if you doubt it).

**Write**: append a section "Round 2" to `reviews/bo-limits.md` in the format of `reviews/REVIEWER.md`.
Verdict ACCEPT if only minor issues remain; otherwise FIX NEEDED only for a blocker (vital node).

**You may write only:** `reviews/bo-limits.md`, `scratch/review-bo-limits/`. Reply with the verdict
line and the titles of any blockers and major issues.
