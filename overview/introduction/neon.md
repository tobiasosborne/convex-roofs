# Introduction (edit by neon)

## Edited text

Here is the story of this project.

I started my PhD studies in applied mathematics. My project was focussed on free-surface problems in fluid mechanics largely because, at the time, this seemed like the most interesting area of mathematics studied at the University of Queensland. (It had to be mathematics because I didn't fulfil the prerequisites for a degree in physics, as I actively avoided experimental physics.) After a series of events (supervisor left for another university), I ended up a waif and stray and was adopted by Gerard Milburn. As it happened, Michael Nielsen arrived at UQ soon after and accepted the role of supervisor for my remaining studies.

Thus it was, towards the end of my PhD project, that I ended up working on entanglement measures. The reason is fairly simple: this was the hottest area in quantum information theory at the time, and many people said it was challenging. Overconfident and inexperienced, I immediately decided to work on what I perceived to be the most difficult problem, namely, calculating them. The entanglement measure du jour was the entanglement of formation [1] and, although the pure-state case was completely settled [2], the mixed-state case was wildly difficult. The most consequential result in this space was the analytic formula of Bill Wootters for general two-qubit mixed-state entanglement [3].

Full of arrogance, I threw myself at this problem and spent many days trying multiple approaches. It was already known at the time that a general, analytic, easy-to-compute formula was off the table, as the separability problem was NP-hard [4, 5]. Nevertheless, one could imagine a variety of scenarios where progress might be made. One observation that seemed too important to ignore was that the space of pure states for qudits (and hence pairs thereof) is complex projective space, which is a central object in algebraic geometry. I was dying to somehow have a reason to combine algebraic or differential geometry with quantum information theory. This was the height of string theory: Witten and coworkers were much in the media and attracted great celebration for combining it with geometry. I wanted a bit of that.

I had to admit, however, that the marriage wasn't perfect. My command of the mathematical foundations was clumsy, inexperienced and naive, and so it was hard for me to actually push the idea very far. Nevertheless, I gained some personal insight into the problem. I thought it was fascinating that the generalised Bloch sphere (the "Poincaré sphere") in higher dimensions was the common zero locus of a bunch of quadratic equations. Combine this with the simple observation that an entanglement measure like the entanglement of formation is a convex roof [6, 7]: that is to say, its value at an interior point is the minimum average value achieved by the pure-state function over all convex combinations of pure boundary points whose barycentre is the point in question. This, in turn, is equivalent to computing the largest convex function over the full volume of the Poincaré sphere that agrees with a given function on the pure-state boundary.

I noticed, and was convinced it was important, that one way to do this might be to take the set of all functions that vanished on the pure-state boundary (known as the ideal of the variety), add them to a given guess for the entanglement, and try to solve for the best linear combination that was still convex. This kind of worked, but my experiments were disappointing enough that I eventually gave up and discarded this line of attack. The results that I could find, such as they are, I recorded in the paper quant-ph/0402055 [8]. This was, in the end, a rather disheartening episode: the payoff was so minor versus my expectations that I felt burnt and was repelled from pursuing entanglement measures for a long time afterwards. This was also a period when the entanglement gold rush dried up, and most authors moved on to greener pastures. In my case, I turned to tensor networks, which has turned out, in the meantime, to be a very fertile area.

Nevertheless, as the years passed, shadows and hints that somehow *something* about my initial naive ideas was correct never left me. These flashbacks were most intense when I learnt about symplectic geometry (I volunteered to teach this subject as a way to force myself to learn it; the videos are [here — link to be added by author]) and again when I learnt the rigorous theory of mean-field limits and fluctuations from Reinhard Werner around 2010–2015 [9–11].

By then entanglement theory was positively retro and hardly seemed worth revisiting, as all the excitement had moved to tensor networks.

I never really expected to come back to my old PhD white whale. But then the summer of AI 2026 happened, and the extraordinary capabilities of frontier models kept improving and improving. So the other day I thought, why not? Fable 5.2 had been around for a while, and then Astra 6.3 was released: they are exceptionally capable models. With a little bit of quota left over, I revisited the problem of computing entanglement via the convex roof and explored what could be made of all those dormant thoughts. As it happens, a lot can still be made of these ideas. To my rather great personal satisfaction, it turns out you can use exactly the connections described above to understand convex roofs and also calculate them for somewhat nontrivial cases. In particular, the dream of an algorithm to compute the entanglement of formation and supply a lower- and upper-bound certificate was quite possible.

This project is the result. Essentially all the ideas can be understood in terms of a very simple running example, that of two rebits. Here everything can be visualised and the equations solved. The higher-dimensional situation is more intricate, but only one thing breaks (the moments no longer form a Toeplitz matrix), which is why we lose an easy bound. Still, the underlying structure is the same:

(1) A convex decomposition for a density operator is equivalent to a probability distribution on the complex projective space $\mathbb{CP}^{d-1}$ (which is the space of all pure states of a quantum $d$-level system). Our search space is thus nonnegative functions on $\mathbb{CP}^{d-1}$ whose barycentre is the density matrix in question.
(2) A pure-state entanglement measure is a function on $\mathbb{CP}^{d-1}$.
(3) A convex roof (i.e., a mixed-state entanglement measure) is thus the minimum of the average pure-state entanglement over all probability distributions whose barycentre is the density matrix in question.
(4) We can therefore obtain a convex roof with an infinite-dimensional linear programme [12].
(5) Convex duality furnishes lower bounds [13, 14].
(6) The space of (square-integrable) functions on $\mathbb{CP}^{d-1}$ just happens to be isomorphic to a bosonic system, namely, a (0+1)-dimensional quantum field theory on $\mathbb{CP}^{d-1}$.
(7) Thus, our search is also interpretable as a quantum field problem.
(8) Indeed, this field problem turns out to be a bosonic density functional theory [15, 16].
(9) By studying this bosonic DFT, we also obtain insights from methods to minimise the energy of a fictitious system associated with the pure-state entanglement measure.

## Changes

| # | Where | Original | Edited | Kind | Why |
|---|---|---|---|---|---|
| 1 | P2 | `My PhD project` | `My project` | `repetition` | Avoid repeating "PhD" in consecutive sentences. |
| 2 | P2 | `fulfill the prequisites` | `fulfil the prerequisites` | `spelling` | Use British spelling "fulfil" and fix typo "prequisites". |
| 3 | P2 | `physics as I` | `physics, as I` | `punctuation` | Add comma before causal "as" clause. |
| 4 | P2 | `another university) I` | `another university), I` | `punctuation` | Add comma after introductory prepositional phrase. |
| 5 | P2 | `As it happened Michael ... soon after, and accepted` | `As it happened, Michael ... soon after and accepted` | `punctuation` | Set off introductory phrase; drop comma in compound predicate. |
| 6 | P3 | `Overconfident, and inexperienced,` | `Overconfident and inexperienced,` | `punctuation` | Drop unneeded comma in two-adjective pair. |
| 7 | P3 | `calculating entanglement measures.` | `calculating them.` | `repetition` | Avoid repeating "entanglement measures" three times in three sentences. |
| 8 | P3 | `du Jour` | `du jour` | `spelling` | Use standard lowercase capitalisation for "du jour". |
| 9 | P3 | `du Jour at the time` | `du jour` | `repetition` | Cut pleonastic "at the time" after "du jour". |
| 10 | P3 | `entanglement of formation` | `entanglement of formation [1]` | `reference` | Cite Bennett et al. (1996) introducing entanglement of formation. |
| 11 | P3 | `pure state case ... mixed state case` | `pure-state case ... mixed-state case` | `punctuation` | Hyphenate compound modifiers consistently with "mixed-state entanglement". |
| 12 | P3 | `completely settled,` | `completely settled [2],` | `reference` | Cite Bennett et al. (1996) for pure-state entanglement. |
| 13 | P3 | `2-qubit` | `two-qubit` | `clarity` | Spell out small number in prose. |
| 14 | P3 | `mixed-state entanglement.` | `mixed-state entanglement [3].` | `reference` | Cite Wootters (1998) for the two-qubit analytic formula. |
| 15 | P4 | `Full of arrogance I ... this problem, and` | `Full of arrogance, I ... this problem and` | `punctuation` | Set off opening phrase; drop comma in compound predicate. |
| 16 | P4 | `approaches at the problem.` | `approaches.` | `repetition` | Drop repeated "at the problem" in the same sentence. |
| 17 | P4 | `general analytic easy to compute ... NP hard` | `general, analytic, easy-to-compute ... NP-hard` | `punctuation` | Add commas and hyphens in compound modifiers. |
| 18 | P4 | `NP hard.` | `NP-hard [4, 5].` | `reference` | Cite Gurvits (2002, 2003) on NP-hardness of separability. |
| 19 | P4 | `One observation at the time,` | `One observation` | `repetition` | Cut repeated "at the time". |
| 20 | P4 | `observation at the time, that ... ignore, was ... qudits, (` | `observation that ... ignore was ... qudits (` | `punctuation` | Remove commas around restrictive "that" clause and before parenthesis. |
| 21 | P4 | `was complex projective space,` | `is complex projective space,` | `grammar` | Match present tense of "which is a central object". |
| 22 | P4 | `string theory, and Witten ... media, and they attracted much celebration for combining geometry with string theory.` | `string theory: Witten ... media and attracted great celebration for combining it with geometry.` | `repetition` | Cut repeated "and", "much", and "string theory" in one sentence. |
| 23 | P5 | `clumsy and inexperienced and naive` | `clumsy, inexperienced and naive` | `repetition` | Replace repeated "and" with a comma. |
| 24 | P5 | `the equation for the generalised bloch sphere` | `the generalised Bloch sphere` | `clarity` | Drop mismatched "the equation for" before "common zero locus". |
| 25 | P5 | `bloch sphere (the "Poincare sphere")` | `Bloch sphere (the "Poincaré sphere")` | `spelling` | Capitalise "Bloch" and add acute accent to "Poincaré". |
| 26 | P5 | `is a convex roof,` | `is a convex roof [6, 7]:` | `reference` | Cite Uhlmann (1998, 2010) for the convex roof construction. |
| 27 | P5 | `is a convex roof, that is to say,` | `is a convex roof [6, 7]: that is to say,` | `punctuation` | Replace comma splice with colon before explanation. |
| 28 | P5 | `whose barycentre was` | `whose barycentre is` | `grammar` | Keep present tense consistent within the definition. |
| 29 | P5 | `This, in turn, was equivalent ... which agreed` | `This, in turn, is equivalent ... that agrees` | `grammar` | Match present tense of preceding sentence; use restrictive "that". |
| 30 | P5 | `Poincare sphere` | `Poincaré sphere` | `spelling` | Add acute accent to "Poincaré". |
| 31 | P6 | `variety) and add them ... entanglement, and try and solve` | `variety), add them ... entanglement, and try to solve` | `grammar` | Use parallel three-item list and standard "try to solve". |
| 32 | P6 | `kind-of` | `kind of` | `spelling` | Drop extraneous hyphen in adverbial "kind of". |
| 33 | P6 | `I eventually recorded` | `I recorded` | `repetition` | Drop "eventually", repeated from the previous sentence. |
| 34 | P6 | `quant-ph/0402055.` | `quant-ph/0402055 [8].` | `reference` | Cite author's paper with published journal details. |
| 35 | P6 | `vs` | `versus` | `clarity` | Spell out abbreviation "vs" in prose. |
| 36 | P6 | `felt rather burnt` | `felt burnt` | `repetition` | Drop second "rather" in the same sentence. |
| 37 | P6 | `afterward.` | `afterwards.` | `spelling` | Use British spelling consistently. |
| 38 | P6 | `a period where` | `a period when` | `grammar` | Use "when" for a period of time. |
| 39 | P6 | `moved onto` | `moved on to` | `grammar` | Separate phrasal verb "move on" from preposition "to". |
| 40 | P6 | `I moved to tensor networks` | `I turned to tensor networks` | `repetition` | Avoid repeating "moved" from the preceding sentence. |
| 41 | P7 | `shadows, and hints, that` | `shadows and hints that` | `punctuation` | Remove stray commas around "and hints". |
| 42 | P7 | `learn about it ... learnt about the` | `learn it ... learnt the` | `repetition` | Cut repeated "about" in the same sentence. |
| 43 | P7 | `it, the videos ... here), and` | `it; the videos ... author]) and` | `punctuation` | Fix comma splice with semicolon; drop comma before "and again". |
| 44 | P7 | `here` | `[here — link to be added by author]` | `reference` | Mark missing lecture-video URL for the author to supply. |
| 45 | P7 | `and also again` | `and again` | `repetition` | Cut pleonastic "also" before "again". |
| 46 | P7 | `rigourous` | `rigorous` | `spelling` | Fix misspelling of "rigorous". |
| 47 | P7 | `2010-2015` | `2010–2015` | `punctuation` | Use en-dash for year range. |
| 48 | P7 | `2010-2015.` | `2010–2015 [9–11].` | `reference` | Cite Werner's work on mean-field limits and fluctuations. |
| 49 | P8 | `retro, and hardly` | `retro and hardly` | `punctuation` | Drop comma inside compound predicate. |
| 50 | P9 | `left over I ... convex roof, and explored` | `left over, I ... convex roof and explored` | `punctuation` | Set off introductory phrase; drop comma in compound predicate. |
| 51 | P9 | `personal satisfaction it ... convex roofs, and also` | `personal satisfaction, it ... convex roofs and also` | `punctuation` | Set off introductory phrase; drop comma in compound infinitive. |
| 52 | P9 | `entanglement formation` | `entanglement of formation` | `grammar` | Restore omitted preposition "of". |
| 53 | P9 | `lower and upper bound certificate` | `lower- and upper-bound certificate` | `punctuation` | Hyphenate suspended compound modifier. |
| 54 | P9 | `was well possible.` | `was quite possible.` | `clarity` | Replace unidiomatic "well possible" with standard "quite possible". |
| 55 | P10 | `can all be understood` | `can be understood` | `repetition` | Delete doubled "all". |
| 56 | P10 | `2 rebits` | `two rebits` | `clarity` | Spell out small number consistently with "two-qubit". |
| 57 | P10 | `visualised, and` | `visualised and` | `punctuation` | Drop unnecessary comma before "and". |
| 58 | P10 | `But the underlying structure` | `Still, the underlying structure` | `repetition` | Avoid repeating "but" right after the preceding sentence. |
| 59 | L1 | `CP^d` (twice) | `$\mathbb{CP}^{d-1}$` (twice) | `fact` | Pure states of a $d$-level system form $\mathbb{CP}^{d-1}$, not $\mathbb{CP}^d$. |
| 60 | L1 | `d-level` | `$d$-level` | `clarity` | Format mathematical symbol consistently with $\mathbb{CP}^{d-1}$. |
| 61 | L1 | `(positive nonnegative)` | `nonnegative` | `repetition` | Remove redundant "positive" and draft parentheses. |
| 62 | L2 | `CP^d` | `$\mathbb{CP}^{d-1}$` | `fact` | Pure states of a $d$-level system form $\mathbb{CP}^{d-1}$, not $\mathbb{CP}^d$. |
| 63 | L2 | `on CP^d` | `on $\mathbb{CP}^{d-1}$.` | `punctuation` | Add missing full stop to match the other items. |
| 64 | L3 | `(i.e., mixed-state entanglement measure) is thus a minimum` | `(i.e., a mixed-state entanglement measure) is thus the minimum` | `grammar` | Add missing article "a" and use definite "the minimum". |
| 65 | L3 | `minimum over all ... of the average pure-state entanglement wrt the probability distribiution.` | `minimum of the average pure-state entanglement over all probability distributions whose barycentre is the density matrix in question.` | `clarity` | Untangle clause; drops repeated "probability distribution", "wrt", and typo "distribiution". |
| 66 | L4 | `Thus we can` | `We can therefore` | `repetition` | Avoid repeating "thus" immediately after L3. |
| 67 | L4 | `infinite dimensional` | `infinite-dimensional` | `punctuation` | Hyphenate compound modifier. |
| 68 | L4 | `linear programme.` | `linear programme [12].` | `reference` | Cite Carrijo et al. (2021) on the semi-infinite linear programme. |
| 69 | L5 | `via the dual` | *(deleted)* | `repetition` | Cut tautological "via the dual" after "Convex duality". |
| 70 | L5 | `lower bounds.` | `lower bounds [13, 14].` | `reference` | Cite Eisert et al. (2007) and Gühne et al. (2007) on dual bounds. |
| 71 | L6 | `square integrable` | `square-integrable` | `punctuation` | Hyphenate compound modifier. |
| 72 | L6 | `CP^d` (twice) | `$\mathbb{CP}^{d-1}$` (twice) | `fact` | Pure states of a $d$-level system form $\mathbb{CP}^{d-1}$, not $\mathbb{CP}^d$. |
| 73 | L7 | `our search space` | `our search` | `clarity` | Fix category mismatch ("space" vs "problem"). |
| 74 | L8 | `density functional theory.` | `density functional theory [15, 16].` | `reference` | Cite Benavides-Riveros et al. (2020) and Liebert–Schilling (2021) on bosonic RDMFT. |
| 75 | L9 | `bosonic DFT we` | `bosonic DFT, we` | `punctuation` | Add comma after introductory participial phrase. |
| 76 | L9 | `by looking at methods` | `from methods` | `repetition` | Cut redundant "by looking at" after "By studying". |
| 77 | L9 | `fictious` | `fictitious` | `spelling` | Fix misspelling of "fictitious". |
| 78 | L9 | `associated to` | `associated with` | `grammar` | Use standard preposition "associated with". |

## References

1. C. H. Bennett, D. P. DiVincenzo, J. A. Smolin, and W. K. Wootters, "Mixed-state entanglement and quantum error correction", *Phys. Rev. A* **54**(5), 3824–3851 (1996), DOI: 10.1103/PhysRevA.54.3824, arXiv:quant-ph/9604024. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/9604024 and https://api.crossref.org/works/10.1103/PhysRevA.54.3824, 2026-12-13.
2. C. H. Bennett, H. J. Bernstein, S. Popescu, and B. Schumacher, "Concentrating Partial Entanglement by Local Operations", *Phys. Rev. A* **53**, 2046–2052 (1996), DOI: 10.1103/PhysRevA.53.2046, arXiv:quant-ph/9511030. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/9511030, 2026-12-13.
3. W. K. Wootters, "Entanglement of Formation of an Arbitrary State of Two Qubits", *Phys. Rev. Lett.* **80**, 2245–2248 (1998), DOI: 10.1103/PhysRevLett.80.2245, arXiv:quant-ph/9709029. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/9709029, 2026-12-13.
4. L. Gurvits, "Quantum Matching Theory (with new complexity theoretic, combinatorial and topological insights on the nature of the Quantum Entanglement)", arXiv:quant-ph/0201022 (2002). Verified: fetched https://arxiv.org/abs/quant-ph/0201022, 2026-12-13.
5. L. Gurvits, "Classical deterministic complexity of Edmonds' Problem and quantum entanglement", in *Proceedings of the Thirty-Fifth Annual ACM Symposium on Theory of Computing*, pp. 10–19 (2003), DOI: 10.1145/780542.780545, arXiv:quant-ph/0303055. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/0303055 and https://api.crossref.org/works/10.1145/780542.780545, 2026-12-13.
6. A. Uhlmann, "Entropy and Optimal Decompositions of States Relative to a Maximal Commutative Subalgebra", *Open Syst. Inf. Dyn.* **5**(3), 209–228 (1998), DOI: 10.1023/A:1009664331611, arXiv:quant-ph/9704017. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/9704017 and https://link.springer.com/article/10.1023/A:1009664331611, 2026-12-13.
7. A. Uhlmann, "Roofs and Convexity", *Entropy* **12**(7), 1799–1832 (2010), DOI: 10.3390/e12071799, arXiv:1108.3218. Verified: fetched https://export.arxiv.org/api/query?id_list=1108.3218 and https://api.crossref.org/works/10.3390/e12071799, 2026-12-13.
8. T. J. Osborne, "Convex Hulls of Varieties and Entanglement Measures Based on the Roof Construction", *Quantum Inf. Comput.* **7**(3), 209–227 (2007), arXiv:quant-ph/0402055. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/0402055 and https://arxiv.org/abs/quant-ph/0402055, 2026-12-13.
9. G. A. Raggio and R. F. Werner, "Quantum statistical mechanics of general mean field systems", *Helv. Phys. Acta* **62**(8), 980–1003 (1989), DOI: 10.5169/seals-116175. Verified: fetched https://www.e-periodica.ch/digbib/view?pid=hpa-001%3A1989%3A62%3A%3A1015, 2026-12-13.
10. N. G. Duffield and R. F. Werner, "Local dynamics of mean-field quantum systems", *Helv. Phys. Acta* **65**(8), 1016–1054 (1992), DOI: 10.5169/seals-116521. Verified: fetched https://www.e-periodica.ch/view/hpa-001/1992/65/1292, 2026-12-13.
11. R. F. Werner, "Large Deviations and Mean-Field Quantum Systems", in *Quantum Probability and Related Topics* (*QP–PQ: Quantum Probability and White Noise Analysis*), pp. 349–381 (World Scientific, 1992), DOI: 10.1142/9789814354783_0024. Verified: fetched https://api.crossref.org/works/10.1142/9789814354783_0024, 2026-12-13.
12. T. M. Carrijo, W. B. Cardoso, and A. T. Avelar, "Linear semi-infinite programming approach for entanglement quantification", *Phys. Rev. A* **104**, 022413 (2021), DOI: 10.1103/PhysRevA.104.022413, arXiv:2007.13818. Verified: fetched https://export.arxiv.org/api/query?id_list=2007.13818, 2026-12-13.
13. J. Eisert, F. G. S. L. Brandão, and K. M. R. Audenaert, "Quantitative entanglement witnesses", *New J. Phys.* **9**(3), 46 (2007), DOI: 10.1088/1367-2630/9/3/046, arXiv:quant-ph/0607167. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/0607167 and https://api.crossref.org/works/10.1088/1367-2630/9/3/046, 2026-12-13.
14. O. Gühne, M. Reimpell, and R. F. Werner, "Estimating entanglement measures in experiments", *Phys. Rev. Lett.* **98**, 110502 (2007), DOI: 10.1103/PhysRevLett.98.110502, arXiv:quant-ph/0607163. Verified: fetched https://export.arxiv.org/api/query?id_list=quant-ph/0607163, 2026-12-13.
15. C. L. Benavides-Riveros, J. Wolff, M. A. L. Marques, and C. Schilling, "Reduced Density Matrix Functional Theory for Bosons", *Phys. Rev. Lett.* **124**, 180603 (2020), DOI: 10.1103/PhysRevLett.124.180603, arXiv:2002.06943. Verified: fetched https://export.arxiv.org/api/query?id_list=2002.06943, 2026-12-13.
16. J. Liebert and C. Schilling, "Functional Theory for Bose-Einstein Condensates", *Phys. Rev. Research* **3**, 013282 (2021), DOI: 10.1103/PhysRevResearch.3.013282, arXiv:2010.06634. Verified: fetched https://export.arxiv.org/api/query?id_list=2010.06634, 2026-12-13.

## Queries for the author

1. **P4 — Timeline of separability NP-hardness.** The text says it was "already known at the time" (towards the end of your PhD) that separability was NP-hard. Gurvits's proof of weak-membership NP-hardness first appeared in March 2002 (`quant-ph/0201022v2`, published at STOC 2003, `quant-ph/0303055`), with strong NP-hardness following in Gharibian (2010, `arXiv:0810.4507`). If "at the time" covers 2002–2004, this fits; if you started earlier in your PhD, it may be slightly anachronistic. *Suggestion:* confirm the timing, or soften to "It soon became known [4, 5] that..." if you started before 2002.
2. **P7 — Missing lecture-video link and Werner references.** "the videos are here" needs a URL only you can supply; also, "around 2010–2015" refers to when you learnt Werner's mean-field and fluctuation theory, whereas [9–11] are his classic 1989–1992 papers. *Suggestion:* insert your symplectic geometry video URL at the placeholder, and confirm whether [9–11] are the intended references (or whether you also want to add a later paper, unpublished Hannover lectures, or Goderis–Verbeure–Vets for fluctuation algebras).
3. **P9 — Scope of "exactly the connections described above" and certified algorithms.** Against `NORTHSTAR.md` and `dag.md`: (a) symplectic geometry (P7) has so far yielded structural accounts rather than a roof-computing theorem (`sy-count`, `rb-symplectic`, `sy-dh`); (b) the accepted solver nodes (`al-simplex`, `al-smoothed`, `al-fast`, `al-lower`) compute proved lower- and upper-bound intervals for entanglement of formation—tight at $d = 20$ for low-rank and near-symmetric states—but generic full-rank states at $d = 20$ still have wide intervals (`[0.0389, 0.5567]` in `al-fast`), and numerical intervals are currently validated in double precision under a stated rounding model rather than independent interval arithmetic (`al-lower`, `rebit/summary.md`). *Suggestion:* keep the narrative upbeat, or add a light qualifier (e.g. "for many nontrivial cases", or note that tight certificates currently cover structured and low-rank instances) to match the repo's status.
4. **P9 — Model names and versions.** The text writes "Fable 5.2" and "Astra 6.3". `BRIEF.md` calls them "Claude Fable 5.2" and "GPT-6.3 Astra", while `dag.md` records GPT-6.2 Astra on waves 1–6 (including `al-*`) and GPT-6.3 Astra on the draft `mc-free`. *Suggestion:* confirm whether to keep the short names "Fable 5.2" and "Astra 6.3", spell out the full names, or also mention Astra 6.2.
5. **P10 — "two rebits" vs "one rebit".** The text calls the running example "two rebits", where everything can be visualised and the moments form a Toeplitz matrix. In `README.md`, `NORTHSTAR.md`, and `rebit/summary.md`, the visualisable disc/circle running example with Toeplitz moment matrices (`rb-toeplitz`) is **one rebit** (one real qubit), whose entropy cost equals the entanglement of formation of real two-qubit states on $\operatorname{span}\{|00\rangle, |11\rangle\}$ (`rb-formation`); the full two-rebit state space is nine-dimensional. *Suggestion:* replace "two rebits" with "one rebit (whose entropy cost gives the entanglement of formation of real two-qubit states on $\operatorname{span}\{|00\rangle, |11\rangle\}$)".
6. **P10 — "only one thing breaks (the moments no longer form a Toeplitz matrix)".** In higher dimensions—even on the single-qubit Bloch sphere (`rb-beyond`, `qb-moments`, both accepted)—what fundamentally breaks at degree $\ge 4$ is not merely the Toeplitz form, but that finite-degree moment positivity (even with PPT) is no longer sufficient for representability by a probability measure (equivalently, nonnegative polynomials are no longer sums of squares at fixed degree). *Suggestion:* sharpen the parenthetical, e.g. "(finite-degree moment positivity is no longer sufficient, as it is for a Toeplitz matrix on the circle)".
7. **L1 — "nonnegative functions" vs probability measures.** By `rf-duality` and `rb-toeplitz` (both accepted), optimal convex-roof ensembles are in general finite discrete (atomic) probability measures; on the circle, for non-affine polynomial costs, no optimal ensemble has a density function. *Suggestion:* replace "nonnegative functions" with "probability measures" (or "nonnegative measures, including discrete ones").
8. **L6 — $L^2(\mathbb{CP}^{d-1})$ isomorphism and "$(0+1)$-dimensional quantum field theory on $\mathbb{CP}^{d-1}$".** By `fd-fock` (accepted) and `NORTHSTAR.md` (steps 3–4): (a) $L^2(\mathbb{CP}^{d-1})$ is isomorphic not to the full single-species bosonic Fock space over $\mathbb{C}^d$, but to the charge-zero, pair-free subspace of the doubled Fock space over $\mathbb{C}^d \oplus \overline{\mathbb{C}^d}$ (while roofs are controlled in uniform norm by $N$-boson observables on $\mathrm{Sym}^N(\mathbb{C}^d)$); (b) "a $(0+1)$-dimensional quantum field theory on $\mathbb{CP}^{d-1}$" could be misread as a field with spatial domain $\mathbb{CP}^{d-1}$ or a sigma model, whereas `NORTHSTAR.md` specifies a second-quantised $d$-mode Bose system (no space dimension) with classical phase space $\mathbb{CP}^{d-1}$. *Suggestion:* note the neutral, pair-free doubled Fock space and rephrase "on $\mathbb{CP}^{d-1}$" as "with classical phase space $\mathbb{CP}^{d-1}$".
9. **L8–L9 — "bosonic density functional theory" (DFT) vs bosonic RDMFT.** Because the constraint fixes the one-particle reduced density matrix $\rho$ rather than a spatial density, the problem proved in `bo-lift` is strictly a bosonic *reduced density matrix functional theory* (RDMFT) [15, 16]. *Suggestion:* keep "bosonic DFT" if you prefer the broader term, or write "bosonic reduced density matrix functional theory (RDMFT)" for precision.
