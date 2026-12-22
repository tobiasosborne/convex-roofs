# Review of bo-dictionary — round 1
Reviewer: Claude Opus 5.6 (a fresh instance of the author's model; the node stays `draft` whatever the verdict)
Verdict: FIX NEEDED

One sentence is false as written (row 8), and one "wanted" statement is excluded by a node the row itself cites (row 11(b)).
The labels of the other rows are right, with two hypotheses to add (rows 4 and 15). Every repair is a text below.

## Blockers
None. The repairs are local.

## Major issues

**M1. Row 8 is false when `E_C(ρ) = 0`.** The row says that the price is a ground energy "only after two limits, taken in the
right order" and that "$N$ must grow exponentially in $n$". By `bo-limits` 2 the two orders agree exactly when `E_C(ρ) = 0`, and
by `bo-limits` 4(iv) every sequence `N(n)`, a constant one included, then works. On the disc this is the whole diameter
`x = 0`. The necessary exponent in 4(ii) is `2E_C(ρ)`, which is 0 there. Replace the paragraph by:

> \paragraph{8. Cost.} \emph{The price per copy of making many copies of $\rho$ is a ground energy after two limits: first many
> bosons, then many copies per boson. If the price is not zero, the other order gives the wrong answer.}
> $\EC(\rho)=\lim_n\frac1n\lim_NL_N^S(\rho^{\otimes n})$, while the other order always gives $0$ (\texttt{bo-limits}~2, with
> \texttt{in-ecost}). If $\EC(\rho)>0$ and the two limits are taken together, $N$ must grow at least exponentially in $n$, with
> exponent at least $2\EC(\rho)$ (\texttt{bo-limits}~4(ii)). If $\EC(\rho)=0$ every choice of $N(n)$ works
> (\texttt{bo-limits}~4(iv)). \emph{Not said:} that the cost is the energy of one gas of pairs: here a particle is a block of
> $n$ pairs.

**M2. Row 11(b): the operation that is "wanted" cannot exist in general.** The text asks for a quantum operation on `N` bosons
"that acts on the one-particle state as the given measurement". Take `N ≥ 2` and let `N` bosons come out at each outcome. On a
condensate `P^{⊗N}`, outcome `x` must leave bosons whose one-particle state is the pure state `Φ_x(P)`. A state of `N` bosons with
a pure one-particle state is the condensate of that state. So the operation is the one-particle rule
`P^{⊗N} ↦ q_x(P) Φ_x(P)^{⊗N}`. `bo-locc` 5, in its accepted part, says that this rule is a quantum operation only when every
Kraus matrix is a multiple of an isometry. I also checked this numerically at `N = 2` with `k = diag(1, 1/2)`: linear relations among the
`P^{⊗2}` are violated by 0.029.
What can be open is an approximate version, or one that keeps a random number of bosons. For the second there is an exact
one-particle rule. Alice measures her half of every boson, one boson is picked at random, and the bosons with the same outcome
as the picked one are kept. The outcome `y` and the state of the picked boson are then distributed as for one measured particle,
for every bosonic state (by hand, and at `N = 3` on a random entangled state, error `6e-17`). What the kept bosons yield was not
examined. Replace "\emph{Wanted:} a quantum operation … mean Schur yield." by:

> With $N\ge2$ bosons kept at every outcome, no quantum operation can act on the one-particle state exactly as such a
> measurement does, unless each Kraus matrix is a multiple of an isometry. On a condensate it would have to be the one-particle
> rule, because bosons whose one-particle state is pure form a condensate. \emph{Wanted:} quantum operations on $N$ bosons,
> built from local operations on the halves and classical messages, that act on the one-particle state as the given
> measurement and do not raise the mean Schur yield, both up to errors that vanish as $N$ grows; or the same with a random
> number of bosons kept.

**M3. Row 11(b): "monotone only up to an error" rests on a passage marked †.** `bo-locc` 6 proves an upper bound: the mean level
after the measurement is at most the level before plus an error that vanishes. That the levels are not exactly monotone is
shown only by the example at `N = 3`, which is marked † and not accepted. Replace "and the finite levels are monotone only up to an
error that vanishes (\texttt{bo-locc}~6)" by:

> and the finite levels do not rise on average by more than an error that vanishes as $N$ grows (\texttt{bo-locc}~6; whether
> they can rise at all is not settled by an accepted passage)

In the same sentence, after "on all of $A\otimes B$" insert "(with $\dim B\ge2$)", which is the hypothesis of `bo-locc` 5.

**M4. Row 4 says more than its nodes.** `bo-lift` 2 identifies the witness with a field on bosons for a cost that is a polynomial
of degree at most `N`. The row has no such hypothesis, stands next to the formation row, and is marked theorem. For the entropy
the witness exists (`rf-duality` 3), but no cited node says that it is the field of the `N`-boson problem. What is true there
follows from `rf-duality` 2: at full rank on `V`, the level has an optimal field of its own. The sentence that the
two fields differ has no source; `rb-bosons` 5 gives one. Replace the paragraph by:

> \paragraph{4. Witnesses.} \emph{For a polynomial cost, the price list that proves a mixture cheapest is the external field that
> holds a gas of condensates at density $\rho$.} \texttt{rf-duality}~3 (every continuous cost has such a price list) and~4 (it is
> unique up to a constant, for a differentiable cost); \texttt{bo-lift}~2 (it is a field on $N$ bosons, for a cost of degree at
> most $N$). \emph{Not said:} the same for the entropy. There the $N$-boson problem of row~3 has a best field of its own
> (\texttt{rf-duality}~2), and no node here compares it with the price list of formation. \emph{Not said} either, that the field
> chooses the mixture. It fixes the allowed orbitals, not their weights, and an allowed orbital may never be used
> (\texttt{rb-shape}~1). At finite $N$ the best field for all states differs in general from the one for condensates: for the
> cost $z^2$ and $N=2$ the level depends on $x$ in part of the disc and the roof does not (\texttt{rb-bosons}~5, 
> \texttt{rb-shape}~4). ``Chemical potential'' is a name for this multiplier.

In the table, row 4, second column: "witness (best linear lower bound), polynomial cost".

**M5. The words of the table are not explained.** The reader of `CLAUDE.md` knows no quantum Shannon theory. The italic sentences are
good, but the table and the "Not said" parts use, without a definition: condensate, one-particle state, Schur yield, formation,
cost, distillable entanglement, witness, Kraus matrix, Fisher information and `\FQ`, `L_N^S`, `M_N`, roof. The brief makes an
undefined notion a major issue. After the paragraph "Marks" insert:

> \textbf{Words.} A \emph{condensate} is $N$ bosons in one orbital, $P^{\otimes N}$; the \emph{one-particle state} $\Gamma^{(1)}$
> of a state $\Gamma$ of $N$ bosons is what is left of it when all but one are discarded, and we also call it the density. A
> \emph{cost} $f$ gives a number to each pure state; its \emph{roof} $\roof_f(\rho)$ is the least mean cost over the ways of
> mixing $\rho$. The entanglement of a pure state of $AB$ is the entropy $S$ of Alice's half, and the \emph{entanglement of
> formation} $\EF$ is its roof. A \emph{Bell pair} is $(\ket{00}+\ket{11})/\sqrt2$. The \emph{entanglement cost} $\EC$ is the
> number of Bell pairs per copy that Alice and Bob use up to make many copies of $\rho$ by local operations and classical
> messages, and the \emph{distillable entanglement} is the number per copy that they can get back, both with an error that tends
> to zero. If Alice measures how her $N$ halves behave under permutations (for qubits, their total spin), the two share a
> number of Bell pairs that depends on the outcome; $M_N$ is the observable that reads this number per boson, its mean is the
> \emph{Schur yield}, and $L_N^S(\rho)$ is its least value over all $\Gamma$ with $\Gamma^{(1)}=\rho$. A \emph{witness} is a
> Hermitian matrix $W$ with $\Tr(WP)\le f(P)$ for every pure $P$: a price list that no pure state undercuts. A measurement with
> outcomes $x$ is given by its \emph{Kraus matrices} $K_x$, $\sum_xK_x^\dagger K_x=I$: outcome $x$ turns $\rho$ into
> $K_x\rho K_x^\dagger$ up to normalisation. For an observable $A$ the \emph{quantum Fisher information} $\FQ(\rho,A)$ is four
> times the roof of the variance of $A$ (\texttt{in-yu}).

## Minor issues and nits

m1. **Two accepted results have no place.** (a) `bo-toeplitz` 2 covers every continuous cost, the entropy included, so row 2 is
not confined to polynomials in the limit. At the end of the first sentence group of row 2 (after "(limit, with rates).") insert:
> For any continuous cost the same limit holds with another energy operator, the average of $f(P)$ over the condensate
> measurement (\texttt{bo-toeplitz}~2); at finite $N$ it can lie on either side of the roof (\texttt{bo-toeplitz}~4).

(b) `sh-series` is only used for a negative. It carries a row. Table line:
> 17 & \raggedright entropy cut after $L$ terms & \raggedright interaction among $L+1$ bosons, built from exchanges of Alice's halves & \raggedright theorem & \raggedright \texttt{rb-shape} 4 ($L=1$) \tabularnewline

and paragraph:
> \paragraph{17. Entropies that a few copies can read.} \emph{If the series of the logarithm in $S(\sigma)$ is cut after $L$ terms,
> the result can be measured on $L+1$ copies, so it is the energy of an interaction among $L+1$ bosons.} For $L=1$ it is
> $(1-\Tr\sigma^2)/\ln2$, read by exchanging Alice's halves of two copies. \texttt{sh-series}, first three statements; the cut
> entropy is too small by at most $(k-1)/((L+1)\ln2)$, $k$ the rank of $\sigma$. On the circle, $L=1$ gives the roof
> $x^2/(2\ln2)$. \emph{Not said:} that a cut entropy is an entanglement yield. The sector form of the operator is known (van
> Cleemput, G\"uhne and Rico, cited there).

m2. **Row 15, label and missing statement.** "Identity" is right for the variance and the overlap (`bo-hbar` 3, 4). The words
"coherent state" in the table are carried by `bo-hbar` 5, which is a limit with rate `1/N`, not an identity. And "\emph{Not said:}
anything about dynamics" passes over `bo-hbar` 2. Mark: "identity; the oscillator limit is a theorem". Replace from "\texttt{bo-hbar}~3" by:
> \texttt{bo-hbar}~3 (variance $\Var_P(A)/N$) and~4 (overlaps) are identities; near one orbital the condensates tend to the
> coherent states of an oscillator, with an error of order $1/N$ (\texttt{bo-hbar}~5). In a one-body field each condensate
> moves as the classical point does, exactly (\texttt{bo-hbar}~2). \emph{Not said:} anything about motion or energy under an
> interaction.

m3. **Row 13, sign.** "Adding $\tau$ times an entropy" has the wrong sign for the words, and "sharpens" is not always true: for
`f = z²` at `I/2` the limit is uniform on the equator (`al-entropic` 5(a)). Replace the italic sentence by:
> \emph{Subtracting $\tau$ times the entropy of the law from the mean cost spreads the cheapest mixture out, and $\tau\to0$ leads
> back to the cheapest mixtures.}

In "\emph{To be proved:} for a cost $f\ne0$ and fixed $\tau$" write "for a polynomial cost $f$, $\rho$ of full rank on $V$ and fixed
$\tau$": `H_N` exists only for a polynomial. The statement passes one test: for `f = z²`, `ρ = I/2`, `τ = 0.3` the finite value is
0.21921 at `N = 1000` and the smoothed roof is 0.21979.

m4. **Row 3, one exception dropped.** `sh-series` needs a product and an entangled vector in the support. Replace "The entropy is
not a polynomial cost (…), so formation is not a mean-field energy of row~2." by:
> If the support of $\rho$ contains a product vector and an entangled one, the entropy is not a polynomial cost there
> (\texttt{sh-series}, ``No polynomial cost is the entropy''), so formation is not a mean-field energy of row~2.

And "Not said: equality at finite `N` for an entangled `ρ`" can be stronger: `bo-rate` proves that it fails at every `N`.

m5. **Row 7, table.** "not a least energy of this kind" is wider than `sh-rates-2` 5, which excludes roofs. Write "not a least mean over
mixtures of condensates".

m6. **Row 11, circle column.** `rb-symplectic` 4 and 6 say how a roof and its optimal chords move under a real filter, not that
formation does not rise; the circle paragraph of `bo-locc` is marked †. Write: "\texttt{rb-symplectic} 4, 6 (how the chords move;
not the monotonicity)".

m7. **Row 2, circle.** Rounding with real pure states only fails: some real state stays at distance at least 1 from every mixture
of real condensates at each `N` (`rb-bosons` 8). The limit is the roof over the sphere of the chosen operator. The paragraph in m8 says so.

m8. **The circle is cited, not written out.** `CLAUDE.md` asks for the statement on the circle "written out explicitly". After the table insert:
> \paragraph{The table on the circle.} A state is a point $m=z+\ii x$ of the disc and a pure state a point $e^{\ii\theta}$ of its rim.
> (1) An ensemble is a law on the rim with mean $m$. (2) For $\cos^2\theta$ the roof is $z^2$; at $m=0$ the $N$-boson energy is
> $-1/(N-1)$ or $-1/N$ (even, odd $N$). For all bosonic states the limit is a roof over the whole sphere of pure states, which
> agrees with the roof over the circle for a suitable choice of the operator (\texttt{rb-bosons}~8). (3) $\EF=F(\abs x)$ with
> $F(s)=h_2\big((1+\sqrt{1-s^2})/2\big)$. (4) The price list is a plane that touches the cost at the two ends of a chord, or at the
> corners of a polygon. (5) The entanglement of $e^{\ii\theta}$ is $F(\abs{\sin\theta})$. (6) A source with law $\mu$ has rate
> $\int F(\abs{\sin\theta})\,\dd\mu$. (7) See the row. (8, 9) $\EC=F(\abs x)$, and preparing copies together saves nothing. (10) The
> best Holevo quantity of the channel in \texttt{bo-holevo} is $h_2\big(\tfrac{1+z}2\big)-F(\abs x)$. (12) For $A=a_0I+a_zZ+a_xX$,
> $\FQ/4=(a_zx-a_xz)^2$. (13) The law at temperature $\tau$ is proportional to $e^{(b\cdot u(\theta)-f(\theta))/\tau}$,
> $u=(\cos\theta,\sin\theta)$, with $b$ fixed by the mean. (14) Along a chord the roof is straight; across it the curvature is that
> of \texttt{rb-analysis}~6.

m9. **The session's table, two rows unaccounted for.** The table in `Final_research_reply.md` has seven rows. "Pure signal ↔
condensate" and "optimal ensemble ↔ global minima of $f-\langle W\rangle$, with weights that reproduce $\rho$" are neither kept nor dropped.
Both are right. In "\emph{Kept:}" insert after "(1),":
> a pure signal as a condensate (1, 5), an optimal ensemble as the minima of the cost less the field, with weights that
> reproduce $\rho$ (4, by \texttt{rf-duality}~3(a)),

The list of dropped rows is right. The Hartree row does hold for polynomial costs, and the text says it fails for the entropy.
The four quantities in the last sentence come from `Bosonic_Shannon_Dictionary.tex`, not from the final reply; name the file.

m10. Row 9 could name `mc-bosons` 2: the entropy that the copies share is, on condensates and up to an error that vanishes with `N`,
the mean of an interaction between sites, and that operator is never negative.

m11. "Is this the natural form?": "Rows 2, 3, 4 and 10 add that correlations … save nothing in the limit" does not describe row 4.
Write "Rows 2, 3 and 10".

## The two standards
**Elementary.** Not met until M5 is applied. After it, each row's sentence can be read alone.
**From the Book.** The format (sentence, source, "Not said") is right, and the "Not said" parts are the best of the node. I agree with
its last remark: a shorter table would do. Rows 13 and 16 are names only and could move to a closing paragraph.

## Checked
Label of each row, against the status in `dag.md` and the statement itself:

| Row | Label in the node | Finding |
|---|---|---|
| 1 | identity | right (`fd-ensembles` first statement, `bo-lift` 1; `rf-fisher` 2(a) for `ρ^{⊗N}`) |
| 2 | identity; theorem | right for polynomials; m1, m7 |
| 3 | theorem | right; m4 |
| 4 | theorem | hypothesis missing: M4 |
| 5 | theorem | right |
| 6 | theorem | right (`sh-rates-2` 1 to 3, accepted; nothing rests on the rejected `sh-rates`) |
| 7 | theorem (negative) | right as a sentence; m5 for the table |
| 8 | theorem | false at zero cost: M1 |
| 9 | theorem; name analogy | right, given the cited theorems of Hastings and Shor, as the row says; nothing rests on the preprints |
| 10 | known identity; draft | right; `bo-holevo` r1 is ACCEPT and it stays a draft |
| 11 | (a) theorem; (b) open | (a) right; (b) M2, M3 |
| 12 | theorem | right, with "largest variance of the sum" and the strict drop for `N ≥ 2` (`rf-fisher` 1, 3(c)) |
| 13 | analogy | right; m3 |
| 14 | open | right (`bo-fluct`, `bo-omega`, `bo-doublet` are open) |
| 15 | identity | half: m2 |
| 16 | analogy | right (`sh-reference`, answer to (j): no) |

- Every node cited as carrying a row is `accepted` in `dag.md`. The drafts and open nodes are named as such.
- All statement numbers cited, for the general nodes and the `rb-*` nodes, were opened and exist, except the inputs below.
- Own code, `scratch/review-bo-dictionary/check.py`, output `check.txt` (numerical): row 7's strict inequality at 4000 random mixed states of the
  disc; the fields of row 4 (at `N = 2`, `(z,x) = (0.3, 0.8)` the level has slope 0.94 in `x`, the roof 0); M2 at `N = 2` and the
  random-number operation at `N = 3`; the claim of m3.
- **Not checked:** the proofs of the accepted nodes; the inputs `in-yu`, `in-mh`, `in-matsumoto07`, `in-devetakwinter`, `in-ecost`,
  `in-definetti`, `in-bogoliubov` in their sources (only their `dag.md` rows); whether the statement "to be proved" of row 13 is
  already in the literature.
