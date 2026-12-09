8/10
CHANGES

Round 1 of 3. Checked `print/out/artifacts/rebit-site.html` (2.6 MB; `print/check/single.mjs` rules 1–9 pass) and `print/out/site/index.html` (714 KiB) in headless Chrome (`scratch/critic-site/probe.py`, `probe.json`) at 1280, 360 and 320 px, light and dark, by keyboard, playing the film with captions in both versions, following all 13 local links, and checking that the four `claude.ai` URLs match `waves/wave-04-tasks/site-1.md` verbatim without opening them. Checked `rebit/web/shots/site-*.png` and every sentence against `rebit/summary.md`, `rebit/paper.md`, `dag.md`, `rebit/web/bosons.html`, and `print/out/nodes-rb.pdf`.

Layout, house register (no jargon, no new equations, no novelty claims), dark mode, keyboard navigation, links, and playback hold up: zero sideways scroll and a 16 px gutter down to 320 px, all 6 embedded fonts load, Tab reaches every control with visible focus outlines, Space plays/pauses the silent 2:46 film with all 20 cues in both files (the spinner in `site-*.png` clears once decoding finishes), and every local link resolves with zero page errors.

### Findings (ranked)

1. **[BLOCKING — false/misleading] Item 6 misstates what the paper proves.**
   Item 6 says: *"The full account: everything proved, or cited where it is classical."* In `rebit/paper.md` (35 pages, v2.0), only 9 of the 20 numbered statements carry a proof on the page (Lemmas 4–5, Theorem 6, Propositions 8–10, Theorems 14, 16, Proposition 20); 7 give only an *Idea of the proof.* (Lemma 1, Theorems 2, 7, Propositions 11–13, 19) and 4 give no proof at all (Propositions 3, 15, 17, 18), citing accepted nodes of **this project** (`nodes-rb.pdf`), not classical literature. Section 13 also cites recent (2002–2018) papers. The paper's abstract says it accurately: *"every statement is proved here or cited to its node."*
   *Smallest fix:* Replace the line in `rebit/web/site.html` with: *"The full account: core results proved on the page; the rest given a proof idea or cited to an accepted node below (or to prior literature)."*

2. **[Non-blocking — orientation] Reading order is implicit, and bosons appear unintroduced.**
   "What is here" numbers 1–7 without saying whether that is a recommended route, and the opening never mentions bosons before items 1 and 4 refer to *"the bosons that can do better"*. In `index.html`, items 2 and 6 also share the identical link text `"Convex roofs on a circle"`.
   *Smallest fix:* Add a one-line guide under "What is here" (*"Watch the film or read the summary first, try the three pages, then read the paper or check the nodes."*) and gloss bosons (many copies of the rebit) in item 4 or the opening.

3. **[Non-blocking — precision] Two minor prose overstatements.**
   (a) Opening sentence 2 drops `"like"` from `rebit/summary.md` (*"… a soap film on a bent wire ring seen from below"*); a soap film is a minimal surface, not a convex hull—restore *"like a soap film"*.
   (b) Item 4 says *"Put any number of bosons"*, while `bosons.html` caps *N* at 24; write *"up to 24 bosons"*.

4. **[Non-blocking — phone layout] Theme switch drifts mid-bar at ≤ 560 px; PNG labels shrink tiny.**
   Hiding `.mast .date` drops its `flex: 1 1 auto` spacer, leaving `DARK`/`LIGHT` next to `CONVEX ROOFS` (`x = 195–232 px` at 360 px) with a 36×17 px tap box; add `margin-left: auto` and tap padding to `.textbtn`. At 320–360 px, `roof-hull-*.png` scales to ~30%, making its internal text illegible (the caption preserves meaning).

5. **[Non-blocking — minor] Enabling the VTT track doubles burnt-in captions.**
   Turning on English captions overlays VTT text directly above the burnt-in captions (`scratch/critic-site/single-video-t12.png`), and `rebit-film.vtt` stores cues 6–8 after 1–5 (Chrome sorts them). Noting *"caption track off by default, for screen readers"* prevents surprise.
