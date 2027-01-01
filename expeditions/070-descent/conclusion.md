# Candidate degree 17 at thirteen bits and a uniform quarter-error result

**Internal candidate after attack.** In the [complete norm-fiber
model](orientation.md) at a=4, b=13, s=2 the proposed minimum
binary algebraic degree is **17** both for the pinned reciprocal
alone and for the maximum degree of the reciprocal and Boolean
zero flag with a shared error cover. The field of inputs has
52 binary coordinates. Thirteen is the seed dimension.

## Why 16 would fail

[058](../058-weighted-norm/spectrum.md) and the [066 parameter
comparison](../066-maximal-flats/frontier.md) force an exact
quartic on the seed field with ≤2048 occupied positions, including
the pin. Its least possible support span has dimension 12 or 13.

* [Descent](descent.md) protects five independent leading forms
  by avoiding all 31 potential dependencies at each cut. Taking
  the lighter side twice leaves at most 512 points in dimension
  10 or 11. The [small-space arguments](transfer.md) supply a
  zero flat of dimension at least 5 or 6 respectively.
* In dimension 12, with a [largest empty flat](hyperplane.md)
  of dimension ≥5, the good labels either force a common
  amplitude and a forbidden lower-degree residual or permit a
  direct reduction of span. In particular this deals with the
  boundary at five, without assuming an empty six-flat.
* In dimension 13 the [sum of two good labels](full.md) is
  expensive. Three occupied quarters for every pair of tests
  confine the support to two translates. The price exceeds the
  budget except at two label bits, where a weighted moment permits
  deleting one occupied slice without increasing total support.
  This contradicts least span.

These arguments work for **all a≥4, s=2, b=2a+5**, with 16
replaced by 4a. With [066's upper bound](../066-maximal-flats/construction.md)
the proposed common optimum is **4a+1**. The a=3 instance remains
the [previous candidate](../069-ten-space/conclusion.md).

## A direct check of attainability

In GF(2¹³) modulo X¹³+X⁴+X³+X+1 take

    R(Y) = (1+Tr(Y))(1+Tr(Y⁶⁵)).

Use R(N(x)) as the flag and (1+R(N(x)))/x on nonzero inputs
as the reciprocal, with reciprocal pin zero. [The control](upper.py)
checks the full nonzero cycle, evaluates both tests and obtains
2016 supported positions with zero included. Thus **2015 of 8191**
nonzero fibers are charged, within the limit of 2047. Direct
trace multiplication and complementary moments agree on every
positive coefficient. Exactly 143 are active. At exponents
4288, 4416, 4672, 5184 and 6208 the degree of the lift reaches
17. The flag costs 12. [Exact output](upper.txt). Enumeration
takes place on the seed, with the lift evaluated by its exponent
formula. This is an upper example, with no exhaustive search
for lower-degree words.

## Further consequence and boundary

The [separate higher-precision argument](frontier.md) gives a
candidate common minimum **a(s+2)+1** for a≥8, even s≥4,
b=2a+3+s. It needs additional small-support and rank arguments,
including an [isotropic row](short-support.md), an [order-five
projection test](twelve.md) and [terminal coordinates](terminal.md).
This part is unnecessary to decide the thirteen-bit quarter-error
example. The next bounded comparison at a=3, s=4, b=13 is **18
or 19**. At 18 the remaining minimum spans would be 10, 11 or
12, with at most four independent output bits.

[Claim](../../claims/070-descent.md) · [Attack](../../attacks/070-descent-attack-01.md)
· [Failures](../../graveyard/070-descent.md) · [Reproduction](log.md)
· [Source comparison](source-audit.md) · [Limits](barrier-audit.md).

No independent certification, Lean verification, novelty claim,
unrestricted error result or complexity separation.
