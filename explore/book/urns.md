# Three observables break Jensen for bosons

Notes, 22 December 2026 (draft, being improved in place). Nothing here is an accepted node.

The guess of `bosons.md`: `sum_k <phi_k(Abar_k)>_G >= R_f(rho)`, `f = sum_k phi_k(<A_k>)`, for all convex `phi_k`.
It is **false** (`proved here`), already for two bosons on a qubit and `phi(x) = |x|`.

## Theorem 1 (counterexample)

**Statement** (`proved here`). Let `t >= 1`, `A = tX+Y, tX-Y, tX+Z, tX-Z` and `f = sum_k |<A_k>|`. Two bosons
in the state `(|+-> + |-+>)/sqrt2` have density `I/2` and `sum_k <|Abar_k|> = 4/sqrt(1+t^2)`. But `f >= 2` on every pure state.

**Proof.** `f = 2 max(t|x|,|y|) + 2 max(t|x|,|z|)`. The square of the sum of the two maxima is at least
`y^2 + z^2 + 2 t^2 x^2 >= 1`. So `f >= 2`, with equality at the poles `±y`, whose mean is `I/2`: the roof is 2.
The boson state has `Xbar = 0` and `<Ybar^2> = <Zbar^2> = 1`. Each `Abar_k` has eigenvalues `0, ±s`, `s = sqrt(1+t^2)`, so
`|Abar_k| = Abar_k^2/s`, with mean `1/s`. QED
