## Edited text

Here is the story of this project.

I started my PhD studies in applied mathematics. My PhD project was focussed on free-surface problems in fluid mechanics, largely because, at the time, this seemed like the most interesting area of mathematics studied at the University of Queensland. (It had to be mathematics because I didn't fulfil the prerequisites for a degree in physics, having actively avoided experimental physics.) After a series of events (my supervisor left for another university), I ended up a waif and stray and was adopted by Gerard Milburn. As it happened, Michael Nielsen arrived at UQ soon after and accepted the role of supervisor for my remaining studies.

Thus it was, towards the end of my PhD project, that I ended up working on entanglement measures. The reason is fairly simple: this was the hottest area in quantum information theory at the time, and many people said it was challenging. Overconfident and inexperienced, I immediately decided to work on what I perceived to be the most difficult problem, namely, calculating entanglement measures. The entanglement measure du Jour was the entanglement of formation [1] and, although the pure-state case was completely settled, the mixed-state case was wildly difficult. The most consequential result in this space was the analytic formula of Bill Wootters for the entanglement of formation of an arbitrary mixed state of two qubits [2].

Full of arrogance, I threw myself at this problem and spent many days trying one approach after another. It was already known that a general, analytic, easy-to-compute formula was off the table, as the separability problem was NP-hard [3]. Nevertheless, one could imagine a variety of scenarios where progress might be made. One observation that seemed too important to ignore was that the space of pure states for qudits (and hence pairs thereof) was complex projective space, which is a central object in algebraic geometry. I was dying for an excuse to combine algebraic or differential geometry with quantum information theory. This was the height of string theory, and Witten and coworkers were much in the media, celebrated for combining geometry with string theory [4]. I wanted a bit of that.

I had to admit, however, that the marriage wasn't perfect. My command of the mathematical foundations was clumsy and inexperienced and naive, and so it was hard for me to actually push the idea very far. Nevertheless, I gained some personal insight into the problem. I thought it was fascinating that the generalised Bloch sphere (the "Poincaré sphere") in higher dimensions was the common zero locus of a bunch of quadratic equations [5]. Combine this with the simple observation that an entanglement measure like the entanglement of formation is a convex roof [6]. That is to say, its value at an interior point is the minimum average value achieved by the pure-state function over all convex combinations of pure boundary points whose barycentre is the point in question. This, in turn, was equivalent to computing the largest convex function over the full volume of the Poincaré sphere which agreed with a given function on the pure-state boundary.

I noticed, and was convinced it was important, that one way to do this might be to take the set of all functions that vanished on the pure-state boundary (known as the ideal of the variety) and add them to a given guess for the entanglement, then try to find the best linear combination that was still convex. This kind of worked, but my experiments were disappointing enough that I eventually gave up on this line of attack. The results I could find, such as they are, I recorded in the paper quant-ph/0402055 [5]. It was a disheartening episode. The payoff was so small compared with what I'd expected that I felt rather burnt and was repelled from pursuing entanglement measures for a long time afterwards. This was also a period when the entanglement gold rush dried up, and most authors moved on to greener pastures. In my case, I moved to tensor networks, which have turned out, in the meantime, to be a very fertile area.

Nevertheless, as the years passed, shadows and hints that somehow *something* about my initial naive ideas was correct never left me. These flashbacks were most intense when I learnt about symplectic geometry (I volunteered to teach the subject to force myself to learn it — the videos are here [VIDEO LINK TO COME]) and when I learnt about the rigorous theory of mean-field limits [7] and fluctuations [8] from Reinhard Werner around 2010–2015.

By then, entanglement theory was positively retro and hardly seemed worth revisiting, as all the excitement had moved to tensor networks.

I never really expected to come back to my old PhD white whale. But then the summer of AI 2026 happened, and the extraordinary capabilities of frontier models kept improving and improving. So the other day I thought, why not? Fable 5.2 had been around for a while, and then Astra 6.3 was released. They are exceptionally capable models. With a little bit of quota left over, I revisited the problem of computing entanglement via the convex roof to see what could be made of all those dormant thoughts. As it happens, quite a lot. To my rather great personal satisfaction, it turns out you can use exactly the connections described above to understand convex roofs and calculate them for somewhat nontrivial cases. In particular, it was perfectly possible to devise the algorithm I'd dreamt of, one that would compute the entanglement of formation and certify both a lower and an upper bound.

This project is the result. Essentially all the ideas can be understood in terms of a very simple running example, that of two rebits. Here everything can be visualised, and the equations solved. The higher-dimensional situation is more intricate, but only one thing breaks (the moments no longer form a Toeplitz matrix as they do on the circle [9]), which is why we lose an easy bound. But the underlying structure is the same.

(1) A convex decomposition of a density operator is equivalent to a probability distribution on the complex projective space $\mathbb{CP}^{d-1}$ (which is the space of all pure states of a quantum $d$-level system). Our search space is thus non-negative functions on $\mathbb{CP}^{d-1}$ whose barycentre is the density matrix in question.

(2) A pure-state entanglement measure is a function on $\mathbb{CP}^{d-1}$.

(3) A convex roof (i.e. a mixed-state entanglement measure) is thus the minimum average pure-state entanglement over all probability distributions whose barycentre is the density matrix in question.

(4) We can obtain a convex roof with an infinite-dimensional linear programme.

(5) Convex duality furnishes lower bounds [10].

(6) The space of square-integrable functions on $\mathbb{CP}^{d-1}$ just happens to be isomorphic to a bosonic system, namely, a $(0+1)$-dimensional quantum field theory on $\mathbb{CP}^{d-1}$.

(7) Thus, our search space is also interpretable as a quantum field problem.

(8) Indeed, this field problem turns out to be a bosonic density functional theory (DFT).

(9) By studying this bosonic DFT, we also get some insight from methods for minimising the energy of a fictitious system associated to the pure-state entanglement measure [11].

## Changes

| # | Where | Original | Edited | Kind | Why |
|---|---|---|---|---|---|
| 1 | P2 | problems in fluid mechanics largely | problems in fluid mechanics, largely | punctuation | Separate the reason for choosing the subject. |
| 2 | P2 | fulfill the prequisites | fulfil the prerequisites | spelling | British spelling and a missing syllable. |
| 3 | P2 | physics as I actively avoided | physics, having actively avoided | clarity | Untangle the two reasons. |
| 4 | P2 | (supervisor left for another university) I | (my supervisor left for another university), I | grammar | Supply the missing determiner and close the introductory phrase. |
| 5 | P2 | As it happened Michael Nielsen arrived at UQ soon after, and | As it happened, Michael Nielsen arrived at UQ soon after and | punctuation | Set off the introduction and join the two verbs. |
| 6 | P3 | Overconfident, and inexperienced, | Overconfident and inexperienced, | punctuation | Keep the paired adjectives together. |
| 7 | P3 | du Jour at the time | du Jour | repetition | The preceding sentence already dates the fashion. |
| 8 | P3 | formation and, | formation [1] and, | reference | Cite the definition. |
| 9 | P3 | pure state case was completely settled, the mixed state case | pure-state case was completely settled, the mixed-state case | punctuation | Hyphenate both compound modifiers. |
| 10 | P3 | general 2-qubit mixed-state entanglement | the entanglement of formation of an arbitrary mixed state of two qubits | clarity | Name the quantity Wootters calculated. |
| 11 | P3 | two qubits. | two qubits [2]. | reference | Cite the formula. |
| 12 | P4 | Full of arrogance I | Full of arrogance, I | punctuation | Mark the introductory phrase. |
| 13 | P4 | problem, and spent many days trying multiple approaches at the problem. | problem and spent many days trying one approach after another. | repetition | Avoid repeating “the problem”. |
| 14 | P4 | already known at the time | already known | repetition | “Already” does the work. |
| 15 | P4 | general analytic easy to compute formula | general, analytic, easy-to-compute formula | punctuation | Separate the adjectives and group the compound modifier. |
| 16 | P4 | NP hard | NP-hard | punctuation | Hyphenate the term. |
| 17 | P4 | NP-hard. | NP-hard [3]. | reference | Cite Gurvits’s weak membership theorem. |
| 18 | P4 | One observation at the time, that seemed too important to ignore, was | One observation that seemed too important to ignore was | repetition | Drop another time marker and keep the defining clause together. |
| 19 | P4 | qudits, (and hence pairs thereof) | qudits (and hence pairs thereof) | punctuation | Remove the comma before the parenthesis. |
| 20 | P4 | dying to somehow have a reason | dying for an excuse | clarity | Keep the eagerness and shorten the phrase. |
| 21 | P4 | were much in the media, and they attracted much celebration | were much in the media, celebrated | repetition | Remove the repeated “much” and “and”. |
| 22 | P4 | geometry with string theory. | geometry with string theory [4]. | reference | Give an example of Witten’s work. |
| 23 | P5 | the equation for the generalised | the generalised | grammar | The sphere itself is the zero locus. This also avoids repeating “equation”. |
| 24 | P5 | bloch sphere (the "Poincare sphere") | Bloch sphere (the "Poincaré sphere") | spelling | Capitalise Bloch and restore the accent. |
| 25 | P5 | quadratic equations. | quadratic equations [5]. | reference | Point to the author’s construction. |
| 26 | P5 | is a convex roof, | is a convex roof [6], | reference | Cite the convex roof construction. |
| 27 | P5 | [6], that is to say, | [6]. That is to say, | punctuation | Break up the long sentence. |
| 28 | P5 | whose barycentre was | whose barycentre is | grammar | Match the present tense of the definition. |
| 29 | P5 | volume of the Poincare sphere | volume of the Poincaré sphere | spelling | Restore the accent. |
| 30 | P6 | entanglement, and try and solve for | entanglement, then try to find | clarity | Make the last step easier to follow. |
| 31 | P6 | kind-of worked | kind of worked | punctuation | No hyphen in the adverbial phrase. |
| 32 | P6 | gave up and discarded this line of attack | gave up on this line of attack | repetition | Say it once. |
| 33 | P6 | The results that I could find, such as they are, I eventually recorded | The results I could find, such as they are, I recorded | repetition | Avoid a second “eventually”. |
| 34 | P6 | quant-ph/0402055. | quant-ph/0402055 [5]. | reference | Reuse the paper cited for the quadrics. |
| 35 | P6 | This was, in the end, a rather disheartening episode: the payoff was so minor vs my expectations | It was a disheartening episode. The payoff was so small compared with what I'd expected | repetition | Remove a repeated “rather” and the shorthand comparison. |
| 36 | P6 | afterward. | afterwards. | spelling | Use the usual British form. |
| 37 | P6 | a period where | a period when | grammar | Use a temporal relative. |
| 38 | P6 | moved onto greener | moved on to greener | spelling | Keep the phrasal verb “move on” together. |
| 39 | P6 | I moved to tensor networks, which has turned out, in the meantime, to be a very fertile area. | I moved to tensor networks, which have turned out, in the meantime, to be a very fertile area. | grammar | Agree with the plural antecedent. |
| 40 | P7 | shadows, and hints, that | shadows and hints that | punctuation | Let the subject run into its defining clause. |
| 41 | P7 | teach this subject as a way to force myself to learn about it | teach the subject to force myself to learn it | repetition | Shorten the aside without losing the joke. |
| 42 | P7 | learn it, the videos | learn it — the videos | punctuation | Repair the comma splice. |
| 43 | P7 | videos are here | videos are here [VIDEO LINK TO COME] | reference | Reserve the author’s link. |
| 44 | P7 | ), and also again when | ) and when | repetition | “Also” and “again” duplicate the conjunction. |
| 45 | P7 | rigourous | rigorous | spelling | Correct the adjective. |
| 46 | P7 | mean-field limits and fluctuations | mean-field limits [7] and fluctuations [8] | reference | Give a source for each topic. |
| 47 | P7 | 2010-2015 | 2010–2015 | punctuation | Use an en dash for the range. |
| 48 | P8 | By then entanglement theory was positively retro, and | By then, entanglement theory was positively retro and | punctuation | Set off the opener and join the predicates. |
| 49 | P9 | released: they | released. They | punctuation | Give the verdict its own sentence. |
| 50 | P9 | left over I | left over, I | punctuation | Mark the introductory phrase. |
| 51 | P9 | convex roof, and explored what could be made of all those dormant thoughts. As it happens, a lot can still be made of these ideas. | convex roof to see what could be made of all those dormant thoughts. As it happens, quite a lot. | repetition | Keep the punchline without repeating the question. |
| 52 | P9 | personal satisfaction it | personal satisfaction, it | punctuation | Set off the opening phrase. |
| 53 | P9 | convex roofs, and also calculate | convex roofs and calculate | repetition | The conjunction suffices. |
| 54 | P9 | the dream of an algorithm to compute | it was perfectly possible to devise the algorithm I'd dreamt of, one that would compute | clarity | Make the algorithm the object of the dream. |
| 55 | P9 | entanglement formation | entanglement of formation | grammar | Supply the missing preposition. |
| 56 | P9 | supply a lower and upper bound certificate was well possible | certify both a lower and an upper bound | clarity | Make clear what the algorithm certifies. |
| 57 | P10 | Essentially all the ideas can all | Essentially all the ideas can | repetition | Remove the doubled “all”. |
| 58 | P10 | example, that of 2 rebits | example, that of two rebits | clarity | Spell out the number as in P3. |
| 59 | P10 | a Toeplitz matrix) | a Toeplitz matrix as they do on the circle [9]) | reference | Cite the circle result and identify its scope. |
| 60 | P10 | But the underlying structure is the same: | But the underlying structure is the same. | punctuation | End the lead-in as a sentence. |
| 61 | L1 | decomposition for | decomposition of | grammar | Use the usual preposition. |
| 62 | L1 | CP^d (which | $\mathbb{CP}^{d-1}$ (which | fact | Rays in a d-dimensional space have projective dimension d − 1. |
| 63 | L1 | quantum d-level | quantum $d$-level | clarity | Typeset the variable consistently. |
| 64 | L1 | (positive nonnegative) functions | non-negative functions | repetition | Remove the doubled qualifier, retaining the weaker condition. |
| 65 | L1 | CP^d whose | $\mathbb{CP}^{d-1}$ whose | fact | Use the same projective dimension throughout. |
| 66 | L2 | CP^d | $\mathbb{CP}^{d-1}$ | fact | Match L1. |
| 67 | L2 | $\mathbb{CP}^{d-1}$ | $\mathbb{CP}^{d-1}$. | punctuation | Finish the sentence. |
| 68 | L3 | (i.e., mixed-state entanglement measure) | (i.e. a mixed-state entanglement measure) | grammar | Supply the article. |
| 69 | L3 | a minimum over all probability distributions whose barycentre is the density matrix in question of the average pure-state entanglement wrt the probability distribiution. | the minimum average pure-state entanglement over all probability distributions whose barycentre is the density matrix in question. | repetition | Avoid repeating “probability distribution” and bring “minimum” next to “average”. |
| 70 | L4 | Thus we | We | repetition | Avoid repeating “thus”. |
| 71 | L4 | infinite dimensional | infinite-dimensional | punctuation | Hyphenate the compound adjective. |
| 72 | L5 | lower bounds via the dual | lower bounds | repetition | Duality already names the method. |
| 73 | L5 | lower bounds. | lower bounds [10]. | reference | Cite the dual approach to entanglement bounds. |
| 74 | L6 | (square integrable) | square-integrable | punctuation | Hyphenate the modifier and remove unnecessary brackets. |
| 75 | L6 | on CP^d just | on $\mathbb{CP}^{d-1}$ just | fact | Match L1. |
| 76 | L6 | (0+1)-dimensional | $(0+1)$-dimensional | clarity | Typeset the dimension consistently. |
| 77 | L6 | on CP^d. | on $\mathbb{CP}^{d-1}$. | fact | Match L1. |
| 78 | L8 | density functional theory. | density functional theory (DFT). | clarity | Introduce the abbreviation used in L9. |
| 79 | L9 | this bosonic DFT we | this bosonic DFT, we | punctuation | Mark the introductory phrase. |
| 80 | L9 | we also obtain insights by looking at methods to minimise | we also get some insight from methods for minimising | repetition | Remove the second “by” construction. |
| 81 | L9 | fictious | fictitious | spelling | Correct the spelling. |
| 82 | L9 | pure-state entanglement measure. | pure-state entanglement measure [11]. | reference | Cite the related constrained minimisation for polynomial costs. |

## References

1. Charles H. Bennett, David P. DiVincenzo, John A. Smolin and William K. Wootters, “Mixed State Entanglement and Quantum Error Correction”, *Physical Review A* **54**, 3824–3851 (1996), §2. arXiv:quant-ph/9604024. Verified: fetched <https://arxiv.org/abs/quant-ph/9604024> and <https://arxiv.org/pdf/quant-ph/9604024>, 2026-12-13.
2. William K. Wootters, “Entanglement of Formation of an Arbitrary State of Two Qubits”, *Physical Review Letters* **80**, 2245–2248 (1998). arXiv:quant-ph/9709029. Verified: fetched <https://arxiv.org/abs/quant-ph/9709029>, 2026-12-13.
3. Leonid Gurvits, “Quantum Matching Theory (with new complexity theoretic, combinatorial and topological insights on the nature of the Quantum Entanglement)”, preprint (2002), Theorem 6.9. arXiv:quant-ph/0201022. Verified: fetched <https://arxiv.org/abs/quant-ph/0201022> and <https://arxiv.org/pdf/quant-ph/0201022>, 2026-12-13.
4. Edward Witten, “Phases of $N=2$ Theories in Two Dimensions”, *Nuclear Physics B* **403**, 159–222 (1993). arXiv:hep-th/9301042. Verified: fetched <https://arxiv.org/abs/hep-th/9301042>, 2026-12-13.
5. Tobias J. Osborne, “Convex Hulls of Varieties and Entanglement Measures Based on the Roof Construction”, *Quantum Information and Computation* **7**(3), 209–227 (2007), especially §3. arXiv:quant-ph/0402055. Verified: fetched <https://arxiv.org/abs/quant-ph/0402055> and <https://arxiv.org/pdf/quant-ph/0402055>, 2026-12-13.
6. Armin Uhlmann, “Roofs and Convexity”, *Entropy* **12**, 1799–1832 (2010), §§2–3. arXiv:1108.3218. Verified: fetched <https://arxiv.org/abs/1108.3218>, 2026-12-13.
7. Lauritz van Luijk, Alexander Stottmeister and Reinhard F. Werner, “Convergence of Dynamics on Inductive Systems of Banach Spaces”, preprint (2023), §7.2, a later account of the mean-field limit. arXiv:2306.16063. Verified: fetched <https://arxiv.org/abs/2306.16063> and <https://arxiv.org/pdf/2306.16063>, 2026-12-13.
8. Michael Keyl, Jukka Kiukas and Reinhard F. Werner, “Schwartz operators”, preprint (2015), on convergence of fluctuation operators. arXiv:1503.04086. Verified: fetched <https://arxiv.org/abs/1503.04086> and <https://arxiv.org/pdf/1503.04086>, 2026-12-13.
9. Zai Yang and Lihua Xie, “Frequency-Selective Vandermonde Decomposition of Toeplitz Matrices with Applications”, preprint (2016, revised 2017), on the classical decomposition and the moment problem on the circle. arXiv:1605.02431. Verified: fetched <https://arxiv.org/abs/1605.02431> and <https://arxiv.org/pdf/1605.02431>, 2026-12-13.
10. O. Gühne, M. Reimpell and R. F. Werner, “Estimating entanglement measures in experiments”, *Physical Review Letters* **98**, 110502 (2007), eqs. (5)–(8). arXiv:quant-ph/0607163. Verified: fetched <https://arxiv.org/abs/quant-ph/0607163> and <https://arxiv.org/pdf/quant-ph/0607163>, 2026-12-13.
11. Géza Tóth, Tobias Moroder and Otfried Gühne, “Evaluation of convex roof entanglement measures”, *Physical Review Letters* **114**, 160501 (2015), eq. (10) for the constrained minimum over symmetric, fully separable states. arXiv:1409.3806. Verified: fetched <https://arxiv.org/abs/1409.3806> and <https://arxiv.org/pdf/1409.3806>, 2026-12-13.

## Queries for the author

1. **P4.** Does “already known” fit the dates of your PhD work? Gurvits’s preprint [3] first appeared in January 2002. If you started earlier, I’d say “It turned out”. The theorem concerns weak membership as the dimensions grow. I’d qualify “off the table” with “assuming P ≠ NP” and specify efficient evaluation to the required precision.
2. **P5.** Does “pure-state boundary” mean just the extreme points? In higher dimensions there are mixed boundary points too. I’d use “the set of pure states” and “the convex hull of the Poincaré sphere” for the two sets in [5].
3. **P6.** Were the functions you tried polynomials? “The ideal of the variety” normally means the polynomials vanishing on it. If so, I’d replace “all functions” with “all polynomials”.
4. **P7.** Please supply the lecture video URL. I’d link “here” and remove the placeholder. References [7] and [8] illustrate the mathematics. If you have particular notes from Werner in mind, I’d cite those too.
5. **P10.** Did you mean one rebit, or the real two-qubit example supported on the span of $|00\rangle$ and $|11\rangle$? The running example in `rebit/summary.md` is one disc. I’d say “one rebit” and mention the embedding only if intended.
6. **P10.** Is “only one thing breaks” meant just for the moment method? The accepted `qb-moments` result gives an exact test through degree three on the sphere and a counterexample at degree four. I’d say “we lose the simple Toeplitz test” and identify which bound you mean.
7. **L1–L3.** Should “non-negative functions” be “probability measures”? Densities miss point masses, including the only preparation of a pure state. I’d use “probability measures” throughout, as in `fd-ensembles` and `rf-duality`, and specify a continuous pure-state cost for the minimum.
8. **L6.** Do you want to name the precise space? The accepted `fd-fock` identifies square-integrable functions with the charge-zero, pair-free sector of a doubled Fock space. I’d name that sector and clarify that the field is a second-quantised many-body system.
9. **L7–L9.** Which minimisation do you mean by bosonic DFT? For polynomial costs the equality in `bo-lift` requires mixtures of condensates [11]. Allowing all fixed-marginal bosonic states gives a lower bound that can be strict at finite particle number. I’d distinguish the exact constraint from the limiting formulation for formation (`bo-formation`). The general `fd-field` entry remains open.
