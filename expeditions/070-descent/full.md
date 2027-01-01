# Two good slices and a large empty flat

Let a≥3, s≥2 even, b=2a+3+s and E=GF(2^b). Take a feasible
word of least support span as in the [setup](orientation.md).
Write h=2a+3+r for that span dimension, with **2≤r≤s**.
For s=2 this is precisely the full-span branch. Suppose a
largest empty flat in the span H has dimension d≥r+4.
We derive a contradiction, using the [two degrees](orientation.md)
T(r+2) on H.

Write U for its direction. Use affine labels with the empty flat at
label zero. Set j=h−d≥2, m=2^j, k=d−r−1=2a+2−j≥3,
K=2^(k+1). The budget is mK.
Each nonzero label is occupied. Over any two-dimensional linear plane
of labels the support spans its whole (d+2)-dimensional preimage.
Otherwise a disjoint hyperplane there would give an empty (d+1)-flat.

Each parallel slice F satisfies T(r+1), with the two leading forms
linear in the label.

## Uniform slice bounds

For T(t) on k+t bits with t≥1, k≥2, a nonempty word either

* spans a (k+1)-flat and equals σ(Y)=c+eY+fY² there, of weight
  K−2 through K (call this good), or
* costs ≥9K/8 when k≥3, and ≥87K/64 when k≥5.

Here K=2^(k+1). Factor to the support span first, preserving k.
Dimension below k would give negative degree. At k, a nonzero
constant violates the second bound by the nonzero polar uv(u+v)
of Y³. At k+1 use T(1). In a full span n≥k+2, at k=2 orthogonality
of the n+1 independent affine tests to every component gives weight
≥n+2. In particular the global floor at k=2 is six.

At n=k+2 and k=3,4,5 the [quadratic bounds](../067-two-factors/quadratic.md)
give 18,39,88. For larger n at these k use induction on k. An empty
codimension-two flat forces all three other parallel slices to be
occupied with parameter k−1, so costs at least 3(K/2−2), respectively
18,42,90. Otherwise both halves of every hyperplane cut span their
halves and have parameter k−1. At k=3 each half costs ≥n+1≥7.
For n=6 use **eight** by [the parity refinement](../067-two-factors/slices.md)
on five bits. Thus each half costs ≥8 at k=3. At k=4 each costs
≥18. At k=5 the previous full-span bound at k=4, n−1≥7 is ≥42
as detailed next.

Indeed, with a floor L on both halves, the nontrivial support
character sums have magnitude ≤w−2L at total weight w. Orthogonality
gives w(2^n−w)≤(2^n−1)(w−2L)². At (k,n,L)=(3,6,8),
(4,7,18),(5,8,42) the lower bounds 20,42,90 suffice, and
they persist at larger n since w(2^n−w)/(2^n−1) increases there
for fixed w>1. This gives the needed base cases. For every k≥6
the same dichotomy gives at least 3(K/2−2) or twice the preceding
full-span bound, sufficient for 87K/64. Here at k=6 the starting
ratio 88/64 exceeds 87/64. This argument extends the small table
to arbitrary t, without any assumption on the output rank.

## Two good summands in any codimension r≥2

For distinct good labels x,y, the slice z=x+y costs **≥3K/2−2**.
This generalizes [the dimension-six argument](../067-two-factors/eleven.md)
and replaces its mask enumeration.

Suppose the weight at z is <2K−8, since otherwise the bound holds.
Use the two top moments of F and Y³F of orders k and k−1 on U.
These sum against products of that many linear tests. Lower moments
vanish, so the top moments are alternating and linear in the label.
On a good slice with support direction V, contraction by a test ℓ
kills both tensors precisely when ℓ annihilates V. If it does not,
a further contraction by g kills both precisely when g annihilates
V∩ker ℓ. Indeed dependence on V reduces the test degree. For
independent tests complete to k−1 tests cutting an affine plane on V.
If σ is nonconstant, a further cut to a line in a direction u with
eu+fu²≠0 gives a nonzero F sum. Such a direction exists by the
two-root bound. Otherwise the plane gives the nonzero Y³F sum
c·uv(u+v) for a basis u,v. The single-test case follows by
extending to two. This uses k≥3.

If ℓ kills both tensors at z, each half extended by zero satisfies
T(r+1), by multiplying the lower tests by the half indicator. Each
nonempty half costs ≥K−2. Hence ℓ is constant on the support at z.
The converse follows from lower moments. A common nonzero normal
to Vₓ,Vᵧ would thus be constant on each of the three supports,
contrary to spanning the (d+2)-flat. So Vₓ+Vᵧ=U. A nonzero normal
to the support at z would identify equal nonzero contractions at
x,y. The further contractions would give identical k-dimensional
intersections with ker ℓ, whereas dim(Vₓ∩Vᵧ)=k+1−r<k. Thus z spans U.

Use one nonzero normal from each of Vₓ,Vᵧ. The mixed contraction
of both tensors on z is zero by label additivity. Multiplication by
the two half indicators now annihilates tests through k−2 for F
and k−3 for Y³F. Each quarter therefore has T(r) on d−2 variables
and costs ≥K/2−2 when occupied. Spanning requires at least three
occupied quarters, and the weight assumption allows only three.

Here is a way to locate the support without enumerating masks.
Write A,B for the two r-dimensional spaces of normals. They
intersect trivially. Fix nonzero ℓ in A. For each nonzero g in B,
the unique empty quarter says g is constant on the supported
points of one ℓ-half. Forms in B constant on the first side and
forms constant on the second side are subspaces covering B. One
is all of B, since two proper subspaces cannot cover a vector
space (add a vector exclusive to each). Thus the ℓ-side of the
empty quarter is fixed independently of g. By symmetry its g-side
is fixed independently of ℓ.

Denote these excluded bits by i(ℓ), j(g). Every supported point
therefore either avoids all i(ℓ) or avoids all j(g), since any
simultaneous hit is forbidden. Each avoidance set is empty or a
single translate of Vₓ or Vᵧ respectively, by fixing all normal
values. Both are needed by span. These translates meet in
I=2^(k+1−r) points, since Vₓ+Vᵧ=U. This also shows r≤k+1
under the small-weight hypothesis.

Transport the two polynomials σ in the actual Y from x,y to those
flats respectively and add their extensions by zero. The leading
forms agree with those at z. Translation preserves the tops since
σ has degree ≤1 and Y³σ=cY³+eY⁴+fY⁵ has degree ≤2, with both
multiplied by an indicator of codimension r. The difference from z
satisfies T(r) in d bits, with parameter k+1. Its weight is at
most 2K−I, so if nonzero it must occupy ≥2K−2 positions on a
(k+2)-flat by the uniform bounds. But such a flat cannot contain
both translates, as their directions span U of dimension d≥k+3.
It contains at most K+K/2 of their union, too few.

The two outer arms have K−I positions apiece. Equal polynomials
lose at most two roots across those arms. Distinct polynomials
lose at most four, with ≥max(0,I−2) positions at the intersection.
Since I≤K/4 and K≥16 the two lower bounds both reach 3K/2−2.
This gives the claimed price. In particular z is nongood.

## Count the labels

Let g be the number of good labels. They form a sum-free set
and g≤m/2 by translation by a member if nonempty. Sums with a
fixed good label supply g−1 distinct expensive nongood labels.
For m≥16 this gives

    weight ≥ g(K−2) + (m−1−g)·9K/8 + (g−1)(3K/8−2)
           = 9mK/8 − 3K/2 + 2 + g(K/4−4) > mK.

The displayed lower bound remains valid for g=0 by weakening it.
At m=8, k≥5 and K≥64. If g≤3 use 3(K−2)+4·87K/64>8K.
At g=4 use 4(K−2)+3(3K/2−2)>8K.
At m=4, k≥6, three nongood labels would cost ≥3·87K/64>4K.
It remains to exclude a good label at m=4.

## The last cut uses the weighted cap

Join that label to the empty one to get an affine hyperplane in H.
Extend its binary affine indicator to E, using that R vanishes off H.
Put p=d−r=2a+1. The moment of R against its indicator times
Y^(2^p−1) vanishes. Indeed for 0<q<2^b−1 summing against Y^q
extracts the coefficient at 2^b−1−q, which vanishes when

    a wt₂(q) − v₂(q+1) < ab−a(s+2)−1=ap−1.

The indicator adds at most one Frobenius bit to the initial p
ones. At weight p+1 at least p trailing ones remain, enough since
p=2a+1. At weight p at least p−1 remain, since a single carry
must start at the top of the run. Smaller weights pass immediately.

On the marked p-flat only the constant c in σ contributes to this
moment. The terms with Y,Y² reduce to exponents 2^p, 2^p+1
of binary weight <p. The multiplier of c is the nonzero Moore
determinant on a basis of directions, by expanding the product
of the first p Frobenius forms. Hence c=0. The cut misses zero
by the pin, and at least K−1 positions on the marked flat are
occupied since one possible root is zero.

Unite that flat with its parallel translate through zero, obtaining
a (p+1)-flat of codimension s+1 in E. Add its indicator times eY+fY²
to R. The pin is unchanged. Each monomial starts with at most
s+2 bits including one of index ≤1. A cyclic carry removes a bit
and can increase this tracked index by at most one, preserving
the cap. We lose at least K−1 positions and add at most K−1
because zero was already occupied. The whole joined hyperplane
is now empty, contradicting minimum span. This last move uses
minimality among feasible pinned words, with no requirement on
the empty dimension of the replacement.
