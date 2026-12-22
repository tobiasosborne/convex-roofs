# Certificate program 1 (interval arithmetic)

Question: do (A), (B), (C) of `src/bk-steep/SPEC.md` hold? The commands are in the header of `certify.py`; the result is `runs/bk-steep/intervals.json`.
This is one of two programs. It shares no code with the other one, and it proves nothing until both agree and the node is reviewed.

| File | What it does |
|---|---|
| `iv_core.py` | outward rounding, `x ln x`, decimal output rounded outward |
| `iv_tie.py` | `q*`, `c*`, the sign of `S(q*) - c*`, and `pi_m` |
| `iv_a.py` | (A), ported from `explore/book/lipschitz_interval.py` |
| `iv_c.py` | (C) for one `m` |
| `iv_uniform.py` | (C) for all `m > M1` at once |
| `certify.py` | the command line, and the check that the parts cover every `m` |

**What is trusted.** Python integers; mpmath's outward rounding of `+ - * / sqrt` in `iv`; mpmath's `log` and `exp` to a relative and absolute error `2^-82`
at 90 bits (we widen by that much); steps 1 to 7 below. Floating point only proposes numbers (`c`, the root for `q*`), which are then checked.
A comparison that is not decided is a failure.

**Notation.** `m >= 3` integer, `N = m-1`, `K = m-2`, `L = ln m`, `Lam = ln N`, `lam = L - Lam`, `u = 1-q`, `R = 1-t`, `S = S(q)`,
`a = alpha2 = R/m`, `b = beta2 = t u/N`, `g = g2 = t q`, `w = sqrt(q u/N)`. A prime is `d/dt`. Always `1/2 < q < 1`.

## 1. The tie

For `q` in `(1/2,1)` put `c(q) = (1/2) ln(N/(qu)) - 1`. Since `qu` decreases, `c(q)` increases from `c0 = (1/2) ln(4N) - 1` to infinity, and `q = q_+(c(q))`.
Put `T(q) = V(q,c(q)) - (L - c(q))^2`.

*Monotone.* With `A = -ln q - c` and `B = ln(N/u) - c`, `V = q A^2 + u B^2`, so `dV/dq = A^2 - 2A - B^2 + 2B = (A-B)(A+B-2)`, and `A + B = ln(N/(qu)) - 2c = 2` at
`c = c(q)`. So `dV/dq = 0` there. Also `dV/dc = -2(qA + uB) = -2(S - c)`. Along the curve `dT/dc = -2(S-c) + 2(L-c) = 2(L-S) > 0`,
because `S <= L` with equality only at `q = 1/m <= 1/3`. So `T` is strictly increasing in `q`, and `T(q1) < 0 < T(q2)` proves `q1 < q* < q2`.

*Formula.* Let `z = (1/2) ln(q/u)` and `kappa = -1 - (1/2) ln(qu)`, so `c = Lam/2 + kappa`. Then
`A = -Lam/2 - ln q + 1 + (1/2) ln(qu) = -Lam/2 + (1 - z)` and `B = Lam/2 - ln u + 1 + (1/2) ln(qu) = Lam/2 + (1 + z)`, and `L - c = Lam/2 + lam - kappa`. Hence

    V         = Lam^2/4 + Lam [ -q(1-z) + u(1+z) ] + q(1-z)^2 + u(1+z)^2
              = Lam^2/4 + Lam [ 1 - 2q + z ]       + 1 + z^2 - 2z(2q-1),
    (L-c)^2   = Lam^2/4 + Lam (lam - kappa)        + (lam - kappa)^2 .

`1 - 2q + z + kappa = -2q + (1/2)ln q - (1/2)ln u - (1/2)ln q - (1/2)ln u = -2q - ln u`. So

    T(q) = Lam (-2q - ln u - lam) + 1 + z^2 - 2z(2q-1) - (kappa - lam)^2.                                                       (T)

*(B).* `S(q*) - c(q*)` is evaluated on the enclosure of `q*`. (The SPEC's equivalent form is right: `dS/dq = -ln(qN/u) < 0` for `q > 1/m` and `c` increases, so `S - c` decreases.)

## 2. `pi_m`

For `p = (q, u/N, ..., u/N)`, `-ln p` takes the value `-ln q` with probability `q` and `ln(N/u)` with probability `u`; the difference is `psi = ln(qN/u)`, so
`Var = q u psi^2` and `pi_m = max_q 2 sqrt(Var)`.

- `q <= 1/m`: let `v = qN/u`, which lies in `[0,1]`. Then `q = uv/N` and `Var = u^2 v ln^2(v)/N <= 4 e^-2/N` (`v ln^2 v` is largest at `v = e^-2`).
- `q > 1/m`: `psi > 0` and `(ln sqrt(Var))' = (1-2q)/(2qu) + 1/(qu psi) = [1 - (2q-1) psi/2]/(qu psi)`. It is positive for `1/m < q <= 1/2`. On `(1/2,1)`,
  `(2q-1) psi` is a product of increasing nonnegative functions that runs from 0 to infinity, so there is one maximum, at `(2q-1) psi = 2`.

The program encloses that root and checks for each `m >= 3` that the first bound is smaller. At `m = 2`, `Var(q) = Var(1-q)`, and `q >= 1/2` is enough.
Since `max_q V(q,c) >= max_q Var(q)` for every `c`, `pi_m` is also a lower limit for any constant in (A). At `m = 3`, `pi_3/ln 2 = log2(3) + 0.93344...`: the constant
`log2(3) + 0.93` fails for every `c`.

## 3. One `m` (the program `iv_c.py`)

*The pair.* `s = 2a + g + b`, `P = p^2` with `p = sqrt(gb) - a = t w - R/m`. As `s - 2p = 4a + (sqrt g - sqrt b)^2` and `s + 2p = (sqrt g + sqrt b)^2`,

    (x-y)^2 = s^2 - 4P = (sqrt g + sqrt b)^2 (4a + (sqrt g - sqrt b)^2) = t (sqrt q + sqrt(u/N))^2 (4R/m + t (sqrt q - sqrt(u/N))^2) >= 0.          (P)

*The ends, for every `q`.* `t = 0`: `b = g = 0`, `x = y = 1/m`, `nu = r = 0`, `D = (2/m) L + (K/m) L - L = 0`. `t = 1`: `a = 0`, `{x,y} = {q, b}`, `mu = b`, `nu = r = 0`, `N b = u`,
`S = -q ln q - u ln b`, `D = -q ln q - b ln b - K b ln b - S = -(N b - u) ln b = 0`.

*The derivative.* `s' = q + u/N - 2/m`, `p' = w + 1/m`, `P' = 2 p p'`. From `x' + y' = s'` and `x'y + xy' = P'`: `x' = (x s' - P')/(x-y)`, `y' = (P' - y s')/(x-y)`. So for `F = -x ln x - y ln y`

    F' = -s' - x' ln x - y' ln y = -s' - s' (x ln x - y ln y)/(x-y) + P' (ln x - ln y)/(x-y).

With `Z = (x-y)/s`, `x = (s/2)(1+Z)`, `y = (s/2)(1-Z)`: the first quotient is `ln(s/2) + h(Z)`, `h(Z) = [(1+Z)ln(1+Z) - (1-Z)ln(1-Z)]/(2Z) = 1 - sum_{k>=1} Z^(2k)/(2k(2k+1))`, decreasing;
the second is `(2/s) atanh(Z)/Z`, `atanh(Z)/Z = 1 + sum_{k>=1} Z^(2k)/(2k+1)`, increasing. For `Z < 0.001` the program uses
`Z^4/20 + Z^6/42 + ... <= Z^4/(20(1-Z^2))` and `Z^4/5 + Z^6/7 + ... <= Z^4/(5(1-Z^2))`. Where `y` may vanish it uses `y = p^2/x`, so `P'(ln x - ln y) = 4 p' p ln(x/|p|)`; `v ln(x/v)` increases in `v < x/e` and in `x`.
In the rest of `D`: `a' = -1/m`, `b' = u/N`, `(L-term - S-term)' = L - S`, and
`r' = (pi^2/3)/(K(K-1)) [ (1-K/2) rho^(K/2) mu' + (K/2) rho^(K/2-1) nu' ]` with `rho = nu/mu` in `[0,1]`.

*Why this proves (C).* `D` is continuous on `[0,1]` and has a continuous derivative except at the one point `a = b`, where the two one-sided derivatives are the values of the two formulas.
(At `t = 0`, `F` is a smooth function of `s, P` near `x = y = 1/m`; where `P = 0`, `p^2 ln p^2` is `C^1`.) So `D(t) - D(t') = int D'`. The program shows `D' > 0` on `[0,1/16]`, `D' < 0` on `[15/16,1]`,
and in between `D(centre) - radius * max|D'| > 0` cell by cell. This gives `D > 0` on `(0,1)`.

## 4. All `m > M1`: where `q*` lies

Let `m > M1`, so `N >= M1`. `0 <= lam = ln(1+1/N) <= 1/N <= 1/M1`, and `0 <= Lam lam <= (ln N)/N <= (ln M1)/M1`, because `(ln x)/x` decreases for `x > e`. Write (T) as
`T(q) = Lam sigma(q) + rho_m(q)`, `sigma(q) = -2q - ln u`, `rho_m(q) = -Lam lam + 1 + z^2 - 2z(2q-1) - (kappa - lam)^2`.

- At `q1`: `sigma(q1) < 0`, so `T(q1) <= sigma(q1) ln M1 + sup rho_m(q1)`, and the program checks that this is `< 0`.
- At `q2 = 0.797`: `sigma(q2) >= 0`, so `T(q2) >= sigma(q2) ln M1 + inf rho_m(q2)`, and the program checks that this is `> 0`.

By step 1, `q1 < q*(m) < q2` for all `m > M1`. For `M1 = 1000`, `q1 = 0.7547`. From here on only `q in [q1,q2]` is used, never the equation for `q*`.

*Also* `S(q) - c(q) = Lam (u - 1/2) - q ln q - u ln u + 1 + (1/2) ln(qu)`; as `u < 1/2` it is largest at `Lam = ln M1`, and the program checks that it is `< 0` on `[q1,q2]`.

## 5. All `m > M1`: `ln m` cancelled

Put `e = 1/m`, `l = (ln m)/m`, `zeta = m/N = 1/(1-e)`, `X = m x`, `Y = m y`. So `a = R e`, `b = t u zeta e`, `K = (1-2e)/e`, `K-1 = (1-3e)/e`, `S = -q ln q - u ln u + u L - u ln zeta`.
Let `ln mu = -L + ln mu^`, where `mu^ = m mu` and `nu^ = m nu` are `R` and `t u zeta` in the right order. Collect `L` in `D`: with `F = s L - e (X ln X + Y ln Y)` its coefficient is

    s + K(a+b) - R - t u = (K+2) a + (K+1) b + g - R - t u = m a + N b + t q - R - t u = t q.

So, exactly,

    D = t q L - e (X ln X + Y ln Y) + t (q ln q + u ln u + u ln zeta) - (1-2e) [ (R + t u zeta) ln mu^ + 2 nu^ ] - K r,                                  (D1)
    K r = (pi^2/3) mu^ rho^(K/2) e^2/(1-3e),   0 <= rho <= 1.

For `t` not small keep `x` and put `eta = Y`. Then `F = -x ln x + e eta L - e eta ln eta`, the coefficient of `L` is `e [eta - 2R - t u zeta]` (it is the one above minus `x = s - e eta`), and

    D = -x ln x - e eta ln eta + t (q ln q + u ln u + u ln zeta) + l [eta - 2R - t u zeta] - (1-2e) [ (R + t u zeta) ln mu^ + 2 nu^ ] - K r.           (D2)

Here `P = e p^^2`, `p^^ = t sqrt(q u zeta) - R sqrt e`, `eta = p^^2/x`, `s = t q + e (2R + t u zeta)`, and `x-y` is (P) with `u/N = u zeta e`, `1/m = e`. Everything in (D2) is bounded as `e, l -> 0`.

## 6. All `m > M1`: `0 < t <= t0 = 1/16`

Here `b <= (1/16)(1/2) zeta e < (15/16) e <= a`, so `mu^ = R`, `nu^ = t u zeta`. Let `theta = t m`, `E = (X ln X + Y ln Y)/theta`; note `e/t = 1/theta`. Divide (D1) by `t`:

- `u ln zeta >= 0` is dropped.
- `-(1-2e)(R + t u zeta)(ln R)/t >= (1-2e) R >= (1-2e)(1-t0)`, because `-ln R >= t`.
- `2 (1-2e) nu^/t = 2 u (1-2e)/(1-e) <= 2u`.
- `K/2 >= 1` gives `rho^(K/2) <= rho`, so `K r/t <= (pi^2/3) u zeta e^2/(1-3e) <= e`, because `u < 1/2` and `e <= 1/101`.

Hence `D/t >= q L - E + C`, `C = q ln q + u ln u + (1-2e)(1-t0) - 2u - e`. To bound `E`, let `sig = X + Y = m s = 2R + theta q + t u zeta = 2 + theta q - t (2 - u zeta)`; so `15/8 <= sig <= 2 + theta q`.

**Case `theta <= 2`.** `ln X <= X - 1` gives `X ln X + Y ln Y <= X^2 + Y^2 - sig = sig(sig-1) - 2XY`. As `sig > 1/2`, `sig(sig-1) <= (2+theta q)(1+theta q) = 2 + 3 theta q + theta^2 q^2`.
`XY = m^2 P = (theta w - R)^2 >= R^2 - 2 R theta w >= 1 - 2t - 2 theta w`. So the sum is at most `3 theta q + theta^2 q^2 + 4t + 4 theta w`, and with `t/theta = e`, `theta <= 2`

    E <= 3q + 2q^2 + 4e + 4w,     w = sqrt(q u zeta e).                                             (`near`)

**Case `theta >= 2`.** `X, Y <= sig` gives `E <= sig ln(sig)/theta <= (2 + theta q) ln(2 + theta q)/theta = q G(v)`, `v = theta q`, `G(v) = (1 + 2/v) ln(2+v)`.
`G'(v) = (v - 2 ln(2+v))/v^2`, and `v - 2 ln(2+v)` has derivative `v/(2+v) > 0`. So `G` decreases and then increases (or does only one of the two), and on an interval it is largest at an end. The ends are `theta = 2` and `theta = t0 m`:

    q G(2q) = (q+1) ln(2+2q),                                                                       (`end1`)
    q G(q t0 m) = (q + 2e/t0) (L + ln(q t0 + 2e)),
    q L - q G(q t0 m) = -q ln(q t0+2e) - (2/t0)(l + e ln(q t0+2e)) >= -q ln(q t0+2e) - 2l/t0,        (`end2`)

the last because `q t0 + 2e < 1` (checked). The program evaluates `q L - E_max + C` in the three cases with `L >= ln(M1+1)`, `0 <= e <= 1/(M1+1)`, `0 <= l <= ln(M1+1)/(M1+1)` and `q` in 16 slices of `[q1,q2]`.
All are positive: for `M1 = 1000` at least 1.62, 2.89, 1.93. So `D > 0` on `(0, 1/16]`.

## 7. All `m > M1`: `1/16 <= t <= 1`

*`1/16 <= t <= 7/8`.* (D2) is evaluated with `e in [0,1/(M1+1)]`, `sqrt e in [0,1/sqrt(M1+1)]`, `l in [0,ln(M1+1)/(M1+1)]`, `zeta = 1/(1-e)`, `q` in a slice and `t` in a cell, as independent variables. Cells are halved until the lower end is positive.
Where the order of `R` and `t u zeta` is not decided, both orders are evaluated, and both must be positive. `K >= M1 - 1` bounds `rho^(K/2)` from above by `rho^((M1-1)/2)`; its lower bound is 0.

*`7/8 <= t <= 1`.* Here `t u zeta >= R` (checked), so `mu^ = t u zeta`, `nu^ = R`. Differentiate (D2), with `x' = (x s' - e p2')/(x-y)`, `eta' = (p2' - eta s')/(x-y)`, `p2 = p^^2`, `p2' = 2 p^^ (sqrt(q u zeta) + sqrt e)`, `s' = q + e (u zeta - 2)`:

    D' = -x'(ln x + 1) - e eta'(ln eta + 1) + q ln q + u ln u + u ln zeta + l [eta' + 2 - u zeta]
         - (1-2e) [ (u zeta - 1) ln(t u zeta) + (R + t u zeta)/t - 2 ] - (K r)',
    (K r)' = (pi^2/3) e [ -((K/2-1)/(K-1)) rho^(K/2) u zeta - ((K/2)/(K-1)) rho^(K/2-1) ].

`(K/2-1)/(K-1)` lies in `[0,1/2]`; `(K/2)/(K-1)` decreases in `K` and lies in `[1/2, (M1-1)/(2(M1-2))]`. The program shows `D' < 0` on all boxes. As `D(1) = 0` for every `q` (step 3), `D > 0` on `[7/8, 1)`.

As `e, l -> 0` with `t` fixed, (D2) tends to `-ln t - (1-t)(2 + ln u)` for `t u >= 1-t`. Its derivative at `t = 1` is `1 + ln u = 1 - 2q`
(as `ln u = -2q` in the limit), so `D/(1-t)` tends to `2q - 1 = 0.5936`. The SPEC's value 0.578 at `m = 10^30` is on the way there.
This is only a check; it is not used.

## Domain and limits

`m` must be an integer in the stated range, `M1 >= 100`, `q` in `(1/2,1)`; other input raises `DomainError`. The uniform argument is certified for `M1 = 200` and up to where we tried (2000);
at `M1 = 150` it is not decided in `[1/16, 7/8]`, and at `M1 = 100` the case `theta <= 2` also fails, because its bound is too weak. This says nothing against (C) there: `m = 47..1000` are done one by one.
