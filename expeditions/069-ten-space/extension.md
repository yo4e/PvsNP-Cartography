# A separate extension of the quartic rank obstruction

This follow-on is **not** an input to the eleven-bit decision.
It addresses the next odd field sizes in [066's open family](../066-maximal-flats/frontier.md),
and also works for even b≥13.

Let E=GF(2^b), N=2^b and b≥13. Suppose R:E→E has binary degree
exactly four, weight ≤N/4 and deg(Y³R)≤5. Let r be the binary
dimension of the span of the values of the alternating fourth
difference. The candidate bound is

    r ≥ 1 + max(4, ⌈(b−7)/3⌉).

There is no pin assumption. We use the [068 top and contraction
argument](../068-projections/quartic.md) with indices modulo b.
The exceptional shift sets in eleven dimensions are not used.

## Restrict possible adjacent indices

Write the fourth form in a binary basis of its output span.
In the basis Xᵢ(Y)=Y^(2^i) an active four-set I must miss a
collection of shifts on which the r columns of conjugates have
rank <r. The missed shifts are the i for which neither i nor i+1
belongs to I. This is the Frobenius-row argument of 068: the
quartic wedges to zero with X₀∧X₁, and the i-th Frobenius power
rotates this edge while fixing binary components. If r missed
shifts form an arithmetic progression with step coprime to b,
the rows on these shifts have full rank. Indeed dependence of
the square matrix would give a nonzero linear combination of r
successive powers of a generating Frobenius vanishing on r binary
independent elements, contrary to the [telescoping root bound](../068-projections/quartic.md).

There are at most eight hit indices in at most four circular runs,
so at least two consecutive shifts are missed. Hence r≥3.
Assume r≤max(4,⌈(b−7)/3⌉). When I has adjacent entries, at most
seven indices are hit in at most three runs. This excludes all
such I at b≥17. For b=13 through 16, [shifts.py](shifts.py)
enumerates all four-sets, including wrapped edges, and tests
four-term progressions with every coprime step. Of the adjacent
sets, the only exceptions are at b=15, the 30 rotations of

    {0,1,5,10},    {0,1,6,11}.

The [transcript](shifts.txt) counts them. A surviving adjacent
term at b=15 requires r=4 since eight missed shifts in at most
three runs include three consecutive ones.

## Choose a scalar component

Among **all** projections on the span of values of R, a fraction
1−2^(−r) have nonzero quartic top. Each point in the support
contributes to half the projections. Thus some projected word f
with nonzero top T has relative weight ρ≤1/[8(1−2^(−r))].
This is ≤1/7, and ≤2/15 for r=4. Lower-order components are allowed
to increase the dimension of the output without changing r.

Write C=ι_h T for the cubic top of f(Y+h)+f(Y).
By [Kasami–Tokura](source-audit.md), if C is nonzero and the
difference has weight <N/4, then C has a binary linear factor
or is a sum of two disjoint volume triples.

If T has no adjacent entries, neither does C. As in 068 the
two triples cannot both have zero contraction against the duals
of X₀,X₁: two independent trace forms give a nonzero two-by-two
Moore determinant. A binary factor ℓ=Tr(zY) is also impossible
for nonzero C. In coordinates Zᵢ=z^(2^i)Xᵢ, if C=ℓ∧P then
C_{i,i+1,j}=P_{i,i+1}+P_{i,j}+P_{i+1,j}=0 for every i,j.
Successive rows differ by constants, forcing P_{i,j}=aᵢ+aⱼ
and C=0. Finally T has radical of codimension at least six:
otherwise it is a volume on four independent forms, since every
nonzero four-form on at most five variables is decomposable.
The same consecutive-coordinate determinant would give an adjacent
term. Thus all but at most N/64 shifts give differences of weight
≥N/4, inconsistent with

    (63/64)/4 > 2(1/7)(6/7) ≥ 2ρ(1−ρ).

Here the rightmost quantity is the mean relative difference weight
by counting ordered pairs.

## Fifteen bits with an active adjacent entry

Let A,B be the coefficients of T at the two displayed sets in
order, allowing one to vanish. Scalar binary forms rotate by
squaring the coefficients. For h≠0 the row C_{0,1,j} is nonzero,
with possible positions 5,10,6,11. As a linearized map on E this
row has binary rank at least 15−6=9 by root counting after a
shift. It cannot be in the E-span of just six binary forms, ruling
out the two-volume case.

For a binary factor ℓ=Tr(zY), normalize the basis as above and
write dⱼ=C_{0,1,j} in that basis. The symmetric mixed difference
of P on the edges at 0 and 6 gives

    d₆+d₇=(d₉+d₁₀)^64.

Indeed the sum of the two cubic entries at 0,1,6 and 0,1,7 is
unchanged by exchanging the pairs, and rotating six steps raises
coefficients to power 64. Since d₇=d₉=0, this requires

    B h^2048 / z^67 = A^64 h^2048 / z^(1027·64).

Both coefficients must be nonzero. The exponent difference is
−127 modulo 32767, coprime to 32767. Therefore **one fixed z**
serves every shift admitting a linear factor. There is no need
to exclude this z on a single shift.

Such shifts h lie in ker ℓ since ι_h C=0 and ℓ∧C=0 with C≠0.
They belong to the radical of T restricted to ker ℓ. If that
restriction is nonzero its radical has size at most N/32 since
a nonzero four-form needs four variables on the hyperplane.
Even allowing N/16 exceptions, the difference count contradicts
(15/16)/4 > 2(2/15)(13/15). The same count works if no factor
ever occurs, including the case of a single active orbit.

### If the restriction vanishes

The halves of f are now cubic or lower. We cannot assume they
are quadratic. Average differences only over h in ker ℓ.
For every such nonzero h, C restricts to zero there, so the two
halves of the difference are quadratic. Their polars P₀,P₁ obey

    C = ℓ ∧ (P₀+P₁)

in coordinates split along ℓ, extending the polars from the
hyperplane. This follows by interpolating the two restrictions
in the extra bit. If their summed form has rank d, the cubic C is
expressible using at most d+1 binary linear forms. Its row on
the first two dual basis vectors would then lie in the E-span
of these forms and have binary rank at most d+1. The previous
rank-nine bound gives d≥8.

The two polar ranks are even and sum to at least eight. A quadratic
of polar rank 2j has relative weight ≥(1−2^(−j))/2. Thus the sum
of the two relative weights is ≥15/32, minimized by ranks 0 and 8.
The mean relative difference weight for uniform h in the hyperplane
is therefore at least

    (1−2/N)·15/64 > 52/225.

But this mean is the average of 2ρᵢ(1−ρᵢ) on the two halves of f
of relative weights ρᵢ, at most 2ρ(1−ρ)≤52/225 by concavity.
This is the final contradiction.

## What this gives next

At s=2, b=2a+5, a≥4, the [cap comparison](../066-maximal-flats/frontier.md)
would force exact degree four and T(4) at cost 4a. The rank bound
therefore applies to that seed. At a=4, b=13 it gives a nonzero
scalar projection of weight at most ⌊2048·16/31⌋=1057, hence
≤1056 by parity. What is missing is a sufficiently strong geometric
restriction on where that projection can be supported. No claim
about the optimal degree at thirteen bits follows from this alone.
