# Displays wider than the measure, HTML build

Written by print/build.mjs (2026-12-13T20:48Z) after `bin/roofs-pdf --all`. The rule is in
`design/specimens/OVERFLOW.md`: a display wider than its measure extends into the outer margin; one wider still is
set smaller, to no less than 85 %, and reported as a warning; one that would need less fails the build.
Widths in pt past the measure.

| document | page | display | how | past the measure (pt) | formula |
|---|---|---|---|---|---|
| dictionary | 9 | `no. 0` | extended 54 pt into the outer margin | 54 | `T_N(f)=D_N\int f(P)\,P^{\otimes N}\,\dd\nu(P),\qquad
p_\Gamma(P)=D_N\Tr(\Gamma P^{\otimes …` |
| dictionary | 9 | `no. 1` | extended 52.7 pt into the outer margin | 52.7 | `\begin{align*}
L_N^{\rm pol}(f;\rho)&=\min_{\Gamma^{(1)}=\rho}\Tr(H_N\Gamma), &
L_N^{T}(f;…` |
| nodes-fd | 3 | `fd-ensembles-eq-fd-ray` | extended 3.9 pt into the outer margin | 3.9 | `M_\mu(B)=\rho^{-1/2}\Big(\int_B P\,\dd\mu(P)\Big)\rho^{-1/2},
 \qquad \mu(B)=\Tr(\rho M_\m…` |
| nodes-fd | 3 | `fd-ensembles-s1` | extended 3.3 pt into the outer margin | 3.3 | `\bra\Psi D\otimes M(B)^{\mathsf T}\ket\Psi
 =\sum_{a,b}\sqrt{s_as_b}\,D_{ab}M(B)_{ba}
 =\T…` |
| nodes-fd | 12 | `fd-fock-eq-fdf-finite` | extended 23.6 pt into the outer margin; set at 87 % | 23.6 | `\boxed{\displaystyle\operatorname{End}(\Sym^N V)
       =\bigoplus_{\ell=0}^N\Lambda^{N-\e…` |
| nodes-fd | 13 | `fd-fock-eq-fdf-constant` | extended 23.6 pt into the outer margin; set at 87 % | 23.6 | `\int\overline{s_\ell(K)}\,s_k(L)\,\dd\nu
 =\begin{cases}
     c_\ell\Tr(K^\dagger L),&\ell…` |
| nodes-fd | 13 | `fd-fock-eq-fdf-lift-trace` | extended 23 pt into the outer margin | 23 | `\Tr_1\Lambda^j K=
 \frac{j(r+2\ell+j-1)}{(\ell+j)^2}\Lambda^{j-1}K,\qquad
 \Tr_1\Lambda K=…` |
| nodes-fd | 18 | `fd-fock-eq-fdf-unitary` | extended 20.2 pt into the outer margin | 20.2 | `\widehat{\bigoplus}_{\ell\ge0} A_\ell\ \longrightarrow\
 L^2(\nu)=\widehat{\bigoplus}_{\el…` |
| nodes-rf | 7 | `rf-duality-eq-rfd-plane` | extended 4.2 pt into the outer margin | 4.2 | `\Tr\big(B(y-\sigma)\big)+s\big(t-m(\sigma)\big)\ge0\qquad\text{for all }(y,t)\in A .` |
| nodes-rf | 7 | `no. 1` | extended 12 pt into the outer margin | 12 | `\roof_f(\rho)=\max\{\Tr(H\rho):\ H=H^\dagger\text{ on }V,\ \Tr(HP)\le f(P)
 \text{ for eve…` |
| nodes-rf | 13 | `no. 4` | extended 14.5 pt into the outer margin | 14.5 | `\roof_f(\rho)=\sup\{\Tr(H\rho):\ H=H^\dagger\text{ on }V',\ \Tr(HP)\le f(P)
 \text{ for ev…` |
| nodes-rf | 27 | `no. 23` | extended 16.3 pt into the outer margin | 16.3 | `a_{f_\delta}=\frac{1-\delta}2,\qquad w_{f_\delta}(\rho)=\lambda_{\min},\qquad
  \frac{w_{f…` |
| nodes-rf | 34 | `no. 25` | extended 54.4 pt into the outer margin; set at 95 % | 54.4 | `w^{\R}_f(m)=\max\Big\{2\operatorname{Re}\sum_{\ell=2}^k\widehat f_\ell\,(c_\ell-c'_\ell):\…` |
| nodes-rf | 49 | `no. 33` | extended 55.2 pt into the outer margin; set at 95 % | 55.2 | `W=F'(\kappa)K_c+\big(F(\kappa)-\kappa F'(\kappa)\big)I_V,\qquad
  \boxed{\EF(\rho)=\Tr(W\r…` |
| nodes-rf | 62 | `no. 41` | extended 3.5 pt into the outer margin | 3.5 | `\begin{align*}
 \frac{\FQ(\rho,A)}4-\frac{t}{N-1}\;&\le\;L_N^{\rm pol}(f;\rho)\;\le\;
 L_{…` |
| nodes-rf | 73 | `rf-fisher-p4-s4` | extended 26.7 pt into the outer margin | 26.7 | `\Tr(K_X\Gamma)=2-2q\ge2-u_*-\frac{x^2}{u_*}=\frac{1-(u_*-1)^2-x^2}{u_*}=\frac{z^2}{1+\sqrt…` |
| nodes-rf | 63 | `rf-fisher-p3-s2` | extended 13.4 pt into the outer margin | 13.4 | `\Tr((A-a)\otimes(A-a)\Gamma^{(2)})=\Tr(A\otimes A\,\Gamma^{(2)})-a^2=\Var_\rho(A)-n(\Gamma…` |
| nodes-rf | 65 | `rf-fisher-p3-s7-4` | extended 16.1 pt into the outer margin | 16.1 | `\binom N2^{-1}\bra{w\otimes w}K_2\ket{z\otimes z}= -\binom N2^{-1}\ip w{A_Vz}^2=-\binom N2…` |
| nodes-rf | 71 | `no. inline-2836` | extended 12.6 pt into the outer margin | 12.6 | `p_+p_-(y_+-y_-)^2=a_z^2+a_x^2-\FQ/4-(\Tr(\rho A)-a_0)^2=(a_z^2+a_x^2)(1-\abs m^2)` |
| nodes-al | 5 | `no. 3` | extended 56.6 pt into the outer margin; set at 92 % | 56.6 | `\boxed{\;U-m_f(h)-h\,b_*\;\le\;\roof_f(\rho)\;\le\;U\;}
  \qquad\text{hence}\qquad
  U-m_f…` |
| nodes-al | 16 | `no. 9` | extended 14.5 pt into the outer margin | 14.5 | `0\le V_G-\roof^{\R}_f(m)\le\Big(\frac{\pi}{2G}\Big)^2\big(2B+b_*\big),\qquad
  b_*=\frac{2…` |
| nodes-al | 20 | `no. 10` | extended 20.2 pt into the outer margin | 20.2 | `Z_\tau(W)=\int e^{-g_W/\tau}\,\dd\nu,\qquad p_W=\frac{e^{-g_W/\tau}}{Z_\tau(W)},\qquad
  \…` |
| nodes-al | 23 | `al-entropic-p2-s4` | extended 17 pt into the outer margin | 17 | `\Phi_\tau(W)\le\max f+(r-1)\tau\ln\frac2{\lambda_{\min}}-\frac{r\lambda_{\min}}2\,\lambda,…` |
| nodes-al | 23 | `al-entropic-p2-s4` | extended 59.8 pt into the outer margin; set at 91 % | 59.8 | `Z_\tau(W)\ge h^{2(r-1)}e^{(\lambda-sh^2-\max f)/\tau},\qquad
  \Phi_\tau(W)\le\Tr(W\rho)-\…` |
| nodes-al | 24 | `no. 17` | extended 49.5 pt into the outer margin | 49.5 | `0\ \le\ \int fp_\tau\,\dd\nu-\roof_f(\rho)\ \le\ \roof_\tau(\rho)-\roof_f(\rho)
  \ \le\ m…` |
| nodes-al | 25 | `no. 18` | extended 45.9 pt into the outer margin | 45.9 | `\roof_\tau(\rho)-\roof_f(\rho)\ \le\ 2(r-1)\tau\Big[1+\ln\frac{L}{2(r-1)\tau}\Big]
     +\…` |
| nodes-al | 28 | `no. 20` | extended 96.7 pt into the outer margin; set at 98 % | 96.7 | `\int e^{-f/\tau}\dd\nu\le\sum_{i=1}^r\int_0^1e^{-\sqrt u/\tau}\,\dd(u^{r-1})
  =r\,2(r-1)\…` |
| nodes-al | 29 | `no. 22` | extended 51.3 pt into the outer margin; set at 98 % | 51.3 | `-\tau\ln\int e^{-g_H/\tau}\dd\nu\ \le\ \roof_\tau(\rho)-\roof_f(\rho)\ \le\
  \omega_H(h)+…` |
| nodes-al | 29 | `al-entropic-p4-s2` | extended 9.7 pt into the outer margin | 9.7 | `\int f\,\dd S_h\mu^*\le\Tr(HM^*)+\omega_H(h)=(1-h^2)\roof_f(\rho)+h^2\tfrac{\Tr H}r+\omega…` |
| nodes-al | 32 | `al-entropic-p5-s2` | extended 48.9 pt into the outer margin | 48.9 | `\Big\|\int gp_\tau\dd\nu-\int_0^{2\pi}g(0,\phi)\tfrac{\dd\phi}{2\pi}\Big\|
  \le\sup_{\abs…` |
| nodes-al | 33 | `al-entropic-p5-s4` | extended 59.8 pt into the outer margin | 59.8 | `\tfrac\tau{k_j}\big(1-e^{-k_jc/\tau}\big)\le\int_{B_j}e^{-f_k/\tau}\dd\nu\le\tfrac\tau{k_j…` |
| nodes-al | 45 | `al-flow-eq-al-flow-path` | extended 38.6 pt into the outer margin; set at 92 % | 38.6 | `\boxed{\ \partial_\beta p_\beta=-p_\beta\,(f-\Pi_{p_\beta}f),\qquad
 \Pi_{p_\beta}f=y_{K'(…` |
| nodes-al | 46 | `al-flow-p2-s4` | extended 7.3 pt into the outer margin | 7.3 | `\beta\!\int fq\,\dd\nu+\int q\ln q\,\dd\nu
 =\int q\ln\frac q{p_\beta}\,\dd\nu+\Tr(K(\beta…` |
| nodes-al | 48 | `al-flow-p2-s8` | extended 48.4 pt into the outer margin | 48.4 | `b\!\int fq\,\dd\nu+\int q\ln\frac q{p_\beta}\,\dd\nu
 =\int q\ln\frac q{p_{\beta+b}}\,\dd\…` |
| nodes-al | 48 | `no. 41` | extended 55 pt into the outer margin; set at 86 % | 55 | `E(\beta)=\int fp_\beta\,\dd\nu-\roof_f(\rho),\qquad
 \mathcal G(\beta)=\int\big(g_{W_\beta…` |
| nodes-al | 48 | `no. 43` | extended 68.6 pt into the outer margin; set at 95 % | 68.6 | `B(\tau)=\frac2{\lambda_{\min}}\Big[\osc f+m_f(\lambda_{\min}/2)+2(r-1)\tau\ln\frac2{\lambd…` |
| nodes-al | 76 | `al-simplex-p10-s3` | extended 38.1 pt into the outer margin | 38.1 | `v_N\le R_f(\rho)\le v_N+\Delta_N,\qquad
\Delta_N=(4kr/N)\left(\inf_c\\|F-cI\\|+(b-a)/(2\la…` |
| nodes-al | 83 | `no. 55` | extended 54.9 pt into the outer margin; set at 96 % | 54.9 | `e(W)=\min_\sigma\lambda_{\min}\!\left(\left.\Pi_V(K(\sigma)\otimes I)\Pi_V-W\right\|_V\rig…` |
| nodes-al | 104 | `no. 58` | extended 68.6 pt into the outer margin | 68.6 | `(a_0+1)[\tbinom{a_0}{D}(a_0+1)D^3+N(h/4)]
   +D(q_D+1)^3[N(u/C_n)+O(\log(2+K))].` |
| nodes-al | 108 | `no. 60` | extended 17 pt into the outer margin | 17 | `\Pr\{\kappa(a+\sigma G)\ge t\}\le\min(1,C/(\sigma t^{1/q})),\qquad
 \mathbb E\log^+\kappa\…` |
| nodes-al | 135 | `no. 69` | extended 28.9 pt into the outer margin | 28.9 | `\lim_{t\downarrow0}\xi_{\rm miss}(t)/t^2=4p_+(1-0.1^2)=2.37799497\ldots,\qquad
p_+=(1+0.2/…` |
| nodes-al | 151 | `no. 70` | extended 55.2 pt into the outer margin; set at 96 % | 55.2 | `\begin{aligned}S(\sigma_A(\psi)) - \alpha \langle \psi, W \psi\rangle &\ge -\log_2 q_0 + \…` |
| nodes-al | 282 | `no. 77` | extended 28.9 pt into the outer margin | 28.9 | `A-g,\qquad A-\ln(1+\operatorname{tr}D^2\tau^{-1}),\qquad A-c(\eta)g\quad(-\eta\tau\preceq …` |
| nodes-al | 313 | `no. 82` | extended 59.4 pt into the outer margin; set at 85 % | 59.4 | `0\le e_p-\lambda_N\le \tfrac12\operatorname{osc}(R_k)\,\varepsilon_{k,N},\quad
\varepsilon…` |
| nodes-al | 349 | `no. 102` | extended 13.7 pt into the outer margin | 13.7 | `E_F(\rho)\ \ge\ \mathrm{tr}[(VWV^*+CV^*+VC^*)\rho]
 +\mu e-c(1-\mu)-2\sqrt{\mu b_0\,\mathr…` |
| nodes-al | 350 | `no. 103` | extended 12.9 pt into the outer margin | 12.9 | `E_F(\rho)\ge(1-t)L-C_d[\sqrt t+(\pi/2-1)t],\qquad
 C_d=2\sqrt{(\ln d)^2+4/e^2}/\ln 2.` |
| nodes-al | 8 | `al-grid-s2` | extended 22 pt into the outer margin | 22 | `\max_iy_A(P_i)\ge\max y_A-h^2\osc y_A>\max y_A-\lambda_{\rm low}(\sigma)\osc y_A\ge\Tr(A\s…` |
| nodes-al | 26 | `al-entropic-p3-s5-1` | extended 18.2 pt into the outer margin | 18.2 | `\roof_f(\rho)\le\int fp_\tau\dd\nu\le\roof_f(\rho)+m_f(h) +\kappa(h)\osc f+2(r-1)\tau\ln(1…` |
| nodes-al | 27 | `no. inline-1091` | extended 27.7 pt into the outer margin | 27.7 | `\int(f-\epsilon g)p_\tau\dd\nu\ge\roof_{f-\epsilon g}(\rho) =\int f\,\dd\mu_\epsilon-\epsi…` |
| nodes-al | 50 | `al-flow-p3-s5` | extended 89.2 pt into the outer margin, also uses 21.8 pt towards the inner margin; set at 86 % | 89.2 | `\Tr(W_\beta\rho)+e(W_\beta)\ge\roof_f(\rho)-\mathcal G(\beta)+E(\beta)\ge\roof_f(\rho)-\in…` |
| nodes-al | 152 | `no. inline-4049` | extended 27.4 pt into the outer margin | 27.4 | `\operatorname{dist}(P_u, P_{u_c}) = \min_{t \in \mathbb{C}} \\|u/\\|u\\| - t\, u_c/\\|u_c\…` |
| nodes-al | 152 | `no. inline-4057` | extended 67.6 pt into the outer margin; set at 88 % | 67.6 | `\|y_W(P_u) - y_W(P_{u_c})\| = \|\operatorname{tr}((W - c I)(P_u - P_{u_c}))\| \le \frac{w_…` |
| nodes-al | 152 | `no. inline-4058` | extended 53 pt into the outer margin | 53 | `\min_{\text{box}} g_W \ge \max(0, S(P_{u_c}) - 3\sqrt{2s}\, R) - \min(w_{\max}, y_W(P_{u_c…` |
| nodes-al | 271 | `no. inline-5319` | extended 2.8 pt into the outer margin | 2.8 | `S(P_A)\ge\sum p_j\log_2(p_j/q_j)\ge\sum p_j\log_2 t_j-\log_2\sum q_jt_j\ge\operatorname{tr…` |
| nodes-al | 296 | `al-lower-p15-s2` | extended 16.7 pt into the outer margin | 16.7 | `a(t)=\min\{1,t/(2J),\sqrt{t/(4C)}\},\qquad N(t)=r\,2^{n\max(0,\lceil\log_2(\sqrt n/a(t))\r…` |
| nodes-al | 298 | `no. inline-5910` | extended 14.6 pt into the outer margin | 14.6 | `2\sum_{ij}(-\log_2 s_i^2)\|E_{ij}\|^2-2g(c)-2\langle v,Wv\rangle -\sum_{ij}\|(J_v)_{ij}\|^…` |
| nodes-al | 333 | `no. inline-6629` | extended 23.6 pt into the outer margin | 23.6 | `\|t_X^2+a t_Y^2\|=\|(1-a)t_X^2-a t_Z^2\|\le (1-a)+(2a-1)n_X^2+a n_Y^2\le (1-a)+h(u)` |
| nodes-bo | 14 | `no. 9` | extended 69.2 pt into the outer margin; set at 96 % | 69.2 | `-1,\quad -1/3,\quad -1/3,\quad -1/5,\quad -1/5,\quad -1/7,\quad -1/7,\quad
 -1/9,\quad -1/…` |
| nodes-bo | 18 | `bo-lastparticle-s3` | extended 31.2 pt into the outer margin | 31.2 | `\norm{J_1-\Gamma^{(k)}}_1\le a_{k-1}\quad(1\le k\le N),\qquad
 \norm{A-\Gamma^{(k)}}_1\le …` |
| nodes-bo | 26 | `bo-twobody-eq-bo-twobody-gap` | extended 46.5 pt into the outer margin; set at 98 % | 46.5 | `0\le \roof_f(\rho)-L_N^{\rm pol}(f;\rho)
   \le \frac{t(K_2)}{N-1}
   \le \frac{\sqrt{r-1}…` |
| nodes-bo | 27 | `bo-twobody-s2` | extended 32.2 pt into the outer margin | 32.2 | `\left\langle \left(\frac{u+hv}{\sqrt{1+h^2}}\right)^{\!\otimes N}
              \middle\|\…` |
| nodes-bo | 28 | `bo-twobody-p2-s3` | extended 77.9 pt into the outer margin | 77.9 | `\Tr(H_N\Gamma)=\Tr\big((H_N-\dG(W)/N)\Gamma\big)+\Tr(W\rho)
 \ge\lambda_{\rm low}(H_N-\dG(…` |
| nodes-bo | 30 | `bo-twobody-p3-s3` | extended 9 pt into the outer margin | 9 | `\roof_f(\rho)-L_N^{\rm pol}(f;\rho)
 \le\Tr(K_2D)=\Tr((K_2-D_W)D)\le \varepsilon_N\\|K_2-D…` |
| nodes-bo | 33 | `no. 31` | extended 55.2 pt into the outer margin; set at 87 % | 55.2 | `\hat m_f(t)=\sup\big\{\E\,m_f(d)\ :\ d\text{ a random number in }[0,1]\text{ with }\E d^2\…` |
| nodes-bo | 34 | `bo-toeplitz-eq-bot-berezin` | extended 46.8 pt into the outer margin | 46.8 | `\norm{B_Nf-f}_\infty\le\varepsilon_N\le\hat m_f(\theta_{N+1}),
 \qquad\text{hence}\qquad
 …` |
| nodes-bo | 36 | `bo-toeplitz-eq-bot-twosided` | extended 28.5 pt into the outer margin; set at 90 % | 28.5 | `-\varepsilon_N\ \le\ \roof_f(\rho)-L_N^T(f;\rho)\ \le\ \min\{b_N,\ \eta_N\osc f\},
 \qquad…` |
| nodes-bo | 38 | `no. 42` | extended 62.8 pt into the outer margin | 62.8 | `\E[f(z)\chi]=\int f(z)\Tr(P_zS(z))\,\dd\nu(z)
 =\frac{D_M}{D_N}\int f\,p_\Gamma\,\dd\nu=\f…` |
| nodes-bo | 38 | `bo-toeplitz-p2-s3-3` | extended 49.4 pt into the outer margin | 49.4 | `\int f\,\dd\mu-E_T=\E[f(w)-f(z)]+\E\Big[g(z)\Big(1-\frac\chi{1-\theta}\Big)\Big],
 \qquad …` |
| nodes-bo | 39 | `bo-toeplitz-eq-bot-poly` | extended 23.6 pt into the outer margin; set at 87 % | 23.6 | `-a_k\kappa\ \le\ \roof_f(\rho)-L_N^T(f;\rho)\ \le\
 \Big(a_k+\min\Big\{2,\ 2k(k-1)\theta_N…` |
| nodes-bo | 40 | `no. 45` | extended 58.8 pt into the outer margin; set at 85 % | 58.8 | `\lim_{\delta\to0}\big(L_N^T(f_+;\rho_\delta)-\roof_{f_+}(\rho_\delta)\big)
 =\lim_{\delta\…` |
| nodes-bo | 41 | `no. 46` | extended 55.1 pt into the outer margin; set at 87 % | 55.1 | `L_N^T(\abs{y_Z};I/2)=c_m=\binom{2m+1}{m}2^{-(2m+1)},
 \qquad
 \frac3{8\sqrt m}\le L_N^T(\a…` |
| nodes-bo | 42 | `bo-toeplitz-p5-s2` | extended 83.4 pt into the outer margin; set at 96 % | 83.4 | `\tfrac12c_j=\E\abs{t-\tfrac12}=\int_0^{1/2}\Pr\big(\abs{t-\tfrac12}>s\big)\dd s
 =\int_0^{…` |
| nodes-bo | 45 | `no. 48` | extended 54 pt into the outer margin; set at 90 % | 54 | `L_N^T(f;\rho)\le\roof_{B_Nf}(\rho)\le\roof^{\R}_{B_Nf}(m)
 =\min\big\{\Tr\big(T_N(f)\,D_a\…` |
| nodes-bo | 51 | `no. 55` | extended 4.7 pt into the outer margin | 4.7 | `D(P_w\Vert T_z)=-\bra w\log_2 T_z\ket w
     =\log_2(N+q-1)-\Tr(P_wP_z)\log_2 N .` |
| nodes-bo | 52 | `bo-rate-s4` | extended 84.1 pt into the outer margin; set at 88 % | 84.1 | `f^\lambda=N!\det\!\left[\frac1{(\lambda_i-i+j)!}\right]_{i,j=1}^a
  =\frac{N!\prod_{i<j}(\…` |
| nodes-bo | 54 | `no. 61` | extended 39.4 pt into the outer margin | 39.4 | `h_\gamma=-\log_2(1-\gamma)-\frac{\gamma}{1-\gamma}\log_2\gamma,\qquad
 \kappa_s=\min\{g(t_…` |
| nodes-bo | 54 | `bo-rate-eq-bor-remainder` | extended 45.8 pt into the outer margin; set at 97 % | 45.8 | `\tfrac12\log_2(2t_*)
 \ \le\ N\big[F(s)-L_N^S(\rho_s)\big]-\tfrac12\log_2N
 \ \le\ 2+h_\ga…` |
| nodes-bo | 56 | `no. 65` | extended 77.9 pt into the outer margin | 77.9 | `\min_{t=m/N}\left[\frac{c_{N,m}}{N}-b\,R_N(t)\right],\qquad
 R_N(t)=\sqrt{t(1-t)+(1-t)/N}+…` |
| nodes-bo | 63 | `no. 70` | extended 10.7 pt into the outer margin | 10.7 | `\Var\Big(\frac{\dG(A)}N\Big)\Var\Big(\frac{\dG(B)}N\Big)=\frac{\Var_P(A)\Var_P(B)}{N^2}
 \…` |
| nodes-bo | 64 | `no. 72` | extended 25.7 pt into the outer margin | 25.7 | `\ip{z;N}{w;N}=\ip zw^N,\qquad
 \|\ip{z;N}{w;N}\|^2=\big(1-\operatorname{dist}(P,Q)^2\big)^…` |
| nodes-bo | 66 | `no. 75` | extended 72 pt into the outer margin | 72 | `\big\\|\mathcal E_N\ket{\hat z_N(v);N}-\ket{\alpha_v}\big\\|\le e^{\varsigma^2/(4N)}\frac{…` |
| nodes-bo | 66 | `no. 76` | extended 68.3 pt into the outer margin; set at 95 % | 68.3 | `\Big\|\bra{\hat z_N(v);N}\tilde a^{\dagger m}\tilde a^n\ket{\hat z_N(v');N}-\bar v^{\,m}v'…` |
| nodes-bo | 67 | `bo-hbar-p5-s2` | extended 59.8 pt into the outer margin; set at 94 % | 59.8 | `\psi^\infty_j=e^{-\varsigma/2}\frac{\varsigma^{j/2}}{\sqrt{j!}},\qquad
 \psi_j=\kappa_Nc_{…` |
| nodes-bo | 78 | `bo-freebose-eq-bfb-trace` | extended 11 pt into the outer margin | 11 | `h_N(B):=\Tr_{\Sym^N V}(B^{\otimes N})
 =\sum_{\|\alpha\|=N}\prod_i b_i^{\alpha_i}
 =\sum_{…` |
| nodes-bo | 79 | `bo-freebose-eq-bfb-partition` | extended 59.5 pt into the outer margin; set at 85 % | 59.5 | `\lim_{N\to\infty}\frac{h_N(e^{K/N})}{D_N}
 = Z_1(K)=(r-1)!\int_{S_{r-1}} e^{\sum_j k_jx_j}…` |
| nodes-bo | 80 | `bo-freebose-s3` | extended 83.6 pt into the outer margin; set at 89 % | 83.6 | `\int_0^\infty e^{-qs}F(s)\,\dd s
 =\int_{[0,\infty)^r}e^{-\sum_i(q-k_i)u_i}\,\dd u_1\cdots…` |
| nodes-bo | 83 | `bo-freebose-eq-bfb-bound` | extended 7.5 pt into the outer margin | 7.5 | `\big\\|\omega_N(e^{K/N})-\Gamma_N[\pi_K]\big\\|_1
 \ \le\ 2\\|\mu_{N,e^{K/N}}-\pi_K\\|_{\r…` |
| nodes-bo | 89 | `bo-schur-eq-bo-schur-symbol` | extended 20.7 pt into the outer margin; set at 86 % | 20.7 | `0\le S(\sigma)-\bra{z;N}M_N\ket{z;N}
 \le \delta_N^S = \frac{1}{N}\log_2\sum_\lambda\dim U…` |
| nodes-bo | 90 | `bo-schur-eq-bo-schur-deficit` | extended 54.9 pt into the outer margin; set at 87 % | 54.9 | `NS(\sigma)-\bra{z;N}C_N\ket{z;N}
 = H(p)+\sum_{\lambda:p_\lambda>0}p_\lambda S(\tau_\lambd…` |
| nodes-bo | 97 | `bo-formation-eq-bof-block` | extended 23.8 pt into the outer margin; set at 88 % | 23.8 | `0\le\EF(\rho)-L_N^S(\rho)
 \le \delta_k^S+
 \left(\min\left\{1,\frac{r(k-1)}{N-1}+\sqrt{(k…` |
| nodes-bo | 97 | `bo-formation-eq-bof-limit` | extended 46.8 pt into the outer margin; set at 98 % | 46.8 | `0\le L_N^S(\rho)\le\EF(\rho)\quad(N\ge1),\qquad
  \lim_{N\to\infty} L_N^S(\rho)=\sup_N L_N…` |
| nodes-bo | 98 | `bo-formation-s3-1` | extended 54 pt into the outer margin | 54 | `\mu\in\mathcal M(\rho),\qquad
  \tfrac12\norm{\Gamma^{(k)}-\Gamma_k[\mu]}_1
    \le \min\l…` |
| nodes-bo | 99 | `bo-formation-eq-bof-rate` | extended 41.3 pt into the outer margin | 41.3 | `\EF(\rho)-L_N^S(\rho)
 \le \big(d_A^2-1+\sqrt{r-1}\,\log_2 d_A\big)u
          +(r+1)(\log…` |
| nodes-bo | 101 | `no. 109` | extended 31.5 pt into the outer margin | 31.5 | `(M_N)_{nn}=\frac{c_{N,n}}{N}=
 \frac{1}{N\binom Nn}\sum_{j=0}^{\min(n,N-n)} f_j\log_2 f_j …` |
| nodes-bo | 102 | `no. 111` | extended 19.9 pt into the outer margin | 19.9 | `\begin{array}{c\|rrrrrrrr}
 N & 1&2&3&4&5&6&7&8\\ \hline
 L_N^S(\rho_s)&0&0&0.08128&0.1401…` |
| nodes-bo | 108 | `bo-limits-eq-bol-fixedn` | extended 21.1 pt into the outer margin; set at 86 % | 21.1 | `0\le\frac{L_N^S(\rho^{\otimes n})}{n}\le\frac{\log_2N!}{2Nn},
 \qquad\text{so}\qquad
 \lim…` |
| nodes-bo | 112 | `bo-limits-eq-bol-diag` | extended 60.3 pt into the outer margin; set at 85 % | 60.3 | `0\le\frac{\EF(\rho^{\otimes n})-L_N^S(\rho^{\otimes n})}{n}
 \le\frac1{2n}\log_2\!\Big(2e\…` |
| nodes-bo | 113 | `no. 122` | extended 56.2 pt into the outer margin; set at 86 % | 56.2 | `\gamma_*(\rho)=\inf\Big\{\liminf_n\frac{\log_2N(n)}n:\ \frac{L_{N(n)}^S(\rho^{\otimes n})}…` |
| nodes-bo | 114 | `no. 123` | extended 66.3 pt into the outer margin | 66.3 | `\EF(\rho^{\otimes n})-L_N^S(\rho^{\otimes n})\le\delta_k^S
 +\Big(\min\Big\{1,\frac{r^n(k-…` |
| nodes-bo | 116 | `bo-limits-p5-s3` | extended 1 pt into the outer margin | 1 | `S(\tau)-\Tr(C_N\Gamma)=S\Big(\bigoplus_{\lambda:\,p_\lambda>0}p_\lambda\tau_\lambda\Big)
 …` |
| nodes-bo | 128 | `bo-locc-s5` | extended 86.7 pt into the outer margin; set at 85 % | 86.7 | `\bra\Psi D\otimes M_\mu(C)^{\mathsf T}\ket\Psi=\sum_{a,b}\sqrt{s_as_b}\,D_{ab}M_\mu(C)_{ba…` |
| nodes-bo | 141 | `bo-lastparticle-sharp-eq-bolp-sharp` | extended 6.6 pt into the outer margin | 6.6 | `e_1=0,\qquad
  e_k=\norm{\Gamma^{(k)}-\Gamma_k[\mu]}_1
  \le \min\!\left\{2,\,(2+\sqrt2)\f…` |
| nodes-bo | 142 | `no. 141` | extended 45 pt into the outer margin | 45 | `H_z=Q^{\otimes k}+\sum_{i=1}^k (I-Q)_i Q_{\ne i}
    =\sum_{i=1}^k I_i Q_{\ne i}-(k-1)Q^{\…` |
| nodes-bo | 6 | `bo-lift-p2-s3` | extended 4.7 pt into the outer margin | 4.7 | `\min_\Gamma(E(\Gamma)-\Tr(W\Phi(\Gamma)))=\min_\Gamma\Tr(G_N(W)\Gamma)=\lambda_{\rm low}(G…` |
| nodes-bo | 20 | `bo-lastparticle-s5-3` | extended 17.4 pt into the outer margin | 17.4 | `\norm{\sum_iJ_i-(k-1)A-\Gamma^{(k)}}_1\le ka_{k-1}+(k-1)a_k \le4rk(k-1)/M` |
| nodes-bo | 21 | `bo-lastparticle-p3-s2` | extended 22.5 pt into the outer margin | 22.5 | `\Tr(K_kX)=\Tr((K_k-cI)X)\le\norm{K_k-cI}_{\rm op}\norm X_1 =\tfrac12(\lambda_{\max}-\lambd…` |
| nodes-bo | 40 | `no. inline-1420` | extended 17.1 pt into the outer margin | 17.1 | `0\le\roof_f(\rho)-L_N^{\rm pol}(f;\rho)\le\min\{2,2k(k-1)\theta_N+4rk(k-1)/(N-1)\}\kappa` |
| nodes-bo | 42 | `bo-toeplitz-p5-s2` | extended 59.7 pt into the outer margin | 59.7 | `\Pr(X=j+1)-\Pr(X=N-j)=\binom{n}{j+1}(q\bar q)^{j+1}\big(\bar q^{\,N-2j-1}-q^{N-2j-1}\big)\…` |
| nodes-bo | 43 | `no. inline-1593` | extended 59.8 pt into the outer margin; set at 95 % | 59.8 | `\Pr(X\ge m+2)+\Pr(X\ge m+1)=2\Pr(X'\ge m+1)+q\Pr(X'=m)-\bar q\Pr(X'=m+1)` |
| nodes-bo | 68 | `bo-hbar-p5-s3` | extended 65.7 pt into the outer margin | 65.7 | `N\norm{\psi-\psi^\infty}\to\tfrac14(\E[(\varsigma^2-(J)_2)^2])^{1/2}=\tfrac14\big(\E[(J)_2…` |
| nodes-bo | 70 | `bo-hbar-p5-s5-3` | extended 97.5 pt into the outer margin; set at 95 % | 97.5 | `\norm{a^m(\psi-\psi^\infty)}^2\le\sum_j(j)_M(\psi_j-\psi^\infty_j)^2\le e^{\varsigma^2/(2N…` |
| nodes-bo | 70 | `bo-hbar-p5-s5-3` | extended 37.3 pt into the outer margin | 37.3 | `\norm{a^m(1-\Phi_M)\psi}^2\le\sum_j(j)_M(Mj/N)^2\psi_j^2\le e^{\varsigma^2/(2N)}M^2N^{-2}\…` |
| nodes-bo | 70 | `bo-hbar-p5-s6` | extended 31.5 pt into the outer margin | 31.5 | `\ip{\dd\hat z(u)}{\dd\hat z(u')}=\ip b{b'}-\ip b{\hat z}\ip{\hat z}{b'} =\ip u{u'}/(N\vart…` |
| nodes-bo | 114 | `bo-limits-p4-s4` | extended 20.1 pt into the outer margin | 20.1 | `\big(\log_2(4e)+\max(0,1+2\log_2n-g_n)\big)/(2n)+(1/n+2/n^2)\log_2r_{\min}` |
| nodes-bo | 127 | `bo-locc-s3` | extended 26.6 pt into the outer margin | 26.6 | `\int Q\,\dd\mu_x(Q)=p_x^{-1}\int_{\{q_x>0\}}q_x\Phi_x\,\dd\mu =p_x^{-1}\int K_xPK_x^\dagge…` |
| nodes-bo | 133 | `bo-locc-p4-s1` | extended 22.8 pt into the outer margin | 22.8 | `(\bigotimes_iK_{x_i})P^{\otimes k}(\bigotimes_iK_{x_i})^\dagger\otimes P^{\otimes(N-k)} =w…` |
| nodes-sh | 11 | `no. 7` | extended 54.6 pt into the outer margin; set at 96 % | 54.6 | `C_{\rm cr}^{R\to A}(\rho_{AR})
    =\lim_n \frac1n J(A^n\mid R^n)_{\rho_{AR}^{\otimes n}},…` |
| nodes-sh | 23 | `no. 13` | extended 58.7 pt into the outer margin | 58.7 | `Y_L=\sum_{j=1}^L\frac1j\,(I-F_{01})(I-F_{02})\cdots(I-F_{0j}),\qquad
 K_L=\frac1{\ln2}\,\P…` |
| nodes-sh | 24 | `sh-series-p2-s2` | extended 7.1 pt into the outer margin | 7.1 | `\bra{z^{\otimes l}}U\ket{z^{\otimes l}}
 =\sum_{a,b}\prod_{m=1}^lZ_{a_mb_m}\overline{Z_{a_…` |
| nodes-sh | 26 | `sh-series-eq-sh-exact` | extended 10.2 pt into the outer margin | 10.2 | `\EF(\rho)-\varepsilon_L\le\roof_{S_L\circ\Tr_B}(\rho)
   =\min_{\Gamma=\Gamma_N[\mu],\ \Ga…` |
| nodes-sh | 29 | `no. 19` | extended 53.7 pt into the outer margin; set at 98 % | 53.7 | `\varepsilon_L^*(V)\ge E_L(h_2)\ge\frac1{8\ln2\,(2L+1)(2L+2)},
  \qquad E_L(h_2)\le\frac1{2…` |
| nodes-sh | 29 | `sh-series-p5-s2` | extended 59.8 pt into the outer margin | 59.8 | `-x\log_2x=-\frac1{\ln2}\sum_{m\ge0}\beta_m\cos m\theta,\qquad
 h_2(x)=-\frac1{\ln2}\sum_{m…` |
| nodes-sh | 31 | `sh-series-p5-s5-2` | extended 51.9 pt into the outer margin | 51.9 | `\abs{\Phi(G)}\ge\frac2{\ln2}\sum_{\substack{m\ge2L+2\\ m\text{ even}}}\beta_m
 \ge\frac1{\…` |
| nodes-sh | 39 | `sh-rates-2-eq-shr-eps` | extended 28.9 pt into the outer margin; set at 85 % | 28.9 | `\varepsilon_N\le\min\{r-1,\ r_{\min}^2-1\}\,\frac{\log_2(N+1)}N,\qquad
 \varepsilon_N\le\l…` |
| nodes-sh | 44 | `sh-rates-2-eq-shr-tails` | extended 20.9 pt into the outer margin; set at 85 % | 20.9 | `\Pr[Y>S+\epsilon]\le\frac{v}{N\epsilon^2},\qquad
 \Pr[Y<S-\epsilon]\le\inf_{\epsilon'>0}\f…` |
| nodes-sh | 47 | `no. 32` | extended 55.4 pt into the outer margin; set at 93 % | 55.4 | `q_N(\rho)=\frac1N\inf\{Q(\Gamma):\Gamma\text{ a state on }\Sym^NV,\ \Gamma^{(1)}=\rho\},\q…` |
| nodes-sh | 48 | `sh-rates-2-eq-shr-wrong` | extended 36.1 pt into the outer margin | 36.1 | `\inf_{\mu\in\mathcal M(\rho)}E_D^{\rm one}[\Gamma_\bullet[\mu]]=s_{\min}(V):=\min\{s(P):P\…` |
| nodes-sh | 48 | `sh-rates-2-eq-shr-sharp` | extended 11.6 pt into the outer margin | 11.6 | `\inf_{\mu\in\mathcal M(\rho)}\EC^{\rm one}[\Gamma_\bullet[\mu]]=s^\sharp(\rho):=
 \min_{\m…` |
| nodes-sh | 59 | `sh-rates-2-eq-shr-house` | extended 40.7 pt into the outer margin; set at 85 % | 40.7 | `D_\to(\rho)=E_D(\rho)=h_2\big(\tfrac{1+z}2\big)-h_2\big(\tfrac{1+\abs{\mathbf r}}2\big)\ \…` |
| nodes-sh | 48 | `no. inline-1743` | extended 25.2 pt into the outer margin | 25.2 | `\EF(\rho)-L_N^S(\rho)\le(r_{\min}^2-1+\sqrt{r-1}\log_2r_{\min})u+(r+1)(\log_2r_{\min})u^2` |
| nodes-sh | 57 | `sh-rates-2-p6-s9` | extended 14.9 pt into the outer margin | 14.9 | `Q(\Gamma)\ge D_\to(\Gamma)\ge S(\Gamma_B)-S(\Gamma)\ge nNF(\abs x)-N\log_2(e(1+2^n/N))` |
| nodes-sy | 4 | `sy-count-eq-sycount-three` | extended 57 pt into the outer margin; set at 85 % | 57 | `\frac{[H-L]_+}{abR}
 =\frac{2[\min\{b,R,p_1,p_2,p_3,a-p_1,a-p_2,a-p_3\}]_+}{abR},
 \qquad …` |
| nodes-an | 2 | `an-fieldfit` | extended 40.7 pt into the outer margin | 40.7 | `\Lambda_\tau(W)=\tau\ln\int e^{-g_W/\tau}\,\dd\nu,\qquad
  q_W=\frac{e^{-g_W/\tau}}{\int e…` |
| nodes-an | 4 | `no. 4` | extended 50.8 pt into the outer margin | 50.8 | `s(W_\tau)\le\frac2{\lambda_{\min}}\Big(\osc f+(r-1)\tau\ln\frac2{\lambda_{\min}}\Big),\qqu…` |
| nodes-an | 5 | `an-fieldfit-s2` | extended 25.6 pt into the outer margin | 25.6 | `D\Lambda_\tau(W)[X]=\Tr\big(X\,m(W)\big),\qquad
  D^2\Lambda_\tau(W)[X,Y]=\tfrac1\tau\,\ma…` |
| nodes-an | 5 | `an-fieldfit-s3` | extended 59.8 pt into the outer margin | 59.8 | `\Lambda_\tau(W)\ge\tau\ln\big(h^{2(r-1)}e^{(w_{\max}-sh^2-\max f)/\tau}\big)
  =w_{\max}-s…` |
| nodes-an | 31 | `no. 16` | extended 19.6 pt into the outer margin | 19.6 | `Y_D(X)=\frac1{r+1}\Big(\tfrac12\norm{[D,X]}_2^2+\Tr(DX)^2\Big),\qquad
  \kappa_D(\rho)=\Va…` |
| nodes-an | 33 | `an-curvature-s3` | extended 59.8 pt into the outer margin; set at 91 % | 59.8 | `\kappa_D(\rho)=\sum_{a<b}2\abs{D_{ab}}^2g_{ab}+\Big(\sum_as_aD_{aa}^2-\big(\textstyle\sum_…` |
| nodes-an | 36 | `no. 20` | extended 53.6 pt into the outer margin; set at 89 % | 53.6 | `\lambda_k^\uparrow\big(D^2\roof_\tau(\rho)\big)\le\frac{(r^2-r+1)\,\tau}{\lambda_{\min}}\q…` |
| nodes-an | 5 | `an-fieldfit-s3` | extended 59.8 pt into the outer margin | 59.8 | `\Tr(W\rho)=w_{\max}-\Tr\big((w_{\max}I-W)\rho\big)\le w_{\max}-\lambda_{\min} \Tr(w_{\max}…` |
| nodes-an | 32 | `an-curvature-s1` | extended 18.8 pt into the outer margin | 18.8 | `\sum_kC_\mu(X_k,X_k)=\int\norm{P-I/r}_2^2\dd\mu-\norm{\rho-I/r}_2^2=(1-\tfrac1r)-(\Tr\rho^…` |
| nodes-an | 32 | `an-curvature-s2` | extended 39.8 pt into the outer margin | 39.8 | `\tfrac12\norm{[D,P]}_2^2=-\tfrac12\Tr([D,P]^2)=\Tr(D^2P)-\Tr(DPDP)=\Tr(D^2P)-\Tr(DP)^2` |
| nodes-an | 34 | `no. inline-1433` | extended 61.1 pt into the outer margin | 61.1 | `C_\nu(X,X)=\E(\sum_ax_ap_a)^2=(\sum_ax_a^2+(\sum_ax_a)^2)/(r(r+1))=\norm X_2^2/(r(r+1))` |
| nodes-an | 38 | `no. inline-1661` | extended 14.6 pt into the outer margin | 14.6 | `a(p)=g(p)\le\theta g(q)+(1-\theta)g(q')\le\theta a(q)+(1-\theta)a(q')=a(p)` |
| nodes-an | 42 | `an-ldp` | extended 11.5 pt into the outer margin | 11.5 | `-\frac\tau m\ln q_\tau^{\otimes m}(E)\ge\roof_f(\rho)-\min f-\epsilon\,\osc f/\lambda_{\mi…` |
| nodes-an | 43 | `no. inline-1767` | extended 59.8 pt into the outer margin, also uses 21.4 pt towards the inner margin; set at 90 % | 59.8 | `-\frac\tau m\ln q_\tau^{\otimes m}(E)\le\roof_f(\rho)-\min f+m_f(h)+\kappa(h)\osc f+2(r-1)…` |
| nodes-rb | 15 | `rb-toeplitz-p4-s4` | extended 7.5 pt into the outer margin | 7.5 | `\sum_{j=0}^{r-1} c_{j-l}h_j=-c_{r-l}\quad(0\le l<r),\qquad
\sum_{i=1}^{r}p_i w_i^\ell=c_\e…` |
| nodes-rb | 51 | `rb-schur-eq-next-disc` | extended 16.6 pt into the outer margin | 16.6 | `c_n=s_n+R_n\gamma_n,\qquad \|\gamma_n\|\le1,
\qquad s_n=a^*A^{-1}b,\quad R_n=\frac{\det\ma…` |
| nodes-rb | 70 | `rb-closed-p4-s1` | extended 22.9 pt into the outer margin | 22.9 | `\operatorname{Var}_{P_n}(A)
=a_z^2+a_x^2-(a_z n_z+a_x n_x)^2
=(a_z n_x-a_x n_z)^2+(a_z^2+a…` |
| nodes-rb | 83 | `no. 64` | extended 24.2 pt into the outer margin | 24.2 | `\sum_{j=0}^N b_{N,j}G_{jj}=1,\qquad
 \sum_{j=0}^N (2j/N-1)b_{N,j}G_{jj}=0,\qquad
 \sum_{t=…` |
| nodes-rb | 88 | `rb-bosons-H3` | extended 27.4 pt into the outer margin | 27.4 | `f(\theta)=A_0+2\operatorname{Re}(\widehat f_1 e^{i\theta})+
        C\cos^2(\theta-\phi),\…` |
| nodes-rb | 88 | `no. 76` | extended 46.2 pt into the outer margin | 46.2 | `s_j=1-2j/N,\quad E_j=(Ns_j^2-1)/(N-1),\quad
 d_j=\sqrt{(j+1)(N-j)}/N\quad(0\le j<N),` |
| nodes-rb | 89 | `no. 79` | extended 8.6 pt into the outer margin | 8.6 | `P_{i+1}=(E_i-a s_i-e)P_i-b^2d_{i-1}^2P_{i-1},
   \qquad 1\le i\le N,\qquad P=P_{N+1}.` |
| nodes-rb | 124 | `no. 110` | extended 41.1 pt into the outer margin | 41.1 | `0\le \mathbb E_{p_\tau} f-R_f(m)\le R_{f,\tau}(m)-R_f(m)
\le m_f^{\rm ang}(h)+(\operatorna…` |
| nodes-qb | 19 | `qb-moments-p3-s4` | extended 59.8 pt into the outer margin | 59.8 | `u=21s^2/5,\qquad Z(s)=\frac{1-u}{1+u},\qquad
 F(s)=\frac{[u(1+s)-3/7]^2+(1-3u+u^2)^2}{(1+u…` |
| nodes-qb | 44 | `qb-symmetry-H2` | extended 45.6 pt into the outer margin | 45.6 | `(A\cdot f)(P)=t_A(P)\,f(K_A(P)),\qquad\text{that is}\quad (A\cdot f)(P_\psi)=g(A\psi)\ \te…` |
| nodes-qb | 44 | `no. 34` | extended 14.3 pt into the outer margin | 14.3 | `\int h\,d(A_*\mu)=\frac1{t_A(\mathbf r)}\int t_A(P)\,h\big(K_A(P)\big)\,d\mu(P)\qquad\text…` |
| nodes-qb | 60 | `qb-bosons-eq-qbb-circular` | extended 47 pt into the outer margin; set at 98 % | 47 | `G_{jl}=\int(1+n_y)^j\,(1-n_y)^{N-l}\,\zeta^{\,l-j}\,d\mu,\qquad
 \zeta=n_z+i\,n_x,\qquad G…` |
| nodes-qb | 61 | `qb-bosons-p2-s5` | extended 4 pt into the outer margin | 4 | `\sum_{t=0}^{N-k}b_{N-k,t}(1+n_y)^{p+t}(1-n_y)^{N-q-t}=(1+n_y)^p(1-n_y)^{k-q},` |
| nodes-qb | 67 | `qb-bosons-p5-s4` | extended 59.8 pt into the outer margin; set at 96 % | 59.8 | `\int_{-1}^1t^2(1-t^2)^{a-1}dt\big/\int_{-1}^1(1-t^2)^{a-1}dt=B(\tfrac32,a)/B(\tfrac12,a)=\…` |
| nodes-mc | 7 | `mc-ladder-eq-binding` | extended 22.5 pt into the outer margin; set at 87 % | 22.5 | `K(\Psi)=\sum_j[S_j-\operatorname{Tr}(W\tau_j)]\ge0,\qquad
 g_\mu=\int(T-K)\,d\mu,\qquad n …` |
| nodes-mc | 33 | `no. 12` | extended 1.4 pt into the outer margin | 1.4 | `f_{\rm cvx}(\gamma)=\min_{\int\sigma\,d\nu=\gamma}\int f(\sigma)\,d\nu,\qquad
\epsilon_{n,…` |
| nodes-mc | 38 | `mc-meanfield-p3-s1` | extended 85.2 pt into the outer margin | 85.2 | `u=\min\left\{1,\;\frac{C^k}{2}
 \sqrt{\frac{2\ln 2\,\binom{k}{2}\log_2 M}{n-k+1}}\right\},…` |
| nodes-mc | 59 | `mc-bosons` | extended 54.5 pt into the outer margin; set at 87 % | 54.5 | `\mathcal K_{N,n}=(\operatorname{Sym}^N V)^{\otimes n}
\ \subseteq\ \mathcal H_{N,n}=\opera…` |
| nodes-mc | 64 | `no. 24` | extended 35.5 pt into the outer margin | 35.5 | `\Sigma_{N,n}=n L_N^S(\rho),\qquad
\max\{L_N^S(\rho^{\otimes n}),\ \Sigma_{N,n}-\delta_N(q^…` |
| nodes-mc | 64 | `no. 26` | extended 24.1 pt into the outer margin | 24.1 | `\begin{aligned}
R_N(r,q)&=(q^2-1)\frac{\log_2(k+1)}{k}
       +\frac{\big[(1+1/\sqrt2)(r-1…` |
| nodes-mc | 72 | `mc-bosons-p7-s3` | extended 44.6 pt into the outer margin | 44.6 | `D=a+bU+cV',\qquad E\preceq D,\qquad
 \langle D\rangle_\Gamma=\eta^2=\langle E\rangle_\phi
…` |
| nodes-mc | 153 | `no. 58` | extended 11.6 pt into the outer margin | 11.6 | `G(x(t))=G(x)+g_1t+\ell\,t^2\log_2(1/t^2)+t^2\left(q_0(y)-\sum_j\nu_j\log_2\nu_j\right)+o(t…` |
| nodes-mc | 159 | `no. 63` | extended 55.7 pt into the outer margin | 55.7 | `C_n=\frac{8\|\ln m\|+24/m+8/m^2}{\ln2}+8\\|H_{[n]}\\|_{\rm op},\qquad
 R=\min\left\{\frac{…` |
| nodes-mc | 162 | `no. 64` | extended 4.6 pt into the outer margin | 4.6 | `g_1=\frac{T_1/T}{(1-p)\ln2}-2\operatorname{Re}\langle y,Kx\rangle,\qquad
 q=\frac{T_2/T-T_…` |
| nodes-mc | 164 | `no. 66` | extended 39.1 pt into the outer margin | 39.1 | `\frac{\ln[(1-s)^p+9^{1-p}s^p]}{(1-p)\ln2}-2s\log_2 3
 =-\frac{9^{1-p_*}}{(p_*-1)\ln2}s^{p_…` |
| nodes-mc | 183 | `no. 71` | extended 12.6 pt into the outer margin | 12.6 | `c\ \le\ \liminf_{m\to\infty} E_C(\tau_m)\ \le\ \limsup_{m\to\infty}E_C(\tau_m)\ \le\ \lims…` |
| nodes-mc | 197 | `no. 83` | extended 59.8 pt into the outer margin; set at 91 % | 59.8 | `\liminf_m E_C(\omega_m)\ge -\log_2 v_{k,t},\quad v_{k,t}=\begin{cases}(1-2t)/k+2\sqrt{(1-k…` |
| nodes-mc | 199 | `no. 85` | extended 53.4 pt into the outer margin; set at 89 % | 53.4 | `\max\{d,E_C-(S-\gamma)_+\}\ \le\ \liminf_n x_n\ \le\ \limsup_n x_n\ \le\ \min\{E_C,d+\gamm…` |
| nodes-mc | 208 | `no. 91` | extended 4.9 pt into the outer margin | 4.9 | `r\log_2 N-O(N^{-2}\log N)\ \le\ E_C(\tau)\ \le\ E_F(\tau)\
 \le\ r\log_2 N+O(N^{-2}\log N)…` |
| nodes-mc | 212 | `no. 93` | extended 28.3 pt into the outer margin | 28.3 | `\limsup_m b\le U(k,t)+\log_2 v_{k,t},\quad
 U(k,t)=\min\left\{\log_2 k,\frac{k}{t}\int x L…` |
| nodes-mc | 231 | `mc-edge-positive-penalty` | extended 59.8 pt into the outer margin; set at 90 % | 59.8 | `B(H)=\tau H-\frac\gamma2\sum_i\tau[(H-C_i)_+^2],
 \qquad H_{a+1}=H_a+(\gamma s)^{-1}\big[I…` |
| nodes-mc | 237 | `mc-edge-direction-cap` | extended 30.9 pt into the outer margin | 30.9 | `\mathbb E_{\rm ens}(p-z)_+^2\le 2\int \tau(B_u-z)_+\,du,
 \qquad \mathbb E_{\rm ens}p\le z…` |
| nodes-mc | 240 | `no. 117` | extended 54.7 pt into the outer margin; set at 87 % | 54.7 | `e=\min\{H(p)-L_k(a):\ p\text{ a probability vector of length }k,\;
 \sum_i\sqrt{p_i}\ge\sq…` |
| nodes-mc | 277 | `mc-free-moments` | extended 18.7 pt into the outer margin | 18.7 | `\mathbb E B_P=\beta I_E,\qquad
 \mathbb E\operatorname{Tr}(Pa)B_P=tL_a,\qquad
 \mathbb E\o…` |
| nodes-mc | 300 | `mc-free-p11-measure` | extended 49.2 pt into the outer margin | 49.2 | `x=\sqrt{ht/(1-t)},\quad
 r=2(t+\sqrt{ht(1-t)})=\frac{2x(h+x)}{h+x^2},\quad
 u=t/r=\frac{x}…` |
| nodes-mc | 300 | `mc-free-p11-split` | extended 3.4 pt into the outer margin | 3.4 | `g=1-r^2/(k+1),\qquad z=\tfrac12+\frac{2}{5k},
 \qquad b=1-zg-\alpha r^2/(k+1).` |
| nodes-mc | 301 | `mc-free-p11-child` | extended 5.2 pt into the outer margin | 5.2 | `\begin{aligned}
 L&=(kI+A_0+DF)/(k+2),\\
 L'&=(kI+FA_0F+D)/(k+2),\\
 Q&=\frac1k\left[I-\fr…` |
| nodes-mc | 302 | `mc-free-p11-small` | extended 55.9 pt into the outer margin | 55.9 | `X\delta=0,\quad XX^*=(k^2-2)I,\quad XFX^*=-2I,\quad
 D\delta=-\delta,\quad DX^*=-(I+F)X^* …` |
| nodes-mc | 302 | `mc-free-p11-small` | extended 71.5 pt into the outer margin | 71.5 | `\begin{pmatrix} U&\sqrt{pq}\,C\\ \sqrt{pq}\,C& V\end{pmatrix},
  \qquad
  \begin{aligned}
…` |
| nodes-mc | 305 | `mc-free-p12-letter` | extended 4.1 pt into the outer margin | 4.1 | `B=t(T\otimes N)(P)+(1-t)T(\rho_1)\otimes I/k+V+V^*,
 \qquad \\|V\\|^2\le t\lambda/k .` |
| nodes-mc | 306 | `mc-free-p12-large` | extended 11.8 pt into the outer margin | 11.8 | `\frac2{183}+12\left(\frac1{183^2}+\frac{2}{3\cdot183}\right)<\frac1{10},
 \qquad
 \frac{30…` |
| nodes-mc | 308 | `no. 182` | extended 35.7 pt into the outer margin | 35.7 | `G=(1-r^2/(k+1))I+\sum_i[(1-v)R_{a_i}-v L_{a_i}]\otimes T_{a_i},
 \qquad v=r/(k+2).` |
| nodes-mc | 311 | `no. 187` | extended 55.5 pt into the outer margin; set at 93 % | 55.5 | `J=(H_1+z(H_1)I)\otimes I+I\otimes(H_2+z(H_2)I)-K-z(K)I,\quad
 Z=(T\otimes T)(J),\qquad \mu…` |
| nodes-mc | 312 | `no. 189` | extended 53.3 pt into the outer margin | 53.3 | `0\le R_K\le\frac{\mu_1+\min\{\sqrt{\mu_2},\sum_{i=0}^3 q_i\mu_{2i}\}}{2},
 \qquad
 R_K\le …` |
| overview | 7 | `no. 5` | extended 2.3 pt into the outer margin | 2.3 | `W=F'(s)\,X+\big(F(s)-sF'(s)\big)I_V,\qquad F'(s)=\exb,\quad F(s)-sF'(s)=\excnought` |
| overview | 10 | `no. 7` | extended 16.7 pt into the outer margin | 16.7 | `\roof_f(\rho)=\min\big\{\Tr(H_N\Gamma):\ \Gamma=\Gamma_N[\mu],\ \Gamma^{(1)}=\rho\big\},
 …` |
| rebit-paper | 14 | `eq-sdp` | extended 7 pt into the outer margin | 7 | `R_f(m)=\min\Bigl\{\hat f_0+2\operatorname{Re}\sum_{\ell=1}^k\hat f_\ell c_\ell\;:\;c_0=1,\…` |
| rebit-paper | 21 | `no. 10` | extended 16.3 pt into the outer margin | 16.3 | `c_n=s_n+R_n\gamma_n,\quad\|\gamma_n\|\le1,\qquad
R_n=\frac{\det\mathbb T_{n-1}}{\det\mathb…` |

| document | pages | displays extended | displays reduced |
|---|---|---|---|
| dictionary | 18 | 2 | 0 |
| nodes-fd | 21 | 4 | 2 |
| nodes-rf | 76 | 9 | 2 |
| nodes-al | failed | 26 | 12 |
| nodes-bo | 145 | 34 | 25 |
| nodes-sh | 70 | 9 | 6 |
| nodes-sy | 16 | 0 | 1 |
| nodes-an | 44 | 11 | 3 |
| nodes-co | 12 | 0 | 0 |
| nodes-rb | 172 | 8 | 0 |
| nodes-qb | 71 | 4 | 2 |
| nodes-mc | 317 | 23 | 7 |
| nodes-nv | 35 | 0 | 0 |
| summary | 15 | 0 | 0 |
| plan | 13 | 0 | 0 |
| overview | 20 | 2 | 0 |
| rebit-paper | 41 | 2 | 0 |
| rebit-summary | 5 | 0 | 0 |
| algorithm-summary | 8 | 0 | 0 |
| manycopy-paper | 46 | 0 | 0 |
