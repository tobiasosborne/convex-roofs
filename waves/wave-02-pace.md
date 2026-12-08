# Pace log, wave 2 (bin/quota-pace verdicts at each dispatch)

| Time (UTC) | claude | codex | gemini | muse | dispatched |
|---|---|---|---|---|---|
| 09:10 (start) | go (88%/95.9%) | go (33%/39.1%) | hold (weekly 36%/29.5%, 5-h 48%) | hold (weekly 21%/19.7%) | — |
| 09:15 | go | go | hold | hold | batch 0 review (Opus), batch 1 authors ×5 (Astra) |
| 09:20 | go (88%/96.0%) | go (33%/39.2%) | hold (weekly 35%/29.6%, 5-h 48%) | hold | batch 2 authors ×5 (Astra); batch 2 started early, in parallel with batch 1, since codex was at +6.2 |
| 09:21 | go | go | hold | hold | fd-ensembles minor fixes (Astra). **Slip:** this run was 81 s after the 09:19:48 run (rule: at most every five minutes) |
| 09:22 | go (88%/96.1%) | go (34%/39.2%) | hold | hold | review fd-fock r1 (Opus). **Slip:** 88 s after the previous run. Next run not before 09:27:37 |

**Decision (09:23Z).** The two clauses of the pace rule (check before every dispatch; at most one check every five minutes) conflict when dispatches come less than five minutes apart. From now on a reading less than five minutes old counts as the check for a dispatch; a new reading is taken only when the last one is at least five minutes old.
| 09:23 | (reading of 09:22) | | | | review rf-duality + rf-continuity r1 (Opus) |
| 09:23:35 | go | go | hold | hold | review bo-lift + bo-gap r1 (Opus). **Slip:** run 58 s after the previous one, against the decision above. Next run not before 09:28:35 |
| 09:24 | (reading of 09:23:35) | | | | review bo-freebose r1 (Opus) |
| 09:27 | (reading of 09:23:35) | | | | review bo-schur r1 (Opus) |
| 09:27 | (reading of 09:23:35) | | | | review bo-twobody r1 (Opus) |
| 09:28:46 | go (89%/96.1%) | go (35%/39.3%, margin +4.3, falling ~2 points per 15 min with ten Astra jobs) | hold | hold | reviews rf-ratio+rf-flat, bo-lastparticle (Opus); author bo-formation (Astra). Decision: from now on minor editorial fixes after an ACCEPT are made by the orchestrator, to keep Codex for bo-formation and real revisions |
| 09:31–09:32 | (reading of 09:28:46) | | | | revise bo-freebose (Astra); review sy-count r1 (Opus) |
| 09:34:50 | go (88%/96.2%) | go (36%/39.3%, +3.3) | hold (weekly 35%/29.7%) | hold (weekly 21%/20.0%) | review sh-reference r1 (Opus) |
| 09:36 | (reading of 09:34:50) | | | | revise rf-duality + rf-continuity (Astra) |
| 09:37 | (reading of 09:34:50) | | | | review bo-formation r1 (Opus) |
| 09:40:50 | go (89%/96.2%) | go (37%/39.4%, +2.4) | hold (weekly 35%/29.8%) | **go** (weekly 21%/20.0%) | review bo-freebose r2 (Opus); standards reader fd-fock (Muse, one job at a time) |
| 09:44 | (reading of 09:40:50) | | | | review rf-duality + rf-continuity r2 (Opus) |
| 09:45:21 | go (89%/96.3%, +7.3) | go (37%/39.4%, +2.4) | hold (weekly 35%/29.8%; 5-h 47%) | go (weekly 21%/20.1%) | revise rf-flat + sy-count (Astra). **Slip:** run 4 min 31 s after the previous one. |
| 09:50:16 | go (90%/96.3%, +6.3) | go (37%/39.5%, +2.5) | hold (weekly 34%/29.9%; 5-h 47%) | **hold** (weekly 22%/20.1%, −1.9) | revise fd-fock for the standards; revise sh-reference note (both Astra). **Slip:** run 4 min 55 s after the previous one. |
| 09:56:24 | go (90%/96.4%, +6.4) | go (37%/39.5%, +2.5) | hold (weekly 34%/29.9%) | hold (weekly 22%/20.2%, −1.8) | review sh-reference note r2 (Opus) |
| 09:57 | (reading of 09:56:24) | | | | review rf-flat + sy-count r2 (Opus) |
| 09:58 | (reading of 09:56:24) | | | | check fd-fock standards revision (Opus) |
| 10:12:54 | go (90%/96.6%, +6.6) | go (38%/39.7%, +1.7) | hold (weekly 34%/30.1%) | hold (weekly 22%/20.4%, −1.6) | no dispatch; checking whether a standards reader (Gemini or Muse) can run for `bo-lift`. Muse is projected back to `go` around 11:15Z, Gemini around 15:00Z. |
| 10:34:52 | go (90%/96.8%, +6.8) | go (38%/39.9%, +1.9) | hold (weekly 34%/30.3%) | hold (weekly 22%/20.6%, −1.4) | no dispatch; all table nodes accepted; standards readers for rf-duality, bo-lift, bo-lastparticle, bo-formation wait for Muse (≈11:15Z) or Gemini (≈15:00Z) |
| 10:59:02 | go (91%/97.0%, +6.0) | go (38%/40.2%, +2.2) | hold (weekly 34%/30.5%) | hold (weekly 22%/20.8%, −1.2) | standards readers ×4 (rf-duality, bo-lift, bo-lastparticle, bo-formation), each a fresh Opus delegate that has not seen the node, by the advisor's amendment of 10:58Z (roster: Opus workers first) |
| 11:04:00 | (line cut off in my display) | go | hold | hold | none. **Slip:** run 4 min 58 s after 10:59:02, when the 10:59:02 reading still counted as the check; and I cut the claude line off the display, so I dispatch nothing on it. Next run not before 11:09:00 |
| 11:09:09 | go (92%/97.1%, +5.1) | go (38%/40.3%, +2.3) | hold (weekly 34%/30.6%) | hold (weekly 22%/20.9%, −1.1) | revise rf-duality + bo-lift; revise bo-lastparticle + bo-formation (two fresh Opus delegates, by the 10:58Z roster); all four standards readings returned FIXES NEEDED |
| 11:24 | (reading of 11:23:01 taken by the wave-3 orchestrator, `waves/wave-03-pace.md`: codex go 38%/40.4%, +2.4) | | | | check of the rf-duality + bo-lift standards revision (Astra, by the 10:58Z roster: a review of an Opus-written text goes to Astra) |
| 11:33 | go (98%/97.4%, −0.6; exempt by the advisor's 11:12Z amendment, see wave-03 pace log) | go (39%/40.5%, +1.5) | hold (weekly 34%/30.9%) | go (T3 cache of 09:48Z) | check of the bo-lastparticle + bo-formation standards revision (Astra) |

**Bug (09:38Z), repaired.** Several of my scripted edits of `dag.md` split rows on `|`, which also occurs inside formulas (`|R_f − R_g|`, `⟨z;N|M_N|z;N⟩`, `B^{⊗N}|_{Sym^N V}`); between 09:20Z and 09:38Z the rows fd-fock, rf-continuity, bo-freebose, bo-schur and bo-rate were garbled and six session rows truncated at the first such pipe since 2d42ef2. All were rebuilt from 64e0e50/2d42ef2; pipes inside code are now escaped (`\|`) and every edit goes through a line-anchored, pipe-safe script.

**Decision (09:58Z).** The standards rewrite of `fd-fock` (an accepted, vital node) adds a new proved lemma and reorders the proofs, so it is checked by an Opus reviewer before it replaces the accepted version; `nodes/fd-fock.tex` is not committed until then (the reviewer compares against `HEAD`).


**Note (11:24Z).** Wave 3 runs in the same checkout since 11:03Z (`waves/wave-03-pace.md`); a Book-pass editor is changing the eleven other accepted wave-2 nodes, and the advisor's rule of 11:20Z applies: every commit by path (`git commit -m … -- <paths>`). I commit only `rf-duality`, `bo-lift`, `bo-lastparticle`, `bo-formation` and wave-2 files. The citations of `rf-duality`'s renumbered statements in `rf-continuity`, `rf-flat`, `rf-ratio` and `bo-twobody` are listed in `waves/wave-02-tasks/citation-updates.md` for whoever holds those files.
