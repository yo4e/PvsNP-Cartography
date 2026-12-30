# Remaining target: a cubic on ten bits

Use the [067 normalization](../067-two-factors/frontier.md) H=ker Tr.
Write F for the restriction of R to H. It has T(3), with exact binary
degree three, and its extension by zero is the original capped word.
There is no empty five-flat in H. The six-dimensional [local bound](six.md)
and the character estimate on successive dimensions give these
unconditional minima on **every** affine flat within H:

| dimension | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| points | 6 | 20 | 46 | 100 | 212 | 440 |

The first bound uses k=2 and nonemptiness. The last four follow
from w(2^n−w)≤(2^n−1)(w−2L)² where L is the preceding bound.
The [six label moments](pairs.md) are independent at each of the
largest empty flats. At least 3504 of the directions satisfy
[067's genericity test](../067-two-factors/generic.md).

## A projection on which to focus

The [quartic obstruction](quartic.md) applies to the extension
even here. Thus the binary output dimension m is at least five.
Choose a nonzero scalar projection of minimum weight w. Averaging
gives w≤⌊512·16/31⌋=264. A cubic on ten bits has weight divisible
by eight by the XOR expansion: products of one, two or three
monomials have degree ≤3,6,9 and multipliers 1,−2,4. Below 256
use [Kasami–Tokura](source-audit.md) at order three.

* At 128 there is one seven-flat. The seven nine-flats opposite
  it in the three-bit quotient count each outside point four
  times and give at least 128+7·212/4=499.
* For a quadratic of t disjoint pairs on one nine-flat and zero
  outside, the other half costs ≥212. In the marked half, the
  512−w zeros contain a (9−t)-flat through zero by setting one
  variable per pair to zero. Average its images over the affine
  group preserving the quadratic q. This group is transitive on
  the zeros: for q(p)=0 the involution x↦x+(1+B(x,p))p sends
  zero to p and preserves q, with B its polar. The extra support
  on the zeros thus costs at least (512−w)L_{9−t}/2^(9−t).
  For t=2,3,4 the totals after rounding up are 519,526,503.
* For the exclusive or of two disjoint triple products at 224,
  the [mixed cuts](projection.md) give at least
  224+⌈49·100/16⌉=531.

Thus the **minimum** projected weight must be in
**{128,240,256,264}**. At 240 it is a rank-eight quadratic on one
half, with only 60 additional positions available on its 272 zeros.
At 128 there are at most 384 available outside the seven-flat,
just thirteen more than the opposite cuts require. The strict
classification says nothing about the other two weights. The
[norm argument](rank.md) used the full field and the absence of
an empty six-flat, which fails here.

Next compare the two small slack cases with the injective moments
at empty four-flats. At 256 or 264, attack the lighter nine-dimensional
cuts of a projection. A cut of weight below 128 may be a rank-eight
quadratic on an eight-flat inside that cut. Its maximal totally
singular flats have dimension four, where the five-flat lower bound
is no longer available. This is a specific gap in transplanting
the full-span argument. No feasible word at cost twelve is asserted.
