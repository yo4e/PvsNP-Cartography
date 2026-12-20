# Expedition 061 — false shortcuts at the support threshold

## A common flat as soon as the rank reaches three

A component space of dimension r contains 2^r−1 nonzero words and
at most two of them can exceed minimum weight under the twice-minimum
budget. It is tempting to force one common affine equation immediately.

In degree two, the span of xy, xz, yz is supported on the four vertices
110,101,011,111. These affinely span the three-cube. Its six minimum
words and one balanced word have exactly the same weight counts as
the span of x, xy, xz. The latter has a common support hyperplane.
The balanced triangle word xy+xz+yz has nonzero quadratic part.
Thus even a balanced component exhausting the allowance need not
define a hyperplane. A second exception, the span of xy, zw, xz,
has no balanced component at all, as seen in 059.

Multiplying either family by d−2 additional independent coordinates
extends the obstruction to degree d, with support of affine codimension
d−2 instead of d−1. Both survive a translation bringing a support
point to zero. A basis change on the output can then pin that value.
The corrected threshold is rank four. The two rank-three cases are
handled by their [top coefficients](../expeditions/061-half-support/spectrum.md).

## Affine classification alone settles the degree

The affine support normal form allows many changes of coordinates.
One cannot simply measure the weighted degree in one convenient basis.
For instance on GF(2^b), the maps Y and Y^(2^(b−1)) are related by an
invertible binary-linear input change and both have degree one.
Their costs are a−1 and a+b−2. This counterexample concerns invariance,
with no high-success condition asserted.

Keep the normal forms as expressions in arbitrary affine forms on the
original field. Independent linear parts give independent trace labels.
The final d+1 Frobenius rows then witness a surviving coefficient in
either exceptional family, uniformly over all those coordinates.

## Extending the uniform optimum by just one more step

At m=b−s=2a, both the scalar gap bound and the cost of a seed of
degree s+2 reach L. Rounding m up one further looks harmless. But at
s=1, b=2a+2 the known norm-trace quadratic has inverse degree 3a−1
and flag degree 2a. It meets the support requirement at one degree
below L=3a. For a=2 the full GF(4096) table gives 1,755 joint misses
out of 4,095 nonzero inputs. The [actual-field check](../expeditions/061-half-support/check_spectrum-results.json)
also gives 2,015 for the degree-six flat comparator.

This failure is uniform in a at s=1. It does not determine the first
remaining higher-precision case s≥2. It is a known norm refactorization,
so it supplies a counterexample to overextension without creating a
new asymptotic construction.
