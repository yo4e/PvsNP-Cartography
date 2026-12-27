# 065 — routes that do not work

## Extend the small-span period argument to all endpoint flags

At twice minimum the budget is exhausted, so a period would give
an immediate contradiction. The claim fails already at a=3, s=6.
On 13 coordinates (x,y,z) of lengths 6,6,1 take the disjoint union

    S = {(x,0,0)} ∪ {(0,y,1)}.

Its indicator has degree seven, weight 128, full span and no nonzero
period. A translation preserving z would have to preserve both
direction spaces along their respective flats. Their intersection
is zero. Swapping the two flats by translation is impossible since
their directions differ. The strict classification cannot be applied
to S at equality.

The z derivative has 126 single fibers. Cut y₀=1 to expose 32
positions. Toggle this five-flat and its translate obtained by
flipping z, y₀ and x₀. The translate meets the rest only at
(x=1,y=0,z=0), missing the pin. The new flag has weight 126 and
the union of the uncut part with the translate has weight 127.
[Check](../expeditions/065-slice-gap/cuts.json) ·
[General repair](../expeditions/065-slice-gap/endpoint.md).
This is a flag geometry example. No compatible inverse is asserted.

## Infer a flag by rounding the inverse support

One might just declare each active inverse position a flag error.
The indicator of an arbitrary small support has no required upper
degree. Even a singleton at zero has degree b. The singleton here
illustrates the invalid inference from size alone, without claiming
it is a capped residual. Taking a linear component of the pair
requires a functional killing the top degree while retaining the
pin. [The column conditions](../expeditions/065-slice-gap/frontier.md)
record exactly where such projections would fail. The inverse-only
minimum cannot be read off from the joint column.

## Impose symmetry to make the search tractable

At a=3, s=2 the normalized eight-space is stable under squaring.
A stable support needs at least 181 positions in the
[orbit census](../expeditions/065-slice-gap/orbit.md), and even six
empty nine-orbits require at least 176. Averaging need not keep
the original error budget. Those counts alone leave partial orbits.
The [eight-space exclusion](../expeditions/065-slice-gap/seven.md)
uses no orbit hypothesis. It rules out extending 064 within that
space even by dropping all block constraints.

Over the full field, completing all punctured GF(8) lines would
cost at least 183 positions by the [line calculation](../expeditions/065-slice-gap/lines.md).
Only the bound on nonzero line sums survives for partial lines.
No restriction to either symmetry has been justified for arbitrary
full-span solutions.
