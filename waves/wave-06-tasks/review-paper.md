# Task: review of the many-copy account `manycopy/paper.md` (CR 10), round 1 (Astra)

Read `waves/wave-06-tasks/_common.md` first and follow it (you are a reviewer: `reviews/REVIEWER.md`).
Then `waves/wave-06.md`, `waves/wave-06-tasks/paper.md` (what the author was asked for), `dag.md`
(section "Many copies as a lattice", row `sh-rates-2`: the truth about status), `rebit/summary.md`
(the reference register), and `CLAUDE.md` "The two standards".

**What to review.** `manycopy/paper.md` (author: Claude Opus 5.5), its built form
`print/out/manycopy-paper.pdf` (40 pages) and `print/out/artifacts/manycopy-paper.html`. The
account must be a faithful, comprehensive, self-contained statement of the accepted nodes
`nodes/mc-ladder.md`, `mc-meanfield.md`, `mc-bosons.md`, `mc-infinite.md`, `mc-renyi.md`,
`mc-fluct.md`, `nodes/sh-rates.tex` (node `sh-rates-2`) as they stand now, with their reviews
(`reviews/mc-*.md`, `reviews/sh-rates-2.md`) and `explore/two-qubit-cost/referee.md`.

**Check, statement by statement (27 statements):**
1. *Fidelity.* Each statement against its node: same hypotheses, same strength, same constants.
   A statement stronger than its node is a blocker. Pay special attention to the places the nodes
   were corrected in review: mean field with a prescribed mean needs mixtures of powers; the
   one-rung plane test (necessity is Pomeransky's, at a fixed state and block length); two-qubit
   additivity is a cited preprint "checked except for named steps", never proved here; the
   explicit violating state is conditional on Shou–Gorshkov; for formation "no downhill quadratic
   direction" holds for every fixed number of copies, the exclusion angle needs every factor stiff
   or square invertible in its active spaces, depends on the number of copies, nothing uniform is
   proved, and flat non-square-invertible optima are open; in the laboratory the product is a
   strict local minimum modulo its orbit at every finite order and unstable at `p = ∞`, binding
   above `p_T(d)` is proved, the onset at `p_T` is numerical and an infimum, `b₃ ≥ (2/3) b₂` is
   proved and equality a candidate, Wang's manuscripts are external and unverified; in infinite
   volume the almost-sure lower bound and what is open; for sources of boson blocks the exponent
   is for the infima and the Bell-product source names its eigenbasis.
2. *Proofs printed in the account* (the author names Theorems 2, 7, 11 and 25 as having
   structured proofs; others have "a short idea of the proof"): is each printed proof correct and
   complete as printed? Is every "idea of the proof" true and not passed off as a proof?
3. *Numbers.* Every number against its file in `runs/` (the author's
   `scratch/manycopy-paper/numbers.py` lists sources: check the list, then spot-check at least
   twenty numbers yourself, including every number in the two new figures
   `manycopy/figures/coin_rates.py`, `lab_binding.py`).
4. *What is known, what is ours, what is open* (the last section and its table): is each line at
   its true strength? Is anything called new that the nodes or their reviews attribute to prior
   work (Pomeransky; Audenaert–Braunstein; Vidal–Dür–Cirac; Christandl–Mitchison;
   Vollbrecht–Werner; Zhu–Chen–Hayashi; Gour–Friedland; Ruskai–Yard; Hayden–Horodecki–Terhal;
   Raggio–Werner)? Is anything missing that the nodes establish?
5. *The user's conjecture* ("Hastings' counterexample read as: the large-volume limit is not mean
   field") is quoted as the user's and stated at its true strength.
6. *The two standards.* Elementary and self-contained: list every notion used before it is
   defined. From the Book: where is the account longer or more technical than the mathematics
   needs; where does a section fail to open with the picture and the plain statement.
7. *The page.* Look at the PDF pages (render to PNG): anything broken, cut, overfull, a figure
   that misleads.

**Write** `reviews/manycopy-paper.md`: verdict (ACCEPT / FIX NEEDED / REJECT), then blockers (a
statement false or stronger than its node, with the place and the correct form), majors, minors;
for each finding the exact place and the change you propose, as literal replacement text where
you can. Then "Checked" (what, how). Your own code and pictures go to `scratch/review-manycopy-paper/`.

**You may write only:** `reviews/manycopy-paper.md`, `scratch/review-manycopy-paper/`. Do not
edit the paper. **When you stop:** reply in 5–10 lines: verdict, blockers, what you could not
check.
