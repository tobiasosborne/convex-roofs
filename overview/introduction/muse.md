## Edited text

Here is the story of this project.

I started my PhD studies in applied mathematics. My PhD project was focussed on free-surface problems in fluid mechanics largely because, at the time, this seemed like the most interesting area of mathematics studied at the University of Queensland. (It had to be mathematics because I didn't fulfil the prerequisites for a degree in physics as I actively avoided experimental physics.) After a series of events (supervisor left for another university), I ended up a waif and stray and was adopted by Gerard Milburn. As it happened, Michael Nielsen arrived at UQ soon after, and accepted the role of supervisor for my remaining studies.

Thus it was, towards the end of my PhD project, that I ended up working on entanglement measures. The reason is fairly simple: this was the hottest area in quantum information theory at the time, and many people said it was challenging. Overconfident and inexperienced, I immediately decided to work on what I perceived to be the most difficult problem, namely, calculating entanglement measures. The entanglement measure du jour at the time was the entanglement of formation [1] and, although the pure-state case was completely settled, the mixed state case was wildly difficult. The most consequential result in this space was the analytic formula of Bill Wootters for general 2-qubit mixed-state entanglement [2].

Full of arrogance I threw myself at this problem, and spent many days trying multiple approaches. It was already known at the time that a general analytic easy-to-compute formula was off the table, as the separability problem was NP-hard [3, 4]. Nevertheless, one could imagine a variety of scenarios where progress might be made. One observation at the time that seemed too important to ignore was that the space of pure states for qudits (and hence pairs thereof) was complex projective space, which is a central object in algebraic geometry. I was dying to somehow have a reason to combine algebraic or differential geometry with quantum information theory. This was the height of string theory, and Witten and coworkers were much in the media, and they attracted much celebration for combining geometry with string theory. I wanted a bit of that.

I had to admit, however, that the marriage wasn't perfect. My command of the mathematical foundations was clumsy and inexperienced and naive, and so it was hard for me to actually push the idea very far. Nevertheless, I gained some personal insight into the problem. I thought it was fascinating that the equation for the generalised Bloch sphere (the "Poincaré sphere") in higher dimensions was the common zero locus of a bunch of quadratic equations. Combine this with the simple observation that an entanglement measure like the entanglement of formation is a convex roof [5], that is to say, its value at an interior point is the minimum average value achieved by the pure-state function over all convex combinations of pure boundary points whose barycentre is the point in question. This, in turn, is equivalent to computing the largest convex function over the full volume of the Poincaré sphere which agrees with a given function on the pure-state boundary.

I noticed, and was convinced it was important, that one way to do this might be to take the set of all functions that vanished on the pure-state boundary (known as the ideal of the variety) and add them to a given guess for the entanglement, and try and solve for the best linear combination that was still convex. This kind of worked, but my experiments were disappointing enough that I eventually gave up and discarded this line of attack. The results that I could find, such as they are, I eventually recorded in the paper quant-ph/0402055 [6]. This was, in the end, a rather disheartening episode: the payoff was so minor against my expectations that I felt rather burnt and was repelled from pursuing entanglement measures for a long time afterward. This was also a period where the entanglement gold rush dried up, and most authors moved on to greener pastures. In my case, I moved to tensor networks, which has turned out, in the meantime, to be a very fertile area.

Nevertheless, as the years passed, shadows and hints that somehow *something* about my initial naive ideas was correct never left me. These flashbacks were most intense when I learnt about symplectic geometry (I volunteered to teach this subject as a way to force myself to learn about it, the videos are here [link to be supplied by the author]), and again when I learnt about the rigorous theory of mean-field limits and fluctuations from Reinhard Werner [7, 8] around 2010–2015.

By then entanglement theory was positively retro, and hardly seemed worth revisiting, as all the excitement had moved to tensor networks.

I never really expected to come back to my old PhD white whale. But then the summer of AI 2026 happened, and the extraordinary capabilities of frontier models kept improving. So the other day I thought, why not? Fable 5.2 had been around for a while, and then Astra 6.3 was released: they are exceptionally capable models. With a little bit of quota left over I revisited the problem of computing entanglement via the convex roof, and explored what could be made of all those dormant thoughts. As it happens, a lot can still be made of these ideas. To my rather great personal satisfaction, it turns out you can use exactly the connections described above to understand convex roofs, and also calculate them for somewhat non-trivial cases. In particular, the dream of an algorithm to compute the entanglement of formation and supply a lower- and upper-bound certificate was well possible.

This project is the result. Essentially all the ideas can be understood in terms of a very simple running example, that of 2 rebits. Here everything can be visualised, and the equations solved. The higher-dimensional situation is more intricate, but only one thing breaks (the moments no longer form a Toeplitz matrix), which is why we lose an easy bound. But the underlying structure is the same:

(1) A convex decomposition for a density operator is equivalent to a probability distribution on the complex projective space CP^{d-1} (which is the space of all pure states of a quantum d-level system) [9]. Our search space is thus (nonnegative) functions on CP^{d-1} whose barycentre is the density matrix in question.
(2) A pure-state entanglement measure is a function on CP^{d-1}.
(3) A convex roof (i.e., mixed-state entanglement measure) is thus a minimum over all probability distributions whose barycentre is the density matrix in question, of the average pure-state entanglement with respect to the probability distribution.
(4) Thus we can obtain a convex roof as an infinite-dimensional linear programme.
(5) Convex duality furnishes lower bounds via the dual.
(6) The space of (square-integrable) functions on CP^{d-1} just happens to be isomorphic to a bosonic system, namely, a (0+1)-dimensional quantum field theory on CP^{d-1}.
(7) Thus, our search space is also interpretable as a quantum field problem.
(8) Indeed, this field problem turns out to be a bosonic density functional theory (DFT) [10].
(9) By studying this bosonic DFT we also gain insights from methods to minimise the energy of a fictitious system associated with the pure-state entanglement measure.

## Changes

| # | Where | Original | Edited | Kind | Why |
|---|---|---|---|---|---|
| 1 | P2 | fulfill the prequisites | fulfil the prerequisites | spelling | British spelling; typo |
| 2 | P2 | another university) I ended | another university), I ended | punctuation | Comma after parenthesis |
| 3 | P2 | As it happened Michael | As it happened, Michael | punctuation | Comma after introductory phrase |
| 4 | P3 | Overconfident, and inexperienced | Overconfident and inexperienced | punctuation | Superfluous comma removed |
| 5 | P3 | du Jour | du jour | spelling | French phrase takes lower case |
| 6 | P3 | the entanglement of formation and | the entanglement of formation [1] and | reference | Source for the measure |
| 7 | P3 | the pure state case | the pure-state case | punctuation | Hyphen, as elsewhere |
| 8 | P3 | mixed-state entanglement. | mixed-state entanglement [2]. | reference | Wootters' two-qubit formula |
| 9 | P4 | trying multiple approaches at the problem | trying multiple approaches | repetition | "Problem" already named |
| 10 | P4 | easy to compute formula | easy-to-compute formula | punctuation | Compound adjective hyphenated |
| 11 | P4 | was NP hard | was NP-hard | punctuation | Standard hyphenation |
| 12 | P4 | was NP hard. | was NP-hard [3, 4]. | reference | Separability hardness, then and strengthened |
| 13 | P4 | at the time, that seemed too important to ignore, was | at the time that seemed too important to ignore was | punctuation | Restrictive clause takes no commas |
| 14 | P4 | for qudits, (and hence | for qudits (and hence | punctuation | No comma before parenthesis |
| 15 | P5 | generalised bloch sphere (the "Poincare sphere") | generalised Bloch sphere (the "Poincaré sphere") | spelling | Proper names |
| 16 | P5 | is a convex roof, that is | is a convex roof [5], that is | reference | Source for convex roofs |
| 17 | P5 | whose barycentre was the point | whose barycentre is the point | grammar | Present tense for a definition |
| 18 | P5 | was equivalent to computing … which agreed | is equivalent to computing … which agrees | grammar | Tense agrees with definition |
| 19 | P5 | volume of the Poincare sphere | volume of the Poincaré sphere | spelling | Proper name |
| 20 | P6 | This kind-of worked | This kind of worked | punctuation | No hyphens needed adverbially |
| 21 | P6 | the paper quant-ph/0402055. | the paper quant-ph/0402055 [6]. | reference | Author's paper, title in list |
| 22 | P6 | so minor vs my expectations | so minor against my expectations | clarity | Abbreviation spelt out |
| 23 | P6 | moved onto greener pastures | moved on to greener pastures | grammar | "On to" for movement onward |
| 24 | P7 | shadows, and hints, that somehow | shadows and hints that somehow | punctuation | Superfluous commas removed |
| 25 | P7 | the videos are here | the videos are here [link to be supplied by the author] | reference | Only author has the link |
| 26 | P7 | and also again when | and again when | repetition | "Also" and "again" duplicate |
| 27 | P7 | rigourous theory | rigorous theory | spelling | Typo |
| 28 | P7 | from Reinhard Werner around | from Reinhard Werner [7, 8] around | reference | Werner's mean-field work |
| 29 | P7 | 2010-2015 | 2010–2015 | punctuation | En dash for a range |
| 30 | P9 | kept improving and improving | kept improving | repetition | Word repeated |
| 31 | P9 | personal satisfaction it turns out | personal satisfaction, it turns out | punctuation | Comma after introductory phrase |
| 32 | P9 | somewhat nontrivial cases | somewhat non-trivial cases | spelling | British hyphenation |
| 33 | P9 | compute the entanglement formation | compute the entanglement of formation | fact | Name of the measure |
| 34 | P9 | a lower and upper bound certificate | a lower- and upper-bound certificate | punctuation | Compound adjectives hyphenated |
| 35 | P10 | all the ideas can all be understood | all the ideas can be understood | repetition | "All" doubled |
| 36 | L1 | space CP^d … functions on CP^d | space CP^{d-1} … functions on CP^{d-1} | fact | Pure states of C^d; off by one |
| 37 | L1 | quantum d-level system). | quantum d-level system) [9]. | reference | Ensembles of a density matrix |
| 38 | L1 | (positive nonnegative) functions | (nonnegative) functions | repetition | "Positive" duplicates "nonnegative" here |
| 39 | L2 | a function on CP^d | a function on CP^{d-1} | fact | As row 36 |
| 40 | L2 | on CP^d (3) | on CP^{d-1}. (3) | punctuation | Full stop missing |
| 41 | L3 | matrix in question of the average | matrix in question, of the average | punctuation | Comma marks the construction |
| 42 | L3 | entanglement wrt the probability | entanglement with respect to the probability | clarity | Abbreviation spelt out |
| 43 | L3 | probability distribiution | probability distribution | spelling | Typo |
| 44 | L4 | obtain a convex roof with an | obtain a convex roof as an | clarity | Roof as a programme |
| 45 | L4 | an infinite dimensional linear programme | an infinite-dimensional linear programme | punctuation | Compound adjective hyphenated |
| 46 | L6 | (square integrable) functions | (square-integrable) functions | punctuation | Compound adjective hyphenated |
| 47 | L6 | functions on CP^d … theory on CP^d | functions on CP^{d-1} … theory on CP^{d-1} | fact | As row 36 |
| 48 | L8 | a bosonic density functional theory. | a bosonic density functional theory (DFT) [10]. | clarity | Abbreviation used in L9 defined |
| 49 | L8 | a bosonic density functional theory. | a bosonic density functional theory (DFT) [10]. | reference | Bosonic density functional theory |
| 50 | L9 | we also obtain insights by looking at methods | we also gain insights from methods | repetition | "By … by" in one sentence |
| 51 | L9 | a fictious system | a fictitious system | spelling | Typo |
| 52 | L9 | associated to the pure-state | associated with the pure-state | grammar | Usual preposition |

## References

1. C. H. Bennett, D. P. DiVincenzo, J. A. Smolin and W. K. Wootters, "Mixed State Entanglement and Quantum Error Correction", *Physical Review A* **54**, 3824–3851 (1996); arXiv:quant-ph/9604024; doi:10.1103/PhysRevA.54.3824. Verified: fetched https://arxiv.org/abs/quant-ph/9604024, 2026-12-13.
2. W. K. Wootters, "Entanglement of Formation of an Arbitrary State of Two Qubits", *Physical Review Letters* **80**, 2245–2248 (1998); arXiv:quant-ph/9709029; doi:10.1103/PhysRevLett.80.2245. Verified: fetched https://arxiv.org/abs/quant-ph/9709029, 2026-12-13.
3. L. Gurvits, "Classical deterministic complexity of Edmonds' problem and Quantum Entanglement", arXiv:quant-ph/0303055 (2003) (long version of the STOC-2003 paper, as stated on the arXiv page). Verified: fetched https://arxiv.org/abs/quant-ph/0303055, 2026-12-13.
4. S. Gharibian, "Strong NP-Hardness of the Quantum Separability Problem", *Quantum Information and Computation* **10** (3&4), 343–360 (2010); arXiv:0810.4507. Verified: fetched https://arxiv.org/abs/0810.4507, 2026-12-13.
5. A. Uhlmann, "Roofs and Convexity", *Entropy* **12**, 1799–1832 (2010); arXiv:1108.3218; doi:10.3390/e12071799. Verified: fetched https://arxiv.org/abs/1108.3218, 2026-12-13.
6. T. J. Osborne, "Convex Hulls of Varieties and Entanglement Measures Based on the Roof Construction", *Quantum Information and Computation* **7** (3), 209–227 (2007); arXiv:quant-ph/0402055. Verified: fetched https://arxiv.org/abs/quant-ph/0402055, 2026-12-13.
7. N. G. Duffield and R. F. Werner, "Local dynamics of mean-field quantum systems", *Helvetica Physica Acta* **65** (8), 1016–1054 (1992); doi:10.5169/seals-116521. Verified: fetched https://www.e-periodica.ch/digbib/view?pid=hpa-001:1992:65::1292, 2026-12-13.
8. F. Trimborn, R. F. Werner and D. Witthaut, "Quantum de Finetti theorems and mean-field theory from quantum phase space representations", *Journal of Physics A: Mathematical and Theoretical* **49** (13), 135302 (2016); doi:10.1088/1751-8113/49/13/135302. Verified: fetched https://iopscience.iop.org/article/10.1088/1751-8113/49/13/135302, 2026-12-13.
9. L. P. Hughston, R. Jozsa and W. K. Wootters, "A complete classification of quantum ensembles having a given density matrix", *Physics Letters A* **183** (1), 14–18 (1993); doi:10.1016/0375-9601(93)90880-9. Verified: fetched https://api.crossref.org/works/10.1016%2F0375-9601(93)90880-9, 2026-12-13.
10. C. L. Benavides-Riveros, J. Wolff, M. A. L. Marques and C. Schilling, "Reduced Density Matrix Functional Theory for Bosons", *Physical Review Letters* **124**, 180603 (2020); arXiv:2002.06943; doi:10.1103/PhysRevLett.124.180603. Verified: fetched https://arxiv.org/abs/2002.06943, 2026-12-13.

## Queries for the author

1. **P4, NP-hardness.** Gurvits [3] is from 2003 (and concerns weak membership, at inverse-exponential accuracy); the strong form [4] is 2010, after the work described, and separability hardness alone does not quite rule out an analytic formula for the entanglement of formation. Suggestion: confirm the dates of the attempts, and consider naming Gurvits and the weak-membership form in the text.
2. **P5, the sphere and the largest convex function.** Is "Poincaré sphere" the name you want for the higher-dimensional generalised Bloch body, and do the quadratic equations alone (without positivity or rank conditions) cut out the pure states? Also, the accepted statement in this repo (`rf-duality`) is that the roof is the largest convex function *below* the given function, and in higher dimensions the pure states are the extreme points, not the whole boundary. Suggestion: say "largest convex function below the given one, agreeing with it on the pure states", and name the body as you intend it.
3. **P7, the videos.** "The videos are here" carries the marked placeholder "[link to be supplied by the author]". Suggestion: supply the link, and perhaps the course name and year.
4. **P7, Werner.** I have cited Duffield and Werner's mean-field paper [7] and Trimborn, Werner and Witthaut [8] as Werner's published work in this area, but the text says you learnt the rigorous theory of mean-field limits and fluctuations *from* Werner around 2010–2015. Suggestion: replace or supplement [7, 8] with the lectures, notes or paper you actually learnt from, in particular for "fluctuations".
5. **P9, dates.** "The summer of AI 2026" and "the other day" sit next to Fable 5.2 and Astra 6.3; this repo's session is dated 7–8 December 2026. Suggestion: give the month (and say if "summer" is southern-hemisphere), so the sequence reads correctly later.
6. **P9, the algorithm.** "The dream of an algorithm … was well possible" reads as achieved in general. In this repo the interval-returning method and several lower-bound results are `accepted` (`al-simplex`, `al-fast`, `al-lower`), but the generic full-rank case at local dimension 20 still has a wide interval, and `al-copies` and `al-race` are drafts. Suggestion: say for which cases the certificate is now in hand, or keep the sentence explicitly as the dream restated.
7. **P10, the running example.** The text says "2 rebits", but the house example in this repo is one rebit (states in a disc, pure states on a circle); its entropy roof is the entanglement of formation of real two-qubit states on span{|00⟩, |11⟩}. Is "2 rebits" the bipartite reading you intend? Relatedly, "only one thing breaks … which is why we lose an easy bound" is stronger than the qubit work here, where exactness of the moment matrix stops at degree 4 (`qb-moments`, accepted) and other pieces are still drafts. Suggestion: settle "one rebit" against "2 rebits", and soften "only one thing breaks".
8. **L1, functions or measures.** After the first sentence, the search space is described as "(nonnegative) functions … whose barycentre is the density matrix". Probability distributions here are measures, and the optima are typically atomic, with no density (on the circle, `rb-toeplitz`, accepted). Suggestion: say "probability measures" in the second sentence of L1, reserving functions for densities where they exist.
9. **L6–L9, the bosonic chain.** As stated, L6 claims square-integrable functions "just happen to be isomorphic to a bosonic system", and L8 that the field problem "turns out to be" a bosonic density functional theory. In this repo the accepted form (`fd-fock`) is narrower — the charge-zero, pair-free part of a doubled Fock space — the assembly node `fd-field` is still `open`, and [10] is background on bosonic density functional theory, not a proof of the identification. Suggestion: mark L6–L9 as the picture or interpretation, or point to the specific nodes for the parts that are established.
