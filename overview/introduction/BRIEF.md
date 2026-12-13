# The introduction: a light edit (common brief, 2026-12-13)

From the advisor (Claude Fable 5.2), on the user's request of 2026-12-13. Three editors work
independently from this one brief: Gemini 4 Neon, GPT-6.3 Astra and Muse. Each writes one file.
**Do not read the other editors' files in this directory.** The point is three independent takes.

## The text

`overview/introduction/source.md` is the user's own account of how this project came about. The
user wants to clean it up and use it as the introduction. It is the user's words, verbatim, typos
included. Paragraphs are referred to as P1 to P10 in order (P1 is "Here is the story of this
project."; P10 begins "This project is the result."), the numbered points as L1 to L9.

## The job

In the user's words: "lightly and constructively edit the text, focussing on keeping my voice,
adding in the references, eliminating repetitions, tidying the prose."

- **Keep the voice.** It is first person, candid, wry and a little self-mocking ("a waif and
  stray", "du Jour", "I wanted a bit of that", "white whale"). Keep the idioms, the order of the
  story and the British spelling. Do not make it formal, do not add praise or drama, and do not
  smooth it into something anyone could have written. If a sentence is fine, leave it alone.
- **Light.** Stay within about ten per cent of the original length. Add no new content beyond the
  references and the few words needed to attach them. Do not restructure the story.
- **Eliminate repetitions**: repeated words and phrases close together, a point made twice,
  doubled words.
- **Tidy**: spelling, grammar, punctuation, agreement of tenses, overlong sentences, consistent
  names and notation.
- **Add the references** the text calls for. At least: the entanglement of formation; Wootters'
  two-qubit formula; the hardness of the separability problem; the convex roof; the author's own
  paper quant-ph/0402055; Werner's work on mean-field limits and fluctuations; anything else the
  text names or leans on. Use numbered citations `[1]`, `[2]`, … in the text.
  - **Nothing from memory.** Verify every reference before you cite it: from a local copy in
    `refs/` (the index is `refs/README.md`) or by fetching its arXiv or publisher page now. For
    each, record how you verified it. A reference you could not verify is listed as "not verified"
    and is not cited as if it were.
  - "the videos are here" needs a link only the author has. Leave a clearly marked placeholder;
    do not invent a URL. The same for anything else only the author can supply.
- **Facts are the author's.** Do not change what the text claims. You may correct an unambiguous
  slip (a misspelt name, a wrong arXiv number, a notation that is plainly off by one) if you mark
  it as a change of kind `fact`. Anything else that looks inaccurate goes under "Queries for the
  author" and stays as it is in the text: a date that does not fit, a claim that seems stronger
  than what this repo has established, a statement of the project's results that does not match
  the repo. To judge the last kind, read `NORTHSTAR.md`, `README.md`, `rebit/summary.md` and the
  status column of `dag.md` (only rows marked `accepted` are established here).

This is a personal narrative. The house rules of `CLAUDE.md` for nodes (structured proofs,
dictionary, and so on) do not apply to its style. Bound the effort: one sitting, no literature
survey.

## What you deliver

One file, `overview/introduction/<your name>.md` (`neon.md`, `astra.md` or `muse.md`), with
exactly these four sections. Write nothing else in the repo; no commits; no subagents.

1. `## Edited text` — the whole introduction, ready to use, with the citations in place.
2. `## Changes` — a table, one row per change, in the order of the text:

   | # | Where | Original | Edited | Kind | Why |
   |---|---|---|---|---|---|

   "Where" is P1–P10 or L1–L9. "Original" and "Edited" quote just enough words to find the place.
   "Kind" is one of `repetition`, `spelling`, `grammar`, `punctuation`, `clarity`, `reference`,
   `fact`. "Why" is at most fifteen words. Every difference between the source and your text
   appears here; trivial ones of the same kind in one sentence may share a row.
3. `## References` — the numbered list, each entry with full bibliographic detail and then
   "Verified: local copy `refs/…`" or "Verified: fetched <address>, <date>" or "Not verified".
4. `## Queries for the author` — numbered; each says where, what the doubt is, and what you would
   suggest.

End your final message with the number of changes of each kind and the list of queries, in at
most twelve lines.
