# Task: write nodes `rf-duality` (and `rf-continuity`) — wave 2, batch 1, vital

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`rf-duality`, the first node of the project's main line (vital: the plan rests on it).

**Statement target (plan `plan/plan.tex`, Section 2, Line A, items A2 and A3).**
Setting: `\rho` a density matrix, `V=\supp\rho`, `r=\dim V`, `f` a real continuous function on the
pure states (rays) of `V` (dictionary: Cost, Witness, Convex roof, `\mathcal M(\rho)`).
1. The pairs `(\int P\,d\mu, \int f\,d\mu)` over all probability measures `\mu` on pure states form
   the convex hull of the graph of `f`, a compact set; the minimum defining `\roof_f(\rho)` is
   attained; `\roof_f` is the lower boundary of that hull, i.e. the largest convex function on the
   states of `V` that lies below `f` on pure states; finitely many atoms suffice (state the sharp
   count you can prove: the plan says `r^2`; check whether it is `r^2` or `r^2+1` and say why).
2. Duality: `\roof_f(\rho)=\max_W\{\Tr(W\rho)+e(W)\}` over Hermitian `W` on `V`, the maximum attained
   (for `\rho` of full rank on `V`; say what happens otherwise); `\mu\in\mathcal M(\rho)` is optimal
   iff it gives full weight to the contact set `\mathcal C(W)` of an (equivalently: every) optimal
   `W`. Make precise "an" vs "every" and prove what is true.
3. (A3) A feasible law `\mu\in\mathcal M(\rho)` is an extreme point of `\mathcal M(\rho)` iff it
   has finitely many atoms whose projectors are linearly independent (prior: Pinelis 2016 Cor. 11,
   `refs/pinelis-2016-extreme-moments-1204.0249/`).
4. **Second node `rf-continuity`**, in its own file `nodes/rf-continuity.tex`: `\roof_f` is
   continuous on all states of the ambient space, including where the rank changes (here `f` is a
   continuous function on all pure states of the ambient space `\C^d`). Source: `plan/drafts/astra-analysis.md`
   statement 2; prior for entanglement measures: Bucicovschi–Lebl 2013 Thm. 6.1
   (`refs/bucicovschi-2013-convex-extensions-1012.5796/`). Council finding M6 asked for this.
   Also prove here, or in `rf-duality`, the one-line uniform-norm bound
   `|\roof_f(\rho)-\roof_g(\rho)|\le\norm{f-g}_\infty` (the node `fd-fock` will cite it).

**Drafted proofs to start from** (all unreviewed): `plan/drafts/astra-measures.md` statements 4–6;
`plan/drafts/astra-bosons.md` statement 1; `plan/drafts/astra-analysis.md` statements 1–2;
`plan/drafts/astra-symplectic.md` statement 3; `plan/drafts/muse-alt.md` S2. Prior work to read
and compare against: Uhlmann 2011 Props. 3.5–3.6 (`refs/uhlmann-2011-roofs-convexity-1108.3218/`),
Carrijo et al. 2020 eqs. (2)–(3) (`refs/carrijo-2020-semi-infinite-programming-2007.13818/`).
Council corrections that concern you (`council/plan/LEDGER.md`): C6 (the main line starts here; A2
does not use A1), M6 (continuity across ranks), A11 (witnesses range over all Hermitian matrices,
not only traceless ones: with `f=1` only `W=I` is optimal).

**The Book standard for this node.** The proof should be the short one: compactness of the graph,
convex hull, supporting hyperplane. Keep it to what the reader needs; the duality should feel like
"the lower boundary of a compact convex set is supported by planes".

**Smallest-case check:** one qubit. For example `f(P)=\Tr(ZP)^2` and a few other costs (e.g. a
non-polynomial one), compute the roof at several `\rho` by a linear programme over a fine grid of
rays and compare with the dual value of an explicit `W`; check the contact-set criterion and the
extreme-law criterion on examples (two-pole law at `I/2` is extreme, the uniform equator law is not).
Script `test/rf-duality/`; for `rf-continuity` a check in `test/rf-continuity/` (e.g. a family
`\rho_t` of qubit states tending to a pure state, roof values converging).

**Paths you may write:** `nodes/rf-duality.tex`, `nodes/rf-continuity.tex`, `test/rf-duality/`,
`test/rf-continuity/`, `scratch/rf-duality/`, `scratch/rf-continuity/`, new folders under `refs/`.
