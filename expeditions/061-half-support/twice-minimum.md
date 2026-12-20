# Support at twice the minimum in binary Reed–Muller codes

Here is the general-degree argument behind the quadratic investigation.
We give the combinatorics separately from the field calculation so the
use of affine equivalence has a precise boundary. All vector spaces in
this file are binary. These are internal derivations, with novelty unknown.

Let C be an r-dimensional subcode of RM(d,b), the functions of Boolean
degree at most d on b bits. Assume 2 ≤ d ≤ b, put M = 2^(b−d), and let S
be the union of all supports. Suppose |S| ≤ 2M.

* If r ≥ 2, some word of C is the indicator of a codimension-d flat.
* If r ≥ 3, the code has one of the following descriptions in affine
  coordinates. A product over zero common coordinates is 1.
  1. Its support lies in a codimension-(d−1) affine flat. There the
     words are affine functions, extended by zero outside that flat.
  2. It has dimension three. With K the product of d−2 independent
     coordinate bits, it is K times the span of **xy, xz, yz**.
  3. It has dimension three. With the same convention it is K times
     the span of **xy, zw, xz**.

The letters outside K are further independent coordinates, so the last
two cases require b ≥ d+1 and b ≥ d+2 respectively. They use exactly
2M points. Case 2 will be called the triangle and case 3 the cross.
In particular, rank at least four forces case 1. The first bullet alone
will suffice for dimension two. For d=2 see also the separate
[quadratic derivation](geometry.md).

## Minimum and next-weight gap

A nonzero word of degree at most d has weight at least M. Fix every
coordinate outside a monomial of maximum degree e. The parity on each
remaining e-cube is one, so there are at least 2^(b−e) ones.

At equality the support is an affine flat. For d<b, every hyperplane
splitting the support has at least M/2 points of it on each side by the
same lower bound on the restrictions. Translate a support point to zero
and take the span of the translated support. Every nonzero linear form on
that span is balanced on the support. Character orthogonality makes its
indicator constant on the span. For d=b equality means a singleton.

For completeness the only further weight fact we need is that weight
strictly below 3M/2 forces minimum weight for any nonzero word. Induct
on b, with d=0 or d=b immediate. Split in one coordinate. If exactly one
slice is nonzero, that slice has degree at most d−1 (it equals the
difference of the slices), so induction with minimum M works. Otherwise
the two nonzero slices have minimum M/2. One must have weight below 3M/4,
hence by induction has support an affine flat A of size M/2. If the two
slices agree we are done. Their nonzero difference has degree at most
d−1 and weight at most the original weight, hence by induction support
a flat T of size M. The original weight is

    |A| + |A symmetric-difference T| = M + 2 |A minus T|.

If A is not contained in T, at least half of A lies outside T. This
contradicts the strict inequality. This proof uses only the gap in the
classical low-weight classification, including the small end cases.

## At most two exceptions

Each point of S contributes to exactly half the codewords. Thus

    sum over nonzero f of (wt(f) − M) = 2^(r−1) |S| − (2^r−1) M ≤ M.

Call a word of weight M a minimum word. At most two nonzero words are
not minimum, by the gap. This gives the first bullet. For r ≥ 3 the
minimum words span C since 2^r−3 > 2^(r−1)−1. We assume r ≥ 3 below.

For a minimum word f let A_f be its supporting flat and U_f the d-space
of linear forms constant on that flat. Its affine constraints are the
specified constants on U_f. Two consistent systems with normal spaces
meeting in dimension d−j have intersection size M/2^j. Inconsistent
systems give empty intersection. Thus for distinct minimum words f,g,
their sum is minimum exactly when the constraints agree on their common
(d−1)-space and j=1. This observation keeps track of the affine offsets.

## A pair of normal spaces meeting in dimension at most d−2

Take such f,g. Their sum is exceptional, even if their supporting flats
are disjoint. Each coset outside the span of f,g has four words, of which
at least three are minimum. In that square choose h so h,h+f,h+g are
minimum (the corner opposite a missing vertex works). Write U,V,W for
the normal spaces of f,g,h. The two (d−1)-spaces W ∩ U and W ∩ V
inside W meet in dimension at least d−2. Consequently

    D = U intersect V has dimension d−2 and D is contained in W.

The constants on D agree by compatibility with h. On the common affine
slice for D choose coordinates x,y for U modulo D, and z,w for V modulo
D. Choose x and z along the extra directions of W intersect U and W
intersect V. Their affine offsets can simultaneously be chosen so all
three supports are expressed by

    f = K xy,    g = K zw,    h = K xz,

where K is the indicator of the common slice. Indeed W is spanned by
its two intersections and the joint d+2 normals are independent after
choosing a basis of D and four lifts of quotient coordinates. No change
of field multiplication is being made.

On the slice, xy + zw has weight 6 out of 16, as does xy + zw + xz
(replace y by y+z). Thus f+g and f+g+h each have weight 3M/2.
Every outside coset contributes its own exceptional word. Only one such
coset is possible, and r=3. This proves case 3. The union on that slice
has 8 of 16 points by inclusion-exclusion.

## The remaining families of normal spaces

All pairs now meet in dimension at least d−1. If all normal spaces are
identical they share a (d−1)-space. Otherwise take two distinct U,V,
put D=U intersect V and T=U+V. Another space W either contains D or
is contained in T. In the latter alternative when W fails to contain D,
its two intersections with U,V span W. If such a W occurs, no member
containing D can extend outside T, since that member would intersect T
exactly in D and meet W in only d−2 dimensions. Thus either all members
share D or all lie in T. This is the familiar star/top dichotomy for
adjacent subspaces. We include the short argument to cover repetitions.

If all share a (d−1)-space, every minimum flat lies on one affine slice
of that space. If two different slices occur, two disjoint minimum flats
already exhaust 2M. Within these two slices no further distinct minimum
flat can fit, contrary to generation in dimension at least three. Thus
they all lie on the same slice. Factoring its indicator from each word
leaves degree at most one there. In adapted coordinates every monomial
must contain the d−1 defining bits, since setting any of them to zero
kills the function. This gives case 1.

If all lie in a (d+1)-space T, all the minimum indicators descend to
d+1 independent bits. Each point of the quotient accounts for M/2
original points, so at most four vertices support the descended code.
Its words have even weight since they have degree less than d+1. The
even code on four points has dimension three. Thus exactly four vertices
occur and we have the full even code there. An affine plane gives case 1.
Otherwise the vertices are affinely independent, spanning a three-flat.
Map that three-flat to the slice K=1 and the vertices within it to
110, 101, 011, 111. On those three coordinates xy, xz, yz generate
the full even code supported there. This proves case 2.

The known minimum-weight and subspace geometry results are surveyed in
the [source audit](source-audit.md). The excess count and affine cases
above are included explicitly because scalar weight lists alone do not
decide the spectral problem.
