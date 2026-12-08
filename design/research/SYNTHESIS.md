# Synthesis: what the design takes from the research

Six reports stand behind this page: `shannon.md`, `discourse.md`, `typefaces.md`, `artists.md` with
three profiles, `periodicals.md` and `sound.md`. Every claim below is taken from them and keeps their
marks: **seen** means looked at on a scan, **measured** means measured from a scan, **sourced** means
a fetched text says it, **inferred** means our own reasoning. The sources are listed in
`design/refs/README.md`. Section numbers refer to `design/DESIGN.md`.

## 1 Shannon's paper and its machines → the page

- **The page (measured, with limits).** *A Mathematical Theory of Communication* (BSTJ, July 1948)
  is set in one column. The measure (4.30 in) and the line pitch (about 12 pt) are measured from the
  July scan, and a full page (p. 388) holds 41 lines. The body size of about 10 pt is inferred from
  them. The trim of about 6 × 9 in and the side margins (inner about 0.6 in, outer about 1.1 in) come
  from April 1948 scans, ±0.1 in; the July crop rules out exact margins. The text block therefore sits
  toward the spine, with the wide margin outside. **Taken:** the `journal` page shape (DESIGN §5),
  with the margins as a fair reading of those scans rather than a measurement.
- **Head, sections, statements (seen).** The running heads are italic letterspaced capitals, with
  the folio at the outer corner; the first page has no head and a centred folio at the foot.
  Sections are numbered and set in centred small capitals. There is no bold in the text pages.
  Theorems read "Theorem 2:" in italic, followed by roman text. Displayed equations are centred and
  unnumbered in the BSTJ. The IRE and AIEE printings of Shannon's papers number them flush right.
  **Taken:** all of these for `journal`. We number equations, which is the IRE habit, because the
  nodes cite equations by number (DESIGN §6).
- **Fig. 1 (seen).** Empty boxes drawn with one uniform 0.7–1.1 pt rule, small solid arrowheads,
  orthogonal arrows only, and small sans capitals outside the boxes. The caption reads
  "Fig. 1—…". **Taken:** the diagram grammar `roofsfig.block/arrow`, and the caption style (DESIGN §7).
- **The 1937 thesis (seen).** It is typewritten on cream paper (about #E5DAC9 in the scan), and its
  path marks are inked in red over black. **Taken:** one red, used as a pencil (DESIGN §3).
- **Colour (sourced, negative result).** None of the printed sources has a brand colour. The red is
  the only colour of Shannon's own that we can point to.

## 2 The design discourse → the rules

- **Weaver's warning, Oswald's note (sourced).** Information in Shannon's sense "must not be confused
  at all with meaning", and the measure was "of little use to the design process". **Taken:** an
  anti-goal. Shannon's name, bits and channel diagrams are never used as decoration where nothing is
  measured (DESIGN §2).
- **Warde: type is a crystal goblet (sourced).** **Taken:** the reading face has no mannerism, and
  the display work is done by size, space and small capitals.
- **Burtin: titles no larger than the body, but bold (sourced).** **Taken:** in the working
  documents, heads stay close to body size.
- **Neurath and Rand: a small family of symbols, defined once (sourced).** **Taken:** one device, a
  few marks (⟨n⟩ step tags, the hypothesis tag, the QED square), each with one meaning.
- **The Eames *Communications Primer* (seen)** sets its title in red on black, and redraws Shannon's
  diagram separately, on a pale grey-green ground with near-black shapes and brown-red accents (at
  00:56–01:15; discourse.md §2.1). **Taken:** the title card on a dark field, which also owes
  something to Bute. The redundancy device, which swaps words for flat
  bars, is kept in reserve for a figure about erasure.

## 3 Typefaces → the faces

- **No free revival exists** of Monotype Modern 8A, Scotch Roman, Caledonia or Bell Gothic (sourced
  as far as could be established). Computer Modern is descended from Monotype Modern 8A (secondary
  sources). Times reached mathematics only in 1957–62 (sourced), so it is too late for this page.
- **Maths in the text face's own italic (seen, BSTJ 1948).** **Taken:** each direction pairs its text
  face with a maths font cut to match it.
  - journal: New Computer Modern with NewCM Math. It is a Modern-class face, chosen for its lineage
    (Computer Modern descends from Monotype Modern 8A), not as a match for the BSTJ's unnamed face.
  - series: TeX Gyre Schola with Schola Math, standing for Century Schoolbook.
  - layers: BaskervilleF with STIX Two Math, using BaskervilleF letters for the maths, standing for
    the Baskerville of Bradbury Thompson.
- **The sans for labels is the Bell directory face (sourced).** Bell Gothic (1938) is not free, so we
  use Libre Franklin, the free Franklin Gothic, the grotesque printers actually had. The series
  direction takes League Spartan instead, a free face that stands for the Futura of Sutnar and
  Lustig (sourced from Fonts in Use tags).
- **Courier (1955–56) is the period monospace (sourced).** journal uses NewCM Mono, series Courier
  Prime and layers IBM Plex Mono.

## 4 Three artists → three directions

- **Mary Ellen Bute (seen, sourced with hedges).** She drew with an oscilloscope beam in *Abstronic*
  (1952). CVM says she obtained the oscilloscope through Ralph Potter of Bell Labs; whether this is
  the *Visible Speech* Potter is unverified. **Taken:** a single luminous trace on a near-black
  field. This is the film title card and the dark ground of the web (`web.ground_dark =
  oscilloscope`). Bute is folded into `journal`.
- **I. Rice Pereira (seen, sourced).** SAAM says her paintings give form to "the latest discoveries in
  physics". She worked in transparent layered planes, often in a 5:4 format, in earth colours with
  teal and vermilion. **Taken:** the `layers` direction, with its translucent title planes and
  hanging accent numbers.
- **Elaine Lustig Cohen (seen).** Her Meridian and New Directions jackets and Kootz announcements
  share a series system: fixed zones, flat ultramarine, vermilion and ochre on cream. **Taken:** the
  `series` direction, with its field band title, document identifier box and sans heads.
- **Not profiled.** Bebe Barron and Daphne Oram are sound references (DESIGN §11). Mason and
  Loewensberg were shortlisted but had no open images. Albers and Abbott were left out because the
  owner has already drawn on them.

## 5 Periodicals → the page shapes

- **Measured on ten titles.** The scientific journals set two columns with a gutter of about one em
  (3–4.5 mm) and leading of about 2.4 times the x-height, roughly 10 on 12. Scientific American set
  three columns, and its grid did not change between 1948 and 1958. Pages are 1.33–1.45 times as
  tall as they are wide, except for the 3:2 of Bell Laboratories Record and the BSTJ. **Taken:** the
  `twocolumn` option, with a gutter of 12 pt (one em of the line). It is unfinished (DESIGN §5).
  `journal` keeps the single-column 6 × 9 in page.
- **Elegance lies in restraint (a pattern in the samples, several only in greyscale).** Editorial pages are black only. Colour sits on covers and in
  the advertisements. The elegant pages never put two saturated colours side by side. **Taken:**
  one accent per page, and the categorical hues only inside figures (DESIGN §3).
- **Opening pages (seen).** Scientific American and Proc. IRE open on a small masthead, a title, an
  italic standfirst and about a quarter-page of white. **Taken:** the title block of all three
  directions.
- **Captions (seen).** Captions are tiny and set to the picture. Neue Grafik numbers its pictures.
  The periodicals report recommends captions of at most 7 pt on a 9–10 pt page. **Taken, as a
  deliberate departure:** captions at the small size (9 pt on a 10 pt page), set to the width of the
  figure. The BSTJ's own captions support this (shannon.md §2.3).

## 6 Sound → the palette

- **The period's tones are buzzes (sourced).** One documented c. 1956 dial tone is 600 Hz modulated
  at 120 Hz; a 133 Hz interrupter variant is also documented, and the waveform and depth are not
  stated. If the modulation is taken as full-depth amplitude modulation at 120 Hz (our
  interpretation), the sidebands at 480 and 720 Hz make a 4:5:6 major triad. The
  Precise Tone Plan, with its 350 + 440 Hz dial tone, dates only from the 1960s.
  **Taken:** the signature chord 480/600/720 Hz "coming in phase". This also suits the owner, who
  liked audio coming in phase.
- **The lab's signal is a pure sine (sourced).** **Taken:** sines for interface cues. Ring modulation
  and filtered noise are allowed only in the bed, for the owner's "sci-fi synth".
- **Avoid (sourced).** The NBC chimes G–E–C are a registered sound mark, and Bell System names are
  trademarks. Neither is used.

## 7 Looked for and not found

- The name of the BSTJ body face. No colophon was found. The face is Modern-class by its letterforms
  (vertical stress, ball terminals); the shannon reader called it old-style. This is unresolved.
- The BSTJ trim size from a catalogue (6 × 9 in is measured from scans), and the July 1948 cover.
- Who designed the 1948 Scientific American. K. Chester "oversaw the graphic arts" (sourced), but
  nobody is credited with the masthead or grid.
- Scans of Portfolio, Typographica, Westvaco Inspirations, Scope, Graphis 1944–60 and Interiors after
  1942.
- Colour for anything on microfilm (Arts & Architecture covers, Physical Review, Print).
- Halftone screen rulings, which the scans cannot resolve.
- Ralph Potter's identity. A primary source for the Barrons' Wiener statement.
- A typewritten Bell Labs memorandum of the 1940s.
- A free revival of Bell Gothic, Caledonia, Scotch Roman or Monotype Modern 7/8A.
