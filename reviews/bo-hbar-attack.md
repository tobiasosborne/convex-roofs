# Attack on bo-hbar (wave 3, draft `nodes/bo-hbar.tex` as of 11:23Z)
Attacker: Claude Opus 5.5. My scripts are in `scratch/attack-bo-hbar/` and share no code with
`test/bo-hbar/`. Run each one from the repository root as `bin/light -- .venv/bin/python scratch/attack-bo-hbar/<file>`.

**Summary.** None of the five Statements is false. I checked every proof step by hand and found no
gap in any Statement. I checked every constant by hand and numerically. The bound in 5(2) is valid
for every N ≥ 1 and is asymptotically attained at N = 1 as s → 0, so its constant cannot be lowered.
The sharp limit (s/2)√(s+1/2) is correct. The C/N bound of 5(4) holds in 2048 cases with r = 3 and
mixed multi-indices.

Two claims in the remarks are wrong:
- the qubit count does not fix the normalisation of the area form (F1);
- "sharp rate for all normally ordered polynomials" is not proved, and it fails literally (F2).

There are also dictionary clashes, notably `U_N` and `Ω` (F3).

**Process note.** The author's check script overwrites `runs/bo-hbar/check_bo-hbar.{txt,json}`
every time it runs, with a new git hash and timing. My rerun at 11:29Z did this by accident. Before
the rerun the files were identical to `HEAD`, and I restored them byte for byte with
`git show HEAD:<path> > <path>`. `git status` was clean afterwards. A reviewer who reruns the script
will dirty the shared checkout in the same way (see F12).

---

## F1 — **false** (remark "Is this the natural form?", lines 402–404): the qubit count does not fix c
The remark makes two claims:
- any pair (cΩ, c·ħ_eff) satisfies Dirac's rule equally well (true);
- "the qubit count N+1 ≈ Ω-area/2πħ is what fixes c = 1" (false).

The count is invariant under the joint scaling. With cΩ the Bloch sphere has area 2πc, and
2π·(cħ_eff) = 2πc/N, so the ratio is N whatever c is. The same holds for the zoom of Statement 5(5):
cΩ(u/√N, u'/√N) = (c/N)·2 Im⟨u,u'⟩ = (cħ_eff)·(dq∧dp), which is again consistent with an oscillator
at ħ = 1. In general, only the ratio Ω/ħ_eff = N·2 Im⟨·,·⟩ has meaning. The choice c = 1 is a
convention: either the dictionary's ħ_eff = 1/N or plan item D1's Ω = 2 Im⟨·,·⟩.

The convention is worth stating honestly. The dictionary's distance has dist(z, (z+u)/‖z+u‖)² =
‖u‖²/(1+‖u‖²) ≈ ‖u‖², so its metric on tangent vectors is Re⟨u,u'⟩. The area form that goes with
that metric (with J = i) is Im⟨u,u'⟩ = Ω/2, under which the Bloch sphere has area π and ħ would be
1/(2N).

**Fix:** say that Dirac's rule fixes Ω/ħ_eff = 2N·Im⟨·,·⟩ and that the split is the dictionary's
convention ħ_eff = 1/N. The same correction applies to the introduction (lines 14–16), "shows that
ħ_eff = 1/N is the Planck constant for which Dirac's rule … holds": this is true given Ω, and only
given Ω.

## F2 — **false** (overclaim; Remark "What is known and what is new", lines 373–374, and Check, line 397): "the sharp rate 1/N … for all normally ordered polynomials"
Statement 5(4) is an upper bound only. Nothing in the node proves a lower bound for any matrix
element, and the claim fails as stated:
- For v = v' = 0, the condensate maps exactly to the vacuum under U_N, so B^n|z_*;N⟩ = 0 for |n| ≥ 1.
  The error is then identically 0 for every pair (m, n).
- For m = n = 0 and v = v', the error is also identically 0.

Sharpness is proved only for the states (5(2), for s > 0). For matrix elements it is numerical. My
r = 3 runs give N·error settling to constants for three mixed monomials:

| v, v' | (m, n) | N·err at N = 100 | N = 400 | N = 1600 |
|---|---|---|---|---|
| (0.6, 0.4i), (−0.3+0.5i, 0.9) | ((1,0),(0,1)) | 0.14683 | 0.14705 | 0.14711 |
| (1.2, −0.7i), (0.2, 1.1+0.4i) | ((1,0),(0,1)) | 0.59749 | 0.59750 | 0.59749 |

This is evidence, not proof. **Fix:** "sharp for states; O(1/N) with explicit constants for
matrix elements, and N·error converging to a nonzero constant in every generic case computed".

## F3 — **standards** (rule 3, dictionary clashes)
- `U_N` is already the dictionary's level minimum U_N(f;ρ) (Level minima; also in the table of
  clashes, line 366). The node uses it for the excitation map and proposes a dictionary entry
  "Excitation map U_N" without flagging the clash.
- `Ω` is already the dictionary's label space or outcome set (Labelled decomposition, Measurement).
  The proposed entry "Area form Ω" clashes with it.
- `A_M(s)` clashes with the dictionary's A_ℓ (one-slot-traceless operators). `η_j` clashes with
  η_N. `B_k` clashes with B_N (Berezin), with B in `bo-freebose` and with B in the Gram certificate.
  The node flags only the B clash.
- `s = ‖v‖²` and the symbol `s_N` both appear in this node. `h` is used both for a function and for
  the coefficients h_j.
- `(j)_M` is redefined at line 218. It is the dictionary's counting notation (N)_k: cite it, don't
  redefine it.
- "The dictionary's Berezin kernel" (line 349): the dictionary defines no kernel, only
  B_Nf = s_N(T_N f). Also, the kernel D_N|⟨z;N|w;N⟩|² is D_N times the *squared modulus* of the
  overlap; "the square of the overlap" is loose.

## F4 — **gap** (minor; Statement 5(5) versus Remark "Why this is the classical limit", lines 345–347)
The remark says "the pure states near z_* become the flat phase space C^{r−1} … with ħ = 1". The
node proves the form only at v = 0. The one-line exact formula at a general v is:

N·(pullback of Ω under v ↦ ẑ_N(v))(u,u') = 2 Im[ ⟨u,u'⟩/(1+s/N) − ⟨u,v⟩⟨v,u'⟩ / (N(1+s/N)²) ]

This equals 2 Im⟨u,u'⟩ + O(s/N). I checked it against finite differences to 1e-10
(`pullback.py`). Adding it would make "become flat" a statement, at the same rate 1/N as the rest
of Statement 5.

## F5 — **nit** (Statement 5(2)): "the rate is sharp" needs v ≠ 0
The limit is 0 when s = 0, where the two states are equal (the node says "the vacuum if v = 0" only
in 5(1)).

## F6 — **nit** (Statement 2, step ⟨1⟩3)
The statement gives Heisenberg's equation at every t, but the proof differentiates only at t = 0.
Add "and at every t by the group law" (or write the derivative of dΓ(A_t) directly).

## F7 — **nit** (novelty, line 372): "the reduction of the (r−1)-mode limit to one mode (Statement 5(1))"
This is a rotation of the transverse basis (the condensate of z_*+v/√N lives in Sym^N span{z_*, v}).
It is not a contribution. Item 4 does not even use it when v and v' point in different directions,
since the proof bounds each norm separately. I'd drop it from "what this node adds".

## F8 — **nit** (citation, step ⟨1⟩4 of Statement 5)
Nam–Seiringer print U_N a_m† a_0 U_N† = a_m† √(N−N_+) (`refs/nam-2014-…/paper.txt`, lines 250–257).
The node uses the adjoint, U_N a_0† a_m U_N† = √(N−N_+) a_m. Say "the adjoint of". The other
citations match their local sources:
- Lieb–Solovej 2015, eq. (10), with their N, M being our r, N.
- Lieb–Solovej 2012, eq. (2): (2J+1)/4π.
- Lieb–Solovej 2012, Appendix A: the scaling (2/J)^{1/2}, the finite-rank ρ of (31), and no rate.

## F9 — **standards** (minor)
These notions are used without being defined on the spot:
- Var_μ(y_A) in 3(3): the meaning is clear, but the notation is local and undefined.
- "Dominated convergence" (step ⟨1⟩3 of Statement 5): beyond the stated prerequisites, though
  standard. The domination is written out, which suffices.
- "Normally ordered": used as a title only, since the formula B^{†m}B^n is given.
- "Quantum central limit": named in passing in the Book remark.

Everything else is defined or is a literature name given in passing: Fubini–Study, Kirillov–Kostant,
Holstein–Primakoff, Glauber.

## F10 — **constant** (5(2), informational: tight, not wrong)
The bound e^{s²/4N}·A_0(s)/N with A_0 = (9s⁴/16 + s³ + s²/2)^{1/2} holds in every case I swept:
- s ∈ {0.01, 0.3, 1, 3, 6, 10, 20}, with N = 1..40 and N = 80, 160, 320, in 40-digit arithmetic
  directly from the binomial coefficients of z^{⊗N} (`s5sweep.py`);
- 21 full r = 3 two-mode cases (`s5.py`).

The minimum of bound/distance is 1.0013, at N = 1 and s = 10⁻³. At N = 1 the ratio is
≈ 1 + (4/3)s → 1: the j = 2 term |h_2 − g_2| = g_2 saturates the step ⟨1⟩2 estimate. So A_0
cannot be lowered uniformly in N. The sharp limit is right in all cases:

| s | predicted limit (s/2)√(s+1/2) | N·dist at N = 100 | N = 1000 | N = 10000 |
|---|---|---|---|---|
| 0.5 | 0.25 | 0.2500043 | 0.25000004 | 0.25 |
| 3 | 2.806243 | 2.771558 | 2.8027392 | 2.8058923 |
| 10 | 16.201852 | 15.427358 | 16.124807 | 16.194155 |

In r = 3, for v = (0.6, 0.4i), N·dist = 0.262575 at N = 200 against the limit 0.262587. I also
verified the identity (J(J−1))² = (J)_4 + 4(J)_3 + 2(J)_2 and the Poisson sum A_0 to 1e-14.

## F11 — **constant** (5(4), informational: holds)
I computed the matrix elements directly from occupation vectors of Sym^N C³ and the definition
B_k = a_1† a_k/√N, without U_N and without Φ_L (`s5me.py`). The setup:
- (v, v') ∈ {((0.6, 0.4i), same), ((0.6, 0.4i), (−0.3+0.5i, 0.9)), ((1.2, −0.7i), (0.2, 1.1+0.4i)),
  ((0,0), (0.8, 0.8i))};
- N ∈ {1, 2, 3, 4, 6, 10, 30, 100};
- all 64 pairs of m, n from {(0,0), (1,0), (0,1), (1,1), (2,0), (0,2), (2,1), (3,0)}.

That is 2048 cases, including L > N, where B^n = 0 and the left side is |target|. There are 0
violations. The minimum of bound/error is 6.24 (N = 100, v = v' = (0.6, 0.4i), m = 0, n = (2,0)).

I also checked the hand-derived steps behind the bound:
- B^n ↦ a^n Φ_L(N_+), with the shifts N_+ − i, i = 1..L, from moving each √(1 − N_+/N) to the right.
- The adjoint step is valid because Φ_M is real on the range that survives a^m.
- 1 − Φ_L ≤ Lj/N.
- ∏_k (n_k)_{m_k} ≤ (|n|)_M.
- The three Poisson-moment bounds.
- The two exponentials, e^{s²/4N} and e^{s'²/4N}. The stated bound uses e^{(s²+s'²)/4N} on both
  terms, which is valid but slightly loose on the second.

The 5(3) mean δ_kl − (δ_kl s + v̄_l v_k)/(N+s) matches to 2e-15 for complex v in r = 3, including
off-diagonal k ≠ l.

## F12 — **nit** (check coverage and process)
- The author's 160 matrix-element cases are all one-mode (qubit). In the multimode case of 5(4)
  only B_2†B_3 is checked (4 cases). F11 covers the rest.
- Statements 3 and 4 are checked only for a qubit. My r = 3 float checks (`s234.py`, N ∈ {1, 2, 3, 5, 8},
  random Hermitian A, B, H, seed 7) agree to ≤ 7.3e-15 for:
  - the commutator;
  - exact motion e^{it dΓ(H)} dΓ(A) e^{−it dΓ(H)} = dΓ(A_t);
  - mean and variance;
  - overlap (1 − dist²)^N;
  - the mixture variance of 3(3), for a two-point μ.
- The script `test/bo-hbar/check_bo-hbar.py` rewrites `runs/` on every run. Suggest a flag, or
  writing to a temporary path unless asked, so that reviewers don't dirty the shared checkout.
  Apart from the first line (hash and time), the rerun reproduces `runs/bo-hbar/check_bo-hbar.txt`
  exactly, and every number in the node's Check paragraph matches it. "160 matrix elements" is
  8 monomials × 2 pairs × 10 values of N, confirmed in the json.

## Checked and found correct (no finding)
- **1(1)–(3):** phase invariance; Ω(u, iu) = 2‖u‖²; X_{y_A} = −i(A − y_A)z; and
  {y_A, y_B} = y_{−i[A,B]}, including the sign conventions. On the oscillator chart,
  Ω = dq∧dp, X_p = ∂_q and {q, p} = 1, which is consistent with Heisenberg's dA/dt = (i/ħ)[H, A].
- **1(4):** Ω = ½ sinθ dθ∧dφ, total 2π; and {n_x, n_y} = 2n_z, recomputed in (θ, φ) coordinates.
- **2–4:** all steps, including the Robertson equality case and the qubit north-pole example.
- **5(1):** the coefficient c_{N,j}/j!, checked against the multinomial expansion.
- **5(2):** the bounds of ⟨2⟩1–⟨2⟩3, including j > N, where j(j−1)/(2N) ≥ (N+1)/2 ≥ 1; the moment
  computation; the pointwise limit g_j(s² − j(j−1))/4; and the domination by e^{s²/4}.
- **5(3):** the commutator, and U_N B_k U_N† = √(1 − N_+/N) a_k.
- **5(5)** at v = 0.
- **The volume (2π)^{r−1}/(r−1)! and the product ∏_j(1 + j/N)** in "Not proved here": correct
  (twice the Kähler form of the metric Re⟨·,·⟩, whose volume is π^{r−1}/(r−1)!). It is correctly
  marked as not proved.
- **Citations:** the node cites only `fd-fock` (accepted), and the dictionary entries it uses exist.
