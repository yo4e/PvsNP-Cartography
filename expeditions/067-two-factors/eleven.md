# Full span forces a largest empty flat of dimension five

Assume the [model](orientation.md) has a solution, chosen with the
least possible support span, and that the span is eleven. Label the
parallel slices of a largest empty flat by j bits, with its own label
zero. Write U for the direction and n=11−j for its dimension. By
[the empty-flat estimate](empty.md), 2≤j≤6. Every other slice is
nonempty. Over any label plane with nonzero labels x,y,z=x+y
the support spans its entire preimage of dimension n+2, since
otherwise an (n+1)-flat would be empty.

Each slice has T(3) with k=n−3. First take j≤5, so k≥3. Call a
label good if its support is on a (k+1)-flat of direction V with
amplitude σ(Y)=c+eY+fY² as in the [slice table](slices.md).
Put K=2^(k+1).

## Two good summands

On a label take the two alternating moments of orders k and k−1
of F and Y³F respectively. The order-i moment sums the word against
the product of i linear forms on U. Lower moments vanish, so
translations within a slice do not affect these tensors and repeated
arguments vanish. Both tensors depend linearly on the label by
the degree drop. Their top data determine the corresponding top
forms by the complementary-monomial argument.

On a good label the tensors contracted by ℓ vanish together exactly
when ℓ annihilates V. If ℓ does not, contracting also by g kills
both exactly when g annihilates V∩ker ℓ. To see this, dependent
restrictions kill both by lower moments. For two independent tests
complete them on V to k−1 independent tests cutting down to an
affine plane. If e or f is nonzero, choose a direction u on that
plane with eu+fu²≠0, possible because a nonzero such map has kernel
dimension ≤1. One further test gives the sum on a line with value
eu+fu². In the constant case the second moment on the plane gives
c·uv(u+v)≠0 for basis u,v. The one-test assertion follows by
extending to two tests. This uses k≥3.

For good x,y suppose the weight of z is <2(K−2). An ℓ killing
both moments after contraction on z makes each half separately
satisfy T(3) when extended by zero in U. Indeed multiply lower
tests by ℓ or 1+ℓ and use the contraction for the last order.
Thus each nonempty half would cost ≥K−2, so ℓ is constant on the
support. If Vₓ+Vᵧ were proper we could use a common nonzero
annihilator. All three supports would then be in translates of
the same hyperplane, spanning at most n+1, impossible.

In fact z spans U in its slice. If a nonzero ℓ is constant on it,
the two contractions for x and y coincide and are nonzero. Their
second tests identify the same k-dimensional intersection with
ker ℓ. But dim(Vₓ∩Vᵧ)=2(k+1)−n=k−1. Thus z cannot be good.
At weight ≥2(K−2) this is already true by size. In particular
the good set is sum-free, hence has at most 2^(j−1) elements
by translation by a member when nonempty.

## Extra weight at j=5

Here n=6 and K=16. We show that the sum of two good labels
costs **at least 22**. Assume its weight is below 24. The preceding
argument gives full span and complementary two-dimensional normal
spaces to Vₓ and Vᵧ. Use one nonzero test from each space. Their
joint contraction on z vanishes for both moments by linearity.
Each quarter has sum zero against affine tests for F and against
constants for Y³F. Indeed multiply the tests by the two indicators:
only the new highest term requires the joint contraction. This
gives T(2) on four bits, hence ≥6 points when nonempty. Full span
requires at least three occupied quarters. The weight assumption
requires exactly three.

Project the support on U/(Vₓ∩Vᵧ), a four-by-four grid of cells of
size four. Each occupied quarter uses at least two cells. For each
of the nine pairs of tests, one from each two-bit block, require
exactly three occupied quarters with at least two cells per occupied
quarter. Of the 65,536 masks exactly 32 survive: a full row and
column with their common cell either present or absent.
[The exhaustive check](checks.py) enumerates all masks, and
compares the surviving set with these 32 specified masks.

Consequently the support is inside two affine four-flats of
directions Vₓ,Vᵧ. Transport the **same polynomials in the actual Y**
from x and y onto these two flats and add them. Their leading
moments are unchanged: on each flat σ has degree ≤1 and
Y³σ=cY³+eY⁴+fY⁵ has degree ≤2 with translation-independent top.
The difference from z thus has T(2) on six bits. Its support has
size at most 16+16−4=28, short of the required 30, so it vanishes.
Each outer arm has twelve positions. Distinct amplitudes lose at
most two roots each, and their sum fills at least two of the four
central positions. Equal amplitudes lose at most two roots in
total on the disjoint arms. Either way the cost is ≥22.

For g≥1 good labels, sums with a fixed one give g−1 distinct
nongood labels. The total is at least

    14g + 18(31−g) + 4(g−1) = 554.

For g=0 it is ≥558. Both exceed 512.

## Charged cuts at j=2,3,4

On a good label put p=k+1=9−j. Join the label to the empty one
to obtain a cut of codimension j−1. Its indicator times
Y^(2^p−1) sums to zero against R by the weighted cap. Here are
details. A monomial in this product adds ≤j−1 Frobenius bits to
the p initial ones. Weight at most six is automatically forbidden
as a moment index q, since

    Σ R(Y)Y^q = [Y^(2047−q)]R = 0  if  3 wt₂(q)−v₂(q+1)<20
    (0≤q≤2046, using 0⁰=1).

This follows by summing powers, including the constant at q=0.
At weight eight there were no carries and at least p≥5 trailing
ones remain. At weight seven at most one carry occurred, leaving
at least p−1 trailing ones: a collision below the top of the run
would force a second carry. A wrap from index ten to zero has the
same rule. These satisfy the strict test too.

On the p-flat the sum extracts c times the nonzero Moore determinant
of its directions, since the eY and fY² contributions each repeat
a bit below the top of the initial run, forcing at least two carries and dropping below p. Thus c=0. The flat
cannot contain the pin, so at most one hole remains. At j=4 the
cost is at least 8·31+7·39=521. At j=3 it is at least
4·63+3·88=516.

At j=2 the three nongood lower bounds would cost 3·174>512.
For a good label the joined cut misses the pin. Extend its marked
seven-flat by one parallel translate in the other half so that
the translate meets the support (for example at zero). Add
(eY+fY²) times the resulting eight-flat indicator to R. This
preserves the cap: multiplying a term of degree ≤3 by Y or Y²
starts with ≤4 bits including one of index ≤1. Each cyclic carry
loses a bit and raises that tracked index by at most one. The pin
is unchanged. At least 127 positions disappear and at most 127
new ones appear. The entire first half is now empty, contradicting
minimality of the span.

This leaves **j=6**. The [five-dimensional sections](frontier.md)
have k=2, outside the argument using two independent contractions.
