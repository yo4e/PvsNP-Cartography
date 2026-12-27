# What changes when the flag has to fit?

**Candidate survives internal attack. Novelty unknown.** At the
first split b=s+2a+1 under the [complete norm-fiber error model](orientation.md),
let L=a(s+2). The binary degrees below use error at most 2^(−s)
on nonzero inputs. The joint column minimizes the larger output
degree, charging the union of errors.

| Parameters | Inverse alone | Inverse with flag |
|---|---:|---:|
| a≥2, s≥1 odd | L−1 | L−1 |
| a=2, s≥2 even | L−1 | L−1 |
| a≥3, s≥2 even | L−1 or L | **L** |

The first two rows come from [062](../062-odd-top/parity.md)
and [064](../064-erasure-curve/conclusion.md). The last joint
entry and the eight-space exclusion below are this expedition's
main deductions. All upper bounds are attained in the notebook's
constructions. The general lower bound L−1 is inherited from
[061](../061-half-support/spectrum.md).

## Why the last joint entry changes

At the lower cap R and YR both have degree ≤s+2. Their nonzero
columns are distinct because their ratio gives the position. A
[gap for small supports](gap.md) and a
[forbidden moment](flags.md#a-hyperplane-observation) force a small
nonempty cut to have R=dY on a flat. We can move such a cut by
adding Y times a low-degree indicator. The constant term would
prevent that operation. Its exclusion uses the weighted cap.

1. A [flat flag](flat.md) can be kept during compression to 2a+2
   dimensions. Low density in one coset then gives a missing
   half. Parallel restrictions become quadratic, forcing another
   removable cut and ultimately an impossible periodic cover.
2. [Quadratic analysis](flags.md) leaves only that flat among
   strict flags in 2a+2 dimensions. [Strict classification](strict.md)
   handles larger spans, including two flats meeting in one point.
   This uses [Kasami–Tokura](source-audit.md) only below twice
   the minimum weight.
3. At **exactly** N=2^(2a+1) points, a flag on at most 2a+3
   dimensions has a [period](flags.md#equality-at-weight-n).
   For larger spans a [derivative and a change of flag](endpoint.md)
   reduce the joint union to at most N−1. This includes genuinely
   aperiodic flags. The original inverse and flag need never have
   equal supports.

Thus no flag fits at L−1 in the last row. The m-dimensional flat
at L suffices. Nothing in this argument supplies a flag for every
inverse.

## The original 51-term question

For a=3, s even, no pinned residual of cost ≤3(s+2)−1 supported
in any binary eight-space has weight ≤128. Equivalently a
[51-term combination](../064-erasure-curve/space.md) with constant
one has **at most 127 zeros** there. We do not claim this zero
bound is sharp.

* The cap allows changes of the decomposition A+YB. A
  [five-flat of zeros](flats.md) would force the pin to vanish.
* Around a zero four-flat, [twelve good slices](parallel.md)
  force rank-one maps to share a kernel or image. With fewer
  good slices, [counting incidences](four-flat.md) leaves two
  disjoint slices requiring the same individual field point.
* Thus every four-flat meets the support. Rank and
  [Walsh energy](six.md) force ≥10 points on each five-flat
  and ≥26 on each six-flat. A [quadratic sign](seven.md) raises
  the seven-flat bound to 60, incompatible with total weight ≤128.
  The [covering radius comparison](source-audit.md) gives another
  way to check the last local step.

In particular a=3, s=2 has joint minimum **12**. An inverse of
degree **11** would need full span nine, **106 to 128** points
including zero and **48 to 80** in each half. The
[remaining conditions](frontier.md) include a test for fitting
a flag via binary column spans and a [line-sum bound](lines.md).
Try these together on full-span supports. Searching more
eight-space coefficients cannot resolve the remaining choice.

## Evidence boundary

These are internal written deductions. [Replay](log.md) checks
finite substeps, controls and the separate [orbit census](orbit.md).
There is no new Lean verification, external acceptance or priority
claim. This does not determine minimum error at fixed cost, general
verifier cost, a converse, machine-image membership or P versus NP.
[Attack](../../attacks/065-slice-gap-attack-01.md) ·
[Failures](../../graveyard/065-slice-gap.md) ·
[Barriers](barrier-audit.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).
