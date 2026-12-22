# Certificate program 2: exact integer arithmetic

Certifies (A), (B), (C) of `src/bk-steep/SPEC.md`. Commands: header of `certify.py`. Result: `runs/bk-steep/exact.json`. Tests: `test/bk-steep/test_exact.py`.

| File | Content |
|---|---|
| `enclose.py` | intervals with integer ends in units 2^-80, outward rounding; ln, exp, sqrt, pi with their error bounds (header) |
| `pairs.py` | the tie pair, (A), (B) |
| `partc.py` | (C): `D` on cells of `t`, Lemmas 3 to 6 below, the uniform argument |
| `certify.py` | runs the parts and writes the JSON |

Floating point occurs in one place that matters, `propose_c`, which proposes the rational `c` of (A). A comparison that the intervals do not decide counts as not certified.

What the computer checks and what is done by hand:

- `47 <= m <= 400`: `D > 0` on `[1/m, 99/100]` by bisection, straight from the formula of the SPEC (by hand: only Lemma 1). The two ends use Lemma 5 on `(0, 1/m]` and Lemma 3 on `[99/100, 1)`.
- `m >= 401`: Lemmas 3, 4, 5, 6 for all `m` at once. The computer evaluates a few explicit expressions for `q` in 100 pieces of `[0.7456, 0.797]`.
- The uniform argument already goes through from `m = 67` on (`uniform_overlap` in the JSON). For `67 <= m <= 400` there are thus two certificates.

The steps below are the hand part. They are a draft until reviewed.

Notation: `u = 1-q`, `w = 1-t`, `l = ln m`, `om = ln(1-1/m) <= 0`, `h = -q ln q - u ln u`, `b = u/(m-1)`.
`alpha = alpha2 = w/m`, `beta = beta2 = t b`, `g = g2 = t q`, `K = m-2`.

## 1. The tie

`q u = (m-1) exp(-2c-2)` with `q > 1/2` is the same as `c = c(q) = (1/2) ln((m-1)/(q u)) - 1`, which increases from `c0` as `q` goes from `1/2` to `1`. So `q` is the parameter, and no root has to be taken.
Let `L = ln((m-1) q/u)`, `d = L/2`.

(1) `-ln q - c = 1 - d` and `ln((m-1)/u) - c = 1 + d`. Their half sum is `1` by the choice of `c`, and their half difference is `d`.

(2) `F(q) = V(q, c(q)) - (l - c(q))^2` is increasing on `(1/2, 1)`. Proof. `dV/dc = -2(S - c)`. By (1), `dV/dq = (1-d)^2 - 2(1-d) - (1+d)^2 + 2(1+d) = -4d + 4d = 0`. So `dF/dc = -2(S-c) + 2(l-c) = 2(l - S(q))`, and `S(q) < l` for `q != 1/m`.

Hence rationals `a < b` in `[1/2, 1)` with `F(a) < 0 < F(b)` prove `a < q* < b` and `c(a) < c* < c(b)`. (`tie`)

(3) `S(q) > c(q)` if and only if `L (2q-1) < 2`. Proof. By (1), `S - c = q(1-d) + u(1+d) = 1 - d(2q-1)`. The left side `L(2q-1)` is increasing in `q` on `(1/2,1)` and in `m`.

(4) Closed form: `F(q) = l (om - ln u - 2q) + om (2u + ln q) + 2h - ln q ln u`.
Proof. By (1), `V = q(1-d)^2 + u(1+d)^2 = 1 + d^2 - 2d(2q-1)`. Put `e = l - c = 1 + (l - om + ln(qu))/2`. As `d = (l + om + ln q - ln u)/2`:

- `d - (e-1) = om - ln u` and `d + (e-1) = l + ln q`, so `d^2 - (e-1)^2 = (om - ln u)(l + ln q)`.
- `1 - e^2 = -(e-1)^2 - 2(e-1)`.
- `F = (om - ln u)(l + ln q) - (2q-1)(l + om + ln q - ln u) - (l - om + ln q + ln u)`.
- Coefficient of `l`: `om - ln u - 2q`. Of `om` alone: `ln q - (2q-1) + 1 = ln q + 2u`. The rest: `-ln u ln q - 2q ln q - 2u ln u`.

## 2. Part (B)

For `m <= 46` the program gives a rational `p` with `F(p) > 0` and `L(p)(2p-1) < 2`. Then `q* < p` by (2), so `L(q*)(2q*-1) < 2`, so `S(q*) > c*` by (3).
For `47 <= m <= 400` it gives `p` with both signs reversed, and `S(q*) < c*`. For `m >= 401`: Lemma 6 gives `q* > p0`, and `L(p0)(2p0-1) > 2` at `m = 401`, hence at all larger `m`.

The variance of the pair is `q u L^2` (two values with difference `L`). For `q < 1/2` its root is at most the one at `1-q`, because `|ln(m-1) + ln(q/u)| <= ln(m-1) + ln(u/q)`.
On `(1/2,1)` the derivative of `ln(sqrt(qu) L)` has the sign of `2 - L(2q-1)`, so there is one maximum, enclosed by a sign change. (`variance_max`)

## 3. Part (A)

On a cell of `q` each term of `V` has the form `x (k - ln x)^2`, with `x = q` or `x = u`. It is at most `x_max` times the largest square on the cell.
Where `k - ln x >= 2` it is increasing in `x` (derivative `y(y-2)`, `y = k - ln x`) and its value at `x_max` is taken; this covers `x -> 0`.
Second inequality: `a = ln(2/q)` is decreasing. `u b` and `u b^2` with `b = -ln u` are bounded by `u_max` times the largest `b`, `b^2`. In the cell with `u = 0` they are increasing in `u` once `b >= 2`, and the value at `u_max` is taken.

## 4. The roots x and y

**Lemma 1.** For `0 <= t <= 1`, `x` and `y` are the eigenvalues of `M^2` with `M = [[sqrt g, sqrt alpha], [sqrt alpha, sqrt beta]]`. So `sqrt x = (sqrt g + sqrt beta + sqrt(4 alpha + (sqrt g - sqrt beta)^2))/2`. Moreover `s + K(alpha+beta) = 1`.

Proof. `tr M^2 = g + 2 alpha + beta = s` and `det M^2 = (sqrt(g beta) - alpha)^2 = P`. The eigenvalue of `M` of largest modulus is the one with the plus sign, as `tr M >= 0`. Its discriminant is `(tr M)^2 - 4 det M = (sqrt g - sqrt beta)^2 + 4 alpha`.
Last claim: `2 alpha + g + beta + (m-2)(alpha + beta) = m alpha + g + (m-1) beta = w + tq + tu = 1`.

In the program `(sqrt g - sqrt beta)^2 = t (sqrt q - sqrt b)^2`, so the inner root has an argument affine in `t`, and `y = P/x`.

**Lemma 2.** Let `0 < t < 1`, `b < q`, `kappa = 1/(1 - sqrt(b/q))`, and (K): `2 kappa/m <= q`. Put `xi = x - g`, `X = tq + 2 kappa w/m`. Then

- (a) `x >= g + alpha` and `y <= alpha + beta`;
- (b) `0 <= xi <= 2 kappa alpha`, that is `x <= X`;
- (c) `x <= X <= q`, and `xi <= x <= 1`;
- (d) if `alpha <= 2 beta` then `y <= beta`.

Proof. (a) The diagonal entries of `M^2` are `g + alpha` and `alpha + beta`; they lie between its eigenvalues.
(b) `x^2 - s x + P = 0` reads `(x-g)(x-beta) = alpha (2x + 2 sqrt(g beta) - alpha)`. (Expand: `x^2 - (g+beta)x + g beta = 2 alpha x + 2 alpha sqrt(g beta) - alpha^2`.) By (a) `x >= g > beta`. So
`xi <= 2 alpha (x + sqrt(x beta))/(x - beta) = 2 alpha/(1 - sqrt(beta/x)) <= 2 alpha/(1 - sqrt(beta/g))`, and `beta/g = b/q`.
(c) `X = tq + w (2 kappa/m) <= tq + wq = q`. And `xi = x - g <= x <= q < 1`.
(d) `y - beta = 2 alpha - xi`. By the identity in (b) this is `alpha [2(x-beta) - 2x - 2 sqrt(g beta) + alpha]/(x-beta) = alpha (alpha - 2 beta - 2 sqrt(g beta))/(x-beta) <= 0`.

**The term r.** `K r = (pi^2/3) mu (nu/mu)^(K/2)/(K-1)`. As `K >= 2` and `nu <= mu`, `K r <= (pi^2/3) nu/(m-3)`.

## 5. Three lower bounds for D

**Lemma 3 (t near 1).** Assume (K), `0 < t < 1`, `alpha <= beta`, and `J := 1 + ln q + l + om - ln u + w > 0`. Then `D(t) >= w T` with

    T = -ln u - 1 + om + 4/m - (pi^2/3)/(m(m-3)) - (2 kappa/m) J.

Proof. Here `mu = beta`, `nu = alpha`. Let `A = ln((m-1)/u) = l + om - ln u`, so `ln beta = ln t - A`.

1. By Lemma 1, `-K(alpha+beta) ln beta = (1-s)(A - ln t)`.
2. `S = -q ln q + u A`.
3. `-y ln y = -y ln(y/beta) + y A - y ln t`.
4. The coefficient of `A` is `(1-s) - tu + y`. With `1 - s = w + tu - 2 alpha - beta` and `y = 2 alpha + g + beta - x` it equals `w - xi`. The coefficient of `-ln t` is `1 - s + y = 1 - x`.
5. `-w l + w A = w (om - ln u)`, and `t q ln q = g ln g - g ln t`. Altogether, exactly,
   `D = -(x ln x - g ln g) - xi A - (1-xi) ln t - y ln(y/beta) - 2K alpha - K r + w (om - ln u)`.
6. `x ln x - g ln g <= xi (1 + ln x) <= xi (1 + ln q)`: the derivative `1 + ln z` is increasing, `xi >= 0`, and `x <= q`.
7. `-(1-xi) ln t >= (1-xi) w`, as `xi <= 1` and `-ln t >= 1-t`.
8. `-y ln(y/beta) >= 0` by Lemma 2(d).
9. `2K alpha = w (2 - 4/m)`, and `K r <= (pi^2/3) w/(m(m-3))`.
10. The terms with `xi` add up to `-xi (1 + ln q + A + w) = -xi J >= -(2 kappa w/m) J`.

The sum is `w (om - ln u + 1 - 2 + 4/m - (pi^2/3)/(m(m-3)) - (2 kappa/m) J)`.

As `alpha/beta` decreases in `t`, the condition `alpha <= beta` holds from `t_k = 1/(1 + u m/(m-1))` on. There `w <= m beta <= u m/(m-1)`, which is the default range of `w` in `lemma_tail`. `J > 0` is checked at `w = 0` and the smallest `m`; it is increasing in both.

**Exact form for alpha >= beta.** Now `mu = alpha`, `nu = beta`, and `-(1-s) ln alpha = l - ln w + s ln alpha`. With `l - w l = t l` and `s = x + y`,

(5) `D = -x ln(x/alpha) - y ln(y/alpha) + t (l - S) - ln w - 2K beta - K r`.

Here `l - S = q l - h - u om >= q l - h`. And `K r <= (pi^2/3) beta/(m-3) = t u eta`, with `eta = (pi^2/3)/((m-1)(m-3))`.

**Lemma 4 (middle).** Assume (K), `0 < t < 1`, `beta <= alpha`. For every `w1` in `(0,1]`, `D(t) >= E(t)` with

    E(t) = -X ln X + u (1 - ln w1 - w/w1) - (q - 2 kappa/m) w ln w - t (h + u (2 + eta)) - 2 kappa w l/m,

and `E` is concave in `t` on `[0,1)`.

Proof.

1. `y ln(y/alpha) <= 2 beta`. This is clear if `y <= alpha`. Otherwise `ln(y/alpha) <= y/alpha - 1 <= beta/alpha` and `y <= alpha + beta <= 2 alpha`.
2. `2 beta + 2K beta = 2(m-1) beta = 2tu`.
3. `z ln(z/alpha)` is increasing for `z >= alpha`, and `alpha <= x <= X`. So `x ln(x/alpha) <= X ln(X/alpha) = X (ln X + l - ln w)`.
4. By (5), `D >= -X ln X - X l + tq l - (1 - X) ln w - t h - 2tu - t u eta`, and `tq l - X l = -2 kappa w l/m`.
5. `1 - X = u + w (q - 2 kappa/m)`, both parts `>= 0`. In the part with `u` use the tangent of `-ln` at `w1`: `-ln w >= -ln w1 + (w1 - w)/w1`. This gives `E`.
6. `X` and `w` are affine in `t`; `-z ln z` is concave; `q - 2 kappa/m >= 0`; the other terms are affine.

So on an interval where `beta <= alpha`, `D >= 0` follows from `E >= 0` at its two ends. `E` is also a legitimate function beyond `t_k`, so the right end may be `1/(1+u) >= t_k`.

At `t = C/m`, with `w1 = 1`, `w = 1 - C/m` and `Y = m X = C q + 2 kappa w`, using `-m ln w >= C`:

(6) `m E(C/m) >= C q l - Y ln Y + C (u + (q - 2 kappa/m) w) - C (h + u(2 + eta))`.

(`-m X ln X = -Y ln Y + Y l`, and `Y l - 2 kappa w l = C q l`.) For fixed values of the other quantities this is increasing in `l`. (`lemma_mid_low`)

**Lemma 5 (t near 0).** Let `0 < t <= C/m`, `w0 = 1 - C/m`, and `beta <= alpha` at `t = C/m`. Then `D(t) >= t Z` with

    Z = q l - h + 1 - 2(q+b) - 2 sqrt(qb) - C (q^2 + b^2)/(2 w0) - sqrt(C/w0) (sqrt q + sqrt b)^3/2 - u (2 + eta).

Proof.

1. For `z >= 0`: `z ln z <= (z-1) + (z-1)^2/2 + (1/2) max(0, 1-z)^3`. For `z >= 1` the third derivative `-1/z^2` is negative and Taylor's formula at `1` gives it. For `z = 1-v`, `0 <= v <= 1`: `z ln z = -v + sum_{k>=2} v^k/(k(k-1))`, and the terms with `k >= 3` are at most `v^3 sum_{k>=3} 1/(k(k-1)) = v^3/2`.
2. `x/alpha >= 1` by Lemma 2(a). For `v = 1 - y/alpha > 0` we have `v <= 2e`, where `e = (sqrt g + sqrt beta)/(2 sqrt alpha)`. If `e >= 1/2` this holds as `v <= 1`. If `e < 1/2`, Lemma 1 gives `sqrt(y/alpha) = |e - sqrt(1+f^2)| >= 1 - e`, with `f = (sqrt g - sqrt beta)/(2 sqrt alpha)`, so `v <= 1 - (1-e)^2 <= 2e`.
3. Put `delta = g + beta`, so `s = 2 alpha + delta`. Then `x^2 + y^2 = s^2 - 2P = 2 alpha^2 + 4 alpha delta + 4 alpha sqrt(g beta) + g^2 + beta^2`.
4. Add step 1 for `z = x/alpha` and `z = y/alpha` and multiply by `alpha`. The linear part gives `delta`. The quadratic part gives `(x^2+y^2)/(2 alpha) - s + alpha = delta + 2 sqrt(g beta) + (g^2+beta^2)/(2 alpha)`. The cubic part is at most `4 alpha e^3 = (sqrt g + sqrt beta)^3/(2 sqrt alpha)`. So
   `x ln(x/alpha) + y ln(y/alpha) <= 2 delta + 2 sqrt(g beta) + (g^2+beta^2)/(2 alpha) + (sqrt g + sqrt beta)^3/(2 sqrt alpha)`.
5. Divide by `t`. `delta/t = q+b`; `sqrt(g beta)/t = sqrt(qb)`; `(g^2+beta^2)/(2 alpha t) = (t m/w)(q^2+b^2)/2`; the last term is `sqrt(t m/w) (sqrt q + sqrt b)^3/2`. And `t m/w <= C/w0`.
6. Insert in (5) with `-ln w >= t` and `2K beta <= 2 t u`.

`Z` is increasing in `l` when the other quantities are fixed.

## 6. All m >= M at once

**Lemma 6 (range of q\*).** Let `G(q) = 2h - ln q ln u`, `A(q) = -ln u - 2q`, and `1/2 < p0 < p1 < 1`.

- If `A(p0) < 0`, `2(1-p0) + ln p0 > 0` and `A(p0) ln M + G(p0) < 0`, then `q* > p0` for all `m >= M`.
- If `A(p1) > 0` and `G(p1) - (ln M/M + 2(1-p1)/M)/(1 - 1/M) > 0`, then `q* < p1` for all `m >= M` (`M >= 3`).

Proof. By (4), `F = l A + l om + om (2u + ln q) + G`.
First claim: `om <= 0`, so `F(p0) <= l A(p0) + G(p0) <= A(p0) ln M + G(p0) < 0`.
Second claim: `om ln q >= 0`, and `-om <= 1/(m-1) = (1/m)/(1 - 1/m)`. So `F(p1) >= G(p1) - (l + 2u)/(m-1)`. Here `l/m` and `1/m` are decreasing in `m >= 3`.
Then use (2).

The program finds `p0 = 0.7456` for `M = 401` and uses `p1 = 0.797`.

**Conclusion.** Let `M = 401`. The interval `[p0, p1]` is cut into 100 pieces. On each piece `q` is an interval, `1/m` lies in `[0, 1/M]`, `(ln m)/m` in `[0, (ln M)/M]`, and all other quantities (`b`, `eta`, `kappa`, `om`) are computed from these.
Where a bare `ln m` occurs (`Z`, (6), and the sign of `J`) the expression is increasing in it, and `ln M` is inserted. In `T` it occurs only as `(ln m)/m`. (K), `b < q`, `J > 0` and `beta <= alpha` at `C/m` are checked on each piece. Certified positive, with `C = 2`:

| Range of `t` | Expression | Least certified value, `M = 401` |
|---|---|---|
| `(0, 2/m]` | `Z`, Lemma 5 | 1.798 |
| `[2/m, 2/5]`, `w1 = 1` | (6) at `2/m`; `E(2/5)` | 4.264; 0.240 |
| `[2/5, 13/20]`, `w1 = 1/2` | `E` at both ends | 0.264; 0.164 |
| `[13/20, 1/(1+u)]`, `w1 = 1/4` | `E` at both ends | 0.162; 0.083 |
| `[t_k, 1)`, with `t_k <= 1/(1+u)` | `T`, Lemma 3 | 0.323 |

If `t_k` lies inside one of the middle pieces, Lemma 4 is used up to `t_k` only; `E` is positive there by concavity. With `D(0) = D(1) = 0` this gives `D >= 0` on `[0,1]` for all `m >= 401`. The argument does not use that `m` is an integer.

The numbers in the table are copied from `runs/bk-steep/exact.json`, `uniform`, cut to three decimals.

## 7. Limits

- The hand steps are tested numerically (`test_C_lemmas_are_lower_bounds_of_D`: 400 points in each range for four values of `m`, against `D` from the SPEC in 60-digit decimals). That is a check, not a proof.
- The uniform argument fails at `M = 60`: its range for `q*` is then too wide. These `m` are covered one by one.
- (C) needs the tie pair. At `m = 47` with `q = 0.69` in place of `0.71199`, `D < 0` near `t = 1`, and this is certified in the tests.
