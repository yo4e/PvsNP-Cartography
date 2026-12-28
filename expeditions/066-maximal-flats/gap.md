# A wider gap above the first flat

Let U be an affine n-flat in a finite field of characteristic two
and let F,YF both have binary degree ≤n−k on U, with Y the actual
field argument. Put K=2^(k+1). For nonempty support, either

* F is c+dY on a (k+1)-flat, zero elsewhere, of weight K−1 or K, or
* the weight is at least **21 for k=3**, and **11K/8 for k≥4**.

For k=3 the second bound improves to **22** if the support spans
at least six dimensions. We make no sharpness claim.

Pass to the affine span, preserving k by factoring out indicators
of complementary coordinates. Use n for its new dimension.
By [065](../065-slice-gap/gap.md) dimensions below k+1 cannot
occur and n=k+1 gives the first alternative. We use the k=2
base result of 065 that weight at most eight forces a three-flat
with at most one point missing.

## Quadratic case n=k+2

Write Y=y₀+z and F=P(z)+zM(z) with P affine and M binary linear
as in [065](../065-slice-gap/gap.md#the-quadratic-case).
Let t be the largest dimension of an eigenspace M(z)=λz over
all field scalars λ. Write Z for the number of zeros among 2K
positions.

* For t≤2, count ordered pairs of distinct zeros by difference
  u. The linear part of the equality after shifting by u is
  uM(z)+zM(u), of kernel size ≤4. Hence Z(Z−1)≤4(2K−1).
  This gives Z≤11 at K=16 and Z≤5K/8 for K≥32.
* For 3≤t≤n−2 subtract λz from M and absorb λz² into P.
  On cosets of the resulting kernel F is affine. The linear
  parts on two different cosets differ by a nonzero scalar
  multiple of the identity on the kernel, so the nonzero kernel
  directions of those parts are disjoint. Thus Z is at most the
  sum of the respective kernel sizes, which is at most
  2^t−1+2^(n−t)≤K/2+3 by the endpoints of this range.
* For t=n−1, neither affine half vanishes identically by full
  span. The ranks sum to at least n−1 by the same difference
  argument. Two positive ranks give at most K/2+2 zeros by the
  extreme ranks 1 and n−2. A rank-zero half is constant nonzero
  and the other half then contributes at most one zero.
* For t=n the function is affine. Its zeros cannot include an
  entire hyperplane by full span of the nonempty support, so
  Z≤K/2.

This yields the required counts after subtraction from 2K.

## The exceptional 21-point configuration

Let k=3. At n=6 the last part of [065](../065-slice-gap/gap.md#full-span-in-degree-three)
gives weight >64/3. Let n≥7 and suppose the weight w is ≤21.
If every hyperplane part spans its half, each has ≥9 points by
the k=2 result. Hence 18≤w≤21, with every nonconstant character
sum bounded by 3 in absolute value. The required energy
w(2^n−w) exceeds 9(2^n−1), impossible.

Otherwise there is an empty flat of codimension two, since one
part misses a half of its own hyperplane. The other three parallel
slices are nonempty and cost at least seven each by adjoining
the empty slice and applying k=2. Equality requires three
seven-point slices. Apply only the [no-line argument](deep-cuts.md#no-line-consists-of-good-labels)
with its local parameters j=2, k=2, r=n−5≥2. The original pair
has degree ≤n−3=r+2, and the support spans the four-label space.
Three good labels on a line are impossible. That argument uses
only the old gap, so there is no dependence on this improvement.

## Induction for k≥4

Suppose n≥k+3. If a hyperplane part does not span, as above three
parallel pieces each cost at least 2^k−1 by the old gap at k−1.
This gives 3(2^k−1)≥11K/8. Otherwise every part spans its half,
whose dimension n−1 is at least k+2. Apply induction at k−1
to each half. At k=4 the k−1=3 input has dimension ≥6, so the
22 bound applies. In all cases the two halves together cost at
least 11K/8, completing the induction.
