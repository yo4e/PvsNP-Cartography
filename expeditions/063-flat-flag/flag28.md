# A weight-28 quadratic leaves no room for an extra error

Assume the joint setup at a=s=2, b=7. The support of a pinned Boolean
flag lies in a binary six-space V and has size 28. On V the flag Q has
degree at most two because extending by zero over one more coordinate
costs one degree. Write Y for the field argument. Assume R(0)=1, both
R and YR have binary degree at most four on the whole field, the joint
support has size at most 32, and R obeys the full spectral cap from 062.

At most four nonzero values of R lie off the flag. On the other
half-space a nonzero R of degree at most four would need at least
four such positions. At equality each nonzero binary projection is
supported on all four, so R is constant there. The same applies to
YR and their ratio cannot distinguish the four arguments. Thus R is
supported on V. Both R and YR restrict to cubics or lower on V by
factoring the defining affine indicator. Write f for the restriction.

We show that the degree conditions alone force f=(u+vY)Q, for arbitrary
field scalars u,v subject to the pin at the end. This argument allows
the locations of the inverse and flag errors to differ.

## Coordinates and admissible checks

The character sum of Q is 8. Squaring it and summing over differences
shows that its polar form has rank six. Translate to any chosen zero
of Q. It now has hyperbolic coordinates

    Q = x₁x₂ + x₃x₄ + x₅x₆.

Indeed choose a nonzero singular vector and a partner pairing to one,
adding the vector to the partner to make the latter singular if needed.
Split off the resulting hyperbolic pair. The positive character sum
halves on the orthogonal complement, so repeat. The same argument
works in smaller positive-sign complements. Subtract the constant
term of the translated Y during this calculation and write its linear
part as Y=ax₁+bx₂+cx₃+dx₄+ex₅+fx₆, with the six coefficients binary
independent. In the remainder of the coordinate calculation write F
for the restricted residual to distinguish it from the coefficient f.
Both F and YF still have degree at most three. These coordinate choices
do not assert invariance of the pin or the spectral cap.

Every check P of the form A+YB with A,B of degree at most two has
zero pairing with F over V. Each summand of the product has degree
less than six and hence zero sum. If P vanishes on Q=1 this tests only
the at most four extra points. The first checks 1+Q and Y(1+Q) give
1 and Y there.

Use indices i in {3,4}, j in {5,6}, with primes denoting partners.
Put r equal to the coefficient of x_{i'}, s equal to that of x_{j'},
T=ab+cd+ef, and C_{ijk}=(1+x_i)(1+x_j)(1+x_k). Four more checks are

    P_{ij} = a² C_{1ij} + T C_{2ij} + s² C_{2ij'} + r² C_{2i'j}
             + (1+Q)(as x_i + ar x_j + rs x₂).

They vanish on Q=1 since each C uses one index per hyperbolic pair.
Their cubic terms are those of

    Y (a x_i + r x₂)(a x_j + s x₂)/a.

This follows by expanding and dropping repeated indices, which lower
the degree on the binary cube. Hence each check has the required form.

## Four-point separation

It suffices to treat four distinct zeros of Q, padding a smaller set
with more zeros if necessary. Make the first zero the origin as above.
Write h_k for coordinate unit vector k. Up to a choice of hyperbolic
basis and permutation of the other three points, their possibilities
are

    h₁, h₃, h₁+h₃
    h₁, h₃, h₅
    h₁, h₂, h₃
    h₁, h₂, h₂+h₃
    h₁, h₂, h₁+h₂+h₃+h₄.

In the first two cases the three points are pairwise orthogonal,
spanning a totally singular two- or three-space. Complete a basis of
that space to hyperbolic pairs by choosing a partner pairing to one
with the first vector and to zero with the others, making the partner
singular, then repeating on the complement. Otherwise take a pair
with pairing one as the first hyperbolic pair. The third vector has
projection zero, one unit, or both units on that pair. Its remaining
component is nonzero, singular in the first two cases and nonsingular
in the last. A nonsingular vector w can be written as the sum of a
hyperbolic pair by choosing a singular unit u pairing to one with w
and using w+u as partner. Such u exists since singular units span the
complement.

Subtract P_{ij}(0) times the first check and a times the second check
from each of the four new rows. On Q=0 the resulting vector is

    D(x) = (P_{ij}(x)+P_{ij}(0)+aY(x))_{ij=35,36,45,46}.

It vanishes at 0 and h₁. The first two rows already separate those two
points. For any four-vector write U for the sum of the first two entries,
L for the sum of the last two. Set k=e+f and B_z=a²+T+az+z². Direct
substitution gives

    D(h₃)       = (B_f+ac, B_e+ac, c²+ac, c²+ac)
    D(h₅)       = (B_d+ae, e²+ae, B_c+ae, e²+ae)
    D(h₁+h₃)    = D(h₃) + (a²,a²,0,0)

    x                         U(D(x))/k        L(D(x))/k
    h₂                           d+k              c+k
    h₂+h₃                        d+k+a            c+k
    h₁+h₂+h₃+h₄                 d+k+a            c+k+a
    h₃                           a+k              0

The first case is independent since c²+ac is nonzero. For the second,
proportionality would require equality of the last two entries of
D(h₅) and equality of entries two and four of D(h₃). This forces
B_c=e² and B_e=c², whose sum contradicts a(c+e) ≠ 0. For the last
three cases the two rows of the table at the respective remaining
points have nonzero determinant. After division by k in the table,
these determinants are (c+k)(a+k), a(c+k) and a(c+d), respectively.
All factors are nonzero by binary independence. Thus any four columns
are independent. Orthogonality gives F=0 at all off-flag points.

## The on-flag kernel and restoration of the pin

Any cubic vanishing on Q=0 is Q times an affine form. In fact its
monomials must each use a full pair since it vanishes on all subcubes
with at most one active coordinate per pair. Write it as the sum of
the three pair products times affine forms L_i in the other two pairs.
Set two pairs i,j fully active and vary the remaining pair among
00,01,10. The sum L_i+L_j vanishes, so their coefficients on the
remaining pair agree. Subtract Q times the resulting common linear
form. The remaining constant multipliers of the pair products must
coincide by the same evaluation. This proves the assertion.

Write F=Q times an affine form with linear part l. Since YF is cubic,
the exterior product of the polar two-form with Y and l vanishes.
If Y,l were independent, the two-form would vanish modulo their span.
Removing two coordinates from a rank-six alternating matrix loses
at most four ranks. Hence l is proportional to Y. Undo the coordinate
changes. On the original field R=(u+vY)Q, and the original pin forces
u=1. The summand vYQ is free under the full cap by 062, since the
original extended Q has degree at most three. Thus Q itself would
satisfy the full cap. This contradicts the even-precision Boolean
obstruction of 062.

The separate finite check verifies the odd-top kernel and off-flag
independence over GF(128), without using these explicit checks.
