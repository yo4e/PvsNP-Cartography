# 063 — why the Boolean obstruction did not survive

## Rejected extrapolation

At a=s=2, b=7, a pinned Boolean residual needs at least 36 positions
under the proposed cost, against a budget of 32. An attractive
conjecture was that allowing field values still could not save the
degree, especially with a separate cubic flag. The [smaller table](../expeditions/063-flat-flag/seeds.json)
has 28 residual positions and 31 jointly. Its [full cube](../expeditions/063-flat-flag/ambient.json)
has degrees seven and six. The earlier Boolean conclusion itself stands.

## The invalid deletion

Writing R=A+YB separates a free summand for the degree test. Deleting
YB for the support test would suggest that A must also fit the budget.
In the [nine-block construction](../expeditions/063-flat-flag/discovery.md)
A is nonzero throughout nine blocks of four points. The second term
eliminates one point in each of five outside blocks. The remaining
three cancellations in the smaller example are inside the flag, so
they help only the inverse count. A uses 36 positions, R uses 28
and the joint cover uses 31. The period test for sets of size ≤32
cannot be applied to the original nine-block cover.

## The other direction of the mistake

Requiring the inverse errors to be covered by the flag would also
reject this example. At degree seven [the averaged flag](../expeditions/063-flat-flag/flags.md)
must be a four-space, and that particular containment would give a
periodic inverse cover. Requiring the flag to be contained in the
inverse support is different. Adding cYQ can make that containment
true here without changing the union. The [shift counts](../expeditions/063-flat-flag/ambient.json)
show 115 such choices out of 128 for smaller.

Keep the spectral and support tests simultaneous. The surviving
question is when the erasures can be arranged over a specified field.
