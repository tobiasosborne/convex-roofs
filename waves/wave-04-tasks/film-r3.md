# Task: film "The roof on a circle", round 3 (final): two changes (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/film-r2.md` (its standards and
limits hold), the round-2 critique `reviews/critic-film-r2.md` (Astra, **8/10, CHANGES**: all round-1 blockers resolved;
two new ones; its frames in `scratch/critic-film-r2/frames/`), and the film sources in `rebit/film/`. This is the last
round (CLAUDE.md rule 9): make exactly these changes, and nothing else.

1. **0:18.30**: during the blend, five weights are visible and total 2 while the caption says they add to 1. Hide the
   weight labels during the blend (or show only the weights of one mixture at a time), so that at every frame the
   visible weights are one mixture's and sum to 1. Add this to the frame-level check in `make.py` (visible weights sum to
   1 within rounding, in every frame where weights are shown).
2. **1:42.2**: the caption calls the roof a matrix. Replace it with "The least cost among these matrices is the roof."
   (or a sentence that is true and as short), and check its reading speed against your caption rule.
Re-render the master and the small copy, regenerate the affected stills, run the frame check (it must pass on every
frame), and look at the frames around both changes. Add "Critique r2: what changed" to `rebit/film/README.md`.

**You may write only:** `rebit/film/`, `print/out/rebit-film.mp4`, `print/out/rebit-film-small.mp4`,
`print/out/rebit-film.vtt`, `scratch/rebit-film/`. Render under `bin/light`. Time: about 30 minutes.
