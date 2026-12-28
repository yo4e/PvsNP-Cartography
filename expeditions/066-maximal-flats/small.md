# The smallest possible span

Assume the [reduced problem](reduction.md) with r=1. Thus H has
dimension h=m+1≥2a+2, the support spans H and the budget is half
of H. When h=8 the [eight-space exclusion](../065-slice-gap/seven.md)
already applies. Here take **h≥9**. The argument in this
range allows either parity of b. The pair P=(R,YR) is cubic or lower on H.
A flat is empty if it misses supp R.

## Find a largest empty flat

There must be an empty four-flat. Otherwise on every five-flat the
support spans, and the affine tests are orthogonal to the component
rows of the distinct nonzero columns of P. At weight w this gives
6+⌈log₂(w+1)⌉≤w, hence w≥10. The local calculations of
[065 on six bits](../065-slice-gap/six.md) give at least 26 on
each six-flat. The [seven-bit calculation](../065-slice-gap/seven.md)
gives at least 60 on each seven-flat, and thus at least 129 on each
eight-flat. Those steps use just the stated lower bound on halves
inside each flat and binary character identities. Partitioning H
into eight-flats exceeds half of H.

Choose an empty affine flat D of largest dimension d≥4 with
direction U. Put j=h−d, M=2^j, K=2^(d−1), so MK=N. Use affine
coordinates q for the labels of the parallel U-cosets, with D
labelled zero. Full span gives j≥2. No other label is empty.
On every line of labels x,y,x+y (distinct and nonzero), the
support spans the (d+2)-flat over those labels and zero, since
a missing half there would have dimension d+1.

## Decompose and count

The [degree reduction](reduction.md) gives R=A+YB
on H, with A,B quadratic or lower and A capped on extension by
zero. Use the [change of decomposition](reduction.md) to make
A=B=0 on D. Indeed on D we have YB=A of degree ≤2, so B=L₁+YL₂
there for affine functions L₁,L₂. Extend the affine functions to H
and add L₁+YL₂ to B with the corresponding change to A. Now A and B
are affine on each parallel coset, with their linear parts linear
in its label.

On each nonzero label P has degree ≤2. Call a label good if
it has weight ≤K. The [gap](gap.md) and its
[base case](../065-slice-gap/gap.md) show that a good label has
R=c+eY on an affine hyperplane of its slice and zero elsewhere.
It has weight K−1 or K. For a bad label write its weight as K
plus a deficit in the number of zeros. The deficit is at least

| d | 4 | 5 | ≥6 |
|---|---:|---:|---:|
| deficit | 1 | 5 | 3K/8 |

Write G for the good labels, g=|G|, p=M−1−g and δ for the number
of good labels of weight K−1. The total deficit on bad labels
is at most K+δ since D is empty.

## Large d, using the missing linear coefficient

Suppose d≥a+2. Then d≥5. For d≥6 we have K≥32 and
p≤(K+M−1)/(1+3K/8)<3M/4, using M≥4. For d=5 use K=16 and
p≤(16+M−1)/6<3M/4 since h≥9 gives M≥16.
Hence g>M/4−1. We can choose j−1 independent good labels since
a (j−2)-space has only M/4−1 nonzero members. Take those chosen
labels as the first j−1 unit vectors.

On the zero half of each chosen slice A=YB with A,B affine.
Hence B=α+βY there by mixed differences. Add qᵢ(α+βY) to B
and its Y multiple to A for each chosen unit i. These are
allowed quadratic changes, preserving the other unit slices
and D. Now A vanishes on the selected halves.

We give the coefficient argument explicitly to track its dimension
range. Write Xᵢ=Y^(2^i) on H. By [the coefficient tests](reduction.md#two-coefficient-tests-on-h)
the quadratic terms of A
with both indices above a vanish, as does its coefficient at X_{h−1}.
Let π retain the linear coefficients at indices a+1,…,h−1.
The vectors πqᵢ are independent over E. A dependence would give
a linearized polynomial of degree ≤2^a vanishing on U of size
2^d. It would be identically zero, and the original binary linear
parts are independent even over E.

Since A vanishes at label zero, write A=Σ qᵢLᵢ with Lᵢ affine.
Then Σ πqᵢ∧πLᵢ=0 by the high-index quadratic condition. Complete
the πqᵢ to a basis and inspect the mixed entries. Each πLᵢ lies
in their span. Remove these combinations of the q's from Lᵢ,
retaining the resulting quadratic in the q's separately. Its
mixed terms vanish by independence of the wedges πqᵢ∧πqⱼ, and
squares qᵢ²=qᵢ can be absorbed into constant multipliers. Thus

    A = Σ qᵢ Pᵢ(Y),     Pᵢ(Y)=pᵢ+Σ_{t=0}^a cᵢₜ Xₜ.

Every selected Pᵢ has at least 2^(d−1)>2^a roots on its unit
slice, hence is zero. A repeated factor in qᵢPᵢ produces only
Xₜ₊₁ with t≤a. Thus the missing linear coefficient says
Σ pᵢ [X_{h−1}]qᵢ=0. Each coefficient here is nonzero, since a
nonzero binary linear form on H has 2^(h−1) roots and polynomial
degree at most 2^(h−2) if that last coefficient is absent.
At most one pᵢ remains, so all vanish, contradicting A(0)=1.

## Smaller d, using the addition graph

Now 4≤d≤a+1, so M≥2K and M≥32. Let Dᵥ be the linear part
of (A,B) on slice v. Changing B on a slice by α+βY and A by
αY+βY² changes Dᵥ by

    J(α,β)(u)=(αu+βu², βu),      u∈U.

Every nonzero J has rank d. On a good label use the zero half
as above to make both functions zero there. The modified pair has
linear part Cᵥ=σᵥℓᵥ with nonzero σᵥ∈E² and nonzero binary form
ℓᵥ on U. It cannot be zero since the slice is nonempty. This
representative modulo J is unique because 2<d. A hole on the
other half requires σᵥ=(c,e) with e≠0 and the individual point
Y=c/e. Local changes here are only for counting. We make a global
change below.

On a line of three good labels their three C maps sum to zero.
Their sum is a J of rank ≤3<d by linearity of Dᵥ. Thus either
their binary forms agree or their pair values agree, since a sum
of two rank-one maps differing in both factors has rank two.
The first possibility puts the three supports in translates of
one (d−1)-space, spanning at most d+1 dimensions, impossible.
Join vertices of G when their sum is good. On every edge the
pair values agree.

### Connectivity

For d≥5 the deficit is at least 5K/16 per bad label. Consequently
p≤(K+M−1)/(1+5K/16)<M/4 since K≥16 and M≥2K. Hence
g>2M/3. The graph has minimum degree ≥2g−M>g/2 by intersecting
G and its translates, so it is connected.

For d=4 we have M≥32 and K=8. Write T for the set of bad sums
of two distinct good labels. As in [065](../065-slice-gap/four-flat.md),
we claim

    p+2|T| ≤ 8+g.

Choose one representation per sum. Each such slice has a derivative
representative Cₓ+Cᵧ of rank ≤2. If the affine pair image omits
zero, its at most four values can each supply at most one zero of R.
If it contains zero, rank ≤1 would give a good or empty slice, so
rank two is necessary. Four positions have pair zero. The value
σₓ+σᵧ supplies at most one further zero. Each of σₓ,σᵧ can
contribute only its ratio point, possible on at most one slice,
and only if the endpoint did not have a hole. Thus bad sums cost
at least three each in deficit before at most g−δ such contributions.
All other bad labels cost at least one. Compare with 8+δ to get
the inequality.

In particular g≥(M−9)/2. If g≥M/2, every bad label v is a sum.
Otherwise G and v+G would be disjoint, forcing them to be complements
and v∈G since 0∉G. Thus 3p≤8+g, giving g≥(3M−11)/4, hence g>2M/3
(for M=32 use integrality to get g≥22).
Connectivity follows as before. If g<M/2 then |T|≤3. Every
vertex has degree ≥g−1−|T|≥g−4>g/2 since distinct other vertices
give distinct sums. This proves connectivity in all cases.

### The last missing label

There is now just one common σ, so δ≤1. The case d=4, g<M/2
is impossible since p≥M/2 yet p≤8+δ. In all other cases every
bad label is a sum of two good ones and has a representative of
rank at most one since the image line is common. Its pair image
must omit zero, so at most two zeros of R are possible. Hence
p(K−2)≤K+1 and p≤1.

Put C₀=0. If there is a missing label v choose two good labels
summing to v and define Cᵥ by their sum. All representatives
now have image in the binary line of σ and agree with D modulo
J. Their sum on every label line is a J with image in that line,
hence zero. Thus v↦Cᵥ is linear. Uniqueness of the J parameters
gives α,β linear in the label with Dᵥ+Cᵥ=J(α,β). The global
change B↦B+α+βY with the corresponding change to A is allowed.

Modulo the line of σ the changed pair is constant on each slice,
quadratic in the label by restriction to a section, and zero on
every good label and on D. At most one label remains, impossible
for any nonzero component of degree ≤2 on j≥5 bits by minimum
weight. Thus the pair everywhere belongs to that line. The pin
gives A Boolean and B=β₀A for fixed β₀. Cancellation in
R=(1+β₀Y)A can remove at most one position. The weight of A is
even by degree and so is ≤N. This contradicts the
[Boolean exclusion](reduction.md#boolean-residuals), finishing r=1.
