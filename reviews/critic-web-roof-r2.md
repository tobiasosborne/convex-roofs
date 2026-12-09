# Critique: "The roof on a circle", round 2 (Muse)

**Score: 8/10.** Round 1 asked for one instrument, not four plates. That is now built.
Two narrow faults still block publication, because each misleads at a state a reader
will try first. I drove the built file in headless Chromium (desk and phone, light and
dark, all costs, centre to rim, drag, tap, keys, sliders, reset, theme); shots and
scripts are in `scratch/critic-web-roof/r2/`. No console errors, outside requests or
sideways scroll; page tests (9/9) and single-file rules 1–9 pass.

## Round-1 findings

1. Atoms linked, one unit — **resolved**: all angles are multiples of π, and hovering an
   atom lit it in plates 2–4, with a ring in plate 1.
2. Opens on the hardest case — **resolved**: it opens on cos²θ and a chord, costs run as
   a curriculum, and *m* has a ring handle.
3. *f* never drawn, plates 2–3 repeating — **resolved**: mixture and tiling share one
   disc, and plate 3 draws *f* with its plane, so plate 4 reads as that gap.
4. Orientation only in the footer — **resolved**: `z →`, `x ↑` sits on the disc and
   *m* = *z* + i*x* is defined in the opening paragraph.
5. Colour and hatching unexplained — **partly**: the caption now names the red piece and
   hatching is halved, but it says "grey polygon" for a second-paper fill, and dense
   chords still read as texture on phone.
6. Plate 1 unmeasurable, marks misleading — **resolved**: *f* rule with ends, mid-arc
   label, four seams, labelled floor, and reset by button, double-click and Home.
7. Phone use broken — **partly**: figures scroll (`pan-y`), tap and ring work and the
   sticky readout keeps the mixture, but the rival is hidden and plates run 2, 1, 3, 4.
8. Plate 4 notation and rescaling — **partly**: plain caption, scale locked per cost and
   shared with plate 3, and a rim message, but near-rim clipping is still silent in
   plate 3 (new finding 3).
9. "Least" never felt — **partly**: the eigenstate rival and its extra cost now appear,
   but the term is undefined, its diameter shows only on an unlabelled hover, and phone
   hides the line.
10. Rail exactness — **resolved**: three decimals with an exact rim form, zero tick and
    ends on sliders, and "your cost" with a way back.
11. Plain-words paragraph — **resolved**: it now says why a circle, what a mixture is in
    the lab, and defines *m* before use, in the voice of `rebit/summary.md`; *h*₂ is glossed.
12. House design — **partly**: ink underline for the chosen cost, theme-stable fills and
    the cost-change morph are in, but example notes still set words in `ink-3`, which
    DESIGN §3 reserves for marks.

## New findings, ranked

1. **The proof captions are false on a flat face with unused corners.** Where: plates
   3–4 for cos 4θ at *m* = 0 (and at 0.7 + 0.7i). The plane touches *f* at four corners
   and plate 4 is zero at four angles, but dots and angle labels mark only the solver's
   two (centre) or three atoms, while the captions say "exactly at the mixture's states"
   and "zero at the mixture's states". Why: the centre of the square is the first state
   a reader tries, and there the page misstates its own proof. Change: draw unused
   corners and zeros as hollow dots, and when corners exceed atoms caption them as
   "zero at the face's corners; filled dots are one cheapest mixture".
2. **A click or tap outside the disc jumps to a pure corner.** Where: plate 2's padding
   and label area, desk and phone (I clicked both figure corners; each set a pure *m*).
   Why: a tap meant to scroll or explore silently discards the state and suggests purity
   is the answer. Change: ignore disc clicks and taps whose radius exceeds 1; keep
   clamping only for a drag that began on the ring.
3. **Near the rim the strips clip and the weights contradict the words.** Where: e.g.
   cos 4θ at 0.95 + 0.31i. Plate 3's plane leaves the bottom with no note (plate 4 alone
   says "rises above this scale"), one atom prints weight 0.00 under "two pure states",
   and the ring hides inside the large rim dot. Change: add the same off-scale note to
   plate 3, print small weights as "<0.01", and offset the *m* label clear of the dot.
4. **The new links are undiscoverable, and small screens reorder the argument.** No text
   says to point at a dot or at the rival line, touch has no hover, the strips are not
   keyboard-focusable, and at 1080 px and below the plates appear as 2, 1, 3, 4. Change:
   one hint clause in plate 2's caption ("point at a dot to find it in every plate"),
   and either renumber by reading order or drop the numbers in the one-column layout.
5. **Degenerate custom costs break the labelling.** All sliders at zero give overlapping
   labels (0.82π, 0.83π), duplicate 0.00 ticks and "three pure states" when every mixture
   ties. Change: near-zero range should say "every mixture costs the same" with no atoms.
   The nine open sliders also crowd the first desk screen; close the disclosure by
   default. Polish, not blocks.

Blocking: fix finding 1 (hollow corners and truthful captions on flat faces) and finding 2 (ignore outside-disc clicks and taps); then ACCEPT without a further round.
