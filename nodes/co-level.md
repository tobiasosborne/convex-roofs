# co-level — the levels L_N^pol and L_N^S with certified dual matrices

Status: draft, UNFINISHED (stopped by the orchestrator on 2026-12-08, wave paused).

## Unfinished (what is missing, exactly)
- **No pytest suite yet.** `test/co-level/` holds only `independent.py` (an independent
  tensor-product primal SDP for tiny N, and Wootters' E_F); `test_*.py` files are not written.
  Planned tests: bo-gap exact values; affine costs (k=1 and k=2 embedding); bo-formation table and
  its N=3 closed form; L_N^S <= E_F (Wootters) on rho_s and random two-qubit states; L_{2N} >= L_N;
  independent implementation; checker rejects a too-high e; `checker_attempts == 1` everywhere;
  every refusal in the docstring of `level.py`.
- **No runs and no timing table** in `runs/co-level/`; the largest (d_A, d_B, N) for 2 and 10
  minutes is NOT determined. Partial wall times (machine load average ~145 on 12 cores, so
  unreliable): two qubits, full-rank random state, Newton route: N=4 (D=35) 3 s, N=6 (D=84) ~13 s
  before the last speed-up. Timings should be re-measured as CPU time on a quiet machine.
- **Open discrepancy 1:** in `scratch/co-level/try_indep.py` one random full-rank two-qubit state
  gave a certified L_2^S lower bound of -1.8e-4 (true value 0, since M_2 = 0); re-running the same
  path on another state gives -1.9e-9. Not yet explained (valid but loose bound; Newton route).
- **Open discrepancy 2:** qutrit, random K (k=2), N=3: certified lower -1.30456378 vs the
  independent primal SDP -1.30456402 (independent is below the certified bound by 2.4e-7, so the
  independent solve is inaccurate: Clarabel warned "inaccurate"). Needs tighter Clarabel tolerances
  in `independent.py` before it can serve as a test.
- `level.py` still contains the unused flag DENSE_MAX and an `eigsh` path; `SDP_MAX = 0` makes
  the Newton route the default; `method="sdp"` (cvxpy + Clarabel, full LMI) is kept and agrees on
  the small cases below but is slow beyond D ~ 60 (Clarabel's PSD scaling is dense).
- Node sections "Results", "Is this the natural form?" not written.

## What was built
- `src/co-level/certify.py` — exact checker, imports nothing from the solver. Gram matrices in the
  unnormalised symmetric basis s_alpha (<s_a|K(x)I|s_b> = sum_tau (N-k)!/tau! Kred[a-tau,b-tau]),
  power-of-two congruence scaling, integer matrix T; a float Cholesky factor (hint) rounded to
  integers; exact integer residual (products by float64 limbs with partial sums < 2^53) and a
  Gershgorin bound give lambda_low(T) >= -eps exactly; e is lowered accordingly. Schur level:
  M_N >= (1/N) sum l_lambda Q_lambda with dyadic l_lambda <= log2 f^lambda (positive series), and
  Q_lambda built exactly per (Alice weight, Bob weight) block as Lagrange polynomials in
  T_swap + C3/kappa (Jucys–Murphy content sums), with the exact identity prod (Z - z_lambda) = 0
  verified in every block.
- `src/co-level/level.py` — solver: `level_bound(cost, rho, N, kind="pol", method=None)` and
  `formation_level(rho, dA, dB, N, method=None)` returning
  dict(lower, certified, witness_W, dual_matrix, N, kind, info). Operators by second quantisation
  (annihilators); M_N by numerical diagonalisation of the same two class sums (independent code);
  witness by damped Newton on the soft minimum of the spectrum (Daleckii–Krein Hessian) at
  temperatures 1e-2..1e-9, or by the full SDP. Rows of rho that are exactly zero are dropped
  (coordinate support, e.g. rho_s on span{|00>,|11>}).
- `test/co-level/independent.py` — see above.
- Scratch scripts in `scratch/co-level/`.

## How it was checked so far (numbers from scratch runs, not yet in runs/)
- bo-gap (qubit, f = (Tr ZP)^2, rho = I/2), N = 2..6, 9: certified lower bounds equal
  -1/(N-1) (even), -1/N (odd) minus 1.0e-9 (the safety margin); both methods. Certified.
- A checker bug (one-body term divided by N twice) was found by the independent comparison and
  fixed; after the fix the checker accepts on the first attempt in all cases tried.
- Schur projector ranks on the full Sym^N(A(x)B) equal dim U_lambda^A dim U_lambda^B for
  (2,2,3), (2,2,6), (2,3,4), (3,3,4). Exact.
- rho_s, s = 4/5: certified L_N^S for N = 1..8: 0, 0, 0.0812816, 0.1401774, 0.1993882,
  0.2437369, 0.2841119, 0.3162887 (rounded), matching bo-formation's table and, at N = 3, its
  closed form 0.0812815729; numerical primal estimates agree to ~1e-9.
- qubit, random complex K with k = 3, N = 4: certified -2.0247271951 vs independent -2.0247271856.

## Domain of validity (as coded; refusals not yet tested)
See the docstring of `src/co-level/level.py` (state checks, Hermitian K, N >= k, D_N <= 1500,
min(dA, dB) <= 3, rho full rank on its coordinate support, callable costs refused).

## Prior work (added 2026-12-13, part D of `waves/introduction-01.md`)

The polynomial level is the fixed-marginal search of Tóth, Moroder and Gühne
(arXiv:1409.3806), Eq. (10), over states of many symmetric copies with one-copy marginal `ρ`,
and of van Cleemput, Gühne and Rico (arXiv:2610.37785), Eq. (17), who add positive partial
transposes, prove convergence (their Result 1) and monotonicity in the level (their App. C), and
reduce to the symmetric subspace in an occupation-number basis (their App. D, Eq. (D1)). Their
entanglement-of-formation bound puts a polynomial of the entanglement spectrum below the entropy
(their Eq. (22)); the Schur level here uses the Schur–Weyl yield instead (`bo-schur`,
`bo-formation`). Not found in the sources read (a partial search,
`explore/prior-art/LEDGER.md`): a lower level certified by an exact dual matrix and an
independent checker.

## Files written
src/co-level/certify.py, src/co-level/level.py, test/co-level/independent.py,
scratch/co-level/*.py, nodes/co-level.md.
