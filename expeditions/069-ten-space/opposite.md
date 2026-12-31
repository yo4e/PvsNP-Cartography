# Reconstruct the opposite half from pairs of points

Continue from [the balanced half](balanced.md). Use the same
nine coordinates x=(u,t) on B and B', transported by translation.
Set p(x)=t+q(u), with polar Q of rank eight. On B,

    F(x)=p(x)(a+Vx),

where a is a constant field element and V has binary rank ≥8.
On B', write F'(x) for the K-valued restriction. It has at most
256 nonzero positions. Its cubic top is the same as on B since
the two restrictions differ by a quadratic. For every nonzero λ
on K, write ℓ=λV. Then λF' has top Q∧ℓ and weight ≥128.

## Most projections select one half

Call λ good if ℓ≠0 and wt(λF')=128. For ℓ≠0 the two restrictions
along ker ℓ have degree ≤2 and the sum of their polars is Q
restricted to ker ℓ. Indeed λF' differs from pℓ by a quadratic.
The sum has rank at least six since a hyperplane restriction loses
at most two. By the [eight-bit quadratic weights](cuts.md) the
only split of 128 into two positive weights is 64+64. This would
give two rank-two polars, impossible. Thus a good λ takes value
one on F' only on a single ℓ-half. Moreover for ℓ≠0 every weight
above 128 is at least 136 by the same list.

Put k₀=dim K≥8. Every supported point contributes to exactly
2^(k₀−1) projections, so

    Σ_{λ≠0} (wt(λF')−128) ≤ 256·2^(k₀−1) − 128(2^(k₀)−1) = 128.

At most 16 nonzero-slope projections are too heavy. Including
all zero slopes, the number of bad functionals is at most

    16 + 2^(k₀−8) < 2^(k₀−3).

## Recover the offset without choosing consistent half labels

Take two supported points x,y on B' and write r=F'(x), s=F'(y).
The set of λ with λr=λs=1 is affine of size at least 2^(k₀−2).
For every good member we have λ(Vx+Vy)=0 since both points lie
on its selected half. This holds for the entire affine set: any
nonzero affine function there would be one on at least half its
points, more than the possible number of bad functionals.

The common annihilator of that affine set is the binary span of
r+s. For r=s it is zero. For r≠s extend the two independent
vectors to a basis and vary the remaining coordinates freely.
Consequently if Vx≠Vy we have Vx+Vy=r+s. When Vx=Vy compare
both points with a third supported point at a different V-value.
Such a point exists since the fibers of V have size at most two
and B' has at least 222 supported points. This gives a fixed v∈K
with

    F'(x) ∈ {0, Vx+v}   at every x.

## Recover one common quadratic

Put W(x)=F'(x)+p(x)(Vx+v). This is quadratic or lower by equality
of the cubic tops, and W(x) also belongs to {0,Vx+v}. Choose
eight functionals λᵢ on K such that zᵢ=λᵢ(Vx+v) have independent
linear parts. Complete these affine coordinates by a ninth bit.

Each λᵢW vanishes when zᵢ=0, hence equals zᵢ bᵢ for an affine
bᵢ. For i≠j, bᵢ and bⱼ agree on zᵢ=zⱼ=1. Therefore there is a
common affine b with zᵢ bᵢ=zᵢ b for all i. Explicitly, choose the
coefficient of coordinate k from any bᵢ with i≠k. Agreement on
the double-one cuts makes this independent of i. Subtract the
resulting linear form from each bᵢ. Its remainder is constant
on zᵢ=1 and those constants agree by intersection. Use that
constant in b.

The quadratic W+b(Vx+v) now vanishes if any zᵢ=1 since it is a
binary multiple of Vx+v and all eight selected components vanish.
At most two positions remain, below the minimum 128 of any nonzero
quadratic component on nine bits. Thus

    F'(x)=(p(x)+b(x))(Vx+v).

## A forbidden empty five-flat

On all of H take the Boolean quadratic P(x,j)=p(x)+j b(x), with
j=0 on B and 1 on B'. The support of F is contained in that of
P. On each half the amplitude is affine of rank at least eight,
so at most two ones of P on each side can be lost. Thus wt P≤516.
The first possible quadratic weight above 512 on ten bits is 528,
hence wt P≤512.

Every such quadratic has an affine five-flat of zeros. In the
balanced case choose a toggling radical direction as in the
[previous step](balanced.md). The other nine variables have
polar rank 2r≤8. Restrict to an isotropic subspace of dimension
9−r≥5 and solve for the toggle bit affinely. Below half weight,
completing pairs gives a split sum of r products with no remaining
linear radical term and constant zero by positive sign bias.
Set one input of each pair to zero, leaving 10−r≥5 dimensions.
The zero word is included.

That five-flat would be empty for F. This contradicts the
[ten-space hypotheses](orientation.md) and completes the exclusion.
