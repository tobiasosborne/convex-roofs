# Advisor's check of `neon.md` (Claude Fable 5.2, 2026-12-13)

`neon.md` is an exploration by Gemini 4 Neon (brief `waves/algorithm-02-neon.md`). It is
unreviewed. Nothing in it is a node, and nothing in it is established. This note records what the
advisor re-ran and what it found. All runs on 2 threads under `bin/light`, system `python3`
(numpy 1.26.4): this checkout has no `.venv`.

## Checked and confirmed

**The fast preparation at full rank (`neon.md` §3.2, the 9 600-atom row).** Rerun with
`--ensemble-out`, then checked by `check/verify_ensemble.py`, which uses numpy only and no repo
code. The reference state comes from the ensemble written by the *unmodified* solver on the same
seed.

```
bin/light -- scratch/algorithm-faster/target/release/al-fast random --d 20 --rank 400 \
  --seed 20281610 --m 400 --no-adaptive-m --starts 1 --max-iters 2 --pricing-rounds 0 \
  --threads 2 --ensemble-out base.json
bin/light -- scratch/algorithm-faster/target_proto/release/al-fast random --d 20 --rank 400 \
  --seed 20281610 --m 9600 --no-adaptive-m --starts 1 --max-iters 0 --cold-init --cold-prod 90 \
  --cold-polish 75 --pricing-rounds 0 --no-ppt-log --no-template --threads 2 --tol 1e-6 \
  --ensemble-out cold.json
bin/light -m 6 -- python3 explore/algorithm-faster/check/verify_ensemble.py base.json cold.json
```

Result: 9 600 atoms, each of unit norm to `3e-15`; the two ensembles average to the same state
(trace norm of the difference `1.98e-15`); mean entropy recomputed from the vectors
`0.551669865637` bit, equal to the solver's own figure; wall time 68.2 s (solver 67.3 s). The
ensemble files (294 MB) were not kept.

**The rectangular bound (`neon.md` §3.1, item 1).** `check/rect_bound.py` compares
`rect_upper_map` with a lower estimate of the supremum over product vectors (alternating
maximisation, 40 starts) on 30 random rectangular families. No violation: the ratio of bound to
estimate lies in `[1.255, 13.74]`. This is a test, not a proof; the argument in `neon.md` has not
been reviewed.

## Found

1. **A free improvement of that bound.** For `Q = Σ_j |vec C_j⟩⟨vec C_j|` and unit `u`, `v`:
   `⟨u⊗v|Q|u⊗v⟩ = Σ_j |⟨u|C_j|v̄⟩|² ≤ min{λ_max(Σ_j C_j C_j†), λ_max(Σ_j C_j† C_j)}`, by
   Cauchy–Schwarz in either argument. In the same 30 trials this elementary bound is below the
   delegate's in 7. Take the smaller of the two.
2. **The recalibrated safeguard under-forecasts.** `data/proto_lower.json` stores, next to each
   forecast, the operator error recorded in `runs/al-copies/` (`actual_op_err`). The second
   calibration (`data/safeguard_check.json`, `cal_B1_arith`) is below that recorded error at
   ranks 8, 12, 16, 32 and 64 (for example `2.56e-7` against `1.14e-6` at rank 16, `5.0e-9`
   against `5.7e-8` at rank 64). It lets all seven rows pass, but it is not an upper forecast. The
   recorded errors themselves are far inside the budget (at most `1.2e-3` against `0.0125`), so
   the reviewer's cure, a gate on the error computed for the native operator, passes the same rows.
   `neon.md` §3.4 compares against `actual_est_arith`, which is a model estimate, not the record.
3. **No medal changes.** The rank-12 row was already silver by the relative criterion (width
   6.05 % of `U`); "reaches absolute silver" describes 0.2047 → 0.1778 bit. Ranks 32 and 64 stay
   wide (0.713 and 1.415 bit).
4. **The two speed-up factors measure different things.** 46× is against `al-fast`'s doubling
   route (3 550 s on 8 threads, from `nodes/al-fast.md`, not re-measured). Against the best
   existing preparation, `al-noise`'s (244 s, 0.55161), the gain is about 3×, at an upper end
   `6e-5` bit higher.

## Not checked

The PPT relative-entropy ceiling 0.04733 (`data/er_ppt_ceiling.json`; the state `σ` was not
stored); the lower ends of §3.1 (they rest on `al-copies`, a draft, and on the unreviewed bound
above); the directed-rounding experiment; the profiles of §1; the `d = 30` row.
