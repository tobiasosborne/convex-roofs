# The session: a directional prompt

`package/` is the download package of an AI research session held on 7–8 December 2026, verbatim.
It is where this repo's questions come from. It is a prompt and a quarry of ideas. **It is not
trusted**: read `CLAUDE.md` rule 2 before using anything in it. Nothing under `package/` is ever
edited.

Origin: `Quantum_Convex_Roofs_Session.zip`, 3,523,100 bytes, SHA-256
`ac671b31227ca74e2e86aacc816938ea226eb11a76eb7d23e29e8468f5065a3c`.

## Reading order

1. `package/Session/User_messages.md`: the user's 18 messages. This is the direction.
2. `package/Session/Final_research_reply.md`: the reply to message 17, preserved in full. The
   bosonic dictionary and the oscillator formula in two pages.
3. `package/Session/Discussion_notes.md`: notes on messages 1–17, **reconstructed afterwards**.
   The original replies to the earlier messages were lost. For messages 1–7 these notes are all
   that survives.
4. The four projects:

| Folder in `package/` | What it is | Messages | Nodes in `dag.md` |
|---|---|---|---|
| `Projective_Roofs/` | Theory note (`THEORY.md`, rendered as the PDF) and three solvers: a polynomial solver with exact Gram certificates (`roof.py`), a covering-grid solver for interval oracles (`general.py`), exact qubit data for the positive-density hierarchy (`husimi.py`). 34 saved certificates. | 8–12 | `rf-duality`, `al-husimi`, `al-grid`, `al-gram`, `al-entropic`, `al-flow`, `co-roof`, `co-level` |
| `Roof_Annealing_Tests/` | Annealing experiments: recovery of an optimal ensemble from the Gibbs density on three planted instances and one unplanted one. | 13 | `al-wells`, `al-recover`, `co-anneal` |
| `Formation_Fock/` | Note and script: the entanglement of formation as the limit of a Schur-sector ground energy; certified lower bounds to `N = 65,536` for one two-qubit state. | 15 | `bo-schur`, `bo-superadd`, `bo-formation`, `bo-rate`, `bo-twoqubit`, `co-schur` |
| `Bosonic_Shannon_Dictionary/` | The ten-page capstone note (TeX and PDF): the dictionary, local instruments, the Hessian, the two-qubit oscillator and its spectral argument; a diagonalisation script and its output. | 14, 16, 17 | `bo-lift`, `bo-locc`, `bo-coherent`, `bo-fisher`, `bo-hessian`, `bo-omega`, `bo-doublet`, `co-fluct` |

`package/README.md` is the package's own cover note.

## Integrity

`cd session/package && sha256sum -c SHA256SUMS` passes for all 99 listed files (checked
2026-12-08).

`package/Original_downloads/` is on disk and not in git. It holds the four ZIPs the package was
assembled from, three PDFs and one PNG. Checked on 2026-12-08: each ZIP unpacks to a tree
identical (`diff -rq`) to the folder of the same name; the PNG is byte-identical to
`Roof_Annealing_Tests/Annealing_Recovery.png`; the three PDFs have the same text (`pdftotext`),
page count and creation time as the PDFs inside the project folders, with different bytes. On a
fresh clone, use `sha256sum -c --ignore-missing SHA256SUMS`.

## What was re-run here

On 2026-12-08, on a scratch copy, with Python 3.12.3 and the package's pins (NumPy 2.3.5,
SciPy 1.17.0, SymPy 1.14.0); the package used Python 3.12.16. Single-threaded BLAS.

| Command (in the project folder) | Result here |
|---|---|
| `formation_fluctuations.py > spectrum.csv` | Byte-identical to the saved `spectrum.csv`. 2 s. |
| `schur_formation.py 2 4 8 … 65536` | Identical to the saved `levels.txt`. 9 s. The command printed in `Formation_Fock.md` lists only five of the sixteen orders. |
| `husimi.py` | Six exact brackets `(0, U_N)` for `N = 1, 2, 4, 8, 16, 32`, equal to `4(N+1)/((N+2)(N+3))`. |
| `verify.py results/qfi.json results/four_ray.json results/random_*.json` | Exit 0 on all 34 records. 50 s. |
| `certify.py results/retained` | 12 certificates produced. **8 are identical to the saved file; 4 differ**: `flat6`/947 and `six3`/947 in `shrink_power` (49 vs 48, 48 vs 47), `six3`/173 and `six3`/8429 in the last digit of the gap (1.23682e-11 vs 1.23681e-11, 1.11808e-11 vs 1.11809e-11). The package says its recomputation matched "byte for byte"; that is not reproduced on this machine. Each certificate is still exact on its own terms; the floating-point step that proposes it is platform-dependent. |
| `random_case.py --verify` on both unplanted records | "Exact certificate verified." twice. |
| `oracle_example.py` | All seven brackets equal the saved ones as exact rationals; final bracket `[−34458787754793/39256001085440, −1827/2285]`, width 0.0782, for a roof known to be −4/5. 309 s here against 113 s recorded. |

Not re-run: the stochastic searches (`experiment.py`, `random_case.py --seed`, `bench.py`),
`analyze.py`, the plot, and the TeX builds.

A re-run shows that the package reproduces itself. It does not show that the mathematics is
right: every check above is the session's code checking the session's output.

## What the first reading found

Four Sonnet agents each read one project in full on 2026-12-08, without running it. These are
unreviewed reading notes. They are leads for the nodes, not verdicts.

**Holds up on a first reading.** The hierarchy theorem and its identities; the zero-temperature
bound for the entropic regularisation; the Schur entropy identity, the superadditivity of the
Schur yield and the convergence argument for formation; the diagonal `c_{N,n}`, checked by hand
including `N = 2`; the Hessian formula, checked numerically at one point; the formula for
`ω(s)`, re-derived independently with the same factors, `ω(0.6) = 2.0658111`.

**Gaps and overclaims.**

- The hierarchy with its two-sided error is the headline of `THEORY.md`, but the saved
  polynomial results come from a different mechanism (a dual witness with a Gram certificate).
  The hierarchy was run only on one qubit example with a hand-built bias term.
- `verify.py` is described as independent and imports the solver's own routines. A bug in them
  is invisible to it.
- The four-ray instance has roof 0 by construction; the saved upper bound is 0.0025 and the width
  does not shrink between orders 8 and 12. The variance instance (known roof 4/45) also stalls.
- Termination of the grid algorithm is argued in a paragraph. Its cost is exponential in the
  rank: 8,442 rays and five minutes for a qubit at width 0.08.
- Annealing: 4 seeds, one instance per type, seeds shared between the ablation and its control.
  On the two qutrit instances the covariance search returns about 100 candidate rays, not 6. The
  flat contact is located only to 0.019 and its Gaussian weight estimate (0.72 against a true
  0.28) is probably an artefact of a finite-difference Hessian at a point where the Hessian
  vanishes. The unplanted interval `[−0.0949, −0.0899]` has relative width 5% and comes from one
  of the two runs alone.
- Formation: the proved rate `O(N^{-1/3} log N)` is vacuous at every `N` in the table, and its
  constants blow up as `λ_min(ρ) → 0`. The table itself suggests a gap near `0.65·log₂N / N`.
  The exact-arithmetic certificate is conditional on the formula for `c_{N,n}`, which no code
  checks against a brute-force Schur–Weyl computation.
- Capstone note: the section "A Hamiltonian for every continuous roof" proves convergence for
  polynomial costs only. The de Finetti converse is stated for a single level where it holds only
  for an infinite compatible family. Section 03 proves identities for lifting local instruments
  and narrates an "LOCC dictionary"; no theorem relates LOCC to the ground-state problem. The
  spectral argument of §08 is a sketch: the lattice localisation identity and the compactness
  step are not written out. The numerical test compares a tridiagonal matrix with the harmonic
  limit of its own symbol.
- Messages 1–7 (fixed marginals and Fisher information, thermal witnesses, higher moments, the
  ratio family, the rank-3 classification) have no surviving derivations at all.

**Citations** (checked against local copies, see `refs/README.md`).

- Winter–Yang, Lemma 17, is cited for the additivity of `E_F` on the two-qubit family. It is not
  an additivity result. The right source is Vidal–Dür–Cirac, eq. (12).
- The qualitative de Finetti theorem is attributed to Lewin–Nam–Rougerie; they quote it from
  Størmer and Hudson–Moody. Their Theorems 2.1 and 2.2 are the finite-dimensional quantitative
  statements, and the explicit formula is Chiribella's.
- Nam–Seiringer is cited for Bogoliubov theory with a caveat about hypotheses. Their Theorem 4
  does cover finitely many non-degenerate wells. It does not cover interactions beyond two-body.
- The Berezin multiplier is cited to a 2025 thesis; the primary sources are Zhang (1998) and
  Berezin (1975).
- Quillen is named and not cited. Uhlmann's work on roofs and Tóth–Petz on the variance are not
  cited at all.
- Tóth–Moroder–Gühne already state the roof of a polynomial exactly as a minimum over symmetric
  separable `N`-copy states with fixed first marginal. The session's bosonic lift is close to it.
