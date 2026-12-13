Here is the story of this project.

I started my PhD studies in applied mathematics. My project was focussed on free-surface problems in fluid mechanics largely because, at the time, this seemed like the most interesting area of mathematics studied at the University of Queensland. (It had to be mathematics because I didn't fulfil the prerequisites for a degree in physics, as I actively avoided experimental physics.) After a series of events (my supervisor left for another university), I ended up a waif and stray and was adopted by Gerard Milburn. As it happened, Michael Nielsen arrived at UQ soon after and accepted the role of supervisor for my remaining studies.

Thus it was, towards the end of my PhD project, that I ended up working on entanglement measures. The reason is fairly simple: this was the hottest area in quantum information theory at the time, and many people said it was challenging. Overconfident and inexperienced, I immediately decided to work on what I perceived to be the most difficult problem, namely, calculating them. The entanglement measure du jour was the entanglement of formation [1] and, although the pure-state case was completely settled [2], the mixed-state case was wildly difficult. The most consequential result in this space was the analytic formula of Bill Wootters for general two-qubit mixed-state entanglement [3].

Full of arrogance, I threw myself at this problem and spent many days trying multiple approaches. It was already known at the time that a general, analytic, easy-to-compute formula was off the table, as the separability problem was NP-hard [4, 5]. Nevertheless, one could imagine a variety of scenarios where progress might be made. One observation that seemed too important to ignore was that the space of pure states for qudits (and hence pairs thereof) is complex projective space, which is a central object in algebraic geometry. I was dying to somehow have a reason to combine algebraic or differential geometry with quantum information theory. This was the height of string theory, and Witten and coworkers were much in the media, celebrated for combining geometry with string theory. I wanted a bit of that.

I had to admit, however, that the marriage wasn't perfect. My command of the mathematical foundations was clumsy and inexperienced and naive, and so it was hard for me to actually push the idea very far. Nevertheless, I gained some personal insight into the problem. I thought it was fascinating that the generalised Bloch sphere (the "Poincaré sphere") in higher dimensions was the common zero locus of a bunch of quadratic equations. Combine this with the simple observation that an entanglement measure like the entanglement of formation is a convex roof [6, 7]: that is to say, its value at an interior point is the minimum average value achieved by the pure-state function over all convex combinations of pure boundary points whose barycentre is the point in question. This, in turn, is equivalent to computing the largest convex function over the full volume of the Poincaré sphere which agrees with a given function on the pure-state boundary.

I noticed, and was convinced it was important, that one way to do this might be to take the set of all functions that vanished on the pure-state boundary (known as the ideal of the variety), add them to a given guess for the entanglement, and try to solve for the best linear combination that was still convex. This kind of worked, but my experiments were disappointing enough that I eventually gave up and discarded this line of attack. The results that I could find, such as they are, I recorded in the paper quant-ph/0402055 [8]. This was, in the end, a rather disheartening episode: the payoff was so minor versus my expectations that I felt burnt and was repelled from pursuing entanglement measures for a long time afterwards. This was also a period when the entanglement gold rush dried up, and most authors moved on to greener pastures. In my case, I moved to tensor networks, which have turned out, in the meantime, to be a very fertile area.

Nevertheless, as the years passed, shadows and hints that somehow *something* about my initial naive ideas was correct never left me. These flashbacks were most intense when I learnt about symplectic geometry (I volunteered to teach this subject as a way to force myself to learn it; the videos are [here](https://youtube.com/playlist?list=PLDfPUNusx1EoVnrQcCRishydtNBYU6A0c)) and again when I learnt about the rigorous theory of mean-field limits [9–11] and fluctuations [12, 13] from Reinhard Werner around 2010–2015.

By then entanglement theory was positively retro and hardly seemed worth revisiting, as all the excitement had moved to tensor networks.

I never really expected to come back to my old PhD white whale. But then the summer of AI 2026 happened, and the extraordinary capabilities of frontier models kept improving and improving. So the other day I thought, why not? Fable 5.2 had been around for a while, and then Astra 6.3 was released: they are exceptionally capable models. With a little bit of quota left over, I revisited the problem of computing entanglement via the convex roof and explored what could be made of all those dormant thoughts. As it happens, a lot can still be made of these ideas. To my rather great personal satisfaction, it turns out you can use exactly the connections described above to understand convex roofs and also calculate them for somewhat nontrivial cases. In particular, the dream of an algorithm to compute the entanglement of formation and supply a lower- and upper-bound certificate was quite possible.

This project is the result. Essentially all the ideas can be understood in terms of a very simple running example, that of two rebits in a state of rank two (in the worked example, a real mixture supported on the span of $|00\rangle$ and $|11\rangle$). Such a state lives on a single rebit, whose pure states form a circle and whose mixed states fill a disc, so here everything can be visualised, and the equations solved. The higher-dimensional situation is more intricate, but the main thing that breaks is easy to name. On the circle the moments of a probability measure form a Toeplitz matrix, and for a polynomial cost the positivity of that matrix settles everything. Already on the sphere of a single qubit the matrix that takes its place is exact only up to degree three, which is why we lose an easy bound. But the underlying structure is the same:

(1) A convex decomposition of a density operator is equivalent to a probability distribution on the complex projective space $\mathbb{CP}^{d-1}$ (which is the space of all pure states of a quantum $d$-level system) [14]. Our search space is thus nonnegative functions on $\mathbb{CP}^{d-1}$ whose barycentre is the density matrix in question. (If we are being rigorous, probability measures: the best ones turn out to sit on finitely many points.)

(2) A pure-state entanglement measure is a function on $\mathbb{CP}^{d-1}$.

(3) A convex roof (i.e., a mixed-state entanglement measure) is thus the minimum of the average pure-state entanglement over all probability distributions whose barycentre is the density matrix in question.

(4) We can obtain a convex roof with an infinite-dimensional linear programme [15].

(5) Convex duality furnishes lower bounds [16, 17].

(6) The space of (square-integrable) functions on $\mathbb{CP}^{d-1}$ just happens to be isomorphic to a bosonic system, namely, a (0+1)-dimensional quantum field theory on $\mathbb{CP}^{d-1}$. To be precise, it is the part of a Fock space with two kinds of boson, one for the ket and one for the bra, in which the two come in equal numbers and no pair can annihilate.

(7) Thus, our search space is also interpretable as a quantum field problem.

(8) Indeed, this field problem turns out to be a bosonic density functional theory (DFT), of the kind in which the one-particle density matrix is held fixed [18, 19]. The convex roof is what it gives in the limit of many bosons.

(9) By studying this bosonic DFT, we also obtain insights from methods to minimise the energy of a fictitious system associated with the pure-state entanglement measure [20].

## References

1. C. H. Bennett, D. P. DiVincenzo, J. A. Smolin and W. K. Wootters, "Mixed-state entanglement and quantum error correction", *Phys. Rev. A* **54**, 3824–3851 (1996), arXiv:quant-ph/9604024.
2. C. H. Bennett, H. J. Bernstein, S. Popescu and B. Schumacher, "Concentrating partial entanglement by local operations", *Phys. Rev. A* **53**, 2046–2052 (1996), arXiv:quant-ph/9511030.
3. W. K. Wootters, "Entanglement of formation of an arbitrary state of two qubits", *Phys. Rev. Lett.* **80**, 2245–2248 (1998), arXiv:quant-ph/9709029.
4. L. Gurvits, "Quantum matching theory (with new complexity theoretic, combinatorial and topological insights on the nature of the quantum entanglement)", arXiv:quant-ph/0201022 (2002).
5. L. Gurvits, "Classical deterministic complexity of Edmonds' problem and quantum entanglement", in *Proceedings of the Thirty-Fifth Annual ACM Symposium on Theory of Computing*, pp. 10–19 (2003), arXiv:quant-ph/0303055.
6. A. Uhlmann, "Entropy and optimal decompositions of states relative to a maximal commutative subalgebra", *Open Syst. Inf. Dyn.* **5**, 209–228 (1998), arXiv:quant-ph/9704017.
7. A. Uhlmann, "Roofs and convexity", *Entropy* **12**, 1799–1832 (2010), arXiv:1108.3218.
8. T. J. Osborne, "Convex hulls of varieties and entanglement measures based on the roof construction", *Quantum Inf. Comput.* **7**, 209–227 (2007), arXiv:quant-ph/0402055.
9. G. A. Raggio and R. F. Werner, "Quantum statistical mechanics of general mean field systems", *Helv. Phys. Acta* **62**, 980–1003 (1989).
10. N. G. Duffield and R. F. Werner, "Local dynamics of mean-field quantum systems", *Helv. Phys. Acta* **65**, 1016–1054 (1992).
11. R. F. Werner, "Large deviations and mean-field quantum systems", in *Quantum Probability and Related Topics*, pp. 349–381 (World Scientific, 1992).
12. D. Goderis, A. Verbeure and P. Vets, "Non-commutative central limits", *Probab. Theory Related Fields* **82**, 527–544 (1989).
13. M. Keyl, J. Kiukas and R. F. Werner, "Schwartz operators", *Rev. Math. Phys.* **28**, 1630001 (2016), arXiv:1503.04086.
14. L. P. Hughston, R. Jozsa and W. K. Wootters, "A complete classification of quantum ensembles having a given density matrix", *Phys. Lett. A* **183**, 14–18 (1993).
15. T. M. Carrijo, W. B. Cardoso and A. T. Avelar, "Linear semi-infinite programming approach for entanglement quantification", *Phys. Rev. A* **104**, 022413 (2021), arXiv:2007.13818.
16. J. Eisert, F. G. S. L. Brandão and K. M. R. Audenaert, "Quantitative entanglement witnesses", *New J. Phys.* **9**, 46 (2007), arXiv:quant-ph/0607167.
17. O. Gühne, M. Reimpell and R. F. Werner, "Estimating entanglement measures in experiments", *Phys. Rev. Lett.* **98**, 110502 (2007), arXiv:quant-ph/0607163.
18. C. L. Benavides-Riveros, J. Wolff, M. A. L. Marques and C. Schilling, "Reduced density matrix functional theory for bosons", *Phys. Rev. Lett.* **124**, 180603 (2020), arXiv:2002.06943.
19. J. Liebert and C. Schilling, "Functional theory for Bose-Einstein condensates", *Phys. Rev. Research* **3**, 013282 (2021), arXiv:2010.06634.
20. G. Tóth, T. Moroder and O. Gühne, "Evaluation of convex roof entanglement measures", *Phys. Rev. Lett.* **114**, 160501 (2015), arXiv:1409.3806.
