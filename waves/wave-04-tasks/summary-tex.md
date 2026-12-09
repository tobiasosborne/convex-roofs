# Task: bring `summary/summary.tex` up to date with `dag.md` (Neon)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `CLAUDE.md` rule 10 ("`summary/summary.tex` is updated
whenever a node changes status. It says plainly what is proved, what is numerical, what is open and what failed"),
`summary/summary.tex` (last updated in wave 2, commit e44d103), and `dag.md`, which alone is authoritative for status.

**Goal.** Every node whose status in `dag.md` changed since e44d103 (`git log -p e44d103..HEAD -- dag.md` shows them;
among them all twelve rebit nodes `rb-*`, now all **accepted**) appears in "Where things stand" in the file's own
register: one short paragraph per accepted node (id, author, reviewer and round, as `dag.md` says; what it proves, in
plain words, one or two sentences; what in it is numerical only; what failed or was corrected), grouped by wave. The
rebit nodes go under a heading "Wave 4: the rebit", led by two sentences saying what the rebit is (a qubit with real
amplitudes, states the disc, pure states the circle) and pointing to `rebit/summary.md` for the pictures. Update "What is
open" (rebit: degrees 4–5 on the sphere; the two gaps of `rb-table`; whatever the accepted nodes list as open). Take
each sentence from the node's own statement; claim nothing the node does not; nothing is "proved" unless its row says
accepted. No jargon beyond what the file already uses; every term the file did not define before gets a plain
definition the first time.

**Check:** a script `scratch/summary-tex/check.py` (run with `python3 -I`) that lists every node id in `dag.md` with
status accepted and confirms each appears in the file, and that no node is called accepted in the file unless `dag.md`
says so. Build: `bin/light -- latexmk -cd -pdf summary/summary.tex` (or `pdflatex` twice), no undefined references,
no overfull box over 2pt; look at every page of `summary/summary.pdf`.

**You may write only:** `summary/summary.tex`, `summary/summary.pdf` and its build files, `scratch/summary-tex/`.
Time: about 45 minutes. Reply in 5–10 lines: nodes added, open items added, check and build results, page count.
