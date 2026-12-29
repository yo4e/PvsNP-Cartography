# A quartic with ≤512 positions misses a five-flat

Assume [T(4)](orientation.md) on E and suppose every affine five-flat
meets the support. On each six-flat it then spans, so the
[k=2 argument](slices.md) gives weight ≥8. At equality all eight
values agree. We strengthen this twice before propagating the count.

## Seven dimensions

The character estimate with L=8 gives w≥21. Suppose w≤23 and
let a count the hyperplane sides of weight eight inside this
seven-flat. For 21 and 22, all other nontrivial character sums
have magnitude ≤w−18, versus w−16 for these a. Comparing the sum of
squares with w(128−w) gives respectively a≥69 and a≥15.

At w=23 translate by the binary sum of the 23 support points, so
that the sum becomes zero. Each linear form takes value one on
an even number of them. Thus nontrivial character sums z belong
to {7,−5,3,−1}. Only 7 contributes positively to (z+5)(z−3).
Since Σz≥−23 by orthogonality,

    48a ≥ 23·105 − 2·23 − 15·127 = 464.

Consequently a≥10. These are distinct directions because w>16.

All weight-eight sides have the same nonzero color α. Two such
nonparallel sides intersect in a five-flat meeting the support.
The points with values outside {0,α} therefore lie in the
intersection of the opposite halves. At least eight different
nonzero normals have rank at least four. Modulo the binary line of
α the word is thus supported on an affine space of dimension ≤3.
If nonzero, this quotient must occupy a whole three-flat B and
be constant there, by factoring out its four normal coordinates.
The original word would be αf+β1_B, with f binary and α,β binary
independent. At the level of fourth degree forms, F and its
pointwise square both belong to the ideal of X₀,X₁,X₂ where
Xᵢ denotes the linear part of Y^(2^i). Indeed the first belongs to
(X₀,X₁) and squaring its values rotates these to X₁,X₂. The
two-by-two coefficient matrix is invertible, so the top form of
1_B would belong to the same ideal. This is impossible: the
four binary normals together with X₀,X₁,X₂ are independent over E,
since no nonzero combination of the latter three vanishes on the
eight directions of B (ordinary degree ≤4). Their exterior product
is nonzero. This avoids assuming the α-component is constant on B.

Hence a seven-flat costs ≥24 or costs 22 with just one nonzero
value, by parity.

## Eight dimensions

The estimate at L=22 gives w≥51. If w≤53, every nontrivial
character not cutting off a 22-side has magnitude ≤w−48.
The number of 22-sides is therefore at least

    [w(256−w) − 255(w−48)²] / [(w−44)²−(w−48)²] > 15

in all three cases. Their common color follows from intersection
as before. Rank ≥5 of their normals would confine any other
color modulo that line to dimension ≤3, impossible at degree four
on eight bits. Thus the word is a scalar multiple of a Boolean
function f. Its degree must be four: on a 22-side binary degree
≤3 would require weight 16 or ≥24 by the
[minimum and next-weight gap](../061-half-support/twice-minimum.md).

### Why no such Boolean fourth-degree part exists

On the eight-dimensional direction space let
τ(ℓ₁,…,ℓ₄)=Σ f ℓ₁⋯ℓ₄ using any fixed origin. This alternating
form is nonzero by exact degree, with binary coefficients in
binary coordinates. The degree bound on Y³f implies
τ(X₀,X₁,·,·)=0, and Frobenius gives the same for every neighboring
pair. Here the field-valued Xᵢ act as linear forms after extension
of scalars. X₀,…,X₇ form a basis by root counting. In this basis
the only possibly nonzero entries have indices

    0246, 0247, 0257, 0357, 1357.

Write X₈=Σ lᵢ Xᵢ. We have l₀≠0 since X₁,…,X₈ are also independent.
Testing the adjacent pair 7,8 with the other pair 2,4 and then
2,5 kills 0247 and 0257. Squaring 0357 gives 1468, zero by
expanding index 8 (none of the listed quadruples contains 146).
Thus only 0246 and its square 1357 remain, both nonzero.
Testing 7,8 with 1,3 then 1,5 then 3,5 forces l₅=l₃=l₁=0.
Finally 1358, the square of 0247, gives l₇=0.

The 256 directions are roots of the monic degree-256 polynomial
Z^256+Σ lᵢ Z^(2^i). With only even indices this root set is closed
under GF(4) scalars in an algebraic closure. A nonzero direction
would then put GF(4) inside GF(2¹¹), impossible. This rules out
all three weights.

Every eight-flat therefore costs ≥54. Propagation to dimensions
nine, ten and eleven by the same character estimate gives
118, 250 and **520**, contradicting 512. This proves the claim.
