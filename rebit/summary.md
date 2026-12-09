---
title: "Convex roofs on a circle"
subtitle: "The whole project on one rebit, in four pictures"
pagetitle: "Roofs on a circle"
docnumber: "CR 8"
date: "2026-12-09 (v1, wave 4, first showing)"
---

A *rebit* is a qubit with real amplitudes: its states fill a disc, its pure states form the rim,
and every question about convex roofs can be drawn. Each picture below is drawn from computed data
in `runs/rebit/`. Statements that have passed an independent review are marked **accepted**; every
other one is *not yet reviewed*.

![The roof of $\cos3\theta$, seen from below. Black: the curve $(\cos\theta,\sin\theta,\cos3\theta)$. Shaded: its lower convex hull, the roof, a flat triangle at height $-1$ and three ruled pieces. Grey: a plane under the curve, touching the roof along the chord $z=0.7$. Right: the same roof seen from above, as a cut of the disc of states (`runs/rebit/core/pictures/c3.json`).](figures/roof-hull.svg){#fig-hull}

## The question {.unnumbered #sec-question}

A rebit state $\rho=(I+zZ+xX)/2$ is one complex number, its *Bloch number* $m=z+ix$, drawn
in the complex plane, $z$ to the right and $x$ up. The pure states
$P(\theta)=(I+\cos\theta\,Z+\sin\theta\,X)/2$ sit on the rim at $m=e^{i\theta}$. A way of preparing
$\rho$, an *ensemble*, is a probability measure $\mu$ on the circle with average point
$\int e^{i\theta}d\mu=m$. Give each pure state a cost $f(\theta)$; the *convex roof* is the cheapest preparation:
$$
R_f(m)=\min\Bigl\{\textstyle\int f\,d\mu \;:\; \int e^{i\theta}\,d\mu=m\Bigr\}.
$$

## The roof is the lower hull of a curve {.unnumbered #sec-hull}

Lift the rim to the height of the cost: the points $(\cos\theta,\sin\theta,f(\theta))$ form a closed
curve (@fig-hull). An ensemble puts weights on points of the curve; their average lies in the
convex hull of the curve, above the state it prepares, at the height of its average cost. So **the
roof is the lower surface of the convex hull of the curve**, like a soap film on a bent wire ring
seen from below. In general form this is [rf-duality]{.node}, **accepted**; on the circle it is
[rb-shape]{.node}, not yet reviewed.


## The disc is cut into chords and flat polygons {.unnumbered #sec-tiling}

A lower hull is ruled: each point of the roof lies on a straight segment between two points of the
curve, or on a flat face spanned by several. Seen from above, the disc is cut into **chords and
flat polygons with corners on the circle** (@fig-tiling). The cut answers "how should I prepare
$\rho$?": find the piece containing $m$, and mix its ends or corners with the weights that average
to $m$. For a cost of degree $k$ in $\cos\theta$ and $\sin\theta$ a flat face has at most $k$
corners ([rb-shape]{.node}, not yet reviewed).

![How the roof cuts the disc, for five costs. A thin line is a chord along which the roof is straight; a state on it is best prepared from the chord's two ends. A polygon is a flat piece of the roof; a state inside is best prepared from its corners (dots). $\cos^2\theta$: chords $z=\text{const}$. The entropy cost: chords $x=\text{const}$. Last panel: the key.](figures/tilings.svg){#fig-tiling}

The costs $\cos3\theta$ and $\cos4\theta$ reach their least value $-1$ at three and four points,
and the roof is $-1$ on the whole triangle or square they span.

## One small semidefinite programme computes it {.unnumbered #sec-sdp}

For a cost of degree $k$, $f(\theta)=\sum_{|\ell|\le k}\hat f_\ell e^{i\ell\theta}$, the average cost
is $\sum_\ell\hat f_\ell c_\ell$ with $c_\ell=\int e^{i\ell\theta}\,d\mu$: only the first $k$
coefficients of the ensemble matter. Which lists $(1,c_1,\dots,c_k)$ come from an ensemble? For any
complex $v_0,\dots,v_k$,
$$
\int \Bigl|\sum_{j} v_j e^{ij\theta}\Bigr|^2 d\mu = v^*\,\mathbb T_k(c)\,v \ge 0,
\qquad [\mathbb T_k(c)]_{jl}=c_{l-j},
$$
so the $(k+1)\times(k+1)$ matrix $\mathbb T_k(c)$, constant along its diagonals, is positive
semidefinite; a classical theorem (Carathéodory–Toeplitz) says this is also enough. Hence the roof
is **one semidefinite programme of size $k+1$**, exact: minimise $\sum_\ell\hat f_\ell c_\ell$ over
$c_1=m$ and $\mathbb T_k(c)\succeq0$. For $f=\cos^2\theta$ the condition is
$|c_2-m^2|\le1-|m|^2$, and the answer $c_2=m^2-(1-|m|^2)$ gives $R_f=z^2$, constant along each chord
$z=\text{const}$ (this example: not yet reviewed).

![Why the ensemble is optimal. Left: the state $m=0.35+0.2i$ (ring) in a flat triangle of the quartic's roof, and its cheapest ensemble, three pure states (weights printed). Blue: the gap $t$ between the cost and the best plane, drawn around the circle at height $\propto t$, touching it at the atoms. Right: $t=|q|^2$ against $\theta$.](figures/ensemble-dual.svg){#fig-dual}

The dual gives the atoms. A plane $y(u)=a+\operatorname{Re}(\bar b\,u)$ over the disc is the
expectation of the observable $W=aI+(\operatorname{Re}b)Z+(\operatorname{Im}b)X$. Shifted by
$e=\min(f-y)$ it touches the curve from below, so no ensemble of $\rho$ costs less than $y(m)+e$;
the roof is the best such bound. The gap $t=f-y-e\ge0$ is a trigonometric polynomial, hence
(Fejér–Riesz, classical) a square $|q(e^{i\theta})|^2$ with $q$ a polynomial of degree $k$. **The gap is zero exactly at the zeros of $q$, and the cheapest ensembles live there**
(@fig-dual). So, unless the cost is affine, every optimal ensemble has at most $k$ atoms and none
has a density; the atoms are roots of a kernel polynomial of the optimal matrix,
$\mathbb T_k(c^*)\,q=0$. This is [rb-toeplitz]{.node}, **accepted**. The two theorems and the atoms
from a kernel are classical moment theory; the roof reading adds what they mean for preparing a
quantum state, and the geometry of @fig-tiling.

## The entropy cost gives the entanglement of formation {.unnumbered #sec-formation}

The entropy of measuring $Z$, $f(\theta)=h_2\bigl((1+\cos\theta)/2\bigr)$ with $h_2$ the binary
entropy, is also the entanglement of $\cos(\theta/2)|00\rangle+\sin(\theta/2)|11\rangle$. So its roof
is the entanglement of formation of the real two-qubit states on span$\{|00\rangle,|11\rangle\}$,
and it is closed (@fig-entropy):
$$
R_f(m)=F(|x|),\qquad F(s)=h_2\Bigl(\tfrac{1+\sqrt{1-s^2}}{2}\Bigr).
$$
As $\theta$ and $\pi-\theta$ cost the same, $f=F(|\sin\theta|)$ with $F$ convex and increasing; so
$F(|x|)$ is convex, equals $f$ on the rim, bounds every ensemble from below (Jensen), and the ends
of the chord $x=\text{const}$ through $m$ attain it. Complex ensembles do no better. This is [rb-closed]{.node} and [rb-formation]{.node}, not yet reviewed; formation as a
function of the concurrence is [rf-flat]{.node}, **accepted**.

![The entropy cost $h_2((1+\cos\theta)/2)$: its roof depends on $x$ alone. Left: the disc cut into level chords $x=\text{const}$; each joins $\theta$ and $\pi-\theta$, which cost the same, and all states on one chord have the same roof. Right: the roof $F(|x|)$ against $x$.](figures/entropy-roof.svg){#fig-entropy}

## What is checked and what is not {.unnumbered #sec-checked}

**Computed three ways**, by implementations that share no code, for the five costs at 577 states
each; every value is bracketed above by an actual ensemble and below by a plane under the curve.
Read from `runs/rebit/{core,astra,neon}/roof.csv` by `scratch/rebit-summary/numbers.py`, the three
agree to within $1.9\times10^{-13}$ at all 2885 states, and the bracket (column `err_est`) is at
most $3.8\times10^{-14}$; the closed forms $z^2$ and $F(|x|)$ match to $10^{-15}$ and $10^{-14}$
(`runs/rebit/core/checks.json`). Floating-point checks, not proofs. **Reviewed:** among the rebit
nodes only [rb-toeplitz]{.node}. **Not yet reviewed:** the cut of the disc ([rb-shape]{.node}), the
closed forms, the entropy section. **Not yet done:** bosons (a sketch),
the smoothed problem, certified checks, and a reading of prior work, not cited until read.
