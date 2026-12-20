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

## Publication and verification on December 20 JST

[Research commit 2c674b2](https://github.com/yo4e/PvsNP-Cartography/commit/2c674b2780be01bf0ebf46e15e1b4d3a752e4338)
has tree `d9704ceba4c6a50047bd88b0fc8d83ac761d66f4` and parent
`9579a28d46d3fef3604b286e08dc2991df33d298`. The published tree matched
the reviewed local tree. Main advanced without force against the expected
head. All 20 changed files were retrieved at this immutable commit.
Their full contents, Git blob IDs and SHA-256 values matched.

In an isolated copy of those retrieved files, the C++20 census rebuilt
at -O3 with warnings treated as errors. Both Python scripts ran normally
and with -O. All five runs exited zero with empty stderr and reproduced
the committed JSON exactly. The [Issue 40 replay record](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7887716541)
includes the output hashes. The updated issue body and comment were
read back and matched. Issue 40 remains open with the earlier checkpoints
retained. Issues 8 and 15 were unchanged. This follow-up changes only
the two logs. No publication blocker remains.
