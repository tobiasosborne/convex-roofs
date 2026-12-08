# `neon-ideas` Scratch Directory: Prototype Solver & Numerical Probes

All scripts are designed for Python 3.12 in `.venv/` and must be run from the repository root under `bin/light --` (2 threads, 4 GB cap).

## 1. Prototype Algorithm: IPDCG-Cert (`roof_solver.py`)

**What it computes:** Given a finite-dimensional density matrix $\rho$ and any continuous pure-state cost $f(P)$, computes the convex roof $\roof_f(\rho) = \min_{\mu \in \mathcal{M}(\rho)} \int f\, d\mu$ via **Isotropic Primal–Dual Column Generation with Adaptive Witness Certification**:
1. **Validation & support reduction:** Checks Hermiticity, positive semidefiniteness, and unit trace (raises `ValueError` outside the domain of validity) and reduces to $V = \supp\rho$ ($\dim V = r$).
2. **Universal isotropic congruence reduction ($T_\rho$):** Maps $(\rho, f)$ exactly to $(I_V/r, f_\rho)$ where $f_\rho(w) = r\langle w|\rho|w\rangle f(\rho^{1/2}w/\|\rho^{1/2}w\|)$, eliminating ill-conditioning near $\lambda_{\min}(\rho) \to 0$.
3. **Stiefel warm-start + Master LP + Multi-start Riemannian pricing:** Alternates exact HiGHS LP solves (yielding a feasible $\le r^2$-atom ensemble upper bound $U$ and dual witness $W$) with Riemannian L-BFGS pricing of $g_W(P) = f(P) - \Tr(WP)$ on $\CP^{r-1}$.
4. **Adaptive geodesic branch-and-bound lower certification (optional):** Given a chord-distance modulus $m_f(h)$ (e.g., Audenaert's $h_2(\min(h, 1/2))$ for two-qubit $\EF$), certifies a global lower bound $L_{\rm cert} \le \roof_f(\rho) \le U$ by pruning $\CP^{r-1}$ away from the contact set $\mathcal{C}(W)$.

### Exact command to run the test suite

From the repository root `/home/tobias/Projects/convex-roofs`:

```bash
bin/light -- .venv/bin/python plan/scratch/neon-ideas/test_roof_solver.py
```

Tests cover:
- Two-qubit $\EF$ (Wootters' exact formula): rank-2 Bell mixture with certified branch-and-bound interval; rank-4 Werner states across the separability threshold $p = 1/3$; 8 random full-rank two-qubit states (entangled and separable).
- Quantum Fisher Information ($\Var_A$ roof, Yu's exact formula) in ranks $r = 2, 3, 4$, with certified branch-and-bound at $r = 2$.
- Qutrit four-ray symmetry polynomial $f(z) = |z_1^2 - z_2^2|^2 + |z_2^2 - z_3^2|^2$ at $\rho = I/3$ (exact roof $0$).
- Ratio family $f(P) = \langle B\rangle - \langle A\rangle^2/\langle C\rangle$ on a random qutrit.
- Domain-of-validity refusals (non-Hermitian, negative eigenvalue, wrong trace, non-square).

## 2. Numerical Probes for Candidate Theorems

Run any probe from the repository root:

- `bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_qfi_wy.py` — Compares $L_2^{\rm full}(\Var_A;\rho)$ and $L_2^{\rm pol}(\Var_A;\rho)$ against Wigner–Yanase skew information $I_{\rm WY}(\rho, A)$ and $\FQ(\rho, A)/4$ in ranks $r=2,3,4$ (real and complex).
- `bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_01_qfi_bosons.py` — Verifies the exact QFI witness $W_* = -\frac{1}{4}L^2 + \frac{i}{2}[A,L]$ across 20 random states ($r=2\dots 5$) and tracks the $N$-boson climb $L_N^{\rm pol}(\Var_X;\rho)$ from $I_{\rm WY}$ ($N=2$) to $\FQ/4$ ($N=128$).
- `bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_02_isotropic_husimi.py` — Compares raw vs isotropic-reduced Toeplitz/Husimi bounds as $\lambda_{\min}(\rho) \to 0$ and verifies the Wehrl $\Theta(1/N)$ vs $\Theta(1/N^2)$ concentration floor.
- `bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_03_duistermaat_heckman.py` — Probes all three Duistermaat–Heckman candidates of question (i): (1) 2D piecewise-linear DH density on $\{p \prec \tilde s\}$ and exact Haar-HJW = Scrooge expectation; (2) Heckman Schur multiplicity density vs polynomial Schmidt density ($2\times 2$, $2\times 3$, and compressed 3D subspace); (3) exact DH $Z(W)$ for $r=2,3,4$, free-boson limit $h_N(e^{w/N})/D_N \to Z(W)$, MaxEnt vs Scrooge, and 1D DH-Hubbard–Stratonovich smoothed variance roof.
- `bin/light -- .venv/bin/python plan/scratch/neon-ideas/probe_04_annealing_and_wells.py` — Probes (A) sharp $\tau\to 0$ effective contact dimension $d_{\rm eff} \in \{1, 1/2, 1/4\}$; (B) asymmetric 2-well quantum-selection counterterm $W_N = W_* + W_1/N$; (C) modular $\EF$ witness inequality and BKM contact Hessian.
