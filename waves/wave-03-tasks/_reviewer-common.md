## Common rules for every reviewer in wave 3

Repository: `/home/tobias/Projects/convex-roofs` (a shared git checkout; other agents work in it).

**Read first:** `CLAUDE.md` (binding rules), `NORTHSTAR.md`, `dictionary.tex` (the single database
of notation), `reviews/REVIEWER.md` (your brief: what to check and the exact format of the review
file), the node's row in `dag.md`, the node file, its check script in `test/<id>/`, the nodes it
cites, and the cited theorems in their local copies in `refs/` (read them yourself).

**The standard.** A confident, plausible, wrong claim is the only real failure; your job is to
find one if it is there. Check every step and every constant. Try to break the main statement
numerically on small cases with your own script (`.venv/bin/python`, always under
`bin/light -- ...`), in `scratch/review-<id>/`. Run the author's check script and report its output.
Do not read `session/` or `plan/drafts/` before you have judged the node on its own.

**The two standards** (CLAUDE.md) are part of the review, not decoration: (1) Elementary and
self-contained for a reader who knows linear algebra, probability, basic quantum mechanics and
what a Fock space is — list every notion used without being defined on the spot or in
`dictionary.tex` (an undefined notion the argument needs is a major issue); jargon is a defect.
(2) From the Book: is this the natural statement and the shortest clean proof? Say concretely what
you would change. The node must end with a remark "Is this the natural form?".

**Write only** `reviews/<id>.md` (append a new section for a later round; never delete earlier
rounds) and scratch under `scratch/review-<id>/`. No edits to the node, no commits, no `git add`.

**Verdicts** (`reviews/REVIEWER.md`): Round 1: ACCEPT if only minor issues and nits remain; FIX
NEEDED if there are major issues or blockers; REJECT only if the approach is unsound beyond repair.
Round 2 is final for an ordinary node: ACCEPT or REJECT. A vital node gets a round 3 only if round 2
still finds a blocker; round 3 is final (ACCEPT or REJECT). ACCEPT means: every statement in the
node is true as stated and proved by the proof given, with only minor fixes left; you would stake
your name on it.

**Reply** with the verdict line and the titles of the blockers and major issues (and one line on
the two standards).
**Wave-3 additions.** A node may cite only accepted nodes (`dag.md`); a citation of a node that is
not accepted is a major issue. Numbers in a node's "Check" paragraph must come from a file in
`runs/<id>/` written by the check script (CLAUDE.md rule 6); run the script and compare. The node
must name the closest prior result, read locally. Never run `git add`, `git commit`, `git stash`,
`git checkout` or `git reset` (a shared checkout); compare with `git show HEAD:<path>` where needed.
Never use Claude Fable for anything. No personal details in any request to an outside service.

**Hard stop (advisor, 11:12Z).** Write your file by 15:30Z; if unfinished, save what you have with a first section "Unfinished" saying exactly what is missing. Nothing may run at or after 16:00Z.
