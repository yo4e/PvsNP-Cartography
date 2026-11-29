# A public low-degree Boolean predicate for each recursive RS leaf

Approved November 29 session. Source checkpoint:
`d56c9f3147b220afb4f5999b7e149c966d2017e2`.

**Status.** Elementary written construction and proof, with separate finite
exact controls. This is a specified Boolean implementation of the existing
leaf predicate. It is not a novelty claim, a complete executable source PCP,
formal verification, a new numerical soundness constant, or a complexity
separation. The source geometry hypotheses are discharged by the companion
`recursive-geometry.md`; the circuit argument below states exactly where
they enter.

## 1. The question and the answer

The recursive verifier eventually reads an entire constant-size RS leaf and
tests whether its values are evaluations of a univariate polynomial below
the prescribed degree cutoff. A circuit that computes general Lagrange
denominators and inverts them can create high-degree Boolean intermediate
rows, even when its final honest answer is constantly true. Constant final
acceptance does not bound those intermediate rows.

There is a public implementation with the required semantics on **every
supplied leaf word**, and with every honest gate row of degree at most

\[
\max\{1,r+b-a\}\leq\max\{1,r+a\}.
\]

Here `a` is the fixed rate exponent, `b<=2a` is the leaf dimension, and the
actual queried proof-symbol coordinates have Boolean seed degree at most
`r`. The construction uses the shape-fixed first `b-a` basis directions,
relative-offset slots, linearized subspace polynomials, and a public
constant inverse. It performs no inversion of a seed-dependent quantity.
All auxiliary gates count in this bound, not just completed field outputs.

The exact additive cost is visible in the finite controls: at the actual
`k=8,a=3` RR leaf, a deliberately literal bilinear implementation reaches
degree `r+3` for four distinct honest root monomials.

## 2. Parameters, geometry, and the source predicate

Work in a fixed characteristic-two extension field `E`, with `m` binary
coordinates, over the root field `F=GF(2^k)`. The companion public shape
envelope construction has `m=O_a(k)` and preserves the source symbol-distance
comparison. More generally this section needs only `m=poly(k)`.

Fix a public down tape and leaf shape. Let its dimension be `b`, put

\[
L=2^b,\qquad D=2^{b-a},\qquad \ell=b-a,
\]

and enumerate the `L` leaf reads by relative XOR offsets `t=0,...,L-1`.
The geometry supplies two properties on the complete root seed cube:

1. Each queried field abscissa `x_t(z)` is affine in `z`.
2. The first `b-1` ordered basis vectors of the leaf depend only on its
   path shape, not on the varying node labels.

These are simultaneous statements across seeds. Fixed-node affine
coordinates alone would not suffice. The geometry proof uses the fact that
the potentially variable last direction is multiplied by a constant live
coordinate along a fixed tape. A fixed leaf offset only changes that
constant. The proof also applies to normalized physical rows.

For `a>=1`, `ell<=b-1`. Therefore the first `D` relative-offset anchors have
the form

\[
x_i(z)=x_0(z)+u_i\quad(0\leq i<D),
\]

where `u_i` run through one fixed `ell`-dimensional binary subspace `U`.
No seed-dependent sorting or conversion to absolute leaf order is needed.
For every target slot define the affine public map

\[
T_t(z)=x_t(z)+x_0(z).
\]

All `L` abscissas are distinct at each seed. This follows from the genuine
leaf affine-space basis, and is essential for the interpolation equivalence.

The source recursion stops at `b<=2a`. If the root dimension exceeds `2a`,
each terminal child has `b>=a+1`: a column child of a node of dimension
`d>2a` has dimension `ceil(d/2)>=a+1`, and a row child has dimension
`floor(d/2)+a>=2a`. Thus `1<=ell<=a` on all such leaves. A root already of
dimension at most `2a` is one of finitely many parameter sizes for fixed
`a`; it can be checked directly. When `b=a`, the formula below works with
`D=1,ell=0`. When `b<a`, the positive strict degree cutoff is below one,
so the permitted polynomials are constants; the bounded-size direct
constant-word check handles this case without pretending `D` is a positive
integer power with nonnegative exponent.

BV14 describes the stopping rule and complete leaf degree test in Section
6 (printed p.17), defines its recursive affine spaces in Definition 6.2,
and gives the fixed-bit query routing in Claims 6.3--6.4. It does not fix an
arithmetic implementation of the leaf membership test. The theorem here is
an implementation choice for the repository's concrete variant, whose
physical sharing and pin clauses were specified in Expedition 038.

## 3. Linearized Lagrange weights with no seeded inverse

The monic vanishing polynomial of the fixed binary subspace `U` is

\[
Z_U(X)=\prod_{u\in U}(X+u)
      =\sum_{j=0}^{\ell}b_jX^{2^j},
\qquad b_\ell=1.
\]

Its formal derivative is the constant `b_0`, and `b_0!=0` because its roots
are distinct. All coefficients and `b_0^{-1}` are public constants attached
to this leaf shape. They can be constructed from the fixed basis with the
usual linearized recurrence; here the subspace itself has constant size.

For anchor `u_i`, define the polynomial

\[
\lambda_i(T)
 =b_0^{-1}\sum_{j=0}^{\ell}b_j(T+u_i)^{2^j-1}.
\tag{1}
\]

This is the formal quotient

\[
\lambda_i(T)=\frac{Z_U(T)}{(T+u_i)b_0}.
\]

The displayed fraction describes a polynomial identity, not a pointwise
division circuit. In fact, since `u_i` belongs to `U`, additivity gives
`Z_U(T+u_i)=Z_U(T)`, and dividing the explicit linearized polynomial by
`T+u_i` gives (1). The exponent for `j=0` is zero, so that term is well
defined at `T=u_i`. Consequently

\[
\lambda_i(u_h)=\begin{cases}1,&h=i,\\0,&h\ne i.\end{cases}
\]

Each `lambda_i` has univariate degree at most `D-1`. Thus, for arbitrary
supplied symbols `y_0,...,y_{L-1}`, the unique degree-`<D` polynomial matching
the anchors, in coordinates translated by `x_0`, is

\[
P(T)=\sum_{i=0}^{D-1}\lambda_i(T)y_i.
\]

The public leaf predicate is the conjunction, for every `t>=D`, of

\[
R_t=y_t+\sum_{i=0}^{D-1}\lambda_i(T_t)y_i=0.
\tag{2}
\]

If the word belongs to the leaf code, uniqueness of interpolation gives all
identities (2). Conversely, if (2) holds, the displayed `P` supplies the
required polynomial on every leaf point. Translation by `x_0` preserves
univariate degree. This proves equivalence on every supplied word and every
seed; honesty is not used in this semantic argument.

In particular, anchors and target slots remain the existing fixed relative
query slots. This replacement adds neither proof symbols nor a new choice
of witness, and it does not alter which field words pass a leaf test.

## 4. A degree bound for all actual Boolean intermediate gates

Every fixed-tape public coordinate map is compiled from its affine matrix
over `F_2`. The matrix can be obtained from the geometry recurrence, or by
evaluating the already-proved affine map at zero and the `k` basis seeds.
This is a polynomial number of evaluations. Evaluating a generic
variable-basis expression at runtime is not the proposed implementation.

For `Y=T_t+u_i`, generate powers in (1) by

\[
H_0=1,\qquad H_{j+1}=H_j^2Y.
\]

Then `H_j=Y^{2^j-1}`. Use these precise bit-level operations:

- fixed affine maps, field squaring, and multiplication by fixed field
  constants are XOR circuits;
- field multiplication uses bilinear bit products (AND gates) followed by
  XOR gates in a fixed public field basis;
- all sums are XOR circuits.

Inductively, each bit of `H_j` and every gate used to create it has degree
at most `max(1,j)`. Squaring is binary linear, so it preserves the previous
degree; multiplication by the affine `Y` gives bit products of degree at
most `j+1`; XOR partial sums do not increase degree. The public coefficient
gates therefore have degree at most `max(1,ell)`.

Suppose the actual honest input rows `y_i(z)` have vectorial Boolean degree
at most `r`. The bilinear implementation of `lambda_i(T_t)y_i` then has
every bit product and partial sum of degree at most `r+ell`, except for the
already allowed degree-one public inputs when that is larger. Partial
residual sums have the same bound. Thus every gate up through formation of
each completed field residual satisfies

\[
\deg_2(\text{gate row})\leq\max\{1,r+\ell\}.
\tag{3}
\]

Now use honest RS membership. Each completed residual bit is identically
zero as a function of seed. Implement its equality-to-zero check only
**after** the entire field residual is formed, by complementing these bits
and ANDing them. Every gate in this comparison is then constant on the
honest proof. Every leaf-output bit, and every intermediate gate of the
AND over leaf tests and fixed tapes, is likewise constantly true on the
honest proof. For dishonest words these same circuits perform the exact
semantic test already proved in Section 3.

This ordering is public and witness independent. It does not simplify an
unknown honest residual at compilation time. Different supplied proofs
use the same circuit topology and receive their actual computed outputs.

The bound is an existence statement for this circuit implementation; it
does not hold for every semantically equivalent circuit. It also does not
claim weighted-error stability under approximate input substitution.

## 5. Polynomial cost and fixed query clauses

For fixed `a`, the quantities `L<=2^(2a)`, `D<=2^a`, and `ell<=a` are
constants. An `m`-coordinate field product can be implemented with `m^2`
AND gates and at most `m^3` XOR gates by its fixed multiplication tensor.
Squaring or constant multiplication costs at most `m^2` XOR gates. Affine
seed maps cost at most `O(mk)` XOR gates. Accordingly each full leaf test
has `poly(k)` size and a polynomial-time constructible description. The
number of complete fresh tapes is polynomial in `k` for fixed `a` and
recursion depth `O(log k)`. These bounds include all bit operations, not
unit-cost field arithmetic alone.

Use the existing gate-equivalence CNF compilation: each gate's proof row
is `(gate_id,z)` and has its identity query; an input proof bit uses its
existing normalized signed projection; public seed pins have the two
complementary coordinate clamps. Symbols contribute `m=poly(k)` bit
indices, so their tags cost `O(log k)` bits. Padded literals, duplicate
reads, output units, and all pins remain actual clause occurrences.

No seeded reordering circuit is present. Computing the equivalent
membership test on the relative slots preserves the original physical
sharing. Affine abscissas are internal public calculations, not query
addresses replacing the normalized projections.

### Field rejection and the raw Boolean failure count

Write `N=2^k` and let `gamma` be the inverse-polynomial field rejection
lower bound supplied by the source-compiler derivation, with the same
fixed rate exponents. The leaf replacement leaves every individual field
test unchanged. Hence it does not weaken that `gamma`. The companion
geometry audit separately accounts for enlarging the field: root symbol
distances agree through coefficient projection, and the invoked bivariate
agreement constant is uniform in the ambient field. This note does not
extract a new numerical value for `gamma`.

For an arbitrary assignment to all Boolean proof rows, let `E_pin` count
wrong pin cells `b_i(z)!=z_i`, and let `F_ord` count all failures of ordinary
gate and output clauses over seeds, with multiplicity. At every seed
rejected by the correct public field predicate, either some pin cell is
wrong or an ordinary gate/output clause fails. Thus

\[
F_{\rm ord}+E_{\rm pin}\geq\gamma N.
\]

For pin `i`, its two clamp clauses contribute exactly twice the number of
wrong pin cells, because each clamped point has two seed preimages. The
complete raw Boolean failure total therefore satisfies

\[
F_{\rm raw}=F_{\rm ord}+2E_{\rm pin}\geq\gamma N.
\tag{4}
\]

If the new circuit has `M` clauses, sampling them uniformly gives a
normalized rejection lower bound `gamma/M`. The numerator in (4) is the
raw, unnormalized bound; the new `M` must be paid rather than copied from
an earlier circuit. Finite one-block gate counts below are not a value of
this full source-verifier `M`.

For future approximation statements, literal occurrence and fiber weights
must also be recomputed for this topology. Full-offset raw/gate reads have
fiber one; pin clamps have fiber two. A valid conservative row charge is
the sum, over its actual literal occurrences, of their maximum fibers.
The usual literal-error union bound then applies. The present exact-degree
construction has zero approximation error and needs no claim that old and
new occurrence weights coincide. It does not reverse this sufficient
union bound into an exact sensitivity or a necessary approximation test.

## 6. A fallback without the fixed-prefix hypothesis

The stronger `r+ell` result uses the public anchor subspace. Even if only
the affine point maps were available, the leaf's bounded arity would still
give a division-free alternative. Use any fixed `D` distinct anchor slots.
For each additional slot, form the determinant of the `(D+1)` rows

\[
(1,x_i,x_i^2,\ldots,x_i^{D-1},y_i).
\]

Expand only along the single `y` column. Each coefficient is a Vandermonde
product of `binom(D,2)` affine point differences; signs are immaterial in
characteristic two. Each term contains exactly one proof symbol. The
anchor Vandermonde is nonzero at every seed, so vanishing of all these
determinants is equivalent to membership on arbitrary supplied words.
No reciprocal or zero-denominator branch is needed.

Compute the coefficient products first, then their products with the
single `y_i`, and form the field residual before any equality comparison.
Every honest gate row has degree at most

\[
\max\{1,r+\tbinom D2\}.
\]

Since `D<=2^a`, this is also `r+O_a(1)`. A generic determinant circuit
that repeatedly multiplies expressions already containing proof values
does not justify this bound; the stated linear-in-answers expansion does.
The sharper construction in Sections 3--4 is preferable once the actual
fixed prefix has been established.

## 7. Finite controls and their precise limits

Run `check_leaf_predicate.py` from any directory, passing `--repo-root` if
it is outside a repository expedition. It uses explicit `require` checks,
so Python optimization cannot remove its checks. `leaf-predicate-results.json`
records the result.

**Independent arbitrary-word semantics.** In independently implemented
`GF(4)`, enumerate all 24 orderings of the four distinct points and all
256 supplied words at each ordering. For all **6,144** cases, exhaustive
degree-`<2` polynomial membership, the determinant predicate, and the
linearized-weight predicate agree. The 384 accepted cases count each
ordering separately. The degenerate-point control `(0,0,1,2)` with values
`(0,0,0,1)` is accepted by the singular determinant but is not a
degree-`<2` evaluation word. This deliberately retains the distinctness
hypothesis rather than obscuring it.

**Actual source-shaped leaf.** Reuse Expedition 041's actual shared-cell
`k=8,a=3` oracle over `GF(2^16)`, not an invented independently filled
leaf. Fix the RR fresh labels to `(3,5)` and run all 256 root seeds. Each
64-point leaf is enumerated in its actual relative-offset order. Its
eight anchors have fixed differences `0,...,7`, and its subspace polynomial
has ascending Frobenius coefficients `(49,86,102,1)`, with public
`49^{-1}=69`. All 64 point maps are affine. The new formula agrees with
the direct product-and-inverse Lagrange implementation on **114,688**
coefficient entries. Across four actual honest canonical extensions,
one-anchor and one-target corruptions, and extra arbitrary field words,
**3,328** predicate comparisons agree; **2,048** single-cell corruptions
are rejected.

**Every bit gate of one nontrivial residual.** The target relative offset
32 toggles the variable last leaf direction. For this target, the checker
explicitly constructs the public affine maps, all coefficient powers,
fixed linear transforms, bilinear products, residual sums, and the final
zero test. Each wire is evaluated on the complete 256-seed cube; its ANF
degree is computed, and every gate is counted even when its value happens
to equal another wire. No proof-dependent constant folding occurs.

| Actual root monomial | Root degree `r` | Public coefficient gate peak | All honest gate peak | Bound `r+3` |
| --- | ---: | ---: | ---: | ---: |
| `X` | 1 | 3 | 4 | 4 |
| `X^3` | 2 | 3 | 5 | 5 |
| `X^8` | 1 | 3 | 4 | 4 |
| `X^31` | 5 | 3 | 8 | 8 |

All four runs have the same **40,453**-gate topology: 8,208 AND gates and
32,245 XOR gates. The final zero-comparison gates are constant. The
conservative standard template count is 153,605 ordinary clauses for
this one residual block, plus 16 pin-clause occurrences if its eight seed
pins are included locally. Constants are hardwired; fixed-sign tautological
or padded templates may be retained. These counts are scoped to this
unoptimized block, not the entire leaf or source construction.

These computations discriminate actual intermediate degree from final
acceptance, compare different semantic implementations, and preserve an
explicit degenerate-abscissa failure. They do not prove the growing
geometry, source soundness, or general degree lemma; those require the
written arguments and their stated source dependencies.

## 8. Dependencies and consequence

- Ben-Sasson and Viola, [Short PCPs with projection queries, ECCC TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/),
  Section 6, Definition 6.2, Claims 6.3--6.4, and Lemma 1.6. The source
  supplies the RS leaf test and gate-encoding framework, not the
  Boolean-degree bounds proved here.
- Ben-Sasson and Sudan, [Short PCPs with polylog query complexity](https://people.csail.mit.edu/madhu/papers/2005/rspcpp-full.pdf),
  Lemma 6.13, as used and scoped in the source-compiler and geometry audits.
- `expeditions/038-recursive-query-fibers/source-compiler.md`: specified
  physical sharing, fixed query clauses, field/root alignment, field
  rejection, and pin charging.
- `expeditions/048-recursive-row-normalization/normalization.md`: one shared
  physical row normalization and fixed signed query maps.
- `expeditions/049-accepting-seed-degree/linearized-degree.md`: the
  selector recurrence, outer-circuit bound, and distinction between exact
  degree and approximation.
- Companion `recursive-geometry.md`: shape-fixed low subspaces and anchor
  prefix, affine actual point maps, polynomial field margin, and honest
  raw-row degree preservation.

Combining the companion raw-row bound with (3) removes the suspected
seeded-interpolation reciprocal obstruction for this public compiler.
The outer residual construction from Expedition 049 must still be included
with its own bound. The resulting exact honest-certificate bound is a
sufficient statement tied to the genuine assignment's Boolean degree; it
does not assert that every hard YES instance has an assignment of the
required low degree, or that approximate assignments extend stably.
