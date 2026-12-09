VERDICT: ACCEPT

# Review of rb-closed — round 1

Reviewer: Muse (muse-wonder-full-1.0). Author: Astra, another provider.
Node: [rb-closed.md](/home/tobias/Projects/convex-roofs/nodes/rb-closed.md).
Check: [check_rb_closed.py](/home/tobias/Projects/convex-roofs/test/rebit/rb-closed/check_rb_closed.py)
and [check.json](/home/tobias/Projects/convex-roofs/runs/rebit/rb-closed/check.json).

I found no false numbered statement, and no blocker or major issue.
Every closed formula is true on the whole closed disc, because my own
grid programmes confirm the formulas at random states, at the centre,
on the polygon sides and on the rim. The proofs have the house format,
with named hypotheses and structured steps. The citations to accepted
nodes use the right statement numbers, so the dependence is sound.
What remains is minor and can be fixed without a second round.

## Findings

1. **[minor] Statement 2, proof at lines 115 and 124: three short
geometric facts are asserted, so the reader must supply them.**
The half-planes $s_j\le b_k$ meet in the polygon of minima, but the
text does not say that consecutive side lines meet at the minima and
that every minimum obeys every inequality. On a side, only its two
ends can carry weight, but the text does not give the one-line reason.
The other vertices have a smaller $j$-projection than $b_k$, so they
would pull the mean projection below $b_k$. Beyond a side, the text
says that only one side is possible and that its chord attains the
bound. It omits that $s_j>b_k$ forces the angle bound because
$s_j\le|m|$, and it omits that $m$ lies on the chord segment because
its sideways coordinate is at most $\sqrt{1-s_j^2}$.
*Fix:* add these three sentences, or split the step into sub-steps.
No statement changes, because each fact is true.

2. **[minor] Statement 3, proof at lines 159 and 172: the end cases
for uniqueness are compressed, so the argument at $x=0$ reads wrong.**
The slope $F'(0+)=0$ needs the limit $s\ln(1/s)\to0$, but the text
only cites an identity for $L(q)$. The step from positive derivatives
inside $[0,1]$ to strict convexity through the ends is also only
named. At the end, "equality in the second requires one sign" is not
the mechanism at $x=0$. There, equality in $F(\mathbb E|X_w|)=F(0)$
and strict increase of $F$ force $\mathbb E|X_w|=0$ directly.
*Fix:* add the limit, and treat $x=0$ in one separate sentence.
For $x\ne0$ the given equality argument is correct.

3. **[minor] Statement 4 and H5 at lines 182–190 and 217: the qubit
ensemble class is implicit, and the formation sentences sit outside
the statement.**
H1 defines only laws on the circle, so H5 should say in one sentence
that the qubit roof uses laws on the Bloch sphere with mean
$(z,x,0)$. The proof at line 217 then also claims the two-qubit
entanglement of formation on $\mathrm{span}\{|00\rangle,|11\rangle\}$.
That claim is not in Statement 4, and no hypothesis identifies the
logical Bloch coordinates or the value $\kappa=|x|$ that
[rf-flat](/home/tobias/Projects/convex-roofs/nodes/rf-flat.tex),
Statement 2, would need. The sphere argument in the same step does
prove the claim once the logical coordinates are named, because the
reduced eigenvalues are the two $Z$ probabilities.
*Fix:* add the ensemble sentence to H5. Move the formation sentences
to a short remark after the proof, with the logical identification,
or add that identification in the step.

4. **[minor] H3 at line 77: the symbol $\nu_j$ clashes with the
dictionary, so a reader can misread its type.**
The dictionary fixes $\nu$ as the invariant probability law on pure
states (`dictionary.tex`, "Invariant measure"). Here $\nu_j$ is a
root of unity. Rule 3 of `CLAUDE.md` asks for one meaning per symbol,
or for a declared local clash.
*Fix:* rename the normals, for example to $\zeta_j$, or declare the
local clash at H3. A related nit is at line 136. The node writes
$F(s)=h_2\bigl((1+\sqrt{1-s^2})/2\bigr)$, but the dictionary rate
function and `rf-flat` write the minus sign. The values agree by
$h_2(p)=h_2(1-p)$, so one parenthetical note at the definition
removes the apparent redefinition.

5. **[nit] Statements 1 and 4 at lines 46 and 190: "mixed state"
should be $ |m|<1 $ in words.**
The paragraph at line 30 gives the rim convention, so the claims are
true as read with that paragraph. But on the rim the line
$m+\mathbb R d$ meets the circle in one point, not in two ends.
*Fix:* write "at every state with $|m|<1$" in both places.

6. **[nit] Prior work and status wording at lines 225–227: two small
precisions.**
Uhlmann, *Roofs and Convexity*, Example 2.1, gives the general line
bundle in Eq. (6), but the parallel lines are Eqs. (8)–(9) and the
entropy is Eq. (10). I read these in the local copy, so "Eqs. (6)
and (10)" should become "Eqs. (6)–(10)". The other numbers are right:
Yu (2013), Eqs. (1) and (4), gives the Fisher normalisation and the
variance roof, and Wootters (1998), Eqs. (8)–(10), gives formation
through the concurrence. The parenthetical about `rb-shape` at
line 227 says "not yet reviewed in that form". At review time
`dag.md` records round 2 ACCEPT for `rb-shape`, with minors being
applied, so this parenthetical is stale.
*Fix:* widen the Uhlmann range, and drop or update the status
parenthetical. Status lives in `dag.md` in any case.

## Checked

1. **By hand, every proof.** For quadratics I checked
$\mathbb E f-u_f(m)=2\operatorname{Re}(\widehat f_2\mathbb E[(w-m)^2])$
and $\mathbb E|w-m|^2=1-|m|^2$, with equality exactly on the stated
chord direction. For $\cos k\theta$ I checked
$T_k'(b_k)=0$, $T_3''=24s$ and $T_4''=96s^2-16$ on $[b_k,1]$, so
$H(s)=T_k(\max(b_k,s))$ is convex and nondecreasing, and Jensen gives
the bound side by side. For the entropy I checked the derivative
algebra, the identity $L(q)-q=\int_0^q v^2/(1-v^2)\,dv$, and both
one-sided slopes. For the variance I checked the sphere identity
$|\mathbf a|^2-(\mathbf a\cdot\mathbf n_{zx})^2
=(a_zn_x-a_xn_z)^2+|\mathbf a|^2n_y^2$, and the Fisher step is
exactly [rf-ratio](/home/tobias/Projects/convex-roofs/nodes/rf-ratio.tex),
Statement 2. The contact use in Statement 2 is
[rb-toeplitz](/home/tobias/Projects/convex-roofs/nodes/rb-toeplitz.md),
Statement 4, first paragraph, and the flat-cost remark in
Statement 3 is `rf-flat`, Statement 1. All numbers match.

2. **Author's check, rerun.**
`bin/light -- .venv/bin/python -B test/rebit/rb-closed/check_rb_closed.py`
passes. It rewrote only `base_commit` in
`runs/rebit/rb-closed/check.json`, because HEAD had moved. Every
number reproduced exactly, and I restored the tracked file with
`git show HEAD:runs/rebit/rb-closed/check.json > runs/rebit/rb-closed/check.json`.
The numbers quoted in the node agree with the file: the largest
table error is $4.05\times10^{-15}$ over 577 states per cost in each
of the two solver tables. The grid excess for rotated quadratics is
$1.52\times10^{-5}$, and the chord cost error is
$8.88\times10^{-16}$. The author checker has no sphere programme for
the entropy half of Statement 4, so item 3 below adds one.

3. **My own attack code, no import from `src/` or from the author
checker:** [attack.py](/home/tobias/Projects/convex-roofs/scratch/rb-closed-review/attack.py),
output in
[out_attack.txt](/home/tobias/Projects/convex-roofs/scratch/rb-closed-review/out_attack.txt).
The oracle is a linear programme over atoms on 1440 angles, solved by
HiGHS. A grid programme restricts the laws, so its value lies above
the true roof. The formula must lie below it and close to it.
Command: `bin/light -- .venv/bin/python -B scratch/rb-closed-review/attack.py`.
Results: for 60 random quadratics at random states, at $0$ and near
the rim, the largest value of formula minus programme value was
$4.2\times10^{-11}$, at solver tolerance, and the largest grid gap
was $8.8\times10^{-5}$. The constructed quadratic chords attained
the formula to $2.7\times10^{-15}$ over 200 trials. For
$\cos3\theta$ and $\cos4\theta$, at the centre, on both sides of
every polygon side, in the caps and at random states, the grid gaps
were at most $2.2\times10^{-5}$ and $3.3\times10^{-5}$. On the rim
both formulas reproduce $\cos k\theta$ to $1.7\times10^{-15}$, and
the cap chords attain to $3.2\times10^{-15}$. For the entropy the
grid gap was at most $9.2\times10^{-6}$, with rim error
$8.4\times10^{-16}$. The two derivative formulas for $F$ matched
60-digit numerical differentiation to $4.7\times10^{-54}$ and
$4.7\times10^{-46}$, and $F'(1-10^{-12})$ matched $1/\ln2$. On the
sphere, with 6000 Fibonacci atoms, the variance and entropy formulas
never lay above the programme value, and the grid gaps were
$1.6\times10^{-3}$ and $2.0\times10^{-3}$, at the scale of that grid.
The spectral Fisher sum matched $(a_zx-a_xz)^2$ to
$1.8\times10^{-15}$, including pure states.

4. **Citations read locally.** Uhlmann Example 2.1, Eqs. (6)–(10),
in `refs/uhlmann-2011-roofs-convexity-1108.3218/paper.txt`; Yu
(2013), Eqs. (1) and (4), in
`refs/yu-2013-qfi-convex-roof-variance-1302.5311/paper.txt`;
Wootters (1998), Eqs. (8)–(10), in
`refs/wootters-1998-formation-quant-ph-9709029/paper.txt`. I also
read the cited statements in `rb-toeplitz`, `rf-ratio` and
`rf-flat` themselves, plus `dictionary.tex` § "The rebit" and
`rebit/summary.md` for the register. The node does not overclaim
novelty: it names Uhlmann for the chord and entropy constructions
and claims only the real slice with its unique law as its own.

## The two standards

**Elementary and self-contained: passes, with findings 3 and 4.**
The node uses only second moments, Jensen's inequality, two explicit
polynomials $T_3$ and $T_4$, and two derivatives. It never asks the
reader to know Chebyshev polynomials, because it writes the multiple
angle polynomials out. It names no theorem that it does not either
prove or cite to an accepted node by number. The picture and the
plain statement come first, as in `rebit/summary.md`, so the register
also passes. The only notions used without a local definition are
the qubit ensemble class and the formation identification of
finding 3, and each needs one sentence.

**From the Book: passes.** The statements feel inevitable, because
each one is the rim profile read along one drawn line. I would not
restate any numbered statement. The next section records the one
unification that the formulas suggest, as a remark for the author.

## Is this the natural form?

Yes. This is the memorable form of these formulas, because each row
of the opening table is an instruction that a reader can carry out
with a ruler. For a quadratic, $u_f(m)-2|\widehat f_2|(1-|m|^2)$
says that the harmonic extension is what a fair mixture of two
perpendicular chord laws costs, and that the best chord saves an
amount that grows with the mixedness $1-|m|^2$. That is the right
way to remember the number $2|\widehat f_2|$. For the polygons,
$R=\cos(k\arccos t_k)$ in Statement 2 is more memorable than the
polynomials $4t^3-3t$ and $8t^4-8t^2+1$ in the table, because it
says "clip the projection at the side, then read the rim profile".
The node already states it that way, so no change is needed. For the
entropy, $F(|x|)$ cannot be shortened. For the variance,
$(a_zx-a_xz)^2$ is the squared area of the parallelogram that the
observable direction and the Bloch vector span. That one phrase
could be added, because it makes the chord direction obvious: keep
the area coordinate fixed.

One suggestion, not a defect. The same clipped profile may well hold
for $\cos k\theta$ at every $k\ge2$, with a regular $k$-gon of
minima. This is numerical only, and I do not claim it as proved. In
[cosk_general.py](/home/tobias/Projects/convex-roofs/scratch/rb-closed-review/cosk_general.py)
the sampled values of $T_k''$ stayed positive on
$[\cos(\pi/k),1]$ for $2\le k\le20$, and the angle programme found
no counterexample for $k=5,6,7,8$ at eight random states each. The
brief for this node asks only for $k=3,4$, where $T_k''$ is a
one-line computation. If the general case is proved one day, its
natural home is `rb-shape`, and it would make Statement 2 here the
two worked examples of one rim-profile rule.
