# Design: the binding spec

This file says how every document, page, figure, film and sound of the convex-roofs project
looks and sounds. Every value lives in one place, `design/tokens/tokens.toml`. This file gives the
rules and the reasons; the token file gives the numbers. When the two disagree, the token file is
right and this file has a bug. `design/README.md` gives the commands for each medium, and
`design/research/SYNTHESIS.md` says which research each choice comes from.

**In use since 2026-12-08: the direction `series`, without the coloured band** (`active =
"series"`). The owner chose `series` and disliked only the band of the field colour across the
head of the first page and of every web page, so the band is gone; everything else of `series`
stays: the cream paper, Schola text and Schola Math, League Spartan heads, the black identifier
box, the date line, the title flush left in League Spartan and the heavy rule under it. The field
colour stays in the tokens for the film's title card and for data, never as a bar on a page.

**One renderer.** Every document is HTML first, and its PDF is that same HTML paginated by
Paged.js in headless Chromium (`print/`, after the owner's PicoGPT.jl pipeline): pandoc Markdown
with TeX maths, Temml to MathML in Schola Math, the stylesheets of `print/styles/` generated from
the tokens. The LaTeX class `design/tex/roofs.cls` and its wrapper `design/bin/roofs-latex` are
**retired**: they are kept, unchanged and still with the old band in `series`, only until the switch
of `print/SWITCH.md`, and nothing new is built with them.

The other two directions, `journal` (Shannon's 1948 BSTJ page, the first recommendation) and
`layers` (Pereira's planes), are kept in the tokens as built alternatives. The comparison is in
`design/specimens/COMPARISON.md`.

Contents: 1 Principles · 2 Anti-goals · 3 Palette · 4 Type · 5 Page shapes · 6 Mathematics and
proofs · 7 Figures · 8 Identity and the head · 9 HTML and print · 10 Motion and video · 11 Sound ·
12 Adding a document type · 13 What was taken from where

## 1 Principles

1. **A designed series, not a picture of one.** The page is built like Elaine Lustig Cohen's
   Meridian series of 1955–61: fixed zones in the same place on every document (the masthead line
   with the identifier box, the title, the heavy rule, the text), few flat colours on warm paper, a
   geometric sans over a Century text face. It is set in free faces that are alive today, not in
   imitations of old type.
2. **One meaning per mark.** The vermilion accent marks what the reader must notice: a section
   number, the roof in a figure, the device's bridge, the current page on the web, an unresolved
   reference. It is never decoration and never a body link. Each categorical hue means one series,
   in the same order everywhere.
3. **Restraint.** Ink, cream paper and one accent on a page. The field blue does not appear on a
   page of text: no band, no tinted table head, no coloured status strip, no coloured callout. The
   head carries its weight by the black box, the bold title and the heavy rule.
4. **The same thing looks the same in every medium.** A theorem label, a step tag, a figure label,
   a caption and a colour are drawn from the same token in print, on the web, in figures and in
   film. The PDF and the web page are the same HTML under two stylesheets that share one file
   (`print/styles/doc.css`).
5. **Readable first.** Measures of 60–80 characters, WCAG AA contrast or better (body text 7:1),
   figures labelled directly, captions on all video, nothing that moves after it has arrived, and
   no motion for viewers who ask for none.
6. **Everything is built by a script.** No hand-made output: every PDF, PNG and page comes from a
   command in `design/README.md` or `print/`.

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
  cards, no gradients, no emoji, and no coloured band or bar across a page (removed from `series`
  on 2026-12-08).
- **No scratchy sounds.** Nothing harsh above 4 kHz and no noise bursts for builds (the owner's
  taste file). The only noise in the palette is the signature's opening second: band-limited
  noise below about 3.4 kHz that contracts into the chord. It is not a build cue, and it is
  the first thing to cut if a listening pass hears it as scratchy.

## 3 Palette

All values are in `[direction.<d>.color.light|dark]` and `[direction.<d>.data]`. Below are the
`series` values, sampled from the Meridian scans (artist-lustig-cohen.md §7) and checked by
`build.py` for contrast.

| role | light | dark | use |
|---|---|---|---|
| paper | #fbf5eb | #14161c | page ground: the cream of the scans, a flat colour, printed (`paper_tone = true`) |
| paper_2 | #f2e9da | #1d2029 | a second paper, kept for a code ground; no page of text uses it today |
| ink | #161514 | #f1ebe0 | text, the identifier box, the heavy rule (16.8:1 and 15.2:1) |
| ink_2 | #45423d | #c3bcb0 | secondary text: date line, node id, small-caps labels (9.2:1, 9.6:1) |
| ink_3 | #7a756c | #938c81 | lines and marks only: the QED square, list dashes, link underlines; never words |
| rule | #cfc6b6 | #3b3d46 | hairlines: node-head table, contents rows |
| accent | #b7401c | #f07a52 | vermilion: section numbers, the current page, the roof in figures (5.1:1, 6.6:1) |
| field | #194898 | #2c5cb0 | the Meridian ultramarine: the film's title card and the data ramps only |
| field_mark | #eba63c | #f5c56a | the one mark on the field (film) |

In dark mode the identifier box inverts with everything else: a cream box with dark figures.

**Data colours.** Four categorical hues in a fixed order: blue #2f62b3, vermilion #d1502b, violet
#6c4aa6 and ochre #a67a00 (dark mode has its own four). A sequential blue ramp of 7 steps and a
diverging blue–vermilion ramp of 7 steps.

**Rules.**

- Never use more than four series. If there are more, fold them into "other" or use small
  multiples; `roofsfig.cat()` raises an error at a fifth.
- Every series is labelled directly, so colour is never the only cue.
- **Colour-vision check.** `design/check/palettes.py` applies the dataviz validator's rule. Under
  normal vision every pair is at least 0.08 apart in OKLab; under protanopia and deuteranopia,
  adjacent slots are at least 0.06 apart. In `series` several pairs come close under colour
  blindness (the check prints them), so series that appear together are labelled directly or
  drawn with different markers.

## 4 Type

| role | free face (shipped, OFL/GUST) | stands for | house face (owner's, never copied) |
|---|---|---|---|
| text | TeX Gyre Schola | Century Schoolbook, the American textbook face of the period, and the only free Century with real maths | — |
| maths | TeX Gyre Schola Math | the text face's own maths | — |
| heads, labels, figures, film | League Spartan | Futura and ATF Spartan (1939), the geometric sans of the Meridian jackets | Graphik |
| code | Courier Prime | the IBM Courier of the typed memos (1955–56) | — |

**Scale (`series`, pt).**

| role | size / leading |
|---|---|
| body | 9.5/13 |
| small: tables, node-head table, step tags, check paragraphs | 8.5/11.5 |
| footnotes, masthead line | 7.5/9.5 |
| micro: running heads | 6.5/8 |
| h2 (section heads) | 11/14 |
| h1 (node titles) | 16/19 |
| title | 30/32 |

On the web the same ratios scale from a body of 17 px with a leading of 1.55.

**Habits.**

- Paragraphs are separated by half a line and not indented (`parskip`, `parindent = 0`).
- Small capitals are Schola's real ones (`smcp`), tracked 60/1000; spaced capitals of the sans
  (running heads, the project name, the status) are tracked 160/1000. League Spartan has no small
  capitals, and none are faked (`font-synthesis: none`).
- Statement labels are in the sans, bold ("**Statement.**"); defined terms in the sans; remarks
  keep an italic label.
- Every font stack falls back to the package's own faces first (Schola, then Schola Math) before a
  generic family, so a glyph the sans lacks (⟨ ⟩ in the step tags) comes from Schola Math, never
  from a system font.
- Figures in tables are lining and tabular.

The `journal` and `layers` faces (New Computer Modern with Libre Franklin; BaskervilleF with News
Cycle) stay in the tokens for those directions.

## 5 Page shapes

| shape | size | margins (top, bottom, inner, outer) | measure, lines | used for |
|---|---|---|---|---|
| `journal` | 6 × 9 in, two-sided | 0.9, 1.05, 0.62, 1.08 in | 4.30 in at 9.5/13, 39 lines | the dictionary and the node collection |
| `working` | A4, one-sided | 28, 30, 62, 22 mm | 126 mm at 9.5/13, 52 lines | the summary, the plan, the overview, reports |
| `letter` | 8.5 × 11 in | 1.1, 1.2, 2.45, 0.9 in | 5.15 in | US paper, by request |

- The journal measure is the BSTJ's 4.30 in (shannon.md §2.2), kept from the first direction.
- The working page keeps the wide left margin of the series: a fixed empty zone, as on the
  Meridian jackets, and the room into which a wide display may run (§6).
- **Running heads** (drawn by `print/paginate.js`): the sans in spaced capitals at the micro size,
  ink_2; the project on the verso, the short title or the node id on the recto, the folio at the
  outer corner. No rule under the head. The first page has no head and a centred folio at the foot.

## 6 Mathematics and proofs

- **Engine.** TeX maths in the Markdown source, Temml to MathML (`annotate: true`, so the TeX
  travels with each formula), rendered by Chromium in Schola Math
  (`math { font-family: var(--font-math) }`). The macros live in one table, `print/macros.js`.
- **Inline formulae** borrow a little leading (`html.inline_math_borrow`), as TeX's
  `\lineskiplimit` lets scripts touch, so a line with a subscript does not open its line space. An
  inline formula and the punctuation after it never part at a line end (`.math-punct`).
- **Equations** are centred on the measure and numbered flush right in parentheses in the text
  face: "(3)". The nodes cite equations by number (the IRE habit, shannon.md §For the design 4).
- **Wide displays** (the advisor's ruling, 2026-12-09). A display wider than the measure extends
  into the outer margin (the left of a verso and the right of a recto on the journal page; the
  wide left margin of the working page), up to 0.25 in from the trimmed edge. If it still does not
  fit, it is set smaller, to no less than 85 % of its size, and the build report gets a line naming
  its source line, page and size; this is not a warning. A display that would need less than 85 %
  fails the build, which names its source line: the source gets a line break. `print/paginate.js`
  applies the rule, `print/build.mjs` reports it, `print/styles/print.css` §D only lets an extended
  display out of its box. On the web a display wider than the screen scrolls sideways inside its
  own box, its number with it; the page never does.
- **Numbers of multi-line displays** (`align`, `gather`) sit flush right like the others; Temml
  puts them in a column of the formula, and `print/render/eqtags.js` spreads that column to the
  measure (Chromium ignores the table width Temml asks for).
- **Statements.** "**Statement** (title). …" with the label in the sans, bold, and roman text.
  Remarks have an italic label. The QED mark is a small square in ink_3, flush right under the
  proof.
- **Lamport proofs.**
  - Each step begins on its own line with a hanging tag ⟨1⟩2. in the sans at the small size.
  - Each level is indented by `step_indent` (1.4 em); tags hang in `step_tag` (3.1 em).
  - "Proof:" is set in small capitals in ink_2 under its step.
  - A Q.E.D. step sets its tag ⟨1⟩qed. on its own line, "Proof:" below it.
  - Hypotheses H1, H2 have hanging bold tags. Where a hypothesis is used, its tag is bold.
- **Node head.** The node id in mono (ink_2), the title in League Spartan Bold at the h1 size, then
  a two-row table between hairlines: STATUS and DEPENDS ON in small capitals, the status itself in
  spaced capitals of the sans. Ink on paper: no coloured strip, whatever the status.

## 7 Figures

The helper is `design/figures/roofsfig.py`. `rf.use(direction)` registers the package fonts, applies
the generated `roofs.mplstyle` and returns the tokens.

- **Widths come from the page, never guessed.** `column`: the journal measure, 4.30 in; `wide`:
  the measure plus the outer margin; `half`; `working` and `working-wide`: the A4 measure, and the
  measure plus the left margin. Figures are drawn at print size, so the 7.5 pt labels are 7.5 pt on
  paper.
- **Marks (`series`).** Axis and tick lines are 0.6 pt in ink_3; data lines are 1.4 pt. No grids and
  no top or right spines. The plot area is filled with the paper colour (`fill_paper`), so a figure
  sits on the cream page without a white box. Labels are in League Spartan; powers of ten use the
  sans too (`rf.logticks`); maths in labels is in the text face's italic.
- **Labels, not legends.** Every series is named at its end or at a clear spot (`rf.label`), in its
  own hue. A legend box is allowed only when there are more than four series in small multiples.
- **Captions** are set in the HTML, not in the figure: "**Fig. 3**  …", under the picture,
  left-aligned in the sans at the small size (the label bold, in ink; the words in ink_2), saying
  what the marks are (that the dots are medians, that the band is the range over runs, how many
  runs). Figures are numbered in document order and cited as "Fig. 3" (`@fig-name`).
- **In the documents** a figure is an SVG file written by a script (`print/FORMAT.md`, "Figures"),
  inlined into the HTML, so the same picture is in the PDF, on the web page and in the single-file
  page. It is shown at its drawn width or the measure, whichever is less, unless the source asks
  for a width (`width=60%`, `width=3in`: the same in print and on the web; the caption keeps at
  least 24 em) or `width=wide`, which in print lets it into the outer margin as a wide display
  (§6), its caption keeping the measure. In print a figure that would open a page after a hole
  floats: the text that follows moves ahead of it. Its colours must be the
  palette's (the renderer turns each into the matching custom property, so the figure follows dark
  mode, and refuses any other colour); its text stays text, in the house faces.
- **Block diagrams** use the grammar of Shannon's Fig. 1 (`rf.block`, `rf.arrow`): empty boxes with
  one uniform rule, small solid arrowheads, orthogonal arrows, labels in small sans capitals outside
  the boxes, no fill and no colour; the accent marks only the one thing the figure is about.
- **Examples.** `design/figures/redraw.py` redraws two figures of the session package from their
  data, in each direction.

## 8 Identity and the head

`design/identity/make.py` writes every identity file as plain SVG paths, so no font is needed to
show them.

- **The device** is a double-well curve in ink with its convex roof in the accent: where the roof
  leaves the curve it is a straight bridge across the hump. It is computed, not drawn.
- **The wordmark** in `series` is "convex roofs" in League Spartan SemiBold, lowercase (`journal`:
  New Computer Modern small capitals; `layers`: BaskervilleF italic).
- **The lockup** is the device to the left of the wordmark (1.6 cap-heights tall, gap 0.6).
  The favicon is the device with heavier strokes, and follows dark mode.
- **The head of a document** (first page in print, top of the page on the web), on plain paper,
  in zones that never move (tokens `[direction.series.head]`):
  1. the masthead line, standing on an ink rule of 0.6 pt across the measure: the **black
     identifier box** (CR 3) at the left edge, League Spartan Bold in paper colour on ink; then
     the project in spaced capitals; then the **date line** in ink_2;
  2. 2.6 lines of space;
  3. the **title flush left in League Spartan Bold**, 30/32 pt, set a little tight; the subtitle in
     League Spartan Medium, ink_2;
  4. the **heavy rule**, 2.4 pt of ink across the measure, then 1.6 lines to the text.

  The heavier rule (it was 0.8 pt under the band) and the box carry the weight that the band
  carried. In dark mode the box and the rules are cream on the dark paper.
- **The web head** (`print/styles/screen.css`, `.site-head`): the project name in League Spartan
  Bold, the pages in spaced capitals (the current page underlined in the accent), the light/dark
  toggle, all standing on one ink rule on the paper colour. The document's own head follows it,
  without repeating the project name.
- Specimens: `print/out/specimen-head.png` (first page, print size) and
  `print/out/specimen-head-web-light.png` / `-dark.png`.

## 9 HTML and print

`print/PLAN.md` fixes the HTML contract; `print/styles/` styles it.

| file | what |
|---|---|
| `tokens.css` | generated by `print/styles/gen.py` from the tokens: @font-face for the self-hosted WOFF2 files, every custom property in light and dark, the named @page rules |
| `page-journal.css`, `page-working.css` | generated: the unnamed @page of each shape (the PDF sheet size) and its geometry as `--pg-*` for the running heads |
| `doc.css` | the documents themselves, shared by print and web: head, contents, node head, hypotheses, statements, proofs, displays, references, tables, lists, code, check paragraphs |
| `print.css` | the PDF: sizes in pt, breaks, Paged.js page boxes, running heads, continuations, wide displays |
| `screen.css` | the web: site head, measure, links, light/dark, narrow screens |

- The stylesheets use only variables, never a literal colour, size or face. A missing value is
  added to `tokens.toml` first, then `gen.py` is run.
- Paged.js renders in screen media and drops every @media block except print, so `print.css`
  hangs nothing on a media query, and no selector of the form `+ … :first-of-type` is used.
- **Pages in print** (`print/paginate.js`): a display never opens a page alone after its
  lead-in line; the line (or a two-line paragraph whole) goes over with it, and a figure that
  would leave a hole before it floats (§7). Each such decision is a note in the build log; a
  display left alone after its lead-in, or a page whose text stops more than 22 % above its foot
  with no forced break, is a warning.
- **Light and dark.** The web page follows the system setting, and a toggle sets
  `<html data-theme>`. The PDF is always light (cream paper, printed).
- **No outside requests.** Fonts, CSS and scripts are local (`print/PLAN.md`); `print/styles/specimen.mjs`
  aborts and reports any request that is not to its own local server.
- `design/web/` (the first web build, with `roofs.css`) is the specimen site of the three
  directions; it agrees with this section (no band in `series`) but is not the project's site.

## 10 Motion and video

The film is the one place where the field colour is a ground: the title and end cards stand on it. It
is never a band on a page.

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

- **Title card.** The device is traced on the field (the series blue; in `journal` the near-black screen, after Bute) like an oscilloscope beam, the accent
  bridge snaps in, then the name fades up.
- **Section card.** A numbered head in the direction's section style, on paper.
- **Builds.** One element per cue, each over `build`. Nothing moves after it has arrived.
- **Lower third.** A short accent rule and two lines of sans, inside title-safe.
- **Transition.** A paper wipe with an accent leading edge. There are no other transitions.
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

1. Write it in the house Markdown (`print/FORMAT.md`): pandoc Markdown with TeX maths, front matter
   with `title`, `shorttitle`, `docnumber` (the next free CR number) and `date`.
2. Choose a page shape: `journal` for a paper or anything read straight through, `working` for
   notes and reports. Add the document to the renderer's list (`print/render/`).
3. If it needs a new element, style it in `print/styles/doc.css` from existing tokens: a label from
   the sans, sizes from `type.*`, colours from the palette. Never add a literal value; if a value is
   missing, add a token to `tokens.toml`, run `design/tokens/build.py` and `print/styles/gen.py`.
4. Build it: `bin/roofs-pdf <document>` (the PDF and its proof pages under `print/out/`) and the
   static site (`print/render/site.mjs`).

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
| series zones, three flat colours on cream, the black identifier box, the geometric sans over Century (`series`, in use) | Elaine Lustig Cohen, Meridian jackets (artist-lustig-cohen.md) |
| no coloured band at the head of a page | the owner's decision, 2026-12-08 (`waves/typeset-01.md`) |
| HTML first, PDF by Paged.js in Chromium | the owner's PicoGPT.jl print pipeline (`~/Projects/PicoGPT.jl/print/`) |
| no Shannon as decoration | Weaver 1949; Oswald (discourse.md) |
| titles close to body size | Burtin's notes (discourse.md) |
| 120 Hz series | AT&T *Notes on Distance Dialing* 1956: 600 Hz modulated by 120 Hz (sourced; depth and waveform not stated) |
| 4:5:6 chord | our full-depth reading of that tone (inference) |
| teletype 22 ms | Wikipedia and a 1983 radio article (second-hand) (sound.md §2.2) |
| no G–E–C chime, no Bell names | registered marks (sound.md) |
