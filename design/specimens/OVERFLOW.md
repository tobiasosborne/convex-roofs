# Displays wider than the measure

**The rule (HTML build, from 2026-12-08).** The PDF is the document's HTML paginated by Paged.js
(`print/README.md`); `print/paginate.js` applies this rule to every display (a numbered
`.equation` or a bare `<math display="block">`), on the page where it lands:

1. **A display that fits its measure is left alone.** The measure is the width of the block it
   stands in (a display inside a proof step has the step's narrower measure).
2. **A display wider than its measure extends into the outer margin**, by exactly its excess:
   to the right on a recto, to the left on a verso; on the one-sided working page, into the wide
   notes margin on the left. It may run up to the text block plus the outer margin less a gap of
   **0.25 in (18 pt)** from the trimmed edge. Its number goes with it. Nothing is reported as a
   fault: the case is listed in `print/out/OVERFLOW-html.md`.
3. **A display wider than that is set smaller**, its maths only, not its number, and **to no
   less than 85 %** of its size (the advisor's ruling, 2026-12-09). The build report gets a line
   naming its source line, page, id and size (`report.scaled` in
   `print/.work/<doc>/report.json`, a line in `print/out/OVERFLOW-html.md`); this is a report
   line, not a warning.
4. **A display that would need less than 85 % fails the build**, which names its source line
   (`nodes/x.tex:123`). The cure is in the source: break the display.
5. **A multi-line display is never broken automatically**, across lines or across pages.
6. Anything that still crosses the 0.25 in limit, or is lost off the page, fails the build.

`print/out/OVERFLOW-html.md` lists every case after each `bin/roofs-pdf --all`.

**Wide figures** follow rule 2: a figure marked `{width=wide}` (`print/FORMAT.md`, "Figures")
extends into the outer margin by as much as its drawn width needs, up to the same 0.25 in gap; its
caption keeps the measure. A note names the page and the distance.

History: until 2026-12-08 this file listed TeX's overfull boxes (over 2 pt) per direction and
document from `build_print.py`; the LaTeX class did not reflow mathematics and the cure was the
same (break the display in the source, DESIGN §12). The widest then: dictionary 70 pt (journal),
65 pt (series).
