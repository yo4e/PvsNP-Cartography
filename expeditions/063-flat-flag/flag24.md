# A cubic flag of weight 24 cannot accompany the inverse

Internal deduction for a=s=2, b=7. Use E=GF(128), with Y the
identity coordinate. A residual R:E→E has R(0)=1. Its positive
canonical exponents satisfy

    2 wt(e) + v₂(e) ≤ 8.

Call this the cap. Thus R and YR both have binary degree at most four.
The [free summand and period tests](../062-odd-top/geometry.md) give
two useful rules. Adding Y times any word of degree at most three
preserves the cap and the pin. No support containing R's nonzero
entries can have size ≤32 and a nonzero translation period.

Let Q be a Boolean cubic flag with Q(0)=1 and weight 24. Assume the
union of its support with that of R has size at most 32. In particular
R can be nonzero at up to eight points off the flag. We rule this out
without requiring agreement of the two supports.

## Flag geometry

The strict low-weight classification used in
[062](../062-odd-top/parity.md), here at order three and length
128, gives a six-dimensional affine space H on which Q is a
quadratic of polar rank four, with Q zero elsewhere. In the
two-flat description the two 4-flats must meet in four points.
Their affine span has dimension six and their common directions
have dimension two. In that span their indicators sum to two
quadratic products on disjoint coordinate pairs. In the common-factor
description there is one affine factor times a quadratic. The weight
on its 64-point slice is 24, giving rank four. Indeed the sum of the
signs there is 16. Squaring this sum and summing first over differences
gives 64 times the size of the polar radical when the quadratic is
constant along radical cosets, and zero otherwise. The nonzero sum
therefore gives a two-dimensional period space L equal to the radical.
The pin makes H linear.

Write Z=H/L and let F⊂Z consist of the six points whose L-blocks
carry Q=1. Put B=Z∖F. Every affine hyperplane of Z contains two or
four points of F. To see this, multiplying the sign of the
nondegenerate quadratic on Z by any nonconstant linear character
again gives a sign sum of magnitude four by the same squaring
calculation. Thus the two F counts differ by two and sum to six.


## Block test on H

For any h on H with both h and Yh of degree at most three there,
put

    p(z) = ( Σ h(y), Σ y h(y) )   over the block y+L indexed by z.

This E²-valued function on Z is binary affine. Taking the block sum
takes two binary differences. On a block with p=0, h has the form
c+dY with c,d∈E. The two equations have rank two on four positions.
The indicated two-dimensional space satisfies them, since the sum
of 1, of Y and of Y² on the block is zero. In particular one or two
nonzero entries on such a block are impossible.

Suppose h has ≤8 nonzero entries over B. If p has no zero, all ten
blocks over B contribute, which is impossible. If p is nonzero and
its linear part has binary rank r, its zero locus is an affine
(4−r)-space. There are at most 2^r−1 singleton blocks over B.
In fact a singleton at y has p=(v,yv) with v nonzero, so a value
of p can serve at most one such block. If m blocks over B have
nonzero p, the number of entries is at least

    max(m, 2m−(2^r−1)).

For r=2,3,4 we have m≥6,8,9 respectively, exceeding the budget
after this test. For r=1 the nonzero locus is an affine hyperplane
A of Z. It contains four or six points of B. Only four are possible
and they use at least seven entries. Every B block outside A must
then be empty because a nonempty zero-sum block costs at least three.
Thus p=0 is forced whenever the budget over B is at most six.

## Nonempty slice outside H

By the [small-slice lemma](flags.md#small-slices) the restriction to the other side is
bY times the indicator of a 3-flat U with b nonzero. Since that
side misses zero, all eight positions are nonzero. No exceptions
off the flag remain within H. Write P for the direction of U.
Choose a translate W of P in H meeting the flag in at least three
points, the average over translates.

The union V=U∪W is a 4-flat. Subtract bY times its indicator
from R, a free summand. The result has the pin and cap and is
supported on H. There are at most five entries off the flag
within H. This reduces to the next case.

## Support confined to H

Write R for any pinned cap-compliant residual supported on H
with at most eight exceptions off the flag. Put h=R|H. Both h
and Yh have degree at most three. A nonzero word supported
on a codimension-c flat has degree c plus its degree there, by
factoring the c defining indicators in adapted binary coordinates.
Apply the block test to h. If p=0, at most two B blocks
can meet the support. Filling these blocks gives an L-periodic
cover of size ≤32. The remaining case has r=1 and the hyperplane
A from the block test. Write H′ for its preimage in H, a 5-flat.
On H∖H′ the only allowed blocks are the two flag blocks there,
whose union J is a 3-flat. Extend the affine equation of H∖H′
inside H to an ambient hyperplane. Since R is supported on H,
the restriction to that hyperplane is supported on J and has
weight at most eight.

By the [small-slice lemma](flags.md#small-slices) either this restriction is zero or it
is bY on a 3-flat and zero elsewhere. In the latter case at least
seven points of that flat belong to J, so it equals J. Distinct
3-flats meet in at most four points. Thus in both cases R equals
bY Q on H∖H′ for some b∈E, allowing b=0. Subtracting bY Q is
free and leaves the pin and cap intact. The resulting support is
inside the 32-point flat H′, contradicting the period test.

This excludes the weight-24 flag, including separate error sets.
