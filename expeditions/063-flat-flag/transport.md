# Zero extension at the first norm split

Internal deduction, novelty unknown. Let a≥2, s≥1, b=s+2a+1,
E=GF(2^b), and take a residual R:E→E with R(0)=1. Assume
its positive canonical exponents e satisfy

    a wt(e) + v₂(e) ≤ a(s+2).

For b′ a positive multiple of b, put s′=b′−2a−1. Extend R by zero
to E′=GF(2^b′). Then the extended residual has the same pin and
support size and satisfies the cap with s′. A Boolean flag of
degree at most s+1 likewise extends by zero to degree at most s′+1.
The two supports need not coincide.

## A moment condition independent of the extension degree

For 0≤j≤2^b−2 the coefficient of X^(2^b−1−j) in R is

    M_j = Σ_{y∈E} R(y) y^j,    with 0⁰=1.

Indeed 1+(X+y)^(2^b−1) is the point indicator at y and every
binomial coefficient in the power is odd. Put t(j)=v₂(j+1),
the number of trailing ones. The exponent complementary to j has
weight b−wt(j) and trailing-zero count t(j). Thus the cap says
exactly that M_j vanishes whenever

    a wt(j) − t(j) < a(2a−1).

This test involves b only in the range of j. Every tested j has
weight at most 2a+1, since t(j)≤wt(j) and
(a−1)(2a+2)=2a²−2≥a(2a−1). In particular wt(j)<b.

## Folding binary positions

Let j>0 be tested for E′. Place one token per set bit of j in its
position modulo b. Whenever two tokens occupy a position, replace
the pair by one token at the next position cyclically. The process
terminates since the number of tokens decreases at every step.
It preserves the represented residue modulo 2^b−1. The final
nonempty set of fewer than b positions therefore represents a
positive integer j₀≤2^b−2. Write c=wt(j)−wt(j₀) for the number
of carries.

Crucially, t(j₀)≥t(j)−c. If r=t(j₀)<t(j), position r was
occupied initially and empty at the end. At least one carry left
that position. Each position from r+1 up to t(j)−1 was also
occupied initially and receives a carry, so at least one carry
must leave each in turn. This accounts for at least t(j)−r
carries. The entire original run fits below b.

Consequently

    a wt(j₀) − t(j₀) ≤ a wt(j) − t(j) − (a−1)c.

The old moment at j₀ vanishes. It equals the new moment at j
because the values off E are zero and positive powers at zero
stay zero. For j=0 the equality of moments is immediate.
This proves the cap. For the flag, extend a binary basis of E
to one of E′ and multiply the old flag by the indicators that
each additional coordinate is zero. This adds b′−b to its
degree.

## Consequence for the joint model

The complete-fiber budget, including the zero pin, stays
2^(2a+1). Extend the **residual**, then set the new seed
to 1 plus that residual, so every new point outside the subfield
is a success. The field norm and ambient inverse use the new
parameters. This is not a claim that the original ambient inverse
is extended by zero. By the [weighted cost rule and lower bound](../061-half-support/spectrum.md)
the resulting inverse and joint degrees are minimal at a(s′+2)−1
whenever the starting joint pair meets the budget. The same
argument applies to the inverse alone without using a flag.

At a=2 the seven-bit witness yields every b′=7k, s′=7k−5,
k≥1. In particular each odd k gives an even precision.
The separation from the Boolean optimum then persists at
unbounded precision by [062](../062-odd-top/parity.md).
No claim for other extensions follows from this argument.
