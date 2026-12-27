# Every affine four-space must meet the residual

Assume the setting of [parallel.md](parallel.md), hence a=3,
s≥2 even and b=s+7 odd. The residual is supported inside a binary
eight-space H, pinned at zero, of cost at most 3(s+2)−1. At most
128 nonzero positions in H are allowed. We show there is no
affine four-flat of zeros inside H.

Assume such a D=y₀+U. As in [parallel.md](parallel.md), index
the slices by the binary four-space H/U with zero label at D.
The pair (A,B) is affine on each slice, with derivatives Dᵥ linear
in the label v, and modifying by a J-map is allowed on each slice
when only its zero count is at issue. Any nonzero J-map has binary
rank four. The slice label zero is the only one with 16 zeros by
[flats.md](flats.md). Call a nonzero label good if the slice has
an affine three-flat of zeros. Put G equal to the set of good labels
and g=|G|≤11 by [parallel.md](parallel.md).

## Seven zeros require crossing planes

On a slice write Y=y+z, z∈U. Then R=P(z)+zM(z), with P affine
and M binary linear. For each λ let t_λ be the dimension of the
space on which M(z)=λz.

If M is scalar, R is affine. If some t_λ=3, absorb λz² into
P and write the remaining map as cℓ(z) for c≠0 and a nonzero
binary form. On the two halves the linear ranks sum to at least
three. If both are positive the total number of zeros is at
most 4+2. If one is zero, the other is three. Hence a good slice
has eight or nine zeros in these cases, and a bad one has at most
six. Here and below bad labels exclude zero.

Otherwise all t_λ≤2. There are at most three eigenplanes, i.e.
slopes with t_λ=2. Indeed two such planes split U as U₁⊕U₂,
with M acting by distinct scalars λ₁,λ₂. A third slope λ would
require U₂=((λ+λ₁)/(λ+λ₂))U₁. At most one nonzero scalar carries
U₁ onto U₂: a nonidentity stabilizer would act freely on the
three nonzero points of U₁, requiring an element of order three,
impossible for odd b. The displayed ratio determines λ.

The ordered-pair bound in [flats.md](flats.md) is now
N(N−1)≤30+6j for N zeros and j≤3 eigenplanes. Thus N≤7.
If N=7 then j=2 or 3. For each eigenplane the three nonzero
directions can each contribute at most four ordered pairs.
Attainment of four in even one direction means a whole affine
translate of that plane consists of zeros, because the derivative
equation has just that direction space as kernel. If no such
translate occurs, all three directions contribute at most two
pairs each by parity, losing at least six. With 42 pairs required,
at least two distinct eigenplanes have full zero translates.
These translates meet in one point and their union comprises
all seven zeros.

## Counting additions of good labels

Each i∈G has a unique rank-one representative Cᵢ=σᵢℓᵢ modulo J
for its derivative pair, as in [parallel.md](parallel.md), with
σᵢ=(aᵢ,bᵢ)≠0. The changed pair is zero on a three-flat and
takes the constant value σᵢ on its other half. Thus a ninth zero
requires the individual field point aᵢ/bᵢ when bᵢ≠0. Call this
point the ratio of σᵢ, leaving it undefined when bᵢ=0.
Let δ count good labels with nine zeros.

For any nonzero pair value (a,b), the equation a+Yb=0 holds
at most once. A derivative of rank r gives fibers of size
2^(4−r) over its affine image. In particular a bad slice with a
representative of rank ≤1 has at most two zeros: if the image
contains zero there is a zero three-flat or a full slice.

Let T consist of bad labels v=i+j with distinct i,j∈G. On this
slice take the derivative representative Cᵢ+Cⱼ. Its rank is ≤2.
At rank two, if the affine image omits zero there are at most
four zeros. Otherwise the pair image is the span of σᵢ and σⱼ.
The zero value accounts for four points, the sum value for at
most one, and each individual σ can supply at most its own ratio.
Hence a bad sum slice has at most five zeros plus the number of
its two endpoint ratios lying on that slice. Fix one representing
pair for each v∈T. Each good endpoint can contribute such a ratio
on at most one slice, and only if it did not supply a ninth zero
on its own slice.

Relative to eight zeros in every nonzero slice, at least 128
zeros on H allows a total deficit on the bad slices of at most
8+δ. Every bad slice costs at least one. Each bad sum costs at
least three before its possible endpoint contributions. Therefore

    (15−g) + 2|T| − (g−δ) ≤ 8+δ,   so   |T|≤g−4.

Here the last inequality uses integrality. Also g≥4 since each
bad slice costs one and δ≤g.

If g≥8, every bad label v is in T: otherwise G and v+G are
disjoint, and at g=8 they would be complements, forcing v∈G
since 0∉G. Thus 15−g≤g−4, or g≥10. The same argument within
a three-space if G spans one gives 7−g≤g−4, hence g≥6.
If G spans four dimensions, four basis labels and their six sums
give g+|T|≥10, hence g≥7. At g=7, any further label of weight
two in this basis gives two weight-three sums with the remaining
basis vectors. A weight-four label gives four weight-three sums.
If the three additional labels all have weight three, they
themselves already suffice. Thus g+|T|≥12, impossible. The
alternatives are g=6,7 spanning three dimensions or 10≤g≤11.

## Lines force a common pair value

If i,j,i+j are good, their three rank-one maps sum to zero as
their sum is a J-map of rank ≤3. Therefore they share either
the form ℓ or the pair value σ. The former is impossible. Indeed
the preimage of their label plane is a six-flat containing D.
In each of its other three slices the support lies in a translate
of the same three-space ker ℓ. Three such translates span at most
five dimensions. On this six-flat R and YR have degree at most
three and are supported inside a five-flat, hence have degree
at most two on that five-flat by extension by zero. The degree
three terms agree on all parallel translates, so this contradicts
[the parallel obstruction](parallel.md).

Join good labels when their sum is good. In a span of size m,
each vertex has degree at least 2g−m by inclusion-exclusion.
For m=8 and g=6,7, or m=16 and g=11, this implies connectivity.
At m=16 and g=10, a disconnection would require two complete
five-vertex components. Every edge belongs to exactly one
addition triangle, whereas ten edges cannot be partitioned
into triples. Thus all σᵢ are the same σ, and δ≤1.

Every bad sum now has a rank-at-most-one representative, so costs
at least six. This excludes g=10,11 (at least four bad sums) and
g=6 (one bad sum and eight other bad slices). Only g=7 remains.

## The last eight slices

The good labels and zero now make up a three-space V. The forms
ℓᵢ together with ℓ₀=0 give an injective linear map V→U*,
by the line identities and nonvanishing. The other eight labels,
outside V, have at most seven zeros each. The total deficit is
at most 8+δ≤9, hence at least seven of these eight slices have
exactly seven zeros.

Choose such a slice i, and let W₁,W₂ be the complementary plane
directions from its seven-zero description. For either W, its
annihilator has dimension two in U*. It meets the three-space of
forms ℓᵥ nontrivially. These choices yield at least two different
nonzero v, since the two annihilators are disjoint except at zero.
At most one outside label fails to have seven zeros. Choose v with
j=i+v another seven-zero label and ℓᵥ vanishing on the chosen W.

In slice i use a J-change making A=B=0 on the zero plane parallel
to W. This is possible by the affine argument of [parallel.md](parallel.md)
on the two-plane. The derivative pair C then kills W, so has rank
at most two. In slice j take the derivative pair C+σℓᵥ, also
killing W. This is valid because Dᵢ+Dⱼ=Dᵥ. Both ranks must be
two, since a bad slice of smaller rank has at most two zeros.
Both affine images contain zero, since otherwise at most four
zeros occur. The resulting two linear image planes in the binary
space E² intersect nontrivially: the maps differ by rank one,
so the sum of their images has dimension at most three.

But seven zeros at rank two require four points over the zero
value and one point over each nonzero image value. A shared
nonzero value would require its unique ratio point to be in the
two disjoint slices. This contradiction completes the exclusion.
