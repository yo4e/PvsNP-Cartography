# Every affine five-space must meet the residual

Work on the eight-space H of [064](../064-erasure-curve/space.md).
Fix a=3, s≥2, b=s+7 and E=GF(2^b). Let R be E-valued on H,
extended by zero, with R(0)=1 and weighted cost ≤3(s+2)−1.
If |supp R|≤128, then its zero set **inside H** contains no affine
five-space. This restriction does not require a flag. The result uses
the 064 cap basis, not an assumption about the shape of the support.

## Setup and allowable changes

By the basis, R=A+YB on H, with A,B quadratic or lower and A
itself capped. Here Y is the field-valued input. We can add any
C=L+YM to B, where L,M are affine binary maps into E, while adding
YC to A. Indeed YC=YL+Y²M lies in the permitted quadratic and
linear span on H. In the Frobenius basis Xᵢ(Y)=Y^(2^i), 0≤i≤7,
multiplication in these terms has a factor X₀ or X₁, with a
repeated factor producing only X₁ or X₂.

Suppose R vanishes on an affine flat D=y₀+U of dimension d≥5,
chosen of largest dimension. Necessarily d≤7 by the pin. Modify
the pair so A=B=0 on D. To see this, write Y=y₀+z with z∈U.
On D the product zB is quadratic because YB=A there. Products
of distinct factors z,z²,…,z^(2^(d−1)) are a degree-filtered
basis by univariate root counting and binary dimension. Thus
every quadratic term of B must contain z, since every missing-z
pair would contribute a distinct cubic. So B=L+YM on D, with
affine L,M there. Extend each to H and use the allowed change.

Write r=8−d and let q₁,…,qᵣ be independent affine binary equations
for D, so q labels the parallel cosets. On the coset q=v, either
quadratic A,B restricts to an affine function of z∈U. Indeed the
pure quadratic terms in U coordinates vanish on D.

## What the other cap conditions imply for A

Expand A in coordinates adapted to D, using its vanishing there.
It has the form

    Σⱼ qⱼ Lⱼ + Σ_{j<k} cⱼₖ qⱼ qₖ,

where each Lⱼ is E-valued affine. For any affine map f on H write
πf for the vector of its coefficients at X₄,…,X₇. The πqⱼ are
independent over E. Indeed, an E-linear combination of the linear
parts of qⱼ having zero high vector is a linearized polynomial
of degree at most 8 vanishing on U, which has more than 8 points.
It must be zero. The original linear parts are independent over E
by their binary rank.

The high-high quadratic coefficients vanish by 064. These
coefficients are the entries of

    Σⱼ πqⱼ ∧ πLⱼ + Σ_{j<k} cⱼₖ πqⱼ ∧ πqₖ = 0,

where a wedge records pairwise alternating minors. Repeated
indices give linear terms, hence do not appear. Complete the πqⱼ
to a basis of E⁴ and read the mixed entries. Every πLⱼ lies in
the span of the πqₖ. Subtract those combinations of qₖ from
the Lⱼ, absorbing products into the cⱼₖ and using qⱼ²=qⱼ.
Now all remaining cⱼₖ must vanish by independence of the wedges.
Thus

    A(Y) = Σⱼ qⱼ(Y) Pⱼ(Y),
    Pⱼ(Y) = pⱼ + pⱼ₀Y + pⱼ₁Y² + pⱼ₂Y⁴ + pⱼ₃Y⁸.

The coefficient of X₇ in A is zero by 064. No repeated factor
in qⱼPⱼ produces X₇: such a repeat has index at most 3. Hence

    Σⱼ pⱼ [X₇]qⱼ = 0.

Each [X₇]qⱼ is nonzero, since a nonzero binary linear form on H
has 128 zeros, impossible for a nonzero polynomial of degree ≤64.
If A vanishes identically on all but at most one of the r unit
cosets (the cosets q=eⱼ), the corresponding Pⱼ vanish by root
counting. The equation then forces all pⱼ=0, contradicting
A(0)=1. This already excludes d=7.

## Large zero slices

On a parallel coset write R(y+z)=P(z)+zM(z), with P affine and
M the linear part of B on U. For u≠0 in U, the equation
R(y+z)=R(y+z+u) has linear part uM(z)+M(u)z. Write t_λ for
the binary dimension of the subspace where M(z)=λz. Counting
ordered pairs of distinct zeros on this coset gives, for N zeros,

    N(N−1) ≤ Σ_λ (2^t_λ−1) 2^t_λ,

since the nonzero parts of these subspaces partition U.
If all t_λ≤d−2, the sum is at most

    max((4k−1)k/2, (k−1)k+12k),   k=2^(d−2).

Indeed either every dimension is ≤d−3 or the unique (d−2)-space
leaves other dimensions ≤2. This gives N≤12 at d=5 and N≤22
at d=6. At d=6 sharpen the latter to 19. If the maximum is ≤2,
the sum is ≤63·4 and N≤16. Otherwise take an eigenspace of
dimension t=3 or 4. Subtract the slope times z from M, absorbing
the resulting square into P. On each of the 2^(6−t) cosets of
that eigenspace R is affine. The linear parts there differ
pairwise by nonzero scalar multiples of the identity on the
eigenspace. Their kernels intersect pairwise only in zero. The
sum of their kernel sizes, bounding N, is ≤2^t−1+2^(6−t)≤19.

If t_λ≥d−1, subtract λz and write the remaining map as cℓ(z)
for a binary linear form ℓ≠0, allowing c=0. For c=0 the slice
is affine. For c≠0 it is affine on each half ℓ=0,1 and the two
linear ranks sum to at least d−1, since their difference has full
rank d−1 on ker ℓ. If both ranks are positive the two zero counts
sum to at most 2^(d−2)+2 (maximize the sum of the two powers
at the extreme ranks 1 and d−2). If a rank is zero, its half
is constant and the other has at most one zero.

It follows that a slice with N≥2^(d−1) has a whole affine
hyperplane of zeros, with B there equal to λY+μ. In fact when
c≠0 the whole zero half has ℓ constant. Each such nonfull
slice has at most 2^(d−1)+1 zeros. Every slice below half has
at most 12 zeros for d=5 or 19 zeros for d=6.

## Final count

No other slice is full by maximality of d: its union with D
would be an affine (d+1)-space. For d=6, no other slice with
at least half zeros would imply at most 64+3·19=121 zeros
in H. For d=5, at most one such other slice would imply at
most 32+17+6·12=121 zeros. Both contradict the required 128.
Thus there are r−1 independent nonzero labels with at least
half zeros (one label or two distinct labels, respectively).

Choose the quotient coordinates so these labels are unit vectors.
For each selected eⱼ use the allowable change
C=qⱼ(λY+μ) corresponding to that slice. These changes leave
D and the other selected unit cosets untouched. On each selected
slice B now vanishes on the zero hyperplane, so A does too.
There are at least 16 points on this hyperplane. The new A still
has the cap and vanishes on D, so the representation above applies.
The corresponding degree-at-most-eight Pⱼ must vanish identically.
At most one Pⱼ remains, which we already showed contradicts the
pin. This completes the exclusion.
