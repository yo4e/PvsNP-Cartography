# December 20, 2026 JST — twice-minimum support

[Expedition 061](../expeditions/061-half-support/conclusion.md) removes
the fixed product budget of 060. At nonzero precision 2^(−s) and
m=b−s, the complete norm-fiber inverse degree is at least
as+min(m,2a)−1. For m ≤ 2a both the inverse and the joint flag problem
have exact minimum as+m−1. This improves the prior sufficient ranges
m ≤ a and m ≤ a+1 respectively. A known scalar construction wins by
one degree at m=2a+1 and s=1, showing why a uniform extension fails.

The key change is a [subcode argument](../expeditions/061-half-support/twice-minimum.md)
valid at every Boolean degree d=s+1. Minimum words generate the component
code from rank three up, and at most two nonzero words exceed minimum
weight. Two rank-three exceptions survive the common-flat test.
Their highest-degree coefficients still force the flat lower bound.
For any nonscalar gain a seed of degree at least s+2 is necessary.
See the [derivation](../expeditions/061-half-support/spectrum.md).

The exact half-set census through five bits, six-bit cubic controls,
432 sampled interpolation checks and 35 actual full-field witness
evaluations have [separate scopes](../expeditions/061-half-support/finite.md).
The [graveyard](../graveyard/061-half-support.md) keeps the false
rank-three threshold, affine-invariance error and failed extension.
The [review record](../expeditions/061-half-support/log.md) distinguishes
the internal written proofs from external or kernel verification.
Novelty remains unknown.

Next examine the one-degree gap at m=2a+1 for s≥2. Keep the scalar
leading-exponent case separate from the degree-(s+2) case with a
lower-degree flag. [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
stays open. No change to the full verifier upper bound or the
machine-image question. This is a single freshly approved night.
