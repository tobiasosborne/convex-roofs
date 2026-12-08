Score: 9/10
Satisfied: no

## Round-2 findings M11–M16: fixed or not

| ID | Verdict | Evidence in round-3 plan |
|---|---|---|
| M11 | fixed | E3 prints the cap radius $0<h^2<r\lambda_{\min}$ (with $h<1$); B9 and §5 print $Z_1$ for distinct eigenvalues $k_i$ with the continuous limit otherwise and $Z_1(0)=1$ (qubit: $\lim_{t\to0}\sinh t/t$). Read only, plus probe below ($Z_1$ at $t=0,1.3$). |
| M12 | fixed | B1 names the map (a vector $K$, an operator on $\Sym^\ell V$, to its symbol), prints $\lVert s_\ell(K)\rVert_{L^2(\nu)}^2=c_\ell\Tr(K^\dagger K)$ with $c_\ell$ on that side and the qubit check $c_1=1/6$, $\int y_W^2\,d\nu=\Tr W^2/6$; tagged [cited] (Aschieri thesis ch. 4, Props. 4–5, eqs. (2.12)–(2.16)); story step 3, Book 3 and Q1 now claim only the particle–antiparticle reading as new. The dictionary entry "Doubled modes" defines $\bar V$, $b_i$ and charge (first-kind minus second-kind count; pair annihilator = one-particle partial trace). I checked the local Aschieri copy: Prop. 4's map (2.12) is isometric with prefactor $\sqrt{(d+n+m-1)!/((d-1)!\,n!\,m!)}$, whose inverse square at $n=m=\ell$, $d=r$ is exactly $1/(D_{2\ell}\binom{2\ell}{\ell})$. Probe below confirms $\ell=1$. |
| M13 | fixed | Notation paragraph defines $d_\lambda=\dim U_\lambda^A\dim U_\lambda^B$ with the check "two qubits, $N=1$: $d_{(1)}=4=D_1$", so D3's $\Pr(\lambda)=d_\lambda/D_N$ sums to 1; $t(K_2)$ now says "labelled coefficients $\zeta_{ij}$ in $\sum_{ij}\zeta_{ij}e_i\otimes e_j$ (Jeronimo–Wu–Xu eqs. (3.12), (3.16))" in both the plan and the dictionary; E3's scalar is renamed $\kappa$, the occupation vector keeps $\alpha$. Read only. |
| M14 | fixed (with a new slip in the added text, M18) | The scope paragraph now cites Huang 2014 Thm. 1 for $\EF$ itself at precision $1/\mathrm{poly}$, not discord. Read local copy. |
| M15 | fixed | $Z_1$ is owned: B9 states it (node `bo-freebose`, whose dag row carries "the closed form of $Z_1$ with the continuous limit"), and `sy-dh` is split accordingly; the dictionary's Gibbs-density entry points to `an-fieldfit`; E2 names "(node `an-fieldfit`)" in the chain, and `al-entropic`/`an-curvature` hang off it in the dag. Read only. |
| M16 | fixed | Story step 4: odd $N$ minimum $-1/N$ "reached … by the equal mixture of the two Dicke states nearest to half"; the dag row `bo-gap` says the same. Read only. |

## New findings (round 3)

| ID | Severity | Where | Finding | How to check |
|---|---|---|---|---|
| M17 | major | plan Br5 | Br5 drops the limit in Gottlieb Prop. 4: fixed-order marginals converge to the condensate mixture as $N\to\infty$, they are not equal to it at finite $N$. | ran `bin/light -- .venv/bin/python council/plan/round-3/scratch-muse/probe_round3.py`; read Gottlieb Prop. 4 in local copy |
| M18 | major | plan §2 scope paragraph | Scope paragraph says deciding $\EC$ is likewise NP-complete; Huang Thm. 1 proves $\EC$ only NP-hard and leaves membership in NP open. | read only: Huang 2014 Thm. 1 and Remark 2 in local copy |

### M17
**Claim.** Br5, as rewritten after round 2, reads: "For a quadratic cost, Gottlieb 2005 Prop. 4 gives every fixed-order marginal of the interacting Gibbs state at inverse temperature $\beta/N$ as the condensate mixture with that density [cited]." Prop. 4 in the local copy is a limit statement: for the $n$-particle Gibbs density $\Gamma_n(\beta)$ of the mean-field Hamiltonian (15), "for each $m$, the limit $G_m=\lim_{n\to\infty}\Gamma_n(\beta/n)_{:m}$ exists", and $G_m$ — the limit, not the finite-$n$ marginal — has the de Finetti (condensate-mixture) form with density $\exp(-\beta\{\Tr(TP_v)+\Tr(V(P_v\otimes P_v))/2\})$. As printed, Br5 asserts a finite-$N$ identity tagged [cited], the same dropped-qualifier pattern as M11. The distinction matters next to B9, where the free-boson identity really is exact at every $N$.
**Smallest example.** Ran the probe above. Qubit modes ($H=\C^2$), $T=0$, $V$ diagonal with entries $(0,1,1,0)$ on $H\otimes H$, so the quadratic cost on a ray of population $p$ is $p(1-p)$; $\beta=2$. The limiting two-particle marginal has $\bra{00}G_2\ket{00}=0.344$ (Monte Carlo over the limiting density), while the finite-$n$ Gibbs two-marginals at $\beta/n$ give $0.422$ ($n=2$), $0.387$ ($n=3$), $0.365$ ($n=5$), $0.354$ ($n=10$), $0.346$ ($n=50$): convergence to the mixture, equality at no finite $n$. The same probe re-confirms the fixed M11/M12 constants ($E[y_Z^2]=0.333$ vs $c_1\Tr Z^2=1/3$; $Z_1$: Monte Carlo $1.305$ vs $\sinh(1.3)/1.3=1.306$).
**Suggested fix.** Print "gives, in the limit $N\to\infty$, every fixed-order marginal … as the condensate mixture", and keep [cited] for that limit statement only.

### M18
**Claim.** The scope paragraph added for M7/M14 now ends: "deciding $\EF(\rho)\le a$ against $\EF(\rho)\ge a+\epsilon$ with $\epsilon=1/\mathrm{poly}$ is NP-complete, and likewise for $\EC$ (Huang 2014, Thm. 1)." Thm. 1 in the local copy is titled "NP-hardness/NP-completeness of computing entanglement measures" precisely because the two differ: it proves $\EF$ (and $E_R$) NP-complete and "computing $E_C,\dots$ is NP-hard", and Remark 2 states "It is an open problem whether computing $E_C,\dots$ is in NP." The plan therefore cites Thm. 1 for a completeness claim about $\EC$ that the source explicitly leaves open.
**Smallest example.** Read only, local copy `refs/huang-2014-discord-complexity-1305.5941/paper.txt`, Thm. 1 (p. 3): "In the same sense, computing $E_R$ is NP-complete and computing $E_C, E_R^\infty, E_{sq}, E_{sq}^C, E_I, I_b^\infty$ is NP-hard"; Remark 2: membership of $\EC$ in NP is open.
**Suggested fix.** Print "NP-complete for $\EF$, NP-hard for $\EC$ (Huang 2014, Thm. 1; membership in NP open)".
