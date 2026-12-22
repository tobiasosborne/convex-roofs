# Response to the review of mc-free, round 1 (Part 1: Statements 1–9, 5a, headline)

Reviser: Claude Opus 5.6 (Anthropic), 2026-12-22. The author of the node is GPT-6.3 Astra. The review is
`reviews/mc-free.md` (Claude Opus 5.5, FIX NEEDED). **The revised text has not been reviewed.**

Line numbers are those of `nodes/mc-free.md` as left by this revision. Part 2 (Statements 10–16) is byte-identical
to the text at commit c30e031 (checked by script); its line numbers have moved. No statement was renumbered. Two
numbers were added, 2a and 4a, so every reference in Part 2 still points where it did.

## Read this first: two of the review's sentences were not adopted as written

Both came out of checking the literature sentences before using them. Source: Aubrun–Szarek–Ye, arXiv:1106.2264,
Theorem 2.3 and §7.2, with Nechita–Park, arXiv:2403.03667, Proposition 2.5 and Eq. (9). The review names neither.

1. **"In the large-dimension limit, the random channel is entanglement-breaking exactly when it is PPT"** (major
   1 (iii), and "From the Book"). True for the limiting *map* on the space of words. For the random channels themselves
   at large finite size the cited result contradicts it at large `k`. Aubrun–Szarek–Ye state that a random induced
   state on `C^k ⊗ C^D` with environment `m` is typically entangled for `m` below `(1−ε)s_0`, with
   `s_0 ≥ c_0 k² D` for `D ≥ k`. The Choi matrix of the random support is such a state up to an invertible local
   rescaling, so for `t > 1/(c_0 k³)` the support is typically not entanglement breaking. `t_P ≥ 1/(4k²)` is larger
   than that once `k > 4/c_0`. The review's hoped-for headline, "finite-size entanglement breaking up to `t_P`", is
   therefore not available at large `k`.
2. **"What is new is that Haar-random supports of a fixed small rank fraction are of this kind"** (major 1 (i), and
   the "genuinely new input (a)"). The same §7.2 gives `s_0 ≤ C_k D` at bounded `k`, hence some positive fraction, not
   specified, below which the supports are typically entanglement breaking. What the node adds is an explicit fraction.

Limits of this: §7.2 is an outline of a proof ("a result analogous to Theorem 2.3 holds"). I read the statement and
the outline and did not check them. The transfer to our supports is one paragraph, written out at line 795.

## Major issues

**1. What is old is not called old.** Repaired. Each source was opened first.

- *(i) Headline* (from line 12). The mechanism is named and credited to Vidal–Dür–Cirac. The sentence on what is new
  is changed as in point 2 above.
- *(ii) Statement 2* (line 307). Retitled "Known: a measurement pays for one site at a time". The statement says that
  the finite assertion is the Theorem of Vidal–Dür–Cirac, Eq. (12), proof Eqs. (13)–(21), restated as Zhao–Chen
  Lemma 3, and that the limiting one is the same proof on the word space. Checked: Eq. (12) is for an arbitrary
  partner `σ_ab`.
- *(iii) Statement 3* (line 445). Retitled. It is now the equivalence of (i) a measurement on the word space,
  (ii) `D ≥ 0`, (iii) `t ≤ t_P`. This is what the old proof showed; the only added line is that (i) gives (ii),
  which the old proof had in half a sentence. "What is old here" (line 465) identifies `D = k C^Γ` with
  Fukuda–Nechita Eq. (5.2) and the edge with their Eq. (10.2). "What it does not say" carries the caution of point 1.
  Checked: Theorem 10.1, Eqs. (10.1)–(10.2), Proposition 2.9, Eqs. (2.27)–(2.29); the edge identity to `10⁻¹⁴`, and
  against three finite supports (script below).
- *(iv) Statement 4* (paragraph "Old and new", line 620). The cost statement is credited to Vidal–Dür–Cirac and the
  certificate to Nechita, Proposition 7.1, Eq. (5). Checked: the proof there quotes Horodecki–Horodecki 1999 for the
  threshold `1/(k+1)`. I have not read that paper, and the node says so.
- *(v) Closest prior results.* Added: Fukuda–Nechita Theorem 8.4 with Remark 10.2 (identical copies, minimum, `k → ∞`
  after the dimension, `p ∈ [0,2]`); Hayden–Leung–Winter Table I with its star and its dimensions; Aubrun–Szarek–Ye;
  Nechita–Park. Also a record of what was searched, which the review asks for: three web searches and the papers named.

**2. Two undefined notions.** Repaired.

- *Law of two free projections* (line 661). Stated as an eigenvalue law of `pqp` on the range of `p`, with its
  interval and with when each atom occurs. The sum of projections in the `k = 2` step is treated the same way.
  Precision added: Eq. (2.27) is the law on the whole space, so the kernel of `p` has to be left out.
- *Contact vector* (line 278, and again in Statement 5a, line 962). Defined where first used. "Contact preparation"
  is gone.

## Minor issues

| # | Asked | Done |
|---|---|---|
| 1 | Give the Fock-space picture its own statement | Done: Statement 2a (line 369), with the three displayed rules, the qubit letters and the tree. The proof is moved from the first step of Statement 3 and spelled out. That step still names the letters, `L_a` and the action, because Part 2 cites Statement 3 for them. |
| 2 | Justify passing nested positive parts to the limit | Done by the Lipschitz argument: a new first step of Statement 1 (line 150). **New proof text, not yet reviewed.** It is also what Statements 5 and 5a now cite. |
| 3 | (moved to major 2) | – |
| 4 | Number the Bell comparison; say it is the conjugate pair | Done: Statement 4a (line 763). Its proof is unchanged. |
| 5 | Say what `(t_F, t_P]` is at finite size | Done with a correction (line 631). Fukuda–Nechita decide `t < t_P` and `t > t_P`. At `t = t_P` their limit is zero, so the interval is open at both ends. At large `k` part of it is typically *not* entanglement breaking, as above. |
| 6 | Statement 6: say "complex-linear" | Done in title and statement. The extra symmetry, complex conjugation, is stated and shown to leave `B` and `C` fixed (line 1119). **New proof text, not yet reviewed.** |
| 7 | Statement 7: call the lower bound known | Done, under its usual name, coherent information. No source is cited for it: Hayden–Leung–Winter refer to Devetak–Winter, which I have not read. |
| 8 | Statement 5: say how weak the gap bound is | Done: at most `R_K²/(n² log₂(k/η))`, from `(x−y)₊² − y² ≤ x²`. |
| 9 | Register | Partly. The two sentences quoted by the review are expanded into arguments, the long paragraphs of the opening section, Statement 4 and Statement 5a are split, and the tree is drawn in text. **Declined:** a drawn figure (it would need files outside the paths of this task) and a rewrite of the remaining proofs in the register of `rebit/summary.md`. |
| 10 | Why mixed atoms are harmless | Done, in Statement 1. |
| 11 | Rename `spatial` in `words.py`; footnote on `t_P(3) = t_L(2)` | Footnote added. **Rename declined:** `src/`, `test/` and `runs/` are outside the paths of this task. It touches `src/mc-free/words.py` (lines 22, 24, 113), `test/mc-free/test_free.py` (line 121) and the key in `runs/mc-free/words.json`. |

From "From the Book": moving Statement 5a before Statement 2 is **declined**. Its proof uses the eigenvalue edge of
Statement 4, and Part 2 cites the numbers. "Is this the natural form?" now says this and gives the equivalence of
Statement 3 as the natural statement, for the limiting map.

## New and not yet reviewed

1. Statement 1, first step (positive parts), line 150.
2. Statement 6, the paragraph on complex conjugation, line 1119.
3. "How far finite supports are entanglement breaking", line 795. It rests on the outline in Aubrun–Szarek–Ye §7.2.
   It is a paragraph and not a numbered statement; no other statement uses it.
4. Expanded but not new in substance: the proof of Statement 2a, positivity of `σ_ω`, and the clipping in
   Statement 5a.

## Checks

- `test/mc-free/test_free.py`: 9 passed, before and after the revision.
- `scratch/mc-free-r2/numbers.py`: the thresholds against `runs/mc-free/words.json`, all 13 table rows and the eight
  quoted run facts against `tables.md`. All agree. Recounted from `prices.json`: largest width 0.00087493, 9 draws
  passing the axis test, 364 pair starts, the seed convention.
- `scratch/mc-free-r2/check.py` (floating point): Statement 2a's rules against a finite Haar compression
  (`k = 2`, `t = 0.3`, `m = 500`, 72 random words up to length 6), largest difference 0.0027; the edge identities; the
  Lipschitz inequality on 2000 random pairs; the local rescaling of the Choi matrix to `10⁻¹⁵`.
- The node renders with the house renderer, into scratch: no unresolved reference and no warning about this node.

## For the orchestrator

- `refs/` on this machine lacks six sources that Part 1 links: Nechita 2018, Collins–Male, Zhao–Chen, Winter 2015,
  Nica–Speicher, Meckes–Meckes; also Collins–Fukuda–Nechita 1111.6269. I fetched the first three to check them, and the
  two new sources, into `scratch/mc-free-r2/dl/`, since `refs/` is not among this task's paths. They should be moved
  and indexed. The remaining four were not opened here, and their citations are unchanged.
- Links to Fukuda–Nechita 2014 and Belinschi–Collins–Nechita in Part 1 now use the folder names that exist here and
  in `refs/README.md`.
- `mc-edge` has been accepted since the node was written. The front matter says so. The phrases "unreviewed at the
  time of writing" in the text were left as they are.
- The reviewer of Part 2 should know of point 1 above. Statement 13 there claims additivity at finite size up to
  `1/(12k²)`, which at large `k` is beyond the range where the supports are typically entanglement breaking. That is
  no contradiction, since its test is a different one, but it makes that statement carry more weight.
