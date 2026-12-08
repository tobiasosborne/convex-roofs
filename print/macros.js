// The one table of maths macros shared by every document of this repo (Temml syntax, '#1' for
// arguments). Equivalent to the maths macros of nodes/macros.tex; a document may add its own in
// its front matter (`macros:`), merged over this table. Keep it small; prose reads as LaTeX.
export const MACROS = {
	'\\R': '\\mathbb R',
	'\\C': '\\mathbb C',
	'\\Z': '\\mathbb Z',
	'\\CP': '\\mathbb{CP}',
	'\\E': '\\mathbb E',
	'\\abs': '\\lvert #1\\rvert',
	'\\norm': '\\lVert #1\\rVert',
	'\\ip': '\\langle #1\\vert #2\\rangle',
	'\\bra': '\\langle #1\\rvert',
	'\\ket': '\\lvert #1\\rangle',
	'\\Tr': '\\operatorname{tr}',
	'\\Sym': '\\operatorname{Sym}',
	'\\Var': '\\operatorname{Var}',
	'\\supp': '\\operatorname{supp}',
	'\\osc': '\\operatorname{osc}',
	'\\Sep': '\\operatorname{Sep}',
	'\\dd': '\\mathrm d',
	'\\ii': '\\mathrm i',
	'\\dG': '\\mathrm d\\Gamma',
	'\\roof': 'R',          // R_f(rho): the convex roof of f at rho
	'\\EF': 'E_F',          // entanglement of formation
	'\\EC': 'E_C',          // entanglement cost
	'\\FQ': 'F_Q'           // quantum Fisher information (SLD convention)
};
