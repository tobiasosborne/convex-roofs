# Independent reviews and what was done about them

Every built part was criticised by a model that did not build it (one round, 2026-12-08). The full
critiques are in `scratch/design/reviews/` (untracked).

| part | built by | reviewed by |
|---|---|---|
| print class, figures, identity, film, tokens, the documents | Claude Opus 5.5 | GPT-6.2 Sol |
| web (CSS, templates, build, screenshots) | Claude Sonnet 5.5 | GPT-6 Luna |
| sound palette | Claude Sonnet 5.5 | GPT-6 Luna |
| research reports | Claude Sonnet 5.5 (six readers) | re-checked by the orchestrator where load-bearing |

## Print, figures, identity, film (Sol): would ship journal after three fixes

| finding | done |
|---|---|
| The node collection failed: a new node, `fd-ensembles`, was not staged | **Fixed.** `build_print.py` stages every `nodes/*.tex`; the specimens are rebuilt from one run |
| The dictionary showed "version 0"; the source says 1 | **Fixed.** The version line is read from the document's title |
| Wide displays overflow the 4.30 in measure (up to 70 pt) | **Not fixable in the class** (it does not reflow maths). Every overflow is now listed in `specimens/OVERFLOW.md`; DESIGN §12 says displays must be broken in the source |
| `twocolumn` overlays the title and overruns wide tables | **Not fixed.** Marked unfinished in DESIGN §5 and README |
| The new-film recipe stopped before rendering | **Fixed.** `make_film.py --page --cues --name`; `render.py` now reports page errors instead of timing out silently |
| The contrast check skipped `accent` (it looked for `accent_text`) and checked only on paper | **Fixed.** Every named role must exist; checked on paper and paper_2; a `field_mark` role was added for marks on the film's field (≥ 3:1, checked); figure labels are darkened to 4.5:1 |
| DESIGN overstated the face (Modern 8A) and the margins (measured) | **Fixed.** NewCM is a lineage choice; trim and margins are marked approximate, from April scans; "leans outward" corrected to "toward the spine" |
| Eames title and diagram palettes confused | **Fixed** in SYNTHESIS §2 |
| Film: a 1.1 s hold before a cut against the 2.4 s rule; captions not tied to cues; the soft caption track on by default | **Fixed.** The timeline was retimed (26 s), and `make_film.py` refuses holds under 2.4 s. Captions are tied to events. Captions are open; WebVTT ships beside the film, with no muxed track |
| The red wipe rule sat on the wrong edge in the first transition | **Fixed** |
| The annealing figure needs a caption saying what the marks are; the label overlaps | **Fixed.** The caption gives medians, range bands and four runs; distinct markers were added and labels moved |
| The film called the red segment the whole roof | **Fixed.** The lower third now says the roof follows *f* where it is convex and bridges the hump in red |
| The running head replaced `\shorttitle` with section titles; the grey "Proof:" label faded | **Fixed.** The short title persists; "Proof:" is now in ink_2 |
| Favicon softens at 16 px | **Fixed.** The ink stroke is heavier at favicon size |
| Film CSS and identity hold a few values outside the tokens | **Not fixed** (noted): canvas size, safe areas and wordmark tracking are duplicated in `film.html` and `identity/make.py` |
| Block-diagram arrows do not say what relation they mean | **Not fixed** (the specimen diagram is a layout example) |

## Web (Luna): would ship after one fix

| finding | done |
|---|---|
| On a phone, a display equation's full stop fell onto its own line | **Fixed.** `tex2md.py` moves trailing punctuation into displays and keeps inline maths with its punctuation; displays scroll in their own frame and never break |
| The node graph is long on a phone | Not changed (acceptable; a filter can come later) |
| The repeated colophon footer is heavy on small screens | Not changed |

## Sound (Luna): a strong draft; the spec text needed correcting

| finding | done |
|---|---|
| DESIGN called 480/600/720 Hz "the dial tone" and marked it sourced | **Fixed.** Only 600 × 120 Hz is sourced, and depth and waveform are unknown (a 133 Hz variant also exists). The 4:5:6 chord is our reading, marked as inference; 22 ms is marked second-hand |
| "Every partial on the 120 Hz series" is not true of detunes, glides, bed drift and the notify cue's sidebands | **Fixed.** The claim is now "settled" partials, with the exceptions listed in RECIPES and DESIGN |
| The signature was said to be centred after the lock, but its voices stayed panned | **Fixed in the sound.** The voices now draw to the centre as they lock; left and right then differ only by the room (9 %) |
| The signature's noise opening against "no scratchy sounds" | **Kept.** It is stated in DESIGN §2 as the first thing to cut if a listening pass hears it as scratchy |
| The bed may be too dark for "more sci-fi synth" | **Open.** Needs a listening pass. Nobody in this build could listen to any of the audio |
