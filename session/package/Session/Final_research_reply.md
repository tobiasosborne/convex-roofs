# Final research reply

User message 17. The wording and equations are preserved. Citation markers and file links have been converted to portable Markdown links.

---

Yes. **A convex roof is a bosonic ground-state energy at fixed one-particle density, and an optimal decomposition is a mixture of coexisting condensates.** The fluctuation theory gives something more. For a family of two-qubit states, I get an explicit formula relating a bosonic excitation frequency to the **slope and curvature of the operational entanglement cost**.

### From quantum preparations to bosons and back

Let \(f\) be a continuous function on pure states. A source draws an orbital \(z\) from a measure \(\mu\) and prepares \(N\) copies of that draw. Its bosonic state is
\[
\Gamma_N[\mu]=\int (|z\rangle\langle z|)^{\otimes N}\,d\mu(z).
\]
Its one-particle density is precisely the ensemble average \(\rho\). Conversely, a consistent family of bosonic states at all \(N\) determines a unique measure \(\mu\) by de Finetti. The shared draw matters here. Redrawing independently on every emission would give \(\rho^{\otimes N}\). [Lewin, Nam and Rougerie](https://arxiv.org/abs/1310.2200)

| Quantum-information object | Bosonic interpretation |
|---|---|
| Pure signal \(z\) | Condensate with all \(N\) bosons in orbital \(z\) |
| Decomposition of \(\rho\) | Distribution of condensates with prescribed one-particle density |
| Pure-state cost \(f(z)\) | Hartree energy per particle |
| Optimal roof witness \(W\) | External one-body field selecting the occupied phases |
| Optimal ensemble | Global minima of \(f(z)-\langle z|W|z\rangle\), with weights that reproduce \(\rho\) |
| Outcome of a local instrument | A flagged output mode. Its occupation counts how many carriers took that branch |
| Entanglement of a pure orbital | Asymptotic yield per boson from a local Schur measurement |

The convex hull enters through the **common-tangent construction**. If \(e(W)=\min_z[f(z)-\langle z|W|z\rangle]\), then
\[
\mathcal R_f(\rho)=\sup_W\big\{\operatorname{tr}(W\rho)+e(W)\big\}.
\]
Thus one field exposes *all* the orbitals in an optimal decomposition. For polynomial \(f\), the corresponding many-body interaction is explicit. For general continuous \(f\), the note gives a coherent-state quantization and a finite-\(N\) interval certifying the roof from a modulus of continuity. [Lewin, Nam and Rougerie](https://arxiv.org/abs/1310.2200) · [Tóth, Moroder and Gühne](https://arxiv.org/abs/1409.3806)

### An excitation frequency determined by an entanglement cost

Consider \(\rho_s=(I+sX)/2\) in the logical basis \(\{|00\rangle,|11\rangle\}\), with \(0<s<1\). Its entanglement cost in ebits is
\[
F(s)=E_C(\rho_s)=E_F(\rho_s)
=h_2\!\left(\frac{1-\sqrt{1-s^2}}2\right).
\]
Here the operational equality follows from additivity of formation for maximally correlated states. [Wootters](https://arxiv.org/abs/quant-ph/9709029) · [Winter and Yang](https://arxiv.org/abs/1506.07975) · [Hayden, Horodecki and Terhal](https://arxiv.org/abs/quant-ph/0008134)

Write an orbital as \(\sqrt{1-t}|00\rangle+e^{i\phi}\sqrt t|11\rangle\), and put \(x(t)=2\sqrt{t(1-t)}\). Its energy in the optimal field is
\[
g(t,\phi)=F(x(t))-F'(s)x(t)\cos\phi .
\]
The two optimal ensemble members are exactly the two wells \(x(t)=s,\ \phi=0\). Now the Berry form makes population \(t\) and relative phase \(\phi\) canonically conjugate, with effective \(\hbar=1/N\). At either well the two curvatures are \(F''(s)x'(t)^2\) and \(sF'(s)\). Their product gives
\[
\boxed{\displaystyle \omega(s)^2=\frac{4(1-s^2)}{s}\,F'(s)F''(s).}
\]

There is a physical choice of finite-\(N\) Hamiltonian behind this formula. Measure Alice’s Schur diagram \(\lambda\) and assign energy \(\log_2\dim[\lambda]\), the log Schmidt rank yielded by universal entanglement concentration in that sector. Add the one-body witness field. For this operator, the note proves that each fixed low-lying oscillator level occurs twice asymptotically, once for each well. Thus \(\omega\) is the limiting spacing **between successive doublets**. The smaller splitting inside a doublet is a separate tunnelling question. [Matsumoto and Hayashi](https://arxiv.org/abs/quant-ph/0509140)

| At \(s=0.6\) | Large-\(N\) prediction | Diagonalization, \(N=65{,}536\) |
|---|---:|---:|
| Spacing between the first two doublets | 2.065811 | 2.065218 |
| \(N\) times mean squared population displacement from the nearer well | 0.172628 | 0.172774 |

This also sharpens your intuition about the peaks. **The same optimal orbital has three distinguishable fluctuation experiments.** Repeating that pure source gives binomial population variance \(0.09/N\). Preparing the low-energy bosonic packet gives approximately \(0.172628/N\). Annealing a classical ensemble gives local covariance \(\tau G^{-1}\), where \(G\) is the Hessian of the witness-adjusted cost. All three locate the same orbital. Their widths tell you whether you are probing source statistics, quantum fluctuations of the optimization, or the temperature of the search.

The Fisher-information problem fits particularly neatly. On two carriers from a common draw,
\[
\frac12\langle(A_1-A_2)^2\rangle_{\Gamma_2[\mu]}
=\int\operatorname{Var}_z(A)\,d\mu(z).
\]
Minimizing over preparations with mean \(\rho\) gives \(F_Q(\rho,A)/4\). So the original Fisher roof measures the **least within-condensate noise** compatible with \(\rho\). The formation example goes one step further: the response of an operational rate to changing \(\rho\) determines a collective mode of the optimization itself. [Yu](https://arxiv.org/abs/1302.5311)

The ten-page note includes the local-instrument dictionary, the general formation Hessian in terms of the reduced state’s modular Hamiltonian and the Bogoliubov–Kubo–Mori metric, and the spectral proof. The numerical results are floating-point checks of the asymptotics. [Bosonic_Shannon_Dictionary.pdf](../Bosonic_Shannon_Dictionary/Bosonic_Shannon_Dictionary.pdf) · [Source, code, figure and numerical data](../Original_downloads/Bosonic_Shannon_Dictionary.zip)
