# Three directions on the same content, and the choice

> **Decision, 2026-12-08: `series`, without the band.** The owner chose `series` over the
> recommendation below ("I like the 'series' design, but i do not like the blue bar there"). The
> field-colour band across the head of the first page and of every web page is removed; the
> rest of `series` stays (cream paper, Schola text and maths, League Spartan heads, the black
> identifier box, the date line, the title flush left, the heavy rule, now 2.4 pt). The risk named
> in the table below, "the band and the box are the most visible thing on the page", is answered
> by removing the band; the box stays as the series mark. At the same time the renderer changed:
> documents are HTML paginated in Chromium (`print/`), and the LaTeX class that made the specimens
> on this page is retired. The new head: `print/out/specimen-head.png` and
> `print/out/specimen-head-web-light.png` / `-dark.png`; the spec: `design/DESIGN.md` §8.
>
> The comparison below is kept as it was written. Its PDFs and PNGs were made with the LaTeX class
> and show the band in `series`.

Each direction was used to typeset the same material, using the same class, figure helper and web
build. The only change between runs is `direction=`.

- **Print.** The dictionary (`dictionary.tex`), the summary, the node collection with a specimen
  node holding a structured proof, and the research report on measures on ℂPⁿ.
- **Figures.** Two figures from the session package, redrawn from their data, and one block
  diagram.
- **Web.** The node, `dag.md`, `NORTHSTAR.md` and a figure page, in light and dark.

The sheets are `comparison.png` / `comparison.pdf`, which put the three directions side by side,
and each direction's folder `<direction>/` (PDFs, PNGs and figures). The web pages are under
`html/<direction>/`.

| | **journal**: The Technical Journal | **series**: The Series | **layers**: The Layered Plane |
|---|---|---|---|
| what it is | Shannon's BSTJ page, measured. It is set in New Computer Modern, with Libre Franklin labels and one red | Lustig Cohen's series system: a blue field band, League Spartan heads, Schola text on cream | Pereira's translucent planes behind a BaskervilleF title, with hanging red section numbers |
| maths | the best of the three: NewCM Math *is* the text face's maths, so letters, digits and operators match exactly | good: Schola Math matches Schola; but the maths is heavier than the sans heads beside it | adequate: the Latin letters come from BaskervilleF, but the Greek letters, the operators and the subscript digits come from STIX Two. The seams show at reading size: ρ is a different design from the italic beside it, and the lining subscript digits sit next to old-style text figures (seen in `layers/nodes.pdf` p. 2) |
| proofs | quiet, with roman step tags; the structure is carried by indentation alone | sans step tags make the structure the loudest thing on the page | red step tags read well but colour every proof line |
| reading a long document | very good: 75 characters a line, a grey that is calm and even | good, but the cream ground and bold sans heads tire over 30 pages | good; the hanging numbers help navigation |
| period fidelity | high and documented: the measure, line count, head, sections and captions come from the 1948 BSTJ scans; the trim and margins are approximate | high for designed print of 1955–61; less for a technical paper | loose: Pereira painted, she did not lay out pages, so this direction is the most invented |
| risk | can look like "just LaTeX" to a hurried eye. The measured page, the tracked running head and the red have to carry the difference | can turn into branding: the band and the box are the most visible thing on the page | pastiche risk: the planes are decoration unless they mean something |
| web and film | dark mode becomes Bute's screen, and the oscilloscope title card follows naturally | the strongest web headers | the planes animate well, but meaning would have to be found for them |

## Recommendation (2026-12-08, not adopted): **journal**

It is the only direction whose page is taken from a source: the measure and line count are measured,
and the trim and margins are read approximately from the same journal. Its maths is typeset
best, which matters most in a project whose output is proofs. It is also the quietest, which matches
the owner's taste ("refined, not pastiche"; "no huge names"). It carries Bute (the film's dark field
and trace) and the period discourse (one red, used only to mark) without borrowing another artist's
look.

Keep `series` for things that should look designed rather than read: a poster, a talk title slide,
the cover of a bound collection. Keep `layers` as a sketch, to be used only if a figure family needs
layered planes that actually mean something (for example, a measure and its barycentre on two
planes).

The package first had `active = "journal"`; it now has `active = "series"` (the decision above).
Switching direction means changing one line in `design/tokens/tokens.toml` and rebuilding.
