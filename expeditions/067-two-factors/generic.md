# A four-dimensional direction with independent products

Here is a finite-dimensional lemma for the span-ten branch.
We separate the counting argument from what happens on such a direction.
All probabilities below are exact uniform ones over binary vector spaces.

Let H be a binary ten-space in E = GF(2¹¹). On H take an E-valued cubic
R of **exact** binary degree three, with at least 512 zeros. Write T for
its alternating third difference. As usual the degree-three component is
an exterior form, since repeated binary variables drop degree. Write
Xᵢ(u) = u^(2^i) for the E-valued binary linear forms, indexing modulo 11.
Assume

    X₀ ∧ X₁ ∧ T = 0.

Then either R vanishes on an affine five-flat, or it vanishes on an affine
four-flat whose direction U has

    β : Λ²U → E,    u ∧ v ↦ u²v + uv²

injective over the binary field. Call such a direction generic here.

For the application, extension by zero from H adds one degree and wedges
the top by the defining linear form of H. Every active weight-four
exponent of the extension uses bit 0 or 1. Wedging with X₀ and X₁
and then dropping the hyperplane factor gives the hypothesis on H.
Exact degree four upstairs is needed for this deduction of a nonzero T.

## Output rank on nine dimensions

We first show that on **any** binary nine-space V in E, a nonzero cubic
top T satisfying the wedge condition has binary output rank at least
four. This rank is the dimension r of the span of its values, equivalently
the dimension of the space of binary scalar projections. In particular
this will apply to hyperplane restrictions of a ten-dimensional T.

Write T = Σ cⱼ Tⱼ, where the cⱼ are binary independent and the Tⱼ
are binary-valued alternating forms. Use X₀,…,X₈ as basis over E of the
linear forms on V. A dependence would give a polynomial of degree at most
256 vanishing at all 512 points. If a triple of basis indices avoids
i and i+1 for 0 ≤ i ≤ 7, its vector of coefficients in the Tⱼ is
annihilated by the row c^[i] = (cⱼ^(2^i))ⱼ. Indeed, applying Frobenius
to the **values** gives Σ cⱼ^(2^i) Tⱼ, whose wedge with Xᵢ and Xᵢ₊₁
vanishes.

For r ≤ 2 any two distinct rows are sufficient, since a nontrivial
Frobenius power has fixed field GF(2). Every triple avoids at least two
of the eight pairs, excluding these ranks. Now suppose r = 3. Any four
rows have rank three. Otherwise they span a plane since any two are
independent. Of twelve ordered nonzero differences of their indices
modulo 11, two coincide. Thus some nonidentity Frobenius translate of
the plane shares two independent rows with it. That translate fixes the
plane, so it contains all eleven rows, impossible. Already three consecutive
rows are independent by the root bound on a linearized polynomial of
degree at most four evaluated on the eight-element span of the cⱼ.
Any three rows in an arithmetic progression modulo 11 are likewise
independent. Otherwise their plane shares two independent rows with
its translate by the common difference.

It suffices to eliminate triples meeting index 0 or 8. A triple
containing 0 must avoid exactly three adjacent pairs to survive. Listing
the possibilities by the avoided pair **starting indices** gives

| Triple | Avoided | Triple | Avoided |
|---|---|---|---|
| 024 | 567 | 025 | 367 |
| 026 | 347 | 027 | 345 |
| 035 | 167 | 036 | 147 |
| 037 | 145 | 046 | 127 |
| 047 | 125 | 057 | 123 |

After discarding progressions, only two types remain. The triples
026,047 require dependence at shifts 014 up to translation. The triples
025,037 require dependence at shifts 034 up to translation. Both types
cannot occur because the two shift triples share two indices and their
union has four. Use the additional equation from X₈ ∧ X₉. All coefficients
of X₉ in our basis are nonzero. In fact the linearized polynomial
X₉ + Σ aᵢ Xᵢ vanishing on V has image of dimension two on E. In a
binary basis of its image it is a sum of two independent trace forms
times the two basis elements. Its coefficients have the form
u α^(2^i) + v γ^(2^i), with α,γ binary independent. Any two zeros among
the eleven coefficients would give α/γ fixed by a nonidentity Frobenius
power. The coefficient of X₁₀ already vanishes. Here trace duality follows
also from the nonzero trace of 1 and the invertibility of multiplication
by each nonzero scalar.

For P = 026 or 047 append the index j = 3. For P = 025 or 037 append
j = 4. In each case the other three triples in P ∪ {j} are excluded
by the preceding tests. For clarity, they are respectively

    023,036,236      034,037,347
    024,045,245      034,047,347.

One must apply the shift tests also to triples **without** index 0.
For instance 347 avoids 015, and 236 avoids 047. Check the actual
avoided sets as follows. For 236 the pairs hit start at 1,2,3,5,6,
leaving 0,4,7. For 347 they start at 2,3,4,6,7, leaving 0,1,5.
For 245 they start at 1,2,3,4,5, leaving 0,6,7.
The set 047 is a progression modulo 11. Both 015 and 067 are
translates of 015. Their dependence is incompatible with dependence
at either 014 or 034. Indeed align the consecutive pair in the two
shift sets, so the two planes would coincide and four rows would be
dependent. Thus the coefficient at P ∪ {j,8} gives the extra
row c^[8] on P. This fourth row eliminates P. The reverse basis order
gives the same argument for triples containing index 8, using the
preceding form X₁₀ and reversing shift indices. In this order the extra
row is at shift 10 and the same two-zero argument applies.

Consequently all the Tⱼ are supported on the seven forms X₁,…,X₇.
Their common radical has dimension at least two over E, hence also over
the binary field by equality of matrix ranks under field extension.
But X₀ and X₁ restrict independently to any two independent binary
directions u,v, since uv(u+v) ≠ 0. Contracting the wedge equation
there would force T = 0, a contradiction.

## If all projections share a factor

Suppose there is no empty five-flat. We rule out any nonzero binary
linear ℓ such that T vanishes on ker ℓ. Both parallel restrictions
of R are then quadratic and their alternating tops differ by contraction
of T along a section. We give the required quadratic count.

On nine bits a quadratic Q with at least 256 zeros and no empty five-flat
must have **exactly** 256 zeros and binary polar output rank at most one.
For rank r₀ ≥ 2, let h₀ count the nonzero rank-two alternating forms in
the scalar projection space of its polar. Averaging additive characters,

    Pr[Q=0] ≤ 1/4 + (h₀+3)/2^(r₀+2).

Indeed a binary quadratic of polar rank k has absolute sign mean at
most 2^(−k/2), by squaring the sum and taking differences along its
radical. Thus at most two projected forms have rank at least four.
For r₀ ≥ 4 no such form can occur. A nonzero four-index Pfaffian
test on the projection space is a degree-at-most-two binary function,
hence nonzero at least 2^(r₀−2) times by successive differencing.

Recall that rank-two forms are the nonzero decomposable bivectors.
Two distinct such forms sum to another exactly when their support
planes meet in a line. A family of pairwise intersecting planes either
shares a line or lies in a three-space. Indeed a third plane missing
the common line of the first two must lie in their sum, and a plane
leaving that sum cannot meet all three. In the common-line case Q
is affine on both corresponding halves, so one contains at least
128 zeros and thus a flat of dimension at least seven.

In all remaining cases the combined support of the forms has dimension
at most five. This is immediate for a family lying in a three-space.
For r₀ = 3, five or more decomposables among seven contain a line of
three summing to zero (a sum-free set has at most four by translation)
and a further independent decomposable, using at most 3+2 directions.
For r₀ = 2 two decomposables would suffice. If only one occurs, both
others have rank four by equality in the sign estimate, and the support
plane of the first meets the four-space of the second or their sum
would have rank six. This proves the dimension assertion.

The resulting common radical has dimension at least four. The linear
part on it must vanish. Otherwise every coset has at most half zeros,
so equality forces rank one there and every affine image to contain
zero. Then the whole image lies in a binary line, contradicting r₀ ≥ 2.
The zero set now contains a five-flat, by taking two zero cosets if
the radical has dimension four.

An affine Q poses no difficulty. At polar output rank one project
modulo its binary output line. Any nonconstant affine quotient would
have to vanish on exactly half the inputs and all of that half would
be zeros. Thus only a scalar quadratic remains. Positive sign bias
forces the linear part on its radical to vanish. In symplectic coordinates
on the quotient the function is a sum of disjoint binary pair products
after translation, with constant zero by the positive bias. Setting
one input of each pair to zero gives a flat of dimension at least five.
This proves the quadratic count.

Of the two halves of R at least one has 256 or more zeros, so it has
exactly 256. The other half then also has exactly 256, and their polar
ranks sum to at most two. This would give output rank at most two for T,
contradicting the nine-space bound on a restriction where it is nonzero.

## How often a third difference is nonzero

Let W be the r-dimensional space of scalar projections of T and
h the number of nonzero decomposable forms in W. We have 4 ≤ r ≤ 11.
For each nonzero binary linear form ℓ, projections divisible by ℓ form
a subspace of dimension at most r−4, by restriction to ker ℓ and
the preceding two sections. In particular h = 0 at r = 4.

Fix a decomposable p in W. Its support three-space has seven nonzero
points ℓ. For each, other nonzero projections divisible by ℓ, excluding p,
come in at most 2^(r−5)−1 pairs {q,q+p}. If both are decomposable,
their support planes of dimension three meet the support of p in
dimension two, so each such neighbor is counted at three different
points. If only one is decomposable, it accounts for at most one
neighbor in this pair. Consequently at most 7(2^(r−5)−1) other
decomposables have support meeting that of p nontrivially.

A pair with disjoint supports has a unique unordered decomposition of
this kind given its sum. The vectors contracting that sum to rank
at most two form the union of the annihilators of the two supports.
Their maximal linear subspaces recover those two annihilators (a
space cannot be covered by two proper subspaces). Each support
determines its own binary volume form. Each such sum is nondecomposable.
Therefore for r ≥ 5,

    h(h−1−7(2^(r−5)−1))/2 ≤ 2^r−1−h.

For three independent uniform draws from H, allowing repeats, a
decomposable projection evaluates to one with probability 21/64 by
the invertibility test on three bits. A nonzero nondecomposable
projection does so with probability at least 105/256. To see this
choose a contraction of rank at least four. If none existed, the
contractions would all be supported on a three-space or share a
linear factor by the intersecting-plane argument. The former makes
the original form decomposable. The latter forces it to vanish by
testing two arguments in the kernel of the factor. On the span of
the pivot and a symplectic four-space of that contraction the form
has shape

    x₁ ∧ (x₂ ∧ x₃ + x₄ ∧ x₅).

Indeed every extra three-form in the last four coordinates can be
absorbed into x₁ by expanding in the four basis triples. The test
on this five-space succeeds with probability (7/8)(15/16)(1/2),
by first examining the x₁ coordinates of the three draws, then
making invertible column operations and testing the resulting
alternating pair. Enlarging the sampling domain can only increase
this probability, one argument at a time, by linearity.

Put N = 2^r. Each nonzero T-value is detected by exactly half of W.
Hence its probability of being nonzero is at least

    (2/N)[(N−1)105/256 − h·21/256 + B].

Take B = 0 except at r = 5. There all h supports are pairwise disjoint
by the neighbor bound. The distinct pair sums have exact detection
probability 2(21/64)(43/64) by independence, so take
B = binom(h,2)[2(21/64)(43/64)−105/256]. The bounds are small
rational calculations. At r = 5 the minimum occurs at h = 3.

| r | upper bound on h | lower probability |
|---|---|---|
| 4 | 0 | 1575/2048 |
| 5 | 7 | 25725/32768 |
| 6 | 14 | 6321/8192 |
| 7 | 28 | 12747/16384 |
| 8 | 56 | 25599/32768 |
| 9 | 113 | 25641/32768 |
| 10 | 225 | 51345/65536 |
| 11 | 449 | 102753/131072 |

Condition on the three draws being linearly independent. This has
probability D = 1023·1022·1020/1024³ and dependent draws never detect.
Consequently a uniform three-direction V has

    Pr[T vanishes on V] ≤ 1 − (1575/2048)/D < 0.226.

## Parallel zero cosets and exceptional extensions

Let t(V) count cosets of a binary direction V entirely in the zero set
and let tᵢ denote the average over i-directions. Each pair of distinct
zero cosets gives exactly one zero coset of an (i+1)-direction containing V.
Summing over the 2^(10−i)−1 such directions and averaging gives

    tᵢ₊₁ ≥ tᵢ(tᵢ−1) / [2(2^(10−i)−1)]

by regularity and convexity. Starting with t₀ ≥ 512 the successive
lower bounds are 130816/1023, 16613504/1046529, and

    t₃ ≥ 25862200143040/55856370339891 > 0.463.

Any three-direction V with t(V)>0 has T vanishing on it. Suppose
every zero four-flat has a nongeneric direction. For each V the zero
cosets in H/V have distinct unordered pair differences, since a repeated
difference would give a zero five-flat. Each triple of zero cosets
therefore gives a distinct unordered triple of different nonzero
elements of H/V summing to zero, all three extensions nongeneric.
Call this an exceptional triangle. Since t−2 ≤ binom(t,3) for t ≥ 1,
we need only an upper bound on the total number of these triangles.

[triangles.py](triangles.py) counts them over V containing 1 in E
before rescaling to H. Here is the completeness argument. The kernel
of β on a four-direction contains no nonzero decomposable bivector
since xy(x+y) is nonzero for independent x,y. On V itself β is
injective since every bivector in dimension three is decomposable.
In a nongeneric extension a nonzero kernel bivector must have shape
x ∧ y + p ∧ q for a basis x,p,q of V and y outside V. Indeed the
terms involving the new direction specify x, and terms x ∧ V can be
absorbed into y. The coefficient at p ∧ q must be one by independence
and the test on decomposables. For each of the seven choices of x it
therefore suffices to choose **one** complementary pair p,q and solve

    z² + z = pq(p+q)/x³,    y = xz.

The two possible roots give the same class modulo V. The program
builds the complete field cycle with modulus X¹¹+X²+1, tabulates
these roots, enumerates all binary row-reduced bases 1,b,c and
counts triples of extension classes summing to zero. Zero and duplicate
classes would raise an exception. It finds 174251 normalized spaces
and 2387 normalized triangles.

Each such triangle spans a five-space including V. Exactly 63 nonzero
scalars carry that five-space into H by trace duality. Conversely an
image triangle in H has exactly seven preimages with a specified
scaling, one for each nonzero element of its V chosen as the image of 1.
Scaling preserves degeneracy since β scales by a cube. Thus the total
triangle count in H is 2387·63/7 = 21483. There are
1023·1022·1020/(7·6·4) = 6347715 three-directions in H. We obtain

    t₃ ≤ 2[1 − (1575/2048)/D] + 21483/6347715 < 0.455,

contradicting the lower bound. This proves the alternative in the
stated dimension, conditional only on the indicated finite count.
It says nothing about the feasibility of the remaining slice values
on that four-direction or the full-span eleven-dimensional case.

## Quantitative form for this checkpoint

For any V, form a graph on its t zero cosets, with an edge for
each generic difference. Delete at most one vertex per edge until
there are no such edges. Applying the preceding triangle bound
to the remaining vertices gives

    t ≤ 2·1[T vanishes on V] + #exceptional triangles + #generic edges.

Each generic zero four-flat contributes one edge at each of its
15 three-directions. Thus, with no empty five-flat, there are
at least

    ceil((25862200143040/55856370339891 − 962171/2115905)·6347715/15)
    = 3504

generic empty four-flats. Their directions are distinct because
two parallel ones would give a zero five-flat. The exact calculations
are in [counts.py](counts.py). This is a lower bound on how many
places the same candidate has to pass the slice tests.
