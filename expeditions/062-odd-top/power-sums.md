# Scalar supports, periods and the derivative of the vanisher

Internal deductions, novelty unknown. Use [061](../061-half-support/spectrum.md)
with a,s≥2, b=s+2a+1, q=2^b, A=2^a and M=2A². Let R be Boolean,
R(0)=1, with support S of size n≤M. Suppose all positive exponents e of
its canonical polynomial satisfy

    a wt₂(e)+v₂(e) ≤ a(s+2).

Write P(X)=∏_{z∈S}(X+z). Then R has no nonzero additive period and
its support size and ordinary formal derivative satisfy

    n=M−A,   P′(X)=B,

where B is the leading coefficient of R. The second highest term of P
has degree at most n−M/2. The pin at zero is essential in the final
exclusion of weight M.

## The first gap and translation test

Booleanity permutes active positive exponents by cyclic rotation of
their b-bit strings. Indeed R²=R as functions, and doubling modulo q−1
on positive representatives is a permutation. Thus weight s+2 would
require all rotations to be odd, impossible since b>s+2. Weight s+1
allows cyclic zero gaps of length at most a. Weight s allows gaps at
most 2a.

R has at least q−M roots, so its highest exponent is at least q−M.
With the first s bits all one, the only allowed exponent is q−M+A.
In fact the weight-s candidate has a gap 2a+1, and the one remaining
bit must split 2a zeroes equally. Write B≠0 for its coefficient.
The coefficient of X^(q−M) in R(X+z)+R(X) equals B z^A, by expanding
powers via binary digits. This excludes all nonzero periods, and even
excludes translating R by any nonzero z while retaining the cap.

In particular S cannot be the symmetric difference of two codimension
s+1 flats with n=M−A. Each flat has size M/2, so their intersection
would have size A/2 and dimension a−1≥1. Any common nonzero direction
is a period. More generally any representation as a function of fewer
than b binary affine coordinates fails the period test.

## The moments used

Let J=M−A−1, and set u_h equal to the coefficient of X^(q−1−J−h)
in R divided by B. For 0≤j≤q−2 the coefficient at q−1−j is the
power sum Σ_{z∈S} z^j, with z⁰=1. This follows by expanding
Σ_{z∈S}(1+(X+z)^(q−1)) in characteristic two. Thus the sums below
index J vanish, and u_0=1. All indices J+h below are at most
2M+2A−1≤q−2 since s≥2.

The following sparse intervals suffice. In the range h>0, write
e=q−2M+w with w=M+A−h. For 0≤w<2M the initial s−1 ones leave room
for at most two ones in w. When there are two, the larger bit index
must be at least a+1 to keep the gap to those initial ones at most a.
The smaller index must be at most a.

1. For 0<h<M/2 one has u_h=0. Values w≥M were excluded by the
   leading-exponent test. In M/2+A<w<M, a second bit above A
   would be needed alongside M/2.
2. For M/2≤h≤M/2+A the only possible nonzero positions are
   M/2, M/2+A/2 and M/2+A. Indeed w=M/2 plus an offset between
   zero and A. A nonzero offset must be a bit of index at least
   a−1 to keep its gap to index 2a at most a.
3. For M−A<h<M, w is strictly between A and 2A. Its largest bit
   has index a and the two-bit condition fails.
4. For M+A<h≤M+2A, write e=q−4M+(2M−v) with 1≤v≤A. The high
   s−2 bits are followed by the 2a+2 bits of 2M−v. The latter
   have weight at least a+2>3 since v−1 has at most a ones.
   This exceeds the total allowance.

## Recovering the derivative

Expand at infinity. With U=Σ_{h≥1}u_h X^(−h), extending later terms
using their normalized power sums, one has

    P′/P = Σ_{z∈S} 1/(X+z) = B X^(−J−1)(1+U).

It follows that p=P′/B is monic of degree k=n−M+A in [0,A].
It is a square, since the formal derivative in characteristic two
has only even powers and the field is perfect. Now

    P = p X^(M−A) (1+U+U²+U³+…).

By item 1 the first correction is at index at least M/2. In particular
when k=0 this gives the claimed gap of P. Cubic and higher corrections
start at index 3M/2>M+2A. Squares start at M, and by item 2 their
only possible indices up to M+2A are M, M+A, M+2A.

By items 3 and 4, the expansion before multiplication by p has form

    X^(M−A)/(1+U) = F(X) + X^(−2A) V(X) + D X^(−3A)
                         + terms of degree below −3A,

with F a polynomial, V of degree at most A and D a scalar.
In particular the first negative degree is at most −A. If k<A,
taking the polynomial part gives P=pF. Since P is squarefree and p
a square, k=0, as desired.

If k=A, the polynomial part gives P=pF+C with C the coefficient of
X^A in V. Here C≠0 for the same squarefreeness reason. Vanishing of
the coefficients at −1 through −2A gives

    p V = C X^(2A) + D.

At degree −2A only the leading term of p times D X^(−3A) contributes
besides X^(−2A) p V. The right side is C(X+t)^(2A) for a unique t
in the field. Hence p=(X+t)^A. This root lies outside S since P is
squarefree. In particular t≠0 by the pin.

## One extra coefficient rules out k=A

The coefficient of X^(−3A) in P must vanish. Because p=X^A+t^A, it is
the sum of t^A D and the coefficient of X^(−4A) before multiplication
by p. The former is nonzero, since D=C t^(2A). The latter is the
coefficient at index h=M+3A in 1/(1+U). Each possible contribution
to this coefficient vanishes.

* The linear contribution has e=q−4M+(2M−2A). Its binary weight is
  s−2+(a+1), too large for a>2. When a=2 it has weight s+1 and
  trailing zero count a+1, also forbidden.
* The square contribution uses index M/2+3A/2 in U. There
  w=M/2−A/2 has weight a+1>2, exceeding the budget beside the
  s−1 initial ones.
* Higher powers start at 3M/2>M+3A because A≥4.

This contradiction leaves k=0 only. The last coefficient test uses
both the zero pin and the trailing-zero charge at a=2.
