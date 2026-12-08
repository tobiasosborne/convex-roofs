Standards: FIXES NEEDED

Reader assumed throughout: linear algebra, probability, basic quantum mechanics and what a Fock
space is, nothing else. Line numbers are those of `nodes/fd-fock.tex` as read for this review;
`dictionary.tex` was checked for every term below. The mathematics of the accepted node is not
in question here. The qubit opening (lines 6–10) is a good smallest example; the stumbles start
where the general machinery is used.

## 1. Elementary and self-contained

1. **Lines 31–37, and everywhere after: $L^2(\nu)$, the norms and "dense" are never defined.**
   `dictionary.tex` uses $L^2(\nu)$ (in *Harmonics* and *Doubled modes*) but does not define it,
   nor $\|\cdot\|_\infty$, $\|\cdot\|_2$, mean-square convergence, or density. A reader from the
   stated background has random variables, not function spaces.
   Repair (insert before Statement 1): "Write $\|f\|_\infty=\max_P|f(P)|$ (the maximum is
   attained: the rays are a closed bounded set of matrices and $f$ is continuous) and
   $\|f\|_2^2=\int|f|^2\,d\nu$. Read $L^2(\nu)$ in probability language: draw a random ray
   $P$ from $\nu$; its elements are the complex random variables $f(P)$ with
   $\|f\|_2^2<\infty$, two being identified when they agree with probability one, with inner
   product $\int\bar f g\,d\nu$. Convergence in $L^2$ means $\|f_j-f\|_2\to0$; a set of
   functions is dense in a norm when every element is approximated within any $\varepsilon>0$
   in that norm; and mean-square Cauchy sequences have limits in $L^2$ (completeness), which
   Statement 2, step $\langle1\rangle4$ uses."

2. **Lines 23–25: "polynomial functions of degree at most $N$ in the entries of $P$",
   "identified when they agree on all pure states", "nested".** Entries in which basis, and why
   identification is needed at all, are left to guesswork.
   Repair: "Fix an orthonormal basis of $V$ and write $P_{jk}=z_j\bar z_k$ for $P=P_z$; the
   degree of a polynomial in the entries $P_{jk}$ is the total number of factors. Different
   polynomials can give the same function on rays — for instance $F(P)$ and $(\Tr P)F(P)$,
   since $\Tr P=1$ — and it is the functions, not the formulas, that $s_N$ reaches; degree
   $\le N$ functions are therefore also degree $\le N+1$ functions."

3. **Lines 26–28: the lift to level $N+1$ is not yet a well-formed formula for this reader.**
   $K$ acts on $\Sym^NV$, so $K\otimes I_V$ needs $K$ first extended to $V^{\otimes N}$; that
   convention ("extended by zero on the orthogonal complement") appears only at lines 181–182,
   in the second proof. $\Pi^{(m)}$ is not in the dictionary (the node itself only *proposes*
   it at lines 265–270).
   Repair: "Here and below an operator on $\Sym^mV$ is read as an operator on $V^{\otimes m}$
   by extending it by zero on the orthogonal complement, $\Pi^{(m)}$ is the orthogonal
   projector $V^{\otimes m}\to\Sym^mV$, and a condensate $z^{\otimes m}$ is fixed by
   $\Pi^{(m)}$, so compressing by $\Pi^{(m)}$ does not change its expectation."

4. **Lines 28–29: "the adjoint of $s_N$ is $T_N/D_N$".** Linear algebra gives adjoints of
   operators on one space; here domain and codomain are different spaces with different inner
   products, and $T_N$ must be recalled from the dictionary's *Toeplitz operator* entry.
   Repair: "Adjoint means the one identity
   $\int\overline{s_N(K)}\,g\,d\nu=\Tr(K^\dagger T_N(g)/D_N)$ for every operator $K$ on
   $\Sym^NV$ and every $g\in L^2(\nu)$, where $T_N(g)=D_N\int g(P)P^{\otimes N}\,d\nu(P)$
   (dictionary, *Toeplitz operator*)."

5. **Lines 42–47: the occupation expansion is asserted, with unexplained multi-index
   notation.** The dictionary defines $|\alpha|$ and $\alpha!$ but not $z^\alpha$,
   $\bar z^\alpha$, the normalised occupation basis vectors, or where
   $N!/\sqrt{\alpha!\beta!}$ comes from. No smallest case is worked.
   Repair: "Write $z^\alpha=\prod_j z_j^{\alpha_j}$ in an orthonormal basis $e_1,\dots,e_r$
   of $V$. The condensate expands as
   $\ket{z;N}=\sum_{|\alpha|=N}\sqrt{N!/\alpha!}\;z^\alpha\ket\alpha$ in the normalised
   occupation basis — for a qubit at $N=2$,
   $z^{\otimes2}=z_0^2\ket{2,0}+\sqrt2\,z_0z_1\ket{1,1}+z_1^2\ket{0,2}$ — and reading off the
   matrix elements $K_{\alpha\beta}=\bra\alpha K\ket\beta$ gives the displayed formula."

6. **Lines 50–54: scaling off the unit sphere, then "a polynomial zero for every real
   $x_j,y_j$ has all coefficients zero", then the $(z_j,\bar z_j)$ change of variables.**
   Each is a step this reader cannot supply: why vanishing on unit vectors implies vanishing
   everywhere, why a polynomial *function* determines its coefficients, and in what sense
   $z_j,\bar z_j$ can be treated as independent variables.
   Repair: "Every monomial in the display is unchanged in form under $z\mapsto tz$ for real
   $t>0$ except for the factor $t^{2N}$, so vanishing on unit vectors gives vanishing on every
   $z\ne0$, hence on all of $V$. A polynomial in $x_j,y_j$ that is zero as a function has all
   derivatives at $0$ equal to zero, and those derivatives are its coefficients times
   factorials, so all coefficients vanish. Since $z_j=x_j+iy_j$,
   $\bar z_j=x_j-iy_j$ invert as $x_j=(z_j+\bar z_j)/2$, $y_j=(z_j-\bar z_j)/2i$, this change
   of variables is an invertible linear change of the coefficient list, so the coefficients
   in $z,\bar z$ — hence every $K_{\alpha\beta}$ — vanish too."

7. **Lines 54–57: "Hermitian $\leftrightarrow$ real" and the lift in two compressed
   sentences.** Both directions and the condensate computation are skipped.
   Repair: "If $K$ is Hermitian, $s_N(K)=\overline{s_N(K^\dagger)}=\overline{s_N(K)}$ is real;
   if $s_N(K)$ is real then $s_N(K^\dagger)=\overline{s_N(K)}=s_N(K)$, so $K^\dagger=K$ by the
   injectivity just proved. And
   $\bra{z;N+1}\Pi^{(N+1)}(K\otimes I_V)\Pi^{(N+1)}\ket{z;N+1}
   =\bra{z;N}K\ket{z;N}\cdot\bra z I_V\ket z=s_N(K)(z)$, using repair 3, so the compression
   has the same symbol."

8. **Lines 60–65: existence of the adjoint integral and moving $\Tr$ past the integral.**
   "The integral exists since $\nu$ is a probability" is not an argument a probability reader
   can check, and $\int g(P)P^{\otimes N}\,d\nu$ for unbounded $g\in L^2$ needs one clause.
   Repair: "$s_N(K)$ is continuous, hence bounded (say by $M$), on the rays, and for a random
   ray $\E|g|\le\sqrt{\E|g|^2}<\infty$, so every entry of $g(P)P^{\otimes N}$ is integrable;
   the matrix integral is taken entry by entry, and in finite dimensions trace and finite
   sums pass through such integrals entrywise."

9. **Lines 70–74: the moment identity proof compresses four computations into one
   paragraph.** A reader must supply: $\Tr(A^{\otimes m}B^{\otimes m})=(\Tr AB)^m$; the
   unitary change of variables in $\nu$; identity *on $\Sym^mV$* versus $\Pi^{(m)}$ on
   $V^{\otimes m}$; and how "trace one" produces $1/D_m$.
   Repair: "Its symbol at $Q$ is
   $\Tr\big((\int P^{\otimes m}d\nu)Q^{\otimes m}\big)=\int(\Tr PQ)^m\,d\nu(P)$, since
   $\Tr(A^{\otimes m}B^{\otimes m})=(\Tr AB)^m$. Replacing $P$ by $UPU^\dagger$ does not
   change $\nu$ (dictionary, *Invariant measure*) and sends the integrand at $Q$ to that at
   $U^\dagger QU$; as $U$ ranges over unitaries $U^\dagger QU$ ranges over all rays, so the
   symbol is a constant $c$. By step $\langle1\rangle1$ the integral, as an operator on
   $\Sym^mV$, equals $cI$; taking traces there, $1=\int\Tr(P^{\otimes m})\,d\nu=cD_m$, so
   $c=1/D_m$ — on $V^{\otimes m}$ this operator is $\Pi^{(m)}/D_m$."

10. **Lines 74–78: "nonempty open patch", "compact", "$\nu$-almost everywhere".** Topology
    words outside the background, and the covering argument is only a gesture. This paragraph
    is load-bearing (polynomials as $L^2$ elements without losing injectivity).
    Repair: "Call a set of rays a patch if it contains all rays within some distance
    $\varepsilon>0$ of one of its points (distance as in the dictionary). Finitely many
    unitary translates $UPU^\dagger$ of such a patch cover all rays — the rays form a closed
    bounded set of matrices, so finitely many $\varepsilon$-balls cover it and a unitary
    carries the centre of one to the centre of any other — and all translates have the same
    $\nu$-mass; so a patch cannot have mass zero, or the total mass $1$ would be at most the
    sum of finitely many zeros. Hence if continuous $f,g$ differed at one ray they would
    differ on a whole patch around it, contradicting agreement except on a set of
    probability zero."

11. **Lines 81–86: the $B_N$ weight and the bound appear without the one computation that
    makes them inevitable.** Where $D_N(\Tr PQ)^N$ comes from, why $\|f\|_\infty$ is doubled,
    and how the mass estimate is used are all omitted.
    Repair: "First
    $B_Nf(Q)=\Tr(T_N(f)Q^{\otimes N})=D_N\int f(P)(\Tr PQ)^N\,d\nu(P)$ by repair 9, and the
    weight $w_Q(P)=D_N(\Tr PQ)^N$ has total mass $1$ by \eqref{eq:fdf-moment} applied to
    its symbol. Hence
    $|B_Nf(Q)-f(Q)|\le\int|f(P)-f(Q)|w_Q(P)\,d\nu(P)$; split the integral at
    $\operatorname{dist}(P,Q)=h$: the near part is at most $m_f(h)$ times a mass $\le1$, and
    on the far part $\Tr PQ=1-\operatorname{dist}(P,Q)^2\le1-h^2$, so its mass is at most
    $D_N(1-h^2)^N$ and $|f(P)-f(Q)|\le2\|f\|_\infty$ there."

12. **Lines 88–92: $m_f$ quietly redefined, uniform continuity used without a name, and
    "grows at most polynomially" left as folklore.** The dictionary defines *a* modulus of
    continuity; the node then says $m_f(h)$ "can be" the canonical one, and that it tends to
    zero "by continuity on the compact set" — that is uniform continuity on closed bounded
    sets, a calculus theorem outside the stated background.
    Repair: "Take $m_f(h)$ from here on to be the largest value of $|f(P)-f(Q)|$ over rays
    with $\operatorname{dist}(P,Q)\le h$; that $m_f(h)\to0$ is the one calculus fact used in
    this node: a continuous function on a closed bounded set of matrices in finite dimension
    is uniformly continuous, i.e. one $h$ works for all $P$ at once. Also
    $D_N=\binom{N+r-1}{r-1}\le(N+r)^{r-1}$, and for fixed $h$,
    $(N+r)^{r-1}(1-h^2)^N\to0$ since its logarithm,
    $(r-1)\log(N+r)+N\log(1-h^2)$, tends to $-\infty$."

13. **Lines 96–103 (step $\langle1\rangle4$): a compressed measure-theory course.**
    $\operatorname{dist}(P,F)$ for a set $F$ is undefined; "bounded convergence" is an
    unnamed theorem; closure under complements/unions "covers the Borel events" only via
    generation of a $\sigma$-algebra, which is neither defined nor in the dictionary; and
    "truncating and rounding … approximates every $L^2$ function" is simple-function
    approximation with no picture. This is the least self-contained step in the node.
    Repair (replace the step's middle with probability language): "For a nonempty closed set
    $F$ of rays let $\operatorname{dist}(P,F)$ be the least distance from $P$ to a point of
    $F$; then $u_j(P)=\max(0,1-j\operatorname{dist}(P,F))$ is continuous, lies in $[0,1]$,
    and tends pointwise to the indicator of $F$ (the random variable that is $1$ on $F$ and
    $0$ off it), so $\E|u_j-\mathbf 1_F|^2\to0$ by bounded convergence for expectations:
    bounded random variables converging at every outcome converge in mean square. The Borel
    events of the dictionary are by definition the smallest collection containing the closed
    sets and closed under complements and countable unions, and each of those operations
    preserves mean-square approximability by continuous functions (for a countable union,
    the tail has probability tending to zero). Finally any $f$ with $\E|f|^2<\infty$ is a
    mean-square limit of finitely-valued functions: cap real and imaginary parts at $\pm M$
    and round them to a grid of spacing $\delta$; the error is at most $\delta$ off a set
    whose contribution vanishes as $M\to\infty$."

14. **Lines 106–112: roof as "infimum" versus the dictionary's "min"; $\delta_Q$
    undefined; the pure-input argument in one breath.** The dictionary defines
    $\roof_f(\rho)$ with a minimum (attainment deferred to `rf-duality`), while the proof
    says infimum; $\delta_Q$ is used in the dictionary only inside finite sums; and why
    $\int(1-\Tr QP)\,d\mu=0$, and why that forces $P=Q$, is not shown.
    Repair: "Read the roof as an infimum for this argument (attainment is not needed here):
    for every ensemble $\mu$ of mean $\sigma$,
    $\roof_f(\sigma)\le\int f\,d\mu\le\int g\,d\mu+\|f-g\|_\infty$, and taking the infimum
    over $\mu$, then swapping $f,g$, gives the inequality. Write $\delta_Q$ for the law that
    puts probability one on the single ray $Q$. At a pure input $\sigma=Q$ every ensemble
    satisfies $\int\Tr(QP)\,d\mu(P)=\Tr\big(Q\int P\,d\mu\big)=1$, while
    $0\le\Tr QP=|\langle q,p\rangle|^2\le1$, so $1-\Tr QP\ge0$ has expectation zero and
    $P=Q$ with probability one: $\mu=\delta_Q$, $\roof_f(Q)=f(Q)$, and the supremum over
    $\sigma$ is attained at a pure input where $|f-g|$ is largest."

15. **Lines 118–122: "the uniform height has law $dn_z/2$" and the unstated punchline.**
    Uniformity of the Bloch height under the uniform sphere law is Archimedes' slice fact —
    true, standard to experts, and not in the background or the dictionary (which says only
    that $\nu$ is the uniform distribution on the sphere).
    Repair: "On a round sphere the area between heights $n_z$ and $n_z+dn_z$ is proportional
    to $dn_z$ alone, so under $\nu$ the height is uniform on $[-1,1]$ with density $1/2$.
    For $f_m=-n_z^{2m}$ the pole ensemble gives $\roof_{f_m}(I/2)=-1$ for every $m$, while
    $\roof_0(I/2)=0$: the roof error stays $1$ although $\|f_m\|_2\to0$."

16. **Lines 123–126: "a compatible family of states" / "a single block-diagonal density
    matrix on Fock space also needs probabilities".** The caution is right but too
    compressed to act on: compatible in what sense, and what object would the single matrix
    be?
    Repair: "Partial trace gives $(\Gamma_{N+1}[\mu])^{(N)}=\Gamma_N[\mu]$, so $\mu$ gives
    one state per occupation, consistently under tracing out particles. It does not by
    itself give one Fock-space state: that would be $\bigoplus_N p_N\Gamma_N[\mu]$ for some
    additionally chosen probabilities $p_N\ge0$, $\sum_Np_N=1$, over particle numbers."

17. **Lines 128–131: the phase paragraph mixes vectors and functions and reads like a proof.**
    It is not said how a "conjugate particle" transforms, that the phase computed is that of a
    *vector* $z^{\otimes p}\otimes\bar z^{\otimes q}$ (not yet of a function), or that this is
    motivation whose precise form is Statement 2 — a reader cannot tell whether superpositions
    over different $(p,q)$ could cancel the phase.
    Repair: "This paragraph is the idea, made precise in Statement 2. Under $z\mapsto e^{i\theta}z$
    the conjugate copy transforms as $\bar z\mapsto e^{-i\theta}\bar z$, so the vector
    $z^{\otimes p}\otimes\bar z^{\otimes q}$ acquires $e^{i(p-q)\theta}$; at $(p,q)=(1,1)$
    its entries are the entries $z_j\bar z_k$ of $P$ itself, which do not see $\theta$ at all.
    A function of the ray must be built from $\theta$-invisible pieces, which is why only
    $p=q$ will occur."

18. **Lines 134–137 (the central identification): $\bar V$, the Fock space over
    $V\oplus\bar V$, and "read $u\otimes\bar v$ as $\ket u\bra v$" are asserted in one line.**
    The dictionary (*Doubled modes*) names $\bar V$ "the complex-conjugate space" without
    saying what its vectors, scalar multiplication or inner product are; the decomposition of
    the Fock space over a direct sum into $(p,q)$ sectors is used before it is stated
    (line 163); and the vector–operator identification — orientation, index order, why the
    Fock inner product becomes $\Tr(K^\dagger L)$ — is exactly where a first reader is lost.
    The node proposes this identification as a dictionary entry only at the end (lines
    265–270), i.e. it is not currently defined anywhere. No smallest example is given.
    Repair: "$\bar V$ is a formal copy of $V$: its vectors are written $\bar v$, scalar
    multiplication is $\lambda\cdot\bar v=\overline{\bar\lambda v}$, and
    $\langle\bar u,\bar v\rangle=\overline{\langle u,v\rangle}$, so $\bar e_1,\dots,\bar e_r$
    is an orthonormal basis when $e_1,\dots,e_r$ is. A Fock vector over $V\oplus\bar V$ has
    an occupation number for each kind separately, so the $(p,q)$ sector is
    $\Sym^pV\otimes\Sym^q\bar V$ with the tensor inner product. Read
    $u\otimes\bar v\in\Sym^\ell V\otimes\Sym^\ell\bar V$ as the operator $\ket u\bra v$ on
    $\Sym^\ell V$; at $\ell=1$, $e_j\otimes\bar e_k$ is the matrix unit
    $\ket{e_j}\bra{e_k}$, its symbol is $\bar z_j z_k=P_{kj}$, and with this reading the Fock
    inner product of matrix units is $\Tr(K^\dagger L)$, which then holds at every $\ell$
    by taking symmetric tensor products of matrix units."

19. **Line 136: "pair-free when $\sum_i a_ib_i$ kills each of its components" gives the
    reader no action to compute with.** The normalisations $a_i\ket n=\sqrt{n_i}\ket{n-e_i}$
    are not in the dictionary (*Mode operators* only names $a_i,a_i^\dagger$), commutativity
    of the two kinds is unstated, and the $\ell=1$ meaning (traceless matrices) is in the
    dictionary but never repeated at the point of use.
    Repair: "$a_i$ lowers the occupation of mode $e_i$ by one with factor $\sqrt{n_i}$ and
    $b_i$ does the same for $\bar e_i$; the two kinds act on different factors and commute,
    so $\sum_i a_ib_i$ sends the $(\ell,\ell)$ sector to the $(\ell-1,\ell-1)$ sector. At
    $\ell=1$ it sends a matrix $K$ to the vacuum times $\Tr K$ (proved in step
    $\langle1\rangle1$ below), so for a qubit the pair-free vectors at $\ell=1$ are exactly
    the traceless $2\times2$ matrices, with symbols $n_x,n_y,n_z$."

20. **Lines 145–158 and \eqref{eq:fdf-unitary}: the direct sum, its inner product, and
    "proper dense range" are undefined.** Is $\bigoplus_{\ell\ge0}$ finite sequences or all
    square-summable ones? The condition $\sum_\ell\Tr(K_\ell^\dagger K_\ell)<\infty$ is
    printed beside the arrow, and "unitary" between two infinite-dimensional spaces (as
    opposed to a norm-preserving map, which need not be onto) is beyond finite-dimensional
    linear algebra.
    Repair: "The left side of \eqref{eq:fdf-unitary} is the space of sequences
    $(K_\ell)_{\ell\ge0}$ of pair-free matrices with
    $\sum_\ell\Tr(K_\ell^\dagger K_\ell)<\infty$ and inner product
    $\sum_\ell\Tr(K_\ell^\dagger L_\ell)$ — the charge-zero, pair-free part of the Fock
    space, i.e. the mean-square completion of the finitely supported sequences. 'Unitary'
    means inner-product-preserving and onto. The series is the $L^2$ limit of its partial
    sums, not a pointwise sum. 'Proper dense range' means: every function in $L^2(\nu)$ is
    approximated by values of the unscaled map, but some (even continuous) functions are
    not values of it."

21. **Lines 166–173: $C_i$, "tensor words", and the coefficient $\sqrt{n_i/\ell}$.**
    "Word" is jargon used once; why restricting $I^{\otimes(\ell-1)}\otimes\bra{e_i}$ to
    $\Sym^\ell V$ lands in $\Sym^{\ell-1}V$ is not said; notation switches from the
    dictionary's $\alpha$ to a new $n$ and $n!$.
    Repair: "A word of the occupation $n$ is one ordered tensor
    $e_{j_1}\otimes\cdots\otimes e_{j_\ell}$ in which mode $i$ occurs $n_i$ times; there are
    $\ell!/n!$ of them and $\ket n=\sqrt{n!/\ell!}$ times their sum — e.g.
    $\ket{1,1}=(e_1\otimes e_2+e_2\otimes e_1)/\sqrt2$. Contracting the last slot of a
    symmetric tensor leaves a tensor symmetric in the remaining $\ell-1$ slots, so
    $C_i:\Sym^\ell V\to\Sym^{\ell-1}V$; for the example, $C_1\ket{1,1}=e_2/\sqrt2
    =\sqrt{1/2}\ket{0,1}$, and the same counting in general gives
    $C_i\ket n=\sqrt{n_i/\ell}\ket{n-e_i}$."

22. **Lines 173–184: from $a_i=\sqrt\ell\,C_i$ to $(\sum_i a_ib_i)K=\ell\Tr_1K$, and
    "$\Tr_1$ is the adjoint of the lift".** This is the hinge of Statement 2 and the reader
    is given none of: why $b_i$ acting on the conjugate factor becomes right-multiplication
    by $C_i^\dagger$ under repair 18's identification; which slot $\Tr_1$ traces and why the
    choice does not matter; on which space the traces in "$\Tr(K^\dagger(L\otimes I_V))$"
    live and why the projectors in the lift may be dropped.
    Repair: "Under the identification $u\otimes\bar v\leftrightarrow\ket u\bra v$, lowering
    the ket factor by $C_i$ left-multiplies the matrix by $C_i$, and lowering the conjugate
    factor right-multiplies it by $C_i^\dagger$ (at $\ell=1$, $C_i=\bra{e_i}$ and
    $\sum_iC_iKC_i^\dagger=\sum_i\langle e_i|K|e_i\rangle=\Tr K$). So in general
    $(\sum_ia_ib_i)K=\ell\sum_iC_iKC_i^\dagger$, and $\sum_iC_iKC_i^\dagger$ is the partial
    trace $\Tr_1K$ over one tensor slot — any slot gives the same operator, by symmetry.
    For the adjointness, read all operators on $V^{\otimes\ell}$ (repair 3): then
    $\Tr\big(K^\dagger\Pi^{(\ell)}(L\otimes I_V)\Pi^{(\ell)}\big)=\Tr(K^\dagger(L\otimes I_V))$
    because $K$ is already supported on $\Sym^\ell V$, and the same quantity is
    $\Tr((\Tr_1K)^\dagger L)$ by the definition of partial trace. Finite-dimensional linear
    algebra ($\ker A=(\operatorname{im}A^*)^\perp$ for $A=\Tr_1$) then gives the orthogonal
    splitting."

23. **Lines 188–194 (step $\langle2\rangle1$): the inner-product formula's proof is one
    sentence.** "Multiply the two traces … and apply \eqref{eq:fdf-moment}" hides
    $\overline{\Tr(KP^{\otimes\ell})}=\Tr(K^\dagger P^{\otimes\ell})$,
    $\Tr A\Tr B=\Tr(A\otimes B)$, the block order (first $K^\dagger$'s $\ell$ slots, then
    $L$'s $k$), and a trace–integral swap.
    Repair: "Since $P^{\otimes\ell}$ is Hermitian,
    $\overline{s_\ell(K)(P)}=\Tr(K^\dagger P^{\otimes\ell})$; multiplying the two symbols
    and using $\Tr A\,\Tr B=\Tr(A\otimes B)$ with $K^\dagger$'s slots first gives
    $\Tr\big((K^\dagger\otimes L)P^{\otimes(\ell+k)}\big)$; integrating entrywise and
    applying \eqref{eq:fdf-moment} at $m=\ell+k$ gives the display."

24. **Lines 196–206 (step $\langle2\rangle2$): the permutation argument — the heart of the
    node — is stated in index language the reader has not been given, with no small case.**
    Neither $\Pi^{(m)}$ as an average of slot permutations nor "an output of $K^\dagger$
    meets an input of $K^\dagger$" nor "symmetry lets us move them to the last slots"
    (invariance of the matrix entries of an operator on symmetric tensors under
    *simultaneous* permutation of its inputs and outputs) is defined or illustrated; the
    $k<\ell$ step is a pigeonhole count that is not carried out; and where the factors
    $(2\ell)!$ and $D_{2\ell}$ come from is left implicit.
    Repair: "Write $\Pi^{(m)}=\frac1{m!}\sum_\pi U_\pi$, the average over the operators
    permuting the $m$ tensor slots. Warm-up $\ell=k=1$: $\Pi^{(2)}=(I+\mathrm{swap})/2$,
    the identity permutation contributes $\Tr(K^\dagger)\Tr(L)$ and the swap contributes
    $\Tr(K^\dagger L)$; pair-freeness is $\Tr K=0$, so only the swap survives and the inner
    product is $\Tr(K^\dagger L)/(2D_2)=\Tr(K^\dagger L)/(r(r+1))$, which is $c_1\Tr(K^\dagger L)$.
    In general, in $\Tr((K^\dagger\otimes L)U_\pi)$ each output index of the two matrices is
    contracted with exactly one input index; the entries of an operator on $\Sym^\ell V$ are
    unchanged when the same permutation is applied to its input and output slots, so if any
    output of $K^\dagger$ is contracted with an input of $K^\dagger$ we may relabel slots to
    make it the last pair, and summing that index produces an entry of
    $\Tr_1(K^\dagger)=(\Tr_1K)^\dagger=0$. For $k<\ell$ the $\ell$ outputs of $K^\dagger$
    cannot all land on the $k$ inputs of $L$, so every $\pi$ contracts $K^\dagger$ with
    itself and vanishes. For $k=\ell$ the survivors are the $(\ell!)^2$ permutations sending
    every output of each block to an input of the other block; each equals
    $\Tr(K^\dagger L)$ by the same slot-relabeling, and dividing by the $(2\ell)!$ from the
    average and the $D_{2\ell}$ from \eqref{eq:fdf-moment} gives $c_\ell$."

25. **Lines 208–217: two different orthogonalities, a dimension asserted, and a symbol
    collision at the one-qubit example.** The splitting of step $\langle1\rangle1$ is
    orthogonal for $\Tr(K^\dagger L)$; the conclusion needs orthogonality of *functions* in
    $L^2(\nu)$ — the text moves between them in one sentence. $\dim\mathcal H_\ell
    =D_\ell^2-D_{\ell-1}^2$ is dropped in. And $y_W$ is the dictionary's *witness* symbol,
    not identified here with $s_1(W)$.
    Repair: "The splitting of step $\langle1\rangle1$ is for the matrix inner product
    $\Tr(K^\dagger L)$; step $\langle1\rangle2$ says that after applying $s_\ell$ the second
    summand is orthogonal, now as functions in $L^2(\nu)$, to every symbol of degree
    $\le\ell-1$. Since by Statement 1 the degree-$\le\ell$ polynomials have dimension
    $D_\ell^2$ (operators on the $D_\ell$-dimensional $\Sym^\ell V$) and the
    degree-$\le\ell-1$ ones have dimension $D_{\ell-1}^2$, the orthogonal complement
    $\mathcal H_\ell$ has dimension $D_\ell^2-D_{\ell-1}^2$. For a qubit at $\ell=1$,
    $s_1(X)=n_x$, $s_1(Y)=n_y$, $s_1(Z)=n_z$ span $\mathcal H_1$; the dictionary's witness
    symbol is $y_W=s_1(W)$, and $c_1=1/(D_2\binom21)=1/6$ at $r=2$ gives
    $\int y_W^2\,d\nu=\Tr(W^2)/6$ for traceless Hermitian $W$."

26. **Lines 219–225: completion of the isometry is done in functional-analysis shorthand.**
    "Dense in the square-summable sequences by truncation", "extends uniquely to the
    closure", "its range is then complete, hence closed" — three facts outside the
    background in three clauses.
    Repair (keep the argument, unfold it in mean-square language): "For a square-summable
    sequence the partial sums $\sum_{\ell\le L}s_\ell(K_\ell)/\sqrt{c_\ell}$ form a
    mean-square Cauchy sequence, since by \eqref{eq:fdf-constant} and orthogonality of the
    $\mathcal H_\ell$ the squared $L^2$ norm of a tail is
    $\sum_{\ell>L}\Tr(K_\ell^\dagger K_\ell)$, which tends to zero; by completeness of
    $L^2(\nu)$ (item 1) the limit exists, and this defines the map with unchanged norm
    (truncation is the same statement on the sequence side). Its range contains every
    polynomial — a degree-$\le N$ polynomial is a sum of pieces in
    $\mathcal H_0\oplus\cdots\oplus\mathcal H_N$ by iterating step $\langle1\rangle3$ — and
    an inner-product-preserving map has closed range (a mean-square limit of values is the
    value at the limiting sequence, by the same tail estimate); a closed set containing the
    dense polynomials is everything."

27. **Lines 227–240: the unscaled-map counterexample needs three computations it does not
    show, and the $r=1$ case is one unexplained clause.**
    (a) "their one-particle traces vanish because $\langle e_1|e_0\rangle=0$" — the partial
    trace of a rank-one operator is not computed. (b) "continuous by uniform convergence"
    uses *uniform limit of continuous functions is continuous*, unnamed. (c) "projection
    onto $\mathcal H_\ell$ would fix each symbol" uses that $\Pi_\ell$ (dictionary,
    *Harmonics*) is applied termwise to an $L^2$ sum. (d) "$c_\ell\le1$" to "$r=1$ …
    kernels vanish" ("kernel" here = pair-free subspace, elsewhere in the node a matrix
    $K$ is itself called a kernel, lines 249, 256).
    Repair: "(a) Tracing out one slot,
    $\Tr_1\big(\ket{e_0^{\otimes\ell}}\bra{e_1^{\otimes\ell}}\big)
    =\langle e_1|e_0\rangle\,\ket{e_0^{\otimes(\ell-1)}}\bra{e_1^{\otimes(\ell-1)}}=0$ —
    at $\ell=1$ this is just $\Tr\ket{e_0}\bra{e_1}=0$. (b) The tail
    $\sum_{\ell>L}(\bar z_0z_1)^\ell$ is everywhere at most $\sum_{\ell>L}2^{-\ell}$ in
    absolute value, so the sum is a uniform limit of continuous functions, hence continuous:
    approximate it within $\varepsilon$ by a partial sum and use continuity of that sum.
    (c) Projecting an $L^2$ sum onto $\mathcal H_\ell$ in the sense of the dictionary picks
    out its $\ell$-th term, because the terms lie in pairwise orthogonal spaces
    $\mathcal H_\ell$ and projection does not increase $L^2$ distances. (d) At $r=1$ there
    is a single ray, every function on rays is a constant, $\mathcal H_\ell=0$ for
    $\ell\ge1$, and correspondingly the only pair-free matrices in positive degree are
    zero: operators on $\Sym^\ell\C$ are scalars, and a nonzero scalar has nonzero partial
    trace."

28. **Lines 245–252 ("Exact check"): jargon with no referent in the node or dictionary,
    and a check the reader cannot rerun from the text.** "Matrix-unit symbols", "uniform
    Bloch height and relative phase", "Gram matrices" (the dictionary mentions a Gram
    matrix only in the clash table, as the *session's* $G$), "pair-free kernels",
    "the complex adjoint test" (which matrices?), "the population triangle". Minor, because
    no proof step uses it — but the node does not say that.
    Repair: "Preface the paragraph: 'No proof step uses this paragraph; it only records what
    the script `test/fd-fock/check_fd_fock.py` verifies. (A Gram matrix is the matrix of
    pairwise inner products of a list of functions; 'kernel' below means a pair-free
    matrix.)' — and name the two matrices in the $N=2$ adjoint test."

## 2. The statement from the Book

What is already in Book form, and should be kept as the spine: the qubit opening; the moment
identity $\int P^{\otimes m}\,d\nu=\Pi^{(m)}/D_m$ proved from symbol injectivity, invariance
and trace one, with no representation theory; $B_N$ as an average against a probability
weight concentrating at $Q$; and the permutation count (only block-swapping permutations
survive against a matrix with $\Tr_1K=0$). A shorter expert proof through Schur-type
arguments would break standard 1 and would not be better for this project. The fixes below
are about the *shape* of the statements and the order in which the pieces are assembled.

1. **One finite decomposition should carry both statements.** Currently Statement 1 proves a
   bijection at each $N$ and a lift $N\to N+1$, and Statement 2 then re-derives the level
   structure through $\Tr_1$. The inevitable finite statement, of which both are shadows, is:
   let $\Lambda K=\Pi^{(\ell+1)}(K\otimes I_V)\Pi^{(\ell+1)}$ (the lift) and
   $A_\ell=\{K\text{ on }\Sym^\ell V:\Tr_1K=0\}$ for $\ell\ge1$, $A_0=\C$. Then for every
   $N\ge0$,
   $$\operatorname{End}(\Sym^NV)=\bigoplus_{\ell=0}^{N}\Lambda^{N-\ell}A_\ell,$$
   an orthogonal sum for $\Tr(K^\dagger L)$, and $s_N$ sends the summand
   $\Lambda^{N-\ell}A_\ell$ onto $\mathcal H_\ell$, where, parametrising a summand element
   by its $K_\ell\in A_\ell$,
   $$\int\overline{s_\ell(K_\ell)}\,s_k(K_k)\,d\nu
     =\delta_{\ell k}\,c_\ell\Tr(K_\ell^\dagger K_k),
     \qquad K_\ell\in A_\ell,\ K_k\in A_k.$$
   Hence in one breath: polynomials of degree $\le N$ are
   $\mathcal H_0\oplus\cdots\oplus\mathcal H_N$; the bijection and the nesting in $N$ of
   Statement 1 are the case "read off at fixed $N$"; Statement 2 is "let $N\to\infty$ and
   complete". Organisation: lemma (symbol expansion, injectivity, moment identity,
   adjoint $T_N/D_N$) → this theorem (proof: $\Tr_1$ adjoint to $\Lambda$, then the
   permutation count) → corollaries below. This also fixes an expositional defect of the
   present Statement 2: the harvest should *state* the polarised inner-product identity and
   $$L^2(\nu)=\widehat\bigoplus_{\ell\ge0}\mathcal H_\ell,$$
   not only the norm identity \eqref{eq:fdf-constant} and an undecomposed unitary in which
   the reader must excavate the orthogonality. ($\widehat\bigoplus$ needs its one-line
   gloss from item 20 of §1.)

2. **The roof material should be a corollary, stated as an isometry, and the $L^2$-density
   step should move out of its way.** \eqref{eq:fdf-roofs} says exactly that
   $f\mapsto\big(\sigma\mapsto\roof_f(\sigma)\big)$ is an isometric embedding of the
   continuous functions on rays with $\|\cdot\|_\infty$ into the functions on states with
   $\sup_\sigma|\cdot|$, with left inverse "restrict to pure $\sigma$". That one sentence is
   the form the main line consumes, and it should be a named corollary of the uniform
   statement ($B_Nf\to f$ uniformly), proved by present steps $\langle1\rangle3$ and
   $\langle1\rangle5$. Present step $\langle1\rangle4$ (density in $L^2$, the step needing
   the heaviest repairs above) is used by nothing until the completion in Statement 2; in
   Book order it becomes a short lemma immediately before that completion, so that a reader
   following the roof line never has to cross it, and a reader following the $L^2$ line
   meets it once, where it is spent. The $f_m=-n_z^{2m}$ counterexample then sits, where
   it belongs, immediately after the roof corollary: mean square is the wrong topology
   for roofs, full stop.

3. **At the operator level the inevitable word is "traceless", not "pair-free"; the Fock
   reading should be a stated equivalence, not the definition the reader must work with.**
   Everything in the proof is done by the pair of adjoint maps every quantum-mechanics
   reader owns — trace out one particle, and tensor on an unused particle. The harmonics
   appear as the operators that remain when the *old* (lifted) ones are removed; at
   $\ell=1$ they are the traceless matrices every reader knows. So Statement 2 should
   define its vectors by $\Tr_1K=0$ (equivalently: $K$ is not lifted from anywhere), state
   "under $u\otimes\bar v\leftrightarrow\ket u\bra v$ this is
   $(\sum_ia_ib_i)K=0$, no pair can annihilate" as a displayed equivalence line (proved in
   step $\langle1\rangle1$), and only then package the result as Fock vectors. Nothing
   mathematical changes; the order "basic quantum mechanics first, second-quantised reading
   second" is the order the proof actually runs in, and it makes the pair annihilator a
   translation instead of a definition dropped from the sky.

4. **The sphere (all-charge) theorem is the natural parent, and the closing remark is right
   to want it — but as a parent, proved or cited, with the ray statement kept as the
   headline corollary.** Concretely, the restatement the remark gestures at is: let
   $\sigma$ be the unitary-invariant probability on the unit sphere
   $\{z\in V:\|z\|=1\}$ (draw Gaussian amplitudes and normalise, keeping the vector, phase
   included; forgetting the phase recovers $\nu$). For $K$ in the $(p,q)$ sector
   $\Sym^pV\otimes\Sym^q\bar V$, read as an operator $\Sym^qV\to\Sym^pV$ and killed by
   $\sum_ia_ib_i$ (automatic if $p=0$ or $q=0$, since the annihilator of the empty kind
   kills its vacuum), set $F_K(z)=\bra{z^{\otimes p}}K\ket{z^{\otimes q}}$. Then
   $$\int\overline{F_K}F_L\,d\sigma
     =\delta_{(p,q),(p',q')}\,c_{p,q}\Tr(K^\dagger L),\qquad
     c_{p,q}=\frac{p!\,q!}{(p+q)!\,D_{p+q}},$$
   and $K\mapsto\sum_{p,q}F_K/\sqrt{c_{p,q}}$ is unitary from the whole pair-free Fock
   space over $V\oplus\bar V$ onto $L^2(\sigma)$. Now
   $F_K(e^{i\theta}z)=e^{i(q-p)\theta}F_K(z)$ by one line of arithmetic, so the functions
   that descend to rays are exactly those with $p=q$ — charge zero — and the phase paragraph
   (lines 128–131) becomes this computation inside a theorem instead of a heuristic before
   one. That is the statement from the Book *for the Fock identification*: nothing is
   singled out, the whole doubled Fock space is used, and $c_\ell=c_{\ell,\ell}$.

5. **Is the closing remark "Is this the natural form?" (lines 273–287) right? Mostly yes in
   direction; not yet earned, and incomplete in three ways.**
   - *Right:* the uniform statement with the sharp constant of \eqref{eq:fdf-roofs} is the
     form roofs see; the phase does force $p=q$; and the sphere theorem of item 4 is
     genuinely the more natural home of the Fock identification.
   - *Not earned:* the remark itself concedes the proof "carries over … (not checked
     here)", and it does not specify the sphere measure $\sigma$, the $(p,q)$ symbol, or
     the identification of its phase-forgetting with $\nu$. As written, an accepted node
     ends by naming a better theorem it does not state precisely. Book discipline allows
     two endings, not this middle one: either restate the node as item 4 with the
     $(\ell,\ell)\to(p,q)$ proof actually checked (the permutation count is the only new
     work, plus the phase-averaging that the moment identity must be given on the sphere),
     or demote the sphere form to an explicit literature input — Aschieri–Ruba–Solovej,
     thesis ch. 4, Prop. 4, Eqs. (2.12)–(2.13), already cited at lines 254–262 — with a
     future node named to prove it in house style.
   - *Incomplete:* (i) the remark never mentions the finite decomposition of item 1, which
     is the reformulation *inside the node's own scope* and would already fuse its two
     statements; (ii) it says "the pair-free condition picks the new functions at each
     degree" as if the phase alone made this inevitable — the inevitability comes from
     $\Tr_1$ being adjoint to the lift (item 3), with the phase explaining only the charge;
     (iii) it should say plainly, once, that "more natural" is purpose-relative: natural
     for classifying the doubled Fock space, whereas for roofs — NORTHSTAR step 3 asks for
     "the form that is most natural for roofs" — rays are primitive, $p\ne q$ sectors are
     never costs, and the charge-zero statement with \eqref{eq:fdf-roofs} must remain the
     headline even if the sphere theorem is proved first and the ray statement demoted to a
     corollary *within the node*. The $L^2$ half likewise remains context for the main
     line, as the node's own $f_m$ example shows; the remark gestures at this in one clause
     and should make it a sentence.
   - A last small over-claim to soften: "The first statement is the form an experiment
     sees" covers complex, non-Hermitian $K$ and all $N$ at once. What an experiment sees
     is its Hermitian, fixed-$N$ slice; the sentence is right about that slice and should
     say so.

In short: the proofs' engines are the Book proofs, but the node is one restatement away from
the Book shape — finite traceless decomposition as the single theorem, roof isometry and
$L^2$ completion as its two corollaries, sphere theorem as proved-or-cited parent — and
several definitions away from being readable by the reader it promises. Hence: FIXES NEEDED
on both standards, with no implication for the accepted mathematics.


