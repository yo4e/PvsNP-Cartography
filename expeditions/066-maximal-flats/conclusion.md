# The inverse catches up with the joint bound

**Internal candidate after attack. Novelty unknown.** In the
[complete norm-fiber model](orientation.md), b=m+s, s≥1, L=a(s+2).
Charge the union of errors on nonzero inputs at rate ≤2^(−s).
The two columns minimize binary algebraic degree for the inverse
alone and the maximum degree for inverse and flag together.

| m | Parameters | Inverse | Joint |
|---|---|---:|---:|
| 2a+1 | a≥2 and either a=2 or s odd | L−1 | L−1 |
| 2a+1 | a≥3 and s even | **L** | L |
| 2a+2 | a≥3 | **L** | **L** |
| 2a+3 | a≥3 and s odd | **L** | **L** |
| 2a+3 | a≥3 and s even | L or L+1 | L or L+1 |

Bold entries are the new matching bounds in this notebook. The
first row and the earlier joint result are summarized in
[065](../065-slice-gap/conclusion.md). In the last row the inverse
minimum is at most the joint minimum. Equality there is open.

## Why allowing the flag to disappear does not save a degree here

For a≥3, the inverse alone costs at least L for **all m≥2a+2**
and for m=2a+1 with s even. Suppose it cost at most L−1.
Minimize the dimension m+r of the support span. The [weighted
cap](reduction.md) makes the pair R,YR have degree at most r+2
on that span and r is positive. A largest empty affine flat
organizes the remaining possibilities.

* For r≥2 the [slice moments](deep-cuts.md) exclude a line of
  three small nonempty slices. The [wider gap](gap.md) makes
  the resulting count too expensive for a first empty flat of
  codimension three or more. In codimension two a small piece
  can be moved, [contradicting minimality](cuts.md).
* For r=1 a cubic pair remains. At dimension eight use [065](../065-slice-gap/seven.md).
  Higher dimensions require a [separate argument](small.md).
  Depending on the size of the empty flat, either a missing
  coefficient forces the pin to vanish, or the good slices
  force a Boolean residual excluded by rotation.

For the initial a=3, s=2, b=9 question, 11 would force r=1 or 2.
The eight-dimensional case falls to 065. In nine dimensions a
first empty flat of codimension four costs at least 133 points
and codimension three costs at least 130, against 128 allowed.
Codimension two would reduce the span. The flat construction at
degree 12 therefore matches the exclusion. No flag hypothesis
enters the lower bound.

## Why this continues beyond m=2a+1

The old flat cost as+m−1 increases with m. For a≥3 and m≥2a+2
[the quadratic construction](construction.md) gives the upper bound

    t = ⌈(m+1+(b mod 2))/2⌉
    Dᵢ ≤ Dⱼ ≤ max(a(s−1)+m, a(s+1)+t−2) < as+m−1.

The first term can be omitted when s=1. On the geometric roots
of a linearized polynomial the quadratic has a negative sign sum.
When b is odd and only half the roots lie in the field, Frobenius
on the other coset supplies a translation that pairs the zeros in
the field with the ones. This is the step needed to count
admissible positions. The two bounds meet on the next two rows
indicated in bold. The [ten examples](next-checks.md) check
construction details directly.

## Decision

Move [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
to [b=11 at a=3 and s=2](frontier.md). A degree-12 witness must
use an even top exponent. Reusing the pair bound unchanged would
lose exactly this possibility.

These are internal arguments for one verifier component with a
restricted error cover. The [attack](../../attacks/066-maximal-flats-attack-01.md),
[barrier review](barrier-audit.md), [comparison](source-audit.md)
and [experiments](log.md) leave unrestricted errors, verifier
composition, the machine image, the general converse and P vs NP
unresolved. No formal or independent certification is claimed.
