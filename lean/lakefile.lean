import Lake

open Lake DSL

abbrev roofsOptions : Array LeanOption := #[
  ⟨`pp.unicode.fun, true⟩,
  ⟨`autoImplicit, false⟩,
  ⟨`relaxedAutoImplicit, false⟩,
  ⟨`maxSynthPendingDepth, .ofNat 3⟩
]

require "leanprover-community" / "mathlib" @ git "v4.36.0"

package convexRoofs where
  leanOptions := roofsOptions

/-- `globs` takes every file below `ConvexRoofs/`, so nobody has to edit a common import list. -/
@[default_target]
lean_lib ConvexRoofs where
  globs := #[.submodules `ConvexRoofs]
