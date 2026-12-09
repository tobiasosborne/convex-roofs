VERDICT: ACCEPT

# Review of rb-formation — round 1

Reviewer: Gemini 4 Neon (High)
Target: `nodes/rb-formation.md` (author: Astra; vital node), `test/rebit/rb-formation/check_rb_formation.py`, `runs/rebit/rb-formation/check.json`

Every numbered statement in `nodes/rb-formation.md` is mathematically true, proved on the page with explicit constants and clean dependence on $k$ and $N$, and confirmed by independent first-principles computations sharing no code with `src/` or `test/`. All citations to accepted nodes and local literature copies (`in-wootters`, `in-ecost`) match by exact statement, theorem, and equation number. I found **no blockers and no major issues**. Under the round-1 rule, the node is accepted; the five minor issues and four nits below can be applied directly without a second review round.

## Blockers

None.

## Major issues

None.

## Findings (minor issues and nits)

1. **[minor] Statement 3 (line 178) — commentary paragraph and forward reference inside the formal statement block.**
   - *What is wrong:* The second paragraph of Statement 3 ("The accepted general theorem [bo-formation]{.node}, Statement 1, gives… For a second derivation of the order on this span see [rb-bosons]{.node}, Statement 9. … Counting the labels below gives this upper bound even at a mixed target.") mixes comparative remarks and a forward reference to the proof ("Counting the labels below") inside the `::: {.statement}` environment.
   - *Fix:* Move the comparison with `[bo-formation]{.node}` Statements 1–2 and `[rb-bosons]{.node}` Statement 9 into a short remark immediately after Proof 3, keeping at most the one-sentence identification $\delta_N^S = (\log_2 D)/N$ inside Statement 3.

2. **[minor] Proof 3, Step 2 (lines 195–204) — define the random word $w$ and note exchange symmetry before bounding $H(w)$.**
   - *What is wrong:* Step 2 bounds $H(w) \ge N F(|x|)$ before explicitly defining the random variable $w \in \{0,1\}^N$ (the outcome of measuring the $N$ logical qubits in the computational basis $\{|00\rangle, |11\rangle\}$, whose law is $P(w) = \langle w|\Gamma|w\rangle = p_{|w|}/\binom{N}{|w|}$) or introducing $H$ as Shannon entropy in bits (currently stated at the start of Step 3, line 212). In addition, "Averaging over the preceding outcomes restores the original marginal of this slot" relies on exchange symmetry of $\Gamma \in \operatorname{Sym}^N V$ (so every slot has marginal $\rho$) and tacitly skips zero-probability prefixes (whose $2\times 2$ conditional block is identically zero).
   - *Fix:* Open Step 2 with one sentence defining $w \in \{0,1\}^N$ as the logical computational-basis measurement outcome of $\Gamma$ (with Shannon entropy $H$ in bits) and note that exchange symmetry gives every slot marginal $\rho$.

3. **[minor] Front matter `depends:` (line 6), Statement 1 Step 2 (line 54), and Statement 3 Step 1 (line 190) — citation precision.**
   - *What is wrong:*
     - Line 54 cites `[rf-flat]{.node}, Statement 2` for $c = 2|\alpha\beta|$; the formula $c(P_z) = 2|\det Z|$ is actually in `dictionary.tex` (Concurrence) and `[rf-flat]{.node}`, `[H4]` (assumed by Statement 2, with the logical-qubit calculation in the paragraph *The logical qubit*).
     - Line 190 cites "the two-qubit calculation of [bo-formation]{.node}" without naming the paragraph (**Two-qubit check**), which is where the spin-multiplet multiplicity is tied to Alice's permutation-factor dimension $f_j$.
     - Line 178 cites `[rb-bosons]{.node}, Statement 9` (accepted), which is omitted from `depends:` (fine as a comparison pointer, like `rf-duality` in `rb-toeplitz`, if labelled as such; also note for the orchestrator that `dag.md` line 123 currently lists `rb-closed` instead of `rb-toeplitz` for `rb-formation`).
   - *Fix:* Cite `dictionary.tex` / `[rf-flat]{.node}` `[H4]` on line 54, name the paragraph *Two-qubit check* of `[bo-formation]{.node}` on line 190, and mention `[rb-bosons]{.node}`, Statement 9 as a comparison cross-reference in `depends:` if desired.

4. **[minor] Missing "Closest prior results" remark (`CLAUDE.md` rule 7) and classical names in Proof 2.**
   - *What is wrong:* Unlike the other accepted nodes (`rb-toeplitz`, `rb-bosons`, `rf-flat`, `bo-formation`), `rb-formation` has no dedicated "Prior work / Closest prior results" paragraph summarising what comes from Wootters (1998), Vidal–Dür–Cirac (2002), Hayden–Horodecki–Terhal (2001), and Matsumoto–Hayashi (2007) versus what is specific here (the exact $T_k$ integral and roof-error equality, and the two-label accounting proof of the $(\log_2 D)/N$ mixed-disc bound). Also, Proof 2 constructs the Fejér kernel $K_M$ (line 119) and de la Vallée Poussin kernel $2K_{2k} - K_k$ (line 145) cleanly on the spot, without giving their literature names once in passing (`CLAUDE.md`, "The two standards").
   - *Fix:* Add a brief **Prior work** remark naming those sources and giving the names "Fejér" and "de la Vallée Poussin" once in passing.

5. **[minor] Hypothesis `[H4]` (line 259) and Statement 4 (line 265) — symbol reuse of $n$ instead of `dictionary.tex`'s $n_{\rm uses}$.**
   - *What is wrong:* In Statement 3, $n$ is the occupation of $|11\rangle$ (matching `dictionary.tex` line 332). In `[H4]` and Statement 4, $n$ is reused to count independently requested copies of $\rho$, whereas `dictionary.tex` (lines 182–185, 287, 415) reserves $n_{\rm uses}$ for the number of copies/uses so that occupation and copy count never share a letter. (The node does not conflate them and explicitly distinguishes $N$ and $n$ on line 296, so this is only a minor notation clash.)
   - *Fix:* Use $n_{\rm uses}$ (matching `dictionary.tex`) in `[H4]` and Statement 4, or note the local rebinding explicitly in `[H4]`. (Similarly, `h = \lfloor N/2 \rfloor` in `[H3]` reuses `dictionary.tex`'s cap-radius symbol `h`, already noted as a nit in `rb-bosons`.)

6. **[nit] Proof 3, Step 1 (line 190) — zero $Y$-marginal in the converse construction.**
   - *What is wrong:* When constructing the real states with amplitudes $\sqrt{p_n}$ and $(-1)^n\sqrt{p_n}$ to realise every $x$ in the SOCP range, the proof leaves implicit why their $Y$-marginal vanishes.
   - *Fix:* Add a clause: "(real symmetric states in the occupation basis have zero $Y$-mean, since $\mathrm d\Gamma(Y)$ is purely imaginary and antisymmetric)".

7. **[nit] Proof 2 Q.E.D. (line 145) and step cross-reference format (`print/FORMAT.md`).**
   - *What is wrong:* Proof 2 Q.E.D. proves the best-approximation inequality $T_{2k}/4 \le E_k(f) \le T_k$ without referencing Steps 1–3 to close the rest of Statement 2. Across Proofs 1, 3, and 4, earlier steps are cited as "Step 1", "Step 2", "Step 3" rather than "step $\langle1\rangle1$", "step $\langle1\rangle2$", "step $\langle1\rangle3$" (the convention used in `rb-toeplitz` and `rb-bosons`).
   - *Fix:* Add one closing sentence in Proof 2 Q.E.D. citing steps $\langle1\rangle1$–$\langle1\rangle3$, and optionally standardise step references to $\langle1\rangle k$.

8. **[nit] Line 71 — internal reference "Section 5 of the seed".**
   - *What is wrong:* "Section 5 of the seed" is an internal wave-4 phrase that will be opaque in the standalone node collection.
   - *Fix:* Name `explore/rebit/rebit.md` §5 explicitly (or phrase neutrally as a naive local-singularity estimate).

9. **[nit] Front matter `status:` / `status_note:` (lines 4–5) and tracked `runs/` timestamp.**
   - *What is wrong:* `status: "draft"` and `status_note: "Not yet reviewed."` should be updated by the orchestrator upon acceptance. Running `check_rb_formation.py` reproduces every single number identically and changes only the `commit` field in `runs/rebit/rb-formation/check.json` (restored from `HEAD` after rerunning).

## The two standards

### Elementary and self-contained
Passed with no undefined non-elementary notions. Every tool beyond linear algebra, probability, basic quantum mechanics, and Fock space is either in `dictionary.tex` (concurrence, Schur sectors, $L_N^S$, $\delta_N^S$, LOCC, $E_C$, $E_D$) or built explicitly on the spot: the Fejér and de la Vallée Poussin kernels are defined by formula in Proof 2, and the entanglement-breaking condition of Vidal–Dür–Cirac is stated directly in elementary terms ("Even with an attached system, the output is a mixture of Alice's basis states tensored with conditional states of that system") before naming the literature term once in passing.

### From the Book — Is this the natural form?
Yes — this is one of the cleanest nodes in the repo.
- **Statement 1** reduces both the real and complex roofs to a 10-line flat-concurrence + Jensen proof, matching `rf-flat` seamlessly.
- **Statement 2** is genuinely from the Book: obtaining $\widehat f_0 = 2 - 1/\ln 2$ from $f(0)=0$ and the elementary identity $2/[(2j-1)(2j)(2j+1)] = \int_0^1 t^{2j-2}(1-t)^2\,dt$ gives the exact uniform error $T_k$, its sharp two-sided envelope $A_d \le T_k \le A_d(1 + 2/(d+3))$, and the exact roof-error equality in half a page, while the four-line $2K_{2k} - K_k$ argument proves that no degree-$k$ trigonometric polynomial can beat $k^{-2}$ order.
- **Statement 3** is a major simplification over the earlier proof in `rb-bosons` Statement 9: the sequential bit-reading chain rule $H(w) \ge N F(|x|)$ combined with the exact accounting identity $H(w) - N\sum_n p_n b_n = H(n,j)$ removes all $\kappa, \eta$ perturbation terms and delivers the exact dictionary constant $\delta_N^S = (\log_2 D)/N$ uniformly over the entire mixed disc for every $N \ge 1$. When assembling `rebit/paper.md`, this two-label accounting proof should be the sole proof of the $(\log N)/N$ rate on $\operatorname{span}\{|00\rangle, |11\rangle\}$ rather than repeating `rb-bosons` Statement 9's looser derivation.
- **Statement 4** states the exact scope of `in-ecost` honestly, clearly separating asymptotic complex LOCC from finite-block or real-only protocols and noting irreversibility ($E_D < E_C$) on the $x$-diameter.

## Checked

All checks were run under `bin/light` from `/home/tobias/Projects/convex-roofs`. Independent attack code (importing nothing from `src/` or `test/`) is saved in `scratch/rb-formation-review/attack_rb_formation.py`.

1. **Rerun of the node's own check:**
   `bin/light -- .venv/bin/python -I test/rebit/rb-formation/check_rb_formation.py` passed with exit code 0. Diffing `runs/rebit/rb-formation/check.json` showed zero numerical changes (only `"commit"` updated from `39815de` to `7cb9251`); restored tracked file with `git show HEAD:runs/rebit/rb-formation/check.json > runs/rebit/rb-formation/check.json`. Every number in the node's table (lines 237–245) and Check block (lines 249–251) matches `check.json` to the last rounded digit.
2. **Statement 1 — independent complex roof on $V = \operatorname{span}\{|00\rangle, |11\rangle\}$:**
   - Continuous search over all 4-ray complex decompositions via the Schrödinger–HJW isometry parameterisation ($U \in \mathbb C^{4\times 2}$, $U^* U = I_2$, 12 BFGS starts + 500 random isometries per state) on 13 states (10 real states across interior, diameter, and rim, plus 3 off-real states in the logical Bloch ball for "What the qubit adds"): $\max(F(s) - E_{\rm HJW}) = 7.77\times 10^{-16}$, $\max|E_{\rm HJW} - F(s)| = 5.63\times 10^{-10}$.
   - Fine-grid LP over 4,362 complex rays on the Bloch sphere of $V$ (4,000 Fibonacci rays + 360 equatorial rays + poles): never below $F(s)$ ($\max(F(s) - E_{\rm LP}) = 0$), upper discretization gap $\le 3.99\times 10^{-4}$.
   - Verified chord weights, means, and endpoint entropies on 100 random states in the disc (error $< 10^{-14}$), and finite-difference checked $F'(s), F''(s) > 0$.
3. **Statement 2 — Fourier coefficients, asymptotics to $k = 500$, Toeplitz roof, and minimax error:**
   - Independent quadrature ($\ell = 0,\dots,30$, max error $7.34\times 10^{-16}$) and 16,384-point FFT ($\ell = 0,\dots,99$, max error $7.89\times 10^{-13}$) match $\widehat f_0 = 2 - 1/\ln 2$ and $\widehat f_{2j} = -1/[2j(4j^2-1)\ln 2]$.
   - Checked $A_d \le T_k \le A_d(1 + 2/(d+3))$ at every integer $k = 1,\dots,500$, and verified $k^2 T_k \to 1/(2\ln 2) = 0.7213475204$: e.g., $k=100 \mapsto 0.707099$, $k=200 \mapsto 0.714179$, $k=300 \mapsto 0.716559$, $k=400 \mapsto 0.717752$, $k=500 \mapsto 0.718469$.
   - Independent CVXPY Toeplitz SDP for $R_{f_k}(m)$ at $k \in \{1, 2, 4, 8, 12\}$ across 8 states confirmed $|R_{f_k}(m) - R_f(m)| \le T_k$ everywhere and exact equality $R_{f_k}(m) - R_f(m) = T_k$ along $x = 0$ (and showed $R_{f_k} < R_f$ can occur near $m = i$, e.g., $-0.4427$ at $k=1$, $-0.0137$ at $k=4$, matching the node's careful wording).
   - Computed exact minimax trigonometric polynomial error $E_k(f)$ by LP on a 4,097-point grid for $k \in \{1, 2, 3, 4, 6, 8, 12, 16\}$: confirmed $T_{2k}/4 \le E_k(f) \le T_k$ in every case (e.g., $E_k/T_k = 0.8972$ at $k=1$, $0.5548$ at $k=8$, $0.5077$ at $k=16$).
4. **Statement 3 — first-principles spin projectors, complex vs real SDP vs SOCP, accounting identity, and $(\log N)/N$ bounds:**
   - Built $S^2$ explicitly on Alice's $(\mathbb C^2)^{\otimes N}$ for $N = 1,\dots,6$, extracted the spin projectors $\Pi_j^A$, verified $\operatorname{rank}\Pi_j^A = (N - 2j + 1)f_j$, and compressed $C_N/N$ directly onto $\operatorname{Sym}^N V$: matches $b_n$ to $1.11\times 10^{-16}$.
   - Solved the full complex Hermitian SDP on $\operatorname{Sym}^N V$ (enforcing $\operatorname{Tr}(X\Gamma^{(1)})=x$, $\operatorname{Tr}(Y\Gamma^{(1)})=0$, $\operatorname{Tr}(Z\Gamma^{(1)})=z$), the real symmetric SDP, and the SOCP on $N = 1,\dots,6$ across 5 interior states (Clarabel max discrepancy $1.07\times 10^{-8}$) and 2 rim states (matching the exact binomial condensate values, plus exact $N=3$ closed form on $z=0$).
   - Reproduced all 7 table rows ($N = 2, 3, 4, 8, 16, 32, 48$ at $0.8i$ and $i$) to all 5 printed decimals, verified $0 \le F(|x|) - L_N^S(\rho) \le (\log_2 D)/N$ and the `bo-formation` Statement 2 bound $4u + 3u^2$, verified the Bell lower and upper bounds $\log_2(h+1)/(2N) \le 1 - L_N^S(\rho_{m=i}) \le (\log_2 D)/N$ for all $N = 1,\dots,200$, and verified $H(w) - N\sum_n p_n b_n = H(n,j)$ (max error $1.33\times 10^{-15}$) and $H(w) \ge N F(|x|)$ on 80 random complex states for $N = 1,\dots,8$.
5. **Statement 4 & local literature audit:**
   - Read local copies `refs/wootters-1998-formation-quant-ph-9709029/paper.txt` (Eqs. (6)–(10)), `refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131/paper.txt` (Example 1 Eqs. (7)–(10), unnumbered Theorem Eq. (12), and Eqs. (2)–(4) for $E_D = 1 - h_2(p) < E_C$), and `refs/hayden-2000-entanglement-cost-quant-ph-0008134/paper.txt` (Theorem 1, Eq. (7)). Every theorem, equation number, and hypothesis matches the node verbatim.
