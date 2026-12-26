# A stronger obstruction inside a (2a+2)-space

Let a≥3, s≥2 and b=s+2a+1. Fix any binary (2a+2)-space H⊂E
and any a-space W⊂H. Let T be the monic polynomial with roots W
and K=T(H), of dimension n=a+2. Write k=2^a, so |K|=4k.
Assume R is supported in H, pinned to one at zero and meets the
cap a(s+2)−1. On each block T(Y)=z interpolate R as an ordinary
polynomial in Y of degree below k. Write A(z) for the constant
coefficient. Then

    t=|supp A| ≥ 5k/2.

In particular the inverse budget 2^(2a+1)=2k² forces some block
to have degree at least ⌈k/5⌉. This rules out A(T(Y))+Y B(T(Y))
for completely arbitrary functions A,B on K. A larger common
block direction space in H is excluded for affine-in-Y rules too,
by refining the blocks. Smaller directions or nonlinear corrections
remain possible.

## The projection to constant coefficients preserves the cap

Use the [monomial basis](space.md) on H. Write Xⱼ(Y)=Y^(2^j).
Modulo T(Y)+z,

    Xⱼ(Y) = Lⱼ(z) + Σ_{i<a} cⱼᵢ Xᵢ(Y)

with Lⱼ binary linear, Lⱼ=0 for j<a and Lₐ(z)=z. This follows by
squaring and replacing Xₐ by z plus lower powers. In particular
Lⱼ(T(Y)) is Xⱼ plus a combination of Xᵢ with i<a for j≥a.
The constant coefficient in this reduction of 1 is 1.

For a product Xᵢ Xⱼ the constant coefficient is Lᵢ Lⱼ plus a
scalar multiple of z. Indeed among products of two lower powers
only the square of Xₐ₋₁ reaches k. Since i≤a in the basis, the
first term is zero or zLⱼ. Every cubic in the basis has an extra
factor Y. Upon expansion the only exponents reaching k are k+1
from the two largest lower powers, since
1+2^(a−1)+2^(a−2)<k for a≥3. Reduction of Y^(k+1) yields a
multiple of Y plus positive powers of degree at most k/2+1<k.
Thus no cubic contributes a constant coefficient.

Consequently A is of the form L(z)+zM(z) with L affine and M
binary linear into E. More precisely the linear summands of L
come from z and Lⱼ with j≤2a, since the last linear index is
absent from the basis. Pulling back A under T gives only permitted
terms: T is a combination of Xᵢ for i≤a, each Lⱼ(T) in the linear
part has largest index ≤2a, and in T·Lⱼ(T) one index is ≤a.
A repeated index there gives Xᵢ₊₁ with i+1≤a+1≤2a. Thus
A*=A(T(Y)) on H, zero outside, still meets the cap. It is
pinned since the zero block contains the origin. Its binary degree
is at most s+1 by the quadratic restriction and codimension s−1.

## How many labels are possible?

Let t be the support size of A. If t≤2^(n−1), then A* alone
meets the budget, pin and cost with degree ≤s+1. By
[061](../061-half-support/spectrum.md) it must be Boolean. But
such an improving Boolean residual has no nonzero period by
[062](../062-odd-top/geometry.md). To recall the reason, root
counting forces a positive exponent at least 2^b−2^(2a+1).
That endpoint violates the cap. Above it, the first s high bits
are set and only one additional bit can occur. Its position j
must satisfy j≤a and 2a−j≤a by the two cyclic gaps, since
Boolean coefficients rotate under squaring. Hence j=a alone.
Translation by u≠0 creates a nonzero coefficient at the forbidden
endpoint, from this unique high term. This contradicts the W-period.

Hence t>2k. To prove the bound, suppose t<5k/2. The number D
of zeros of A would satisfy 3k/2 < D < 2k.

## Many collisions force a single binary direction

For each slope λ∈E let d_λ be the binary dimension of the
subspace where M(u)=λu. The nonzero parts partition K∖{0}.
For fixed u≠0, the equation ΔᵤA(z)=0 has linear part
uM(z)+zM(u), so at most 2^d_λ solutions for λ=M(u)/u.
Counting ordered distinct pairs of zeros gives

    D(D−1) ≤ Σ_λ (2^d_λ−1) 2^d_λ.

Recall k=2^(n−2)≥8. If all dimensions are at most n−3, the sum
is at most (4k−1)k/2. If the maximum is n−2, that space is
unique since n≥5 and every other dimension is at most two.
Then the sum is at most (k−1)k+12k. Both are strictly smaller
than (3k/2+1)(3k/2) for k≥8, a contradiction.

Thus M+λ·id has binary rank at most one for some λ. The term
λz² is linear, and the remaining product z(M+λ·id)(z) restricts
to an affine function on each half of a hyperplane partition.
For rank zero use any partition. The number of zeros of A is a
sum of two counts, each zero or a power of two. Every integer
strictly between 3k/2 and 2k has at least three set bits. This
proves t≥5k/2. If N is the maximum ordinary degree on a block,
each nonzero constant coefficient forces at least k−N nonzeros.
Thus (5k/2)(k−N)≤2k² is necessary for the budget, giving N≥k/5.

At n=4 the dimension and collision estimates no longer suffice. The [successful case](five.md) is
exactly on this side of the cutoff.
