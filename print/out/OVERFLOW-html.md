# Displays wider than the measure, HTML build

Written by print/build.mjs (2026-12-09T10:50Z) after `bin/roofs-pdf --all`. The rule is in
`design/specimens/OVERFLOW.md`: a display wider than its measure extends into the outer margin; one wider still is
set smaller, to no less than 85 %, and reported (a report line, not a warning); one that would need less fails the build.
Widths in pt past the measure.

| document | page | display | how | past the measure (pt) | formula |
|---|---|---|---|---|---|
| dictionary | 9 | `no. 0` | extended 54 pt into the outer margin | 54 | `T_N(f)=D_N\int f(P)\,P^{\otimes N}\,\dd\nu(P),\qquad
p_\Gamma(P)=D_N\Tr(\Gamma P^{\otimes …` |
| dictionary | 9 | `no. 1` | extended 52.7 pt into the outer margin | 52.7 | `\begin{align*}
L_N^{\rm pol}(f;\rho)&=\min_{\Gamma^{(1)}=\rho}\Tr(H_N\Gamma), &
L_N^{T}(f;…` |
| overview | 4 | `no. 5` | extended 2.3 pt into the outer margin | 2.3 | `W=F'(s)\,X+\big(F(s)-sF'(s)\big)I_V,\qquad F'(s)=\exb,\quad F(s)-sF'(s)=\excnought` |
| overview | 6 | `no. 7` | extended 16.7 pt into the outer margin | 16.7 | `\roof_f(\rho)=\min\big\{\Tr(H_N\Gamma):\ \Gamma=\Gamma_N[\mu],\ \Gamma^{(1)}=\rho\big\},
 …` |

| document | pages | displays extended | displays reduced |
|---|---|---|---|
| dictionary | 17 | 2 | 0 |
| nodes | failed | 0 | 0 |
| summary | 5 | 0 | 0 |
| plan | 13 | 0 | 0 |
| overview | 14 | 2 | 0 |
| rebit-summary | 4 | 0 | 0 |
