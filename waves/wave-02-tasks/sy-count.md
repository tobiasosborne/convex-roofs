# Task: write node `sy-count` — wave 2, batch 1

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`sy-count`, new in this wave: which weights an ensemble of a density matrix can have, and how many
ensembles have them. It is the second candidate for a natural use of the Duistermaat–Heckman
theorem in this project.

**The advisor's words (`waves/wave-02.md`):** "New node `sy-count`: which weights an ensemble of `ρ`
can have (majorisation, through the Gram matrix), and how many ensembles have them (the volume is
piecewise polynomial in the weights and the spectrum, by the Duistermaat–Heckman theorem), with
the qubit worked in full. Add the companion fact D4 (a uniformly random frame gives the Scrooge
law). The plan is right that this computes no roof. It is a true statement about the central
object of step 1, and the user asked for a use of the theorem that is not forced; this is the
candidate. State plainly in the node what it does and does not give."

**Statement target.** `\rho` of rank `r` with eigenvalues `s=(s_1,\dots,s_r)`; `m\ge r` labels.
1. **Which weights.** `p=(p_1,\dots,p_m)` is the weight vector of some labelled decomposition
   `\rho=\sum_ip_iP_i` (dictionary: Labelled decomposition) iff `p` is majorised by `s` padded with
   zeros. Proof through the Gram matrix `G_{ij}=\sqrt{p_ip_j}\ip{z_i}{z_j}`: its nonzero spectrum is
   that of `\rho`, its diagonal is `p` (and conversely every positive `m\times m` matrix with spectrum
   `(s,0,\dots,0)` is the Gram matrix of an ensemble of `\rho`); then Schur–Horn. Prior: Nielsen 1999
   (`refs/nielsen-1999-probability-distributions-quant-ph-9909020/` — read it; there are two Nielsen
   folders, check which is which). Prove Schur–Horn only as far as needed, or cite it read locally;
   define majorisation on the spot.
2. **How many.** Make precise the natural measure on the set of `m`-outcome ensembles of `\rho`:
   by the unitary freedom (node `fd-ensembles`, Statement 2) the labelled ensembles with `m`
   outcomes are the images of the unitaries `U\in U(m)` (`\sqrt{p_i}z_i=\sum_aU_{ia}\sqrt{s_a}e_a`), so
   take the uniform (Haar) law on `U`. Then the weight vector is the diagonal of
   `U\,\mathrm{diag}(s,0,\dots,0)\,U^\dagger`, and its law is the Duistermaat–Heckman measure of the
   diagonal torus on that orbit of Hermitian matrices: piecewise polynomial in `(p,s)` (Heckman 1982,
   `refs/heckman-1982-projections-of-orbits/`; DH 1982, `refs/duistermaat-1982-reduced-phase-space/`;
   read before citing). State the density as explicitly as you can (e.g. as a divided-difference /
   spline formula, or in the cases `m=r=2`, `m=3, r=2`, `m=r=3`), with its degree.
   Say exactly in what sense this is "the volume of the ensembles with given weights" (the fibre of
   the weight map, with the measure the Haar law induces) and what the normalised density does
   (plan: it is not polynomial; qubit: `1/(s_1-s_2)` on an interval).
3. **The qubit in full.** `r=2`, `m=2` and `m=3` (and any `m` if it is clean): the set of weight
   vectors, the density of the weight law, the fibre over a weight vector (which pairs/triples of
   rays), with pictures in words on the Bloch ball.
4. **Companion fact (plan D4, dag `sy-scrooge`).** A uniformly random frame (the first `r` columns
   of a uniformly random `m\times m` unitary, i.e. a Haar-random isometry) followed by Born
   selection gives the Scrooge law of `\rho` for every `m\ge r` (dictionary: Scrooge law; define
   "Born selection" on the spot); hence `\roof_f(\rho)\le r\int\Tr(\rho Q)f(F_\rho(Q))\,d\nu(Q)`,
   strict for non-affine `f` (make "strict" precise or weaken it). Prior: Goldstein et al. 2011
   Lemma 1 eq. (37) (`refs/goldstein-2011-universal-wave-function-1104.5482/`).
5. **What it does and does not give** (a short plain section): the weights cannot see the cost
   (at `I/2` the pole basis and the `\ket\pm` basis have the same weights and Gram spectrum, and
   costs 1 and 0 for `f=\Tr(ZP)^2`); it computes no roof; what it does describe exactly.

**Drafted material** (unreviewed): survey 2 §§1–2 (`explore/measures-on-cpn-2/report.tex`, its own
derivations are unreviewed); `plan/plan.tex` Section "The Duistermaat–Heckman theorem", bullet
"Counting ensembles with given weights"; `plan/drafts/astra-symplectic.md` (statements 4–7; search
for "weights" and "Gram"); `plan/drafts/astra-measures.md` statement 9; `plan/drafts/muse-alt.md`
S8. You may cite node `fd-ensembles` (draft) for the unitary freedom and the ray map `F_\rho`.

**Smallest-case check:** qubit: the weight law for `m=2,3` by Monte Carlo over Haar unitaries
(seeded, with error bars) against your density; the majorisation criterion on random examples
(construct an ensemble for a majorised `p`, fail for a non-majorised one); D4 by Monte Carlo
against the Scrooge density (Wootters 2018 eq. (18)). Script in `test/sy-count/`.

**Paths you may write:** `nodes/sy-count.tex`, `test/sy-count/`, `scratch/sy-count/`, new folders under `refs/`.
