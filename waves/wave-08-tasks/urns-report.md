# Track `urns`: report

Orchestrator: Claude Opus 5.6, 2026-12-22, from 17:45 local. Wound up on the user's order at about 18:15, before any review.
**Nothing here is accepted.** Both nodes are `draft`: proofs written by the orchestrator, no referee.

## State

| Node | Status | Missing |
|---|---|---|
| `nodes/bk-urns.md` (vital) | draft, complete text | two independent reviews (Sol and a fresh Opus), none asked for |
| `nodes/bk-chords.md` | draft, complete text | one review, none asked for |

Code `src/bk-urns/`, tests `test/bk-urns/` (11, passed, 3 s), data `runs/bk-urns/`. The same author wrote proofs and code. The `commit` field in the
runs is the head at the time of the run; the code was landed after it, in c52af18, unchanged since the runs.

## Answers to the task (proofs written, not reviewed)

1. **Two urns.** Every state `G` of `N` bosons is an average of `Re |u^N><Phi|`, with `u^N` the condensate nearest to `Phi` and `<Phi|u^N> = 1`. The `u`'s are one
   preparation `Psi` of the density with `E<A>^2 <= <Abar^2>_G <= E<A>^2 + (2/N) E Var_Psi(A)` for all `A` at once. The two urns, the gap and "one ensemble for all squares"
   follow without the duality of the roof. The matrix element behind it is Lemma 3.3 of Jeronimo, Wu and Xu (arXiv:2608.02590).
2. **Only squares.** Now at finite `N`, by second-order perturbation. No growth hypothesis is needed. `x^4` fails at every even `N >= 8`, `e^x` at every even `N >= 4`.
3. **Two bosons and more.** The class "`phi` and `phi''` convex" works for `N = 2` and fails for **every** `N >= 3`, for `(x)_+^3` and for `e^x`. This was the open question.
4. **How the largest `N` depends on the cost.** For the class `m <= phi'' <= M` and even `N` it is exact: `M/m <= 1 + 2/N`. For a single cost only upper bounds are known.
5. **Dimension 3 and more.** The constant becomes `tr rho^2 + sum_a Var<T_a> = 1`, and the excess of the bosons is `(d-1)/N`. There are explicit preparations for sharp occupation
   numbers and for `N = 2`. No common factor exists in general, and no recipe linear in `G` exists.

## Open

- (M) Is there, in every dimension, one preparation with `Var_G(Abar) >= (1+2/N) Var<A>` for all `A`? True for `d = 2`. Open for `d >= 3`, see below.
- Whether `x^4` works at `N = 3` to `7` (no failure found, weak evidence, see below). Odd `N >= 9` only numerically.
- Odd `N` in the window of `bk-chords`, Statement 3: `1 + 2/N` suffices, and failure is shown only above `1 + 2N/(N^2-1)`.
- Whether the power `3/2` in `bk-urns`, Statement 5(b), is the best.

## Two delegates (Opus 5.6), stopped early on the user's order

- **`x^4` at small `N`** (`runs/bk-urns/quartic-note.md`; its code is untracked in `scratch/bk-urns-quartic/`, and part of the numbers come from versions that were not kept). Numerical, nothing proved. No failure found at `N = 3` to `7`.
  The search was narrow: no random starts at `N = 5` and `6`, and the random search missed the failures at `N = 9` and `10`, so its silence is weak evidence. At `N = 10` failure was found again by a linear programme on states
  near the sharp axis (ratio `1.040`, limit of the second-order criterion `1.042`). Many programmes did not converge. Guess of the delegate, without proof: `x^4` holds exactly for `N <= 7`.
- **The conjecture (M)** (`runs/bk-urns/margin-note.md`; code untracked in `scratch/bk-urns-margin/`). Still open for `d >= 3`. Proofs by hand, no referee, for: mixtures of states with sharp occupation numbers in one basis (this contains
  `N = 1`), mixtures of condensates, pure states of two bosons. The orchestrator followed the algebra of these three; that is not a review. The note also reduces (M) to a statement (T1) without `N`; this reduction was not checked, and (T1) has no test for `d >= 3`.
  Numerical: 9 descents over `G` (8 at `d = 3`, 1 at `d = 4`) found no counterexample. Least margins agree with `1+2/N` to solver accuracy. The `d = 4` run was cut off, one `d = 3` run stopped early for an unknown reason, and the dual bounds are not certified.

## What failed on the way

- The first numerical test of the tilted family showed no violation: the auxiliary tests were weighted wrongly. Corrected; the violation then agreed with the prediction.
- The criterion in double precision gave nonsense for `x^4` at `N = 8`. It is now computed with 40 digits.
- One value in the proof of `bk-chords`, Statement 3(b), was wrong in the first draft and was corrected (`f(0,0,1) = M j^2 sin^2 s`).
- `nearest.py` at `d = 3`, `N = 3` does not converge in its time limit (residual `3e-3`).

## For `lean-urns`

Lean has two urns with the gap, one ensemble for all squares, chords, the quadratic roof and two bosons. In Lean's words these are Statement 4, half of Statement 3 (the lower bound) of `bk-urns`, and
Statements 1, 2(b), 4 of `bk-chords`. Worth adding, in this order: `bk-urns` Statement 1(a) and Statement 2, which give the upper bound of Statement 3; then `bk-chords` Statement 5,
which is linear algebra and a limit.

## Proposed texts (not applied; the files are not ours). To be used only after the reviews

`explore/book/BOOK.md`, Section "Two urns":

- After "One ensemble for all squares", add: "*In fact* every state of $N$ bosons is an average of $\operatorname{Re}|u^N\rangle\langle\Phi|$, where $u^N$ is a condensate nearest to $\Phi$ and
  $\langle\Phi|u^N\rangle=1$. The vectors $u$ are a preparation of $\rho$ with $\mathbb E\langle A\rangle_\Psi^2\le\langle\bar A^2\rangle_G\le\mathbb E\langle A\rangle_\Psi^2+\frac2N\mathbb E\operatorname{Var}_\Psi(A)$ for all $A$ (`nodes/bk-urns.md`)."
- "Two bosons on a qubit", last sentence, replace by: "For three and more bosons this is false, for $e^x$ and for $(x)_+^3$ (`nodes/bk-chords.md`, Statement 5)."
- "Only squares", drop "and grow at most exponentially", and point to `nodes/bk-urns.md`, Statement 6, for the proof.
- "What turned out false": "for $\varphi=x^4$ the first failure we found is at $N=80$, for $e^x$ at $N=2000$" becomes "$x^4$ fails at every even $N\ge8$, $e^x$ at every $N\ge3$".
- "Open", first item, replace by: "In Section 3, the largest number of bosons for a single cost such as $x^4$. In dimension three and more, is there one preparation with $\operatorname{Var}_G(\bar A)\ge(1+\frac2N)\operatorname{Var}\langle A\rangle_\Psi$ for all $A$?"

`dictionary.tex`: "*Nearest pair*: a unit vector $u$ and a symmetric $\Phi$ with $\langle\Phi|u^N\rangle=1$ and $|\langle\Phi|v^N\rangle|\le1$ for all unit $v$." "*Preparation* of $\rho$: a random unit vector $\Psi$ with $\mathbb E|\Psi\rangle\langle\Psi|=\rho$."

`explore/book/urns.md` lines 136 and 137 report what a coarse search found (`N = 80`, `N = 2000`). They are true as reports of that search and were left as they are.

## Next step for a successor

1. Send `nodes/bk-urns.md` to GPT-6.2 Sol (`xhigh`) and to a fresh Opus 5.6 (`xhigh`), independently, with `reviews/REVIEWER.md`; reviews go to `reviews/bk-urns.md`. Steps to attack: Statement 1 ⟨1⟩1, Statement 5 ⟨1⟩2, Statement 6(a) ⟨1⟩2 and ⟨1⟩3.
2. Send `nodes/bk-chords.md` to one fresh reviewer. Steps to attack: Statement 5 and Statement 3(b).
3. Render both nodes once with `print/` (not done).
4. After acceptance, apply the texts above.
5. For (M): debug `scratch/bk-urns-margin/frames.py` and test (T1), first at `rho = 1/3`.
