# A largest empty flat in the smallest possible span

Let a≥4, s≥2 even, h=2a+4, b=2a+3+s, E=GF(2^b). Let R have support spanning
a linear h-space H, weight ≤2^(h−1), pin R(0)=1 and positive exponents
satisfying aw+v≤a(s+2)+1 in E. Assume R on H satisfies T(3). We exclude
a largest empty d-flat D in H of dimension **d≥5**. All ranks below
are binary unless specified.

Write U for its direction, j=h−d, N=2^j and K=2^(d−1). Label the
parallel slices using an affine quotient with D at label zero.
Here j≥2 by span. Each other label is occupied, since two empty
parallel slices unite to a larger flat. On each plane of labels
through zero the support spans the entire preimage, or else the
other side of a containing hyperplane would be an empty (d+1)-flat.

## Weights on slices

Each slice satisfies T(2) by degree drop. Call a nonzero label good
if the support there lies on one half. Factoring its indicator leaves
T(1), so the amplitude on that half has form c+eY+fY², with Y always
the actual point. Each good label costs at least K−2. Each of the
other nonzero labels costs at least K+Δ, with

| d | 5 | 6 | 7 | 8 | ≥9 |
|---|---:|---:|---:|---:|---:|
| Δ | 2 | 7 | 24 | 46 | K/2−6 |

The first four entries use the [067 quadratic argument](../067-two-factors/quadratic.md).
For d≥9 put M=2^d. Its large-flat case already bounds the number Z
of zeros by M/4+6. Otherwise there is no empty three-flat. For each
u≠0 the number bᵤ of unordered zero pairs at difference u satisfies
choose(bᵤ,2)≤2^(dᵤ−1)−1, by the same distinct-differences argument
with dᵤ the kernel dimension of the polar at u. If dᵤ=d the derivative
is constant. A zero constant gives Z=2bᵤ≤M/4 by the inequality,
and a nonzero one gives bᵤ=0. For dᵤ<d the bound implies bᵤ≤M/32
since choose(M/32+1,2)>M/4−1 at M≥512. Hence unless already done,

    choose(Z,2) ≤ (M−1)M/32 < choose(M/4+1,2).

This proves the last entry.

## Two label bits

Here d=2a+2≥10. The three labels cannot all be nongood since
3(K+K/2−6)>4K. Join a good label to D. The resulting half of H
has a binary affine indicator L extendible to E. Put p=d−1=2a+1.
Then

    Σ R(Y)L(Y)Y^(2^p−1) = 0.

Indeed only one affine test is needed since R already vanishes off H.
Every resulting moment index q with 0≤q≤2^b−2 satisfies
a wt₂(q)−v₂(q+1)<ab−a(s+2)−1=ap−1, so its complementary coefficient
is forbidden. With no carry and one added bit the weight is p+1
and at least p trailing ones remain, with p>a+1. With one carry
the weight is p with ≥p−1 trailing ones. Two or more carries give
weight ≤p−1. The constant term of L passes the test as well.

On the marked p-flat the sum is c times the Moore determinant
of a basis of directions. The eY and fY² terms multiplied by
Y^(2^p−1) have binary degree below p. Thus c=0. This half of H
misses the pin, and at most one of the K marked points is a hole
since zero is a root of eY+fY². Unite the p-flat with its parallel
translate through zero. Add (eY+fY²) times the indicator of this
d-flat to R. The indicator has degree s+1 on E. Multiplication by
Y or Y² preserves the cap on any input of degree ≤s+1, since each
cyclic carry loses one bit and can raise the tracked index by at most
one, starting at 0 or 1. The pin survives. At least K−1 points
disappear and at most K−1 are added, since the translate includes
the pin. The support now lies on an (h−1)-space through zero. This
violates the [058 fixed-space bound](../058-weighted-norm/spectrum.md)
of as+(h−1)−1=a(s+2)+2 on cost.

## Three or more label bits

Use the [067 decomposition](../067-two-factors/ten.md)
R=A+YB+Y²C on H, with A,B,C quadratic or lower and zero on D.
For clarity, the relation on D gives
Y∧B₂+Y²∧C₂=0 in top degrees. A basis beginning with the two linear
parts gives B₂=Y∧L+Y²∧M and C₂=Y∧M+Y²∧P. Extend these forms and
add YL+Y²M and YM+Y²P to B and C, compensating A by Y²L+Y⁴P.
Cancel the remaining affine restrictions of B,C by affine extensions
and compensate A again. Thus the triple is affine on each slice
and its linear part on U depends linearly on the label.

On a good label, the triple may be locally corrected by adding

    (b₀Y+(c₀+α)Y²+γY⁴, b₀+αY+βY², c₀+βY+γY²).

This preserves R. Choose the parameters to kill the triple on its
empty half. Indeed the vanishing quadratic part there forces the
linear parts of B,C to be the displayed symmetric combinations by
the two-factor exterior relation, and constants match their offsets.
The corrected triple is σ times the indicator of the occupied half,
where σ=(c,e,f)≠0. Its linear part is σℓ with ℓ a nonzero binary
form on U. Write J for the space of linear parts of the corrections.
The parameter map to J is injective and each nonzero member has
rank ≥d−1. A nonzero middle or last linear part has at most two
roots. If both vanish then α=β=γ=0 and the first has the same
bound unless b₀=c₀=0. Thus the rank-one representative is unique.

Join two good labels by an edge if their sum is good. On such a
triple their representatives sum to a member of J of rank ≤3, hence
to zero. Three nonzero simple binary tensors summing to zero share
one factor, since otherwise two give a rank-two sum. A common ℓ
would confine the three supports to translates of the same
(d−1)-space, violating the plane span condition. Thus σ agrees
on every edge.

### Why the graph is connected

Let g count good labels and m=N−1−g count nongood nonzero labels.
For d≥6 the budget NK gives

    m(Δ+2) ≤ K+2(N−1).

At d=6 we have N≥64, so m≤(2N+30)/9<N/3−1. At d≥7, Δ≥K/3
and K≥64. For N≥16 this again gives m<N/3−1 since
(N−12)K>12N. For N=8, d≥9 and the sharper last column gives
m≤(K+14)/(K/2−4)<3. Thus g>2N/3 or N=8 and g≥5.

At d=5 we have N≥128 and K=16. Write c* for the number of distinct
σ and q for the number of nongood labels expressible as a sum of
two good ones. For each such sum choose two endpoints. Locally
correct its linear part to the sum of their representatives, using
linearity modulo J. The corrected affine triple has rank at most
two. If its image omits zero, at most eight zeros of R come from
its at most four nonzero triples. If zero occurs, rank zero or one
would give an empty or good slice. At rank two, eight points have
zero triple and at most two more roots come from the sum of the
endpoint triples. Charge roots of the individual endpoint triples
separately, including those on good labels. Each distinct triple
pays at most twice across all slices, by disjointness and the use
of the actual Y. Consequently

    2m+4q ≤ 16+2c* ≤ 16+2g,      g≥N/2−9/2+q.

If g≤N/2 the minimum degree is at least g−1−q>g/2, so c*=1,
forcing m≤9, impossible. If g>N/2 then every nongood label is a
sum by intersection with a translate. Thus q=m and
g≥(3N−11)/4>2N/3.

In all remaining cases each nongood label is a sum. The minimum
degree is ≥2g−N by intersecting the good set with each translate
by a member. This gives connectivity for g>2N/3. At N=8 and g=5
minimum degree two suffices since two components would need at
least six vertices. There is one common σ.

### Global correction

Every nongood label now has a representative of rank ≤1 by adding
two good representatives. Its affine image omits zero, else the
label is empty or good. Thus at most four points are zeros. Since
the good labels have at most two holes in total, m(K−4)≤K+2, so
m≤1. Assign the zero representative at label zero. All chosen
linear parts have image in the binary line of σ, and their sum
on every label line belongs to J, forcing that sum to vanish.
Thus the needed corrections depend linearly on labels, including
their parameters by injectivity. Applying them globally preserves
degree ≤2 of the triple and reproduces the local corrections on
good labels, offsets included.

Modulo the binary line of σ, the corrected triple is constant on
each slice and quadratic or lower in labels. It is zero except
possibly at one label. A single-point indicator has degree j≥3,
so this quotient vanishes everywhere. The pin implies the first
coordinate of σ is one. Hence A is Boolean and R=(1+eY+fY²)A
on H. Its weight satisfies |supp A|≤NK+2 and is divisible by four
by integer expansion of an XOR of degree-two monomials (one or
two monomials involve at most four variables, and higher products
have coefficients divisible by four). Thus |supp A|≤NK.

Here A is the corrected first entry. The zero extension of A is capped, since the extensions of B,C
have degree ≤s+1 and the tracked-bit argument applies. This pinned
extension of A has degree ≤s+1. Replacing a by a′=a+1 on the same
seed field gives a′w+v≤a(s+2)+1+s+1=a′(s+2). This is cost ≤a′(s+2)−1,
excluded by [066](../066-maximal-flats/conclusion.md) at
even s, b−s=2a′+1. This closes all d≥5 in the smallest possible span.
