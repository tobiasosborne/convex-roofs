# Lines wider than the measure in the specimens

Written by build_print.py. Each number is how far a line or display runs past the text block
(TeX's overfull boxes over 2 pt). These are in the source documents, which were written for a
wider page; the class does not reflow mathematics. To adopt a document for the 4.30 in journal
page, break these displays in the source (DESIGN §12).

| direction | document | count | widest (pt) |
|---|---|---|---|
| journal | dictionary | 5 | 70 |
| journal | nodes | 2 | 4 |
| journal | report | 3 | 61 |
| journal | summary | 0 | — |
| layers | dictionary | 4 | 23 |
| layers | nodes | 0 | — |
| layers | report | 2 | 10 |
| layers | summary | 0 | — |
| series | dictionary | 7 | 65 |
| series | nodes | 1 | 12 |
| series | report | 3 | 43 |
| series | summary | 0 | — |
