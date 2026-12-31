# Candidate equality at eleven bits — 13 for both objectives

**Status: internal candidate after attack.** For [a=3, b=11,
s=2](orientation.md), with zero pins as specified there and
nonzero error ≤1/4 charged by complete norm fibers, the proposed
minimum degree is **13** for the reciprocal and **13** for the
joint reciprocal and flag (union error).

## Excluding 12

By [058](../058-weighted-norm/spectrum.md), [067](../067-two-factors/conclusion.md)
and [068](../068-projections/conclusion.md), feasibility at 12
would supply a T(3) word on a ten-space with at least five
independent output components, at most 512 supported positions
and no empty five-flat. All three earlier reductions matter.

* [Sharper flat counts](seven.md) force 48, 105 and 222 points
  on every seven-, eight- and nine-flat respectively. In particular
  at projected weights 128 and 240 one needs at least **517** and
  **513** positions. The 240 exclusion uses just one position
  beyond budget.
* [Four parallel eight-flats and character correlation](cuts.md)
  exclude 264 and force any lightest projection of weight 256
  into one nine-half. No strict low-weight theorem was applied
  at its endpoint.
* [On that half](balanced.md) the projected quadratic has rank
  eight. At most 34 extra positions are available on its zeros.
  The two degree conditions force **zero** extras and an affine
  amplitude of rank at least eight.
* [On the opposite half](opposite.md) pair comparisons recover
  another affine amplitude with the same slope. A single binary
  quadratic covers the entire support with at most four unused
  positions. Its weight forces an empty five-flat, the contradiction.

This eliminates the last minimum-span alternative. It does not
require a separate lower bound for the flag.

## Attaining 13

In the field with modulus X¹¹+X²+1 take the indicator R of
constant coordinate zero and Tr(Y³³)=0. The [066 control](../066-maximal-flats/eleven.py)
used complementary moments. Here [upper.py](upper.py) expands
(1+Tr(1367Y))(1+Tr(Y³³)) directly, verifies the dual coordinate
on the basis and compares the polynomial against both tests on
all nonzero points. Its constant is one. The [output](upper.txt)
gives 496 positions including zero, or 495/2047 nonzero fibers.
For ν=1+2¹¹+2²² it counts bits in νe−1 and νe at the actual active
positive exponents. The pinned reciprocal (1+R(N(x)))/x has degree
13, and R(N(x)) is a flag of degree 9 on the same charged set.
Only seed values were enumerated. The lift uses the exact formula
in 058.

## Next decision

A [separate rank argument](extension.md) extends part of the
quartic analysis to all b≥13. At a=4, b=13, s=2, [066](../066-maximal-flats/conclusion.md)
leaves 16 versus 17. The joint and single minima coincide here too:
a degree-16 residual has degree ≤4 on the seed field and absolute
trace preserves the pin and yields a flag costing ≤16.

At 16, the fixed-space bound of 058 excludes containment in an
eleven-space (cost ≥18). Thus the possible support spans are
12 and 13. The new rank estimate bounds the lightest scalar
projection by 1056. Determine first whether a largest empty flat
must have dimension at least six in the twelve-space branch and
how its neighboring restrictions can meet that projected bound.
Neither alternative is excluded by the present session.

[Claim](../../claims/069-ten-space.md) · [Attack](../../attacks/069-ten-space-attack-01.md)
· [Failed shortcuts](../../graveyard/069-ten-space.md) ·
[Replay](log.md) · [Sources](source-audit.md) · [Limits](barrier-audit.md).
No external certification, Lean verification, novelty claim,
unrestricted-error result or P versus NP conclusion.
