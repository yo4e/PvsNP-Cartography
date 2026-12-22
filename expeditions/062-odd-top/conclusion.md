# Expedition 062 — parity at the first open norm split

December 22 night, completed December 23, 2026 JST. Internal written
deductions and finite evidence, **novelty-unknown**. No new Lean or
independent external acceptance.

## Decision

The first exception in 061 extends to **every odd s**. At b=s+2a+1
and a≥2 set L=a(s+2). With complete norm fibers and error ≤2^(−s)
on nonzero inputs, the inverse and joint minima are both L−1 for
odd s. For even s they are both L among seeds of degree at most
s+1. Removing this restriction leaves each even-s minimum in
{L−1,L}. The joint problem charges the union of the two errors.
Only the construction chooses them to agree.

**Stop searching Boolean tables at even precision on this boundary.**
For odd s≥3 all improving Boolean tables are accounted for. Their
support has exactly 2^(2a+1)−2^a points including zero. The
[parity proof](parity.md) gives the exact scopes and dependencies.

## Mechanism

1. [The vanisher](power-sums.md) uses forbidden intervals of the cyclic
   spectrum to exclude support exactly twice the Reed–Muller minimum.
   The final coefficient needs the pin. An optimal Boolean table has
   no nonzero additive period.
2. The strict low-weight classification then confines the support to
   a (2a+2)-space. Interpolation there yields a polynomial identity
   making a trace form alternating. Its rank s−1 must be even.
3. [The reverse construction](scalar.md) grows the radical of a paired
   trace form two dimensions at a time and telescopes a quadratic on
   it. This works even when 2a+2 does not divide b. The rank distribution
   of an established family gives an [exact count](source-audit.md)
   of Boolean improvements for odd s≥3.
4. [Moving the outer degree](wider.md) gives a second exact range.
   At b−s=2r−1, odd s≥3 and a+1≤r≤2a, among seeds of degree ≤s+1
   both minima are max(a(s+1)+r−2,a(s−1)+2r−1). For even s≥2
   and all r≥a+1 the lower bound in this restricted problem increases
   by one over the leading cyclic-gap bound.
5. [Periodic splitting](geometry.md) gives necessary expansion for
   every charged cover, even with field-valued outputs. At a=s=2 it
   forces actual inverse support at least 19 including zero. The
   [quadratic flag reduction](quadratic.md) returns to the Boolean
   case for a≥3 if the flag is supported in a (2a+2)-space and has
   polar rank at least six there. It permits separate errors.

## Checks and failures

At a=2,s=3 there are 595 eligible Boolean residuals by the formula.
The rank-two plane census gives 595 distinct supports. Two witnesses
on the full 65,536-element ambient field have degrees nine and eight
for inverse and flag and 6,939 joint misses each. [Finite controls](finite.md)

At a=s=2 two computations of the complete Boolean histogram give
minimum pinned support 36 at cap seven, above budget 32. The reversed
pin permits 28. [Coverage and replay](finite-scalar.md)
The [graveyard](../../graveyard/062-odd-top.md) preserves the failed
translation, odd-top sufficiency and support separation arguments.
See the [barrier and adversarial review](barrier-audit.md) and [log](log.md).

## Continue

The smallest remaining even case has a=s=2,b=7. A gain requires a
degree-four residual with only odd top exponents. Test the lower
spectral constraints on the nonzero quotient in geometry.md, preserving
the pin. An inverse-only obstruction would settle both minima. For
a joint obstruction, preserve the option of a different cubic flag
whose union with the inverse errors fits 32 points. In higher dimensions
the remaining flags include low polar ranks and supports not covered
by the quadratic reduction. The result does not change the full 055
bound, the general converse, the machine-image question or P vs NP.
