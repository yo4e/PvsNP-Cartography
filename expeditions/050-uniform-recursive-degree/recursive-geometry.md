# Public envelopes, affine recursive coordinates, and honest raw degree

Date: 2026-11-29 night. Source checkpoint: `d56c9f3147b220afb4f5999b7e149c966d2017e2`.

Status: written scoped argument, with bounded implementation controls;
novelty-unknown. This is an explicit choice of legal auxiliary directions in
the fixed-`a` recursive RS geometry. It does not assert the same degree bound
for arbitrary choices of node-dependent auxiliaries, an arbitrary Boolean
compiler, or a universal complexity hierarchy. No Lean verification or
independent external review is claimed.

The source geometry and ordering are Ben-Sasson--Viola,
[Short PCPs with projection queries](https://eccc.weizmann.ac.il/report/2014/017/download/),
Definition 6.2 and equations (6)--(9). The corrected parent/rectangle
selector convention is the one already audited in Expedition038. The
algebraic input is Expedition049's fixed-q filtered-basis lemma; the
canonical exponent-weight identity is also Carlet,
[Boolean Functions for Cryptography and Coding Theory](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf),
Proposition 6, printed p.63.

## 1. Precisely what is fixed

Let `a>=1` be fixed and `k>=a` (the main recursive case is `k>2a`),
let `F=GF(2^k)`, and begin with the affine root
`theta+F` in an extension `E`, where `theta` is outside `F`. A node of
dimension `d` has origin `alpha` and ordered binary basis
`b_1,...,b_d`, with the `d+1` elements `alpha,b_1,...,b_d` independent.
At an internal node `d>2a`, set `ell=floor(d/2)` and

\[
 U_S=\operatorname{span}_{\mathbf F_2}(b_1,\ldots,b_\ell),
 \qquad q_S(X)=\prod_{u\in U_S}(X+u).
\]

The polynomial `q_S` is monic, separable, and binary-linearized, of degree
`2^ell`. Its kernel in `E` is exactly `U_S`.

Here `S` denotes a word of R/C edge types. A *shape-fixed* quantity can
depend on `S,k,a` and the public field representation, but cannot depend
on the edge labels selecting a particular node of that shape.

There are two different prefix assertions.

1. **Even with arbitrary legal source auxiliaries**, the prefix of length
   `d-a` is shape-fixed. At the root all directions are fixed. If the
   assertion holds at an internal node, then `ell<=d-a`. An R child keeps
   precisely the fixed low prefix of length `ell=d_R-a`. A C child maps
   the fixed high prefix through the fixed `q_S`, retaining
   `d-a-ell=d_C-a` fixed directions. Induction proves the assertion.
   Therefore the low subspace and vanisher are already shape-fixed under
   the source's ordered-basis convention. The abstract seed-dependent-q
   counterexample in Expedition049 is not an example of this recursion.
2. **With the public auxiliary choice below**, the stronger prefix of
   length `d-1` is shape-fixed. Only the final direction can vary with
   node labels. This stronger assertion gives affine physical points,
   affine frozen polynomial parameters, and fixed leaf anchor differences.

The full ordered basis is generally not shape-fixed. Conflating the full
basis with either fixed prefix would invalidate the argument.

## 2. A public envelope removes the simultaneous independence problem

For each shape construct a binary subspace `W_S` containing every possible
origin and full basis vector of every node of that shape. Initially

\[
 W_\varnothing=\operatorname{span}_{\mathbf F_2}(F,\theta),
 \qquad \dim W_\varnothing=k+1.
\]

At an internal shape, choose public vectors `c_0,...,c_{a-1}` independent
modulo the whole `W_S`. Deterministically scan a fixed binary basis of `E`,
adding the first vector outside the current span until `a` vectors have
been added. The choice depends only on the shape. In particular it is
legal at every actual node of that shape simultaneously.

Write a current binary coordinate as `(u,v)`, where `u` is the low
`ell`-bit block. Let

\[
 \beta=\alpha+\sum_{i=\ell+1}^{d}v_i b_i,
 \qquad
 \eta=c_0+\sum_{i=1}^{\ell}u_i b_i
                  +\sum_{j=1}^{a-1}A'_j c_j.
\]

The R child has origin and ordered basis

\[
 \beta;\quad b_1,\ldots,b_\ell,c_1,\ldots,c_{a-1},c_0+\beta,
 \qquad d_R=\ell+a.
\]

Its public prefix has length `d_R-1`. All these vectors and the origin
belong to

\[
 W_{SR}=W_S+\operatorname{span}(c_0,\ldots,c_{a-1}),
 \qquad \dim W_{SR}=\dim W_S+a.
\]

The C child has origin and ordered basis

\[
 q_S(\alpha);\quad q_S(b_{\ell+1}),\ldots,q_S(b_d),
 \qquad d_C=d-\ell.
\]

Its first `d_C-1` vectors are fixed, and an envelope is

\[
 W_{SC}=q_S(W_S),\qquad \dim W_{SC}=\dim W_S-\ell.
\]

The dimension equality uses `ker q_S=U_S subset W_S`. It is not an
assumption that `q_S` is injective on the whole envelope.

Both child affine bases remain valid. For R, projecting a purported
dependence modulo `W_S` first forces all auxiliary coefficients to zero;
the remaining dependence would put `alpha` in the parent's direction
space. For C, a dependence among `q_S(alpha)` and the high images would
put `alpha` plus a high combination in `U_S`, again contradicting the
parent's affine independence. This also proves that the child origin is
nonzero and outside its direction space.

No union over exponentially many individual nodes is enumerated. One
binary linear-algebra computation per shape suffices.

## 3. Explicit ambient-field and representation costs

For `k>2a`, the maximum depth is

\[
 h=1+\lfloor\log_2(k-2a)\rfloor.
\]

Indeed the R branch maximizes the child dimension, and its excess over
`2a` is repeatedly replaced by its floor half. Along any path,

\[
 \dim W_S\le k+1+a\,\#R(S)\le k+1+ah.
\]

Only internal nodes need shape-fixed auxiliary directions. An internal
shape at depth at most `h-1` needs at most `k+1+ah` ambient dimensions
after its `a` fresh auxiliary vectors are added. Put

\[
 M=\max\{k+a+1,\ k+1+ah\},
 \quad t=\min\{2^j:2^j k\ge M\},
 \quad E=\mathrm{GF}(2^{m}),\ m=tk.
\]

For a root that is already a leaf, take `h=0`; the first term in `M`
handles its unused source labels. For the recursive case `h>=1`,
`M=k+1+ah`. The tower has `m<2M=O_a(k)` binary coordinates and
`t=O_a(1)` over `F`. A quadratic extension alone need not meet this
construction's bound: `k=12,a=4,h=3` gives `M=25>24`, hence `t=4,m=48`.
This is a sufficient envelope budget, not a lower bound proving that
every possible quadratic-field construction fails.

The extension can be constructed deterministically in polynomial time
given the original representation of `F`. At each quadratic step, compute
the absolute binary trace on the current field basis and select the first
basis element `c` of trace one. Adjoin a root of `T^2+T+c`. The trace
criterion proves irreducibility; the absolute trace is a nonzero linear
functional, so this search succeeds. Iterating produces the required
power-of-two extension with explicit arithmetic. The first tower
generator supplies `theta`.

All `q_S` are represented by at most `ell+1` linearized coefficients or an
`m` by `m` binary matrix. Their coefficients can be computed by the
recurrence `Z_{U+<b>}=Z_U^2+Z_U(b)Z_U`. Envelopes and auxiliary vectors are
computed by binary Gaussian elimination. There are fewer than
`2^(h+1)=O(k)` path shapes, so all public data and algorithms have
polynomial cost in `k`, for fixed `a`. This claim does not use brute-force
search for a degree-`k` irreducible polynomial: the base field is supplied.
The checker's small base fields use a separately identified finite fixture
search and certify each resulting modulus by Rabin's criterion.

**Unused leaf auxiliary labels.** Definition 6.2 also lists `a` auxiliary
vectors at a leaf, while explicitly excluding those vectors from node
queries. To supply its literal labels, complete each actual leaf's
independent tuple `(alpha,b_1,...,b_d)` by ordinary binary elimination.
No shape-fixed leaf completion is needed. If the root is internal, then
`d<=2a` at a leaf and
`m>=k+a+1>=3a+2>d+1+a-1`; the required `a` extra independent vectors exist.
For a root leaf, `m>=k+a+1` gives the same conclusion directly. These
per-node labels are never used in another vanisher, field point, query,
or Boolean predicate. They therefore create no hidden degree premise.

**Accounting.** A field symbol now has `m=O_a(k)` bits. Relative to the
already normalized coordinate/query model, the number of symbols and
the fresh-coordinate tags are unchanged; symbol bit rows incur only the
factor `m`, and a bit index uses `ceil(log2 m)=O_a(log k)` bits. Thus the
existing `k+O_a(log k)` address width and polynomial query bound retain
their form. The coefficient projection `E -> F` in a basis containing
`1` still fixes `F`, so the earlier root-sharing projection argument does
not require `E/F` to be quadratic. The exact source soundness hypotheses,
including the positive choice of `a`, remain separate obligations.

## 4. The affine token invariant, including C ancestors and offsets

Fix a path shape and every fresh coordinate chunk on that path, as in
Expedition048's normalized rows. The original root seed bits still vary
over the complete `k`-cube. Current live coordinate tokens are either
original seed bits or fixed fresh bits; the source transitions only split
blocks, retain a block, and append fresh bits.

Maintain the following stronger invariant.

* Every origin and the final basis vector is an affine `E`-valued function
  of the original seed.
* All preceding basis vectors are public constants.
* If the final basis vector is nonconstant, its live coordinate token is
  a fixed fresh bit, not a varying root bit.

Before the first R edge every basis vector is constant. At an R edge,
the high dot product defining `beta` is affine: all varying seed tokens
multiply fixed directions, and a possibly varying final direction has a
fixed coefficient. The new final direction `c_0+beta` is affine and its
coefficient is the new final fresh bit. All other child directions are
fixed. At a C edge, the high coordinate block preserves that same final
token; the fixed linear map `q_S` preserves affinity of both the origin
and final direction. It also preserves all constant directions. This
proves the invariant for arbitrary mixed paths, not only repeated R.

Consequently the actual point

\[
 X_S(z)=\alpha_S(z)+\sum_i \rho_i(z)b_{S,i}(z)
\]

is affine. The R parameter `q_S(beta)` is affine, and the C parameter
`eta` is affine because it uses only fixed low directions and fixed
public auxiliaries.

A fixed XOR leaf offset merely complements some tokens. In particular a
fixed final token remains fixed after complementation. Thus **every
fixed leaf slot**, as well as every stored normalized raw row, has a
jointly affine actual point and affine frozen parameters. No product of
two independently varying seed functions was silently treated as linear.

## 5. Canonical aliases retain exactly their previous meaning

For a row fresh chunk `(A',tau)`, its point is

\[
 X_R=\beta+\sum_{i\le\ell}u_i b_i
        +\sum_{j=1}^{a-1}A'_j c_j+\tau(c_0+\beta).
\]

At `(A',tau)=(0,0)` this is the parent point. Its frozen ordinate is
`q_S(beta)=q_S(parent point)`. At `tau=1`, it is precisely `eta`,
independent of the row label `beta`. The corresponding column point is
`q_S(alpha)+sum v_i q_S(b_i)=q_S(beta)`. Thus the row and column views
evaluate the same pair `(eta,q_S(beta))` in the bivariate extension.

These are the same parent-copy and rectangle aliases as Expedition038,
with the corrected zero/one selector polarity. Changing auxiliary field
elements and increasing the ambient representation does not change a
single coordinate partition, saved edge label, fresh tag, or canonical
address rule. In particular the normalized physical rows are root rows
or shapes ending in R with nonzero final auxiliary chunk; earlier fresh
chunks remain unrestricted, as required by Expedition048.

## 6. A joint polynomial invariant prevents degree loss at every level

Let the honest root polynomial be `P in F[X]`, with ordinary degree
strictly below `2^(k-a)`. For nonzero `P`, put

\[
 r=\max\{\operatorname{wt}_2(e):[X^e]P\ne0\}.
\]

This equals its vectorial Boolean degree on `F`. The same polynomial is
canonical on both `F` and `E`, so it has the same degree on `E`.
Translation gives the honest root-node polynomial `P(X+theta)` with
the same degree bound. The zero case is immediate.

For a shape `S` of dimension `d`, maintain a polynomial with coefficients
fixed independently of the root seed,

\[
 H_S(X;T_1,\ldots,T_j),\qquad \deg_X H_S<2^{d-a},
\]

such that every monomial has total binary exponent weight at most `r`.
The old formal parameters specialize to the affine frozen values selected
along the path. The polynomial then equals that actual node's honest
univariate polynomial. Keeping the parameters formal is essential: node
polynomial coefficients generally vary with the node labels.

Expand its active variable using the shape-fixed vanisher:

\[
 H_S(X;\mathbf T)
   =G_S(X,q_S(X);\mathbf T),\qquad \deg_X G_S<2^\ell.
\]

For completeness, the fixed-q lemma works with the strict power-of-two
cutoff `2^s`, here `s=d-a`. The polynomials

\[
 X^i q_S(X)^j,\quad i<2^\ell,\ j<2^{s-\ell},
\]

are a triangular basis of all polynomials of degree below `2^s`, with
distinct leading exponents `i+2^ell j`. The subfamily with
`wt2(i)+wt2(j)<=b` is contained in the ordinary monomial weight-`<=b`
subspace: each Frobenius factor is linear, so its canonical polynomial
has that Boolean-degree bound. Both subspaces have dimension
`sum_{e<=b} binom(s,e)`. Hence they are equal, and this change of basis
preserves every binary-weight filtration inside the ordinary cutoff.

Apply this to the coefficient of each old-parameter monomial
`T_1^e1...T_j^ej`. Its active-variable weight budget is
`r-sum wt2(e_i)`. The q-adic change preserves that budget, while the old
exponents are unchanged. Therefore `G_S` still has total binary weight
at most `r` with fixed coefficients. This is not merely a separate
fixed-node estimate.

For an R child, define the next formal polynomial by replacing the active
`Y` of `G_S(X,Y;T)` by a new formal parameter. Its actual value is
`Y=q_S(beta)`, and `X` remains active. Its active ordinary degree is
strictly below `2^ell=2^(d_R-a)`. On the `2^ell` shared parent abscissae,
`q_S(X)=q_S(beta)`, so this is precisely the unique interpolated row
polynomial in the honest source extension.

For a C child, replace the first variable of `G_S` by a new formal
parameter whose actual value is `eta`, and rename `Y` as the active
variable. Its active ordinary degree is strictly below
`2^(d-ell-a)=2^(d_C-a)`. It is the honest column polynomial on the common
rectangle. In each case the total binary-weight bound remains `r`.

Induction therefore handles all depths and all R/C mixtures. Finally,
substitute the affine parameter values and the actual affine field point
for a stored row or fixed leaf offset. Each exponent contributes at most
its binary weight, because Frobenius maps are binary-linear. Thus every
honest raw field-valued row and every fixed raw query slot has Boolean
degree at most `r`, with **no multiplicative or additive depth loss**.
The physical root rows are included and attain `r`, so the maximum over
honest raw physical bit rows is exactly `r`.

This proves a property of the actual recursive interpolation, not of the
generally incorrect assignment obtained by evaluating the original root
polynomial at all child abscissae. It is a structural degree result; it
does not promise to write an exponentially long honest proof in
polynomial time or to compress an arbitrary root polynomial.

## 7. Consequence for the constant-size leaf anchor block

At a leaf of dimension `b<=2a`, put `ell_leaf=b-a` and
`D=2^ell_leaf`. Since `ell_leaf<=b-1`, the first `ell_leaf` directions
belong to the public fixed prefix. Relative-offset slots `0,...,D-1`
therefore form `x_0(z)+U`, with `U` a shape-fixed binary subspace of
dimension `ell_leaf`. Their differences are constant even when `x_0`
varies. Every other relative-offset point is affine by Section 4.

This is the exact geometric premise needed for the division-free
linearized Lagrange coefficient construction: if `Z_U(T)=sum_j c_j T^(2^j)`
then its constant derivative `c_0` is nonzero, and

\[
 \frac{Z_U(T)}{T c_0}
   =c_0^{-1}\sum_j c_j T^{2^j-1}
\]

is a polynomial with binary degree at most `ell_leaf<=a`, including at
`T=0`. Translating by the fixed anchor differences gives all Lagrange
weights. A Frobenius-based circuit can keep every used weight gate within
this degree and each weight-times-honest-value gate within
`max(1,r+ell_leaf)<=r+a`; the maximum accounts for public affine input
gates when `ell_leaf=0`. For `ell_leaf=0` the single weight is constant
and requires no nonconstant coefficient computation.
The separate predicate audit must track the actual chosen Boolean
gate implementation and its soundness; no arbitrary compiler is covered.

## 8. Finite checks and their limits

`recursive_geometry.py` implements actual binary fields and iterated
quadratic towers, the public envelope construction for every path shape,
numeric descent, independent symbolic affine-token descent, and unused
leaf-label completion. `check_recursive_geometry.py` checks:

* `(k,a)=(6,1),(8,3),(10,3),(12,4),(15,3),(17,4),(21,3),(33,3)`;
* the complete root seed cubes for `k=6,8`, and explicitly generated
  deterministic seed samples for the larger cases;
* all path shapes, with specified zero/full, unit/complement-unit and
  alternating fresh tapes;
* full affine-basis independence, envelope membership, fixed public
  prefixes, jointly affine frozen parameters, and every leaf XOR offset;
* parent-copy and rectangle aliases in the actual field;
* the fixed anchor difference space at every tested leaf, and the unused
  source leaf-label independence;
* exact compatibility with Expedition041's `k=8,a=3` field modulus,
  trace-one constant, and both auxiliary tuples;
* the `k=12,a=4` case that uses the fourfold ambient extension, plus mixed
  C-before-R paths and depth five at `k=33,a=3`.

The JSON gives the exact counts and sampled scope. Every check uses an
explicit `require`, so optimized Python cannot silently remove it. These
are finite implementation controls for the written argument. In
particular `a=1` is an algebra-only control and does not establish the
source verifier's positive soundness gap. The arithmetic checker's
quadratic budget exhaustion is not a general impossibility theorem about
smaller fields.
