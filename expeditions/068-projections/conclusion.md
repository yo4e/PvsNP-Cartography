# One remaining support span

**Internal candidate after adversarial checks. The degree is still
12 or 13.** For [a=3, b=11, s=2](orientation.md), feasibility at 12
would give a minimum-span witness in **dimension ten**, with largest
empty flat of dimension four in that span.

The [previous fork](../067-two-factors/conclusion.md) has narrowed.
Here is the contradiction for its eleven-dimensional branch.

1. If every six-flat meets the support, the [flat bounds](projection.md)
   exclude nonzero binary projections lighter than 256. Containment
   of the projected support in the full support makes their character
   sums correlate. [The squared norm test](rank.md) also excludes
   256, 260 and 264, forcing the span of all outputs to have dimension
   at most four.
2. [A sparse exact quartic with T(4)](quartic.md) needs at least
   five output dimensions. The [Frobenius census](census.md)
   leaves 1408 of 423181 scaling classes able to admit an adjacent
   coefficient in dimension four. Even their permitted patterns
   prevent a light cubic difference. Counting the differences then
   contradicts the weight of a suitably chosen binary projection.
3. The two dimension bounds conflict. The first required no empty
   six-flat, supplied here by the **minimum-span** reduction.
   We do not exclude arbitrary nonminimal full-span witnesses
   by this argument.

For the remaining ten-space, [all 64 moment pairs are different](pairs.md),
including the empty label. The [eight-point analysis](weight-eight.md)
classifies the shapes on generic directions and realizes all four
full-span profiles locally. A [six-flat estimate](six.md) and the
output lower bound restrict the minimum nonzero projected weight to
**128, 240, 256 or 264**. See the [next cuts](frontier.md). A proof
of infeasibility or an actual capped witness in this last case is missing.

[Replay](log.md) · [Attack](../../attacks/068-projections-attack-01.md) ·
[Failed shortcut](../../graveyard/068-projections.md) ·
[Sources](source-audit.md) · [Barriers](barrier-audit.md).
No independent external certification, Lean verification, novelty
claim or general complexity separation.
