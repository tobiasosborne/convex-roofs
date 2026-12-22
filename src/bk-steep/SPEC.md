# What has to be certified for `nodes/bk-steep.md`

Two programs that share no code each certify (A), (B), (C). This file is all they have in common. `ln` is natural. Nothing here is proved until both agree. Both agree (22 December 2026); the interval program assumes the accuracy of mpmath's `log`, `exp` and `pi` (review `reviews/bk-steep.md`, issue 1).
`m >= 2` integer, `u = 1 - q`, `S(q) = -q ln q - u ln(u/(m-1))`, `V(q,c) = q (-ln q - c)^2 + u (ln((m-1)/u) - c)^2`.

**(A)** For each `m = 2..74` there is a rational `c` with `V(q,c) <= (ln 2m)^2 / 4` for all `q` in `[0,1]`. And for all `q` in `[0.0596, 1]`, with
`a = ln(2/q)`, `b = -ln u`, `M0 = ln 150`: `q a - u b > 0` and `q a^2 + u b^2 <= M0 (q a - u b)`. (Existing: `explore/book/lipschitz_interval.py`, `lipschitz_check.py`.)

**Tie.** For `m >= 3` and `c > c0 = (1/2) ln(4(m-1)) - 1` let `q_+(c) > 1/2` be the larger root of `q u = (m-1) exp(-2c-2)`. The function
`V(q_+(c), c) - (ln m - c)^2` is increasing in `c` (derivative `2(ln m - S(q_+))`), negative at `c0`, positive at `c = ln m`. Its zero is `c*`, and `q* = q_+(c*)`.

**(B)** `S(q*) > c*` for `m = 3..46`. Equivalent and easier: at the `c` with `S(q_+(c)) = c`, `V(q_+(c),c) > (ln m - c)^2`.
Also `S(q*) < c*` for all `m >= 47` (if the uniform part in (C) gives it cheaply; else for the `m` treated one by one).

**(C)** For every integer `m >= 47`, with `q = q*`, `u = 1-q*`, `K = m-2`, and all `t` in `[0,1]`: `D(t) >= 0`, where
`alpha2 = (1-t)/m`, `beta2 = t u/(m-1)`, `g2 = t q`, `s = 2 alpha2 + g2 + beta2`, `P = (sqrt(g2 beta2) - alpha2)^2`,
`x >= y >= 0` the roots of `x + y = s`, `x y = P`; `mu = max(alpha2, beta2)`, `nu = min(alpha2, beta2)`,
`r = (pi^2/3) mu (nu/mu)^(K/2) / (K(K-1))`, and

    D(t) = - x ln x - y ln y - K [ (alpha2+beta2) ln mu + 2 nu + r ] - (1-t) ln m - t S(q*).

`D(0) = D(1) = 0` exactly. (At `t=1`: `alpha2 = 0`, `{x,y} = {q, u/(m-1)}`.) Floating point (`scratch/bk-steep/dlow.py`): the least value of `D/(t(1-t))` is approached at `t -> 1`:
0.0435 at m=47, 0.0487 at 48, 0.0998 at 60, 0.193 at 100, 0.392 at 1000, 0.458 at 10^4, 0.578 at 10^30. At m=46 the tie pair is not needed.
`q*` is 0.71199, 0.7281, 0.7553, 0.7677, 0.7935 at m = 47, 100, 1000, 10^4, 10^30 and tends to 0.7968 (`ln u = -2q`).

Hints for (C). *One m at a time* (say `47 <= m <= M1`): enclose `c*, q*` by a sign change; near `t = 1` show `D' < 0` on `[t1, 1]`, near `t = 0` show `D > 0` directly from the
`-t q ln(t q)` term, bisect in between; there is a kink at `alpha2 = beta2`. *All m > M1 at once*: use `ln m` and `1/m` as separate variables. The terms in `ln m` cancel up to
`O(ln m / m)`; enclose `(ln m)/m` in `[0, (ln M1)/M1]`, `1/m` in `[0, 1/M1]`, and let `q` range over an interval that is proved to contain `q*` for all `m > M1`
(sign of `V(q_+(c),c) - (ln m - c)^2`, divided by `ln m`, uniformly in `1/ln m`). The bound for `D` must be proportional to `1-t` near `t = 1`, so use the derivative there too.
A true but simpler lower bound for `D` is welcome in the uniform part; say which, and prove it in the header.
