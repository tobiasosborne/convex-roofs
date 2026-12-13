# The introduction: reconciling the three edits (advisor, 2026-12-13)

Three editors worked independently from `BRIEF.md` on `source.md`: GPT-6.3 Astra (`astra.md`,
82 changes), Muse Wonder Full 1.0 (`muse.md`, 52) and Gemini 4 Neon (`neon.md`, 78). This file
lines their change tables up. It sorts the suggestions by whether they can be combined. It does
not say which wording is better: on the user's instruction the advisor does not judge the prose.

A = Astra, M = Muse, N = Neon. P1–P10 are the paragraphs, L1–L9 the numbered points. "—" means
the editor left the words as they were. An editor who left the words alone does not conflict with
one who changed them; a conflict is two different edits of the same words.

## 1. All three made the same change

These can be applied as they stand.

| Where | Change |
|---|---|
| P2 | "fulfill the prequisites" → "fulfil the prerequisites" |
| P2 | comma after "(supervisor left for another university)" |
| P2 | "As it happened," |
| P3 | "Overconfident and inexperienced," |
| P3 | a citation for the entanglement of formation (same paper, Bennett et al. 1996) |
| P3 | "pure-state case" |
| P3 | a citation for Wootters' formula (same paper) |
| P4 | "at the problem" removed from the first sentence |
| P4 | "easy-to-compute"; "NP-hard"; a citation for the hardness (the papers differ, §4) |
| P4 | no commas around "that seemed too important to ignore"; no comma before "(and hence" |
| P5 | "Bloch"; "Poincaré" (twice) |
| P5 | a citation for the convex roof (all cite Uhlmann 2010) |
| P5 | "whose barycentre is" |
| P6 | "kind of worked"; "moved on to greener pastures" |
| P6 | a citation for quant-ph/0402055 (same details: Quantum Inf. Comput. 7, 209–227 (2007)) |
| P6 | "vs" spelt out (the word chosen differs, §3) |
| P7 | "shadows and hints that"; "rigorous"; "2010–2015"; "also" removed from "and also again" |
| P7 | a marked placeholder for the video link; citations for Werner (the papers differ, §4) |
| P9 | "personal satisfaction, it"; "entanglement of formation" |
| P10 | the doubled "all" removed |
| L1, L2, L6 | `CP^d` → `CP^{d-1}` |
| L1 | "positive" removed from "(positive nonnegative)" |
| L2 | full stop added |
| L3 | "wrt" spelt out or removed; "distribiution" corrected |
| L4 | "infinite-dimensional" |
| L6 | "square-integrable" |
| L9 | "by looking at methods" → "from methods"; "fictitious" |

## 2. Two made the same change and the third left the words alone

Compatible with everything else.

| Where | Change | Made by | Left by |
|---|---|---|---|
| P2 | no comma before "and accepted the role" | A, N | M |
| P3 | "du jour" in lower case | M, N | A |
| P3 | "at the time" removed after "du Jour" | A, N | M |
| P3 | "mixed-state case" | A, N | M |
| P4 | "Full of arrogance, I"; no comma before "and spent" | A, N | M |
| P4 | "general, analytic, easy-to-compute" (commas) | A, N | M |
| P4 | "at the time" removed from "One observation at the time" | A, N | M |
| P5 | "the equation for" removed before "the generalised Bloch sphere" | A, N | M |
| P5 | "was equivalent … agreed" → "is equivalent … agrees" | M, N | A |
| P6 | "eventually" removed from "I eventually recorded" | A, N | M |
| P6 | "afterwards"; "a period when" | A, N | M |
| P7 | no comma before "and (again) when" | A, N | M |
| P8 | no comma before "and hardly" | A, N | M |
| P9 | "left over, I" | A, N | M |
| P9 | "lower- and upper-bound certificate" | M, N | A (rewrote, §3) |
| P10 | "two rebits" for "2 rebits" (all three also query the number, §5) | A, N | M |
| L3 | "a mixed-state entanglement measure" (article) | A, N | M |
| L5 | "via the dual" removed | A, N | M |
| L5 | a citation that includes Gühne, Reimpell and Werner 2007 | A, N | M |
| L8 | "(DFT)" introduced | A, M | N |
| L8 | a citation that includes Benavides-Riveros et al. 2020 | M, N | A |
| L9 | comma after "bosonic DFT" | A, N | M |
| L9 | "associated with" | M, N | A |
| lists | `CP^{d-1}` set as mathematics (`$\mathbb{CP}^{d-1}$`) | A, N | M (plain text) |

## 3. Two or three edited the same words differently

These cannot all be applied. Each row needs one choice, which is the author's.

| # | Where | Source | Astra | Muse | Neon |
|---|---|---|---|---|---|
| 1 | P2 | "physics as I actively avoided" | "physics, having actively avoided" | — | "physics, as I actively avoided" |
| 2 | P3 | "general 2-qubit mixed-state entanglement" | "the entanglement of formation of an arbitrary mixed state of two qubits" | — | "general two-qubit mixed-state entanglement" |
| 3 | P4 | "trying multiple approaches at the problem" | "trying one approach after another" | "trying multiple approaches" | "trying multiple approaches" |
| 4 | P4 | "dying to somehow have a reason" (one editor) and the Witten sentence | "dying for an excuse"; "…were much in the media, celebrated for combining geometry with string theory" | — | "This was the height of string theory: Witten and coworkers were much in the media and attracted great celebration for combining it with geometry." |
| 5 | P5 | "a convex roof, that is to say," | full stop: "…roof [6]. That is to say," | — | colon: "…roof [6, 7]: that is to say," |
| 6 | P6 | "and add them …, and try and solve for" | "and add them …, then try to find" | — | "), add them …, and try to solve for" |
| 7 | P6 | "so minor vs my expectations" | "so small compared with what I'd expected" | "so minor against my expectations" | "so minor versus my expectations" |
| 8 | P6 | "a rather disheartening … felt rather burnt" | first "rather" dropped; sentence split in two ("It was a disheartening episode. The payoff …") | both kept | second "rather" dropped; colon kept |
| 9 | P6 | "gave up and discarded this line of attack" / "I moved to tensor networks, which has" | "gave up on this line of attack"; "moved to …, which have" | — | "turned to tensor networks, which has turned out" |
| 10 | P7 | "teach this subject as a way to force myself to learn about it, the videos" | "teach the subject to force myself to learn it — the videos" | comma kept | "teach this subject as a way to force myself to learn it; the videos" |
| 11 | P7 | "and also again when" | "and when" | "and again when" | "and again when" |
| 12 | P9 | "and explored what could be made of … As it happens, a lot can still be made of these ideas." | "to see what could be made of all those dormant thoughts. As it happens, quite a lot." | — | comma removed only |
| 13 | P9 | "the dream of an algorithm to … was well possible" | "it was perfectly possible to devise the algorithm I'd dreamt of, one that would compute the entanglement of formation and certify both a lower and an upper bound" | "…was well possible" | "…was quite possible" |
| 14 | P9 | "and also calculate" | "and calculate" | — | "and also calculate" |
| 15 | L3 | "a minimum over all probability distributions … of the average …" | "the minimum average pure-state entanglement over all probability distributions whose barycentre is the density matrix in question" | order kept: "…in question, of the average pure-state entanglement with respect to the probability distribution" | as Astra, with "the minimum of the average" |
| 16 | L4 | "Thus we can obtain a convex roof with an" | "We can obtain … with an" | "Thus we can obtain … as an" | "We can therefore obtain … with an" |
| 17 | L9 | "we also obtain insights by looking at methods to minimise" | "we also get some insight from methods for minimising" | "we also gain insights from methods to minimise" | "we also obtain insights from methods to minimise" |
| 18 | spelling | "nonnegative", "nontrivial" | "non-negative", "nontrivial" | "nonnegative", "non-trivial" | "nonnegative", "nontrivial" |
| 19 | L1, L6 | brackets in "(positive nonnegative)" and "(square integrable)" | both removed | both kept | first removed, second kept |

Rows 3, 11, 15 and 16 are two against one. In rows 2, 10 and 14 the smaller edit is contained in
the larger one, so the choice is how far to go. One mechanical remark on row 9: Neon's "turned to
tensor networks, which has turned out" repeats "turned" in one sentence.

## 4. One editor only; nobody else touched the words

Compatible with everything. Each stands or falls alone.

- **Astra:** P2 comma before "largely"; P2 "my supervisor"; P4 "already known" (no "at the time");
  P8 "By then,"; P9 "released. They"; P10 "as they do on the circle [9]" with a citation; P10 full
  stop for the final colon; L1 "decomposition of"; L3 "i.e." without a comma; L6 `$(0+1)$`; a
  blank line between the numbered points; citations for Witten (P4), for the quadratic equations
  (P5, the author's paper) and at L9 (Tóth, Moroder and Gühne 2015).
- **Muse:** P9 "kept improving" (once); L1 a citation for ensembles (Hughston, Jozsa and Wootters
  1993).
- **Neon:** P2 "My project"; P3 "calculating them"; P3 a citation for the pure-state case; P4 "is
  complex projective space"; P5 "clumsy, inexperienced and naive"; P7 "learnt the rigorous
  theory"; P10 no comma after "visualised"; P10 "Still," for "But"; L4 a citation (Carrijo,
  Cardoso and Avelar 2021); L7 "our search" for "our search space".

## 5. The references

Every entry is recorded by its editor as fetched and checked on 2026-12-13. The advisor has not
re-checked them.

**Same work cited by all three:** Bennett, DiVincenzo, Smolin and Wootters 1996; Wootters 1998;
Uhlmann, "Roofs and Convexity" 2010; Osborne, quant-ph/0402055.

**Same place, different choices.** These combine as a union, or the author picks.

| Place | Astra | Muse | Neon |
|---|---|---|---|
| P4, hardness of separability | Gurvits, quant-ph/0201022 (Thm. 6.9) | Gurvits, quant-ph/0303055 (STOC 2003); Gharibian 2010 | both Gurvits papers |
| P5, convex roof | Uhlmann 2010 | Uhlmann 2010 | Uhlmann 1998 and 2010 |
| P7, Werner: mean-field limits and fluctuations | van Luijk, Stottmeister and Werner 2023; Keyl, Kiukas and Werner 2015 ("Schwartz operators") | Duffield and Werner 1992; Trimborn, Werner and Witthaut 2016 | Raggio and Werner 1989; Duffield and Werner 1992; Werner 1992 ("Large deviations and mean-field quantum systems") |
| L5, dual lower bounds | Gühne, Reimpell and Werner 2007 | none | Eisert, Brandão and Audenaert 2007; Gühne, Reimpell and Werner 2007 |
| L8, bosonic functional theory | none | Benavides-Riveros et al. 2020 | Benavides-Riveros et al. 2020; Liebert and Schilling 2021 |

Notes of fact, not of style:

- The three disagree on where a citation for Werner sits in P7 (after each topic; after his name;
  at the end of the sentence). All three ask the author which source was meant, since the text
  says "learnt from Reinhard Werner around 2010–2015" and no editor could know.
- Gharibian 2010 is later than the period P4 describes; Muse says so in its own query.
- Astra dates Gurvits' first preprint to January 2002, Neon to March 2002 (its second version).
  Not resolved here.
- Both citations at L8 are papers on *reduced density matrix* functional theory for bosons; see
  query 8 below.

## 6. The queries for the author

| # | Query | A | M | N |
|---|---|---|---|---|
| 1 | P4: was the hardness of separability "already known" at the time, and does it rule out a formula? | ✓ | ✓ | ✓ |
| 2 | P7: the video link | ✓ | ✓ | ✓ |
| 3 | P7: which work of Werner's | ✓ | ✓ | ✓ |
| 4 | P10: one rebit or two | ✓ | ✓ | ✓ |
| 5 | P10: "only one thing breaks" | ✓ | ✓ | ✓ |
| 6 | L1: functions or probability measures | ✓ | ✓ | ✓ |
| 7 | L6: which Fock space; "field theory on CP^{d-1}" | ✓ | ✓ | ✓ |
| 8 | L7–L9: "bosonic DFT": the name, and exact against limiting | ✓ | ✓ | ✓ |
| 9 | P5: "pure-state boundary" (in higher dimension the pure states are not the whole boundary) | ✓ | ✓ | |
| 10 | P9: the scope of the algorithm claim | | ✓ | ✓ |
| 11 | P6: "all functions" or "all polynomials" in the ideal | ✓ | | |
| 12 | P5: is "Poincaré sphere" the intended name; do the quadratic equations suffice | | ✓ | |
| 13 | P9: "summer of AI 2026", "the other day" against the December dates | | ✓ | |
| 14 | P9: model names (short or full; Astra 6.2 did most of the nodes) | | | ✓ |

Eight queries were raised by all three, independently. None of the queries conflicts with another.

## 7. What the repo says on the queries of fact

This part is the advisor's. It concerns the mathematics and the status in `dag.md`, not the prose.

- **Query 4.** The house example is one rebit: states in a disc, pure states on a circle
  (`NORTHSTAR.md`, `rb-setup`, accepted). Its entropy cost is the entanglement of formation of
  the real two-qubit states on span{00, 11} (`rb-formation`, accepted). Two rebits would be a
  different and larger system.
- **Query 5.** On the sphere the moment matrix is exact through degree 3 and fails at degree 4
  (`qb-moments`, accepted). So what is lost is more than the Toeplitz form.
- **Query 6.** The search space is probability measures. On the circle no optimal preparation
  has a density (`rb-toeplitz`, accepted).
- **Query 7.** The accepted statement is that the square-integrable functions are the
  charge-zero, pair-free part of the Fock space over `V ⊕ V̄` (`fd-fock`).
- **Query 8.** The constraint fixes the one-particle density matrix (`NORTHSTAR.md`, step 4). The
  minimum over mixtures of condensates equals the roof at every `N` (`bo-lift`, accepted); over
  all bosonic states it is a lower bound that reaches the roof as `N → ∞`, with error at most a
  constant over `N − 1` (`bo-twobody`, accepted). The assembly node `fd-field` is open.
- **Query 9.** For `d ≥ 3` the pure states are the extreme points of the state space and a proper
  subset of its boundary. The sentence of P5 is true when read with "the pure states": the roof
  is the largest convex function that is at most `f` on the pure states, and it equals `f` there
  (`rf-duality`, accepted).
- **Query 10.** `al-simplex`, `al-smoothed`, `al-lower` and `al-fast` are accepted. The generic
  full-rank interval at local dimension 20 is still wide, `[0.03890, 0.55161]`.
- **Query 12, second half.** The Hermitian matrices with `P² = P` and `tr P = 1` are exactly the
  pure states, and these are quadratic and linear equations in the Bloch coordinates. No
  positivity condition is needed.
- **`CP^{d-1}`** (all three, kind `fact`) is right and is the repo's notation.

## 8. Revision 1 (`revision.md`, 2026-12-13)

Built by the advisor after the author answered the eight queries that all three editors raised,
with the word "you can judge the corrections, and build them in" and the rule "no em dashes".

**The author's answers, and what was done with them.**

| Query | Answer | In the revision |
|---|---|---|
| 1, hardness | Gurvits was known (quant-ph/0201022); it was accepted that separability was hard | sentence kept; cites both Gurvits papers. The arXiv record shows the first version on 7 January 2002 and the hardness proof added in the second, 14 March 2002, so Astra's and Neon's dates are both right |
| 2, videos | the playlist link | linked from "here" (the share-tracking parameter `si=` removed; the playlist is "Symplectic geometry & classical mechanics") |
| 3, Werner | told in person; "look at raggio and werner etc. follow the refs" | mean-field limits: Raggio–Werner 1989, Duffield–Werner 1992, Werner 1992; fluctuations: Goderis–Verbeure–Vets 1989 (the central limit theorem `mc-fluct` uses) and Keyl–Kiukas–Werner 2016 (its abstract: "convergence properties of fluctuation operators"). The two Helvetica Physica Acta papers could not be downloaded today, so their reference lists were not followed further |
| 4, rebits | "two rebits, but rank-2" | "two rebits in a state of rank two", with the worked example (span of 00 and 11) and the single rebit it lives on |
| 5, what breaks | "whatever the repo supports" | "only one thing breaks" became "the main thing that breaks"; the Toeplitz test on the circle against exactness up to degree three on the sphere (`rb-toeplitz`, `qb-moments`) |
| 6, functions or measures | vague on purpose; measures if rigorous | the sentence kept, with one bracketed sentence after it (`rf-duality`: finitely many atoms suffice) |
| 7, Fock space | the repo has results | one sentence added from `fd-fock` |
| 8, DFT | a paper found in the repo's investigations minimises at a fixed one-particle density matrix | Benavides-Riveros et al. 2020 and Liebert–Schilling 2021, the prior work recorded for `bo-lift` in `nodes/nv-novelty.md`; one sentence added on the limit of many bosons (`bo-twobody`, `bo-formation`) |

The sentences with wording by the advisor are: the three after "running example" in P10, the
bracketed sentence in L1, the second sentence of L6, and "of the kind …" with the sentence after
it in L8.

**The rows of §3.** 1 Neon; 2 Neon; 3 Muse and Neon; 4 Astra's clause for the Witten sentence,
the source for "dying to somehow have a reason"; 5 Neon (colon); 6 Neon; 7 Neon ("versus"); 8
Neon; 9 Astra's "have", otherwise the source; 10 Neon (semicolon; Astra's dash is excluded by the
author's rule); 11 Muse and Neon; 12 Neon; 13 Neon; 14 Neon; 15 Neon; 16 Astra; 17 Neon; 18
"nonnegative", "nontrivial" (two against one each); 19 Neon. Where two edits differed in how far
they went, the smaller was taken.

**Single-editor suggestions (§4).** Taken: "my supervisor", "have turned out", "decomposition of",
a blank line between the points, the citation at L9 (Astra); the citation at L1 (Muse); "My
project", "calculating them", "is complex projective space", the citations for the pure-state
case, Uhlmann 1998, L4, and the second citations at L5 and L8 (Neon). Not taken: everything else
in §4, including the citation for Witten and the earlier citation of the author's paper in P5.

**References.** 1–8, 10, 14–20 are as their editors recorded them (fetched 2026-12-13). The
advisor checked today: 4 (arXiv record), 11 and 12 (Crossref records for
10.1142/9789814354783_0024 and 10.1007/BF00341282), 13 (arXiv abstract and the Crossref record
of the journal version). 9 is as Neon recorded it and as `nodes/mc-meanfield.md` cites it. This
checkout has no local copies in `refs/`.

**Left as the author wrote it,** because no answer was given: "pure-state boundary" (query 9),
the scope of the algorithm sentence (10), "all functions" in the ideal (11), the name "Poincaré
sphere" (12), "summer of AI 2026" and "the other day" (13), the model names (14).
