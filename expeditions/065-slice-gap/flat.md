# A flat flag is impossible from a=3 onward

Let a≥3, s≥2, b=s+2a+1, m=2a+1 and N=2^m. Assume the
[boundary model](orientation.md) with inverse cost ≤a(s+2)−1.
Suppose a binary (m−1)-space U through zero satisfies

    |supp R outside U| ≤ N/2.

This includes any joint solution with flat flag. We will obtain a
contradiction, for either parity of s. No initial containing space
for R is assumed.

## Compress while retaining U

Use the [hyperplane observation](flags.md#a-hyperplane-observation).
In fact it applies when a hyperplane meets fewer than 5N/16 points
of supp R. The [gap](gap.md) at k=2a−2 gives this strict threshold
and exactly the same moment forces the constant to vanish. Thus a
nonempty such slice is dY on a single (m−2)-flat. It cannot be a cut
through the pin. The gap and moment do not require even s.

Start with H=E. While dim H>m+1, with R supported inside H,
consider all hyperplane cuts of H avoiding U. If dim(H/U)=r≥3,
each outside point occurs in 2^(r−1) of the 2^r−1 cuts. The
average slice weight is at most

    (N/2) 2^(r−1)/(2^r−1) ≤ 2N/7 < 5N/16.

Extend a cut of at most this size to E. The extension sees the
same support since R is zero off H. If nonempty, its (m−2)-flat
lies in H since the slice misses zero and has all N/4 points.
Choose a parallel translate in the complementary half of H.
The two flats make an (m−1)-flat in E, of codimension s+1.
Add dY times its indicator. This is free by
[062](../062-odd-top/geometry.md), clears the cut, preserves
the pin and adds at most N/4 points outside U. Hence the
outside count does not increase. If the cut was empty the same
reduction needs no change. Replace H by its complementary
hyperplane containing U and continue.

At dimension m+1 the pair R,YR is cubic or lower on H, by
factoring the codimension s−1 indicator. No hyperplane of H can
contain supp R, since its N points give a periodic cover forbidden
by 062. In fact **no hyperplane cut in H can have weight below
5N/16**. The same clearing step would give a contradiction, and
now we need not preserve U. The cut containing zero could not
be small in the first place.

## Force a common direction

H/U has three nonzero labels, with residual weights n₁,n₂,n₃.
Every pair of labels is a cut and so has combined weight ≥5N/16.
The total is at most N/2. Consequently every nᵢ≤3N/16 and the
least is ≤N/6. Its coset has dimension 2a≥6 and size N/2.
The full-span part of the [gap lemma](gap.md) gives a hyperplane
of this coset missing supp R. Call its direction V, of dimension
2a−1.

On this empty half both R and YR vanish. Translating across H
changes a cubic by at most a quadratic. Thus both restrictions
have degree ≤2 on **every** coset of V in H. A nonzero such
restriction has weight ≥N/8−1 by the gap with k=2a−3.
Since 2(N/8−1)>3N/16, each of the three nonzero U-cosets
has support in at most one V-coset. For an empty coset choose
either half.

In H/V of dimension three these three chosen points span an
affine plane. Their projections are the three nonzero points of
H/U, so projection maps the plane bijectively onto H/U. In
particular the fourth point of the plane lies over U. The
complementary plane can therefore meet supp R only above its
single remaining point over U, at most N/4 positions. This is a
hyperplane cut in H below 5N/16, the required contradiction.

The threshold uses the six-bit degree-three result at a=3.
For a=2 the corresponding four-bit statement was not proved
and the flag is actually attainable by [064](../064-erasure-curve/conclusion.md).
