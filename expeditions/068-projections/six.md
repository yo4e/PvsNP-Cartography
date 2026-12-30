# A six-flat costs at least twenty

Let E=GF(2¹¹). On an affine six-flat let F and Y³F have binary
degrees at most three and four respectively, where Y is the actual
point of E. Suppose every affine five-flat contains a point of
supp F. Then the weight is at least twenty.

If no four-flat is empty, each half has support spanning that
five-flat and weight ≥8 by [067](../067-two-factors/slices.md).
The elementary character bound w(64−w)≤63(w−16)² excludes 16…19.

Otherwise label the four parallel four-flats by two bits, with the
empty one at label 0. Write U for their common direction. All three
other slices are nonempty, and the support spans the six-flat. They
satisfy T(2). The two moments A and B in [067](../067-two-factors/short.md)
sum to zero across the three labels, since their defining products
have degree at most five on the six-flat. Use common coordinates u
on U from an affine splitting, always retaining the actual Y for
the cube. The classification and contraction rules there work also on
four bits. A short slice of weight ≤7 has one of these types.

* A three-flat with affine amplitude σ(Y)=a+bY+cY², losing one or
  two positions. Call it a half.
* A scalar six spanning four dimensions.
* Two planes with disjoint complementary directions, of weight seven.

Every slice costs at least six. To contradict the bound the weights
must be 6,6,6 or 6,6,7. In particular there is at most one two-plane
slice.

## Contractions

At the nonzero normal ℓ of a half, A(ℓ) and B(ℓ) of that half vanish.
Thus the other two slices have matching contractions. A nonzero
rank-one match is impossible. As in [067](../067-two-factors/short.md),
each such contraction admits a cut side consisting of an equal-value
pair. Equality of A gives its amplitude and difference d. Equality
of B gives the actual pair by the two-to-one law for t³+(t+d)³,
contradicting disjoint slices. A scalar six has rank one for every
nonzero ℓ, so it cannot coexist with any half.

Two halves and a two-plane slice are also impossible. Their two
normals are distinct, since otherwise the third A would have a
nonzero annihilator. Each match therefore has rank two. Put W equal
to the intersection of the two half directions. For each normal the
matching direction image of the two-plane contraction is W, since
the half contraction uses precisely the plane cut from the other half.
Writing U=P⊕Q for the two plane directions, this image is
(P∩ker ℓ) ⊕ (Q∩ker ℓ), with both terms lines. Thus the two normals
have identical nonzero restrictions on P and on Q. They would be equal.

## Scalar sixes

The map β on the binary exterior square of U, taking u∧v to uv(u+v),
has kernel of dimension at most one. Indeed no nonzero decomposable
is killed. If two independent bivectors p,q were killed, then p,q,p+q
all have Pfaffian one in a binary basis. Thus p+ωq has Pfaffian
1+ω+ω²=0 over GF(4) for ω of order three. This gives a nonzero
decomposable in the extended kernel, impossible as well. To see
this, extend scalars inside GF(2²²). The binary basis of E remains
independent over GF(4) because ω is not in E. The extended β is
(u,v) ↦ u τ(v)+v τ(u), with τ the 2¹² power, which squares E and
fixes GF(4). Its fixed field has four elements since gcd(12,22)=2.
Hence a vanishing pair would be dependent over GF(4).

For a scalar six, its binary second moment bivector is nonzero since
the indicator is not affine. It belongs to ker β by the zero cube and
affine sums. Thus all scalar sixes have the same nonsingular binary
second moment J. If two occur, the third A must be a scalar multiple
of J. It cannot vanish (the third slice would be affine, weight ≥8)
and cannot come from two planes (binary image rank two). So all three
are scalar sixes with amplitudes αᵢ satisfying Σ αᵢ=0.

Their supports are translates of a fixed six-set S within U. Indeed
equal second moments give equal quadratic tops by complementary
monomials. The common polar form of their indicators is nonsingular
because the complementary-pair matrix preserves the four-dimensional
Pfaffian. Translations therefore account for all linear terms and
the weight excludes complementation. Write the actual sets as S+δᵢ
in E. The δᵢ are distinct. In B one can evaluate the linear test on
S without its translation since the full cube sum vanishes. Expanding
the translated cube and summing B over the labels gives

    (Σ αᵢδᵢ) J(X₁,·) + (Σ αᵢδᵢ²) J(X₀,·) = 0,

where X₀(u)=u and X₁(u)=u². Constant shifts drop out by the affine
moments. The two rows are independent by nonsingularity and the
ordinary root bound. Both coefficients vanish, contradicting the
Vandermonde determinant on the three δᵢ together with Σ αᵢ=0.

## Three halves

Use the [067 decomposition](../067-two-factors/ten.md) locally.
Write F=A₀+YB₀+Y²C₀ with quadratic or lower entries zero on
the empty four-flat. Only T(3) and that vanishing are needed to
obtain these entries. On each parallel slice their linear parts
depend linearly on the label. Correcting the triple on a half gives
the representative σᵢ ℓᵢ, with σᵢ its coefficient triple and ℓᵢ
its normal, as in the five-flat argument there. The correction is

    J(u)=(bu+(c+α)u²+γu⁴, αu+βu², βu+γu²).

Consequently the sum of the three representatives is such a J,
of rank at most three. If J=0 the three nonzero simple tensors
have a common factor. A common normal contradicts full span in
six dimensions, while a common coefficient triple supplies at most
two roots in all slices together. At least five would be needed.

Otherwise J has rank exactly three. A nonzero second or third
component has at most two roots, as does a nonzero first component
when both others vanish. Let w generate the binary kernel.
Substitution gives β=γw, α=γw², b=cw. Put D(u)=u²+wu. Then

    J(u)=D(u)(c+γD(u), γw, γ).

The three normals are independent by rank. Choose aᵢ∈U dual to them.
Then σᵢ=J(aᵢ). The amplitudes are nonzero constants when γ=0.
Otherwise a root in slice i requires D(Y+aᵢ)=c/γ. All solutions to
this last equation in Y+aᵢ lie in one coset of the line of w, so
all roots across the three slices lie in a single coset of U. This
again contradicts the required holes. The cases exhaust both small
weight patterns.
