VERDICT: ACCEPT

# Review of rb-setup — round 1
Reviewer: Muse (muse-wonder-full-1.0). Author: Astra. Round 1 rule: ACCEPT because only minor issues and nits remain. No statement was found false.

## Blockers
None.

## Major issues
None.

## Minor issues (numbered; fix without another review)

1. **Minor — Statement 1, QED step: the attainment citation does not literally cover the circle.** [rf-duality]{.node} Statement 1(a,c) is about laws on all rays of $V$, so the words "argument … applied to the circle graph" carry the whole transfer. The transfer is sound, because the circle graph is compact and a real spectral decomposition gives a circle ensemble at every $m$, but the page should say that in one sentence, or cite the proof steps of Statement 1 there, instead of the statement number alone.
2. **Minor — Statement 2, steps ⟨1⟩1–⟨1⟩2 of its proof: the two reality steps are compressed past the point where the node's new content sits.** The node specialises [fd-ensembles]{.node} Statement 1, and its new claims are that everything can be taken real. The page should say that the density $Q$ of a real symmetric effect measure can be chosen real symmetric (its entries are ratios of real masses, as in the dictionary entry on measurements), so $P=\sqrt\rho\,Q\sqrt\rho/\operatorname{Tr}(\rho Q)$ is a real ray, that $\operatorname{Tr}(\rho Q)\ge\lambda_{\min}>0$ on $V$, so $q$ and $s$ have the same null sets, and that $M(B)^T=M(B)$ holds in the real eigenbasis because a real symmetric matrix stays symmetric there. Each point is one line, and together they are the proof that the bijection stays inside the real class.
3. **Minor — front matter `depends:` is incomplete, and the purification setup is fixed only inside the proof.** Step ⟨1⟩2 of Statement 1 cites [rb-toeplitz]{.node} Statement 2 (correctly: its $k=1$ case is $|c_1|\le1$), but that node is not in `depends:`. Statement 2 also speaks of "its purifying partner" without saying the partner is a copy of $V$ and the eigenbasis $e_a$ is chosen real; [fd-ensembles]{.node} fixes both, and [H2]{.usehyp} is the natural place to repeat it. Statement 2 should also invoke [H2]{.usehyp} by name, as Statement 1 of [rb-real]{.node} invokes its hypothesis.
4. **Minor — [H2]{.usehyp} leans on the dictionary for "density relative to its trace measure".** The dictionary entry on measurements defines it in elementary words, so this is allowed, but a half-line reminder ("the ratio of the effect's entries to the trace mass, on small events") would keep the node readable alone, in the style of [fd-ensembles]{.node}. The discrete case is already stated plainly, which helps.

## Nits

5. **Nit — letter $w$.** Statement 1 uses $w=e^{i\theta}$ for a rim point and Statement 2 uses $w_i$ for a weight. The subscript separates them, but $p_i$ for weights would remove the double use.
6. **Nit — closest prior result.** The Halvorson citation (Theorem 1, equation (6)) is right; I read it in the local copy. Cite the local copy under `refs/`, as [fd-ensembles]{.node} does, and not only the arXiv address, so rule 8 is visible on the page.

## The two standards
Elementary: every notion beyond linear algebra and probability is either defined here or is a dictionary entry named in `depends:`; the only compressed one is the measure density of finding 4. From the Book: see below.

## Is this the natural form?
Yes. The picture first (weights on a rim balancing at the state), then the first moment, then the event identity $\sqrt\rho\,M(B)\sqrt\rho=\int_B P\,dq$, is the memorable order, and it matches the register of the summary. The centre case $M_i=2w_iP(\theta_i)$ is rightly promoted out of the proof into the text, because $\sum_i w_ie^{i\theta_i}=0$ is what a reader will remember. One small gain is still available: box the event identity in Statement 2 as [fd-ensembles]{.node} boxes its equation, so the two nodes visibly state the same rule once over $\mathbb C$ and once over $\mathbb R$. The closing remark already says honestly what the labels add, so no restatement is needed.

## Checked
- Read [fd-ensembles]{.node} Statement 1 and [rf-duality]{.node} Statement 1 in full, the dictionary § "The rebit" and the measurement entry, and Halvorson Theorem 1 in the local copy. Statement numbers cited by the node exist and say what the node uses, subject to finding 1.
- Reran the author's check: `bin/light -- .venv/bin/python test/rebit/rb-setup/check.py` printed maximum absolute residual $1.51\times10^{-13}$, as the node quotes. It rewrote only the checkout field of its run file, which I restored from `HEAD`.
- Own code, from the statements alone and with no import from `src/`: `scratch/rb-setup-real-review/check_review.py` (output beside it). It built 60 random discrete laws (2 to 400 atoms, sparse weights, discretised densities, and tight clusters with $|m|$ up to $0.999981$), and for each one the mean matrix equalled $\rho(m)$, the effects $w_i\rho^{-1/2}P_i\rho^{-1/2}$ were positive, rank one, summed to $I_V$, and reproduced $w_iP_i$ under an explicit Kronecker-product Born rule on the purification (largest error $1.7\times10^{-14}$). In the inverse direction, 40 whitened real frames gave real rank-one measurements whose prepared rays were real projectors with barycentre $\rho$ and $c_1=m$, including pure $\rho$ (largest error $2.9\times10^{-15}$). The identity $\int|w-m|^2d\mu=1-|m|^2$ behind rim uniqueness held to $4.4\times10^{-16}$.
