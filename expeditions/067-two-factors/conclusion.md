# Two cases with the same 63 nonempty slices

**Internal candidate after attack. The common minimum remains 12 or 13.**

In the [eleven-bit problem](orientation.md) take a=3, s=2, b=11,
charge whole norm fibers at nonzero error ≤1/4 and use a union for
the joint objective. At cost 12 the trace of the residual gives a
valid flag at no further cost. At 13 the [previous example](../066-maximal-flats/eleven.json)
already gives both. There is just one feasibility decision.

If 12 is possible, minimize the affine span of the support including
the pin. Within that span take an affine flat of **largest dimension**
on which the residual vanishes. The only possibilities left are

| Span | Largest empty flat | Parallel slices | Nonempty | Allowed field coefficients | After zero flat and pin | After six compatible moment pairs |
|---:|---:|---:|---:|---:|---:|---:|
| [10](ten.md) | 4 | 64 | 63 | 108 | 92 | 50 |
| [11](eleven.md) | 5 | 64 | 63 | 413 | 381 | 309 |

The dimensions on the right are for fixed choices of the ambient
space, empty flat and, in the last column, moment data. They
do not enforce the support budget, maximality or exact span.
The ten-space alternative has [at least 3504 choices](generic.md)
of empty direction with six independent products. In full span
the [character argument](empty.md) forces an empty five-flat
and [mixed quarters](eleven.md) exclude a largest six-flat.
The larger cuts would exceed the budget or reduce span.

Both remaining problems give a binary linear map from six label
bits to the [two leading moments](moments.md). Its rank must be
at least four. Every formally compatible assignment to a label
basis lifts through the linear equations. Thus that test alone
cannot settle the question. The next target is simultaneous
realization of the small supports, starting with [weight eight
on four bits](frontier.md). The [local counterexample](../../graveyard/067-two-factors.md)
prevents extending the six-flat estimate without a new idea.

[Reproduction](log.md) · [Attack](../../attacks/067-two-factors-attack-01.md)
· [Source comparison](source-audit.md) · [Barriers](barrier-audit.md).

No new Lean check, independent external certification, novelty
claim, general verifier bound or P versus NP conclusion.
