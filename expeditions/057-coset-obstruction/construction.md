# A norm construction with exponentially many cosets

Status is a written internal deduction, with novelty unknown. The family
below provides a reciprocal and a consistent Boolean zero flag of exact
joint degree O(k^(3/4)) at nonzero-input miss probability below 2^(−sqrt(k))
on an infinite sequence of dimensions. Its miss set is a union of
exponentially many cosets of a large multiplicative subgroup. The number
of those cosets has a short description. This makes the support restriction
in the small-coset obstruction explicit.

## Lift a mask through a finite-field norm

Let k=a b with integers a≥2 and b≥2. Embed E=GF(2^b) in F=GF(2^k), and
put M=(2^k−1)/(2^b−1). The norm N(x)=x^M maps F* onto E*, with fibers the
cosets of H=ker N, all of size M. This follows by writing x as a power of
a generator of the cyclic group F*. At zero set N(0)=0.

For a Boolean mask g:E→{0,1} satisfying g(0)=0, write its canonical
univariate expansion as g(Y)=sum_(e=1)^(2^b−1) c_e Y^e. The zero mask
g≡0 gives U≡0 and P≡1 separately; the degree maxima below concern
g≠0. Supply

    U(x) = sum_(c_e≠0) c_e x^(M e−1),
    P(x) = 1+g(N(x)).

All exponents of U are positive and strictly below 2^k−1 because a≥2.
Thus U(0)=0 and P(0)=1. At nonzero x these are the pair
(g(N(x))/x, 1+g(N(x))). The pair agrees jointly with (1/x,0) exactly
when g(N(x))=1. Different e give different exponents, so cancellation
between the terms cannot reduce their maximum binary weight. The
binary expansion of M e consists of a copies of the b-bit expansion of
e. If w(e) is its weight and z(e) its number of trailing zero bits,

    deg U = max_(c_e≠0) [a w(e)+z(e)−1],
    deg P = a max_(c_e≠0) w(e).                                  (1)

The binary-degree/univariate-weight identity is the standard one used
in 049–056. For e=2^b−1 the first expression gives k−1 and the second
k. These formulas include that endpoint. [Carlet, Proposition 6](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=63)

A general seed approximation V can also be lifted as
x^(M−1)V(N(x)). Its correct-versus-incorrect status on F* is exactly
that of V on the associated element of E*. Each seed exponent j maps
to M(j+1)−1, reducing the one possible exponent beyond the canonical
range modulo 2^k−1. This preserves the seed's average success fraction.
It does not automatically preserve its degree.

## Exact degree for a subspace mask

Choose 1≤s<b and let W be any binary linear subspace of E of codimension
s. Set g=1+1_W, the indicator of E outside W. The inverse is erased
on T=N^(−1)(W\{0}), with the stated value at zero. Its zero flag is one
on T and at zero. There are exactly

    t = 2^(b−s)−1 cosets of H in T,
    |T|/(2^k−1) = (2^(b−s)−1)/(2^b−1) < 2^(−s).                 (2)

For **every orientation** of W, the exact degrees of the two supplied
words are

    deg U = (a−1)s+b−1,       deg P = a s.                        (3)

In particular the degree of their pair is (a−1)s+b−1, since s<b.

To prove the upper bound, choose independent beta_1,...,beta_s in E
so that W is cut out by Tr_(E/2)(beta_i y)=0. The success mask is
1+product_i(1+Tr_(E/2)(beta_i y)), so deg g=s. Every nonzero exponent
e in its expansion has w(e)≤s and z(e)≤b−w(e). Formula (1) gives

a w(e)+z(e)−1 ≤ (a−1)s+b−1.

For equality, the coefficient of e_0=2^s−1 in g is the Moore determinant
with entries beta_i^(2^j), 1≤i≤s, 0≤j<s. Expanding the product of the
s traces shows this coefficient directly. A repeated chosen power of
two causes a binary carry and decreases weight, so it cannot contribute
to a canonical exponent of weight s. Lower-order products have fewer
than s bits as well. In characteristic two the determinant signs are
all positive. Its value is nonzero. A vanishing determinant would give
a nonzero linearized polynomial of degree at most 2^(s−1) vanishing on
the entire 2^s-element span of the independent beta_i, contradicting
the root bound.

Since g²=g, nonzero coefficients recur at all cyclic rotations of their
b-bit exponents. Consequently e_top=2^(b−s)(2^s−1) has a nonzero
coefficient. It has s ones and b−s trailing zeros. Formula (1) at this
one exponent gives the lower bound matching (3). Its mask counterpart
also certifies degree a s for P. This proof shows why a different
orientation of the small field's failure space cannot lower (3).

## An explicit family at square-root precision

For every integer u≥2 take

    k=u^4,     a=u,     b=u^3,     s=u^2.

Then the pair has pointwise precision after scaling as described below,
with the exact degree and coset count

    D=2u^3−u^2−1,
    t=2^(u^3−u^2)−1,
    miss fraction=(2^(u^3−u^2)−1)/(2^(u^3)−1)<2^(−u^2).

Here s=sqrt(k), D/k tends to zero, and log2(t+1)=Theta(k^(3/4)). For
example the parameter formula at u=4 gives k=256, s=16, D=111 and
2^48−1 cosets. These are exact symbolic parameters, without enumeration
of the field or the cosets at that size.

Fix W once, choose a uniformly random lambda in F*, and supply the
pair (lambda U(lambda x), P(lambda x)). At every nonzero fixed x,
lambda x is uniform on F*, so its joint miss probability equals (2).
Both degrees stay as in (3). The sample is chosen once for the shared
word, including all its output coordinates. This is compatible with
charging individual public reads in 055.

For fixed k,s the exact degree in this family is

    D = k s/b+b−s−1 ≥ 2 sqrt(k s)−s−1.                           (4)

The displayed infinite family attains equality in this estimate, because
b²=k s. Thus this norm construction has a precise limit. At s=o(k) its
best degree has leading constant 2. The varying-spacing construction in
056 supplies the smaller leading upper constant sqrt(2). The present
family establishes a concrete boundary for support-based obstructions.
[056 reciprocal construction](../056-reciprocal-density/construction.md)

## Compact description and the effect of towers

The failure space W is specified by its s independent trace coefficients,
which need polynomially many bits. The subfield E can be found as the
kernel of the binary-linear map x↦x^(2^b)+x in a supplied representation
of F. Independent beta_i can then be selected by binary elimination.
The norm takes polynomially many field operations.

One need not expand g into exponentially many monomials to evaluate U.
Let g_i(x)=Tr_(E/2)(beta_i N(x)) and set

    u_i(x)=sum_(j=0)^(b−1) beta_i^(2^j) x^(M 2^j−1).

The exponents are positive, and u_i=g_i/x at every nonzero x, with value
zero at zero. The first-success expression
sum_i u_i product_(j<i)(1+g_j) is exactly U. Together with
P=product_i(1+g_i), this gives a polynomial-size arithmetic description.
The exact degree calculation (3) accounts for cancellations between
terms in this expression. A dense list of all Boolean coefficients may
still take exponential space. The computation specifying the supplied
rows introduces no new verifier circuit or public clauses.

For nested subfields E⊂K⊂F, composing two lifts of a fixed seed V
collapses to the direct lift. If M_1 and M_2 are the two norm exponents,
then M_1 M_2 is the exponent for N_(F/E), and

    x^(M_1−1) [N_(F/K)(x)^(M_2−1) V(N_(K/E)(N_(F/K)(x)))]
       = x^(M_1 M_2−1) V(N_(F/E)(x)).

This equality holds at zero as well. Repeating the norm lift does not
supply an additional degree improvement for a fixed seed mask. Introducing
a different construction at an intermediate field would require its
own analysis.

## Attacks and finite evidence

Two boundary conditions affect the exact pair. At s=b the success mask
is one on E*, so U is the exact inverse of degree k−1 while P is the
point mass at zero of degree k. At a=1, dividing a possible Y term in
g by Y loses the prescribed zero value. Correcting that value can raise
the degree to b, as the 056 flat-complement calculation shows. The
assumption a≥2 prevents this wrap at the origin. Also the trace defining
W is the subfield trace. When a is even, the absolute trace of F vanishes
on E and would fail to define the intended s constraints.

The [replay](check_lift.py) tests every subspace orientation in the named
small subfields and all input field values, directly compares the ANF
degrees, verifies norm-fiber sizes, recovers the small mask's canonical
coefficients by a multiplicative Fourier sum, and checks the compact
first-success expression. Larger parameter entries check symbolic counts
only. An a=1 control exposes the missing-zero-patch problem, and an
s=b control exposes the flag-degree endpoint. The theorem is the argument
above. [Saved finite scope](lift-results.json)

This argument uses classical norm, trace, Moore-matrix and exponent-weight
identities. The targeted comparison to 054–056 and external literature
has not established priority for the combined exact-degree statement or
its role as a many-coset example. It remains novelty unknown.
