# Task: write node `bo-freebose` — wave 2, batch 1

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`bo-freebose`. It is the project's one node in which the Duistermaat–Heckman theorem is a proof
step (the user asked for a use of that theorem that is natural, not forced).

**Statement target (plan `plan/plan.tex`, Line B, item B9, and Section "The Duistermaat–Heckman theorem").**
1. **The one-body partition function.** `Z_1(K)=\int e^{\Tr(KP)}d\nu(P)=(r-1)!\sum_i e^{k_i}/\prod_{j\ne i}(k_i-k_j)`
   for Hermitian `K` with distinct eigenvalues `k_i`; the continuous limit at repeated eigenvalues
   (e.g. `Z_1(0)=1`; state the general formula, e.g. as a divided difference of `\exp`, or as the
   integral over the simplex). Proof, as the advisor asks: (a) the **hat-box law**: for a uniformly
   random pure state (dictionary: `\nu`) the populations `(|z_1|^2,\dots,|z_r|^2)` in a fixed basis
   are uniformly distributed on the simplex (Archimedes for `r=2`); prove it elementarily
   (Gaussian amplitudes → independent exponential variables → uniform on the simplex);
   (b) explain, in elementary words, that (a) **is** the Duistermaat–Heckman theorem for the
   diagonal unitaries (the populations are the conserved quantities of the phase rotations
   `z_j\mapsto e^{\ii t_j}z_j`; the theorem says their law is piecewise polynomial — here constant);
   (c) the **fixed-ray sum**: the Laplace transform of the uniform law on the simplex is a sum over
   its vertices, and the vertices are the populations of the rays fixed by all phase rotations (the
   basis rays); each term is `e^{k_i}` divided by the product of the "weights" `k_i-k_j`. Show this
   is the exact localisation formula of Duistermaat–Heckman (cite DH 1982, Cor. 3.3 and Thm. 4.1,
   eq. (4.6), from `refs/duistermaat-1982-reduced-phase-space/`, only after reading them there) and
   state honestly where the theorem is needed and where an elementary computation suffices.
2. **Free bosons are mixtures of condensates.** For `B>0` invertible on `V`:
   `B^{\otimes N}|_{\Sym^NV}/\Tr(\cdot)=\Gamma_N[\mu_{N,B}]` with `d\mu_{N,B}\propto y_{B^{-1}}^{-(N+r)}d\nu`,
   normalising constant explicit; at `N=1`, `B=\rho` this is the Scrooge law of `\rho` (dictionary:
   Scrooge law; Wootters 2018 eq. (18), `refs/wootters-2018-scrooge-distribution-1808.05179/`);
   physically: the canonical (thermal) state of `N` free bosons with one-body Hamiltonian `-\ln B`
   is a mixture of condensates, exactly, at every `N`.
3. **Classical limit.** Under `B=e^{K/N}`, `\mu_{N,B}\to` the largest-entropy law `e^{y_K}\nu/Z_1(K)`.
   The plan claims "with a trace-norm bound on the whole state": prove an explicit bound if you can
   (on `\mu_{N,B}` vs the limit law, e.g. in total variation, with constants in `r`, `\norm K` and `N`),
   or state precisely what you prove and what stays open. Do not overclaim.
Prior: Gottlieb 2005 Prop. 3(i) (`refs/gottlieb-2005-bosonic-gibbs-quant-ph-0506111/`) — read it
and say exactly which part of 2 is there.

**Drafted proofs** (unreviewed): `plan/drafts/astra-analysis.md` statements 11–12 (and 13 for
context); `plan/drafts/astra-symplectic.md` statements 10–11; verification
`plan/drafts/neon-verify-2.md` V1. Council corrections (`council/plan/LEDGER.md`): A3, M2 (`B>0`
invertible), A16 and M11 (distinct eigenvalues; continuous limit; `Z_1(0)=1`), M10/C4 (which DH
uses are natural and which forced), M15, A14/C14/M17 (Gottlieb Prop. 4 holds only as `N\to\infty`;
do not claim more about interacting bosons).

**The Book standard.** This node is the test of whether symplectic geometry earns a place. Make
the proof of `Z_1` the natural one and say plainly, in the "Is this the natural form?" remark,
whether the DH theorem is the reason the formula is true or only a name for an elementary fact.

**Smallest-case check:** qubit: `Z_1(K)=\sinh(t)/t` type closed form vs numerical integration over
the Bloch sphere; `r=3` against Monte Carlo (seeded) and against the formula; statement 2 for `N=1,2,3`,
`r=2` exactly (sympy or exact numerical integration over the sphere); statement 3 numerically.
Script in `test/bo-freebose/`.

**Paths you may write:** `nodes/bo-freebose.tex`, `test/bo-freebose/`, `scratch/bo-freebose/`,
new folders under `refs/`.
