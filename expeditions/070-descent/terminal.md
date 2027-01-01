# A shorter field-size threshold using the last two coordinates

Supplement to the [four-row test](frontier.md). Work on any linear
h-space H inside E with T(t) of exact degree t. In the two rows

| t | h at least | maximum support fraction |
|---:|---:|---:|
| 4 | 17 | 1/4 |
| 5 | 22 | 1/8 |

the candidate lower bound on top rank ρ is five. This uses the
[strict classification](source-audit.md) only for cubics. There
is no cyclic identification of the h Frobenius forms on H.

## Which coefficients could survive?

Suppose ρ≤4. Use the X basis and Frobenius rows of
[the frontier calculation](frontier.md). Any t-set leaves h−t
unused indices in at most t+1 gaps, counting the ends separately.
Since h−t>2(t+1), three consecutive indices are unused somewhere.
This gives two untouched consecutive edges, excluding ρ≤2 by the
Moore argument. Any t-set containing **both last indices** leaves
at most t−1 gaps. Since h−t>4(t−1), five consecutive indices are
unused somewhere. Four untouched edges kill every coefficient of
the binary component tops on such a set.

Let α,β be the two dual vectors for the last coordinates, acting
on linear forms after extension of scalars to E. Every scalar top
T has zero double contraction by α,β. So does any contraction of T.
On every two independent binary forms these two vectors have
an invertible evaluation matrix. Otherwise a nonzero E-combination
of the forms uses only X₀ through X_{h−3}. It vanishes on at least
2^(h−2) points of H, impossible at ordinary degree ≤2^(h−3).

## Two consequences of zero double contraction

A nonzero binary j-form with this property, j≥3, has radical of
codimension ≥j+2. Otherwise it descends to at most j+1 variables,
where it is a single volume product (in j+1 variables contract
the full volume by a nonzero vector). The last-coordinate pair is
independent on that product's factors and its double contraction
cannot vanish.

No nonzero cubic C with this property can have a binary linear
factor ℓ. Contracting ℓ∧C=0 twice would put
α(ℓ)β+β(ℓ)α in the radical of C. This radical over E is the
scalar extension of its binary radical by linear elimination.
The indicated vector would vanish on all binary forms annihilating
that radical, a space of dimension ≥3. This violates the
two-form determinant, which also ensures the two coefficients
are not both zero. Nor can C be the sum of two volume triples
on disjoint sets of six independent forms. Each triple has a
nonzero double contraction in its own factor span and those
spans stay disjoint after scalar extension. By the strict binary
classification any scalar word with such a cubic top has relative
weight **≥1/4**.

## Average differences

Among binary projections on the full value span the fraction
1−2^(−ρ) have nonzero t-form. Average over all projections to
find one f with nonzero top and density δ at most 1/7 at t=4
or 1/14 at t=5, using ρ≥3. The degree-(t−1) part of a first
difference is the corresponding contraction. Its nonvanishing
probability for a uniform direction, including zero, is at least
1−2^(−t−2) by the radical bound.

At t=4 the average relative difference weight must therefore be
at least (63/64)/4. Counting ordered pairs gives 2δ(1−δ)≤12/49,
strictly smaller. At t=5 use two independent uniform directions
(sampled with replacement). The probability of nonzero cubic top
is ≥(127/128)(63/64) by applying the radical bound successively.
Write q=2δ(1−δ)≤13/98 for the mean first difference weight.
The mean second difference weight is at most 2q(1−q) by concavity,
but must be at least (127/128)(63/64)/4, strictly larger even at
q=13/98. The [rational margins](checks.txt) check both inequalities.

This gives the two rank bounds in the table. It does not apply
at h=13, where the original s=2 result uses [069's rank input](../069-ten-space/extension.md).
