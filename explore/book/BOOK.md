---
title: "Short proofs about convex roofs"
subtitle: "One definition and a dozen theorems, with short proofs"
pagetitle: "Short proofs about roofs"
docnumber: "CR 11"
version: "0.9"
date: "2026-12-22 (notes; nothing here is accepted)"
---

A mixed state can be prepared by drawing pure states at random, in many ways. If each pure state has a
cost, the *convex roof* is the least average cost over all preparations. This document collects the
shortest proofs we found about it in one afternoon. They were written by Claude Opus 5.6 and
refereed twice by another copy of the same model (`reviews/book-notes.md`, `reviews/book-notes-r2.md`; the corrections are applied). Section 7 had its own referee (`reviews/book-copies.md`). The paragraphs *Chords* and *Two bosons on a qubit* in Section 3 came last and have no referee's report. A second search on the evening of 22 December found two of the main statements in print, at the end of Section 2 and in Section 7. **No node of the project depends on them and none is accepted.** A first literature search of one hour
(`prior-work-A.md`, `prior-work-B.md`) found several of them in print, and we say so at each place. "Not found" below means not
found in that search. The
details, the numerical tests and the failed attempts are in the topic files of `explore/book/`.

## The definition

Let $f$ be a continuous cost on pure states. Extend it to all vectors by
$F(\psi)=\|\psi\|^2 f(\psi/\|\psi\|)$, so that $F(z\psi)=|z|^2F(\psi)$.

**Definition.** For a positive matrix $\rho$, $\;R_F(\rho)=\min\{\,\mathbb E\,F(\Psi)\;:\;\mathbb E\,\Psi\Psi^\dagger=\rho\,\}$, over
random vectors $\Psi$.

The roof is the least expected cost of a random vector with given covariance. (Here the *covariance* of $\Psi$ is
$\mathbb E\,\Psi\Psi^\dagger$; the mean is not subtracted.) There are no weights and
no normalisation. One lemma does the work of the unitary freedom of ensembles.

**Lemma.** For any matrix $K$, the random vectors with covariance $KK^\dagger$ are exactly the
$K\Xi$ with $\mathbb E\,\Xi\Xi^\dagger=1$.

*Proof.* $K\Xi$ has covariance $KK^\dagger$. Conversely, let $\Psi$ have covariance $KK^\dagger$. It lies in the
range of $K$. Put $\Xi=K^{+}\Psi+N$, where $K^{+}$ inverts $K$ on its range and $N$ is independent, centred, with
covariance the projector onto $\ker K$. Then $K\Xi=\Psi$ and $\mathbb E\,\Xi\Xi^\dagger=1$. ∎

*Two consequences.* Filters are a change of variables: $R_F(K\rho K^\dagger)=R_{F\circ K}(\rho)$ for every matrix $K$, invertible
or not. And two states can be prepared together: if $\rho=KK^\dagger$ and $\sigma=LL^\dagger$, then every preparation
$\Psi=K\Xi$ of $\rho$ has a partner $L\Xi$ that prepares $\sigma$, with $\mathbb E\langle \Psi|L\Xi\rangle=\operatorname{tr}K^\dagger L$, which can be
made equal to the root fidelity $\operatorname{tr}|\sqrt\rho\sqrt\sigma|$.

*On the circle.* For a random point $\Psi$ of the plane, read as a complex number, the Bloch vector is
$\mathbb E\,\Psi^2$. In the chart $\Psi=(1,T)$ a state is the mean and the variance of a random number $T$, and
Chebyshev's inequality is the value of a roof, for a cost that is the indicator of an open interval (lower semicontinuous, not
continuous).

## Two costs at once

**Theorem.** *Let $f$ and $g$ be any two continuous functions on pure states. Every mixed state is a mixture of
pure states on which $f$ is constant and $g$ is constant.*

So every mixed state, of any number of parties, is a mixture of pure states that agree in two continuous
entanglement measures, whichever two are chosen. If $g$ is an energy $\langle H\rangle$, its constant is $\operatorname{tr}\rho H$: every state is
a mixture of pure states of equal energy and equal entanglement.

*Proof.* Put $F=(f,g)$ and let the triangle $D$ contain all its values.

1. A nonempty half-space of pure states, $S=\{\langle A\rangle\le 0\}$, has no holes of dimension 0 or 1. Write $\psi=u+v$, $v$ in the
span of the positive eigenvectors. Shrinking $v$ to $0$ stays in $S$ and ends in the pure states of a subspace, which
form a connected and simply connected space.
2. Suppose the theorem fails for $\rho$. Then for every $c\in D$ a plane separates $\rho$ from the compact set
$\{F=c\}$: there is $h_c(\psi)=\langle H_c\rangle-\operatorname{tr}\rho H_c$ with $h_c>0$ on $\{F=c\}$. The same $H_c$ serves nearby $c$, and
the good $H_c$ form a convex set, so a partition of unity makes $c\mapsto H_c$ continuous. By compactness
$h_{F(\psi)}(\psi)\ge\delta>0$ for all $\psi$.
3. There is a continuous $c\mapsto s(c)$ from $D$ to pure states with $h_c(s(c))<\delta$. Cut $D$ into triangles so small
that $h_c$ changes by at most $\delta/4$ within each. At each corner choose $s(c)$ with $h_c(s(c))\le0$, which exists because $h_c$
has mean $0$ in every preparation of $\rho$. Fix a corner $v$ of an edge or triangle. By step 1, $s$ extends over the edge inside
$\{h_v\le\delta/4\}$, and then over the triangle inside $\{h_v\le\delta/2\}$. So $h_c(s(c))\le3\delta/4$ everywhere.
4. The map $c\mapsto F(s(c))$ sends the triangle $D$ to itself. By Brouwer's theorem it has a fixed point $c$. The state
$\psi=s(c)$ has $F(\psi)=c$, so $h_c(\psi)\ge\delta$ by step 2 and $h_c(\psi)<\delta$ by step 3. ∎

*The idea.* If every value could be cut off by a plane, one could choose a state on the wrong side of
each plane, continuously, because half-spaces of pure states have no small holes.

*Sharp.* Three functions are too many: the three Bloch coordinates are constant together only on a pure
state. Over real amplitudes the number is one, over quaternions four: the number of real parameters
in an off-diagonal entry. For two levels the theorem follows from that of Borsuk and Ulam, applied to the chords
through the state, and two pure states suffice.

**For expectation values there is a count.** *A state of rank $r$ is a mixture of $r$ pure states, each with the same
$\langle A\rangle$ and $\langle B\rangle$ as $\rho$.*

*Proof.* The states on the support of $\rho$ with these two means form a compact convex set. Take an extreme point
$\sigma$, of rank $s$. The Hermitian matrices on its support have $s^2$ parameters, and the means and the trace are three
conditions. If $s\ge2$, then $s^2>3$ and $\sigma$ could be moved both ways. So $\sigma$ is pure. Subtract from $\rho$ the largest
multiple of $\sigma$ that leaves a positive matrix. The rank drops by one and the means of the rest are unchanged.
Repeat. ∎

*Known.* The decomposition into states with two given means is in Léka and Petz (2013, proof of Theorem 3.1), who lower the
rank step by step, and in Weis and Shirokov (arXiv:2003.14302, Corollary 11), by the argument about faces used here. The count $r$ is a corollary of Damm and Faßbender (arXiv:1910.08813, Proposition 13(b)). For two arbitrary continuous functions the theorem is a corollary of Kumar and Wolf (arXiv:2607.23066, July 2026, Theorem 1): if $r$ is prime, then $r$ pure
states suffice. A state of any rank can be regarded as a limit of states whose rank is the next prime, so fewer than $2r$ suffice. For one function $r$ states always suffice (Yamabe and Yujobo, 1950). What we did not find in print is the proof
above, the quaternionic case, and $r$ states when $r$ is not prime. A paper of Crabb and Jaworowski (2009) is still unread.

*Lean.* For complex amplitudes the theorem is proved in Lean, with at most $r^2$ states and by a different argument: duality, the codimension three of the Hermitian matrices with a repeated eigenvalue, and Brouwer's theorem for the
state of the largest eigenvalue (`nodes/ln-core.md`, Statement 8).

## Two urns

Let the cost be a sum of squares, $f=\sum_k\langle A_k\rangle^2$. (Every cost of degree two in $|\psi\rangle\langle\psi|$ is one, up to a
constant.) Take $N\ge2$ bosons, with complex amplitudes, in a state $G$ with one-particle density $\rho$, and let $\bar A_k$ be the average of $A_k$ over the particles. Draw
two particles and measure $A_k$ on both. *With replacement* the mean product is $\langle\bar A_k^2\rangle$. *Without replacement* it is the
two-particle energy of $f$; call its least value $L_N(\rho)$.

**Theorem.** *Drawn with replacement, no bosons get below the roof. Drawn without replacement, the best bosons are at or
below it:*
$$L_N(\rho)\;\le\;R_f(\rho)\;\le\;\sum_k\langle\bar A_k^2\rangle_G\quad\text{for every }G\text{ of density }\rho .$$

*Proof.* The first inequality: mixtures of condensates $u^{\otimes N}$ reach the roof. For the second, the roof is the largest
$\operatorname{tr}W\rho$ (a supremum) over Hermitian $W$ with $\langle W\rangle_u\le f(u)$ for all $u$. Fix such a $W$. It is enough that
$H=\sum_k\bar A_k^2-\bar W$ has no negative eigenvalue on the symmetric space. Let $\Psi$ be its ground state there, with energy $b$,
and $u^{\otimes N}$ the condensate nearest to $\Psi$. Their overlap is not zero, because condensates span the symmetric space. Write $[X]=\langle u^{\otimes N}|X|\Psi\rangle/\langle u^{\otimes N}|\Psi\rangle$.

1. Moving $u$ a little does not change the overlap to first order, so a one-particle operator sees only the
condensate: $[\bar B]=\langle B\rangle_u$.
2. Rotating $u$ by $e^{-itA/N}$ cannot increase the overlap. To second order in $t$ its squared modulus is multiplied by
$1+t^2(\langle A\rangle_u^2-\operatorname{Re}[\bar A^2])$. So $\operatorname{Re}[\bar A^2]\ge\langle A\rangle_u^2$.

Hence $b=\operatorname{Re}[H]\ge\sum_k\langle A_k\rangle_u^2-\langle W\rangle_u\ge0$. ∎

*The gap.* The two ways of drawing differ only when the same particle is drawn twice. Counting those draws gives
$$0\le R_f-L_N\le\frac{\operatorname{tr}(\rho\sum_kA_k^2)-R_f(\rho)}{N-1},$$
with no dimension in it. The numerator is the largest average variance of a preparation.

**One ensemble for all squares.** *For every $N$-boson state $G$ of density $\rho$ there is one preparation $\Psi$ of $\rho$ by unit vectors
with $\mathbb E\langle A\rangle_\Psi^2\le\langle\bar A^2\rangle_G$ for all observables $A$ at once.*

*Proof.* The quadratic forms $A\mapsto\mathbb E\langle A\rangle_\Psi^2+(\text{a nonnegative form})$, over all preparations by unit
vectors, are a closed convex set, since these preparations form a compact set. If
$A\mapsto\langle\bar A^2\rangle_G$ were outside, a linear functional would separate it. That functional is bounded below on the
nonnegative forms, so it is nonnegative there and has the form $q\mapsto\sum_kq(A_k)$. This contradicts the theorem for $\sum_k\langle A_k\rangle^2$. ∎

**Chords.** On a qubit one can write this ensemble down, and the inequality becomes an equality. *Let $G$ be a state of $N$ bosons on a qubit whose
density $\rho$ has Bloch vector $r$, $|r|<1$. There is one preparation $\Psi$ of $\rho$ with*
$$\operatorname{Var}_G(\bar A)=\Bigl(1+\frac{2}{N(1-|r|^2)}\Bigr)\operatorname{Var}\langle A\rangle_\Psi\quad\text{for all }A\text{ at once.}$$

*Proof.* Let $C$ be the covariance matrix of the averaged Pauli matrices $\bar X,\bar Y,\bar Z$ in $G$. The total spin is $N/2$, so
$\bar X^2+\bar Y^2+\bar Z^2=1+2/N$ and $\operatorname{tr}C=1-|r|^2+2/N$. Draw a random line through $r$, along an eigenvector of $C$ with probability eigenvalue over trace. It
meets the sphere in two points. Go to one of them, with the probabilities that have mean $r$. The variance along the line is the product of the two segments of the
chord, and that is $1-|r|^2$ for every chord through $r$ (Euclid). So the ensemble has covariance matrix $(1-|r|^2)\,C/\operatorname{tr}C$. ∎

*Consequence.* The covariance matrices of preparations of $r$ are exactly the matrices $P\ge0$ with $\operatorname{tr}P=1-|r|^2$. So for a quadratic cost
$f(v)=v\cdot Kv+k\cdot v$ on the sphere, $R_f(r)=f(r)+(1-|r|^2)\,\lambda_{\min}(K)$, and one chord along the lowest eigenvector of $K$ is optimal. This is
T. J. Osborne's formula for mixtures of rank two (quant-ph/0203087, Theorem 1).

*Two bosons on a qubit.* For $N=2$ there is one preparation with $\mathbb E\,\varphi(\langle A\rangle_\Psi)\le\langle\varphi(\bar A)\rangle_G$ for all $A$ and
all $\varphi$ for which $\varphi$ and $\varphi''$ are convex, for example $x^4$ and $e^x$ (`ensemble.md`, Theorem 2). By the next theorem this cannot hold for every $N$. A proof that it fails for every $N\ge3$ is written and not refereed (`nodes/bk-chords.md`, Statement 5).

**Only squares.** *Let $\varphi$ be convex on the line and grow at most exponentially. Suppose no bosons, in any number, get below the roof
of $\sum_k\varphi(\langle A_k\rangle)$ when $\langle\bar A_k^2\rangle$ is replaced by $\langle\varphi(\bar A_k)\rangle$, for all finite families of
qubit observables. Then $\varphi$ is a polynomial of degree at most two.*

*Idea of the proof* (whole proof: `urns.md`, Theorem 2). Near $J_x=0$ a large spin is a particle on a circle. A
suitable family $A_k$ is constant along the circle for condensates, but the bosons see a small potential $\cos\theta$, left over because
position and momentum do not commute, and a particle on a circle lowers its energy in such a potential. For smooth $\varphi$ this puts the
bosons below the roof unless $3\varphi''\varphi''''\ge4(\varphi''')^2$ wherever $\varphi''>0$. That says that $(\varphi'')^{-1/3}$ is concave there. It
cannot become infinite at a finite point, so $\varphi''>0$ everywhere or nowhere, and a positive concave function on the whole line is constant. ∎

*Sharp.* One qubit, $N$ even, $f=\langle Z\rangle^2$, $\rho=1/2$: an urn with $N/2$ balls of each colour. With replacement the mean product is
$0$, the roof. Without, it is $-1/(N-1)$.

*On the circle* the second inequality is false: $x^2+z^2=1$ on the rim, but the real state
$(|y_+\rangle^{\otimes N}+|y_-\rangle^{\otimes N})/\sqrt2$, $N\ge3$, has density $1/2$ and $\langle\bar X^2+\bar Z^2\rangle=2/N$. Real bosons see the
roof over complex amplitudes.

*Known.* The nearest condensate is the idea of Jeronimo, Wu and Xu (arXiv:2608.02590). The rotation in step 2 replaces their
estimate. The second inequality is a short corollary of their Lemma 3.3; we did not find it stated. Which covariance matrices occur in *Chords* is known (Fialkow and Nie, arXiv:0908.3230,
Theorem 4.7). We did not find *One ensemble*, the equality in *Chords* and *Only squares* in print.

*Lean.* The two inequalities, the gap, *One ensemble*, *Chords* and *Two bosons on a qubit* are proved in Lean (`nodes/ln-urns.md`). Nobody has yet compared the Lean statements with this text.

## Coins

Let $h$ be the entropy of a coin in bits, and $E(s)=h\big(\tfrac12(1+\sqrt{1-s^2})\big)$, which is increasing and convex.
Let $\rho$ be a state on the span of $|00\rangle$ and $|11\rangle$, and $s=2|\langle00|\rho|11\rangle|$.

**Theorem.** *Let $N$ bosonic pairs have density $\rho$, and let $K$ be the number of pairs found in $|11\rangle$. Then*
$$N\,E(s)-\log(N+1)\;\le\;\min\,\mathbb E\log\binom NK\;\le\;N\,E(s),\qquad E_F(\rho)=E(s).$$

*Proof.* Measure every pair in the basis $|00\rangle,|11\rangle$. This gives a word $w$ of $N$ bits. Bosons make words with the same
count equally likely, so $H(w)=H(K)+\mathbb E\log\binom NK$, and $0\le H(K)\le\log(N+1)$.
*Below.* Read the bits in order. Given the earlier bits, the next pair has a density matrix with diagonal $(p,1-p)$ and
off-diagonal entry $c$, $|c|\le\sqrt{p(1-p)}$. So its bit has entropy $h(p)\ge E(2|c|)$. The average of $c$ is
$\langle00|\rho|11\rangle$. By convexity $H(w)\ge N\,E(s)$.
*Above.* The two pure states with off-diagonal entry $\langle00|\rho|11\rangle$ prepare $\rho$. Take the same mixture of their
condensates. Given the choice, $w$ is a sequence of $N$ independent coins of entropy $E(s)$, and words with the same count are
still equally likely. So $\mathbb E\log\binom NK\le H(w\,|\,\text{choice})=N\,E(s)$.
*Formation.* A pure state on the span with off-diagonal entry $c$ has entanglement $E(2|c|)$. By convexity every preparation
of $\rho$ costs at least $E(s)$, and the two pure states above cost $E(s)$. ∎

*The idea.* The entropy of a coin sequence is the entropy of its count plus the logarithm of a binomial
coefficient, and the count is worth only $\log(N+1)$. The number $\log\binom NK$ is the entanglement that Alice and Bob share once $K$ is known,
so formation is what bosons cannot avoid sharing. The same argument with Young diagrams is in the accepted node
`rb-formation`. *Known.* The bound with $\log(N+1)$ is a corollary of two known facts (Vidal, Dür and Cirac, quant-ph/0112131, Eqs. (16) and (19); Bennett and others, quant-ph/9511030, Eq. (8)). *Lean:* both bounds (`nodes/ln-density.md`; the statement is not yet compared with this text).

## Fidelity is the pairing

For a lower semicontinuous cost $F>0$ (the value $+\infty$ is allowed) put
$F^*(\psi)=\max_\varphi|\langle\varphi|\psi\rangle|^2/F(\varphi)$. Let
$S_{F^*}$ be the concave roof of $F^*$, the greatest average.

**Theorem.** *For every $\rho$,* $\displaystyle\;\max_{\sigma\ne0}\frac{\operatorname{Fid}(\rho,\sigma)}{R_F(\sigma)}=S_{F^*}(\rho).$

*Proof.* Let $R_F(\sigma)$ be finite, $\Phi$ optimal for $\sigma$, and $\Psi$ its partner for $\rho$ from Section 1 with
$\mathbb E\langle\Phi|\Psi\rangle=\sqrt{\operatorname{Fid}}$. By Cauchy and Schwarz
$$\sqrt{\operatorname{Fid}}=\mathbb E\langle\Phi|\Psi\rangle\le\mathbb E\sqrt{F(\Phi)F^*(\Psi)}\le\sqrt{R_F(\sigma)\,S_{F^*}(\rho)} .$$
For equality start from $\Psi$ optimal for $S_{F^*}(\rho)$, and let $\Phi$ be the maximiser belonging to $\Psi$, scaled so that
$F(\Phi)=\langle\Phi|\Psi\rangle=F^*(\Psi)$. Let $\sigma$ be the covariance of $\Phi$. Any joint pair has
$|\mathbb E\langle\Phi|\Psi\rangle|\le\sqrt{\operatorname{Fid}(\rho,\sigma)}$, so $\sqrt{\operatorname{Fid}}\ge S_{F^*}(\rho)$, while
$R_F(\sigma)\le\mathbb E F(\Phi)=S_{F^*}(\rho)$. ∎

*Known.* Up to normalisation this is a theorem of Streltsov, Kampermann and Bruß (arXiv:1006.3077, Appendix A, Theorem 2): the greatest
fidelity of $\rho$ with a member of a convex set is a concave roof. Regula (arXiv:1707.06298, Proposition 23) restates it with gauges. Apply it to the set $R_F\le1$. Their case is $F=\|\psi\|^2$ on product
vectors and $+\infty$ elsewhere: the greatest fidelity of $\rho$ with a separable state is the concave roof of the greatest overlap with a
product state. For $F=\langle A\rangle$, $A>0$, one gets
$\operatorname{Fid}(\rho,\sigma)\le\operatorname{tr}(\rho A^{-1})\operatorname{tr}(\sigma A)$, the easy half of Alberti's formula.

**The slope.** *Let $\rho$ have full rank, let $F$ be differentiable, and let $\Psi$ be an optimal preparation. Then
$\|\nabla R_F(\rho)\|^2=\mathbb E\,\|\nabla F(\Psi)\|^2$, the slope of $R_F$ being taken over all
positive matrices, not only those of trace one, in the Bures distance $\min\|L-K\|_2$.* (On states of trace one subtract
$4R_F(\rho)^2$ from the right side.)

*Proof.* Let $H$ be the best quadratic form below $F$, so $R_F(\rho)=\operatorname{tr}H\rho$. The function $F-\langle\cdot|H|\cdot\rangle$ is nonnegative and
vanishes at $\Psi$, so $\nabla F(\Psi)=2H\Psi$ and $\mathbb E\|\nabla F(\Psi)\|^2=4\operatorname{tr}H^2\rho$. The values of $\Psi$ span the
space, so this fixes $H$. A convex function with one supporting plane is differentiable, so $R_F$ has the slope of
$\sigma\mapsto\operatorname{tr}H\sigma$. And $4\operatorname{tr}H^2\rho$ is the squared slope of
$\sigma\mapsto\operatorname{tr}H\sigma$ at $\rho$ along $\sigma=LL^\dagger$, $\rho=KK^\dagger$, with distance $\|L-K\|_2$. ∎ We did not find this formula in print.

## Formation has no steep places

Let $\sin A=\sqrt{1-\operatorname{Fid}(\rho,\sigma)}$, and let the systems be $m\times n$ with $m\le n$.

**Theorem.** *For $m\ge2$,* $|E_F(\rho)-E_F(\sigma)|\le(\log_2m+1)\,\sin A$ *bits, and the constant $\log_2m$ is not enough.*

*Proof.* Let $G(\psi)=\|\psi\|^2(S(p)-c)$, with $p$ the Schmidt probabilities of $\psi$, $S$ in nats and $c$ a constant. Its gradient has
length at most $\Lambda\|\psi\|$, $\Lambda=\max_p2\big(\sum_ip_i(\ln\tfrac1{p_i}-c)^2\big)^{1/2}$.
Prepare $\rho$ optimally by vectors $\psi_k$, and $\sigma$ by their partners $\varphi_k$. The lists $(\psi_k)$ and $(\varphi_k)$ are two
unit vectors at angle $A$. Follow the great circle from one to the other and let $g(\theta)$ be the total cost. Since $G$ is
homogeneous of degree two, its gradient has component $2g$ along the vector and $g'$ along the motion, so
$$g'^2+4g^2\le\Lambda^2 .$$
So $2g/\Lambda$ is the sine of an angle that turns with speed at most $2$. After the arc $A$, $g$ has changed by at most
$\Lambda\sin A$. It remains to
choose $c$. With $c=\tfrac12\ln m-1$ an elementary inequality gives $\Lambda\le\ln m+2$, that is the constant $\log_2m+2.89$. The better choice of $c$ gives
$\Lambda\le\ln m+\ln2$. For this the greatest value over $p$ is reduced by hand to one variable, and then to 74 inequalities in one variable, one for each
$m\le74$ and one for all $m\ge75$. These are checked with interval arithmetic (`lipschitz_interval.py`), and again by a second program in
integer arithmetic (`lipschitz_check.py`).
*Not enough.* Between nearby pure states with the same Schmidt bases the slope of $E_F$ reaches
$2\max_p(\operatorname{Var}_p\ln\tfrac1p)^{1/2}$ nats, which exceeds $\ln m$ for every $m\ge2$ (`lipschitz.md`). ∎

*Two qubits.* The exact constant is $1.9123$ bits, twice the maximum of $z/\cosh z$, in bits.

*Known.* The best uniform bound we found is Wilde's (arXiv:1909.01755, Corollary 2): $\delta\log_2(m-1)+h(\delta)$ for
$\delta\le1-1/m$, where by our reading of the proof $\delta$ may be $\sin A$. It is better than ours at large distance; ours is smaller up to $\sin A=0.50,\,0.73,\,0.77$ for
$m=2,10,1000$. A bound without remainder, proportional
to the angle and also proved along a great circle, is in Liu, Kanitschar, Arqand and Tan (arXiv:2210.04874, Theorem 1) for a conditional
entropy. From it we infer one for $E_F$ with $2\log_2m$ in place of our constant, for $m\ge5$. Tan and Tan (arXiv:2610.25299, October 2026, Corollary 2) improve it, and
$(\log_2m+2)A$ follows from theirs. The slope between pure states is in Reeb and Wolf (arXiv:1304.0036, Theorem 8).

*Since then.* The draft `nodes/bk-steep.md` has the least possible constant for every $m$ and a bound for $E_C$ whose constant depends only on the local dimension. Its first review asked for corrections, and not all are made.

## One pure state decides

The *entanglement cost* is $E_C(\rho)=\lim_n\frac1nE_F(\rho^{\otimes n})$, which is also the infimum over $n$. It can be smaller than $E_F$
(Hastings). The *density* of a state of $n$ pairs is the average of its $n$ one-pair reduced states.

**Theorem.** *$E_C(\rho)<E_F(\rho)$ if and only if, for some $n$, a single pure state of $n$ pairs with density $\rho$ has entanglement
below $n\,E_F(\rho)$.*

On the left are mixtures that reproduce all of $\rho^{\otimes n}$, for $n\to\infty$. On the right there are no copies, no mixture and no limit.

*Proof.* Let $V$ be the support of $\rho$ and $F(\chi)=\|\chi\|^2E(\chi/\|\chi\|)$, $E$ the entanglement.

*If the costs are equal, no pure state is cheaper.* Now $E_F(\rho^{\otimes n})=n\,E_F(\rho)$ for all $n$. Let $H$ on $V$ and $M$ on $V^{\otimes n}$
be the best quadratic forms below $F$ for $\rho$ and $\rho^{\otimes n}$. A product of $n$ independent optimal vectors for $\rho$ is optimal for
$\rho^{\otimes n}$, so $F-M\ge0$ vanishes there together with its gradient along $V^{\otimes n}$. For unit vectors
$\nabla F(\psi\otimes\varphi)=\nabla F(\psi)\otimes\varphi+\psi\otimes\nabla F(\varphi)$, and the factors lie in $V$. Projecting on $V^{\otimes n}$, we see
that $M$ and $\sum_kH_k$ agree on these products, which span $V^{\otimes n}$. Hence $M=\sum_kH_k$. If $\chi$ has density $\rho$, then $E(\chi)\ge\langle M\rangle_\chi=n\operatorname{tr}H\rho=n\,E_F(\rho)$.

*If copies are cheaper, some pure state is.* Let $E_F(\rho^{\otimes m})<m\,E_F(\rho)$, with an optimal preparation by finitely many
states $\chi_i$ of probability $p_i$ and density $\rho_i$, which lives on $V$. For large $N$ take $\lfloor p_iN\rfloor$ blocks in the state $\chi_i$. Their one-pair states add up to
$mN\rho-D$, where $D\ge0$ has an integer trace $t$ that stays bounded. With $r$ the rank of $\rho$, the matrix $D+r\rho$ is positive,
with rank at most $t+r$ and trace $t+r$, so it is a sum of $t+r$ projectors on unit vectors (Schur and Horn). Put $t+r$ further pairs in these states. The product of everything is a pure state of $mN+r$ pairs with density
exactly $\rho$, and its entanglement is at most $N\,E_F(\rho^{\otimes m})$ plus a constant. ∎

*The idea.* Where formation is additive, the supporting plane for $n$ pairs is the sum of the one-pair planes, and a sum of one-pair observables
sees only the density. In the language of bosons and lattices: formation is mean-field theory, and mean field is exact if and only if no correlated pure state
of the same density has lower energy.

*Consequence.* A pure state that is symmetric under exchange of its $n$ pairs has entanglement at least $n\,E_F(\rho)-O(\log n)$ for $\rho$ of full rank, and
$n\,E_F(\rho)-o(n)$ always (`formation.md`). So when additivity fails, states of density $\rho$ that save a fixed amount per pair are never symmetric for large $n$.

*Not empty.* Hastings and Shor give two states whose formation is not additive, and a locally flagged mixture of the two is one state with
$E_C<E_F$ (Fukuda and Wolf, arXiv:0704.1092, Proposition 4). How large $n$ must be is not controlled.

*Known.* The first half is Pomeransky's theorem (quant-ph/0305056, Section IV). In the second half the content is the word *pure*: the
mixture $\rho^{\otimes n}$ is itself a state of density $\rho$. The closest in form is Shirokov (quant-ph/0308168, Theorem 2), with ensembles in place of one
pure state. We did not find the statement in print, in a dozen searches (`reviews/book-copies.md`, which also refereed the proof).

**Only the density matters.** *The entanglement cost of $\rho$ is the least entanglement per pair (an infimum) of a pure state of many pairs with density $\rho$.*

This is a corollary of a theorem that several groups posted in the week of 15 December 2026: *a state $\omega$ of two pairs with one-pair states $\rho_1$ and $\rho_2$ has
$E_C(\omega)\ge E_C(\rho_1\otimes\rho_2)$* (Schmitt, arXiv:2612.24962; Mazzola, Renner and Sutter, arXiv:2612.25104; Wyderka and others, arXiv:2612.27106; Lami and others, arXiv:2612.29274; none is refereed yet).

*The corollary.* Let $\chi$ be a pure state of $n$ pairs with density $\rho$. Permute its pairs at random. The mixture costs at most $E(\chi)$, because $E_C$ is convex, and all its one-pair states
are $\rho$. By the theorem it costs at least $n\,E_C(\rho)$. So $E(\chi)\ge n\,E_C(\rho)$. The block construction above gives the other direction. ∎

*The idea of the theorem, after Schmitt.* If the cost is additive on a product $\sigma_1\otimes\sigma_2$, then no correlated state with these one-pair states is cheaper. (This is Pomeransky's
argument, carried from $E_F$ to $E_C$.) Now take two copies of $\omega$ and exchange their second pairs. Both groups are then in the state $\rho_1\otimes\rho_2$, and on two equal states the
cost is additive. So $2E_C(\omega)\ge2E_C(\rho_1\otimes\rho_2)$.

The theorem of this section is then a corollary as well. Its own proof needs no limit. We had sketched the statement by a longer route before we found these papers (`density.md`).

## Inscribed discs and four vertices

For real amplitudes a state is a point $x$ of the unit disc and a cost is a function $f(\theta)$ on its rim.

**Theorem.** *Let $f''+f$ be bounded below, and add a constant to $f$ so that $f''+f\ge0$. Then $f$ is the support function of an
oval $O$, and the roof at the centre is the radius of the largest disc in $O$. The roof at $x$ is the largest $r+c\cdot x$ over discs
in $O$ with centre $c$ and radius $r$.*

*Proof.* The roof at $x$ is the largest value at $x$ of an affine function below $f$ on the rim. The function
$r+c\cdot(\cos\theta,\sin\theta)$ is the support function of the disc with centre $c$ and radius $r$, and one convex set lies in another
exactly when its support function is nowhere larger. If $r<0$, then $r+c\cdot(\cos\theta,\sin\theta)\le f$ says that
$c$ is within $|r|$ of a point $c'$ of $O$. The disc of radius $0$ at $c'$ gives $c'\cdot x\ge c\cdot x-|r|$, at least as much. ∎

**Theorem.** *Let $f$ have three continuous derivatives. Between any two neighbouring members of an optimal preparation, $f'''+f'$
changes sign from minus to plus, unless $f$ is affine on the arc between them. So $f'''+f'$ changes sign at least four times, for every $f$ that is not affine.*

*Proof.* In the chart $\psi=(1,t)$ put $\phi(t)=F(1,t)$. Then $\phi'''=8(f'''+f')/(1+t^2)^2$, because both sides are
third-order operators with the same leading coefficient, and both vanish on $1,\cos\theta,\sin\theta$, that is on $1,t,t^2$. Let $q$ be the best affine function, a quadratic in $t$. Then $\phi-q$ is nonnegative between the
two members, not identically zero, and vanishes at both with its first derivative. So its second derivative has integral $0$ and is nonnegative at both ends.
It must go down and come up again, and its third derivative is $\phi'''$. The members of the best preparation of the centre
leave at least two arcs, and ups and downs alternate. (If the contacts fill an arc, see `circle.md`.) ∎

*Known.* This is the four vertex theorem. The count of polygons that follows from it is Bose's (1932), as reported by Ghomi
(arXiv:1501.07626, opened).

## Sticks

**Theorem** (Uhlmann 2000; Wootters 1998 for two qubits). *Let $F(\psi)=|\psi^{T}T\psi|$ with $T$ symmetric, $\rho=VV^\dagger$,
and $s_1\ge s_2\ge\dots$ the singular values of $V^{T}TV$. Then $R_F(\rho)=\max(0,s_1-s_2-s_3-\cdots)$.*

*Proof.* By Takagi's form and the lemma, $F(\Psi)=|\sum_ks_kx_k^2|$ with $\mathbb E\,xx^\dagger=1$. Its mean is at least
$\mathbb E(s_1|x_1|^2-\sum_{k>1}s_k|x_k|^2)=s_1-s_2-\cdots$. Now take $x_k=\pm e^{it_k}$ with independent random signs. The signs
disappear from $x_k^2$, so the cost is always $|\sum_ks_ke^{2it_k}|$. Turn the sticks $s_k$ so that they close to a polygon, or, if the first
is too long, turn all others against it. ∎

With $T=\sigma_y\otimes\sigma_y$, two qubits are separable exactly when their four sticks close. The step to $E_F$ needs one more line,
because these vectors have equal $F$ and not equal length. Let $\rho=VV^\dagger$ have trace one, $V$ with four columns, and let
$C=s_1-s_2-s_3-s_4>0$. Choose a unitary $W$ so that $Y=VW$ has
$Y^{T}TY=D=\operatorname{diag}(s_1,-s_2,-s_3,-s_4)$. The real symmetric matrix $D-C\operatorname{Re}Y^\dagger Y$ has trace zero, so it has
zero diagonal in some real orthonormal basis. That basis gives a preparation by states of concurrence exactly $C$. If the sticks close,
random signs already give concurrence $0$.

## What a roof is

**Theorem.** *On the states, the roof is the only continuous convex function that equals $f$ on pure states and is
straight in some direction at every mixed state.* (Straight: affine on a segment with the state inside it.)

*Proof.* The roof has these properties. It is convex, since preparations can be mixed. It is lower semicontinuous, since the
preparations form a compact set, and upper semicontinuous, since $\sqrt\rho\,\Xi$ with a fixed $\Xi$ prepares nearby states at nearby
cost. It is affine on the hull of an optimal preparation. Let $S$ be another such function, $\rho$ a
state, and $\ell$ an affine function with $\ell\le S$ and equality at $\rho$, on the support of $\rho$. The set $\{S=\ell\}$ is compact and convex. An extreme
point of it is pure, since at a mixed one $S-\ell$ would vanish on a whole segment. So $\rho$ is a mixture of pure states with
$S=f=\ell$, and $S(\rho)$ is the average of $f$ over them, at least the roof. A convex function equal to $f$ on pure states is at most the
roof. ∎

*Known.* This is the local form of a characterisation of Uhlmann; the accepted node `an-equation` proves a stronger
version.

## What turned out false

- *Random signs give states of equal concurrence.* They give vectors of equal $F$ but different length. This was
  the orchestrator's error.
- *The best quadratic form below the cost always exists.* It can fail at states without full rank.
- *Section 3 for all convex functions, $\sum_k\varphi_k(\langle A_k\rangle)$, instead of squares.* It passed about 2,600 random tests and is
  false. Take two bosons on a qubit in the state $(|{+}{-}\rangle+|{-}{+}\rangle)/\sqrt2$, the four observables $tX\pm Y$, $tX\pm Z$ and
  $\varphi=|\cdot|$. With replacement the mean cost is $4/\sqrt{1+t^2}$, which is small for large $t$. The roof is $2$ (`urns.md`). Small numbers of
  bosons mislead: for $\varphi=x^4$ our search found the first failure at $N=80$, for $e^x$ at $N=2000$, but the drafts `bk-urns` and `bk-chords` show failures from $N=8$ and $N=3$ on. For at most two observables it is
  true for every convex $\varphi$, by Section 2 and Jensen's inequality.
- *Every average between the convex and the concave roof is reached with $r$ states.* Not for the cost $xyz$ at the centre of the Bloch ball.
- *A random Gaussian preparation is within a constant factor of the best.* It can be infinitely worse. Against the
  dearest preparation, for costs $|\psi^{T}T\psi|$ and rank $r$, the sharp factor is $\int_0^{\pi/2}\sin^r t\,dt$ (`hunt.md`).

## Open

- In Section 3, the largest number of bosons for a single cost such as $x^4$. In dimension three and more, is there one preparation with
  $\operatorname{Var}_G(\bar A)\ge(1+\frac2N)\operatorname{Var}\langle A\rangle_\Psi$ for all $A$?
- Section 2 with $r$ states: known for $r$ prime. For prime powers a proof is written and not refereed (`nodes/bk-rstates.md`). The first open case is $r=6$, where by the same draft seven states are enough.
- Prior work: Crabb and Jaworowski (2009) for Section 2. The searches are in `explore/prior-art/wave-08.md`.
