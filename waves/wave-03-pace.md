# Pace log, wave 3 (bin/quota-pace verdicts at each dispatch)

Rule (carried over from wave 2, decision of 09:23Z): a reading less than five minutes old counts as
the check for a dispatch; a new reading is taken only when the last is at least five minutes old.

| Time (UTC) | claude | codex | gemini | muse | dispatched |
|---|---|---|---|---|---|
| 11:03:25 (start) | go (91%/97.1%, +6.1; week resets 16:00Z) | go (38%/40.2%, +2.2) | hold (weekly 34%/30.6%, −3.8) | hold (weekly 22%/20.9%, −1.1) | batch 1 (13 Opus node authors, 2 Astra), 3 code authors, Book-pass editor, 2 symplectic explorers, overview writer, prior-work researcher (Opus) — all at once, by the brief |

**Decision (11:12Z).** Commit 1c9418f (wave 2, 11:09Z) dispatched Opus revisions of the accepted
nodes `rf-duality`, `bo-lift`, `bo-lastparticle` and `bo-formation` for the two standards. To avoid two
writers on one file, the Book-pass editor was steered off those four files (its scope is now the other
eleven accepted nodes), and Astra's `bo-lastparticle` sharpening writes its new statement to
`nodes/bo-lastparticle-sharp.tex`, to be merged into the node after wave 2's revision is committed.
The Book changes for `rf-duality` and `bo-lift` are applied after that, by a second short pass.

**Amendment 11:12Z (advisor, user's instruction).** Claude is exempt from the pace rule until the stop:
spend its week. Hard stop: no dispatch after 15:15Z, files by 15:30Z, cancel at 15:35Z, report and last
commit by 15:50Z. Codex, Gemini and Muse stay on the pace rule. The stop line was added to every common
task file (11:13Z); the 23 jobs of 11:09Z get it when next heard from, if still running.

**Advisor 11:20Z.** Design specimens (amendment item 5) withdrawn: never dispatched, nothing to cancel;
`design/`, `print/` and `bin/roofs-pdf` belong to the typesetting lead. Two committers share the checkout:
from now on every commit is by path (`git commit -m … -- <paths>`).
| 11:23:01 | go (95%/97.3%; exempt until 16:00Z) | go (38%/40.4%, +2.4) | hold (weekly 34%/30.8%) | go (weekly 22%/21.1%; T3 cache of 09:48Z) | symplectic explorer (Muse, one job at a time); attackers of an-equation, rf-width, al-grid, bo-hbar (Opus) |
| 11:40:40 | go (98%/97.4%; exempt) | go (39%/40.6%, +1.6) | hold (weekly 34%/31.0%) | go (weekly 22%/21.2%; cache 09:48Z) | Astra: review bo-limits r1; Muse: review al-grid r1 (one job); Opus: rf-width revision |

**Decision (11:44).** Claude went from 95% (11:23Z) to 98% (11:40Z) with about twenty Opus jobs, so its week will be spent well before the stop, and with it this orchestrator. The quota data show no sign of paid extra usage, but I cannot rule it out, so no new Opus job is started once a reading shows 100%. Since the attack → fix → review loop may then be cut short, reviews by Astra and Muse now start as soon as a draft exists, in parallel with its attacker (the reviewer is told to read the attack file if it appears). Vital nodes first.
