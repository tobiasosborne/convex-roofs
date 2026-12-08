# Wave 1 Verification Report — Neon Verifier 1

Target claims: V1–V6 (Stage B: "check what the plan will lean on").
Notation follows [dictionary.tex](file:///home/tobias/Projects/convex-roofs/dictionary.tex) ($\roof_f$, $L_N^{\rm pol}$, $L_N^S$, $H_N$, $\dG$, $\theta_N$, $\mathcal{M}(\rho)$, $n_{\rm uses}$).

---

## V1. Qubit $y_Z^2$ bosonic energy gap — verdict: HOLDS (for both drafts; prompt summary omitted odd-$N$ branch)

- **Claim as stated.**
  - [astra-bosons.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-bosons.md#L84-L90) Statement 8: for a qubit ($r=2$), $Z = \operatorname{diag}(1,-1)$, $f = y_Z^2$ ($y_Z(P) = \Tr(ZP)$), $\rho = I/2$, $\roof_f(I/2) = 0$, $K_2 = Z \otimes Z$ on $\Sym^2(\mathbb{C}^2)$, and for $N \ge 2$,
    $$H_N = \frac{\dG(Z)^2 - N I}{N(N-1)}, \qquad L_N^{\rm pol}(y_Z^2; I/2) = \begin{cases} -1/(N-1), & N \text{ even}, \\ -1/N, & N \text{ odd}. \end{cases}$$
  - [muse-alt.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/muse-alt.md#L183-L206) S6 (proof in [§3.5](file:///home/tobias/Projects/convex-roofs/plan/drafts/muse-alt.md#L507-L551)): states the **exact same formula** for $N \ge 2$: $\roof_f(I/2) = 0$, $L_N^{\rm pol}(f; I/2) = -1/(N-1)$ ($N$ even) and $-1/N$ ($N$ odd), attained by Dicke states (middle Dicke state for even $N$, equal mixture of the two adjacent middle Dicke states for odd $N$).
  - **Agreement between drafts:** Both drafts state the exact same two-branch result and agree completely. *(Note: the verification prompt's one-line paraphrase wrote only "$-1/(N-1)$", omitting the odd-$N$ branch $-1/N$; both drafts correctly distinguish even and odd $N$.)*

- **Independent derivation [PROVED].**
  1. *Roof:* $f(P) = (\Tr(ZP))^2 \ge 0$ for every pure state $P$. The equatorial ensemble $\mu = \frac{1}{2}\delta_{\ket{+}} + \frac{1}{2}\delta_{\ket{-}}$ has barycentre $\frac{1}{2}(\frac{I+X}{2} + \frac{I-X}{2}) = I/2$ and $y_Z(\ket{\pm}\bra{\pm}) = 0$, so $\int f\,d\mu = 0$. Hence $\roof_f(I/2) = 0$.
  2. *Bosonic Hamiltonian:* For any unit $z \in \mathbb{C}^2$, $\bra{z;2}(Z \otimes Z)\ket{z;2} = (\bra{z}Z\ket{z})^2 = y_Z(P_z)^2 = f(P_z)$, and $Z \otimes Z$ commutes with swap, so $K_2 = (Z \otimes Z)|_{\Sym^2(\mathbb{C}^2)}$. For $N \ge 2$,
     $$H_N = \binom{N}{2}^{-1} \sum_{1 \le i < j \le N} Z_i Z_j \Big|_{\Sym^N(\mathbb{C}^2)}.$$
     Since $\dG(Z) = \sum_{i=1}^N Z_i$ and $Z_i^2 = I$, $[Z_i, Z_j] = 0$, we have $\dG(Z)^2 = NI + 2\sum_{i<j} Z_i Z_j = NI + N(N-1)H_N$, so $H_N = (\dG(Z)^2 - NI)/(N(N-1))$.
  3. *Spectrum and constrained minimum:* In the occupation basis $\ket{N-j, j}$ ($j = 0, \dots, N$), $\dG(Z)\ket{N-j, j} = (N-2j)\ket{N-j, j}$, so the eigenvalues of $H_N$ are $((N-2j)^2 - N)/(N(N-1))$.
     - For even $N = 2m$ ($m \ge 1$): $(N-2j)^2 \ge 0$, with minimum $0$ at $j = m$, giving $\lambda_{\min}(H_N) = -1/(N-1)$. The pure Dicke state $\Gamma = \ket{m, m}\bra{m, m}$ has $(\Gamma^{(1)})_{00} = m/N = 1/2$, $(\Gamma^{(1)})_{11} = m/N = 1/2$, and $(\Gamma^{(1)})_{01} = \bra{m,m}a_1^\dagger a_0\ket{m,m}/N = 0$, so $\Gamma^{(1)} = I/2$. Thus $L_N^{\rm pol}(y_Z^2; I/2) = -1/(N-1)$.
     - For odd $N = 2m+1$ ($m \ge 1$): $N - 2j$ is odd, so $(N-2j)^2 \ge 1$, attained iff $j \in \{m, m+1\}$, giving $\lambda_{\min}(H_N) = (1 - N)/(N(N-1)) = -1/N$. The equal *mixture* $\Gamma = \frac{1}{2}\ket{m+1, m}\bra{m+1, m} + \frac{1}{2}\ket{m, m+1}\bra{m, m+1}$ lies in the ground eigenspace and has diagonal $\Gamma^{(1)} = \operatorname{diag}(\frac{m+1+m}{2N}, \frac{m+m+1}{2N}) = I/2$ (note that a coherent superposition would have nonzero off-diagonal $\langle a_1^\dagger a_0\rangle$, violating $\Gamma^{(1)} = I/2$). Thus $L_N^{\rm pol}(y_Z^2; I/2) = -1/N$.
  4. In both parities, $L_N^{\rm pol}(y_Z^2; I/2) < 0 = \roof_f(I/2)$ at every finite $N \ge 2$.

- **Numerics [NUMERICS].**
  - Script: [verify_v1_v2.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v1_v2.py), run via `bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v1_v2.py` (seed `20261208`, exact float64 occupation-basis construction and dual optimization).
  - Tested $N = 2, 3, \dots, 12$: verified $\|H_N - (\dG(Z)^2 - NI)/(N(N-1))\|_{\max}$, exact ground eigenvalue, attaining state's energy and $\|\Gamma^{(1)} - I/2\|_{\max}$, and independent dual $\max_W[\Tr(W\rho) + \lambda_{\min}(H_N - \dG(W)/N)]$.
  - Largest discrepancy across $N = 2 \dots 12$: $9.99 \times 10^{-16}$.

- **Draft tags and citations.**
  - `astra-bosons.md` Statement 8 tag `[PROVED]`: accurate.
  - `muse-alt.md` S6 tags (`[PROVED: ordering and exact example in §3.5. CITED: convergence input. GUESS: sharp constants]`): accurate. Its citation of Lewin–Nam–Rougerie (`refs/lewin-2013-definetti-bosonic-1310.2200/paper.txt`) Theorem 2.1 eqs. (2.6)–(2.7), eq. (2.5), and Theorem 2.2 eq. (2.8) matches the local copy [CITED].

---

## V2. Bosonic gap upper bound $t(K_2)/(N-1)$ — verdict: HOLDS

- **Claim as stated.**
  [astra-bosons.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-bosons.md#L69-L83) Statement 7 (with attainment in [Statement 8](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-bosons.md#L84-L90)): For a degree-2 cost $f(z) = \bra{z;2}K_2\ket{z;2}$ on $V$ ($\dim V = r$), project $K_2\ket{z;2}$ onto $\Sym^2(z^\perp)$; in an orthonormal basis of $z^\perp$, its coefficients form a complex symmetric matrix, and $t(K_2)$ is the supremum over unit $z \in V$ of the sum of its singular values ($0$ for $r=1$). For $N \ge 2$,
  $$0 \le \roof_f(\rho) - L_N^{\rm pol}(f;\rho) \le \frac{t(K_2)}{N-1} \le \frac{\sqrt{r-1}}{N-1}\inf_{W=W^\dagger}\big\|K_2 - \dG(W)|_{\Sym^2 V}/2\big\|_{\rm op}. \tag{2}$$
  Attained at every even $N \ge 2$ by $r=2$, $K_2 = Z \otimes Z$, $\rho = I/2$ (Statement 8). Equivalently (line 82), every attainable two-particle marginal $\Gamma^{(2)}$ has a condensate mixture of the same first marginal $\rho$ within $\sqrt{r-1}/(N-1)$ in **full trace norm** $\|\cdot\|_1$.

- **Independent derivation [PROVED].**
  1. *Definition of $t(K_2)$:* For unit $z \in V$ ($r \ge 2$) and an orthonormal basis $(e_1, \dots, e_{r-1})$ of $z^\perp$, write $B_z = P_{\Sym^2(z^\perp)} K_2\ket{z;2} = \sum_{p,q=1}^{r-1} Z_{pq}\, e_p \otimes e_q$ with $Z_{pq} = \langle e_p \otimes e_q, K_2\ket{z;2}\rangle$ (so $Z^T = Z$ and $\|Z\|_F = \|B_z\|_2$; changing the orthonormal basis of $z^\perp$ transforms $Z \mapsto U^T Z U$, preserving all singular values). Then $t(K_2) = \sup_{\|z\|=1}\|Z\|_1$ (matching $\tau(K_2)$ in Jeronimo–Wu–Xu eqs. (3.12), (3.15)–(3.16)). *(Expository note: the draft should explicitly specify the tensor-product basis $e_p \otimes e_q$ rather than leaving "its coefficients" open to confusion with the $\sqrt{2}$-rescaled occupation basis, though its remark on multiplying on both sides by unitaries fixes the intended convention.)*
  2. *Unconstrained input (Jeronimo–Wu–Xu Prop. 3.5, checked independently):* For any Hermitian $M$ on $\Sym^2 V$ ($r, N \ge 2$), let $\psi \in \Sym^N V$ be a unit top eigenvector of $M^{[N]}$ with eigenvalue $\lambda = \lambda_{\max}(M^{[N]})$, and pick $u \in \arg\max_{\|v\|=1}|\langle v^{\otimes N}, \psi\rangle|$ with phase adjusted so $c = \langle u^{\otimes N}, \psi\rangle > 0$. Setting $u_t = (u + tv)/\sqrt{1+|t|^2}$ ($v \perp u$, $\|v\|=1$) and expanding $|\langle u_t^{\otimes N}, \psi\rangle|^2$ at $t=0$ gives first-order optimality $\langle v \otimes u^{\otimes(N-1)}, \psi\rangle = 0$ and second-order optimality $-Nc^2 + 2\binom{N}{2}c|\langle v^{\otimes 2} \otimes u^{\otimes(N-2)}, \psi\rangle| \le 0$, i.e. $|\langle v^{\otimes 2}, \zeta_u\rangle| \le c/(N-1)$, where $\eta_u = (\bra{u}^{\otimes(N-2)} \otimes I)\psi = c u^{\otimes 2} + \zeta_u$ with $\zeta_u \in \Sym^2(u^\perp)$. Writing $M u^{\otimes 2} = a_M(u) u^{\otimes 2} + \xi_u + B_u$ orthogonally ($\xi_u \in u \vee u^\perp$, $B_u \in \Sym^2(u^\perp)$) gives $(\lambda - a_M(u))c = \langle B_u, \zeta_u\rangle$. Using the Takagi decomposition $B_u = \sum_i s_i w_i^{\otimes 2}$ ($w_i \in u^\perp$ orthonormal, $s_i \ge 0$, $\sum_i s_i = \|\operatorname{Mat}_u(B_u)\|_1$),
     $$|\lambda - a_M(u)| = \frac{|\langle B_u, \zeta_u\rangle|}{c} \le \frac{\sum_i s_i \sup_{v \perp u, \|v\|=1}|\langle v^{\otimes 2}, \zeta_u\rangle|}{c} \le \frac{\|\operatorname{Mat}_u(B_u)\|_1}{N-1} \le \frac{t(M)}{N-1},$$
     whence $\lambda_{\max}(M^{[N]}) - \max_{\|z\|=1} a_M(z) \le t(M)/(N-1)$.
  3. *Fixed-density shift and duality:* For any Hermitian $W$ on $V$, set $M_W = -(K_2 - \frac{1}{2}\dG(W)|_{\Sym^2 V})$. Because $\frac{1}{2}\dG(W)\ket{z;2} = \frac{1}{2}(Wz \otimes z + z \otimes Wz) \in \mathbb{C}z^{\otimes 2} \oplus (z \vee z^\perp)$ is orthogonal to $\Sym^2(z^\perp)$, we have $P_{\Sym^2(z^\perp)} M_W\ket{z;2} = -P_{\Sym^2(z^\perp)} K_2\ket{z;2}$, so $t(M_W) = t(K_2)$. Its $N$-boson lift is $M_W^{[N]} = -(H_N - \frac{1}{N}\dG(W))$ and its max symbol is $\max_z (-g_W(P_z)) = -e(W)$. Applying step 2 gives $\lambda_{\min}(H_N - \frac{1}{N}\dG(W)) \ge e(W) - t(K_2)/(N-1)$. For every state $\Gamma$ on $\Sym^N V$ with $\Gamma^{(1)} = \rho$, $\Tr(H_N\Gamma) \ge \Tr(W\rho) + e(W) - t(K_2)/(N-1)$. Taking $\min_\Gamma$ and then $\sup_W$ (by convex-roof duality; attainment of $W$ on $V = \supp\rho$ is not even needed, though it holds by `rf-duality`) yields $\roof_f(\rho) - L_N^{\rm pol}(f;\rho) \le t(K_2)/(N-1)$. (For $r=1$, both sides are $0$.)
  4. *Operator-norm bound:* By Cauchy–Schwarz on the $r-1$ singular values of $Z = \operatorname{Mat}_z(P_{\Sym^2(z^\perp)} M_W\ket{z;2})$, $\|Z\|_1 \le \sqrt{r-1}\|Z\|_F = \sqrt{r-1}\|P_{\Sym^2(z^\perp)} M_W\ket{z;2}\|_2 \le \sqrt{r-1}\|M_W\|_{\rm op}$. Taking $\sup_z$ and $\inf_W$ gives the rightmost inequality in (2).
  5. *Attainment:* For $r=2$, $K_2 = Z \otimes Z$, $\rho = I/2$, writing $z = (\cos\frac{\theta}{2}, e^{i\phi}\sin\frac{\theta}{2})^T$ and $w = (-\sin\frac{\theta}{2}, e^{i\phi}\cos\frac{\theta}{2})^T \in z^\perp$ gives the $1\times 1$ matrix $Z_{11} = \langle w|Z|z\rangle^2 = \sin^2\theta$, so $t(Z \otimes Z) = \sup_\theta \sin^2\theta = 1$. Since $\|Z \otimes Z\|_{\rm op} = 1$, $\inf_W \|Z\otimes Z - \frac{1}{2}\dG(W)|_{\Sym^2}\|_{\rm op} = 1$ as well. By V1, for every even $N \ge 2$, $\roof_f(I/2) - L_N^{\rm pol}(f; I/2) = 1/(N-1)$, attaining **both** bounds in (2) with equality.
  6. *Trace-norm equivalence (line 82):* With $C_\rho = \{\int P^{\otimes 2}\,d\mu(P) : \mu \in \mathcal{M}(\rho)\}$ (compact convex), Hahn–Banach / minimax gives $\min_{\sigma \in C_\rho}\|\Gamma^{(2)} - \sigma\|_1 = \max_{\|K_2\|_{\rm op} \le 1}(\roof_f(\rho) - \Tr(K_2\Gamma^{(2)})) \le \sqrt{r-1}/(N-1)$ in **full trace norm** $\|\cdot\|_1$ (half this in trace distance, matching Jeronimo–Wu–Xu Thm. 3.1). Conversely, for any $\sigma \in C_\rho$ with $\|\Gamma^{(2)} - \sigma\|_1 \le \sqrt{r-1}/(N-1)$, $\Tr(\dG(W)|_{\Sym^2}(\sigma - \Gamma^{(2)})) = 0$, recovering the rightmost inequality in (2).

- **Numerics [NUMERICS].**
  - Scripts: [verify_v1_v2.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v1_v2.py) (seed `20261208`) and [verify_v2_constrained.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v2_constrained.py) (seed `20261212`), run under `bin/light -- .venv/bin/python`.
  - Attaining example: $t(Z \otimes Z) = 0.999999999999$ (discrepancy $8.89 \times 10^{-13}$ from $1$); at $N=2, r=2$, $\|\ket{1,1}\bra{1,1} - \sigma_{\rm equator}\|_1 = 1.000000000000 = \sqrt{r-1}/(N-1)$.
  - Unconstrained Prop. 3.5 check (`verify_v1_v2.py`, 10 random unit-norm Hermitian $M$ per $r$, $N = 2 \dots 5$): max ratio $(\lambda_{\max}(M^{[N]}) - h(M))/(t(M)/(N-1))$ was $0.662874$ ($r=2$) and $0.392163$ ($r=3$), all $\le 1$.
  - Constrained Statement 7 check (`verify_v2_constrained.py`, 10 random unit-norm $K_2$ and random full-rank $\rho$ for $r=2$, $N = 2 \dots 5$, with $\roof_f(\rho)$ solved via exact global LP on a 2000-point Fibonacci Bloch grid): max ratio $(\roof_f(\rho) - L_N^{\rm pol})/(t(K_2)/(N-1)) = 0.425499 \le 1$, max ratio to $\inf_W \|K_2 - \frac{1}{2}\dG(W)|_{\Sym^2}\|_{\rm op}/(N-1) = 0.380981 \le 1$. For $r=3$ (5 random $K_2$): max $t(K_2)/(\sqrt{2}\inf_W \|K_2 - \frac{1}{2}\dG(W)|_{\Sym^2}\|_{\rm op}) = 0.897783 \le 1$.

- **Draft tags and citations.**
  - Tags `[PROVED]` and `[CITED]`: accurate.
  - Citation Jeronimo–Wu–Xu (2026 preprint), Prop. 3.5, eqs. (3.16)–(3.21), Fact 3.4: verified locally in [refs/jeronimo-2026-argmax-definetti-2608.02590/paper.txt](file:///home/tobias/Projects/convex-roofs/refs/jeronimo-2026-argmax-definetti-2608.02590/paper.txt) (lines 1352–1578; Fact 3.4 is (3.14)–(3.15), $\tau(M)$ is (3.16), Prop. 3.5 is (3.17)–(3.18), proof is (3.19)–(3.21) using Lemma 3.3). Exact match [CITED].

---

## V3. Last-particle rounding and exact mean — verdict: HOLDS

- **Claim as stated.**
  [astra-bosons.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-bosons.md#L53-L67) Statement 6: For every state $\Gamma$ on $\Sym^N V$ ($\dim V = r$, $N > 1$), there is an explicit probability law $\mu \in \mathcal{M}(\Gamma^{(1)})$ (independent of $k$) such that for all $1 \le k < N$, with $\theta_N = (r-1)/(N+r-1)$,
  $$\|\Gamma^{(k)} - \Gamma_k[\mu]\|_1 \le \min\left\{2,\; 2k(k-1)\theta_N + \frac{4rk(k-1)}{N-1}\right\}, \tag{1}$$
  with right-hand side $0$ at $k=1$, and a coupling $(w, z)$ with $w \sim \mu$ and $\mathbb{E}[\operatorname{dist}(P_w, P_z)^2] = \theta_N$. Also claims the growing-$k$ bound $\|\Gamma^{(k)} - \Gamma_k[\mu]\|_1 \le 2rk/(N-1) + 2\sqrt{k\theta_N}$ and the $O_{r,k}(1/N)$ consequence for $\roof_f - L_N^{\rm pol}$ by multiplying (1) by $\min_{c \in \mathbb{R}}\|K_k - cI\|_{\rm op}$.

- **Independent derivation [PROVED].**
  1. *Construction and exact mean:* Write $\Gamma = \sum_a \lambda_a \ket{\Psi_a}\bra{\Psi_a}$ on $\Sym^N V \subset V \otimes \Sym^M V$ with $M = N - 1 \ge 1$. On $\Sym^M V$, the coherent-state POVM $D_M P_z^{\otimes M}\,d\nu(z)$ resolves the identity $\Pi_{\Sym^M V}$ (by $U(V)$-invariance / Schur's lemma and trace $D_M$, or directly by the occupation-basis Gaussian monomial integral). Given component $a$ and outcome $z$, define the unnormalized last-particle vector $v_{a,z} = (I_V \otimes \bra{z;M})\ket{\Psi_a} \in V$. Sample $(a, z)$ with weight $\lambda_a D_M \|v_{a,z}\|^2\,d\nu(z)$ (total mass $\sum_a \lambda_a \bra{\Psi_a}(I_V \otimes \Pi_{\Sym^M V})\ket{\Psi_a} = 1$), and set $w = v_{a,z}/\|v_{a,z}\|$ on $\{v_{a,z} \ne 0\}$ (null set otherwise). Let $\mu$ be the law of $P_w$. Then:
     $$\int P\,d\mu(P) = \sum_a \lambda_a \int D_M \ket{v_{a,z}}\bra{v_{a,z}}\,d\nu(z) = \sum_a \lambda_a \Tr_{2\dots N}\big[(I_V \otimes \Pi_{\Sym^M V})\ket{\Psi_a}\bra{\Psi_a}\big] = \Gamma^{(1)}.$$
     So $\mu \in \mathcal{M}(\Gamma^{(1)})$ **exactly** (and equivalently, any pure decomposition of the conditional last-particle state $\sigma_z = p(z)^{-1} D_M \Tr_{2\dots N}((I_V \otimes P_z^{\otimes M})\Gamma)$ has the same conditional mean $\mathbb{E}[P_w \mid z] = \sigma_z$).
  2. *Coupling distance:*
     $$\mathbb{E}[\Tr(P_w P_z)] = \sum_a \lambda_a D_M \int |\langle z, v_{a,z}\rangle|^2\,d\nu(z) = D_M \int \bra{z;N}\Gamma\ket{z;N}\,d\nu(z) = \frac{D_M}{D_N}\Tr(\Pi_{\Sym^N V}\Gamma) = \frac{D_{N-1}}{D_N}.$$
     Since $D_{N-1}/D_N = \binom{N+r-2}{r-1}/\binom{N+r-1}{r-1} = N/(N+r-1) = 1 - \theta_N$, we obtain $\mathbb{E}[\operatorname{dist}(P_w, P_z)^2] = \mathbb{E}[1 - \Tr(P_w P_z)] = \theta_N$ exactly (including $N=1$ with $M=0$, $D_0=1$, $\theta_1 = (r-1)/r$).
  3. *Taylor expansion (step ⟨1⟩2):* Let $P = P_w$, $Q = P_z$, and $g(t) = ((1-t)Q + tP)^{\otimes k}$ for $t \in [0,1]$. Then $g(0) = Q^{\otimes k}$, $g(1) = P^{\otimes k}$, and
     $$g(0) + g'(0) = \sum_{i=1}^k Q^{\otimes(i-1)} \otimes P \otimes Q^{\otimes(k-i)} - (k-1)Q^{\otimes k},$$
     whose expectation is $\sum_{i=1}^k J_i - (k-1)A$ with $A = \mathbb{E}[Q^{\otimes k}]$ and $J_i = \mathbb{E}[Q^{\otimes(i-1)} \otimes P \otimes Q^{\otimes(k-i)}]$. The second derivative $g''(t)$ is the sum of $k(k-1)$ terms (one for each ordered pair $i \ne j$), each placing $(P-Q)$ in slots $i, j$ and the density matrix $(1-t)Q + tP$ (trace norm $1$) in the remaining $k-2$ slots. Thus $\|g''(t)\|_1 \le k(k-1)\|P-Q\|_1^2 = 4k(k-1)(1 - \Tr(PQ))$ for all $t \in [0,1]$. By Taylor's integral remainder ($\int_0^1 (1-t)\,dt = \frac{1}{2}$),
     $$\Big\|\Gamma_k[\mu] - \Big(\sum_{i=1}^k J_i - (k-1)A\Big)\Big\|_1 \le \mathbb{E}\int_0^1 (1-t)\|g''(t)\|_1\,dt \le \frac{1}{2}\cdot 4k(k-1)\mathbb{E}[1 - \Tr(PQ)] = 2k(k-1)\theta_N.$$
  4. *Application of Chiribella (step ⟨1⟩3):* In [Chiribella (2010)](file:///home/tobias/Projects/convex-roofs/refs/chiribella-2010-estimation-cloning-1010.1875/paper.txt), Theorem 3, eq. (13) [CITED] proves that for any auxiliary space $\mathcal{H}_A$ and any $j \le M$,
     $$\|\mathcal{U}^{\rm MeasPrep}_{M,j} - \Tr_{M-j}\|_\diamond \le 4\Big(1 - \sqrt{D_{M-j}/D_M}\Big) \le \frac{2rj}{M},$$
     where $\|\cdot\|_1$ in Chiribella's proof (eq. (14) and lines 432–438 of `paper.txt`) is the full trace norm $\Tr|\cdot|$ (verified locally: $D_{M-j}/D_M = \prod_{s=1}^{r-1}(1 - j/(M+s)) \ge (1 - j/M)^r$, so for $r \ge 2$, $\sqrt{D_{M-j}/D_M} \ge (1 - j/M)^{r/2} \ge 1 - rj/(2M)$, giving $4(1 - \sqrt{D_{M-j}/D_M}) \le 2rj/M$; for $r=1$ or $j=0$, both sides are $0$).
     - With $M = N - 1$ and $j = k \le M$ applied to $\Gamma^{(M)}$: $A = \mathcal{U}^{\rm MeasPrep}_{M,k}(\Gamma^{(M)})$ and $\Tr_{M-k}(\Gamma^{(M)}) = \Gamma^{(k)}$, so $\|A - \Gamma^{(k)}\|_1 \le 2rk/(N-1)$.
     - With $\mathcal{H}_A = V$ (the held-out particle placed in slot $i$ by symmetry of $\Gamma$) and $j = k - 1 \le M - 1$: $(\mathcal{I}_A \otimes \mathcal{U}^{\rm MeasPrep}_{M, k-1})(\Gamma)$ puts $\mathbb{E}[P_w \mid z] = \sigma_z$ in slot $i$ and $Q^{\otimes(k-1)}$ in the remaining slots, giving exactly $J_i$, while $(\mathcal{I}_A \otimes \Tr_{M-(k-1)})(\Gamma) = \Gamma^{(k)}$. Hence $\|J_i - \Gamma^{(k)}\|_1 \le 2r(k-1)/(N-1)$ (and $0$ at $k=1$).
     - Since $\Gamma^{(k)} - (\sum_{i=1}^k J_i - (k-1)A) = \sum_{i=1}^k (\Gamma^{(k)} - J_i) - (k-1)(\Gamma^{(k)} - A)$, the triangle inequality gives
       $$\Big\|\Gamma^{(k)} - \Big(\sum_{i=1}^k J_i - (k-1)A\Big)\Big\|_1 \le k\cdot\frac{2r(k-1)}{N-1} + (k-1)\cdot\frac{2rk}{N-1} = \frac{4rk(k-1)}{N-1}.$$
     Combining with step 3 and the trivial trace-norm bound $\|\Gamma^{(k)} - \Gamma_k[\mu]\|_1 \le 2$ yields (1).
  5. *Growing-$k$ bound and roof consequence:* Using $\|\Gamma^{(k)} - \Gamma_k[\mu]\|_1 \le \|\Gamma^{(k)} - A\|_1 + \mathbb{E}\|P^{\otimes k} - Q^{\otimes k}\|_1$ with $\|P^{\otimes k} - Q^{\otimes k}\|_1 = 2\sqrt{1 - (\Tr PQ)^k} \le 2\sqrt{k(1 - \Tr PQ)}$ (Bernoulli's inequality) and Jensen's inequality gives $\le 2rk/(N-1) + 2\sqrt{k\theta_N}$. Multiplying (1) by $\min_{c \in \mathbb{R}}\|K_k - cI\|_{\rm op}$ bounds $\Tr(K_k(\Gamma_k[\mu] - \Gamma^{(k)}))$ because $\Tr(\Gamma_k[\mu] - \Gamma^{(k)}) = 0$, giving an explicit $O_{r,k}(1/N)$ bound on $\roof_f(\rho) - L_N^{\rm pol}(f;\rho)$ independent of $\lambda_{\min}(\rho)$.

- **Numerics [NUMERICS].**
  - Scripts: [verify_v3.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v3.py) (seed `20261209`, $r=2$ Gauss–Legendre $50 \times 50$ Bloch quadrature for $N=2\dots 6, k=1\dots\min(N-1,3)$ on Dicke and random pure states; $r=3$ Monte Carlo with $40{,}000$ Haar samples for $(N,k) \in \{(3,2),(4,2),(5,2),(5,3)\}$) and [verify_v3_largeN.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v3_largeN.py) (seed `20261211`, $r=2$ Gauss–Legendre $80 \times 80$ quadrature for $N=20, 30, k=2$ where the bound is strictly $< 2$: $1.03258$ at $N=20$, $0.68076$ at $N=30$).
  - Exactness checks ($r=2$ quadrature): max $\|\Gamma_1[\mu] - \Gamma^{(1)}\|_1 = 2.38 \times 10^{-14}$; max $|\mathbb{E}[\operatorname{dist}(P_w, P_z)^2] - \theta_N| = 9.33 \times 10^{-15}$.
  - All intermediate bounds ($A$, $J_i$, Taylor remainder $2k(k-1)\theta_N$, total bound (1), and growing-$k$ bound) held in every case. Notably, on even-$N$ middle Dicke states at $k=2$, the Taylor remainder $\|\Gamma_2[\mu] - (J_1 + J_2 - A)\|_1$ attained $2k(k-1)\theta_N = 4/(N+1)$ to 4+ digits (e.g., $0.8000$ vs $0.8000$ at $N=4$, $0.1905$ vs $0.1905$ at $N=20$, $0.1290$ vs $0.1290$ at $N=30$), showing the Taylor constant $2k(k-1)$ is sharp at $k=2$.

- **Draft tags and citations.**
  - Tag `[PROVED]`: accurate.
  - Citation `[CITED] Chiribella, Thm. 3, (13)`: accurate and verified locally in [refs/chiribella-2010-estimation-cloning-1010.1875/paper.txt](file:///home/tobias/Projects/convex-roofs/refs/chiribella-2010-estimation-cloning-1010.1875/paper.txt) (lines 371–438; minor quirk in Chiribella's own paper: the proof of Theorem 3 is misprinted with heading "Proof of Theorem 2", which does not affect the result).

---

## V4. Non-commuting limits ($N \to \infty$ vs $n_{\rm uses} \to \infty$) — verdict: HOLDS

- **Claim as stated.**
  *(Both drafts write $m$ for the dictionary's $n_{\rm uses}$.)*
  - [astra-formation.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-formation.md#L85-L113) Statement 12:
    1. For every fixed $N$ and every $\rho$, $0 \le L_N^S(\rho^{\otimes m})/m \le \frac{\log_2(N!)}{2Nm}$, so $\lim_{m \to \infty} L_N^S(\rho^{\otimes m})/m = 0$ (reversed iterated limit is $0$).
    2. For a single Bell pair $\Phi_2$ and any sequence $N_m$ with $(\log_2 N_m)/m \to c \in [0, \infty]$,
       $$\lim_{m \to \infty} \frac{L_{N_m}^S(\Phi_2^{\otimes m})}{m} = \min(1, c/2),$$
       via the finite uniform estimate $\min\{\log_2 q, \frac{1}{2}\log_2 N\} - \frac{1}{2}\log_2(4e) \le L_N^S(\Phi_2^{\otimes m}) \le \min\{\log_2 q, \frac{1}{2}\log_2 N\}$ ($q = 2^m$).
    3. Step ⟨1⟩3: constructive diagonal $N_m \ge m^2 \max\{d_A^{2m} r^m, \lambda_{\min}^{-m}\}$ giving $L_{N_m}^S(\rho^{\otimes m})/m \to \EC(\rho)$ for arbitrary mixed $\rho$.
  - [astra-bosons.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-bosons.md#L149-L180) Statement 14:
    1. Same fixed-$N$ vanishing $\lim_{m \to \infty} L_N^S(\rho^{\otimes m})/m = 0$ via $(f^\lambda)^2 \le N!$, noting $L_N^S/m \le (\log_2 N)/(2m)$.
    2. Same Bell-pair uniform finite bound $\min\{m, \frac{1}{2}\log_2 N\} - \frac{1}{2}\log_2(4e) \le L_N^S(\Phi^{\otimes m}) \le \min\{m, \frac{1}{2}\log_2 N\}$.
    3. Generalization to any pure bipartite orbital $P$ with reduced entropy $S = S(\Tr_B P)$ and $(\log_2 N(m))/m \to a \in [0, \infty]$:
       $$\lim_{m \to \infty} \frac{L_{N(m)}^S(P^{\otimes m})}{m} = \min(S, a/2).$$
  - **Agreement between drafts:** The two drafts **agree completely** on every shared claim and constant (using $c$ vs $a$ and $\Phi_2$ vs $\Phi$). `astra-bosons.md` Statement 14 strictly generalizes the pure-input crossover from $S=1$ (Bell pair) to arbitrary pure $P$ ($S = S(\Tr_B P)$), while `astra-formation.md` Statement 12 additionally includes the mixed-input diagonal in ⟨1⟩3 (placed in a separate statement in `astra-bosons.md`). Both use $m$ for $n_{\rm uses}$ (already noted in dictionary §8).

- **Independent derivation [PROVED].**
  1. *Factorial cap $(f^\lambda)^2 \le N!$:* For any irreducible unitary representation $\pi: S_N \to U(f)$, averaging $\pi(g) E_{jl} \pi(g)^\dagger$ over $g \in S_N$ commutes with $\pi$, hence equals $(\Tr E_{jl}/f) I = (\delta_{jl}/f) I$ by Schur's lemma. Taking $(i, k)$ entries shows $\sum_{g \in S_N} \pi_{ij}(g)\overline{\pi_{kl}(g)} = (N!/f)\delta_{jl}\delta_{ik}$, so the $f^2$ matrix-entry functions are mutually orthogonal nonzero vectors in $\mathbb{C}^{N!}$, forcing $f^2 \le N!$. Thus $0 \le M_N = \frac{1}{N}\sum_\lambda (\log_2 f^\lambda)\Pi_\lambda^A \otimes I_{B^N} \le \frac{\log_2(N!)}{2N} I$ independently of orbital dimension, giving $0 \le L_N^S(\rho^{\otimes m})/m \le \frac{\log_2(N!)}{2Nm} \le \frac{\log_2 N}{2m} \to 0$ as $m \to \infty$ at fixed $N$.
  2. *Schur deficit bound for any pure state $P$ with reduced state $\sigma$ on $A$ ($\dim A = q$):* Since $P$ is pure ($r=1$), the unique state in $\Sym^N(\mathbb{C}\ket{\psi})$ is the condensate $P^{\otimes N}$. By Schur–Weyl duality, $\sigma^{\otimes N} = \bigoplus_{\lambda \vdash N, \ell(\lambda) \le q} p_\lambda (\tau_\lambda \otimes I_{f^\lambda}/f^\lambda)$, so
     $$N S(\sigma) - \Tr(C_N P^{\otimes N}) = H(\{p_\lambda\}) + \sum_\lambda p_\lambda S(\tau_\lambda) \in \Big[0,\; \sum_\lambda p_\lambda \log_2\frac{\dim U_\lambda^A}{p_\lambda}\Big] \subseteq \Big[0,\; \log_2 \sum_{\substack{\lambda \vdash N \\ \ell(\lambda) \le q}} \dim U_\lambda^A\Big]$$
     by nonnegativity of entropy and concavity of $\log_2$.
  3. *Counting $\sum_\lambda \dim U_\lambda^A$ and Bell-pair uniform bound:* In $\Sym^N(\mathbb{C}^q \otimes \mathbb{C}^q) \cong \bigoplus_{\lambda \vdash N, \ell(\lambda) \le q} U_\lambda^A \otimes U_\lambda^B$, taking dimensions gives $\sum_{\lambda \vdash N, \ell(\lambda) \le q} (\dim U_\lambda^A)^2 = \binom{N + q^2 - 1}{N}$. The number of partitions of $N$ is at most the number $2^{N-1}$ of ordered compositions of $N$. By Cauchy–Schwarz,
     $$\sum_{\substack{\lambda \vdash N \\ \ell(\lambda) \le q}} \dim U_\lambda^A \le \sqrt{2^{N-1}\binom{N + q^2 - 1}{N}}.$$
     Using $\ln(N!) \ge \int_1^N \ln x\,dx = N\ln N - N + 1 > \ln((N/e)^N)$ and $\binom{N+q^2-1}{N} \le (N+q^2)^N/N! \le [e(1+q^2/N)]^N$, we get
     $$\frac{1}{N}\log_2 \sum_\lambda \dim U_\lambda^A \le \frac{1}{2}\log_2\Big(2e\Big(1 + \frac{q^2}{N}\Big)\Big) \le \frac{1}{2}\log_2(4e) + \max\Big(0, \log_2 q - \frac{1}{2}\log_2 N\Big),$$
     using $1 + q^2/N \le 2\max(1, q^2/N)$. For $\Phi_2^{\otimes m}$ ($q = 2^m$, $S(\sigma) = m$), subtracting this from $m$ gives $\min\{m, \frac{1}{2}\log_2 N\} - \frac{1}{2}\log_2(4e) \le L_N^S(\Phi_2^{\otimes m}) \le \min\{m, \frac{1}{2}\log_2 N\}$. Dividing by $m$ and sending $m \to \infty$ gives $\min(1, c/2)$ for all $c \in [0, \infty]$.
  4. *Arbitrary pure input $P$ with reduced state $\sigma$, entropy $S = S(\sigma)$:* The upper bound $\limsup_{m\to\infty} L_{N(m)}^S(P^{\otimes m})/m \le \min(S, a/2)$ follows from steps 1–2 (and settles $S=0$ or $a=0$ immediately). For the lower bound, fix $\epsilon > 0$ and let $T_{m,\epsilon} \subset A^{\otimes m}$ be the weakly typical subspace spanned by eigenvectors of $\sigma^{\otimes m}$ with eigenvalues in $[2^{-m(S+\epsilon)}, 2^{-m(S-\epsilon)}]$, with total weight $p_m$. By Chebyshev's inequality applied to the i.i.d. bounded random variables $-\log_2 r_{X_t}$ (mean $S$, finite variance), $p_m \to 1$. The dimension satisfies $d_{\rm typ} \le 2^{m(S+\epsilon)} =: q_m$, and the normalized projection $\sigma_g = p_m^{-1} \Pi_T \sigma^{\otimes m} \Pi_T$ has $S(\sigma_g) \ge m(S-\epsilon) + \log_2 p_m$.
     Decompose $\sigma^{\otimes m} = p_m \sigma_g \oplus (1-p_m)\sigma_b$ across $A^{\otimes m} = T_{m,\epsilon} \oplus T_{m,\epsilon}^\perp$, and expand $(\sigma^{\otimes m})^{\otimes N} = \sum_{I \subseteq [N]} p_m^{|I|}(1-p_m)^{N-|I|} \sigma_g^{\otimes I} \otimes \sigma_b^{\otimes I^c}$. Because $\Pi_\lambda$ is central in $\mathbb{C}[S_N]$, it commutes with the $S_I \times S_{I^c}$ isotypic projectors $\Pi_\mu^{(I)} \otimes \Pi_\nu^{(I^c)}$, and $\Pi_\lambda(\Pi_\mu^{(I)} \otimes \Pi_\nu^{(I^c)}) \ne 0$ only if $[\mu] \otimes [\nu]$ occurs in $\operatorname{Res}_{S_I \times S_{I^c}}^{S_N}[\lambda]$, which forces $f^\lambda \ge f^\mu f^\nu$. Taking $\log_2$ gives the operator inequality $C_N \succeq C_J^{(I)} \otimes I_{I^c} + I_I \otimes C_{N-J}^{(I^c)} \succeq C_J^{(I)} \otimes I_{I^c}$ ($J = |I|$). Since $T_{m,\epsilon}^{\otimes J}$ is $S_J$-invariant, $\Tr(C_J^{(I)} \sigma_g^{\otimes J})$ equals the $J$-boson Schur yield on $T_{m,\epsilon}$ (dimension $\le q_m$). Applying step 3 to $\sigma_g$ for each $J \ge N/2$ (where $q_m^2/J \le 2q_m^2/N$) and dropping nonnegative $J < N/2$ terms gives
     $$\frac{L_N^S(P^{\otimes m})}{m} \ge \mathbb{E}\Big[\frac{J}{N}\mathbf{1}_{J \ge N/2}\Big] \cdot \left(S - \epsilon + \frac{\log_2 p_m}{m} - \frac{1}{2m}\log_2\Big(2e\Big(1 + \frac{2q_m^2}{N}\Big)\Big)\right).$$
     Since $J \sim \operatorname{Binomial}(N, p_m)$, Markov's inequality gives $1 - \mathbb{E}[(J/N)\mathbf{1}_{J \ge N/2}] \le \mathbb{E}[(N-J)/N] + \mathbb{P}(N-J > N/2) \le 3(1-p_m) \to 0$ uniformly in $N \ge 1$. Sending $m \to \infty$ gives $\liminf \ge S - \epsilon - \max(0, S + \epsilon - a/2)$ (valid for $a \in (0, \infty]$; for $a=0$ both sides are $0$); letting $\epsilon \downarrow 0$ yields $\ge \min(S, a/2)$.
  5. *Mixed-input diagonal (`astra-formation.md` Statement 12 ⟨1⟩3):* Using `astra-formation.md` eq. (1) with $a = d_A^m$, rank $r^m$, least eigenvalue $\lambda_{\min}^m$, $k_m = d_A^{2m}$, $N_m \ge m^2\max\{k_m r^m, \lambda_{\min}^{-m}\}$: $\delta_{k_m}^S \le k_m^{-1}\log_2\binom{2k_m-1}{k_m} \le 2$, and the three remainder coefficients $2k_m r^m/N_m$, $\eta_{N_m}$, $(N_m \bmod k_m)/N_m$ are at most $2/m^2, 1/m^2, 1/m^2$, giving $0 \le (\EF(\rho^{\otimes m}) - L_{N_m}^S(\rho^{\otimes m}))/m \le 2/m + 4(\log_2 d_A)/m^2 \to 0$.

- **Numerics [NUMERICS].**
  - Script: [verify_v4_v5.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v4_v5.py), run via `bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v4_v5.py` (exact integer/rational arithmetic for $f^\lambda$, $\dim U_\lambda$, and Bell-pair probabilities; float64 Jacobi–Trudi determinants for non-Bell pure state).
  - Verified $\sum_{\lambda \vdash N} (f^\lambda)^2 = N!$ and $(f^\lambda)^2 \le N!$ exactly for $N = 1 \dots 12$.
  - Verified exact $L_N^S(\Phi_2^{\otimes m})$ for $m = 1 \dots 5$, $N \in \{1, 2, 4, 6, 8, 10, 14, 18\}$: probabilities sum to $1$ in exact `Fraction` arithmetic; zero violations of the finite uniform sandwich $\min\{m, \frac{1}{2}\log_2 N\} - \frac{1}{2}\log_2(4e) \le L_N^S \le \min\{m, \frac{1}{2}\log_2 N\}$ (max violation `0.00e+00`).
  - Verified exact $L_N^S(P^{\otimes m})$ for a non-maximally entangled pure state with Schmidt weights $(0.8, 0.2)$ ($S = h_2(0.8) \approx 0.721928$ bits) for $m = 1, 2, 3$ and $N \in \{2, 4, 8, 12, 16\}$: probability sum error $< 10^{-10}$, all values inside $[0, \min(S, \frac{\log_2(N!)}{2Nm})]$.

- **Draft tags and citations.**
  - Tag `[PROVED]` in both `astra-formation.md` Statement 12 and `astra-bosons.md` Statement 14: accurate.

---

## V5. Formation-operator sector weights and Duistermaat–Heckman — verdict: HOLDS (math holds; DH framing is forced / merely a name for a count)

- **Claim as stated.**
  [astra-formation.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-formation.md#L130-L156) Statement 15:
  1. On the full orbital space $A \otimes B$ ($a = d_A \le b = d_B$), with uniform weight $1/D_N$ on every orthogonal basis vector of $\Sym^N(A \otimes B)$, the finite joint law of $(\lambda/N, N^{-1}\log_2 f^\lambda)$ is
     $$\sum_{\substack{\lambda \vdash N \\ \ell(\lambda) \le a}} \frac{\dim U_\lambda^A\,\dim U_\lambda^B}{\binom{N+ab-1}{N}}\;\delta_{(\lambda/N,\, N^{-1}\log_2 f^\lambda)}. \tag{6}$$
  2. Shifted-lattice polynomial (⟨2⟩1): padding $\lambda$ with zeros to $a$ rows and setting $x_i = \lambda_i + a - i$, the weight in (6) is proportional (up to a $\lambda$-independent constant) to
     $$\prod_{1 \le i < j \le a} (x_i - x_j)^2 \prod_{i=1}^a \prod_{u=1}^{b-a} (x_i + u).$$
     For $a = b$, normalizing the classical Schmidt polynomial $\prod_{i<j}(p_i - p_j)^2$ evaluated at $x_i/(N + a(a-1)/2)$ on the strictly ordered lattice reproduces (6) exactly; for $b > a$, powers $x_i^{b-a}$ are replaced by the rising products $\prod_{u=1}^{b-a}(x_i + u)$.
  3. Two qubits ($a=b=2$, ⟨1⟩4): sector $\lambda = (N-j, j)$ ($0 \le j \le \lfloor N/2\rfloor$) has exact mass $(N - 2j + 1)^2 / \binom{N+3}{3}$, limiting smaller-eigenvalue density $6(1-2t)^2$ on $[0, 1/2]$, and limiting entropy density $6(1-2t)^2 / \log_2((1-t)/t)$ at $h_2(t)$ ($0 < t < 1/2$).
  4. Weak convergence as $N \to \infty$ to $(p, H(p))$ of Haar-uniform pure states on $A \otimes B$ (⟨1⟩2), and for arbitrary $V \subseteq A \otimes B$, convergence of the empirical eigenvalue law of the compressed $M_N$ on $\Sym^N V$ to the entropy law of $\nu_V$ (⟨1⟩5).

- **Independent derivation [PROVED].**
  1. *Exact sector weights (6):* By Schur–Weyl duality, $A^{\otimes N} \cong \bigoplus_{\ell(\lambda) \le a} U_\lambda^A \otimes [\lambda]$ and $B^{\otimes N} \cong \bigoplus_{\ell(\mu) \le b} U_\mu^B \otimes [\mu]$. Because $[\lambda]$ is real orthogonal (self-dual), the $S_N$-invariant subspace of $[\lambda] \otimes [\mu]$ has dimension $\delta_{\lambda\mu}$, so
     $$\Sym^N(A \otimes B) \cong \bigoplus_{\substack{\lambda \vdash N \\ \ell(\lambda) \le a}} U_\lambda^A \otimes U_\lambda^B \otimes \mathbb{C}\ket{\Phi_{f^\lambda}}.$$
     On the $\lambda$-block (dimension $\dim U_\lambda^A \dim U_\lambda^B$), $M_N = N^{-1}\sum_\lambda (\log_2 f^\lambda)(\Pi_\lambda^A \otimes I_{B^N})$ acts as the scalar $N^{-1}\log_2 f^\lambda$. Dividing by $D_N = \binom{N+ab-1}{N}$ gives (6).
  2. *Shifted-lattice polynomial:* By the Weyl dimension formula, $\dim U_\lambda(\mathbb{C}^d) = \prod_{1 \le i < j \le d} \frac{\lambda_i - \lambda_j + j - i}{j - i}$ (padding $\lambda_j = 0$ for $j > a$). With $x_i = \lambda_i + a - i$ ($1 \le i \le a$), we have $x_i - x_j = \lambda_i - \lambda_j + j - i$. In $\dim U_\lambda^A \cdot \dim U_\lambda^B$:
     - pairs $1 \le i < j \le a$ appear once in each factor, contributing $\prod_{i<j\le a}(x_i - x_j)^2$;
     - pairs $1 \le i \le a < j \le b$ in $\dim U_\lambda^B$ have $\lambda_j = 0$ and give $\lambda_i + j - i = x_i + (j - a)$, contributing $\prod_{i=1}^a \prod_{u=1}^{b-a}(x_i + u)$;
     - pairs $a < i < j \le b$ cancel $(j-i)/(j-i) = 1$;
     - all denominators $\prod(j-i)$ are independent of $\lambda$.
     For $a = b$, scaling $x_i \mapsto x_i/(N + a(a-1)/2)$ multiplies $\prod_{i<j}(x_i - x_j)^2$ by a $\lambda$-independent constant, so normalizing the classical Schmidt polynomial on the shifted lattice reproduces (6) exactly.
  3. *Two qubits ($a = b = 2$):* $\lambda = (N-j, j)$ gives $x_1 = N-j+1$, $x_2 = j$, $x_1 - x_2 = N - 2j + 1$, $\dim U_\lambda^A = \dim U_\lambda^B = N - 2j + 1$, and $D_N = \binom{N+3}{3}$, so the mass is $(N - 2j + 1)^2 / \binom{N+3}{3}$. On $t \in [0, 1/2]$, $\int_0^{1/2} (1 - 2t)^2\,dt = 1/6$, giving normalized density $6(1-2t)^2$, and $h_2'(t) = \log_2((1-t)/t)$ gives entropy density $6(1-2t)^2/\log_2((1-t)/t)$.
  4. *Weak convergence (⟨1⟩2 and ⟨1⟩5):* $I_{\rm sym}/D_N = \int P^{\otimes N}\,d\nu(P)$ gives the Haar-averaged Schur law, and Keyl–Werner (`refs/keyl-2001-spectrum-quant-ph-0102027/paper.txt`, eqs. (10), (12)–(13) [CITED]) plus convergence of the yield on condensates gives weak convergence to $(p, H(p))$. For general $V \subseteq A \otimes B$, orthogonal compression $\Pi_V$ contracts $\|(M_N - s(P_z))z^{\otimes N}\|^2 \le \|(M_N^{\rm ambient} - s(P_z))z^{\otimes N}\|^2 \to 0$; for any $L$-Lipschitz test function $\varphi$, $|\bra{z;N}\varphi(M_N)\ket{z;N} - \varphi(s(P_z))| \le L\|(M_N - s(P_z))z^{\otimes N}\|$, and integrating against $D_N(V)\,d\nu_V(z)$ with bounded convergence proves weak convergence of the empirical spectral law of $M_N$ on $\Sym^N V$.

- **Is the "Duistermaat–Heckman" reading natural or forced?**
  - **Forced as a proof mechanism — it is a name for an elementary count, not a tool used in the argument.** Duistermaat–Heckman is **not used** to derive (6), the shifted-lattice polynomial, the two-qubit mass, or weak convergence: all four follow directly from Schur–Weyl duality, Weyl's dimension formula, and Keyl–Werner (and the continuum Schmidt law $\prod p_i^{b-a}\prod_{i<j}(p_i-p_j)^2$ is an elementary Wishart/Gaussian Jacobian). Moreover, as the draft itself candidly notes in ⟨1⟩4–⟨1⟩5, the density of states averages over the unconstrained maximally mixed state $I_{\rm sym}/D_N$ rather than solving the fixed-density roof, and for general $V \subsetneq A \otimes B$ local-unitary symmetry fails so neither (6) nor the DH polynomial applies.
  - **As a literature remark (⟨1⟩3):** accurate. In [Christandl–Doran–Kousidis–Walter (2014)](file:///home/tobias/Projects/convex-roofs/refs/christandl-2014-marginal-distributions-1204.0741/paper.txt) (eq. (2.5) and Cor. 5.16), the bipartite Schmidt eigenvalue law is indeed presented as the orbit-volume-weighted non-Abelian Duistermaat–Heckman measure of the $SU(a)$ moment map on $\CP^{ab-1}$, and Heckman (1982) links branching asymptotics to projected orbits. Here, however, the $U(a) \times U(b)$ decomposition of $\Sym^N(A \otimes B)$ is multiplicity-free (multiplicity $1$), so invoking symplectic geometry and DH theorems adds heavy machinery for a closed-form Weyl dimension count.

- **Numerics [NUMERICS].**
  - Script: [verify_v4_v5.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v4_v5.py), run via `bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v4_v5.py`.
  - *Independent exact enumeration for two qubits ($N = 1 \dots 10$):* Built the $SU(2)_A$ Casimir $J_A^2 = (J_A^z)^2 + \frac{1}{2}(J_A^+ J_A^- + J_A^- J_A^+)$ directly in the occupation basis of $\Sym^N(\mathbb{C}^2 \otimes \mathbb{C}^2)$ (dimensions $D_N = 4, 10, 20, 35, 56, 84, 120, 165, 220, 286$) and counted eigenspace multiplicities at $s(s+1)$ for $s = (N-2j)/2$. Every sector $j = 0, \dots, \lfloor N/2\rfloor$ matched $(N - 2j + 1)^2$ **exactly** (max Casimir eigenvalue error $6.04 \times 10^{-14}$). For example, at $N=8$ ($D_8 = 165$): $j=0: 81/165$, $j=1: 49/165$, $j=2: 25/165$, $j=3: 9/165$, $j=4: 1/165$.
  - *Independent Casimir enumeration for $(a, b) = (2, 3)$, $N = 1 \dots 6$ ($D_N$ up to $462$):* all sector counts matched $\dim U_\lambda^A \dim U_\lambda^B$ exactly.
  - *General $(a, b)$ shifted-lattice polynomial check:* verified in exact rational arithmetic (`Fraction`) for $(a, b) \in \{(2,2), (2,3), (2,4), (3,3), (3,4)\}$ and $N = 1 \dots 8$ that $\sum_\lambda \dim U_\lambda^A \dim U_\lambda^B = \binom{N+ab-1}{N}$ and that the ratio $(\dim U_\lambda^A \dim U_\lambda^B) / \big[\prod_{i<j\le a}(x_i-x_j)^2 \prod_{i=1}^a \prod_{u=1}^{b-a}(x_i+u)\big]$ is strictly independent of $\lambda$ (equal to $1, 1/2, 1/12, 1/4, 1/24$ respectively).

- **Draft tags and citations.**
  - Tags `[PROVED]` and `[CITED]`: accurate. Local copies checked for Matsumoto (2007) Eq. (22), Keyl–Werner Eqs. (10), (12)–(13), and Christandl–Doran–Kousidis–Walter Eq. (2.5), Corollaries 5.2 and 5.16 — all match [CITED].

---

## V6. Change of weights between $\mathcal{M}(\rho)$ and $\mathcal{M}(I/r)$ — verdict: `astra-measures.md` HOLDS; `muse-alt.md` S1(d) FAILS

- **Claims as stated.**
  - [astra-measures.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/astra-measures.md#L59-L66) Statements 1–3: For $\xi \in \mathcal{M}(I_V/r)$ and $F_\rho(Q) = \sqrt{\rho}\,Q\sqrt{\rho}/\Tr(\rho Q)$, $\mu = (F_\rho)_*[r\Tr(\rho Q)\,\xi(dQ)] \in \mathcal{M}(\rho)$. The inverse moves $\mu \in \mathcal{M}(\rho)$ to $\xi \in \mathcal{M}(I_V/r)$ via
    $$P \longmapsto \frac{\rho^{-1/2} P \rho^{-1/2}}{\Tr(\rho^{-1} P)} \qquad \text{with weight } \frac{\Tr(\rho^{-1} P)}{r} = \frac{\|\rho^{-1/2} z\|^{+2}}{r} \text{ relative to } \mu.$$
  - [muse-alt.md](file:///home/tobias/Projects/convex-roofs/plan/drafts/muse-alt.md#L112-L116) S1 part (d) (proof [§3.1](file:///home/tobias/Projects/convex-roofs/plan/drafts/muse-alt.md#L368-L405)): Claims $\mu \in \mathcal{M}(\rho)$ iff the pushforward of $P \mapsto P_{\rho^{-1/2}z / \|\rho^{-1/2}z\|}$ **with density $\|\rho^{-1/2} z\|^{-2}/r$** lies in $\mathcal{M}(I_V/r)$.

- **Independent derivation [PROVED].**
  Let $\rho$ have rank $r$ on $V = \supp\rho$, and let $\mu \in \mathcal{M}(\rho)$ so $\int P\,d\mu(P) = \rho$. Conjugating by $\rho^{-1/2}$ and dividing by $r$:
  $$\frac{I_V}{r} = \frac{1}{r}\rho^{-1/2}\Big(\int P\,d\mu(P)\Big)\rho^{-1/2} = \int \frac{\rho^{-1/2} P \rho^{-1/2}}{\Tr(\rho^{-1} P)} \cdot \frac{\Tr(\rho^{-1} P)}{r}\,d\mu(P).$$
  Writing $P = \ket{z}\bra{z}$ ($\|z\| = 1$), we have $\Tr(\rho^{-1} P) = \bra{z}\rho^{-1}\ket{z} = \|\rho^{-1/2} z\|^{+2} > 0$, and $Q(P) := \frac{\rho^{-1/2} P \rho^{-1/2}}{\Tr(\rho^{-1} P)} = P_{\rho^{-1/2}z / \|\rho^{-1/2}z\|}$ is a rank-one projector. The total mass of the reweighted measure $d\tilde{\mu}(P) = \frac{\Tr(\rho^{-1} P)}{r}\,d\mu(P)$ is
  $$\int \frac{\Tr(\rho^{-1} P)}{r}\,d\mu(P) = \frac{1}{r}\Tr\Big(\rho^{-1}\int P\,d\mu(P)\Big) = \frac{1}{r}\Tr(I_V) = 1.$$
  Therefore the pushforward $\xi = (F_{\rho^{-1}})_*\big[\frac{\Tr(\rho^{-1} P)}{r}\,d\mu(P)\big]$ is a probability measure in $\mathcal{M}(I_V/r)$.
  Conversely, for $\xi \in \mathcal{M}(I_V/r)$, setting $P = F_\rho(Q) = \frac{\sqrt{\rho}\,Q\sqrt{\rho}}{\Tr(\rho Q)}$ with weight $r\Tr(\rho Q)\,d\xi(Q)$ gives total mass $r\Tr(\rho \cdot I_V/r) = 1$ and barycentre $r\sqrt{\rho}(I_V/r)\sqrt{\rho} = \rho$. Composing the two maps gives $\Tr(\rho^{-1} F_\rho(Q)) = 1/\Tr(\rho Q)$, so both the rays and the weights invert each other identically.
  Hence **`astra-measures.md` Statements 1–3 is right** (exponent $+2$ on $\|\rho^{-1/2}z\|$, i.e., weight $\Tr(\rho^{-1}P)/r$), and **`muse-alt.md` S1(d) is wrong** (exponent $-2$).

- **Explicit qubit counterexample to `muse-alt.md` S1(d) [PROVED].**
  Take $r = 2$, $\rho = \operatorname{diag}(\frac{3}{4}, \frac{1}{4})$, and the spectral ensemble $\mu = \frac{3}{4}\delta_{\ket{0}} + \frac{1}{4}\delta_{\ket{1}} \in \mathcal{M}(\rho)$.
  - On $z_0 = \ket{0}$: $Q(\ket{0}\bra{0}) = \ket{0}\bra{0}$, $\|\rho^{-1/2} z_0\|^2 = \Tr(\rho^{-1}\ket{0}\bra{0}) = \frac{4}{3}$.
  - On $z_1 = \ket{1}$: $Q(\ket{1}\bra{1}) = \ket{1}\bra{1}$, $\|\rho^{-1/2} z_1\|^2 = \Tr(\rho^{-1}\ket{1}\bra{1}) = 4$.
  - **`astra-measures.md` weight $\frac{1}{2}\|\rho^{-1/2} z\|^{+2}$:** assigns $\frac{3}{4}\cdot\frac{4/3}{2} = \frac{1}{2}$ to $\ket{0}$ and $\frac{1}{4}\cdot\frac{4}{2} = \frac{1}{2}$ to $\ket{1}$. Total mass $= 1$, barycentre $= \operatorname{diag}(\frac{1}{2}, \frac{1}{2}) = I/2$.
  - **`muse-alt.md` S1(d) weight $\frac{1}{2}\|\rho^{-1/2} z\|^{-2}$:** assigns $\frac{3}{4}\cdot\frac{3/4}{2} = \frac{9}{32}$ to $\ket{0}$ and $\frac{1}{4}\cdot\frac{1/4}{2} = \frac{1}{32}$ to $\ket{1}$. Total mass $= \frac{10}{32} = \frac{5}{16} \ne 1$ (not even a probability measure), and barycentre $= \operatorname{diag}(\frac{9}{32}, \frac{1}{32}) \ne I/2$. Even after renormalizing to total mass $1$, the barycentre is $\operatorname{diag}(\frac{9}{10}, \frac{1}{10}) \ne I/2$ (moving away from $I/2$ instead of toward it).

- **Additional error found in `muse-alt.md` §3.1 (lines 395–400) [PROVED].**
  While `muse-alt.md` §3.1 handles the finite-support case correctly (lines 373–382: $M_i = |a_i\rangle\langle a_i|$ with $|a_i\rangle = \sqrt{p_i}\rho^{-1/2}|z_i\rangle$ has $\Tr(M_i) = p_i\|\rho^{-1/2}z_i\|^{+2}$, so S1(d) simply dropped the sign of the exponent), in the general-measure converse (lines 395–400) `muse-alt.md` writes $M(A) = \int_A P\,dm(P)$ and sets $d\mu = \Tr(\rho P)\,dm$, then asserts $\int P\,d\mu = \rho$ without distorting the ray $P \mapsto F_\rho(P)$. Counterexample: for $\rho = \operatorname{diag}(\frac{3}{4}, \frac{1}{4})$ and the projective measurement $M(\{\ket{+}\}) = \ket{+}\bra{+}$, $M(\{\ket{-}\}) = \ket{-}\bra{-}$ ($m = \delta_{\ket{+}} + \delta_{\ket{-}}$), $\Tr(\rho\ket{\pm}\bra{\pm}) = \frac{1}{2}$, so $\int P\Tr(\rho P)\,dm(P) = \frac{1}{2}\ket{+}\bra{+} + \frac{1}{2}\ket{-}\bra{-} = I/2 \ne \rho$; only the distorted integral $\int F_\rho(P)\Tr(\rho P)\,dm(P) = \rho$ holds. By contrast, `astra-measures.md` Statements 1–3 keep prepared-ray coordinates $P$ and effect-ray coordinates $Q$ strictly distinct, and all three statements hold.

- **Numerics [NUMERICS].**
  - Script: [verify_v6.py](file:///home/tobias/Projects/convex-roofs/plan/scratch/neon-verify-1/verify_v6.py), run via `bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v6.py` (seed `20261210`).
  - Tested: (i) qubit $\operatorname{diag}(3/4, 1/4)$ spectral ensemble, (ii) qubit symmetric tilted 2-ray ensemble, (iii) qubit random 3-ray HJW ensemble, (iv) random qutrit ($r=3$) 5-ray HJW ensemble, plus the `muse-alt.md` §3.1 line 399 unmapped-POVM counterexample.
  - Across all 4 ensembles: `astra-measures.md` achieved mass $= 1$, $\|\text{bary} - I/r\|_{\max} \le 7.22 \times 10^{-16}$, and round-trip error $\le 1.33 \times 10^{-15}$. `muse-alt.md` S1(d) gave total masses $0.3125, 0.2500, 0.2829, 0.1446$ and barycentre errors $0.4688, 0.3750, 0.4243, 0.3060$ (renormalized barycentre errors $0.4000, 0.0000, 0.2324, 0.1720$).

- **Draft tags and citations.**
  - `astra-measures.md` Statements 1–3 tags `[PROVED]`: accurate.
  - `muse-alt.md` S1 tag `[PROVED in §3.1 for finite support; ...]`: **inaccurate** for S1(d) (wrong exponent $-2$ instead of $+2$) and for the general-measure converse in §3.1 lines 395–400 (missing ray map $F_\rho$).

---

## Summary Table

| Claim | Verdict | One-line summary |
|---|---|---|
| V1 | HOLDS | Both drafts agree on $\roof_{y_Z^2}(I/2)=0$ and $L_N^{\rm pol}=-1/(N-1)$ (even $N$), $-1/N$ (odd $N$); verified to $10^{-15}$ for $N=2\dots 12$. |
| V2 | HOLDS | Bound $\roof_f - L_N^{\rm pol} \le t(K_2)/(N-1) \le \frac{\sqrt{r-1}}{N-1}\inf_W\|K_2-\frac{1}{2}\dG(W)\|_{\rm op}$ holds, attained at even $N$ by $Z\otimes Z$; Jeronimo–Wu–Xu Prop. 3.5 (3.16)–(3.21) verified locally. |
| V3 | HOLDS | Exact mean $\Gamma_1[\mu]=\Gamma^{(1)}$, $\mathbb{E}[\operatorname{dist}^2]=\theta_N$, and bound $2k(k-1)\theta_N + 4rk(k-1)/(N-1)$ all hold; Chiribella Thm. 3 (13) verified locally. |
| V4 | HOLDS | $(f^\lambda)^2\le N!$, Bell-pair crossover $\min(1,c/2)$, and pure-input crossover $\min(S,a/2)$ all hold; the two drafts agree. |
| V5 | HOLDS | Exact sector weights, shifted-lattice polynomial, and two-qubit mass $(N-2j+1)^2/\binom{N+3}{3}$ verified by direct Casimir enumeration ($N=1\dots 10$); DH reading is forced (not used in proof, only a literature name). |
| V6 | `astra-measures` HOLDS / `muse-alt` FAILS | Weight for $\mathcal{M}(\rho)\to\mathcal{M}(I/r)$ is $\Tr(\rho^{-1}P)/r = \|\rho^{-1/2}z\|^{+2}/r$ (`astra-measures` right; `muse-alt` S1(d) has wrong exponent $-2$, fails on $\rho=\operatorname{diag}(3/4,1/4)$). |
