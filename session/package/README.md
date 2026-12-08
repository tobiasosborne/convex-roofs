# Quantum convex roofs — session package

7–8 December 2026. Start with **[Projective_Roofs/README.md](Projective_Roofs/README.md)** for the earlier projective convex-roof code. The four projects are unpacked and can be run in place.

| Folder | Contents |
| --- | --- |
| [Projective_Roofs](Projective_Roofs/README.md) | The general interval-oracle solver, the polynomial solver, the Husimi hierarchy, the independent certificate checker, the theory note and all benchmark data. |
| [Roof_Annealing_Tests](Roof_Annealing_Tests/README.md) | Annealed ensemble recovery on four-level and qutrit examples, including a flat minimum and an unplanted instance. Includes experiments, controls, recorded runs, figure and certificates. |
| [Formation_Fock](Formation_Fock/Formation_Fock.md) | A Schur-operator calculation of entanglement of formation, the two-mode reduction, certified tridiagonal solver and lower bounds to occupation 65,536. |
| [Bosonic_Shannon_Dictionary](Bosonic_Shannon_Dictionary/Bosonic_Shannon_Dictionary.pdf) | The ten-page note on bosonic lifts, local instruments, the two-qubit oscillator and its spectral proof. Includes TeX, numerical and plotting scripts, the figure and the spectrum. |
| [Session](Session/Discussion_notes.md) | A chronological technical account of the early discussion, all 18 user messages, and the final research reply with portable citations. Earlier assistant replies are summarized where their full wording was unavailable. |
| [Original_downloads](Original_downloads/) | All four original ZIPs, all three separately delivered PDFs and the standalone PNG, with their original file contents. |

## Run the projective code

From the extracted session directory, using Python 3.12:

~~~sh
cd Projective_Roofs
python -m pip install -r requirements.txt
python oracle_example.py
python husimi.py
OPENBLAS_NUM_THREADS=1 python verify.py results/qfi.json results/four_ray.json results/random_*.json
~~~

The oracle example uses a nonsmooth cost with known roof −4/5. Its saved output and this package's rerun both reach a certified interval of width 0.07824 or less. The verifier command checks all 34 polynomial records using exact arithmetic. Each project's own README or note contains the full reproduction instructions.

## Packaging checks

The original eight downloads were recovered on 8 December. All four ZIPs passed CRC checks. Their complete file trees are included, and every unpacked member was compared byte for byte with the original archive. The separately delivered PDFs and figure are retained alongside those archives. [SHA256SUMS](SHA256SUMS) covers every other file in the package. From this directory, run `sha256sum -c SHA256SUMS` to check a local extraction.

Checks performed with Python 3.12.16 on an extracted copy of the projects:

- Verified the two controls and 32 random polynomial certificates. Ran six exact Husimi calibration orders. Reproduced all seven saved oracle brackets, including their rational endpoints.
- Recomputed the 12 retained annealing control certificates. The result matched the original certificate file byte for byte. Independently verified both unplanted qutrit records. The stochastic searches are included with their saved outputs.
- Reproduced the Schur formation lower endpoints for 32, 128 and 512 bosons.
- Recomputed the entire eight-row oscillator spectrum through 65,536 bosons. The output CSV matched the archived CSV byte for byte.
