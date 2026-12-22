# A scalar construction at every odd precision

Internal derivation, novelty unknown. We use the model and lower bound in
[061](../061-half-support/spectrum.md). Let a≥2 be any integer, s≥1 an odd integer,
b=s+2a+1, E=GF(2^b), q=2^b. Set

    r=a+1,   A=2^a,   M=2^(2a+1)=2A²,   H=2M=2^(2r).

We construct a Boolean residual R with R(0)=1, support M−A, whose positive
exponents e all satisfy a wt₂(e)+v₂(e) ≤ a(s+2). The inverse from G=1+R
therefore costs at most a(s+2)−1. The same support serves the flag
R composed with the norm, of degree at most a(s+1). Both optima equal
a(s+2)−1 by 061. The improvement over the codimension-s flat is one.

The construction uses a binary 2r-space K and a quadratic Q on it. When
2r divides b, one may take the subfield and use the trace of the norm
from K to GF(2^r). The next steps build a suitable space without that
divisibility condition.

## Building K

For s≥3 we have b even and 2r<b. Write Tr for the absolute trace, and
write negative Frobenius indices modulo b in maps on E. We want a map

    L(X)=Σ_{i=1}^r [ c_i X^(2^i) + (c_i X)^(2^(b−i)) ],   c_r ≠ 0,

with binary kernel dimension 2r. Its bilinear form Tr(x L(y)) is alternating
since the two terms of each pair give the same trace on the diagonal.

Start with X²+X^(2^(b−1)). Its kernel has dimension two because squaring
reduces the kernel equation to X⁴=X, and b is even. At stage k with
kernel dimension 2k and paired terms up to i=k, choose c≠0 so that

    Tr(z/c²)=0  for every z in ker L.

Such c exists by trace duality and bijectivity of squaring, since 2k<b.
Take D(X)=X²+cX. Its image is the hyperplane Tr(z/c²)=0 by substituting
X=cw and using the image of w²+w. Its adjoint for the trace pairing is
D*(X)=X^(2^(b−1))+cX. Replace L by D* L D, using composition.

Here is the dimension check. Modulo the old radical, the form is
nondegenerate alternating. In that quotient the chosen hyperplane has
a one-dimensional orthogonal complement contained in the hyperplane.
Indeed a defining functional is pairing with a nonzero vector, which
pairs to zero with itself. Thus restriction to the hyperplane raises
the radical dimension to 2k+1. Pullback by D adds its one-dimensional
kernel, giving 2k+2.

Composition puts all indices in [−k−1,k+1], distinct modulo b since
k+1≤r. The form stays alternating. Self-adjointness pairs opposite
coefficients by the trace identity. The central coefficient must vanish
since Tr(u X²) vanishes identically only for u=0. The outer coefficient
cannot vanish, since with indices only in [−k,k], raising to 2^k gives
a polynomial of degree at most 2^(2k), too small for the enlarged
kernel. The zero map is excluded by 2k+2<b. Iteration gives the desired
L and K=ker L.

## Telescoping the paired coefficients

Raise the map L to the 2^r power, taking its ordinary linearized
representative T with exponents 2^(r±i). Its degree is H. It has H
distinct roots, exactly K. Define the ordinary polynomial

    Q(X)=Σ_{i=1}^r Σ_{j=0}^{i−1}
           c_i^(2^(r−i+j)) X^((1+2^i)·2^(r−i+j)).

The inner sum telescopes under squaring plus itself. The two surviving
powers have exponent pairs (r−i,r) and (r,r+i), so as polynomials

    Q²+Q = X^(2^r) T.

Every term of Q has two bits and its low bit index is at most r−1=a.
The least and greatest exponents are 2^r+1 and M+A, from i=r at the
two ends, both with nonzero coefficient. Thus Q restricted to K is
Boolean. The polynomial Q/X^(2^r) has degree M−A. Its product with
Q+1 is T, so it splits with distinct roots, including zero. These
roots are precisely the elements of K where Q=0. This determines the
sign of the support imbalance without an assumption about quadratic
forms of full rank.

The endpoint s=1 has 2r=b. The two outside indices would coincide as
maps, so instead set T=X^q+X, K=E and take the same displayed Q with
c_r=1 and other c_i=0. The polynomial identity still holds with this
T, recovering the known trace of norm example.

## Cost and the pin

Take R=1_K(1+Q). The indicator is a product of s−1 affine bits,
or the constant one when s=1. Its positive exponents u have weight
w≤s−1, hence u≤q−H and

    a w+v₂(u) ≤ (a−1)(s−1)+b = a(s−1)+2a+2 ≤ a(s+2).

Adding any Q exponent t keeps the sum below q, including for u=0.
If the binary addition takes p carries, counting each individual
replacement of two identical bits by the next bit, the weight is
w+2−p. Mark the lower bit of t and follow its descendant through
the carries. Its final index is at most a+p, so v₂(u+t)≤a+p.
Consequently

    a wt₂(u+t)+v₂(u+t) ≤ a(s+1−p)+a+p ≤ a(s+2).

This also bounds the terms with u=0, setting w=0. Cancellations cannot
increase the maximum. In particular the Boolean degree is at most s+1.
The pin and the exact count follow from the split factor above. Among
q−1 nonzero seeds the joint error count M−A−1 is within the permitted
M−1. This is a shared-error witness. The matching lower bound allows
separate errors under a union cap and uses complete fibers as in 061.
