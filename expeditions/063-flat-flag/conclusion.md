# Expedition 063 — field values save one degree at even precision

December 25, 2026 JST. Status **candidate-survives, novelty-unknown**.
The conclusions use internal deductions, explicit finite witnesses and
the lower bound from 061. No new Lean acceptance or external review.

## What changed

At a=2 and s=b−5 the inverse and joint minimum degrees on complete
norm-fiber covers at nonzero error ≤2^(−s) are both

    2b−7 = 2s+3

whenever **b is a positive multiple of at least one of 7, 9, 11, 13, 15**.
For odd b in these families, s is even and the [Boolean optimum](../062-odd-top/parity.md)
is 2b−6. So the parity obstruction loses one degree for field-valued
outputs at infinitely many even precisions. Even b gives odd s, where
062 already settled the entire boundary. The unrestricted optimum
for other odd b is still one of two consecutive integers.

At a=s=2, b=7 the exact answer is **seven**. The example called
[smaller](seeds.json) has residual size 28, flag size 16, and union
size 31, including the required origin. In the full 14-bit cube
the inverse and flag have degrees seven and six respectively.
Both are correct at zero under their separate pins. Of 16,383
nonzero inputs, 3,483 have an inverse error and 3,870 have at least
one error, under the allowed 4,095. No minimum error is inferred.

## Why it works

1. The [model](orientation.md) allows two different error sets.
   [Nine-block interpolation](discovery.md) first gives a periodic
   residual on 36 positions. It meets the degree cap but misses
   the size target. A second term preserves the degree cap and
   cancels one point in each of five outside blocks. It can cancel
   still more inside the flag without changing the joint charge.
2. A [different slice construction](finite.md#matching-three-slices)
   also attains seven. Full-cube evaluation checks all four explicit
   seven-bit tables. [Four further base fields](finite.md#additional-base-dimensions)
   satisfy the exact forbidden moments by a separate arithmetic check.
3. [Zero extension](transport.md) transports a residual to a larger
   seed field containing the first. Folding the exponents preserves
   every required zero moment. This step, rather than extrapolation
   from the five examples, gives the infinite families.
4. [061](../061-half-support/spectrum.md) gives the matching
   inverse lower bound as+min(b−s,2a)−1, with no Boolean restriction.
   The joint minimum is at least the inverse minimum and the witnesses
   give the reverse inequality at this budget.

At b=7 any successful averaged flag under cap seven must mark a
[linear four-space](flags.md). Thus the flag can be flat although its
union with the inverse errors cannot have any nonzero period. The
[rank argument](third-rank.md) also excludes quartic coefficient rank
below four and all single-orbit tops. A [separate finite test](pair-rank.md)
excludes rank four with only two orbits. None of these extra exclusions
is needed to certify the achieved minimum.

## Decision

Retire the conjecture that Boolean parity sets both unrestricted minima.
Keep [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
open. The next structural target is existence of four outside erasures
in the nine-block recipe for arbitrary odd b≥7. The remaining condition
is simultaneous membership in the image of the block polynomial and
one additive relation between three sets of four erasing slopes. The
half-trace equation removes one search variable. Use b=17 to challenge
a proposed criterion, not as a substitute for one. Failure of this
recipe would leave the unrestricted minimum undecided.

Even precision for a≥3 is a distinct question. This local one-degree
gain leaves the 055 full verifier cost, general robust converse and
machine-image question unchanged. See [audit](barrier-audit.md),
[post-mortem](../../graveyard/063-flat-flag.md) and [replay](log.md).
