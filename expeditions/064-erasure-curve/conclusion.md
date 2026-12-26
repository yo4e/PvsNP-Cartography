# Expedition 064 — a common formula for the entire quadratic-extension boundary

December 26, 2026 JST. **candidate-survives, novelty-unknown**.
Written arguments and finite certificates, with no new Lean result
or independent external mathematical review.

## Answer to 063

In the [complete norm-fiber model](orientation.md), take a=2,
s=b−5 and b≥7. With nonzero error ≤2^(−s), both the inverse
minimum degree and the joint inverse-and-flag minimum degree are

    2b−7 = 2s+3.

The formula holds for all b in this range, including every odd b
previously missed by subfield extension. The case b=6, s=1 already
has this degree by [061](../061-half-support/spectrum.md). The
construction here starts at seven. For even s the Boolean optimum
is one higher by [062](../062-odd-top/parity.md).

There is a pair with **31 charged seed positions** including zero,
a 16-point flag, and at most 30 residual positions. On nonzero
inputs the joint fraction is exactly 30/(2^b−1). Consequently the
two degree minima hold even with the joint budget tightened from
32 to 31, and the inverse result holds at budget 30. These are
achievable counts. Only within the [specified block and flag
restriction](block-obstruction.md) is 31 also a lower bound.

## Why the existence argument reaches every b

1. [Prescribe five cancellations](five.md). Solve the two slope
   equations first, with a sextic condition left on the block
   labels. The interpolation numerators are automatically nonzero.
2. [Adjoin a sextic root and two ordered distinct cubic roots](sextic.md).
   Four fibers over GF(128) certify the needed arithmetic degrees
   and rule out an enlarged constant field. The resulting
   degree-36 cover is geometrically irreducible.
3. [Bound the genus and remove bad places](count.md). The
   genus is at most 892. For b≥22 the rational-point lower bound
   remains positive after every exclusion. For 7≤b≤21 use the
   [explicit finite witnesses](cover.json), reconstructed with
   [all forbidden inverse coefficients](five.json). The overlap
   through 33 checks the transition.
4. [063](../063-flat-flag/discovery.md) supplies the upper cost,
   and 061 the matching lower bound. An [alternative curve](four.md)
   reaches budget 32 using a cubic and an additive quartic. The
   two routes share the interpolation and lower bound.

## Where to go now

For a≥3 simply enlarging the blocks fails. On any (2a+2)-space H
the [exact capped basis](space.md) gives 51 field coefficients
at a=3, with one fixed by the pin. A shared direction space of
dimension ≥a for an affine-in-Y correction is
[impossible inside H](obstruction.md). A [different bound](block-obstruction.md)
works without assuming H for block dimension 2a−2.

Take a=3, s=2, b=9 next. For an inverse supported in an eight-space
test whether a linear combination of the 51 terms with constant
one can vanish on at least 128 of 256 points. A positive example
must still be paired with a flag to settle the joint question.
A negative result needs a separate argument before it could exclude
supports spanning all nine dimensions. The full verifier, robust
converse and machine-image questions in [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
remain open. See [review](barrier-audit.md), [failed shortcuts](../../graveyard/064-erasure-curve.md)
and [replay](log.md).
