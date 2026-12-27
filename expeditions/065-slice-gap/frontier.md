# What is left for the inverse alone?

Keep the [model](orientation.md), a≥3, s even, cost at most L−1
and |supp R|≤N. Suppose there is a pinned residual meeting this
budget without a flag. Write S=supp R. These are necessary conditions.

## The pin has to survive in the highest degree

Take the coefficient vectors in E² of the binary multilinear
monomials of degree s+2 of (R,YR). Their binary span must contain
(1,0). Otherwise a binary linear functional vanishing on those
vectors and taking (1,0) to one produces a Boolean flag of degree
≤s+1 inside S, contradicting [the joint exclusion](conclusion.md).
This test uses the span over the binary field.

More generally take the evaluations on E of
the degree ≤s+1 Boolean monomials as a column at each point.
For every T⊇S of size ≤N, the column at zero must be spanned by
the columns outside T, by the same separating-functional argument.
Equivalently, some Boolean word of degree ≤m−2 restricts on T to
the indicator of zero. Indeed a dependence with a one at zero
and other terms outside T is orthogonal to all degree ≤s+1 words.
This orthogonal space contains every word of degree ≤b−s−2 by
summation, and the dimensions agree by binomial symmetry.
In particular one may add **any** N−|S| extra positions to S
before requesting this interpolation.

## At a=3, s=2 every half has at least 48 points

Here b=9, N=128, L−1=11, deg R and deg YR ≤4.
By [the eight-space exclusion](seven.md), S spans E. We show
48≤|S∩H|≤80 on every affine hyperplane H. This also gives

    106 ≤ |S| ≤ 128.

First a half with fewer than 40 entries is impossible. By the
[gap](gap.md) at k=4 and [moment](flags.md#a-hyperplane-observation),
a nonempty such half is dY on a five-flat. The moment argument
uses only that shape, so it remains valid up to the strict gap.
It cannot contain zero. Its 32 entries can all be cleared by
adding dY times the indicator of its union with a parallel
translate in the opposite half. This is a six-flat of codimension
three and the change is free. It adds at most 32 positions in the
other half and does not change the pin. The resulting support in
an eight-space contradicts [seven.md](seven.md).

### A second cut

On **any** affine seven-flat in E, a nonempty restriction of weight
<20 is dY on a four-flat, with all 16 positions present. Indeed
apply the gap at k=3, then sum Y^15 R against the indicator of
the seven-flat. The indicator is a product of two affine tests.
Their expansion adds at most two powers of two to 15 in the moment
index, with a repeated power replaced by its double and Y^512=Y.
All resulting indices j satisfy 3 wt(j)−v₂(j+1)<15. With two
distinct new bits above the four low bits the weight is six
and the trailing run at least four. With one higher bit the weight
is at most five and if five the run is positive. Adding a bit
inside the low run first leaves at most four ones, with equality
only for bit three, in which case the low three ones remain. A
second bit can raise this to five only by avoiding these ones.
Thus the [moment test](../063-flat-flag/transport.md) applies.
On the four-flat the sum of Y^15 is nonzero by the same determinant
argument as for a hyperplane, and Y^16 sums to zero. This kills
the constant in c+dY. A missing zero on this four-flat would
contradict the pin.

Suppose a half H has weight w in [40,47]. Let V be the affine
span of its support, h=dim V. Every cut of V extends to a cut of H,
so the second-cut deduction applies with the same entries.
If one half of V fails to span, the [three-piece argument](gap.md)
gives three nonempty pieces of weight ≥16 each, impossible.
Hence every half spans and costs ≥20 points. Indeed h≥6 by size,
so a four-flat cannot span such a half. On V the pair has degree
≤h−4 after factoring within H.

### Dimension six

On V the pair is quadratic or lower. In coordinates Y=y+z write
R=P(z)+zM(z) with P affine and M binary linear, as in [gap.md](gap.md).
There are at least 17 zeros. No zero four-flat can occur since
one half containing that flat would have at most 16 entries.
If the largest scalar eigenspace of M has dimension ≤2 the
ordered-pair count gives at most 63·4<17·16 pairs of distinct
zeros. Otherwise let its dimension be t≥3. On its parallel
cosets R is affine, with pairwise disjoint nonzero kernel directions
for the linear parts, by [the slice calculation](flats.md).
For t=3 there are at most 7+8=15 zeros. For t=4 all four cosets
have at most four zeros each unless one has eight, in which case
the other three have at most two each by disjointness. A full
coset is excluded. For t=5 each of the two cosets has at most
eight zeros since a zero set of size 16 would contain a four-flat.
For t=6 the same applies on V itself. All cases contradict 17.

### Dimensions seven and eight

Use the [Walsh notation](six.md). All nonconstant sums have
magnitude ≤w−40. Energy requires

    w(2^h−w) ≤ (2^h−1)(w−40)².

This fails through w=45 for h=7 and through w=46 for h=8
(check the right endpoints, as the difference is concave and
positive also at 40). At h=7 and w=46 a nonzero vector sum
would restrict 64 magnitudes to ≤4, giving at most 3292 energy
against 3772. Thus the vector sum is zero, with magnitudes two
and six occurring 25 and 102 times. The [quadratic sign](seven.md)
gives C=46−25·2+102·6=608 above max(512,16·26)=512.

For w=47 translate to zero vector sum. Let n₁,n₃,n₅,n₇ count
the values −1,3,−5,7 at nonzero frequencies, and let ε mark
membership of zero. Energy and inversion at zero give

| h | n₃+3n₅+6n₇ | n₃−n₅+2n₇ | M=n₅+n₇ |
|---|---:|---:|---:|
| 7 | 460 | 20+32ε | 110−8ε |
| 8 | 1196 | 52+64ε | 286−16ε |

In dimension eight M exceeds 255. In dimension seven
n₁=−333+2M+3n₇≥0 and the quadratic sign gives
C=−1000+12M+8n₇. For M=110 we need n₇≥38, so C≥624.
For M=102 we need n₇≥43, so C≥568. Both exceed
max(512,16·27)=512. This proves the cut bound.

Apply the energy inequality once more to E with minimum half 48.
At total weight t from 96 through 105, t(512−t) exceeds
511(t−96)² by concavity and the endpoints. Thus t≥106.
The upper half bound 80 follows from the budget and the other half.

## Next decision

Try to realize the full-span conditions jointly, or force a
degree-three flag on a cover using the column test. The
[26 nonzero line sums](lines.md) supply additional constraints
on incomplete subfield lines. Neither those constraints nor the
eight-space argument resolve the interval 106 through 128.
[Finite checks](cuts.json) cover the small arithmetic, not the
existence of a residual.
