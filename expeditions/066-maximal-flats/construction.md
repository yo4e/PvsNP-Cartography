# A quadratic on the roots of an alternating map

For a≥3, s≥1, m≥2a+2 put b=m+s, E=GF(2^b), ε=b mod 2 and

    t=⌈(m+1+ε)/2⌉,       p=2t−ε ∈ {m+1,m+2}.

We construct a Boolean residual and the same Boolean flag, with
at most 2^m positions including the pin. Both costs are bounded by

    U = max( a(s−1)+m, a(s+1)+t−2 ).

When s=1 the first term can be omitted. We extend the
[paired polynomial construction of 062](../062-odd-top/scalar.md)
to odd b as well. The new point is to count zeros over the ground
field even when the polynomial has more roots geometrically.

## The quadratic and its domain

We first find a binary p-space K in E and a Boolean quadratic on
K with value zero at zero and at most half its values zero. In each
case the quadratic is the restriction of an E-valued expression Q
whose monomials have two set bits, the lower at index ≤t−1.

**Case b=2t−1.** Here K=E. Put Q(X)=Tr(X^(1+2^(t−1))) with absolute
trace. Translation by 1 toggles Q, since the two linear terms have
equal trace and Tr(1)=1. Its monomials are rotations of a two-bit
mask with circular separations t−1,t. Both bits cannot lie in the
last t−1 positions. Thus the claimed bound on the lower bit holds.

**Case b≥2t.** We seek coefficients c₁,…,cₜ in E with cₜ≠0 for which

    T(X)=Σ_{i=1}^t [ cᵢ^(2^t) X^(2^(t+i)) + cᵢ^(2^(t−i)) X^(2^(t−i)) ]

has 2^p roots in E. At b=2t take cₜ=1 and all others zero, so
T=X^(2^b)+X. For b>2t construct a linear operator

    L(X)=Σ_{i=1}^t [ cᵢ X^(2^i) + (cᵢX)^(2^(b−i)) ].

Then T(x)=L(x)^(2^t) on E. The form Tr(xL(y)) is alternating.
Begin at width one with c₁=1. Its kernel has dimension 2−ε,
since squaring the equation gives x⁴=x. Given width k with kernel
dimension 2k−ε, choose c≠0 with Tr(z/c²)=0 on that kernel. Such
a c exists by trace duality. The image of D(x)=x²+cx is precisely
this hyperplane, and D has one-dimensional kernel. Replace L by
D*LD with D*(x)=x^(2^(b−1))+cx the trace adjoint.

On the quotient by the old radical the hyperplane has a one-dimensional
orthogonal complement contained in it by alternation. Restriction
therefore adds one radical dimension and pullback by D adds another.
The new map has indices between −k−1 and k+1, distinct modulo b.
Self-adjointness pairs opposite coefficients. Alternation kills the
central coefficient since Tr(ax²) cannot vanish identically at a≠0.
The outer pair is nonzero. Otherwise raising to the 2^k power would
give a polynomial of degree at most 2^(2k) with more roots than that,
yet the kernel dimension 2k+2−ε is below b. This completes the
iteration, including odd b where the final kernel dimension is 2t−1.

Write K for the roots of T in E. As an ordinary polynomial T has
degree 2^(2t) and nonzero constant derivative. Its full root space
V in an algebraic closure has dimension 2t. Put

    Q(X)=Σ_{i=1}^t Σ_{j=0}^{i−1}
           cᵢ^(2^(t−i+j)) X^((1+2^i)·2^(t−i+j)).

Squaring and adding cancels all terms except the two ends in each
inner sum. Thus Q²+Q=X^(2^t)T as polynomials, and Q is Boolean
on V. Its low bit indices are ≤t−1. The least exponent is 2^t+1
and the greatest is 2^(2t−1)+2^(t−1), each attained once. The identity

    (Q / X^(2^t)) (Q+1) = T

shows that exactly 2^(2t−1)−2^(t−1) points of V have Q=0,
including zero. Its sign sum on V is −2^t. The binary polar form
B of Q on V is nondegenerate. Indeed squaring the sign sum and
summing first over differences gives 2^(2t) times the sum of
the signs on the radical. There Q is linear, so this latter sum
can be one only for a trivial radical.

For even b, V=K. For odd b, K has codimension one in V.
The 2^b-power Frobenius fixes K pointwise, preserves Q on V and
acts trivially on V/K. On the other coset it is translation by
a single nonzero u∈K. For every x in that coset this gives

    B(u,x) = Q(x+u)+Q(x)+Q(u) = Q(u).

Thus B(u,K)=0. Nondegeneracy forces Q(u)=1. Translation by u
therefore toggles Q on K. This proves the required balance over E.

## Restrict and lift

For p=m+1 take H=K. For p=m+2 take a linear hyperplane H of K
with at most 2^m zeros of Q. To see existence let n=|K| and let
Z≤n/2 count its zeros. A uniform hyperplane through zero contains
on average

    1+(Z−1)(n/2−1)/(n−1) < n/4+1

zeros. Integrality suffices. In either case H has dimension m+1,
hence codimension s−1 in E. Use R=1_H(1+Q), G=1+R and flag R.
Its weight is at most 2^m and its binary degree ≤s+1. The flag
lift costs at most a(s+1).

Every positive exponent of the indicator with weight w≤s−1
costs at most (a−1)w+b−1≤a(s−1)+m. This term is absent for
s=1. For a product with a quadratic monomial, start with those
w bits (possibly none) and the two bits of that monomial. In
reducing a positive exponent modulo 2^b−1, merge equal bits,
wrapping the last position to zero. Each carry decreases the
number of bits by one, so the final weight is w+2−c after c
carries. The total never reaches b. Following the lower quadratic
bit through its descendants gives a final set bit of index at most
t−1+c, also when it wraps. Therefore the cost is at most

    a(w+2−c)+t−1+c−1 ≤ a(s+1)+t−2.

This computation bounds each term before any cancellation. The
off-H values of Q need not be Boolean. [Direct finite controls](next-checks.md)
test the second split.

## Consequences

* At m=2a+2, t=a+2 and U=a(s+2) for every s.
* At m=2a+3 and odd s, b is even and t=a+2. Again U=a(s+2)
  since a≥3.
* At m=2a+3 and even s the upper bound is a(s+2)+1. The
  [lower argument](reduction.md) gives a(s+2), leaving one degree.
* At every m≥2a+2 the displayed upper bound is strictly below
  the flat cost as+m−1. Indeed t≤m−a and a≥3. We claim no
  optimality from this comparison alone.
