# Minimal span and the permitted changes

Use the [complete-fiber model](orientation.md). Take a≥3,
s≥1, m≥2a+1, b=m+s, N=2^m, L=a(s+2). If m=2a+1 require s
even. If m≥2a+2 either parity of s is allowed. Assume for contradiction that R:E→E on
E=GF(2^b) satisfies

    R(0)=1,     |supp R|≤N,
    a wt₂(e)+v₂(e) ≤ L   for every active canonical exponent e>0.

We call this last inequality the cap. Choose such an R whose
support S has least affine span dimension. Its span H is linear
because zero belongs to S. We have h=dim H>m. Otherwise S lies inside
a linear m-space of size N, which by the [fixed-space bound](../058-weighted-norm/spectrum.md)
requires cost at least as+m−1≥L. Set r=h−m, so 1≤r≤s. All dimensions here are binary.

## Degree restriction

The cap gives degree ≤s+2 with all exponents of weight s+2 odd.
Thus P=(R,YR) has degree ≤s+2, where Y denotes the field argument.
Multiplying an odd top exponent by Y forces a carry. There is no
term at exponent 2^b−1. Conversely we use the pair-degree
condition only as a necessary condition.

Both outputs vanish off H. In adapted binary coordinates extension
by zero multiplies by one indicator for each of the b−h=s−r
extra bits. It increases each nonzero degree by exactly that many.
Hence on H,

    deg P ≤ r+2,       |S| ≤ 2^m.

A word B of degree ≤r+1 on H extends by zero to degree ≤s+1 on E.
Adding YB to R is free, by [062](../062-odd-top/geometry.md).
In fact for a term of B the successor exponent e satisfies
wt₂(e)+v₂(e)≤s+2 by carrying. The change preserves the cap and pin,
but the support budget must be checked again.

## Splitting the pair

On any affine t-flat, the products of distinct Xᵢ=Y^(2^i) for
0≤i<t form an E-basis filtered by binary degree. Their exponents
run from 0 to 2^t−1, so independence follows by root counting.
The degree counts then give the filtration. If D,YD have degree
≤j<t, every degree-j monomial in D must contain X₀, since the
others would give distinct monomials of degree j+1. Squaring
a factor reduces to a binary linear or affine form. Thus
D=A+YB with A,B of degree ≤j−1.

In particular R=A+YB on H with A,B of degree ≤r+1. The extension
of A retains the cap and the pin. One can add C to B and YC to A
whenever C,YC have degree ≤r+1 on H. This keeps R unchanged.
At r=1 these global changes include C=L₁+YL₂ for affine L₁,L₂.
We now check exactly which parts of the 064 basis we need for
every changed A on H, in the original field coordinates.

## Two coefficient tests on H

The [moment calculation](../063-flat-flag/transport.md) works
with a shifted threshold. For any word F meeting the cap,

    Σ_{y∈E} F(y)y^j = 0  if  a wt₂(j)−v₂(j+1) < a(m−2),
    0≤j≤2^b−2,  0⁰=1.

Indeed the sum is the coefficient at exponent 2^b−1−j by
point interpolation. Its weight is b−wt₂(j) and its trailing
zero count is the number of trailing ones of j.

Let r=1, h=m+1 and take F=A extended by zero. The
[064 argument](../064-erasure-curve/space.md) gives two
necessary restrictions even when m is larger. For a quadratic
pair of indices i<l with i>a, test the h-bit exponent missing
just those two bits. It has weight m−1 and at least a+1
trailing ones. Only the matching quadratic term contributes
to the moment. Any overlap loses degree, while the full product
has nonzero sum since summation annihilates lower degree and
does not annihilate every function on H. Thus the pair is absent.

For the second test use j=2^m−1, forbidden since m>2a.
In summing over H, the first nonzero power sum is at 2^h−1
and the next possible one is at least 2^(h−1) later. This follows
from the logarithmic derivative of the subspace polynomial as in
064. Equivalently, for its coefficients cᵢ at Xᵢ (monic leading
term X_h) the generating series is

    c₀ Z^(2^h−1) / (1+Σ_{i<h} cᵢ Z^(2^h−2^i)),   c₀≠0.

Adding j to the last linear exponent reaches the first nonzero
sum. Smaller linear terms and pairs missing the last index fall
short, while pairs including the last index overshoot by less than
2^(h−1). Thus the coefficient at X_{h−1} is zero. We do not claim
these two tests suffice for the cap at larger m.

## Boolean residuals

A Boolean pinned word A of weight ≤N meeting the cap is impossible.
For m=2a+1 and even s use [062](../062-odd-top/parity.md).
For m≥2a+2, its largest canonical exponent is ≥2^b−N by the root
bound. An exponent that large begins with s leading ones. As A
is Boolean, squaring rotates active positive exponents cyclically.
No exponent of weight s+2 can occur since some rotation has
positive trailing zero count, exceeding the cap. Larger weights
are excluded directly. With only the s leading ones the trailing
count m exceeds 2a. With one extra one, the other m−1 zeros fall
into two gaps and one has length ≥a+1. Rotating that gap to the
end contradicts the cap at weight s+1.

## Branches

* For r=1 use [the cubic case](small.md).
* For r≥2 the [empty-flat argument](deep-cuts.md) gives a missing
  affine flat of codimension at most three in H. Codimension one
  contradicts full span. The [two remaining cuts](cuts.md)
  contradict the moments and minimality.

No step reinterprets H as a smaller field or replaces s by r in
the weighted cap. When m=2a+1 the parity hypothesis concerns s even if r is odd.
