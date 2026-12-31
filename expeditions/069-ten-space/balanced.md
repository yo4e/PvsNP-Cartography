# A balanced quadratic on one half

Assume the minimum scalar weight is 256, with f a projection of
that weight supported on a single nine-flat B of H. Denote its
parallel mate by B'. Use the internal lower [bound 222](seven.md) on B'.
There are at most 34 positions of supp F on the zeros of f in B.

By factoring out the half indicator, f on B has degree at most two.
A balanced quadratic has a direction h in the radical of its polar
along which it toggles: otherwise its sign sum on the quotient by
the radical is nonzero by the nonsingular quadratic sign formula.
Write B in affine coordinates (u,t) with t along h and u of dimension
eight. Thus f=t+q(u), with q a quadratic of polar rank 2r≤8.
If r≤3, there is a subspace of dimension ≥5 on which q is affine,
using one variable per symplectic pair and the radical. Each parallel
coset gives the same property. The graph t=q(u) therefore partitions
into eight affine five-flats, contributing ≥48 points by the five-flat
bound. Hence r=4, and the polar Q of q is nonsingular on u.

## No additional positions on the graph

On B the word (1+f)F has T(5) and weight ≤34. If nonzero
it must be supported on a five-flat with at most two holes.
Here is the required extension of [067's slice estimate](../067-two-factors/slices.md).
Use k=n−d for T(d) on n variables. At k=3, full span in dimensions
seven or eight costs at least 18. If there is an empty codimension-two
flat, the other three parallel slices are nonempty with k=2, each
costing ≥6. Otherwise the two halves of any hyperplane cut each
span their half and have k=2, costing at least n+1 by the affine
rank bound. At n=7 the character estimate with L=8 excludes 16
and 17. Together with 067, this gives ≥14 unconditionally at k=3
in these dimensions by factoring to the support span. For k=4
in dimension eight or nine and full span, an empty codimension-two
flat therefore costs at least 3·14 on the remaining slices.
Otherwise the halves have full span and cost ≥18 each.
For span dimension ≤7 use the original k=4 estimate of 067.

The polynomial f vanishes wherever (1+f)F is nonzero, hence would
be zero throughout that five-flat by minimum quadratic weight eight
on five bits. But a five-dimensional totally isotropic direction of Q
must include h since its projection to the symplectic eight-space has
dimension at most four, and f toggles along h. Thus (1+f)F=0.

## Factor the marked half

Write F on B as A(u)+tD(u), of degrees ≤3 and ≤2 in A and D.
Then A=qD because F vanishes on the graph. In particular
Q∧D₂=0, forcing D=λq+d with d affine. Indeed work in symplectic
coordinates. Each coefficient in D₂ outside the matched pairs is
tested by adjoining a matched pair disjoint from its indices.
Only the adjoined pair in this four-set is matched. The coefficients
on matched pairs all agree by testing two complete pairs. The same
argument works in field coefficients.

Since (t+q)q=(t+q)(1+t) on binary inputs, F|B=f L where L is
field-valued affine on B. Its values lie in the output span since
L=F on the graph t=1+q(u), which spans B by nonlinearity of q.
Write L₁ for its linear part and Xᵢ for the field-valued linear
forms Y↦Y^(2^i) on directions. The T(3) condition gives
X₀∧X₁∧Q∧L₁=0. On restriction to the common kernel of X₀,X₁
after scalar extension, Q keeps rank ≥4 since each restriction
loses at most two. A one-form wedging to zero against a two-form
of rank ≥4 must vanish, as otherwise the two-form would have a
linear factor. Thus L₁ lies in the E-span of X₀,X₁.

To check that L₁ is nonzero, suppose it vanishes.
The cubic top on B then vanishes, so F on B' is quadratic as well.
All nonzero scalar projections of that restriction have weight
≥192. Indeed the only smaller positive quadratic weight on nine
bits is 128, on a seven-flat. The three opposite eight-flats
avoid that scalar support and cover each outside point twice,
costing at least 128+⌈3·105/2⌉>256. But there are at most 256
points of S on B'. Two independent projections there and their
sum would therefore cost ≥3·192>2·256, impossible. The restriction
on B' has output dimension ≤1, as does the constant-amplitude
word on B, contradicting m≥5.

Thus L(Y)=c+eY+dY² with (e,d) nonzero, and its linear part V=L₁
on the common nine-direction has binary rank ≥8 by ordinary root
counting. Write π for the functional giving f. Since πL=1 on
the spanning graph t=1+q(u), it equals one on all of B.
Thus V maps into K=ker(π:D→GF(2)), where D denotes the span of all
output values (distinct from the local coefficient D(u) above).
In particular k₀=dim K=m−1≥8. The opposite restriction F' takes
values in K.

Each nonzero λ on K has two extensions to D. Their projections
are complementary on the 256 marked points of B and both vanish
on the remaining points there. They coincide on B'. Both have
weight at least 256 by minimality, forcing wt(λF')≥128.
This is the input for [reconstruction on B'](opposite.md).
