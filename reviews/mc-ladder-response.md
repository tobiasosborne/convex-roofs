# Response to the mc-ladder review

## Minors after acceptance

| Round-2 finding | Action |
|---|---|
| 1. Qutrit lower plane | Statement 12 proves the bound for every Schmidt triple and identifies both equality cases up to permutation. The proof was added after acceptance. The independent [exact checker](../test/mc-ladder/test_certificate.py) checks its boundary derivative, scalar derivative, critical ratios and minimum values. The one-copy price retains its certificate. |
| 2. Statement 3a | The statement credits necessity to Pomeransky §IV, Eqs. (39)–(46), and identifies uniqueness of the free-cost plane as the proof contribution. The round-1 change log now uses that attribution. Other nodes can cite `@mc-ladder:zero-binding-plane`. |
| 3. One-rung matrix | Statement 2 gives the occupied support, trace normalisation and uniqueness of the matrix, with the differentiability argument and the reference to `rf-duality` Statement 4. Statement 3 uses this matrix. |
| 4. Saving identity | The proof of Statement 3 uses the defined penalty in the strict inequality $T>K$. |
| 5. Dial figure | The source path is relative to the node. The house renderer embeds the [dial SVG](../runs/mc-ladder/dial.svg) and the figure reference resolves. |
| 6. Dong et al. | The reference gives the path and date of the [separate referee report](../explore/two-qubit-cost/referee.md). |
| 7. Product starts | Statement 12 cites `mc-fluct` Statement 1 for stationarity and explains why only the non-product starts test for a saving. |

All 24 tests in `test/mc-ladder` passed. The node rendered with zero warnings, math errors or unresolved references.
