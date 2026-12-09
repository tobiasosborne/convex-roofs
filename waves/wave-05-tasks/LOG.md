# Dispatch log, wave 5

Task texts: the files in this folder (`_common.md` and one file per job). All delegates started
with T3 Code's `delegate_task`. Targets: Opus = `claudeAgent` `claude-opus-5-5` effort high; Astra =
`codex` `gpt-6.2-astra` xhigh; Neon = `antigravity` `gemini-4-neon` thought_level high; Muse = `muse`
`muse-wonder-full-1.0` high; Sonnet = `claudeAgent` `claude-sonnet-5-5`. At most two Opus, one Astra,
one Neon, one Muse running at once.

| Time (UTC) | Job | Task file | Target | Task id (suffix) | Outcome |
|---|---|---|---|---|---|
| 13:26 | finish an-equation (read-through, On the circle/sphere) | an-equation-fin.md | Opus | …9088efb3 | done 13:30; committed d1ab657; opening sentence was false ("bends up" → "bends down"), one gap in St. 3 ⟨1⟩2 closed; On the circle / On the sphere added; ready for review |
| 13:26 | revise bo-limits after attack | bo-limits-rev.md | Opus | …44049078 | done ≈13:50; committed 0220b11; 14 findings applied (S1 Hoeffding rewrite declined); F1 false sentence fixed, F2 wrong n=10 value fixed; threshold now min(r_A, r_B); new Statement 5 on the circle (≈4^n bosons, 2 bits per use), not yet attacked | review waits for Astra (Muse, Neon on hold) |
| 13:26 | author qb-moments (vital) | qb-moments.md | Astra | …09545d23 | done ≈13:41; committed e6f8a7f; quadratic and cubic matrices printed; exact through degree 3; centre quartic: four bosons give 0, roof in [5.11033e-4] (exact bounds), five bosons ≥ 5.11023e-4 (numerical); 10 tests | review waits: Muse, Neon on hold; Opus slots full |
| 13:32 | review an-equation r1 (vital) | review-an-equation-r1.md | Muse | …52b4a333 | done ≈13:45; **ACCEPT r1**, 0 blockers, 0 majors, 6 minors (applied by the orchestrator, compiles) |
| 13:32 | finish review bo-lastparticle-sharp r1 | review-bo-lastparticle-sharp-finish.md | Opus | …b854875b | done 13:43; **ACCEPT r1**, 0 blockers, 0 majors, 9 minors (to Astra); old review's "sweep unfinished" was wrong (it had finished) |
| 13:46 | author qb-formation (vital) | qb-formation.md | Astra | …6f7fb2aa | done ≈13:58; committed b9bb23e; every rank-two two-qubit state incl. double-root and all-product supports; 180 random states vs Wootters ≤ 2.6e-15 bits; lead 6 corrected (2×3: pure entropy still F(√q); failure is after mixing); Hill–Wootters fetched to refs/ | review waits for a reviewer |
| 13:46 | review qb-moments r1 (vital) | review-qb-moments-r1.md | Opus | …295dd630 | done 13:54; **ACCEPT r1**, 0 blockers, 0 majors, 5 minors + 5 nits (to Astra); all four matrices rebuilt (≤ 2e-15), roof recomputed another way, five-boson certificate rebuilt |
| 13:52 | finish bo-hbar, rf-width (On the circle; rf-width attack fixes) | finish-bo-hbar-rf-width.md | Opus | …ea7b739c | done ≈14:06; committed f4b0345; nothing false; bo-hbar F10 applied (constant not lowerable), F11 declined; rf-width all fixes, one suggestion declined (r²+1 rays, not proved); circle: cos²θ width 1−abs(m)², cos kθ widest on a regular 2k-gon | reviews wait for Astra / Muse / Neon |
| 13:57 | author qb-setup + qb-symmetry | qb-setup-symmetry.md | Opus | …8eadd5ad | done ≈14:11; committed 3786930; qb-setup 4 statements (incl. product points of a 2-dim support: none, one, two, all), qb-symmetry 7 statements (push to poles; roof covariance for every continuous cost; scaling law under the exact hypothesis; local filter as a push V → KV); checks vs rb-beyond closed form and Wootters | reviews wait (non-Opus reviewer) |
| 14:01 | review bo-limits r1 (vital) | review-bo-limits-r1.md | Astra | …f7075dc1 | done ≈14:10; **FIX NEEDED r1**: all five statements hold (incl. 4^n on the circle), no blockers; 3 majors (window bounds successful sequences wrongly; one boson with an unrestricted observable already estimates cost; circle check needs the tableau/projector link) | round 2 by Opus queued (Opus slots full) |
| 14:08 | review qb-formation r1 (vital) | review-qb-formation-r1.md | Opus | …0eb6ffa6 | done ≈14:17; **ACCEPT r1**, 0 blockers, 0 majors, 11 minors (to Astra); 3000 states vs Wootters ≤ 7e-15 with own code; lead-6 correction confirmed (Osborne Eq. (25); Flag shows his bound (27) strict) |
| 14:12 | review bo-hbar + rf-width r1 | review-bo-hbar-rf-width-r1.md | Astra | …8eacefdf | done ≈14:22; bo-hbar **FIX NEEDED** (blocker: St. 5(2) sharpness claim false, coefficient 9/16 → 5/16); rf-width **FIX NEEDED** (no blockers; majors: sampled extrema stated as continuum bounds, mixed cost gap exactly 1 vs grid 0.99996638; Sukhorukova–Ugon–Yost eqs. (5)–(6) sign error) | round 2 by Opus queued (bo-hbar-rf-width-r2.md) |
| 14:17 | bo-limits round 2 revision | bo-limits-r2.md | Opus | …8249326b | running |
| 14:21 | finish al-grid + bo-toeplitz | finish-al-grid-bo-toeplitz.md | Opus | …66e3e101 | running |
| 14:24 | review qb-setup + qb-symmetry r1 | review-qb-setup-symmetry-r1.md | Astra | …ad834bb0 | running |
