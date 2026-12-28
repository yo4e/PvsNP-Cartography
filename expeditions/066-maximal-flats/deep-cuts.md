# An empty coset at depth at most three

Let m≥7, r≥2, h=m+r. Work on a binary affine h-flat H inside a
field E of characteristic two. Write Y for its actual field argument.
Suppose R is E-valued, S=supp R is nonempty, and

    P=(R,YR) has binary degree ≤r+2 on H,    |S|≤2^m.

Then some affine flat of **codimension at most three** in H misses S.
This statement uses neither the pin nor any further weighted moments.
All dimensions and spans are over the binary field. In particular,
P takes distinct nonzero values at distinct points of S because the
ratio of its coordinates recovers Y.

## Why an empty coset must appear

Suppose every affine flat of codimension m−3 meets S. Then on each
flat of codimension m−4, its intersection with S has full affine
span. The dimension here is r+4≥6 and the degree of P is at most
r+2. Hence all sums of P against affine tests vanish by degree.
On w supported positions the affine tests have rank r+5. They are
orthogonal to the binary component rows of P, of rank at least
⌈log₂(w+1)⌉ by distinctness. Thus w≥11. Indeed already w≥7 by
spanning, then w≥10 by rank and hence w≥11.

For a flat of dimension n and weight w with every half of weight
≥L, each nonconstant binary character sums over the support to at
most w−2L in absolute value. Orthogonality implies

    w(2^n−w)/(2^n−1) ≤ (w−2L)².

For fixed w≥1 the left side increases with n, so use the smallest
dimension possible. The table gives the difference of the left and
right sides after multiplying by 2^n−1 at this smallest dimension.
Positivity at both ends suffices by concavity.

| Minimum n | L | Excluded weights | Endpoint differences |
|---:|---:|---:|---:|
| 7 | 11 | 22–26 | 2332, 620 |
| 8 | 27 | 54–60 | 10908, 2580 |
| 9 | 61 | 122–128 | 47580, 30756 |

So flats of codimension m−7 have weight ≥129. Partition H into
2^(m−7) such flats, contradicting the budget. Consequently some
empty flat has codimension at most m−3.

## Slice moments at the first empty codimension

Let j be the least codimension of an empty flat. We will rule out
4≤j≤m−3. The next two sections, through the proof that there is no
line of good labels, hold also for any j≥2, k≥2 and r≥2 with
h=k+1+r+j and deg P≤r+2. They use neither the numerical budget
nor m≥7. Use binary coordinates (v,z) adapted to its direction U,
so v has j bits and z runs over U. Label zero is empty. Define

    k=m−j−1≥2,    K=2^(k+1),    dim U=k+1+r.

All nonzero labels have nonempty support, since two empty parallel
flats would make a larger empty flat. Moreover on any four labels
0,i,j′,i+j′ with distinct nonzero i,j′, the support must span their
entire preimage. Otherwise a complementary hyperplane there would
be empty, of codimension j−1 in H.

On each label the restriction Pᵥ has degree ≤r+1, since every term
of degree r+2 in z alone vanishes at the empty label. Its coefficients
of degree r+1 in z are linear in v. The sum against any test of
degree <k on U vanishes on every slice. For binary linear forms on
U the alternating k-linear moment

    Tᵥ(ℓ₁,…,ℓₖ) = Σ_{z∈U} Pᵥ(z) ℓ₁(z)⋯ℓₖ(z)

depends linearly on v. Indeed only terms of degree r+1 in Pᵥ can
contribute. Repeated arguments collapse by Boolean squaring.
Every value of Tᵥ lies in the binary span of the slice columns.

By the [small-support gap](../065-slice-gap/gap.md), each nonempty
slice has weight ≥K−1. Call a label good when its weight is at
most K. Its support spans a (k+1)-flat of direction Vᵥ⊆U, with
R=cᵥ+dᵥY on that flat and zero elsewhere in the slice. Indeed the
flat may have at most one hole. Here (cᵥ,dᵥ)≠(0,0). On the flat
P is affine with injective linear part

    Jᵥ(u)=(dᵥu,cᵥu+dᵥu²),    u∈Vᵥ.

For k≥3 each non-good nonzero label has weight at least 5K/4.
For k=2 the corresponding lower bound is nine.

## No line consists of good labels

For good v the moment depends only on the restrictions of the
linear forms to Vᵥ. In a basis e₁,…,e_{k+1} of Vᵥ its formula is

    Tᵥ(ℓ₁,…,ℓₖ) = Σₛ Jᵥ(eₛ) det(ℓₐ(e_b))_{1≤a≤k, b≠s}.

This extracts the coefficient of the full product of the k+1 bits
on the flat. Constant shifts cannot contribute, and signs in the
determinant are immaterial in characteristic two. By injectivity
of Jᵥ, the moment is nonzero exactly when the k restrictions are
independent. In particular Tᵥ(ℓ,⋅,…) vanishes identically exactly
when ℓ annihilates Vᵥ. Otherwise the forms f for which
Tᵥ(ℓ,f,⋅,…) vanishes identically are precisely those annihilating
Vᵥ∩ker ℓ. Indeed a linearly independent pair of restrictions
extends to k independent restrictions. This argument includes k=2.

Take two good labels x,y with z′=x+y≠0. Suppose first the
weight of z′ is less than 2(K−1). If T_{z′}(ℓ,⋅,…) vanishes, the
two halves given by ℓ separately have zero sums against every test
of degree <k. To see this multiply that test by ℓ or 1+ℓ and use
the lower moments and the displayed vanishing. Thus P_{z′} times
either half indicator has degree ≤dim U−k on U. Here we use the
elementary duality of binary degree: the annihilator of degree <k
contains degree ≤dim U−k by summation, and dimensions agree by
binomial symmetry, component by component. By the gap each nonempty
part has weight ≥K−1. Hence ℓ is constant on this support.

It follows that Vₓ+Vᵧ=U. Otherwise a nonzero ℓ on U vanishing on
both makes T_{z′}(ℓ,⋅,…)=0 by linearity. Each of the three supports
then lies in a translate of ker ℓ. Together their affine span has
dimension at most dim U−1+2, contradicting full span over the four
labels. In consequence

    dim(Vₓ∩Vᵧ) = 2(k+1)−dim U = k+1−r ≤ k−1.

In fact the support on z′ must span its whole slice. Otherwise some
nonzero ℓ is constant on it, so T_{z′}(ℓ,⋅,…)=0 by lower moments.
Then Tₓ(ℓ,⋅,…)=Tᵧ(ℓ,⋅,…), and both are nonzero because Vₓ+Vᵧ=U.
The description of their vanishing arguments forces
Vₓ∩ker ℓ=Vᵧ∩ker ℓ, a k-space. This contradicts the intersection
bound. Thus z′ cannot be good. If its weight is at least 2(K−1),
it already cannot be good by size.

## The count when k≥3

Return to j≥4. Write n=2^j and g for the number of good labels. Since no three
good labels sum to zero, g≤n/2. Indeed translating the good set
by one of its members gives a disjoint set. Thus the total is ≥

    (K−1)g + (5K/4)(n−1−g) ≥ nK + n(K−4)/8 − 5K/4.

The last two terms sum to at least 3K/4−8>0 since n≥16 and
K≥16. This contradicts nK=2^m.

## The endpoint k=2

Here K=8. A sum z′ of two good labels must have weight ≥10.
Indeed below 14 we just proved full span on a slice of dimension
≥5. The six or more independent affine tests together with the
rank bound on distinct nonzero columns give weight ≥10.

If one summand, say x, has weight seven, then the sum has weight
at least eleven. Again only weights below 14 require attention.
Now dim(Vₓ∩Vᵧ)≤1. The span of the T_{z′} values contains both
Jₓ(Vₓ) and Jᵧ(Vᵧ). Take a basis adapted to the two three-spaces
by joining bases with at most one common basis vector. Any two
distinct dual coordinate forms from the first triple give the
remaining Jₓ basis value with zero contribution from the second
triple. Interchange the triples to recover the other image.

Since x has a hole, dₓ≠0. The two image spaces intersect in
dimension at most one. For dᵧ=0 this follows from first coordinates.
Otherwise any common first coordinate a satisfies

    (cₓ/dₓ)a+a²/dₓ = (cᵧ/dᵧ)a+a²/dᵧ.

This allows at most two values unless the pairs (c,d) coincide.
In that case use the common injective map and the intersection
bound on Vₓ,Vᵧ. Thus the column rank is at least five, giving
the asserted weight with the six or more affine tests.

Let p be the number of weight-seven labels. The initial count is
≥9(n−1)−g−p. For g=0 this exceeds 8n. For g>0 and p=0, add the
g−1 extra points forced by sums with one fixed good label. These
sums have distinct non-good labels. The total is ≥9n−10. If p>0,
fix a weight-seven label instead and add 2(g−1), obtaining
≥9n−11+g−p. In every case the total exceeds 8n since n≥16.
This last contradiction finishes the reduction.

## Finite controls

[deep_checks.py](deep_checks.py) uses the standard library. Run
it with python3 -B and compare stdout with [deep_checks.json](deep_checks.json).
The script verifies the cycle of X in the field defined by
X⁹+X⁴+1 and tests three actual affine pairs on translates of each
of five coordinate flats, k=2,…,6. These include full and punctured
supports. It takes coordinate moments by summation and tests the
kernel in the second argument for every nonzero first form on V,
using all coordinate completions. In a separate check all 32,768
nonzero-label subsets at j=4 are tested for sum-freeness. Including
all hole choices on surviving sets gives minimum charged counts
133 at K=8 and 260 at K=16 under the stated inequalities.
The three propagation ranges are checked by integer arithmetic.
None of these controls supplies the unrestricted quantifiers.
