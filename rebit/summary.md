---
title: "Convex roofs on a circle"
subtitle: "The whole project on one rebit, in five pictures"
pagetitle: "Roofs on a circle"
docnumber: "CR 8"
version: "1.2"
date: "2026-12-09 (wave 4, the revised figures)"
---

A *rebit* is a qubit with real amplitudes: its states fill a disc, its pure states form the rim,
and every question about convex roofs can be drawn. Each picture below is drawn from computed data
in `runs/rebit/`. Statements that have passed an independent review are marked **accepted**; every
other one is *not yet reviewed*.

![One state $m=0.35+0.2i$ (ring), mixed three ways; on each disc $z$ is to the right and $x$ up. Left: from two pure states (dots) on a chord through $m$. Middle: from three. Right: from a continuous spread over the circle, drawn as a comb whose length is the density. The printed numbers are weights: they add up to 1 and their weighted mean is $m$.](figures/ensembles.svg){#fig-ensembles}

## The question {.unnumbered #sec-question}

A rebit state $\rho=(I+zZ+xX)/2$ is one complex number, its *Bloch number* $m=z+ix$, drawn
in the complex plane, $z$ to the right and $x$ up. The pure states
$P(\theta)=(I+\cos\theta\,Z+\sin\theta\,X)/2$ sit on the rim at $m=e^{i\theta}$. A way of mixing
$\rho$ from pure states, an *ensemble*, is a probability measure $\mu$ on the circle with average
point $\int e^{i\theta}d\mu=m$: a few weighted points, or a spread (@fig-ensembles). Give each pure
state a cost $f(\theta)$; the *convex roof* is the cheapest way of mixing:
$$
R_f(m)=\min\Bigl\{\textstyle\int f\,d\mu \;:\; \int e^{i\theta}\,d\mu=m\Bigr\}.
$$

## The roof is the lower hull of a curve {.unnumbered #sec-hull}

Lift the rim to the height of the cost: the points $(\cos\theta,\sin\theta,f(\theta))$ form a closed
curve (@fig-hull). An ensemble puts weights on points of the curve; their average lies in the
convex hull of the curve, above the state it mixes, at the height of its average cost. So **the
roof is the lower surface of the convex hull of the curve**, like film shrunk tight around a bent wire ring,
seen from below. Every point of it is held up by a plane that stays under the curve, as the grey
strip does along one chord. In general form this is [rf-duality]{.node}; on the
circle it is [rb-shape]{.node}; both **accepted**.

![The roof of $\cos3\theta$, seen from below. Left: the curve $(\cos\theta,\sin\theta,\cos3\theta)$ (black, dashed where hidden) and the roof (vermilion): three ruled pieces of straight segments (a few drawn) and a flat triangle at height $-1$ whose corners (dots) are the curve's lowest points. Grey: a strip of a plane under the curve, touching the roof along the chord $z=0.7$ (black). Right: the same roof from straight above, as a map of the disc; the arrow is the direction of the view.](figures/roof-hull.svg){#fig-hull}

## The disc is cut into chords and flat polygons {.unnumbered #sec-tiling}

A lower hull is ruled: each point of the roof lies on a straight segment between two points of the
curve, or on a flat face spanned by several. Seen from above (@fig-hull, right), the disc is cut into **chords and flat polygons with corners on the circle** (@fig-tiling). The cut
answers "how should I mix $\rho$?": find the piece containing $m$, and mix its ends or corners with
the weights that average to $m$. For a cost of degree $k$ in $\cos\theta$ and $\sin\theta$ a flat
face has at most $k$ corners ([rb-shape]{.node}, **accepted**).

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
$c_1=m$ and $\mathbb T_k(c)\succeq0$. For $f=\cos^2\theta$ it gives $R_f=z^2$, constant on each chord
$z=\text{const}$ ([rb-closed]{.node}, **accepted**).

The dual gives the atoms. A plane $y(u)=a+\operatorname{Re}(\bar b\,u)$ over the disc is the
expectation of the observable $W=aI+(\operatorname{Re}b)Z+(\operatorname{Im}b)X$. Shifted by
$e=\min(f-y)$ it touches the curve from below, so no ensemble of $\rho$ costs less than $y(m)+e$;
the roof is the best such bound.

![How five costs cut the disc (key: bottom right). Over a vermilion chord the roof is straight: a state on it is best mixed from the chord's two ends. Over an outlined polygon it is flat: a state inside is best mixed from the corners (dots). Chords $z=\text{const}$ for $\cos^2\theta$ and $x=\text{const}$ for the entropy cost; a flat triangle for $\cos3\theta$, a square for $\cos4\theta$, two triangles for the quartic. About a tenth of the chords are drawn.](figures/tilings.svg){#fig-tiling}

![The best ensemble and its certificate, for the quartic of @fig-tiling. Left: the state $m=0.35+0.2i$ (ring) in a flat triangle of the roof, mixed from the triangle's corners (small rings, weights printed). Blue: the gap $t=f-y-e$ between the cost and the supporting plane, drawn round the circle at a height proportional to $t$; it meets the circle only at the three rings. Right: $t=|q|^2$ against $\theta$, $q$ of degree 4: never negative, and zero exactly at the three atoms.](figures/ensemble-dual.svg){#fig-dual}

The gap $t=f-y-e\ge0$ is a trigonometric polynomial, hence
(Fejér–Riesz, classical) a square $|q(e^{i\theta})|^2$ with $q$ a polynomial of degree $k$.
**The gap is zero exactly at the zeros of $q$, and the cheapest ensembles live there**
(@fig-dual). So, unless the cost is affine, every optimal ensemble has at most $k$ atoms and none
has a density; the atoms are roots of a kernel polynomial of the optimal matrix,
$\mathbb T_k(c^*)\,q=0$. This is [rb-toeplitz]{.node}, **accepted**. The two theorems and the atoms
from a kernel are classical moment theory; the roof reading adds what they mean for mixing a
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
of the chord $x=\text{const}$ through $m$ attain it. Complex ensembles do no better. This is
[rb-closed]{.node} and [rb-formation]{.node}, both **accepted**; formation as a function of the
concurrence is [rf-flat]{.node}, **accepted**.

![For the entropy cost the roof depends on $x$ alone. Left: level chords $x=\text{const}$; in black, the one joining $\theta$ and $\pi-\theta$, two pure states of equal cost. Right, at the height of each chord: a bar as long as the roof on it; the bars' ends trace $F(|x|)$. Rings: five computed states, on the disc and at their roof value; the two at the same height $x$ have the same roof.](figures/entropy-roof.svg){#fig-entropy}

## What is checked and what is not {.unnumbered #sec-checked}

**Computed three ways**, by implementations that share no code: five costs, 577 states each, each
value bracketed by an actual ensemble above and a plane under the curve below. The three agree to
$1.9\times10^{-13}$, the bracket is at most $3.8\times10^{-14}$, and the closed forms $z^2$ and
$F(|x|)$ hold to $10^{-14}$ (`scratch/rebit-summary/numbers.py` on `runs/rebit/`). Floating-point
checks, not proofs. **Reviewed:** [rb-toeplitz]{.node}, [rb-shape]{.node}, [rb-bosons]{.node}, [rb-closed]{.node},
[rb-formation]{.node}, [rb-analysis]{.node}. **Not yet reviewed:** drafts [rb-setup]{.node},
[rb-real]{.node}, [rb-schur]{.node} (under revision), [rb-symplectic]{.node}, [rb-beyond]{.node},
[rb-table]{.node}. **Not yet done:** certified checks, a reading of prior work.
