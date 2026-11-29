# Internal review of the recursive-degree checker and combined bridge

Reviewer role: same-model skeptical mathematical/code pass, November 29 approved session. This is internal review with shared context, not independent external acceptance.
Reviewed root-authored file:
`expeditions/050-uniform-recursive-degree/check_recursive_degree.py`.
No repository files were edited by this reviewer.

## Verdict

No substantive defect found in the reviewed checker, its source-legal
varying-auxiliary counterexample, or the combined degree inequality under
the definitions and source hypotheses stated below. The independence claim
should remain scoped to the two algebraic expansion implementations and the
direct ANF test: they deliberately share the field and geometry.

## 1. Numeric and symbolic routes are different checks

`euclidean_chunks` repeatedly performs monic long division by q, returns
the successive remainders, and reconstructs the original polynomial as
`sum_j remainder_j*q^j`. A numeric R step then substitutes the actual frozen
ordinate into the q powers; a numeric C step evaluates each remainder at
the frozen column abscissa. Each path uses the resulting ordinary
univariate polynomial for the next split.

`triangular_columns` instead constructs the explicit monic basis
`X^i*q(X)^j`, with leading exponent `i+deg(q)*j`, and solves for each root
monomial by descending triangular elimination. `joint_child` retains all
frozen node coordinates as formal variables. Its two key transformations
are correct:

    R: (i, previous parameter powers, j)
    C: (j, previous parameter powers, i).

This matches `state.parameters`, which appends each new frozen coordinate
in chronological order. The numeric and joint calculations therefore
have different decomposition and substitution implementations. The
numeric reconstruction checks and triangular zero-remainder checks also
establish their own formal identities, before cross-comparison.

The ANF degree computation is a third kind of check: it is performed on the
numeric truth values across the complete seed cube, rather than read from
the symbolic exponent-weight ledger. An incorrect claim that a nonlinear
geometry map is affine cannot pass merely because the formal weight
assertion passes; the direct ANF values would expose the degree increase
when that increase is attained by a tested monomial.

### Shared components and evidence boundary

Both routes share field arithmetic, the shape plans and q coefficients,
`geometry.descend`, and the frozen coordinates returned by that method.
Thus an incorrect frozen coordinate used consistently by both routes can
survive their equality comparison. The equality count is not an
independent implementation of the source geometry or physical sharing.
Those are separately tested by the geometry/041 bridge and proved in the
geometry argument. The checker's current description, which identifies
the independent numeric Euclidean and symbolic monic triangular
expansions, is appropriately scoped.

Likewise, the `k=6,a=1` case is an algebra-only complete-cube test. It does
not verify the source soundness theorem at a=1. The file states this
restriction explicitly.

## 2. Review of the finite loop coverage

The root polynomial expansion is correct: in characteristic two,

    (X+theta)^e = sum_{i subset_bits e} theta^(e-i) X^i.

The root value check at `theta+seed` tests the translation against
`seed^e`. The polynomial is not silently treated as the global monomial
at unshifted recursive abscissas.

The triangular column table at a node covers every exponent below its
strict ordinary degree cutoff. The post-transform assertions verify both
the sum of binary weights and the child's ordinary cutoff. Numerical
polynomials receive an independent cutoff check on every path and seed.

All public path/fresh-chunk combinations are enumerated at every visited
shape. At an internal shape, offset zero checks the node's fixed-tape
value row. At a leaf, every relative offset is checked. The finite run
therefore covers its stated node/tape and leaf-offset rows; it does not
purport to enumerate all growing parameters.

The row-degree transform uses XOR of encoded field words. Its maximum
nonzero coefficient mask weight is exactly the maximum degree among the
field's binary coordinate functions. This is a vectorial Boolean-degree
calculation, not an ordinary univariate-degree calculation.

## 3. The varying-auxiliary RR control is source-legal

In the `k=8,a=3` control, the first R tape has fresh chunk zero. Its parent
label is `high=seed>>4`. The modified auxiliary is

    c0'(high)=4096 + [high=15]
             =4096 + z4*z5*z6*z7.

This is one constant auxiliary choice for each first-R node, because it
depends only on that node's edge label. It does not depend on the live
coordinate within that node. It is public and can be chosen in polynomial
time.

The perturbation belongs to the fixed envelope: `1` is already a root
field direction. Consequently replacing c0 by c0+flag preserves its coset
modulo that envelope, and preserves the independent extension by all three
auxiliary directions. The rank assertion checks this for every seed. The
subsequent assertion also verifies that the second row's origin and its
six basis directions are independent.

The second fresh chunk is four, whose last selector bit is one and other
auxiliary bits are zero. Consequently its queried point is

    beta + low + (c0'+beta) = low+c0'.

For the root polynomial `T(X)=X+theta`, every relevant q has degree greater
than one, so the q-adic row extension remains the same polynomial T.
The actual honest row is therefore

    low + 4096 + theta + z4*z5*z6*z7.

It has vectorial Boolean degree four; the fixed-auxiliary version has
degree one. The first output coordinate already contains the nonzero
degree-four ANF coefficient, so the claimed increase is exact.

The low subspace and its vanisher never changed. This is a valid
counterexample to deriving joint raw-row degree preservation merely from
fixed low vanishers or the fact that every individual node has legal
affine coordinates. It is not a counterexample to the shape-fixed
auxiliary choice used by the positive construction.

## 4. Combined upper bound

For a YES instance, let r_* be the minimum Boolean degree among genuine
satisfying assignments of the exact padded assignment relation indexed by
H0, using its specified affine binary coordinates. This must mean that
relation, not an unrelated original-machine witness before the source
reduction and padding.

Set

    D0(r)=max(c_sel+3r,1+r),
    C_a=max(1,a_A,a_B),

where c_sel is the selector codimension from Expedition049. It should be
distinguished from the source's separate constant that controls ordinary
degree slack and the two rate exponents.

Choose a satisfying assignment attaining r_*. Its canonical A
interpolant has Boolean degree r_*. Under the existing honest ordinary
degree cutoffs and field margin, the unique honest quotient B has Boolean
degree at most D0(r_*). The joint recursion gives raw A and B rows of at
most those respective degrees. The public circuit bounds are:

| Part | Honest row bound |
| --- | --- |
| raw A recursion | r_* |
| raw B recursion | D0(r_*) |
| A leaf predicates | max(1,r_*+a_A) |
| B leaf predicates | max(1,D0(r_*)+a_B) |
| outer residual circuit | D0(r_*)+1 |
| pins | 1 |
| final honest comparisons/conjunctions | 0 |

Every entry is at most `D0(r_*)+C_a`. This is a valid slightly loose upper
bound. It does not require adding both leaf costs or multiplying the
degree by the recursion depth. If d_* minimizes the maximum seed-row
degree over globally satisfying physical Boolean proofs for this one
public compiler, this constructs a proof giving

    d_* <= D0(r_*)+C_a.

The honest B must satisfy the chosen B-code cutoff, as in the source
completeness/049 quotient setup; merely proving an arbitrary formal
quotient exists is not a substitute for that parameter condition.

## 5. Lower bridge

For any globally satisfying physical Boolean proof, complementary pin
clauses force all public seed bits to their correct values. Gate
equivalence clauses then force the actual public predicates to accept on
every seed. In particular the outer residual vanishes on all tested field
points, including the source constraint domain.

The source's range and clause constraints on that domain extract a genuine
satisfying assignment w on H0. The exact RS checks also force the root
word into its prescribed code, by the recursive distance inequality with
zero child error, if that additional conclusion is wanted. The lower
degree inequality itself only needs the genuine assignment restriction.

The normalized A-root rows give the actual F-valued A word. Restriction to
H0 composes it with a fixed affine map and cannot increase Boolean degree.
On H0 the values are Boolean, so their Boolean assignment degree is no
larger than the maximum degree of the root symbol's bit rows. Those rows
are part of the physical proof row universe. Therefore

    r_* <= deg_2(w) <= maximum physical seed-row degree.

Minimizing the right side over all satisfying physical proofs yields

    r_* <= d_* <= max(c_sel+3r_*,1+r_*)+max(1,a_A,a_B).

This argument applies to the YES-instance, exact-satisfaction quantities
as defined. A global tagged polynomial incurs the separate O(log k)
indicator-header cost on the upper side. Weighted approximate rows do not
inherit this exact sandwich automatically: stability of assignment
restriction/extension and quotient construction is a different question.

## 6. Independent replay

The reviewer ran the unmodified root checker, writing output only to the
reviewer's scratch directory. It completed successfully with:

- 25 shape/fresh tapes;
- all 32 legal root monomials;
- 2,432 vector ANF rows;
- 155,648 numeric/joint scalar equalities;
- 51,200 numeric ordinary-cutoff checks;
- all 256 legal RR counterexample seeds, giving degrees one and four.

Replay JSON SHA-256:

    33c93d597d105710099ea2ece9bc87344f4f27c457fd0134d7046b195e3ff7d7

Replay path:
`/workspace/scratch/6f9932f9433c/nov29-predicate-work/recursive-degree-independent-replay.json`.
