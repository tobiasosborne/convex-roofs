# Review of qb-bosons — round 1
Reviewer: Claude Opus 5.6 (fresh delegate, 2026-12-22)
Verdict: ACCEPT (minor issues only; replacement texts below)

**The node stays a draft whatever this verdict says.** Part of it was written today by the model that reviews it
here. A reader from another provider should start from the table that follows. I judged the node before I opened
`reviews/qb-bosons-response.md`.

## What is old, what is new, what was checked

"Checked" means that I re-derived the step. "Other route" means by an argument or code different from the node's.

| Part | Age | State after this review |
|---|---|---|
| 1(a), 1(b) | old (`qb-moments` 1–2; Eckert et al., Thm 6.2) | citations read, they say it |
| 1(c) | old (`qb-moments` 3; Tura et al. 2018, Ex. E.1) | citation to `qb-moments` read; Tura et al. (2018) not reopened |
| 1(d), first sentence | old (quantum de Finetti) | checked |
| 1(d), bound with the exact mean | follows from `bo-lastparticle-sharp`, Statement 4 | checked, including $M=N=1$ and $M=N$ |
| 2, formula, (a), (b), (c) | new in form, elementary | checked; formula also by own code |
| 3(a), 3(b) | old (`bo-lift` 1; `bo-lastparticle` with its sharpening) | checked, constants right at $r=2$ |
| 3(c) | new evaluation of the old $t(K_2)$ | checked; other route (matrix elements in spin matrices); 20 random costs |
| **3(d)** | **new, today** | **checked; other route (first-order argument below); a complete form is proposed below** |
| 4(a) | old (`rb-bosons` 5–6, `bo-gap`), turned about an axis | checked |
| 4(b), roof | old: Tóth–Pitrik, Eq. (10) at $L=2$ (minor 2) | checked |
| **4(b), $L_2$** | **new, today** | **checked by hand as a spin 1, and by own semidefinite programme at 12 random means** |
| **4(b), gap positive at every $N\ge2$** | **new, today** | **checked; other route; numerically at $N=3,4,5,6$** |
| 4(c), flat roof and the level on the axis | new in form, elementary | checked |
| **4(c), identity, bound, equality, limit** | **new, today** | **checked; identity by computer algebra; bound at 25 random points of the cone** |
| 5(a) | old | checked against `bo-lastparticle`, both displays |
| **5(b), $e_2$ (step 5)** | value old (a check in `bo-lastparticle-sharp`), **proof new, today** | **checked; other route (own rounding), $N=2,4,6$** |
| 5(b), the rest | new in form | checked, same code |
| **5(c), second half (step 6)** | **new, today** | **checked; own rounding, $N=2,3,4$** |
| Size of the off-axis gap, $N>2$ | numerical | five brackets recomputed |
| Limit $(1-\sqrt{1-r_\perp^2})^2$ | sketch | the exact identity above it checked; **the limit not proved by me either** |
| Suggestions S1 and S2 below | new, by this reviewer | S1 has a proof, S2 is a sketch; **nobody has reviewed them** |

## Blockers
None.

## Major issues
None.

## Minor issues and nits

1. **On the circle, Statement 4: "it" has two readings, and one is false.** The turned cost
   $Z\otimes Z+Y\otimes Y$ is exact on the diameter along $x$; the cost of (b) itself is exact along $z$. Replace
   "On the disc it is exact on the diameter along $z$ and below the roof at every other interior point, at every
   $N\ge2$; in the ball the same holds with the same diameter, now an axis of symmetry." by
   > Before the turn, the cost $n_x^2+n_y^2$ is exact on the disc along the diameter $r_x=0$ and below the roof at
   > every other interior point, at every $N\ge2$; in the ball the same holds with the same diameter, now an axis of
   > symmetry. (After the turn this diameter is $r_z=0$, the centre's value $s=0$ in Statement 7.1.)

2. **An old roof is not credited.** Tóth and Pitrik, Eq. (10), is stated for $L=1$ and $L=2$. The case $L=2$
   ("XY-like") with $h_1=X$, $h_2=Y$ is the roof $r_\perp^2$ of Statement 4(b), by the same argument (a
   decomposition that keeps both expectations fixed). Replace "Their Eq. (10) gives the minimum over mixtures of
   condensates for the other sign, $\langle h\rangle_\rho^2$." by
   > Their Eq. (10) gives the minimum over mixtures of condensates for the other sign, for one square and for a sum
   > of two: $\langle h\rangle_\rho^2$, and $\langle h_1\rangle_\rho^2+\langle h_2\rangle_\rho^2$. On the qubit
   > these are the roofs $r_z^2$ and $r_\perp^2$ of Statement 4(a) and (b); the levels are not there.

   In the next paragraph, replace "the three costs of Statement 4, including the two-boson formula, the flat cone
   of $n_z^3$ and its gap" by
   > the levels in Statement 4(b) and (c), including the two-boson formula, and the flat cone of $n_z^3$ with its gap

3. **The matrix element in 3(d) is not itself new.** It is the double excitation of `bo-twobody`, Statement 2, at
   one ray. Replace "and the exactness condition of Statement 3(d);" by
   > and the exactness condition of Statement 3(d), which says that the double excitation of [bo-twobody]{.node},
   > Statement 2, vanishes at every contact;

4. **"Contact" is used in the proof of 3(d) without a definition in the node.** In step 5, replace "An exact level
   makes $C$ a multiple of the identity on the plane orthogonal to each contact." by
   > An exact level makes $C$ a multiple of the identity on the plane orthogonal to each contact, that is to each
   > point in the support of a cheapest law.

5. **Section 5 never says what the rounding does.** Put this sentence before Statement 5:
   > *Last-particle rounding* measures $N-1$ of the bosons with the condensate measurement, which reports a random
   > ray (the *measured ray*). It then draws a pure state from what is left in the last boson (the *reported ray*).
   > A *pure split* writes the state as a mixture of vectors first; the law $\mu$ of the reported ray may depend on it.

6. **"Squeezed state" is undefined in the sketch.** Replace "which a squeezed state should attain" by
   > which should be attained by a state whose two transverse spreads are made equal, one narrowed at the expense
   > of the other (a *squeezed* state)

7. **The caption should say that one curve cannot be told from zero.** After "The two curves for $n_x^2+n_y^2$ are
   numerical;" insert
   > the lower one falls to $0.0022$ at $N=48$, which this scale does not separate from zero;

8. **"Largest across the equator"** (last section) can be read as "on the rim", where the gap is zero. Replace by
   > largest on the equatorial disc $r_z=0$

9. **The lateral surface of the cone is left open only in the response file.** After Statement 4's proof add
   > On the lateral surface $r_\perp=(1+r_z)/\sqrt3$ the bound @eq-qbb-cone holds, and the limit of $N(R_f-L_N)$ is
   > not settled here.

## The two standards

**Elementary.** Apart from minors 4–6 everything is defined on the spot or in the dictionary.

**From the Book.** Statement 3(d) is true and stops one step early. Here is the complete answer.

**S1. Where a quadratic level is exact (replaces the last sentence of 3(d); proof by this reviewer, unreviewed).**
> Let $\lambda_1\ge\lambda_2\ge\lambda_3$ be the eigenvalues of $C$, not all equal, with orthonormal eigenvectors
> $\mathbf e_1,\mathbf e_2,\mathbf e_3$, and put $\alpha^2=(\lambda_1-\lambda_2)/(\lambda_1-\lambda_3)$. At an
> interior $\mathbf r$ the level equals the roof at one $N\ge2$ exactly when it does at every $N\ge2$, and exactly
> when $\mathbf r\cdot\mathbf e_1=\pm\alpha$ and $\mathbf r\cdot\mathbf e_2=0$. These are two parallel chords,
> one diameter if $\lambda_1=\lambda_2$, and no interior point if $\lambda_2=\lambda_3$.

*Proof.* Write $x_i=\mathbf n\cdot\mathbf e_i$. An affine term changes neither side, and without it
$f=\lambda_3+(\lambda_1-\lambda_3)\,[x_1^2+(1-\alpha^2)x_2^2]$ on the sphere. The bracket is convex, so the chord
through $\mathbf r$ parallel to $\mathbf e_3$ is a cheapest law; both its ends have positive weight.
*Necessity:* by step 6 of Statement 3 the points allowed by 3(d) are $x_1=\pm\alpha$, $x_2=0$,
$x_3=\pm\sqrt{1-\alpha^2}$. The two ends share the $x_1$ and $x_2$ of $\mathbf r$. If $\alpha=1$ they would need
$|\mathbf r\cdot\mathbf e_1|=1$, which is not interior. *Sufficiency:* turn $\mathbf e_1$ to $z$ and $\mathbf e_2$
to $y$. The bracket becomes the tuned square $Z\otimes Z+(1-s^2)Y\otimes Y$ with $s=\pm\alpha$. In `rb-bosons`,
Statement 7.1, step 1, it is a one-body field plus a positive operator, so every state with $r_z=s$ costs at least
$s^2$. The chord attains it when $r_y=0$. ∎

At $C=\operatorname{diag}(1,1,0)$ this is Statement 4(b), at $C=\operatorname{diag}(0,0,1)$ it says that $n_z^2$ is
exact at no interior point, and it makes 7.1 of `rb-bosons` the general case. Own check: three random $C$ at
$N=2,3,5$, gap below $10^{-7}$ on the chords and at least $2\times10^{-3}$ at the five other points tried for each;
one diagonal $C$ up to $N=32$.

**A shorter proof of 3(d), without a witness.** At a contact $z$ add to the condensate a small multiple
$\epsilon$ of the state with two bosons in $z^\perp$. If $\langle z^\perp z^\perp|K_2|zz\rangle\ne0$, the energy
falls at first order in $\epsilon$ for the right phase. The one-body density changes only at second order, since one
one-body operator cannot move two bosons. (If the law has no atom at $z$, do this
to all its rays near $z$, with the same phase rule.) As $\mathbf r$ is interior, a weight $O(\epsilon^2)$ of another
state restores the mean, so the level is strictly below the roof. This was my independent route to 3(d) and to the gap in
4(b). The node may prefer it, since it says physically what the last section says in words.

**S2. The lateral surface of the cone (sketch, by this reviewer).** I expect the same limit $\frac34(1+r_z)$ at
every mixed point of the lateral surface, but approached only like $N^{-1/3}$: spreading a condensate along the
latitude shortens its transverse mean, and moving the latitude slightly pays for it at second order. Numerically, at
$r_z=-0.2$, $N(R_f-L_N)$ is $0.488, 0.482, 0.490, 0.503, 0.518, 0.531, 0.544$ for $N=16,32,\dots,1024$, against
$0.6$; the distance from $0.6$ shrinks by a factor of about $0.82$ per doubling at the end ($2^{-1/3}\approx0.79$).

## Checked

Own code, nothing imported from `src/` or `test/`, in `scratch/review-qb-bosons/`; commands in the headers.
All of it is numerical unless called exact.

- **Ten level brackets** (`levels_own.py`; field dual at all ten, primal programme for the seven with $N\le16$).
  Agreement with `levels.json` to about $10^{-8}$ or better at the lower ends:

  | Cost | $\mathbf r$ | $N$ | own dual | file, lower | file, upper |
  |---|---|---:|---:|---:|---:|
  | $n_z^2$ | $(0.3,0.4,0.2)$ | 2 | −0.600000000 | −0.600000000 | −0.600000000 |
  | $n_z^2$ | $(0.6,0,0)$ | 16 | −0.063475572 | −0.063475572 | −0.063475571 |
  | $n_x^2+n_y^2$ | $(0.6,0,0)$ | 4 | 0.302782250 | 0.302782250 | 0.302783208 |
  | $n_x^2+n_y^2$ | $(0.9,0,0)$ | 16 | 0.775946097 | 0.775946097 | 0.775946155 |
  | $n_x^2+n_y^2$ | $(0.9,0,0)$ | 48 | 0.800344867 | 0.800344867 | 0.800345408 |
  | $n_x^2+n_y^2$ | $(0.18,0.24,0.4)$ | 48 | 0.089953774 | 0.089953774 | 0.089953932 |
  | $n_x^2+n_y^2$ | $(0.3,0,0.4)$ | 8 | 0.089526084 | 0.089526084 | 0.089526087 |
  | $n_z^3$ | $(0.4,0,0)$ | 3 | −0.916515139 | −0.916515139 | −0.916515139 |
  | $n_z^3$ | $(0.3,0.3,-0.2)$ | 8 | −0.475608887 | −0.475608887 | −0.475608867 |
  | $n_z^3$ | $(0.3,0.3,-0.2)$ | 48 | −0.411648799 | −0.411648799 | −0.411648798 |

- **Statement 4(b)**: the formula for $L_2$ at 12 random means, largest difference $2.8\times10^{-8}$. At
  $r_z=0.3$ the gap is positive at $N=3,4,5,6$ for $r_\perp=0.05,0.2,0.8$; the smallest, $4.1\times10^{-7}$
  ($N=6$, $r_\perp=0.05$), is close to the solver's precision and proves nothing by itself.
- **Statement 4(c)**: identity @eq-qbb-cone-identity exact in `sympy`; gap over bound between $0.70$ and $0.95$ at
  25 random points of the cone, $3\le N\le8$; the ratio is $1$ on the axis at $N=4,8,16$. By hand: the apex, the
  base disc and its rim (pure states, gap zero). `rb-bosons`, Statement 6, step 2, gives what the limit uses.
- **Statements 2, 3(c)**: `statements.py`, `plateau.py`. The double excitation equals the eigenvalue difference at
  $N=2,3,6$ to rounding, and the one-body elements vanish.
- **Statement 5**: `statements.py`, `rounding_own.py`. Cost $1/(N+1)$ and $e_2=2N/(N^2-1)$ at $N=2,4,6$;
  $e_2=1-\int n_y^2d\mu$ for the cats at $N=2,3,4$, so the lower bound in 5(c) is an equality there. On 12 random
  pure states $e_k$ is at most $0.63$ of the sharpened bound.
- **Numbers of the text**: $e_2,e_3$ and cost at $N=3$ and $7$ ($0.6777$, $1.0165$, $0.3443$; $0.2865$, $0.4298$,
  $0.1437$); the cats at $N=4$ and $8$; the counts 279, 4, 125 and 116; the smallest off-axis gap
  $4.607\times10^{-5}$; the distances $0.021$, $0.145$, $0.057$ at $N=48$.
- **Strength of the claims**: the size of the off-axis gap at $N>2$ is called numerical, its limit a sketch, and two
  curves numerical, everywhere they occur (opening, caption, table, last section). I found no sentence that says more.
- **The sketch**: the identity for $R_f-\operatorname{Tr}(H_N\Gamma)$ is exact, and with the uncertainty relation it
  gives the stated constant. The two missing steps are named correctly.
- **Figure**: rendered and looked at. Both panels show what the caption says (minor 7 apart). The jumps at small
  $N$ are parity and rounding of the occupation, as the table has them.
- **Agreement**: `qb-moments` 1–4, `bo-gap`, `bo-twobody` 1–2, `bo-lift` 1–3, `bo-lastparticle` and its
  sharpening, `rb-bosons` 1–3, 5–6, 7.1, 8 say what the node takes from them. The node uses only rotations of
  the ball, so nothing in it touches `qb-symmetry`; I read only the statement titles there.
- **References opened**: Eckert et al., Thm 6.2; Tura et al. (2012), Thm 1; Tóth–Pitrik, Eqs. (5), (6), (10),
  (S74), (S75); Benavides-Riveros et al., (B9)–(B11); Lieb–Solovej (2012), Eq. (2); Chiribella, Thm 3, Eq. (13);
  Tóth–Moroder–Gühne, Eq. (10); Bohnet-Waldraff et al. (2016), Eqs. (25), (33)–(34).
- **Author's checks rerun**: 40 tests pass (22 s); `tables.py --check` finds 47 fragments, none missing.

**Not checked:** the solver code line by line; the distances $d_k$ and the level-state rows of the rounding table;
Lewin–Nam–Rougerie, Thm 2.1, beyond its heading; Bohnet-Waldraff et al. (2017); the build with `bin/roofs-pdf`.
