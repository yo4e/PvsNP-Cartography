# Existence of a five-erasure pair over every large binary field

This argument counts places on a smooth projective curve. No
equidistribution assumption about the finite searches is used.
For the external results see the [source notes](source-audit.md).

## A bound from spaces of functions

Use [the sextic tower](sextic.md), with K₀=F₂(x,a) and
M=K₀(W₁,W₂). The full constant field is F₂ in each field. Use
their smooth projective models over F₂. They are geometrically
integral, and the genus is unchanged by extending the constants.

For a nonconstant function f let (f)∞ denote its effective pole
divisor, of degree equal to the degree of the field over F₂(f).
For a divisor D, L(D) consists of zero and the functions whose
divisor plus D is effective. By Riemann–Roch, for deg D > 2g−2,

    dim L(D) = deg D + 1 − g.

Here and below, dimensions of function spaces are over F₂.

Let X=(x)∞ and A=(a)∞ on K₀. The primitive relation for (x,a)
has bidegree (m,6) with m≤21 by [the parameter bounds](five.md).
It depends on x since a cannot be an algebraic constant, by the
constant-field and sextic-degree checks. By Gauss's lemma in the
two variables, deg X=6 and deg A=m. For n sufficiently large, the
monomials xⁱaʲ with 0≤i,j≤n give a subspace of L(n(X+A)) of dimension

    (n+1)² − (n+1−m)(n+1−6).

Indeed all polynomial relations are multiples of the primitive
irreducible one and the degrees in each variable add. Comparing
with n(m+6)+1−g(K₀) gives g(K₀)≤5(m−1)≤100. This same reasoning
for any two generators with primitive bidegree (m,l) gives the
bound (m−1)(l−1).

Now D=2X+A has degree at most 33. Its pullback D′ to M has degree
6 deg D≤198. The polynomials c,d have poles bounded by 2D and 3D.
Each Wⱼ has poles bounded by D′. At any worse pole, the cube in
Wⱼ³+cWⱼ+d would have strictly smaller valuation than both other
terms. The six products W₁ⁱW₂ʲ for 0≤i<3, 0≤j<2 form a basis over
K₀ by the tower degrees. Their products with the pullbacks of
L((n−i−j)D) therefore give a direct sum in L(nD′). The sum of i+j
over the six indices is 9. For all sufficiently large n,

    6n deg D + 1 − g(M) ≥ (6n−9) deg D + 6 − 6g(K₀),
    g(M) ≤ 9 deg D + 6g(K₀) − 5 ≤ 892.

This computation allows ramification. It uses neither a smooth plane
equation nor any discriminant formula for a wild extension.

## Removing exceptional points

The inputs 1,x,x+1,u,z,w to T have poles bounded by D′. Thus
each label and every binary sum of labels has poles bounded by
4D′. Discard the support of D′, the zeros of d, and the zeros of
all 15 nonempty binary sums of p,k,σ,h. These are nonzero functions
by the lifted x=12, a=21 specialization. Equal zero and pole degrees
bound the discarded geometric points, with repetitions allowed, by

    (1+3+15·4) deg D′ ≤ 12,672.

Every remaining rational point over a field of size Q gives finite
values for the generators, a nonzero d and four independent labels.
The factorization of L into three linear factors specializes and the
roots stay distinct since d≠0. The equation e=0 specializes too.
Even a place over a singular affine image causes no problem.

Hasse–Weil on the smooth model now gives at least

    Q + 1 − 1784 √Q − 12,672

remaining rational points. For Q≥2²², √Q≥2048, so this is at
least 2048·264+1−12,672=528,001. A positive count is enough.
Use the [explicit small fields](finite.md) for 7≤b≤21. The
additional rows through 33 are overlap checks. This gives
[the construction](five.md) for all b≥7.
