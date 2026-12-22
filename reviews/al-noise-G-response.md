# Response to review G of `al-noise` (round 1)

Author of this revision: Claude Opus 5.6, 2026-12-22. No lower or upper end in the tables was changed.

**New in the node and not yet reviewed**

- Statement 4 as restated: (4.1), the whole-space field (4.2), form (c), and proof steps 3 to 5. Steps 1, 2 and 6 are the old argument with more detail.
- The paragraph on the thermal form and the paragraph on the circle, both after Statement 4.
- Statement 5: the last claim, now part of the statement, and the longer step 6. The remarks on the disc.
- Statement 7, step 2 (your minor 6).
- `store_fields.py`, `replay.py`, `thermal_forms.py`, `attack_fields.py`, `test_replay.py`.

## Majors

**M1. Done, but the step was not missing.** Step 6 of the proof of Statement 5 had the monotonicity argument, with the same derivative, at the reviewed commit a0a96c8 (line 182). It was easy to miss: neither the statement nor the hot paragraph referred to it. It is now a claim of Statement 5, step 6 is written out, and the hot paragraph uses it. A separate 60-digit evaluation (`scratch/al-noise-r2/hot.py`, nothing from `src/`) puts the purity 3.5e-13 below 1/399 at the inner point and 3.5e-13 above it at the outer one, and finds it rising at each of 60 steps between. That covers one of your unchecked items.

**M2. Accepted, with a correction about which part matters.** You are right that the gold at .90 needs a form of the charge that Statement 4 did not have. The old text only hinted at it in the numerical contract. Without it the row is [3.4922, 3.5789], width .0866, silver, as you found.

The three ingredients do not contribute equally. In the stored records of both winning thermal rows (.90 and .50):

- the fitted `K` is exactly zero, so the fixed weighted mean is not used;
- the selected blend is 0, so `C′ = ML`;
- the whole gain comes from charging `E` directly on the input. At .90, `E` has norm 1.17. The old form with `2‖E‖√(μb₀(1−μ))` would charge .1186; the direct charge of `E` is 4.6e-9 and the total is .01771.

Source: `runs/al-noise/thermal-forms.json`. Statement 4 now covers all three ingredients, since the code can use them, and the node says which ones the rows use.

Why `K` stays at zero: `refit.optimize` starts with steps of size 1.5 and the symbol has norm 8e-4. After rescaling, a nonzero `K` lowers the validated mean-square bound from .000802 to .000210 and the charge to .00906. That would raise the .90 lower end by about .0086. I did not put this into the tables; it is an open improvement.

*Does the proof cover the code, line by line?* Yes. `thermal_metric.py` against (4.1), with `b₀ = 1`:

| Code | Node |
|---|---|
| `M=sum(c*A ...)` over `J[1:]`; `Z=V_t^* M` | `QT(x) = QM w₀(x)`; the constant coefficient vanishes under `Q` |
| `C0=Z@L`, `CC=blend*C+(1-blend)*C0` | `C′`, any map into `Q` |
| `R=Z-CC@(L.T/ell)` | `R′ = QM − C′L*/a`, from `L*w₀ = ax` |
| SVD of `sq[k:]*R`; `D`, `F`, `approx=F@D` | `D`, `F`, `E = R′ − FD` |
| `ds`: weighted residual, plus `√tail·(Rerr+fe)`, plus `se` terms | `‖ρ^{1/2}E‖_F`, with the errors of the feature map and of the product counted in `E` |
| `fbound` | `‖ρ^{1/2}F‖_F` |
| `gram_symbol(D)`, lifts, `base=-op-F(K)`, `spectral_floor` | `λ = −floor`, that is `‖Dw₀‖² ≤ λ − x*Kx` |
| `bound = -floor - tr(K rho)`, `rho = V*ρV/μ` | `m/μ` |
| `cost = 2√μ (fbound √bound + ds)` | the two charges of (4.1) |
| `floor = Σp_i W_ii + μe − c·tail − cost − pads` | the rest of (4.1); the cross trace vanishes because `ρ` commutes with `P` |
| `e = logical_price − 4·defect·(1+‖J‖+c)` | replaces the literal frame by its exact polar; covers `2‖T‖‖ΔV‖` and the leftover `J₀QVx` |
| `tangent_refit.py`: `base=max(base,alt)`, then `tr(ΔWρ)+μΔe` | changes only `W` and `e`; `c`, `J` and the charge are the same |

Numerical checks: the splitting of `QT` holds to 3e-14 at random rays. Two random preparations of the thermal state respect each charge separately (`scratch/al-noise-r2/logical.py`). The same script searched for a logical ray violating `b(x) ≥ x*Wx + e` (smallest value found +.0269) or the bound on `‖Dw₀‖²` (+3.6e-5). These were on your list of unchecked items. A new test checks (4.1) and (4.2) with a nonzero `K` on random full-rank two-qubit states against Wootters' formula, with `P` and `ρ` not commuting.

## Minors

1. **Done.** Gurvits–Barnum is cited by Corollary 3 and the remark after it, and Corollary 2 for the scaled form. `refs/` in this checkout did not have your copy (it is untracked), so I fetched v2 again into the directory you named.
2. **Done.** "proves zero" is gone; the text says interval arithmetic on the stored energies plus Statement 5. "Certificate" no longer labels a number or field in the node, the run notes or the docstrings I changed. The function `resolvent.certificate` keeps its name.
3. **Done.** 14 field files, 21 replay cases; new files come to 2.7 MB. The recipes were rerun and compared with their records before the fields were kept. All numbers agree exactly, except the noise-zero endpoints of the rank 2 to 4 tangent records (drift up to .0015; an older rounding allowance; in no table). Every replay reaches its stored end to within 1e-8.
   - Not covered: the rank-one rows from `remainders.json` and `../al-copies/fullrank.json` (field parameters stored in `runs/al-copies`), the ground-weight .10 row (no field), and the generic draw (`al-fast`).
   - The replay shares the moment matrices, the feature map, the atlas and table routines and the Cholesky test with the search code. It is not an independent checker.
   - The thermal .99 field is stored too. It prices the rank-six compression, so there is no whole-space field to attack.
4. **Not applied, on purpose.** Slack found by a search is no bound, so no lower end was raised. My own search on the replayed whole-space fields found no violation; for the 1% rank-two atlas it stops at your value, +.01869. Several replays come out up to .0035 above the record because their scalar grid is finer. Those are not used either.
5. **Done.** The opening separates this node's rows from borrowed ones, gives the status of each source, and says "one draw per rank". The bound-entangled sentence comes from the `d = 20` class table of `nodes/al-race.md` ("bound entangled (PPT tiles)", gold, [0.2068, 0.2138]). I checked it there. It is kept, with the notes that `al-race` is unreviewed and that the result relies on blocks of rank four.
6. **Done.** Step 2 of Statement 7 now reads the equations off any preparation.

## Declined

Only the premise of M1, and in M2 the weight given to the fitted `K` and to the blend.

## Not checked

- The page layout of the node (`bin/roofs-pdf` writes outside my paths). All formulas parse in Temml.
- Statement 3's budgets, the isotropic ground-truth inputs and the Statement 6 extraction, all still on your unchecked list.
- The other candidates in `thermal_metric.py` (blend .75 and 1) beyond the two-qubit test with a random `C′`.
