# Citations to update after the standards revision of `rf-duality` and `bo-lift` (wave 2)

The revision (if Astra's check accepts it) renumbers the statements of `rf-duality`. These citing
lines in other nodes must change. Those files are being edited by wave 3's Book pass, so the change is
left to whoever holds them; line numbers are those of 11:22Z.

- `nodes/rf-continuity.tex:2–3` and `:70–72` ("first proof, steps ⟨1⟩1–⟨1⟩2") → `rf-duality`, Statement 1(a),(c).
- `nodes/rf-continuity.tex:106–107` ("first proof, step ⟨1⟩2") → Statement 1(d).
- `nodes/rf-flat.tex:227` and `nodes/rf-ratio.tex:157` ("Statement 1", the contact criterion) → Statement 3(a)–(b).
- `nodes/bo-twobody.tex:132` ("*Graph, witnesses and optimal laws*") → Statement 3. Optional: `bo-twobody`
  ⟨1⟩3 can cite `eq:bo-lift-gap` instead of re-deriving it.
- `dictionary.tex`: witness uniqueness is `rf-duality` Statement 4 (was `bo-lift`); extreme laws are
  Statement 5 (was 2). (Wave 2 makes this change itself.)
- `dag.md`: `bo-lift` depends on `rf-duality` and `fd-fock`. (Wave 2 makes this change itself.)
