# Design: the binding spec

This file says how every document, page, figure, film and sound of the convex-roofs project
looks and sounds. Every value lives in one place, `design/tokens/tokens.toml`. This file gives the
rules and the reasons; the token file gives the numbers. When the two disagree, the token file is
right and this file has a bug. `design/README.md` gives the commands for each medium, and
`design/research/SYNTHESIS.md` says which research each choice comes from.

**The direction in use is `journal`** (`active = "journal"`). The other two directions, `series` and
`layers`, are kept as built alternatives: every tool takes `direction=` or `--direction`. The choice
is argued in `design/specimens/COMPARISON.md`.

Contents: 1 Principles · 2 Anti-goals · 3 Palette · 4 Type · 5 Page shapes · 6 Mathematics and
proofs · 7 Figures · 8 Identity · 9 HTML · 10 Motion and video · 11 Sound · 12 Adding a document
type · 13 What was taken from where

## 1 Principles

1. **Shannon's own page, not a picture of it.** The journal page is the July 1948 BSTJ page measured
   from scans, with the same shape, measure, leading, running head and section style. It is set in
   faces that are free and alive today, not in imitations of old type.
2. **One meaning per mark.** Red marks what the reader must notice: a section number, the roof in a
   figure, the device's bridge, a hypothesis tag in `layers`. It is never decoration and never a
   body link. Each categorical hue means one series, in the same order everywhere.
3. **Restraint.** Black ink, white space and one red. The elegant periodicals of 1940–60 never put
   two saturated colours next to each other on an editorial page (periodicals.md, seen).
4. **The same thing looks the same in every medium.** A theorem label, a step tag, a figure label,
   a caption and a colour are drawn from the same token in print, on the web, in figures and in
   film.
5. **Readable first.** Measures of 60–75 characters, WCAG AA contrast or better (body text 7:1),
   figures labelled directly, captions on all video, nothing that moves after it has arrived, and
   no motion for viewers who ask for none.
6. **Everything is built by a script.** No hand-made output: if a file is in `design/specimens/`,
   a command in `design/README.md` made it.

## 2 Anti-goals

- **No pastiche.** No fake ageing, paper texture, coffee stains, halftone dots or typewriter
  jitter. No "found card" or other skeuomorphic object. The cream tone of the `series` and `layers`
  papers is a flat colour, not a texture.
- **No Shannon as decoration.** No bits, entropy symbols, channel diagrams or "information" in a
  layout unless something is actually being measured (Weaver: information "must not be confused at
  all with meaning", discourse.md).
- **No borrowed marks.** No Bell System bell, no "Touch-Tone" name, no NBC G–E–C chime, and no
  traced artwork of Bute, Pereira or Lustig Cohen. Their work informs proportion, colour and method
  only.
- **No branding noise.** No huge names, no tick marks as ornament, no drop shadows, no rounded
  cards, no gradients, no emoji.
- **No scratchy sounds.** Nothing harsh above 4 kHz and no noise bursts for builds (the owner's
  taste file). The only noise in the palette is the signature's opening second: band-limited
  noise below about 3.4 kHz that contracts into the chord. It is not a build cue, and it is
  the first thing to cut if a listening pass hears it as scratchy.

## 3 Palette

All values are in `[direction.<d>.color.light|dark]` and `[direction.<d>.data]`. Below are the
`journal` values.

| role | light | dark | use |
|---|---|---|---|
| paper | #fcfbf8 | #121110 | page ground; nearly white in print (the BSTJ scans are white) |
| paper_2 | #f3f1eb | #1c1b19 | table stripes, code ground |
| ink | #1b1a18 | #ece9e1 | text (contrast with paper ≥ 7:1, checked) |
| ink_2 | #4b4945 | #bcb8b0 | secondary text, axis labels (≥ 4.5:1, checked) |
| ink_3 | #7f7c76 | #8e8a83 | rules on figures, the QED square; never text below 18 px |
| rule | #cbc8c0 | #3d3b37 | hairlines |
| accent | #b0301f | #ee7a64 | the red pencil of the 1937 thesis; text use ≥ 4.5:1, checked |
| field | #0d0c0b | #060606 | the dark ground of the film title card (Bute's screen) |
| trace | #f2efe6 | #f2efe6 | the luminous line on the field |

**Data colours.** There are four categorical hues, in a fixed order: blue #2c64a0, red #b0301f,
green #00806a and ochre #9a6c00. Dark mode has its own four. There is a sequential blue ramp of
7 steps and a diverging blue–red ramp of 7 steps.

**Rules.**

- Never use more than four series. If there are more, fold them into "other" or use small
  multiples; `roofsfig.cat()` raises an error at a fifth.
- Every series is labelled directly, so colour is never the only cue.
- **Colour-vision check.** `design/check/palettes.py` applies the dataviz validator's rule. Under
  normal vision every pair is at least 0.08 apart in OKLab. Under protanopia and deuteranopia,
  adjacent slots are at least 0.06 apart. The check also prints the pairs that come close under
  each kind of colour blindness:
  - in `journal`, red (slot 2) and ochre (slot 4) are close under deuteranopia;
  - in `journal`, blue (slot 1) and green (slot 3) are close under tritanopia;
  - in `series`, more pairs are close.

  So when slots 2 and 4 (or 1 and 3) appear together, each must be labelled directly or drawn with
  a different marker.

## 4 Type

| role | free face (shipped, OFL/GUST) | stands for | house face (owner's, never copied) |
|---|---|---|---|
| text | New Computer Modern Book 10 | a Modern-class roman, chosen for its lineage (Computer Modern descends from Monotype Modern 8A). The BSTJ's own face is not named in any source we found | Baskerville 10 Pro |
| maths | NewCM Math Book | the text face's own maths italic (BSTJ 1948, seen) | stays NewCM Math |
| labels, figures, film | Libre Franklin | Bell Gothic and Franklin Gothic, the grotesques the printers and the Bell directory used | Whitney |
| code | NewCM Mono 10 | the typewriter of the memos | — |

The other directions use different faces:

- `series`: TeX Gyre Schola with Schola Math (standing for Century Schoolbook), League Spartan
  (standing for Futura) and Courier Prime. House: Graphik.
- `layers`: BaskervilleF, using its own letters for the maths over STIX Two Math, News Cycle and
  IBM Plex Mono. House: Berthold Baskerville.

**Scale (journal, pt).**

| role | size / leading |
|---|---|
| body | 10/12 |
| small, captions and tables | 9/11 |
| footnotes | 8/9.5 |
| micro | 7/8.5 |
| h2 | 11/13 |
| h1 | 14/17 |
| title | 18/22 |

There is one size step per level and no other sizes.

**Habits.**

- Small capitals are tracked 50/1000; running-head capitals are tracked 140/1000.
- Paragraphs are indented 1 em, with no space between them.
- Figures in tables are lining and tabular, set in the label face.
- The italic does all secondary work: theorem labels, defined terms (`term_style = italic`), the
  standfirst and the byline.

The house tier is opt-in (`\documentclass[house]{roofs}`). The class looks for each face on the
system with `\IfFontExistsTF` and falls back to the free face if it is missing. No proprietary file
is ever copied into the repo; `design/fonts-local/` is git-ignored for local copies. The `math-fonts`
project of the owner was read for orientation only and is not used.

## 5 Page shapes

| shape | size | margins (top, bottom, inner, outer) | measure | source |
|---|---|---|---|---|
| `journal` | 6 × 9 in | 0.98, 1.20, 0.62, 1.08 in | 4.30 in at 10/12, 41 lines | BSTJ 1948: measure, pitch and line count measured (July); trim and margins read from April scans, ±0.1 in (shannon.md §2.2) |
| `working` | A4 | 26, 32, 26, 64 mm; notes 44 mm | 120 mm | the journal measure scaled for 11-pt reading, with the outer column for notes |
| `letter` | 8.5 × 11 in | 1, 1.25, 1, 2.5 in | 5 in | as `working`, for US paper |
| `twocolumn` option (unfinished) | journal | as above | gutter 12 pt (one em); the working and letter pages keep their own gutters (7 mm, 0.3 in) | Proc. IRE, Phys. Rev. (periodicals.md, measured: 3–4.5 mm gutters). Titles and wide tables do not yet span both columns, so the dictionary overruns in it: not for use until fixed |

- **Running heads** are in italic letterspaced capitals. The verso carries the folio and the project
  name; the recto carries the short title and the folio, both at the outer corner. The first page has
  no head and a centred folio at the foot.
- **The title block** follows the BSTJ: a small masthead line (CR number, version, date), the title,
  and then the text. There is no large logo; the device appears only in the colophon.

## 6 Mathematics and proofs

- **Engine.** LuaLaTeX with `fontspec` and `unicode-math`, via the class `design/tex/roofs.cls`.
  Existing preambles work unchanged except for the `\documentclass` line and three lines the class
  replaces (`build_print.py:adopt` says exactly which). `nodes/macros.tex` is used as it is: the
  class redefines `\step`, `\pf`, `\hyp`, `\usehyp`, `\nodehead` and `\qedstep` after the preamble,
  with the same arguments.
- **Equations** are centred and numbered flush right in parentheses. The BSTJ did not number them,
  but the nodes cite equations by number, so we follow the IRE habit (shannon.md §For the design 4).
- **Statements.** "Theorem 2." has an italic label and roman text, as in the BSTJ (which used a
  colon, "Theorem 2:"; the full stop is the amsthm default and was kept). Remarks have an
  italic label. The QED mark is a small square in ink_3.
- **Lamport proofs.**
  - Each step begins on its own line with a hanging tag ⟨1⟩2 in the text roman. In `series` the
    tag is in the sans; in `layers` it is in the accent.
  - Each level is indented by `step_indent` (1.5 em); tags hang in `step_tag` (2.6 em).
  - "Proof:" is set in small capitals under its step.
  - Hypotheses H1, H2 have hanging tags. Where a hypothesis is used, `\usehyp` sets its tag in bold.
- **Node head.** The node id is in mono, followed by the title. Below them is a two-row table for
  status and dependencies, in small capitals and the small size.

## 7 Figures

The helper is `design/figures/roofsfig.py`. `rf.use(direction)` registers the package fonts, applies
the generated `roofs.mplstyle` and returns the tokens.

- **Widths come from the page, never guessed.**
  - `column`: the journal measure, 4.30 in.
  - `wide`: the measure plus the outer margin.
  - `half`: half a column.
  - `working` and `working-wide`: the A4 measure, and the measure plus the notes column.

  Figures are drawn at print size, so the 7 pt labels are 7 pt on paper.
- **Marks.**
  - Axis and tick lines are 0.45 pt in ink_3; data lines are 0.9 pt. There are no grids and no top
    or right spines.
  - Labels are in the sans. Powers of ten use the sans too (`rf.logticks`), not the maths face.
  - Maths in labels is in the text face's italic.
- **Labels, not legends.** Every series is named at its end or at a clear spot (`rf.label`), in
  its own hue. A legend box is allowed only when there are more than four series in small multiples.
- **Captions** are set in TeX (or HTML), not in the figure: "Fig. 3—…", with an em dash and a closing
  full stop, at the small size. A caption says what the marks are: for example, that the dots are
  medians, that the band is the range over runs, and how many runs there were. The caption is centred in `journal`; in `series` it is left-aligned in
  the sans.
- **Block diagrams** use the grammar of Shannon's Fig. 1 (`rf.block`, `rf.arrow`):
  - empty boxes with one uniform rule (1.6 × the axis rule);
  - small solid arrowheads and orthogonal arrows;
  - labels in small sans capitals outside the boxes;
  - no fill and no colour.

  The red is added only to mark the one thing the figure is about.
- **Examples.** `design/figures/redraw.py` redraws two figures of the session package from their
  data, in each direction: annealing recovery and formation fluctuations.

## 8 Identity

`design/identity/make.py` writes every identity file as plain SVG paths, so no font is needed to
show them.

- **The device** is a double-well curve in ink with its convex roof in red. Where the roof leaves
  the curve it is a straight bridge across the hump, so the device is a small picture of the
  project's subject. It is computed, not drawn.
- **The wordmark** is "Convex roofs":
  - in `journal`: New Computer Modern small capitals, tracked 140;
  - in `series`: League Spartan SemiBold, lowercase;
  - in `layers`: BaskervilleF italic.
- **The lockup** is the device to the left of the wordmark. The device is 1.6 cap-heights tall,
  with a gap of 0.6 cap-heights.
- **The favicon** is the device with heavier strokes, and it follows dark mode.
- **Use.** The lockup goes on the web header, the colophon and the film's end card. The device
  alone goes on the film's title card and the browser tab. It is never used larger than 3 cm in
  print, and never as a watermark.

## 9 HTML

The stylesheet is `design/web/roofs.css` and the build script is `design/web/build.py`. The
generated `tokens.css` supplies @font-face rules for the self-hosted WOFF2 files and all custom
properties.

- `roofs.css` uses only those variables, never a literal colour, size or face.
- **Maths** goes through pandoc `--math-method=mathml`, with the macros of `macros.tex` expanded,
  and is rendered by the browser in the maths face (`math { font-family: var(--font-math) }`).
- **Proof steps** become fenced divs with hanging tags (`design/web/tex2md.py`).
- **Light and dark.** The page follows the system setting, and a small button overrides it. There
  are no third-party requests: fonts, CSS and scripts are all local, and `build.py` checks this.
- **Templates** cover an article page, the contents index, a node page, the table-heavy `dag.md`
  page and a figure page.

## 10 Motion and video

Tokens are in `[base.motion]` and `[base.video]`.

| token | value | use |
|---|---|---|
| quick | 0.18 s | hover and focus changes |
| step | 0.32 s | a reveal on the web |
| build | 0.8 s | one element arriving in film |
| transition | 0.6 s | the paper wipe between scenes |
| hold | 2.4 s | the shortest time a finished frame stays still |

Elements arrive with `ease_out` = cubic-bezier(0.2, 0.7, 0.2, 1). Transitions use `ease_in_out`.

**Frame.**

- 1920 × 1080 at 30 fps is the master and the only ratio built so far. A square or upright film
  is laid out again at that size with the same safe areas, not cropped from the master.
- Action-safe is 93 % and title-safe is 90 % (EBU R95). Captions sit with their foot at 86 % of the
  height.

**Grammar** (`design/video/film.html`; `make_film.py` renders it):

- **Title card.** The device is traced on the dark field like an oscilloscope beam (Bute), the red
  bridge snaps in, then the name fades up.
- **Section card.** A numbered head in the direction's section style, on paper.
- **Builds.** One element per cue, each over `build`. Nothing moves after it has arrived.
- **Lower third.** A short red rule and two lines of sans, inside title-safe.
- **Transition.** A paper wipe with a red leading edge. There are no other transitions.
- **Captions.** Open captions are on all video, and the same text ships beside it as a WebVTT file.
  Each caption is tied to a cue event, so it moves with the timeline. Sounds are described in
  brackets. While a lower third is up, the caption moves beside it.
- **One timeline.** One cue list (`design/video/sample/cues.json`) drives the pictures, the sound
  placements and the captions, so they cannot drift apart.
- **Holds.** `make_film.py` refuses a timeline in which a finished frame is still for less than
  `hold` (2.4 s) before a cut.
- **Reduced motion.** On the web, `prefers-reduced-motion` turns every build into an instant change.
  A film cannot follow that setting, so each film also ships its review stills as a still sequence.

## 11 Sound

Everything is in `design/sound/`: `render.py` makes every file and `RECIPES.md` gives every number.
Nothing is sampled.

- **Pitch.** Every settled partial is a multiple of 120 Hz (the deliberate exceptions, such as
  detuned starts, glides, the bed's slow drift and the notify cue's 40 Hz sidebands, are listed in
  RECIPES.md). One documented c. 1956 dial tone was 600 Hz
  modulated by 120 Hz (sourced; a 133 Hz variant also existed, and the waveform and depth are not
  stated). Reading it as full-depth amplitude modulation, which is our interpretation, gives
  sidebands at 480 and 720 Hz. The settled chord 480 : 600 : 720 = 4 : 5 : 6 is that reading of the
  dial tone.
- **Gesture.** The one gesture of the family is the "lock": partials start slightly detuned and are
  brought into exact phase. This is the owner's "coming in phase".
- **Rhythm.** Time is counted on the teletype clock of 22 ms per unit (second-hand sources:
  Wikipedia and a 1983 radio article; no Teletype primary gives the number).
- **Contour.** Rising means opening and success; falling means closing and failure.
- **Files** (48 kHz, 24-bit):

| file | length | loudness | use |
|---|---|---|---|
| signature | 3.35 s | −16 LUFS | once per film or page |
| section | 0.86 s | −20 LUFS | a new section opens |
| end | 0.86 s | −20 LUFS | a section closes |
| transition | 0.56 s | −20 LUFS | a scene changes |
| ui-tap | 58 ms | −26 LUFS | the most frequent interface event |
| ui-confirm | 0.30 s | −23 LUFS | a confirmation; also each build in film |
| ui-error | 0.27 s | −23 LUFS | an error |
| ui-notify | 0.29 s | −24 LUFS | a notice |
| bed | 60 s loop | −24 LUFS | sits under narration; no noise; its partials drift slowly and cross zero together once a minute |

- **Loudness targets.**
  - A finished film is −16 LUFS integrated with true peak ≤ −1 dBTP (`audio.lufs_video`). The
    sample film is mixed to exactly this and measured.
  - The web uses −16 LUFS.
  - Interface cues are 6–10 dB below the signature.
- **Not used.** The NBC chimes and any Bell System sound or name.

## 12 Adding a document type

1. Choose a page shape. Use `journal` for a paper or anything read straight through, `working` for
   notes and reports. (`twocolumn` is unfinished; see §5.)
2. Start the file with `\documentclass[<shape>]{roofs}`. The class does not reflow mathematics.
   A document written for a wider page must have its displays broken in the source; `build_print.py`
   lists every line wider than the measure in `specimens/OVERFLOW.md` (the dictionary has five on the
   journal page, the widest 70 pt). Add `\shorttitle`, `\docnumber` (the next
   free CR number) and `\volumeline`. Build it with `design/bin/roofs-latex file.tex`.
3. If it needs a new environment, define it in the class from existing tokens: a label style from
   `theorem_label`, sizes from `type.*` and colours from the palette. Never add a literal value; if
   a value is missing, add a token to `tokens.toml`, run `build.py`, then use it.
4. For a web version, write or convert it to Markdown and run `design/web/build.py --md`.
5. Add the new type to `design/specimens/build_print.py` so that it is typeset in every direction,
   and check it against the consistency sheet.

## 13 What was taken from where

| choice | source (evidence) |
|---|---|
| 6 × 9 in page, 4.30 in measure, 10/12, 41 lines, text block toward the spine | BSTJ 1948 scans: measure and lines measured, trim and margins approximate (shannon.md) |
| italic letterspaced running heads, centred small-capital sections, "Fig. 1—" captions, italic theorem labels | BSTJ 1948, seen |
| numbered equations | Proc. IRE 1949 and AIEE 1938 printings of Shannon, seen |
| block-diagram grammar | Shannon's Fig. 1, seen |
| one red | the path marks of the 1937 thesis, seen |
| Modern-class text face (New Computer Modern) | BSTJ letterforms (seen); Computer Modern descends from Monotype Modern 8A (secondary, typefaces.md) |
| Franklin-class label face | Bell Gothic in the Bell directory (sourced); no free revival exists, so Libre Franklin |
| 12-pt gutter for two columns | Proc. IRE, Phys. Rev., JAP, RMP, measured (periodicals.md) |
| one accent on editorial pages | ten periodicals, seen (periodicals.md) |
| dark field and luminous trace in film | Mary Ellen Bute, *Abstronic* (1952) (artist-bute.md) |
| translucent planes, 5:4, earth and teal (`layers`) | I. Rice Pereira (artist-pereira.md) |
| series zones, three flat colours on cream (`series`) | Elaine Lustig Cohen, Meridian jackets (artist-lustig-cohen.md) |
| no Shannon as decoration | Weaver 1949; Oswald (discourse.md) |
| titles close to body size | Burtin's notes (discourse.md) |
| 120 Hz series | AT&T *Notes on Distance Dialing* 1956: 600 Hz modulated by 120 Hz (sourced; depth and waveform not stated) |
| 4:5:6 chord | our full-depth reading of that tone (inference) |
| teletype 22 ms | Wikipedia and a 1983 radio article (second-hand) (sound.md §2.2) |
| no G–E–C chime, no Bell names | registered marks (sound.md) |
