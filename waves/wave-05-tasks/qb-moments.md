# Task: author `qb-moments` (wave 5, track B, vital)

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `waves/wave-05.md`, track B.

You are the author (Astra). Node: `nodes/qb-moments.md`, in the house Markdown (model:
`nodes/rb-beyond.md`, `nodes/rb-toeplitz.md`). Its content, from the brief:

> The sphere's replacement for the Toeplitz matrix, written out in full from `rb-beyond`
> Statements 2–4: the `2j`-boson matrix, positive and positive after partial transposition;
> exact for costs of degree at most three; the smallest quartic where it fails, with its numbers;
> more bosons as the repair. The matrices for degree 2 and 3 printed.

What is wanted, concretely:
1. Open with the picture and the plain statement (register: `rebit/summary.md`): on the circle one
   positive Toeplitz matrix recognises the possible moments of a preparation at every degree
   (`rb-toeplitz` Statements 1–3); on the sphere its place is taken by the preparation's
   `2j`-boson state `Γ_{2j} = ∫ P(𝐧)^{⊗2j} dμ`, and its partial transpose on `j` bosons.
2. The matrices for `j = 1` (degree 2) and the degree-3 test (`Γ_3` and its partial transpose)
   written out entry by entry in the Bloch moments `E n_a`, `E n_a n_b`, `E n_a n_b n_c`, in a
   basis you choose and say why (Dicke basis of `Sym^N C²`, or a real polynomial basis). A reader
   should be able to type them in.
3. Exactness through degree three, as statements with structured proofs (house format), citing
   `rb-beyond` Statements 1–3 by number and the literature it cites (Eckert et al.,
   `refs/eckert-2002-identical-particles-quant-ph-0203060`, Thm. 6.2; Horodecki 1996) after reading
   the local copies.
4. The smallest quartic where the four-boson test fails: the cost, the impossible moment list, the
   relaxed value and the true roof at that state, with numbers from `runs/qubit/qb-moments/`.
   `rb-beyond` Statement 3 has one example; say whether it is the smallest in a sense you make
   precise (fewest terms, least gap, or least degree), and if you cannot decide, say so.
5. More bosons as the repair: the symmetric-extension hierarchy and `rb-beyond` Statement 5;
   numbers showing the relaxed value rising to the roof for the quartic of item 4 as `N` grows.
6. "On the circle": what every statement becomes at `n_y = 0`, citing `rb-toeplitz`, `rb-bosons`.
7. Prior work, read locally and cited by number (classical spin states, PPT symmetric states:
   Eckert et al.; Tura et al. if present in `refs/`, else say it is missing; Bohnet-Waldraff et al.
   `refs/bohnet-waldraff-2016-partial-transpose-1606.07635`). What is ours is the reading as the
   sphere's Toeplitz matrix and the roof; say which.
8. "Is this the natural form?" at the end, and dictionary proposals (the symbol for the sphere
   moment matrix) at the end.

Code: `src/qubit/moments/` with tests in `test/qubit/moments/` (pytest, under two minutes on two
threads) and data in `runs/qubit/qb-moments/` (each script's header: question and exact command).
The relaxations are small SDPs (cvxpy + clarabel). Test against exact cases first (pure states,
the centre, quadratic costs whose roofs `rb-beyond` Statement 1 gives in closed form).

Read: `nodes/rb-beyond.md` (all of it), `nodes/rb-toeplitz.md`, `nodes/rb-bosons.md`,
`nodes/fd-fock.tex`, `nodes/bo-lift.tex`, `dictionary.tex` ("The qubit"), `print/FORMAT.md`.

May write: `nodes/qb-moments.md`, `src/qubit/moments/`, `test/qubit/moments/`,
`runs/qubit/qb-moments/`, `scratch/qb-moments/`. Nothing else.

Reply as `_common.md` says.
