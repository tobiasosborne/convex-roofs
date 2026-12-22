<!-- written by src/qubit/bosons/tables.py from levels.json and rounding.json -->

| Cost | $\mathbf r$ | $N=2$ | $N=3$ | $N=4$ | $N=8$ | $N=16$ | $N=32$ | $N=48$ | limit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $n_z^2$ | $(0,0,0)$ | 2.0000 | 1.0000 | 1.3333 | 1.1429 | 1.0667 | 1.0323 | 1.0213 | 1.0000 |
| $n_z^2$ | $(0,0,0.5)$ | 0.5000 | 0.7500 | 1.0000 | 0.8571 | 0.8000 | 0.7742 | 0.7660 | 0.7500 |
| $n_z^2$ | $(0.6,0,0)$ | 1.6000 | 1.0000 | 1.1506 | 1.0464 | 1.0156 | 1.0058 | 1.0034 | 1.0000 |
| $n_z^2$ | $(0.3,0.4,0.2)$ | 1.2800 | 1.1200 | 0.9600 | 1.0030 | 0.9600 | 0.9680 | 0.9652 | 0.9600 |
| $n_x^2+n_y^2$ | $(0,0,0.5)$ | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| $n_x^2+n_y^2$ | $(0.3,0,0)$ | 0.0879 | 0.0499 | 0.0272 | 0.0039 | 0.0024 | 0.0023 | 0.0022 | 0.0021 |
| $n_x^2+n_y^2$ | $(0.3,0,0.4)$ | 0.0835 | 0.0469 | 0.0254 | 0.0038 | 0.0024 | 0.0023 | 0.0022 | 0.0021 |
| $n_x^2+n_y^2$ | $(0.6,0,0)$ | 0.3200 | 0.2675 | 0.2289 | 0.1298 | 0.0596 | 0.0437 | 0.0423 | 0.0400 |
| $n_x^2+n_y^2$ | $(0.9,0,0)$ | 0.4918 | 0.4924 | 0.5042 | 0.5370 | 0.5449 | 0.5064 | 0.4634 | 0.3182 |
| $n_z^3$ | $(0,0,0)$ | – | 2.2500 | 1.6667 | 1.0476 | 0.8762 | 0.8086 | 0.7882 | 0.7500 |
| $n_z^3$ | $(0,0,-0.5)$ | – | 1.1250 | 0.8333 | 0.5238 | 0.4381 | 0.4043 | 0.3941 | 0.3750 |
| $n_z^3$ | $(0,0,0.5)$ | – | 1.8750 | 2.5000 | 1.5714 | 1.3143 | 1.2129 | 1.1822 | 1.1250 |
| $n_z^3$ | $(0.4,0,0)$ | – | 1.9995 | 1.3980 | 0.8993 | 0.7988 | 0.7687 | 0.7612 | 0.7500 |
| $n_z^3$ | $(0.3,0.3,-0.2)$ | – | 1.5092 | 0.9940 | 0.6049 | 0.5528 | 0.5522 | 0.5591 | 0.6000 |

All 279 brackets are **numerical**, of width at most $5.9\times10^{-6}$; 4 are wider than $10^{-6}$, all for $n_x^2+n_y^2$.
On the $z$-axis 116 of them have an exact rational value beside them, from the convex hull of Statement 4(c) and its analogue for the two quadratics, and contain it to within $10^{-9}$.
Clarabel called 125 of the optimisers `optimal_inaccurate`; the brackets do not rely on its verdict.
At the two targets of $n_x^2+n_y^2$ that differ by a turn about $z$ the ends of the brackets agree to $1.3\times10^{-7}$.
Off the axis every bracket of $n_x^2+n_y^2$ lies strictly below the roof; the smallest gap is at least 0.000046, at $\mathbf r=(0.18,0.24,0.4)$, $N=48$.
At $N=48$ the largest distance of $N(R_f-L_N)$ from the last column, over all targets of the run, is 0.021 for $n_z^2$, 0.145 for $n_x^2+n_y^2$ and 0.057 for $n_z^3$.

| State, $N$ | $e_2$ | $d_2$ | $e_3$ | $d_3$ | bound on $e_2$ | rounded cost | roof |
|---|---:|---:|---:|---:|---:|---:|---:|
| [bo-gap]{.node} minimiser, 2 | 1.3333 | 1.0000 | – | – | 2.0000 | 0.3333 | 0.0000 |
| [bo-gap]{.node} minimiser, 3 | 0.6777 | 0.3333 | 1.0165 | 0.5000 | 2.0000 | 0.3443 | 0.0000 |
| [bo-gap]{.node} minimiser, 4 | 0.5333 | 0.3333 | 0.8000 | 0.5000 | 1.7071 | 0.2000 | 0.0000 |
| [bo-gap]{.node} minimiser, 7 | 0.2865 | 0.1429 | 0.4298 | 0.2143 | 0.9755 | 0.1437 | 0.0000 |
| [bo-gap]{.node} minimiser, 8 | 0.2540 | 0.1429 | 0.3810 | 0.2143 | 0.8536 | 0.1111 | 0.0000 |
| [bo-gap]{.node} minimiser, 15 | 0.1334 | 0.0667 | 0.2001 | 0.1000 | 0.4552 | 0.0667 | 0.0000 |
| [bo-gap]{.node} minimiser, 16 | 0.1255 | 0.0667 | 0.1882 | 0.1000 | 0.4268 | 0.0588 | 0.0000 |
| level state of $n_x^2+n_y^2$ at $(0.6,0,0)$, 4 | 0.3073 | 0.1978 | 0.5916 | 0.4319 | 1.7071 | 0.5415 | 0.3600 |
| level state of $n_x^2+n_y^2$ at $(0.6,0,0)$, 8 | 0.1063 | 0.0627 | 0.1796 | 0.1116 | 0.8536 | 0.4305 | 0.3600 |
| level state of $n_x^2+n_y^2$ at $(0.6,0,0)$, 16 | 0.0282 | 0.0184 | 0.0460 | 0.0303 | 0.4268 | 0.3760 | 0.3600 |
| level state of $n_x^2+n_y^2$ at $(0.3,0,0.4)$, 4 | 0.1824 | 0.0861 | 0.3877 | 0.2549 | 1.7071 | 0.2659 | 0.0900 |
| level state of $n_x^2+n_y^2$ at $(0.3,0,0.4)$, 8 | 0.0249 | 0.0098 | 0.0415 | 0.0162 | 0.8536 | 0.1144 | 0.0900 |
| level state of $n_x^2+n_y^2$ at $(0.3,0,0.4)$, 16 | 0.0037 | 0.0033 | 0.0059 | 0.0052 | 0.4268 | 0.0908 | 0.0900 |
| level state of $n_z^3$ at $(0,0,0)$, 4 | 0.2793 | 0.0000 | 0.5997 | 0.4174 | 1.7071 | -0.1463 | -0.2500 |
| level state of $n_z^3$ at $(0,0,0)$, 8 | 0.1325 | 0.0000 | 0.2487 | 0.1317 | 0.8536 | -0.1820 | -0.2500 |
| level state of $n_z^3$ at $(0,0,0)$, 16 | 0.0646 | 0.0000 | 0.1195 | 0.0550 | 0.4268 | -0.2101 | -0.2500 |
| circular pair, split into condensates, 4 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.7071 | 0.0000 | – |
| circular pair, split into cats, 4 | 0.1832 | 0.0000 | 0.2748 | 0.0000 | 1.7071 | 0.0916 | – |
| circular pair, split into condensates, 8 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.8536 | 0.0000 | – |
| circular pair, split into cats, 8 | 0.0119 | 0.0000 | 0.0179 | 0.0000 | 0.8536 | 0.0060 | – |

integration by Gauss–Legendre nodes in the height, 96 of them, times equally spaced phases, repeated with 160; no error or cost moved by more than $6.2\times10^{-12}$
The law has mass one to $9.3\times10^{-14}$ and the prescribed mean to $7.6\times10^{-15}$ in all 28 cases.
For even $N$ up to 16 the values of $e_2$ and of the rounded cost agree with Statement 5(b) to $1.3\times10^{-14}$, and $d_2$ with $1/(N-1)$ to $1.5\times10^{-9}$.
