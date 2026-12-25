# Interpolation on nine blocks

This is a sufficient construction. It explains the search that
produced the witnesses in [discover.json](discover.json). It covers
a=2, b=s+5, s≥2 whenever the displayed data exist. The program
searches only b=7. All support sizes below include the pin.

## Why nine

Use E=GF(2^b), with binary subspaces W⊂H of dimensions two and six.
Let

    T(Y)=∏_{w∈W}(Y+w)=Y⁴+cY²+dY,    d≠0.

The expansion follows by grouping two pairs in W. Thus K=T(H)
is a four-space, with blocks of four elements in H over each z∈K.
Take a plane U in K through zero. The flag Q marks its preimage
inside H. This is a 4-space of binary codimension b−4=s+1.

Choose nine block indices S⊂K containing U, and functions A,B on
K supported in S. Require A(0)≠0. Put R zero off H and set

    R(Y) = (A(T(Y)) + Y B(T(Y))) / A(0)     on H.

One can remove the second summand for the spectral test if B has
degree at most two. Its pullback extended by zero has degree at
most 2+(b−6)=s+1, so the [free summand rule](../062-odd-top/geometry.md)
applies. But removing it for the support test would cost four points
per active block. Eight or fewer blocks for A are impossible by
the period obstruction. Nine blocks cost 36 before cancellation.
The four flag blocks are charged in full anyway. On each of the five
outside blocks, arranging a root of A(z)+Y B(z) saves one position.
Four such roots suffice. Five give a joint cover of size 31, the
best possible *within this ansatz with nine active A blocks*.
On a block B is constant, so it is affine there after multiplication
by Y, so it cannot erase more than one point per active block.

## A sufficient moment list for A

Use the [moment test](transport.md). At a=2 the tested indices j
are all weights zero through two, odd weight-three exponents
(meaning odd integers of weight three), indices 7+2^i for i≥3,
and 31. On K write m_j=Σ_z A(z) z^j, with 0⁰=1. It suffices that

    m₀=m₁=m₂=m₃=m₄=m₅=m₇=m₈=m₉=0.

Indeed m₀,m₁,m₂,m₄,m₈ annihilate every affine function on K.
The four linearized powers are independent over E on K by root
counting, hence span all E-valued binary linear forms there. By
binary monomial counting, orthogonality to affine functions on
four bits also means A has degree at most two. Products of degrees
two and one sum to zero, and the two dimensions are 11 and 5.

For a tested exponent set p_j(z)=Σ_{T(Y)=z} Y^j on K, summing
the four points in H. For weight at most three this is affine,
since summing over the two directions of W drops binary degree
by two. Write Y^(2^i)=uY+vY²+L(z) on T(Y)=z with L binary
linear, by iterating Y⁴=cY²+dY+z. Then

    p_{7+2^i} = u p₈ + v p₉ + L(z) p₇.

The first two sums are constant by weight. Also p₇=d(c²+z).
Thus m₂,m₃,m₅,m₉ dispose of zL(z). Finally p₃₁ is a polynomial
in z of degree at most seven with no z⁶ term. For both computations
use the logarithmic derivative of Y⁴+cY²+dY+z at infinity:

    Σ_{j≥0} p_j X^j = d X³ / (1+cX²+dX³+zX⁴).

For p₃₁ the z⁶ coefficient is d times the coefficient of X⁴ in
(1+cX²+dX³)^(−7), zero since this series is the first power
divided by the eighth power. This proves all required vanishing.

## Producing the nine values

For P(X)=∏_{z∈S}(X+z) write its first coefficients as
1,e₁,e₂,e₃. Keep e₃=0 and e₂≠0 and put

    A(z)=(z²+e₁z+e₂)/P′(z)    on S.

Skip any zero numerator. By partial fractions the expansion of
(X²+e₁X+e₂)/P(X) at infinity has coefficients m_j at X^(−1−j).
The series starts X^(−7) with remaining terms of order X^(−11)
or smaller, giving exactly the needed zeros. In particular no
zero-value test is being imposed on the unrestricted m₆.

## Choosing B and the erasures

Require S outside U to split as one point s₀ and two pairs
{i,j}, {x,y} in the three nonzero cosets modulo U. For B to
extend to degree at most two with support in S the necessary
and sufficient test on these five values is

    B(s₀) = B(i)+B(j) = B(x)+B(y).

Indeed these are the two linear checks from quotient coordinates.
Use u,v spanning U and then s₀,i as the other basis vectors.
Three remaining affine checks, for the constant and the first
two coordinates, are independent on U. Their solution leaves
one common shift on its four positions. On a block z outside U
the four possible values erasing one position are precisely
A(z)/Y for Y in that block. Choose values from the first pair
whose sum is an erasing value at the singleton. A choice erasing
one point in the other pair then determines its partner. The
stronger test asks for erasures in both members of that pair.
The remaining common shift can erase a point within U without
changing the joint cover.

## Reproduction and limits

Run these commands in the expedition directory using Python 3.11
or later. The program uses only the standard library, integer
arithmetic and no randomness.

    python3 discover.py > /tmp/discover-normal.json
    python3 -O discover.py > /tmp/discover-optimized.json
    cmp discover.json /tmp/discover-normal.json
    cmp discover.json /tmp/discover-optimized.json

Use the polynomial basis modulo X⁷+X+1, least significant bit
constant. Enumerate W up to scaling, then H as the trace kernel
with scalar parameter c (this parameter is unrelated to the
coefficient of T above). The script sorts the block labels, tries
nine-sets containing zero, then planes and ordered pairs of
erasure choices. Each output contains both the construction data
and the residual, indexed by the sorted union and zero elsewhere.
All generated candidates reaching the final construction are
checked by direct interpolation on E, including the lower spectral
constraints. No presumed witness is embedded.

| First stopping event | Orientations visited | Nine-sets tried | Interpolants kept | Plane choices | Pair tests | Inverse size | Union size |
|---|---:|---:|---:|---:|---:|---:|---:|
| Four outside erasures | 1 | 882 | 1 | 1 | 11 | 31 | 32 |
| Five outside erasures | 1 | 2,554 | 4 | 16 | 486 | 30 | 31 |
| Five erasures with inverse size ≤28 | 122 | 779,863 | 2,418 | 9,670 | 309,410 | 28 | 31 |

These are cumulative prefix counts in the archived enumeration,
including repeat incidences. The first row chooses the third point
of the remaining block and erases the least positive flag point.
Later rows try all partner erasures and maximize cancellations on U
by counting equal shifts. The second and third rows use a stronger
stopping test, not a census. Exploratory runs also varied tie
orders and block representatives. The table counts the deterministic
reproduction only. This does not establish minimum error at degree
seven or the existence of this parametrization for arbitrary b.
