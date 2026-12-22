# Track `costs`: report

Orchestrator: Claude Opus 5.6. 2026-12-22, wound up at 18:20 on the user's order. A successor can start from "Next steps".

## State

| Node | Status | What it has |
|---|---|---|
| `bk-vertices` | **accepted** (Opus r1 ACCEPT, no blocker, no major; minors applied) | Discs in an oval, a vertex between two contacts, four in all, the entropy, sticks. Mostly known, credited. |
| `bk-twocosts` | draft. Sol r1 FIX NEEDED: no blocker, no statement false, four majors (presentation, credit, demo code). Repaired; the repairs have not been re-read | One, two, four continuous functions constant at once (real, complex, quaternionic). First proof: lowest eigenvector and Brouwer, after the proof found by track `lean-core`. Second proof: half-spaces of pure states have no small holes; it gives a general form for compact sets. Failure for one function more at every mixed state. `r` states for mean values (known in all three cases, by the reviewer). |
| `bk-rstates` | draft, **no reviewer has read it** | Goal 2, see below. |
| `bk-pairing` | draft, **no reviewer has read it** | Roof by random vectors, filters, partners and root fidelity, polar theorem, slope at full rank, flow. Missing: slope and Hamilton-Jacobi equation at singular `rho`, costs with a kink, a numerical check of 6(b). |

## The open question (goal 2): do `r` pure states suffice for two continuous functions?

Proofs are written in full in `nodes/bk-rstates.md`. They are the orchestrator's and unreviewed, so read "proof written", not "proved".

- One mean value and one continuous function: `r` states, for every rank `r`. (proof written)
- Equal weights and one continuous function: every number `N >= r` of states. (proof written) Kumar and Wolf (arXiv:2607.23066, Cor. 4) have this for `N` prime and say they do not know whether the restriction is needed.
- Two continuous functions: `r` states if `r` is a prime power; for every rank at most the least prime power `>= r`. (proof written; input Blagojević-Ziegler, arXiv:1202.5504, Thm 1.2, read)
- **Open: two continuous functions, exactly `r` states, `r = 6, 10, 12, ...`.** Neither proof nor counterexample. Seven states are enough for `r = 6`. Both methods stop there, for reasons given in the node.
- Known before: `r` prime (Kumar-Wolf, Thm 1), one function (Yamabe-Yujobo 1950).

## Next steps for a successor

1. Review `bk-rstates` with two readers, one of them not an Opus. Look first at: the removal of the odd part of the Fock space in the lemma, the degree 0, and the separation step in the proof of Statement 2.
2. Review `bk-pairing` (one reader). Settle the notation for root fidelity with `bk-steep`.
3. `bk-twocosts`: a short second round on the repaired passages: Statement 1 step 3 (matrix coordinates and volume), Statement 5 step 2 (Lipschitz approximation, probability estimate), the credits, `src/bk-twocosts/balanced.py`. Read the sources the reviewer names and we have not: He-Jiang-Zhu arXiv:2109.05405 Thm 1, Huang-Zhang Thm 2.1, Gutev 2018 Thm 3.1, Arnold Section 6.
4. `r = 6`: decide whether a map from the bases of `C^6` to the nonzero vectors of `W_6 + W_6` that commutes with permutations exists. If not, the answer is yes for `r = 6`. If it does, the question needs another idea.
5. The review of `bk-vertices` gives a proof of about five lines for steps 4 and 5 of Statement 1. Taking it would shorten the node; it is new text and needs a reader.
6. No page of this track has been put through the renderer (`bin/roofs-pdf nodes` writes outside the track's paths).

## For the library

M. C. Crabb, J. Jaworowski, "Theorems of Kakutani and Dyson revisited", J. Fixed Point Theory Appl. 5 (2009) 227-236, doi:10.1007/s11784-008-0099-9: **not obtained**, closed access. Its abstract announces "a complex analogue". Read it before `bk-rstates` is called anything but "not found in print". Also M. Atiyah, "The geometry of classical particles", Surveys Diff. Geom. 7 (2000) 1-15.

## Proposed text for files of the lead

`explore/book/BOOK.md`, "Two costs at once":
- Replace the proof by the first proof of `bk-twocosts`, Statement 1 (about ten lines), and keep the present one as a remark for compact sets.
- Under *Known*, replace the sentence "What we did not find in print is the proof above, the quaternionic case, and `r` states when `r` is not prime" by: "What we did not find in print is the proof above and the quaternionic case. For `r` a prime power that is not a prime, and for one expectation value and one continuous function at every `r`, a proof is written in `bk-rstates` and not yet reviewed."
- In the list of open questions: "Two continuous costs with exactly `r` pure states: open when `r` is not a prime power; the first case is `r = 6`, where seven are enough."

`dictionary.tex`: proposed entries stand at the end of `bk-vertices` (support function, oval) and of `bk-pairing`.

## Reviews and delegates

- `bk-vertices`: written by an Opus delegate, reviewed by a fresh Opus (`reviews/bk-vertices.md`).
- `bk-pairing`: written by an Opus delegate.
- `bk-twocosts`: written by the orchestrator, reviewer GPT-6.2 Sol. The reviewer worked from the version with the new first proof and rebuilt every step.
- Hypotheses H3, H4 of the reviewed version of `bk-vertices` are now H2, H3, as the reviewer asked for the old H2 to become a plain condition.
- The landing `9d17b8a` also carried an uncommitted change of the row `ln-urns` in `dag.md`, made by another track. It was landed as it stood.
- Scratch of this track: `scratch/bk-costs/` (`bases_r.py`, `atiyah.py`, `divs.py`, which checks the nesting of divs and the step references), `scratch/bk-costs-pairing/`, `scratch/bk-costs-vertices/`, `scratch/review-bk-twocosts/`, `scratch/review-bk-vertices/`. All untracked.
