# Displays wider than the measure, HTML build

Written by print/build.mjs (2026-12-09T13:07Z) after `bin/roofs-pdf --all`. The rule is in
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
| nodes-rf | 43 | `no. 33` | extended 55.2 pt into the outer margin; set at 95 % | 55.2 | `W=F'(\kappa)K_c+\big(F(\kappa)-\kappa F'(\kappa)\big)I_V,\qquad
  \boxed{\EF(\rho)=\Tr(W\r…` |
| nodes-rf | 56 | `rf-fisher-p3-s2` | extended 13.4 pt into the outer margin | 13.4 | `\Tr((A-a)\otimes(A-a)\Gamma^{(2)})=\Tr(A\otimes A\,\Gamma^{(2)})-a^2=\Var_\rho(A)-n(\Gamma…` |
| nodes-rf | 58 | `rf-fisher-p3-s7-4` | extended 16.1 pt into the outer margin | 16.1 | `\binom N2^{-1}\bra{w\otimes w}K_2\ket{z\otimes z}=
-\binom N2^{-1}\ip w{A_Vz}^2=-\binom N2…` |
| nodes-al | 4 | `no. 3` | extended 67.8 pt into the outer margin; set at 96 % | 67.8 | `\boxed{\;U-m_f(h)-h\,b_*\;\le\;\roof_f(\rho)\;\le\;U\;}
  \qquad\text{hence}\qquad
  U-m_f…` |
| nodes-al | 17 | `no. 8` | extended 20.2 pt into the outer margin | 20.2 | `Z_\tau(W)=\int e^{-g_W/\tau}\,\dd\nu,\qquad p_W=\frac{e^{-g_W/\tau}}{Z_\tau(W)},\qquad
  \…` |
| nodes-al | 20 | `al-entropic-p2-s4` | extended 17 pt into the outer margin | 17 | `\Phi_\tau(W)\le\max f+(r-1)\tau\ln\frac2{\lambda_{\min}}-\frac{r\lambda_{\min}}2\,\lambda,…` |
| nodes-al | 20 | `al-entropic-p2-s4` | extended 85.5 pt into the outer margin; set at 91 % | 85.5 | `Z_\tau(W)\ge h^{2(r-1)}e^{(\lambda-sh^2-\max f)/\tau},\qquad
  \Phi_\tau(W)\le\Tr(W\rho)-\…` |
| nodes-al | 21 | `no. 15` | extended 49.5 pt into the outer margin | 49.5 | `0\ \le\ \int fp_\tau\,\dd\nu-\roof_f(\rho)\ \le\ \roof_\tau(\rho)-\roof_f(\rho)
  \ \le\ m…` |
| nodes-al | 22 | `no. 16` | extended 45.9 pt into the outer margin | 45.9 | `\roof_\tau(\rho)-\roof_f(\rho)\ \le\ 2(r-1)\tau\Big[1+\ln\frac{L}{2(r-1)\tau}\Big]
     +\…` |
| nodes-al | 24 | `al-entropic-p3-s7-1` | extended 96.7 pt into the outer margin; set at 98 % | 96.7 | `\int e^{-f/\tau}\dd\nu\le\sum_{i=1}^r\int_0^1e^{-\sqrt u/\tau}\,\dd(u^{r-1})
  =r\,2(r-1)\…` |
| nodes-al | 25 | `no. 20` | extended 51.3 pt into the outer margin; set at 98 % | 51.3 | `-\tau\ln\int e^{-g_H/\tau}\dd\nu\ \le\ \roof_\tau(\rho)-\roof_f(\rho)\ \le\
  \omega_H(h)+…` |
| nodes-al | 26 | `al-entropic-p4-s2` | extended 9.7 pt into the outer margin | 9.7 | `\int f\,\dd S_h\mu^*\le\Tr(HM^*)+\omega_H(h)=(1-h^2)\roof_f(\rho)+h^2\tfrac{\Tr H}r+\omega…` |
| nodes-al | 28 | `al-entropic-p5-s2` | extended 48.9 pt into the outer margin | 48.9 | `\Big\|\int gp_\tau\dd\nu-\int_0^{2\pi}g(0,\phi)\tfrac{\dd\phi}{2\pi}\Big\|
  \le\sup_{\abs…` |
| nodes-al | 29 | `no. 29` | extended 59.8 pt into the outer margin | 59.8 | `\tfrac\tau{k_j}\big(1-e^{-k_jc/\tau}\big)\le\int_{B_j}e^{-f_k/\tau}\dd\nu\le\tfrac\tau{k_j…` |
| nodes-al | 38 | `al-flow-eq-al-flow-path` | extended 56.9 pt into the outer margin; set at 96 % | 56.9 | `\boxed{\ \partial_\beta p_\beta=-p_\beta\,(f-\Pi_{p_\beta}f),\qquad
 \Pi_{p_\beta}f=y_{K'(…` |
| nodes-al | 39 | `al-flow-p2-s4` | extended 7.3 pt into the outer margin | 7.3 | `\beta\!\int fq\,\dd\nu+\int q\ln q\,\dd\nu
 =\int q\ln\frac q{p_\beta}\,\dd\nu+\Tr(K(\beta…` |
| nodes-al | 40 | `al-flow-p2-s8` | extended 48.4 pt into the outer margin | 48.4 | `b\!\int fq\,\dd\nu+\int q\ln\frac q{p_\beta}\,\dd\nu
 =\int q\ln\frac q{p_{\beta+b}}\,\dd\…` |
| nodes-al | 40 | `no. 39` | extended 55 pt into the outer margin; set at 86 % | 55 | `E(\beta)=\int fp_\beta\,\dd\nu-\roof_f(\rho),\qquad
 \mathcal G(\beta)=\int\big(g_{W_\beta…` |
| nodes-al | 41 | `no. 41` | extended 56.6 pt into the outer margin; set at 91 % | 56.6 | `B(\tau)=\frac2{\lambda_{\min}}\Big[\osc f+m_f(\lambda_{\min}/2)+2(r-1)\tau\ln\frac2{\lambd…` |
| nodes-al | 7 | `no. inline-232` | extended 22 pt into the outer margin | 22 | `\max_iy_A(P_i)\ge\max y_A-h^2\osc y_A>\max y_A-\lambda_{\rm low}(\sigma)\osc y_A\ge\Tr(A\s…` |
| nodes-al | 42 | `al-flow-p3-s5` | extended 89.2 pt into the outer margin, also uses 21.8 pt towards the inner margin; set at 86 % | 89.2 | `\Tr(W_\beta\rho)+e(W_\beta)\ge\roof_f(\rho)-\mathcal G(\beta)+E(\beta)\ge\roof_f(\rho)-\in…` |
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
| nodes-bo | 33 | `bo-toeplitz-eq-bot-berezin` | extended 46.8 pt into the outer margin | 46.8 | `\norm{B_Nf-f}_\infty\le\varepsilon_N\le\hat m_f(\theta_{N+1}),
 \qquad\text{hence}\qquad
 …` |
| nodes-bo | 36 | `bo-toeplitz-eq-bot-twosided` | extended 28.5 pt into the outer margin; set at 90 % | 28.5 | `-\varepsilon_N\ \le\ \roof_f(\rho)-L_N^T(f;\rho)\ \le\ \min\{b_N,\ \eta_N\osc f\},
 \qquad…` |
| nodes-bo | 37 | `bo-toeplitz-p2-s3-2` | extended 59.5 pt into the outer margin | 59.5 | `\E[f(z)s]=\int f(z)\Tr(P_zS(z))\,\dd\nu(z)
 =\frac{D_M}{D_N}\int f\,p_\Gamma\,\dd\nu=\frac…` |
| nodes-bo | 37 | `bo-toeplitz-p2-s3-3` | extended 49.4 pt into the outer margin | 49.4 | `\int f\,\dd\mu-E_T=\E[f(w)-f(z)]+\E\Big[g(z)\Big(1-\frac s{1-\theta}\Big)\Big],
 \qquad g=…` |
| nodes-bo | 38 | `bo-toeplitz-eq-bot-poly` | extended 23.6 pt into the outer margin; set at 87 % | 23.6 | `-a_k\kappa\ \le\ \roof_f(\rho)-L_N^T(f;\rho)\ \le\
 \Big(a_k+\min\Big\{2,\ 2k(k-1)\theta_N…` |
| nodes-bo | 39 | `no. 45` | extended 58.8 pt into the outer margin; set at 85 % | 58.8 | `\lim_{\delta\to0}\big(L_N^T(f_+;\rho_\delta)-\roof_{f_+}(\rho_\delta)\big)
 =\lim_{\delta\…` |
| nodes-bo | 46 | `no. 52` | extended 4.7 pt into the outer margin | 4.7 | `D(P_w\Vert T_z)=-\bra w\log_2 T_z\ket w
     =\log_2(N+q-1)-\Tr(P_wP_z)\log_2 N .` |
| nodes-bo | 47 | `bo-rate-s4` | extended 59.8 pt into the outer margin; set at 88 % | 59.8 | `f^\lambda=N!\det\!\left[\frac1{(\lambda_i-i+j)!}\right]_{i,j=1}^a
  =\frac{N!\prod_{i<j}(\…` |
| nodes-bo | 49 | `no. 58` | extended 39.4 pt into the outer margin | 39.4 | `h_\gamma=-\log_2(1-\gamma)-\frac{\gamma}{1-\gamma}\log_2\gamma,\qquad
 \kappa_s=\min\{g(t_…` |
| nodes-bo | 49 | `bo-rate-eq-bor-remainder` | extended 45.8 pt into the outer margin; set at 97 % | 45.8 | `\tfrac12\log_2(2t_*)
 \ \le\ N\big[F(s)-L_N^S(\rho_s)\big]-\tfrac12\log_2N
 \ \le\ 2+h_\ga…` |
| nodes-bo | 51 | `no. 62` | extended 59.8 pt into the outer margin | 59.8 | `\min_{t=m/N}\left[\frac{c_{N,m}}{N}-b\,R_N(t)\right],\qquad
 R_N(t)=\sqrt{t(1-t)+(1-t)/N}+…` |
| nodes-bo | 58 | `no. 67` | extended 10.7 pt into the outer margin | 10.7 | `\Var\Big(\frac{\dG(A)}N\Big)\Var\Big(\frac{\dG(B)}N\Big)=\frac{\Var_P(A)\Var_P(B)}{N^2}
 \…` |
| nodes-bo | 59 | `no. 69` | extended 25.7 pt into the outer margin | 25.7 | `\ip{z;N}{w;N}=\ip zw^N,\qquad
 \|\ip{z;N}{w;N}\|^2=\big(1-\operatorname{dist}(P,Q)^2\big)^…` |
| nodes-bo | 61 | `no. 72` | extended 55.2 pt into the outer margin; set at 96 % | 55.2 | `\big\\|\mathcal E_N\ket{\hat z_N(v);N}-\ket{\alpha_v}\big\\|\le e^{\varsigma^2/(4N)}\frac{…` |
| nodes-bo | 61 | `no. 73` | extended 56.1 pt into the outer margin; set at 91 % | 56.1 | `\Big\|\bra{\hat z_N(v);N}\tilde a^{\dagger m}\tilde a^n\ket{\hat z_N(v');N}-\bar v^{\,m}v'…` |
| nodes-bo | 62 | `bo-hbar-p5-s2` | extended 84.4 pt into the outer margin; set at 94 % | 84.4 | `\psi^\infty_j=e^{-\varsigma/2}\frac{\varsigma^{j/2}}{\sqrt{j!}},\qquad
 \psi_j=\kappa_Nc_{…` |
| nodes-bo | 69 | `bo-freebose-eq-bfb-trace` | extended 11 pt into the outer margin | 11 | `h_N(B):=\Tr_{\Sym^N V}(B^{\otimes N})
 =\sum_{\|\alpha\|=N}\prod_i b_i^{\alpha_i}
 =\sum_{…` |
| nodes-bo | 70 | `bo-freebose-eq-bfb-partition` | extended 59.5 pt into the outer margin; set at 85 % | 59.5 | `\lim_{N\to\infty}\frac{h_N(e^{K/N})}{D_N}
 = Z_1(K)=(r-1)!\int_{S_{r-1}} e^{\sum_j k_jx_j}…` |
| nodes-bo | 71 | `bo-freebose-s3` | extended 59.8 pt into the outer margin; set at 89 % | 59.8 | `\int_0^\infty e^{-qs}F(s)\,\dd s
 =\int_{[0,\infty)^r}e^{-\sum_i(q-k_i)u_i}\,\dd u_1\cdots…` |
| nodes-bo | 74 | `bo-freebose-eq-bfb-bound` | extended 7.5 pt into the outer margin | 7.5 | `\big\\|\omega_N(e^{K/N})-\Gamma_N[\pi_K]\big\\|_1
 \ \le\ 2\\|\mu_{N,e^{K/N}}-\pi_K\\|_{\r…` |
| nodes-bo | 80 | `bo-schur-eq-bo-schur-symbol` | extended 20.7 pt into the outer margin; set at 86 % | 20.7 | `0\le S(\sigma)-\bra{z;N}M_N\ket{z;N}
 \le \delta_N^S = \frac{1}{N}\log_2\sum_\lambda\dim U…` |
| nodes-bo | 81 | `bo-schur-eq-bo-schur-deficit` | extended 38.8 pt into the outer margin; set at 94 % | 38.8 | `NS(\sigma)-\bra{z;N}C_N\ket{z;N}
 = H(p)+\sum_{\lambda:p_\lambda>0}p_\lambda S(\tau_\lambd…` |
| nodes-bo | 88 | `bo-formation-eq-bof-block` | extended 23.8 pt into the outer margin; set at 88 % | 23.8 | `0\le\EF(\rho)-L_N^S(\rho)
 \le \delta_k^S+
 \left(\min\left\{1,\frac{r(k-1)}{N-1}+\sqrt{(k…` |
| nodes-bo | 88 | `bo-formation-eq-bof-limit` | extended 46.8 pt into the outer margin; set at 98 % | 46.8 | `0\le L_N^S(\rho)\le\EF(\rho)\quad(N\ge1),\qquad
  \lim_{N\to\infty} L_N^S(\rho)=\sup_N L_N…` |
| nodes-bo | 89 | `bo-formation-s3-1` | extended 54 pt into the outer margin | 54 | `\mu\in\mathcal M(\rho),\qquad
  \tfrac12\norm{\Gamma^{(k)}-\Gamma_k[\mu]}_1
    \le \min\l…` |
| nodes-bo | 90 | `bo-formation-eq-bof-rate` | extended 41.3 pt into the outer margin | 41.3 | `\EF(\rho)-L_N^S(\rho)
 \le \big(d_A^2-1+\sqrt{r-1}\,\log_2 d_A\big)u
          +(r+1)(\log…` |
| nodes-bo | 92 | `no. 105` | extended 31.5 pt into the outer margin | 31.5 | `(M_N)_{nn}=\frac{c_{N,n}}{N}=
 \frac{1}{N\binom Nn}\sum_{j=0}^{\min(n,N-n)} f_j\log_2 f_j …` |
| nodes-bo | 93 | `no. 107` | extended 19.9 pt into the outer margin | 19.9 | `\begin{array}{c\|rrrrrrrr}
 N & 1&2&3&4&5&6&7&8\\ \hline
 L_N^S(\rho_s)&0&0&0.08128&0.1401…` |
| nodes-bo | 98 | `bo-limits-eq-bol-fixedn` | extended 21.1 pt into the outer margin; set at 86 % | 21.1 | `0\le\frac{L_N^S(\rho^{\otimes n})}{n}\le\frac{\log_2N!}{2Nn},
 \qquad\text{so}\qquad
 \lim…` |
| nodes-bo | 101 | `bo-limits-eq-bol-diag` | extended 32.7 pt into the outer margin; set at 85 % | 32.7 | `0\le\frac{\EF(\rho^{\otimes n})-L_N^S(\rho^{\otimes n})}{n}
 \le\frac1{2n}\log_2\!\Big(2e\…` |
| nodes-bo | 102 | `bo-limits-p4-s2` | extended 55.8 pt into the outer margin | 55.8 | `\EF(\rho^{\otimes n})-L_N^S(\rho^{\otimes n})\le\delta_k^S
 +\Big(\min\Big\{1,\frac{R(k-1)…` |
| nodes-bo | 110 | `bo-locc-s5` | extended 86.7 pt into the outer margin; set at 85 % | 86.7 | `\bra\Psi D\otimes M_\mu(C)^{\mathsf T}\ket\Psi=\sum_{a,b}\sqrt{s_as_b}\,D_{ab}M_\mu(C)_{ba…` |
| nodes-bo | 123 | `bo-lastparticle-sharp-eq-bolp-sharp` | extended 6.6 pt into the outer margin | 6.6 | `e_1=0,\qquad
  e_k=\norm{\Gamma^{(k)}-\Gamma_k[\mu]}_1
  \le \min\!\left\{2,\,(2+\sqrt2)\f…` |
| nodes-bo | 124 | `no. 134` | extended 45 pt into the outer margin | 45 | `H_z=Q^{\otimes k}+\sum_{i=1}^k (I-Q)_i Q_{\ne i}
    =\sum_{i=1}^k I_i Q_{\ne i}-(k-1)Q^{\…` |
| nodes-bo | 6 | `bo-lift-p2-s3` | extended 4.7 pt into the outer margin | 4.7 | `\min_\Gamma(E(\Gamma)-\Tr(W\Phi(\Gamma)))=\min_\Gamma\Tr(G_N(W)\Gamma)=\lambda_{\rm low}(G…` |
| nodes-bo | 20 | `bo-lastparticle-s5-3` | extended 17.4 pt into the outer margin | 17.4 | `\norm{\sum_iJ_i-(k-1)A-\Gamma^{(k)}}_1\le ka_{k-1}+(k-1)a_k
\le4rk(k-1)/M` |
| nodes-bo | 21 | `bo-lastparticle-p3-s2` | extended 22.5 pt into the outer margin | 22.5 | `\Tr(K_kX)=\Tr((K_k-cI)X)\le\norm{K_k-cI}_{\rm op}\norm X_1
=\tfrac12(\lambda_{\max}-\lambd…` |
| nodes-bo | 39 | `no. inline-1349` | extended 17.1 pt into the outer margin | 17.1 | `0\le\roof_f(\rho)-L_N^{\rm pol}(f;\rho)\le\min\{2,2k(k-1)\theta_N+4rk(k-1)/(N-1)\}\kappa` |
| nodes-bo | 63 | `no. inline-2278` | extended 59.8 pt into the outer margin | 59.8 | `N\norm{\psi-\psi^\infty}\to\tfrac14(\E[(\varsigma^2-(J)_2)^2])^{1/2}=\tfrac14\big(\E[(J)_2…` |
| nodes-bo | 64 | `bo-hbar-p5-s5-3` | extended 101.4 pt into the outer margin | 101.4 | `\norm{a^m(\psi-\psi^\infty)}^2\le\sum_j(j)_M(\psi_j-\psi^\infty_j)^2\le
e^{\varsigma^2/(2N…` |
| nodes-bo | 64 | `bo-hbar-p5-s5-3` | extended 37.3 pt into the outer margin | 37.3 | `\norm{a^m(1-\Phi_M)\psi}^2\le\sum_j(j)_M(Mj/N)^2\psi_j^2\le e^{\varsigma^2/(2N)}M^2N^{-2}\…` |
| nodes-bo | 64 | `bo-hbar-p5-s6` | extended 31.5 pt into the outer margin | 31.5 | `\ip{\dd\hat z(u)}{\dd\hat z(u')}=\ip b{b'}-\ip b{\hat z}\ip{\hat z}{b'}
=\ip u{u'}/(N\vart…` |
| nodes-bo | 103 | `no. inline-3703` | extended 12 pt into the outer margin | 12 | `\big(\log_2(4e)+\max(0,1+2\log_2n-g_n)\big)/(2n)+(1/n+2/n^2)\log_2r_A` |
| nodes-bo | 109 | `bo-locc-s3` | extended 26.6 pt into the outer margin | 26.6 | `\int Q\,\dd\mu_x(Q)=p_x^{-1}\int_{\{q_x>0\}}q_x\Phi_x\,\dd\mu
=p_x^{-1}\int K_xPK_x^\dagge…` |
| nodes-bo | 115 | `bo-locc-p4-s1` | extended 22.8 pt into the outer margin | 22.8 | `(\bigotimes_iK_{x_i})P^{\otimes k}(\bigotimes_iK_{x_i})^\dagger\otimes P^{\otimes(N-k)}
=w…` |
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
| nodes-sh | 37 | `sh-rates-eq-shr-window` | extended 49.7 pt into the outer margin; set at 85 % | 49.7 | `\bar s-\varepsilon_N\le\frac{D_\to(\Gamma)}N\le\frac{E_D(\Gamma)}N\le\frac{\EC(\Gamma)}N
 …` |
| nodes-sh | 40 | `sh-rates-eq-shr-tails` | extended 24.8 pt into the outer margin; set at 88 % | 24.8 | `\Pr[Y>S+\epsilon]\le\frac{v}{N\epsilon^2},\qquad
 \Pr[Y<S-\epsilon]\le\inf_{\epsilon'>0}\f…` |
| nodes-sh | 42 | `no. 30` | extended 55.4 pt into the outer margin; set at 93 % | 55.4 | `q_N(\rho)=\frac1N\inf\{Q(\Gamma):\Gamma\text{ a state on }\Sym^NV,\ \Gamma^{(1)}=\rho\},\q…` |
| nodes-sh | 43 | `sh-rates-eq-shr-wrong` | extended 36.1 pt into the outer margin | 36.1 | `\inf_{\mu\in\mathcal M(\rho)}E_D^{\rm one}[\Gamma_\bullet[\mu]]=s_{\min}(V):=\min\{s(P):P\…` |
| nodes-sh | 44 | `sh-rates-eq-shr-sharp` | extended 6.4 pt into the outer margin | 6.4 | `\inf_{\mu\in\mathcal M(\rho)}\EC^{\rm one}[\Gamma_\bullet[\mu]]=s^\sharp(\rho):=
 \min_{\m…` |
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
| nodes-an | 29 | `no. 16` | extended 19.6 pt into the outer margin | 19.6 | `Y_D(X)=\frac1{r+1}\Big(\tfrac12\norm{[D,X]}_2^2+\Tr(DX)^2\Big),\qquad
  \kappa_D(\rho)=\Va…` |
| nodes-an | 31 | `an-curvature-s3` | extended 59.8 pt into the outer margin; set at 91 % | 59.8 | `\kappa_D(\rho)=\sum_{a<b}2\abs{D_{ab}}^2g_{ab}+\Big(\sum_as_aD_{aa}^2-\big(\textstyle\sum_…` |
| nodes-an | 34 | `no. 20` | extended 53.6 pt into the outer margin; set at 89 % | 53.6 | `\lambda_k^\uparrow\big(D^2\roof_\tau(\rho)\big)\le\frac{(r^2-r+1)\,\tau}{\lambda_{\min}}\q…` |
| nodes-an | 5 | `an-fieldfit-s3` | extended 59.8 pt into the outer margin | 59.8 | `\Tr(W\rho)=w_{\max}-\Tr\big((w_{\max}I-W)\rho\big)\le w_{\max}-\lambda_{\min}
\Tr(w_{\max}…` |
| nodes-an | 30 | `an-curvature-s1` | extended 18.8 pt into the outer margin | 18.8 | `\sum_kC_\mu(X_k,X_k)=\int\norm{P-I/r}_2^2\dd\mu-\norm{\rho-I/r}_2^2=(1-\tfrac1r)-(\Tr\rho^…` |
| nodes-an | 30 | `an-curvature-s2` | extended 39.8 pt into the outer margin | 39.8 | `\tfrac12\norm{[D,P]}_2^2=-\tfrac12\Tr([D,P]^2)=\Tr(D^2P)-\Tr(DPDP)=\Tr(D^2P)-\Tr(DP)^2` |
| nodes-an | 32 | `no. inline-1363` | extended 61.1 pt into the outer margin | 61.1 | `C_\nu(X,X)=\E(\sum_ax_ap_a)^2=(\sum_ax_a^2+(\sum_ax_a)^2)/(r(r+1))=\norm X_2^2/(r(r+1))` |
| nodes-an | 36 | `no. inline-1591` | extended 14.6 pt into the outer margin | 14.6 | `a(p)=g(p)\le\theta g(q)+(1-\theta)g(q')\le\theta a(q)+(1-\theta)a(q')=a(p)` |
| nodes-an | 40 | `an-ldp` | extended 11.5 pt into the outer margin | 11.5 | `-\frac\tau m\ln q_\tau^{\otimes m}(E)\ge\roof_f(\rho)-\min f-\epsilon\,\osc f/\lambda_{\mi…` |
| nodes-an | 41 | `no. inline-1697` | extended 59.8 pt into the outer margin, also uses 21.4 pt towards the inner margin; set at 90 % | 59.8 | `-\frac\tau m\ln q_\tau^{\otimes m}(E)\le\roof_f(\rho)-\min f+m_f(h)+\kappa(h)\osc f+2(r-1)…` |
| nodes-rb | 15 | `rb-toeplitz-p4-s4` | extended 7.5 pt into the outer margin | 7.5 | `\sum_{j=0}^{r-1} c_{j-l}h_j=-c_{r-l}\quad(0\le l<r),\qquad
\sum_{i=1}^{r}p_i w_i^\ell=c_\e…` |
| nodes-rb | 51 | `rb-schur-eq-next-disc` | extended 16.6 pt into the outer margin | 16.6 | `c_n=s_n+R_n\gamma_n,\qquad \|\gamma_n\|\le1,
\qquad s_n=a^*A^{-1}b,\quad R_n=\frac{\det\ma…` |
| nodes-rb | 70 | `rb-closed-p4-s1` | extended 22.9 pt into the outer margin | 22.9 | `\operatorname{Var}_{P_n}(A)
=a_z^2+a_x^2-(a_z n_z+a_x n_x)^2
=(a_z n_x-a_x n_z)^2+(a_z^2+a…` |
| nodes-rb | 82 | `no. 64` | extended 24.2 pt into the outer margin | 24.2 | `\sum_{j=0}^N b_{N,j}G_{jj}=1,\qquad
 \sum_{j=0}^N (2j/N-1)b_{N,j}G_{jj}=0,\qquad
 \sum_{t=…` |
| nodes-rb | 87 | `rb-bosons-H3` | extended 27.4 pt into the outer margin | 27.4 | `f(\theta)=A_0+2\operatorname{Re}(\widehat f_1 e^{i\theta})+
        C\cos^2(\theta-\phi),\…` |
| nodes-rb | 87 | `no. 76` | extended 46.2 pt into the outer margin | 46.2 | `s_j=1-2j/N,\quad E_j=(Ns_j^2-1)/(N-1),\quad
 d_j=\sqrt{(j+1)(N-j)}/N\quad(0\le j<N),` |
| nodes-rb | 88 | `no. 79` | extended 8.6 pt into the outer margin | 8.6 | `P_{i+1}=(E_i-a s_i-e)P_i-b^2d_{i-1}^2P_{i-1},
   \qquad 1\le i\le N,\qquad P=P_{N+1}.` |
| nodes-rb | 122 | `no. 110` | extended 41.1 pt into the outer margin | 41.1 | `0\le \mathbb E_{p_\tau} f-R_f(m)\le R_{f,\tau}(m)-R_f(m)
\le m_f^{\rm ang}(h)+(\operatorna…` |
| overview | 4 | `no. 5` | extended 2.3 pt into the outer margin | 2.3 | `W=F'(s)\,X+\big(F(s)-sF'(s)\big)I_V,\qquad F'(s)=\exb,\quad F(s)-sF'(s)=\excnought` |
| overview | 6 | `no. 7` | extended 16.7 pt into the outer margin | 16.7 | `\roof_f(\rho)=\min\big\{\Tr(H_N\Gamma):\ \Gamma=\Gamma_N[\mu],\ \Gamma^{(1)}=\rho\big\},
 …` |
| rebit-paper | 10 | `eq-sdp` | extended 7 pt into the outer margin | 7 | `R_f(m)=\min\Bigl\{\hat f_0+2\operatorname{Re}\sum_{\ell=1}^k\hat f_\ell c_\ell\;:\;c_0=1,\…` |
| rebit-paper | 17 | `prop-disc` | extended 16.3 pt into the outer margin | 16.3 | `c_n=s_n+R_n\gamma_n,\quad\|\gamma_n\|\le1,\qquad
R_n=\frac{\det\mathbb T_{n-1}}{\det\mathb…` |

| document | pages | displays extended | displays reduced |
|---|---|---|---|
| dictionary | 17 | 2 | 0 |
| nodes-fd | 21 | 4 | 2 |
| nodes-rf | 61 | 6 | 1 |
| nodes-al | 47 | 10 | 8 |
| nodes-bo | 127 | 32 | 20 |
| nodes-sh | 50 | 7 | 5 |
| nodes-sy | 16 | 0 | 1 |
| nodes-an | 42 | 11 | 3 |
| nodes-co | 12 | 0 | 0 |
| nodes-rb | 170 | 8 | 0 |
| nodes-nv | 26 | 0 | 0 |
| summary | 10 | 0 | 0 |
| plan | 13 | 0 | 0 |
| overview | 14 | 2 | 0 |
| rebit-paper | 35 | 2 | 0 |
| rebit-summary | 4 | 0 | 0 |
