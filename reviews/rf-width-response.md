# `rf-width`: response to the attack (wave 5)

Author of the revision: Claude Opus 5.5, 2026-12-09. Attack: `reviews/rf-width-attack.md` (wave 3). The
attack found nothing false. The previous texts are saved in `scratch/rf-width/`:
`rf-width.before-wave5.tex`, `check_rf-width.before-wave5.py` and `summary.before-wave5.txt`.

Files:
- Revised node: `nodes/rf-width.tex`.
- Updated script: `test/rf-width/check_rf-width.py`. It has a `--write-runs` flag and the JSON header
  key `run`; the summary now writes `sh` where it wrote `t*`.
- New script: `test/rf-width/circle_rf-width.py`.
- Data: `runs/rf-width/summary.txt` and `rf-width-check.json` (regenerated), and `runs/rf-width/circle.{txt,json}` (new).

Apart from the renaming `t*` → `sh`, the regenerated `summary.txt` is identical to the old one. Both
scripts pass all their checks. The node compiles inside a copy of `nodes/main.tex`
(`scratch/rf-width/main.tex`), with no overfull line and no error. It also compiles together with
`rf-duality`, `fd-fock` and `bo-hbar` (`scratch/rf-width/both.tex`).

## Findings

| Finding | Done | One line |
|---|---|---|
| 1 (Jiao et al. Lemma 10 not cited; Sukhorukova remark) | applied | I read `refs/jiao-2015-…/paper.txt` l. 1412–1440. Remark "Closest prior results" now cites Lemma 10 and the text after it (Wu–Yang credited there, not on disk) as the one-variable identity, and restates what is new. The Sukhorukova remark now says that §2.1 starts from any compact Q, that (3) restricts to a box or a finite set, and that (5)–(6) need only compactness (checked in `refs/sukhorukova-…/paper.txt` l. 95–150). |
| 2 (count r² cites the wrong statement) | applied | Header and step ⟨1⟩6⟨2⟩3 cite `rf-duality` Statement 5(b), applied on supp σ (full rank r_σ ≤ r) to f and −f. The step notes that Statement 1 alone gives r_σ²+1. All "first statement" references now name Statement 1(a)–(d). |
| 3 (notation and jargon) | applied | t_* → sh(ρ,σ). d → χ in ⟨1⟩3. h → κ in ⟨1⟩2⟨2⟩3 (h is the dictionary's cap radius). e, u → ξ, ζ in the bump. F_± → 𝒰_±. λ_max(σ_*) → ‖σ_*‖_op throughout. The last remark no longer uses "signed measure" or "Bloch-ball form". The duality is stated with two laws and ½(∫f dμ₊ − ∫f dμ₋). "Hahn–Banach" and "Chebyshev's alternation" are each named once, in passing. The dictionary remark lists the local symbols and why sh is not t_*. |
| 4 ("the best observable" for the qubit bump) | applied | Proved unique after the proof. Any best W′ must put the circle E₋(W) into E₋(W′) (uniform law, lowest at σ₀) and both poles into E₊(W′) (the δ, 1−δ law, highest). So y_{W′} − y_W is affine, vanishes on a horizontal circle and at a pole, and is zero. |
| 5 (E_± depend on W) | applied | E_±(W) is now defined for every Hermitian W, at the level ‖f − y_W‖_∞, and the notation says it depends on W. The attacker's cone example follows the proof, with the bound \|f − ½n_y\| ≤ 1 checked by hand on each cone. The dictionary remark says so too. |
| 6 ("Not settled here … It can") | applied | Now "The bound … can be strict." The remark also records that the best observable is not unique in general (cones) and is unique for the bump. |
| 7 (pair LP not independent; tolerances; JSON) | applied | Check paragraph and docstring: the pair programme is the LP dual of the Chebyshev programme, so its value is automatic. The evidence is a_grid ≈ a_up and the exact values, and the pair LP's ensembles are checked to sit on E_±. Tolerances are stated as in the code (feasibility 1e-10, LP agreement 1e-8, exact 1e-7). The JSON's commit is under the key `run`, marked as run-dependent. A `--write-runs` flag was added, so that a reviewer's rerun writes to `scratch/rf-width/check-output/` only. |
| 8 ("first statement"; comma before "If") | applied | Statements are named by number. The sentence is rewritten ("… min(f−y_{W_2})}. If one exchanges …"). |
| Book: ⟨1⟩4 by the nearest-point lemma | applied | ⟨1⟩4 now applies the nearest-point lemma of `rf-duality` to C₊ − C₋ with b = 0, in half the length. |
| Book: Chebyshev's criterion as "iff" | applied | Added to (iii) as a sentence; the converse is proved at the end of ⟨1⟩6⟨2⟩4. The prior-work remark says both halves are proved. |
| Book: λ_min sharp for every ρ of rank ≥ 2 | applied | (v) now reads "cannot be enlarged, for any ρ of rank r ≥ 2". The bump was already centred on ρ's own eigenvector. |
| Book: r²+1 total atoms | declined (recorded) | The attacker's argument is for finite LPs and is not proved for continuous costs. The last remark names it as not proved here; the node proves 2r². |

## Every statement changed

- **Header.** The dependencies are by statement number. Added the dictionary entry "The rebit", `rb-toeplitz` St. 3–4, `rb-analysis` St. 1, and the two papers read locally.
- **"Unfinished"**: removed.
- **Local notation.** E_±(W) is defined for every W, at its own level, and depends on W. t_* is renamed sh.
- **(iii).** New last sentence: "Conversely, a Hermitian W is a best observable if and only if conv E₊(W) and conv E₋(W) meet (Chebyshev's criterion)." The proof is at the end of ⟨1⟩6.
- **(iv).** sh and ‖σ_*‖_op in place of t_* and λ_max. The mathematics is unchanged.
- **(v).** "for any ρ of rank r ≥ 2".
- **Proof.** ⟨1⟩3 is restated for a general W (χ = ‖g‖∞ ∓ g). ⟨1⟩4 is shortened. ⟨1⟩6⟨2⟩3 has the right citation for r². The converse is added to ⟨1⟩6⟨2⟩4.
- **After the proof.**
  - The qubit bump paragraph now proves that the best observable is unique.
  - New paragraph: the cone example, where the deviation sets depend on W.
- **New paragraph "On the circle".**
  - The rebit width, with the replacements under which (i)–(v) and their proofs carry over. It cites `rb-analysis` St. 1 for convexity, `rb-toeplitz` St. 4 for three points, and the reality of every matrix the proof builds.
  - The width as one programme over two moment matrices, from `rb-toeplitz` St. 3: only c₂, …, c_k enter.
  - Example cos²θ: w = 1 − |m|², proved by hand.
  - Example cos kθ: a = 1. The states of largest width form a regular 2k-gon with apothem cos(π/k) for k ≥ 3, and the centre for k = 2.
  - For cos 3θ: the hexagon, with numbers from `runs/rf-width/circle.txt`, computed two ways that share no code.
  - One sentence on why there is no separate sphere paragraph.
- **Remarks.**
  - "What is and is not established": three points beyond the plan, and the sentence of finding 6.
  - "Closest prior results": rewritten (finding 1).
  - "Proposed dictionary entries": E_± depend on W; the local symbols.
  - "Is this the natural form?": rewritten without undefined notions. It cites `rf-duality` St. 2(d), adds what the circle form shows, and records the r²+1 count as not proved.
- **Check.** Rewritten for the flag, the pair-LP point, the tolerances, and the renaming.

## Not verified by me

The uniqueness of the best observable for cos kθ on the circle is not claimed, and nothing depends on
it: (iii) needs only that W = 0 is best. The closed form that the `cos 3θ` widths outside the hexagon
seem to follow along the real axis is not stated in the node.
