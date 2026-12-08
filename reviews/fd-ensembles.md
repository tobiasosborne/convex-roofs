# Review of fd-ensembles — round 1
Reviewer: Gemini 4 Neon
Verdict: FIX NEEDED

## Blockers (the statement is false, or the proof has a gap with no visible repair)
None. All three core statements of `nodes/fd-ensembles.tex` are mathematically sound in substance `[PROVED]`, confirmed across independent finite, mixed, and continuous numerical checks `[NUMERICS]`, and properly situated relative to the local copies of Halvorson (2003), Nielsen (1999), and Wootters (2018) `[CITED]`. The issues below are real precision, scope, and self-containedness gaps that have clean repairs.

## Major issues (numbered; each: where, what is wrong or missing, what would fix it)

1. **Unspecified purification and basis for the transpose in remote preparation.**
   - *Where:* Statement 1 (`nodes/fd-ensembles.tex`, lines 49–50) and Step $\langle 1\rangle 3$ (lines 106–120).
   - *What is wrong or missing:* Statement 1 asserts: "Measuring the transposed effects on the partner of a purification of $\rho$ gives labels with law $q$ and prepares the ray $P(x)$ at label $x$." Two things are missing `[PROVED]`:
     (a) Operator transposition $M(B)^{\mathsf T}$ is basis-dependent, and "a purification of $\rho$" is arbitrary (its partner Hilbert space can have any dimension $\ge r$ and any orthonormal Schmidt vectors $\{f_a\}$ paired with an eigenbasis $\{e_a\}$ of $\rho$). Transposing $M(B)$ in a basis not matched to the purification's Schmidt basis makes the identity $\bra\Psi D\otimes M(B)^{\mathsf T}\ket\Psi = \Tr(D\sqrt\rho M(B)\sqrt\rho)$ false `[PROVED]`; numerically, on a non-diagonal qubit state with eigenvalues $(0.72, 0.28)$ and a mixed discrete+continuous event, transposing in the computational basis instead of the eigenbasis gives a discrepancy of $2.241\times 10^{-1}$ `[NUMERICS]`. Step $\langle 1\rangle 3$ only proves the statement for the canonical purification $\Psi = \sum_a \sqrt{s_a}\, e_a \otimes e_a$ on $V \otimes V$ with the transpose taken in the eigenbasis $\{e_a\}$.
     (b) "prepares the ray $P(x)$ at label $x$" holds only $q$-almost surely (and operationally through the conditional state $\int_B P(x)\,\dd q(x)/q(B)$ on events with $q(B)>0$, as Step $\langle 1\rangle 3$ explains) `[PROVED]`.
   - *What would fix it:* State explicitly in Statement 1 that one takes the canonical purification $\Psi = \sum_a \sqrt{s_a}\, e_a \otimes e_a$ on $V \otimes V$ in an eigenbasis $\{e_a\}$ of $\rho$ and transposes $M(B)$ in that basis (or, for a general purification $\sum_a \sqrt{s_a}\, e_a \otimes f_a$ on $V \otimes \mathcal H_B$, maps $M(B)^{\mathsf T}$ onto $\operatorname{span}\{f_a\}$ via $e_a \mapsto f_a$, extending arbitrarily on the orthogonal complement, which has probability zero), and state that for every event $B$ with $q(B)>0$ the conditional state on the first system is $\int_B P(x)\,\dd q(x)/q(B)$ (preparing $P(x)$ for $q$-almost every $x$).

2. **Scope mismatch in Statement 2 between ray laws $L^2(\mu)$ and padded finite labelled lists $\C^m$, and hidden SHJW formula.**
   - *Where:* Statement 2 (`nodes/fd-ensembles.tex`, lines 134–148) and Step $\langle 1\rangle 4$ (lines 194–208).
   - *What is wrong or missing:*
     (a) Formula \eqref{eq:fd-J} in Statement 2 is stated only for ray laws $\mu \in \mathcal M(\rho)$, yet the converse produces a *labelled decomposition* and Step $\langle 1\rangle 4$ invokes "the labelled version of \eqref{eq:fd-J}" (allowing repeated rays) without Statement 2 ever stating it `[PROVED]`.
     (b) Statement 2 ends with "It extends from those ranges to a unitary of the whole outcome spaces exactly when their orthogonal complements have equal Hilbert space dimension. Finite lists always allow this extension after padding." Neither "finite lists" nor "padding" is defined in the statement. Crucially, you *cannot* pad a finite ray law inside $L^2(\mu)$: adding zero-probability outcomes does not change $\mu$ or $\dim L^2(\mu)$ because $L^2(\mu)$ identifies functions equal $\mu$-almost surely `[PROVED]`. Padding only works by leaving $L^2(\mu)$ for a reference-measure space $\C^m$ (counting/uniform measure $\alpha$ with zero rows in $J: V \to \C^m$, where $\dd q = \|w\|^2\,\dd\alpha$ vanishes on the padded labels), as Step $\langle 1\rangle 4$ actually does `[PROVED]`.
     (c) `dag.md` and `NORTHSTAR.md` designate `fd-ensembles` as the generalization of the Schrödinger–Hughston–Jozsa–Wootters unitary freedom to all measures; burying the finite SHJW formula $\sqrt{p_i}\, z_i = \sum_{a=1}^r \overline{U_{ia}}\sqrt{s_a}\, e_a$ inside Step $\langle 1\rangle 4$ of the proof leaves the classical headline out of the statement `[CITED]`.
   - *What would fix it:* State \eqref{eq:fd-J} directly for any labelled decomposition $(q, P)$ via $J: V \to L^2(q)$ (with ray laws $\mu \in \mathcal M(\rho)$ as the special case $x = P$, $q = \mu$), state the finite-list SHJW relation explicitly as part of Statement 2 (defining padding as appending zero-probability labels / zero rows in $\C^{\max(m, m')}$, i.e., working in $L^2$ of a common reference measure), and clarify in Step $\langle 1\rangle 3$–$\langle 1\rangle 4$ how padding moves from $L^2(q)$ to $\C^m$ (or $L^2(\mu) \oplus C'$ in general).

3. **Undefined notions and broken self-containedness under the Elementary standard (`REVIEWER.md`).**
   - *Where:* Statement 1 (line 49), Statement 2 (line 147), and the final remark (line 301).
   - *What is wrong or missing:*
     (a) **"Hilbert space dimension"** (line 147, Statement 2) is used without being defined on the spot or in `dictionary.tex` `[PROVED]`. A student with linear algebra will confuse it with algebraic (Hamel) dimension unless told it means the size of a complete orthonormal set (orthonormal basis whose finite linear combinations are dense in $L^2$). Moreover, for Borel probability measures $\mu$ on $\CP^{r-1}$, $L^2(\mu)$ is always separable (either finite-dimensional of size $|\supp\mu|$, or countably infinite-dimensional) `[PROVED]`, so no general infinite-cardinal theory is needed.
     (b) **"purification"** (line 49, Statement 1) is used in Statement 1 before it is defined inside Step $\langle 1\rangle 3$ (line 109), and is not currently in `dictionary.tex` `[CITED]`.
     (c) **Internal draft citation** (line 301, Remark "Is this the natural form?"): "The reciprocal exponent in the `muse-alt` draft, S1(d), would give the north pole mass $t^2/2$ in the qubit example." A permanent theory node compiled into `nodes/main.tex` must be readable without internal wave-1 drafting files (`NORTHSTAR.md`, `CLAUDE.md`) `[CITED]`.
   - *What would fix it:* Define "purification" before Statement 1 (and propose it for `dictionary.tex`); define Hilbert space dimension (size of a complete orthonormal family, noting the finite vs. countably infinite dichotomy for $L^2(\mu)$ on rays) in the paragraph preceding Statement 2; and remove the reference to `muse-alt` S1(d) (if desired, keep only the self-contained mathematical observation that reversing the exponent of $\rho$ in the inverse weight fails on the north pole, giving $t^2/2$ instead of $1/2$).

## Minor issues and nits

1. **Null-set slip in Step $\langle 2\rangle 1$ of Statement 1 (lines 76–78).** Step $\langle 1\rangle 1$ only establishes that $P(x)$ lies in $V$ *almost surely*, yet Step $\langle 2\rangle 1$ writes $A(x) = \rho^{-1/2} P(x) \rho^{-1/2}$ and $Q = A/\Tr A$ claiming "Each $A$ is nonzero of rank one by H1" `[PROVED]`. On the $q$-null set where $P(x)$ could lie in $\ker\rho$, $A(x)=0$ and $A/\Tr A$ is $0/0$. Fix: add one clause modifying $P$ on the $q$-null set of Step $\langle 1\rangle 1$ to a fixed ray in $V$ (allowed by the null-set convention of lines 24–25), just as Step $\langle 1\rangle 2$ of Statement 2 carefully does on line 177.
2. **Preposition ambiguity in Statement 1 (lines 54, 59–61).** Line 29 uses "measurement on $V$" to specify the Hilbert space, while line 54 says "measurement on those rays" to specify the outcome space $\Omega = \CP(V)$. Also, lines 59–61 ("onto the measurements whose density at the outcome ray $P$ is proportional to $\rho^{-1/2}P\rho^{-1/2}$") must explicitly specify that the outcome space is the rays of $V$ (not the ambient pure states): if ambient rays outside $V$ were permitted, a ray $P_z$ with $z = (\ket 0 + \ket 2)/\sqrt 2$ for $\rho = \operatorname{diag}(1/2, 1/2, 0)$ still satisfies $\rho^{-1/2} P_z \rho^{-1/2} = \ket 0\bra 0 \ne 0$, which would break the bijection `[PROVED]`. Saying "measurements on $V$ with outcomes in the rays of $V$" in both lines 54 and 59 removes any ambiguity.
3. **Dictionary synchronization (`dictionary.tex` v1 vs. lines 21–40 and 280–283).** `dictionary.tex` v1 already contains entries for *Labelled decomposition* (lines 71–75), *Measurement* including rank-one (lines 76–81), and *Scrooge law* (lines 179–181) `[CITED]`. Under `CLAUDE.md` rule 3, nodes should use the dictionary's terminology ("rank-one measurement" vs. "measurement with rank-one density") rather than redefining it from scratch, and the "Proposed dictionary entries" paragraph should instead propose only the genuinely missing pieces: the $q$-null-set equivalence convention in *Labelled decomposition*, and an entry for *Purification*.
4. **Explicit hypotheses on Statements 2 and 3.** Statement 1 begins "Under **H1**–**H2**", while Statements 2 and 3 omit this line even though they use $V$, $\rho^{-1/2}$, $r$, and Borel events `[PROVED]`. State once after **H2** that **H1**–**H2** stay in force throughout the node, or cite them in all three statements.
5. **Adjoint $J_\mu^*$ and explicit integral formula in Statement 3.**
   - In Statement 2 (line 139), briefly recall the adjoint convention $\ip{u}{J_\mu^* g} = \ip{J_\mu u}{g}$ when moving to infinite-dimensional $L^2(\mu)$.
   - In Statement 3 (lines 217–223), display the explicit measure transformation (e.g., $\mu(B) = \int_{F_\rho^{-1}(B)} r\Tr(\rho Q)\,\dd\xi(Q)$ and its inverse, or the expectation identity $\int g(P)\,\dd\mu(P) = \int g(F_\rho(Q))\, r\Tr(\rho Q)\,\dd\xi(Q)$) and state the weight bounds $[r\lambda_{\min}, r\|\rho\|]$ and $[1/(r\|\rho\|), 1/(r\lambda_{\min})]$ in Statement 3 itself (they are already proved in Step $\langle 1\rangle 2$, lines 240–242).
6. **Citation precision for Wootters (2018) and Halvorson (2003).**
   - In the Remark (line 274–277), it is worth noting that Wootters (2018) already writes the inverse ray map in eigenbasis coordinates in Eq. (15) and the weight identity $\langle y|\rho|y\rangle = (\sum x_j/\lambda_j)^{-1}$ in Eq. (17) to compute the smooth Scrooge density, while Statement 3 proves the general measure-level bijection $\mathcal M(I_V/r) \leftrightarrow \mathcal M(\rho)$ on $V = \supp\rho$ for arbitrary (including discrete/singular) laws `[CITED]`.
   - In the Remark (lines 266–268), Halvorson's Lemma 1 already makes $A(S)$ unique on $[\mathcal B x]$ (which equals $V \otimes V$ when $\rho$ is full-rank on $V$), though Halvorson's Theorem 1 states only existence, works on all (including mixed) states without rank-one density, and gives neither the inverse formula nor the $L^2(\mu)$ isometry `[CITED]`. This nuance is minor and does not affect the node's novelty claim.

## The two standards

**Elementary:**
Most notions beyond linear algebra, probability, and basic quantum mechanics are defined cleanly on the spot with the qubit Bloch-sphere example: $\sigma$-algebra and Borel events (**H2**), measurability and pushforward (lines 23–26), POVM / effect and rank-one Radon–Nikodym density (lines 29–40), $L^2(\mu)$ and isometry (lines 126–132), and partial isometry (lines 182–184). The notions used without being defined on the spot (or in `dictionary.tex`) are:
1. **Hilbert space dimension** (Statement 2, line 147), together with the implicit notion of a complete orthonormal basis of an infinite-dimensional $L^2(\mu)$ space (Major issue 3a).
2. **Purification** (Statement 1, line 49), which is defined only later inside Step $\langle 1\rangle 3$ (line 109) and is absent from `dictionary.tex` (Major issue 3b).
3. **Adjoint $J_\mu^*$** of a map into an infinite-dimensional $L^2(\mu)$ (Statement 2, line 139 — border-line, worth a half-sentence definition via $\ip{u}{J_\mu^* g} = \ip{J_\mu u}{g}$; Minor issue 5).
4. **External internal-draft pointer** (`muse-alt` draft, S1(d), line 301), which violates self-containedness (Major issue 3c).
5. In the literature remark (lines 260–264), **"observable algebra"** and **"commuting operators"** appear without definition; as a brief pointer to Halvorson's setting this is acceptable, though phrasing it as "more general sets of observables" would stay even closer to the elementary standard `[GUESS]`.

**From the Book:**
This node is already very close to "from the Book" `[GUESS]`:
- Putting the boxed event matrix identity $\sqrt\rho\, M(B)\sqrt\rho = \int_B P(x)\,\dd q(x)$ at the centre is the right architectural choice. It is phase-free, handles discrete, continuous, and mixed measures uniformly, gives remote preparation in one trace calculation, and makes Statement 3 (change of weights) an immediate corollary of keeping $M$ fixed while changing $\rho$ `[PROVED]`.
- The constructive Borel section $z(P) = P e_j/\sqrt{P_{jj}}$ (first $j$ with $P_{jj}>0$) in Step $\langle 1\rangle 1$ of Statement 2 is wonderfully elementary and avoids any black-box measurable selection theorem `[PROVED]`.
- What I would change to reach "from the Book":
  1. Unify Statement 2 around labelled decompositions $(q, P)$ with $J: V \to L^2(q)$ first, so ray laws $\mu \in \mathcal M(\rho)$ and finite lists (with explicit zero-padding in $\C^m$ and the displayed SHJW formula) fall out as clean specializations rather than an afterthought in Step $\langle 1\rangle 4$. Also note the phase-uniqueness of the converse: two isometries $J_1, J_2: V \to L^2(\alpha)$ yield the same labelled decomposition iff $(J_2 v)(x) = e^{\ii\theta(x)}(J_1 v)(x)$ $\alpha$-a.e. `[PROVED]`.
  2. For ray laws $\mu, \mu' \in \mathcal M(\rho)$, state the concrete separability payoff: $L^2(\mu)$ has dimension $|\supp\mu|$ if $\mu$ is finitely supported and is countably infinite-dimensional otherwise, so *any two infinitely supported ray laws* (such as the uniform equator and the uniform Bloch sphere) admit a global unitary $L^2(\mu) \to L^2(\mu')$ extending $J_{\mu'} J_\mu^*$ `[PROVED]`.
  3. Notice that the final remark (line 298) spots $K_\mu = J_\mu \sqrt\rho: V \to L^2(\mu)$, which acts simply as $(K_\mu v)(P) = \ip{z(P)}{v}$ with $K_\mu^* \mathbf 1_B K_\mu = \int_B P\,\dd\mu(P)$ and requires no $\rho^{-1/2}$ at all `[PROVED]`; keeping $J_\mu$ as the main isometry (since it shows why $\rho^{-1/2}$ normalises the amplitudes to an isometry) while noting this simplification is good.

## Checked (what you verified and how, including numbers and commands)

1. **Line-by-line proof audit (`nodes/fd-ensembles.tex`, lines 1–303):**
   - Verified every step of Statements 1, 2, and 3, including edge cases $r=1$ (pure state), rank-deficient $\rho$ in a larger ambient space, non-diagonal $\rho$, degenerate eigenvalues, non-matching reference measure $\alpha \ne q$ with $\{w=0\}$ of positive $\alpha$-measure, repeated rays, zero-padded finite lists, and the swapped-pole and non-rank-one POVM boundaries `[PROVED]`.
   - Verified the qubit examples (poles, uniform equator, filtered equator $\sqrt t\,\ket 0 + e^{\ii\phi}\sqrt{1-t}\,\ket 1$, inverse north-pole weight $1/(2t)$, and equator amplitudes $v_0 + e^{-\ii\phi}v_1$) by hand `[PROVED]`.
   - Verified the phase-uniqueness claim in the "From the Book" suggestion ($J_1^* \mathbf 1_B J_1 = J_2^* \mathbf 1_B J_2$ for all $B$ $\implies$ $\ket{h_1}\bra{h_1} = \ket{h_2}\bra{h_2}$ $\alpha$-a.e. $\implies$ $h_2 = e^{\ii\theta} h_1$ $\alpha$-a.e.) `[PROVED]`.
2. **Local citation verification (`refs/`):**
   - Read `refs/halvorson-2003-arbitrary-ensembles-quant-ph-0310001/paper.txt`: confirmed Thm. 1, Eq. (6) (p. 4) and Thm. 2, Eq. (20) (p. 8) match the node's claims `[CITED]`.
   - Read `refs/nielsen-1999-ensemble-probabilities-quant-ph-9909020/paper.txt`: confirmed Thm. 2, Eq. (2.2) (pp. 1–2) matches Step $\langle 1\rangle 4$ (with $u_{ia} = \overline{U_{ia}}$) `[CITED]`.
   - Read `refs/wootters-2018-scrooge-distribution-1808.05179/paper.txt`: confirmed Eqs. (7)–(10) and the paragraph following Eq. (9) (pp. 4–5), plus Eqs. (2), (15)–(18) for the Scrooge density check `[CITED]`.
3. **LaTeX compilation check:**
   - Command: `mkdir -p scratch/review-fd-ensembles && cd scratch/review-fd-ensembles && sed 's|\\input{macros}|\\input{../../nodes/macros}|; s|\\input{fd-ensembles}|\\input{../../nodes/fd-ensembles}|' ../../nodes/main.tex > test_main.tex && ../../bin/light -- pdflatex -interaction=nonstopmode test_main.tex && ../../bin/light -- pdflatex -interaction=nonstopmode test_main.tex`
   - Result: compiled cleanly to 5 pages (`test_main.pdf`, exit code 0, zero warnings on pass 2) `[NUMERICS]`.
4. **Worker's check script:**
   - Command: `bin/light -- .venv/bin/python scratch/fd-ensembles/check.py`
   - Result: passed all checks (seed 14067; finite cases $(r,m) \in \{(1,3),(2,5),(3,7),(4,9)\}$ and qubit semicircle quadrature at $\rho = \operatorname{diag}(3/4,1/4)$); maximum absolute discrepancy $6.671\times 10^{-16}$ (tolerance $2\times 10^{-12}$) `[NUMERICS]`.
5. **Independent numerical stress-test script (`scratch/review-fd-ensembles/verify_fd_ensembles.py`):**
   - Command: `bin/light -- .venv/bin/python scratch/review-fd-ensembles/verify_fd_ensembles.py`
   - Result: all 6 test suites passed (seed 20261208) `[NUMERICS]`:
     - Test 1 (pure $r=1$ in $d=3$; degenerate $r=2$ in $d=4$; degenerate + $\lambda_{\min}=10^{-4}$ for $r=3$ in $d=5$; ill-conditioned $\lambda_{\min}=10^{-4}$ for $r=4$ in $d=6$; repeated rays, measurable section $z(P)$, $J_\mu$ isometry, Statement 3 weight bounds and round-trip): max error $3.286\times 10^{-14}$ (tol $10^{-10}$).
     - Test 2 (finite HJW unitary extension $U$ after padding $m_1=4$ with repeated ray to $m_2=6$ for $r=3$): max error $8.882\times 10^{-16}$ (tol $10^{-12}$).
     - Test 3 (Statement 2 converse from explicit trigonometric isometry $J: \C^3 \to L^2([0,1], \dd x)$ with $w(x)=0$ on $(0.7,1]$ and $q \ne \alpha$): max error $2.220\times 10^{-16}$ (tol $10^{-12}$).
     - Test 4 (mixed discrete+continuous qubit ensemble filtered to non-diagonal $\rho$, canonical eigenbasis remote preparation): max error $3.331\times 10^{-16}$ (tol $10^{-13}$); wrong computational-basis transpose produces discrepancy $2.241\times 10^{-1}$, confirming Major issue 1.
     - Test 5 (qubit and qutrit Scrooge laws vs. Wootters Eqs. (2) and (18), plus inverse map back to uniform density $1$ and $2$): max error $4.441\times 10^{-16}$ (tol $10^{-13}$).
     - Test 6 (swapped-pole POVM preserves probabilities $0.5$ while violating the density condition with overlap $0$ and preparing the swapped state; noisy non-rank-one POVM prepares rank-2 state): max error $2.220\times 10^{-16}$.

# Review of fd-ensembles — round 2
Reviewer: Claude Opus 5.5
Verdict: ACCEPT

Every statement in the revised node (`nodes/fd-ensembles.tex`, 248 lines, commit 0e5aff9) is true as
stated and is proved by the proof given. What remains are fixes to presentation, listed below. They
are needed before this node can serve as the model for the others, and none needs another review.

## Round-1 issues, one by one
- **Major 1** (purification and the basis of the transpose; "almost surely"): **fixed**. Lines 30–34
  fix the standard purification on `V⊗V` and the transpose in the same eigenbasis, and state the
  conditional state on events with `q(B)>0` and `q`-almost surely.
- **Major 2** (`J` only for ray laws; padding; the finite formula hidden in the proof): **fixed**.
  Eq. (fd-J) is now stated for labelled decompositions, with ray laws as a special case. Padding is
  defined in the statement (lines 118–120) and the finite relation (fd-finite) is displayed.
- **Major 3** (undefined notions): **fixed**, with one leftover. (a) Dimension is defined (lines 94–97).
  (b) Purification is defined before Statement 1. It is now also in `dictionary.tex`, so the node
  redefines it (see minor 5). (c) The `muse-alt` pointer is gone, but its sentence survives without
  context: "Reversing the exponent of the norm gives `t²/2` there" (line 247). See minor 1.
- **Minor 1** (null set in step ⟨2⟩1): **fixed** (lines 50, 57).
- **Minor 2** (outcomes in the rays of `V`): **fixed** (lines 37, 42).
- **Minor 3** (dictionary sync): **partly fixed**. The node uses "rank-one measurement". Its proposal
  paragraph still asks to add *purification*, which is already merged. The `q`-null-set clause is
  still missing from the dictionary entry *Labelled decomposition*.
- **Minor 4** (hypotheses throughout): **fixed** (line 16).
- **Minor 5** (adjoint; explicit transport formula and bounds in Statement 3): **fixed**
  (lines 94, 187–193).
- **Minor 6** (citation precision): **fixed** (lines 217–231). I checked these against the sources
  (see Checked).

## Blockers (the statement is false, or the proof has a gap with no visible repair)
None.

## Major issues (numbered; each: where, what is wrong or missing, what would fix it)
None.

## Minor issues and nits
All of these are required, and the orchestrator or the author can make them without another review.

1. **The remark "Is this the natural form?" does not answer its question** (lines 242–248).
   It repeats facts and ends with a comparison that has lost its context (the `t²/2` sentence). As
   the model node, it should say in two or three sentences *why* this is the form. The whole content
   is the boxed identity: its trace is the probability of the event, and normalising it gives the
   conditional state. An ensemble is a state together with a rank-one measurement. The unitary
   freedom is the choice of the isometry. The change of weights keeps the measurement and changes the
   state. It should also say what might be better (see "From the Book"). Either drop the `t²/2`
   sentence, or say in one clause what it rules out: the plausible inverse weight `Tr(ρP)/r` fails.
2. **State the characterisation in Statement 1 as the plan does** (lines 42–44). The natural
   description of the image of `𝓜(ρ)` is "the rank-one measurements on the rays of `V` whose outcome
   `P` prepares the ray `P`". The density condition `Q(P) ∝ ρ^{-1/2}Pρ^{-1/2}` is the test for it.
   At present the operational meaning appears only inside a proof step ("which the density condition
   detects", line 73).
3. **Put the converse of Statement 2 in the statement** (lines 106–107). "Any isometry … gives a
   labelled decomposition" does not say which one. State the formula: with `h(x)` defined by
   `(Jv)(x)=⟨h(x)|v⟩` and `w=√ρ h`, the decomposition is `dq=‖w‖²dα`, `P=|w⟩⟨w|/‖w‖²`, and its
   measurement is `J^*𝟏_BJ`. Add the uniqueness: for fixed `α`, two isometries give the same `(q,P)`
   exactly when they differ by a measurable phase. Both facts are proved in step ⟨1⟩2 but are not
   claimed. For two laws whose complements have different dimensions, also state what step ⟨1⟩3
   proves: a unitary always exists after each outcome space is enlarged by the other's complement.
   That is the unitary freedom with no condition at all.
4. **Remove the `[PROVED]` and `[CITED]` tags** (ten occurrences). No other node uses them. A
   `[PROVED]` tag inside a node whose status is `draft` conflicts with rule 1 of `CLAUDE.md`. Several
   tags sit on one-line examples (for instance "The Bell pair … purifies `I/2`"). Status lives in
   `dag.md` and in the header.
5. **Do not redefine dictionary entries** (lines 19–21, 234–236). *Purification*, with the standard
   one `Σ√s_a e_a⊗e_a`, is now in `dictionary.tex`. Cite it, and keep only the null-set clause as the
   proposed entry.
6. **"Ambient rays"** (line 36) is undefined, and the dictionary's "pure states" are rays of `V`.
   Add one clause: the rays of the whole space on which `ρ` acts.
7. **"Conditional state given `x`"** (line 34). For a continuous label this needs one clause: it
   means that `P` is the density of the event states `∫_B P dq` with respect to `q`, which is exactly
   what the sentence before it proves.
8. **Keep the examples out of the proofs.** Step ⟨2⟩3 (lines 72–75) and step ⟨1⟩3 (lines 163–165)
   contain qubit examples that prove nothing claimed. Move them to the example paragraphs after the
   statements. Replace "the opening vectors `z_φ`" with "the vectors `z_φ` of the opening example".
9. **Split step ⟨1⟩3 of Statement 2.** It proves two unrelated things: the unitary extension, and
   the dimension of `L²(μ)`. Make them two steps, and say that the second is used only for "In
   particular … infinitely supported".
10. **Opening question** (line 9). "If we keep the record" is cryptic. Write "If the source also
    reports which label it drew, …", and connect the question to the title.
11. Nit: in the citation of Nielsen, say that his `u_ij` is `conj(U_ij)` here and that he pads the
    list of eigenvectors, not the ensemble.

## The two standards
**Elementary.** The node defines on the spot every notion its argument needs: events and Borel events
(H2), the density of a measurement (dictionary), `L²(q)`, isometry, adjoint, dimension as the size of
a complete orthonormal family, and partial isometry. Two terms are glossed only implicitly, "ambient
rays" and "conditional state given `x`" (minors 6 and 7); the argument does not depend on either.
"Measurable map" is assumed, which is fair for a reader who knows probability. No undefined notion is
load-bearing, so there is no major issue. Where a reader will stumble:
- step ⟨2⟩2, lines 64–66 (uniqueness by testing the signs of the entries): correct, but very terse;
- the density argument in step ⟨1⟩3, lines 155–163: correct and self-contained, but it is the
  densest paragraph in the node, and the only claim that needs it is the one about infinitely
  supported laws;
- the final remark (minor 1).
The prose is spare. It is sometimes clipped to the point where the reader has to rebuild the
sentence (for instance lines 9, 67, 164).

**From the Book.** Statement 1 is the right centre. The boxed identity has no phases, treats atoms
and continuous parts alike, gives remote preparation in one trace, and turns Statement 3 into a
one-line corollary. Statement 3 is as short as it can be. What I would change:
- **Make the factorisation the headline of Statement 2.** Write `K=J√ρ`, that is
  `(Kv)(x)=⟨z(x)|v⟩√(dq/dα)`. The decompositions of `ρ` indexed by `(Ω,α)` are exactly the maps
  `K:V→L²(α)` with `K^*K=ρ`, up to a pointwise phase, and `K^*𝟏_BK=∫_B P dq`. This needs no
  `ρ^{-1/2}`, and it is literally the finite theorem `ρ=WW^*` with `W=[√p_i z_i]`, now for measures.
  The isometry `J` is the polar part of `K`, and the unitary freedom is the uniqueness of the polar
  decomposition up to the partial isometry `J'J^*`. That is the inevitable form of
  Schrödinger–HJW. Keep `J` as the bridge to the measurement `M=J^*𝟏J`.
- **Drop the dimension count, or move it to a remark.** The unitary freedom needs only the partial
  isometry `J'J^*` and enlargement by the complements (minor 3). This saves about ten lines of
  measure theory.
- After minors 1–10 the node is a good model: one question, one identity, three statements that each
  follow from it, examples on the qubit, and prior work stated precisely.

## Checked (what you verified and how, including numbers and commands)
1. **Line by line**, Statements 1–3 and every step. Three checks carry the weight:
   - the bijection of Statement 1 in both directions, `M→(q,P)→M` and `(q,P)→M→(q,P)`, using
     `t·Tr A=1`;
   - the transpose computation `Σ√(s_as_b)D_{ab}M_{ba}=Tr(D√ρM√ρ)`;
   - the converse of Statement 2: `∫|h⟩⟨h|dα=I_V` from the orthonormality of the `Je_a`, phase
     uniqueness from the event matrices, the extension with equal complements, and enlargement when
     they differ.

   Also checked:
   - Statement 3 both ways (`F_ρ∘G_ρ=id`, and the weights multiply to `1` because
     `Tr(ρG_ρ(P))=1/Tr(ρ^{-1}P)`), and the bounds `[rλ_min, r‖ρ‖]` and
     `[1/(r‖ρ‖), 1/(rλ_min)]`;
   - the qubit examples: poles to masses `t, 1−t`; equator weight `2Tr(ρP_{z_φ})=1`; latitude
     `√t|0⟩+e^{iφ}√(1−t)|1⟩`; north pole `t·1/(2t)=1/2`; equator amplitudes `v_0+e^{−iφ}v_1`;
   - the separability argument (dyadic boxes, approximation of Borel sets, simple functions dense,
     Gram–Schmidt).

   No step is false. The statement matches the `dag.md` row and plan item A1 with no weakening; it
   covers all Borel ray laws and arbitrary labelled decompositions.
2. **Citations, read locally.**
   - Halvorson (`refs/halvorson-2003-…/paper.txt`): Lemma 1 and its proof (H is unique on `[Bx]`),
     Thm. 1 Eq. (6), Thm. 2 Eq. (20) with `B'` finite-dimensional. These match lines 217–221.
   - Nielsen (`refs/nielsen-1999-ensemble-probabilities-…`): Thm. 2 Eq. (2.2), with eigenvectors
     normalised to `√λ_j` and zero vectors appended. It matches (fd-finite) with `u_ij=conj(U_ij)`
     (minor 11).
   - Wootters (`refs/wootters-2018-…`): Eqs. (7)–(10) (forward map; uniform input gives Scrooge),
     (15) (inverse in population coordinates), (17) (reciprocal weight), (18) (density). These match
     lines 227–230.
3. **Author's check:** `bin/light -- .venv/bin/python scratch/fd-ensembles/check.py`, all checks
   passed, maximum absolute discrepancy `3.109e-15`.
4. **My stress test:** `bin/light -- .venv/bin/python scratch/review-fd-ensembles-r2/stress.py`
   (seed 31337), all 27 checks passed, maximum error `3.8e-14` (tolerance `1e-10`).
   - **States:** `(d,r)=(3,1),(4,2),(5,3),(6,4)`, non-diagonal, on a proper subspace, with a
     degenerate spectrum and `λ_min≈2·10⁻⁴`.
   - **Finite decompositions:** built from (fd-finite) with a repeated ray (two labels on one ray,
     with different phases).
   - **Statement 1:** `M`, the recovery of `(q,P)`, and remote preparation through the square root
     of `M^T` on the standard purification.
   - **Statement 2:** the isometry, `M=J^*𝟏J`, completion to `U` and the `conj(U)` form, the padded
     comparison `J'=TJ` and the mixing of lists, the converse from a random isometry into
     `L²(uniform on 12 points)` that vanishes on 3 points, and phase invariance.
   - **Statement 3:** forward and inverse maps, both weight bounds, product of weights equal to 1.
   - **Qubit:** the equator, latitude, poles and a mixed law (atoms plus a circle) at
     `ρ=diag(0.83,0.17)`.
   - **Break attempt:** a rank-one measurement on the rays of `V` that fails the density condition
     (poles swapped). It prepares the other pole at outcome "north", as the statement predicts; it is
     not of the form `M_μ`.
5. **Monte Carlo of the Scrooge law:**
   `bin/light -- .venv/bin/python scratch/review-fd-ensembles-r2/scrooge_mc.py`.
   - Setup: `r=3`, spectrum `(0.6,0.3,0.1)`, `4·10⁵` invariant samples, seed 7.
   - Mean weight `1.00019`.
   - `max|barycentre−ρ|=3.9e-4`, which is Monte Carlo error.
   - Weights lie in `[0.302,1.798]`, inside the bounds `[0.3,1.8]`.
   - `max|w·w_inv−1|=1.4e-15`.
6. **LaTeX:** compiled `nodes/main.tex` with this node alone, in `scratch/review-fd-ensembles-r2/t.tex`
   (`bin/light -- pdflatex`, two passes). Five pages, no errors, no warnings.
