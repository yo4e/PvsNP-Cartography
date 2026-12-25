# A single affine type for aperiodic 32-point cubic supports on seven bits

Let S be the support of a Boolean cubic or lower on seven bits, of
size 32 with no nonzero additive period. We derive its affine type,
the rank of restricted quadratics, and connectivity of the plane
graph by elementary arguments. The affine changes are only used
for these invariant properties.

For a Boolean quadratic Q on n bits write B for its polar form and
D for its radical. If the polar rank is r, then

    (Σₓ (−1)^Q(x))² = Σᵤ Σₓ (−1)^(B(x,u)+Q(u)+Q(0))
                     = 2^n Σ_{u∈D} (−1)^(Q(u)+Q(0)).

The last sign is a character on D, so the original sum is zero or
has absolute value 2^(n−r/2). Here r is even by splitting alternating
forms into pairs. On binary multilinear polynomials the product in
the highest possible degree is the exterior product, because repeated
coordinates drop degree.

## Every direction occurs

Suppose S misses a direction v, meaning S and S+v are disjoint.
Project along v. The derivative in that direction is a balanced
quadratic on six bits, with support the projected S. A balanced
quadratic has a radical direction of constant derivative one.
Indeed squaring its zero character sum gives the sum of derivative
signs on the radical times the size of the cube, so the signs cannot
all be positive. Adapt coordinates to this direction. The projected
support is a graph u=H(y) over five bits, with deg H≤2. The original
support is a double graph u=H(y), z=P(y). Its indicator is

    (1+u+H(y))(1+z+P(y)).

Looking at the coefficient of u shows deg P≤2. The constant
coefficient in u,z gives H₂∧P₂=0 on the quadratic parts.

The two polar forms have a nonzero common radical vector. If H₂
has rank four, write it as two disjoint pairs. Any term of P₂ using
the remaining coordinate must vanish, since wedging a one-form on
those four coordinates with the two pairs is injective. In rank two,
every term of P₂ must use one coordinate from the distinguished
pair, giving at most two linear conditions on the other three
directions. In rank zero use that an alternating form in odd dimension
is singular. A common radical direction gives constant derivatives
of H and P, hence a nonzero period of the double graph. Contradiction.

## Reduction to a marked quadric

Let t_v=|S∩(S+v)|. Their sum over nonzero v is 32·31, less than
127·8. Choose v with 0<t_v<8. Write the cubic as g(x)+zQ(x) along v.
Then Q is quadratic on six bits of weight 32−t_v, so its sign sum 2t_v lies
strictly between zero and 16. The formula forces t_v=4 and full
polar rank six. Each double fiber gives two points of intersection.
Hence exactly two points of Q=0 have g=1. Translate the first to zero and choose
a hyperbolic basis taking the second to the first unit vector.
The positive character sum of Q permits this choice as in the
[weight-28 argument](flag28.md#coordinates-and-admissible-checks). Thus

    Q = x₁x₂+x₃x₄+x₅x₆,
    g = (1+x₂)((1+x₃+x₄)(1+x₅+x₆)+x₃x₄)

is a representative. In fact the displayed g gives the required two
marks on Q=0. For x₂=0 one needs x₃x₄=x₅x₆. If both are one the
bracket vanishes. Otherwise neither pair is full, and both linear
factors are one precisely when both pairs are zero. Any difference
from the representative vanishes on Q=0, hence is Q times an affine
form by the [cubic lemma](flag28.md#the-on-flag-kernel-and-restoration-of-the-pin).
Absorb the form by an affine change of z.

## The two slices

Write t=x₁, b=x₂, y=(x₃,x₄,x₅,x₆) and q(y)=x₃x₄+x₅x₆. Directly
from the representative, the support is

- b=0, z=0, t free and y in U=⟨(1,1,1,0),(1,1,0,1)⟩,
- b=0, z=1, t free and y in W=⟨(1,0,1,1),(0,1,1,1)⟩,
- b=1, z=1, t=1+q(y) for all y.

Indeed on b=0 the value at z=0 is

    (1+x₃+x₄)(1+x₅+x₆)+x₃x₄ = (1+x₃+x₅+x₆)(1+x₄+x₅+x₆).

The value at z=1 exchanges the two pairs. Thus U is given by
x₃=x₄=x₅+x₆ and W by x₅=x₆=x₃+x₄. Their intersection is zero
and each has dimension two. On b=1 the indicator is z(t+q(y)).

## Rank of restricted quadratics

A quadratic A(x)+zB(x) vanishing on the support has B zero at the
two marks, hence B is in the span of x₂ through x₆. If B=0, then
A vanishes on Q=1, giving A₂∧Q₂=0. A coefficient of A₂ on two
indices from different pairs must vanish, by wedging with the unused
third pair. Comparing any two whole pairs then forces their two
coefficients to coincide. Thus A₂ is proportional to Q₂. The level Q=1 spans affinely, since
restriction to any hyperplane leaves polar rank at least four.
Thus A is proportional to 1+Q, and A(0)=0 gives A=0. This proves
rank at least 29−5=24. Equality follows by the slice identities

    z x₂ = x₂,
    z x_i = x_i + (1+x₂)(x₅+x₆)          for i=3,4,
    z x_i = (1+x₂)(x₃+x₄) + x₂ x_i      for i=5,6.

Each equality at b=0 is one of the defining relations for U,W or
the identity zero. At b=1 they hold since z=1. The five relations
are independent by their distinct z terms. All ranks hold also over
a binary extension field.

## Connectivity of the plane graph

Use nonzero directions as vertices, joining all three directions of
each affine plane contained in S. Any difference of two points in
the b=0 slice lies in the component of the t direction, by shifting
both points in that direction. By complementarity this covers every
direction fixing b and changing z, and those fixing both whose y
part lies in U or W.

For a direction fixing b,z with y part u outside U∪W, realize its
prescribed t part on the b=1 graph. This is possible because q is
nondegenerate. Choose a nonzero v in U orthogonal to u for the polar
form. The graph over the rectangle of directions u,v is a plane
since the mixed difference is zero. This joins the given direction
to a lift of v already covered.

For a direction changing b, choose a point in the required b=0
cylinder and another on the graph with the required y difference,
using free t in the cylinder to prescribe the t difference. Move
both points by a nonzero direction in that cylinder's y-plane,
changing t at both endpoints by the amount required on the graph.
This plane joins the given direction to a previously covered one.
Hence the graph is connected.

## Consequence for the joint support

Denote the flag by C and the original field argument by Y. The
space of words of degree at most four supported on S is orthogonal
on S to the restricted quadratics, so it has dimension at most
32−24=8. It contains C times all affine forms. These have dimension
eight since all differences occur. Thus R and YR under the odd-top
condition restrict to affine forms on S. Write R|S=u+L, with L the
restriction of a binary linear map into the field. On each plane
of directions p,q, the mixed difference of YR is zero, so

    p L(q) + q L(p) = 0.

Here p,q are field elements in the original coordinates. Therefore
L(p)/p is constant on each connected component. It is constant on
all nonzero directions, giving R=(u+vY)C. With the pin u=1 and the
full cap, the free summand argument of 062 forces C itself to obey
the cap, contrary to the even-precision Boolean obstruction.
