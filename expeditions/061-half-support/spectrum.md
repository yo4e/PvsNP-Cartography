# The first degree above minimum and a sharp range for flat optimality

These internal deductions combine [058](../058-weighted-norm/spectrum.md),
[060](../060-spectral-support/theory.md) and a
[twice-minimum support lemma](twice-minimum.md). Novelty remains unknown.

## Model and conclusions

Let a,b ≥ 2 be integers, E = GF(2^b) inside F = GF(2^(ab)), q = 2^b,
N the norm from F onto E, and G a function from E to F with G(0)=0.
Use U(0)=0 and U(x)=G(N(x))/x for x nonzero. For precision 1 ≤ s < b set

    m = b−s,    d = s+1,    L = as+m−1 = (a−1)s+b−1.

We allow at most a 2^(−s) fraction of nonzero seeds to fail G(y)=1.
Equivalently the residual R=1+G has support S of size at most 2^m,
including zero. Indeed the number of failures on E* is an integer at
most floor((q−1)/2^s)=2^m−1. These conventions guarantee a success.
The binary spans of the values of R and G then coincide because R(0)=1
and G takes the value one. Denote their dimension by r.

For a joint pair a Boolean flag is pinned to one at zero and should be
zero on nonzero addresses. Charge the union of both error sets, with a
common upper bound on their two Boolean degrees. The following hold.

1. If the Boolean degree of G is at most s+1 and r ≥ 2, then the Boolean
   degree of U is at least L. Thus an improvement below L in this range
   of seed degrees must already be Boolean (rank one and 1 in the image).
2. Without any restriction on seed degree or rank, D ≥ min(L, a(s+2)−1).
   The exact minimum
   degree, for the inverse alone and for a joint pair, is **L whenever
   m ≤ 2a**. The previous sufficient ranges from 058 were m ≤ a and
   m ≤ a+1 respectively.
3. At s=1 the exact minimum for seeds of Boolean degree at most two is

       min(a+b−2, 2a+ceil(b/2)−2).

   This holds for both objectives. It is also the unrestricted minimum
   at b=2a+2. There it equals 3a−1, one below L. Thus extending the
   uniform range in item 2 to m=2a+1 would be false for every a ≥ 2.

The unrestricted degree lower bounds extend to initially nonsymmetric
words with a charged **complete** norm-fiber cover by 058 averaging.
Statements about seed degree and r refer to the resulting seed. No
claim about the unaveraged word's rank or an arbitrary partial-fiber
error count is needed.

## Inherited facts and the easy ranks

For the canonical polynomial of G with positive exponents 1 through q−1,
the exact degree of U is

    D = C_a(G) = max over active e of [a wt₂(e) + v₂(e) − 1].

The largest binary weight is the Boolean seed degree. For any linear
codimension-s space W containing S, the vanisher argument of 058 gives
D ≥ L. Equality is available by taking R to be the indicator of W,
with flag R composed with N of degree as ≤ L. If the seed has degree
at most s, minimum-weight rigidity already forces precisely this shape.
The pin turns the affine support into a linear space.

Take the binary component code C of R, formed by composing with all
binary linear functionals on its output span. Evaluation is injective
on that dual space, and the union of supports is S. If G has degree at
most d, this is an r-dimensional subcode of RM(d,b) supported on at
most twice the ambient code’s minimum distance 2^(b−d).

For r=2, the support lemma supplies a scalar flat component of codimension
d. If the functional λ exposes the flat A, evaluating at zero gives
λ(1)=1_A(0), hence λG=1_A+1_A(0). Its positive coefficients are those
of the flat indicator. By the flat cost and rank-sensitive projection
bound in 060, its cost satisfies (a−1)d+b−1 ≤ D+1. Hence

    D ≥ (a−1)d+b−2 = L+a−2 ≥ L.

Here the functional exposing the flat need not fix one. Its degree alone
is used. For r ≥ 3 the support lemma gives a containing codimension-s
flat or one of two exceptional three-dimensional codes. The former again
gives D ≥ L. The latter need a field calculation. An arbitrary affine
change of input coordinates need not preserve the weighted degree.

## Why the two exceptions cannot lower the degree

For either exception, take the affine coordinate forms furnished by
the support lemma **on the original field**. They have independent
linear parts. Express R in the corresponding binary basis of its output.
With K the product of d−2 common affine coordinates, the two possibilities
are

    K (α xy + β xz + γ yz),      K (α xy + β zw + γ xz),

where α, β, γ are binary-linearly independent elements of F. In fact
the three basis functions are a basis of C, so the dual coordinate
vectors in the output span provide such amplitudes.

Write each linear part as Tr_(E/2)(λ_i Y). Its coefficients on powers
Y^(2^j) are λ_i^(2^j). The λ_i are binary independent by trace duality.
Write v_j for the row of these entries, listing the K coordinates first.
Over F any n consecutive rows on n independent columns have rank n.
A nontrivial relation on the rows would give a nonzero linearized
polynomial of degree at most 2^(n−1) vanishing on the 2^n-element span
of the Frobenius-shifted column labels.

The coefficient of Y raised to a sum of d distinct powers of two is
the value on the corresponding d rows of the alternating d-form

    Ω = κ ∧ B,

where κ is the coordinate volume form on the d−2 common coordinates
(the scalar 1 if d=2) and B is the alternating two-form given by the
displayed sum of pairs on the remaining coordinates. For example xy
gives x∧y on the coordinate space. This follows by expanding products.
Choosing d distinct positions gives a determinant, since signs disappear
in characteristic two. Terms with fewer positions and terms with a
repeated position cannot contribute. A repeated power carries to the
next bit, wrapping 2^b to 1 in the exponent, reducing the number of
summands. Continuing gives fewer than d distinct bits. This also shows
why the affine offsets and the constant in G=1+R have no effect here.

In both cases b ≥ d+1. Take the last d+1 rows, with indices b−d−1
through b−1, and let H be their span. For the triangle they span the
entire (d+1)-space. As Ω is nonzero some d of those rows give nonzero
value. For the cross they span a (d+1)-space inside a (d+2)-space.
Projection onto the common d−2 coordinates is onto by the same row-rank
argument. Its kernel in H has dimension three and lies entirely on the
last four coordinates. There B is nondegenerate, with determinant
α²β². A three-space in that four-space cannot be totally isotropic
because it would have to fit in its one-dimensional orthogonal space.
Take a pair in the kernel with nonzero B value and complete it with
lifts of a basis of the common coordinates. On these d vectors Ω is
nonzero. Multilinearity gives a nonzero value on d of the original rows.

Consequently an active exponent of weight d has trailing-zero count
at least b−d−1. In both exceptions,

    D ≥ ad+b−d−2 = L+a−2 ≥ L.

This proves item 1 for arbitrarily many terms, including arbitrary
field-valued coefficients and dependencies. Only the degree of the
represented function and the support constraint entered the reduction.

## Scalar leading exponent and the unrestricted range

If r=1, G takes values in {0,1}. Since 1+G is nonzero and has at least
q−2^m roots, its leading exponent e has its first s bits set. A weight-s
leading exponent is exactly q−2^m and costs L. If its weight is d=s+1,
the s initial ones leave at most two nonempty cyclic zero gaps holding
m−1 zeros. Booleanity closes its active exponents under all rotations
by squaring, so there is a cost at least

    a(s+1) + ceil((m−1)/2) − 1 = L + a − ceil(m/2).

This includes the all-ones endpoint. Finally every seed of Boolean degree
at least s+2, whatever its rank, costs at least a(s+2)−1 = L+2a−m.
Thus for m ≤ 2a every case costs at least L, and the flat pair attains
L. More generally the three branches yield the unrestricted lower bound

    D ≥ min(L, L+a−ceil(m/2), L+2a−m).

When m ≤ 2a, the middle term is at least L. When m ≥ 2a+1 it exceeds
or equals the final term, since floor(m/2) ≥ a. We obtain the simpler
unrestricted bound

    D ≥ min(L, a(s+2)−1) = as + min(m, 2a) − 1.

This raises the 058 inverse-only floor by min(m,2a)−min(m,a).
The same lower bound applies to any joint cap. At a=v, b=v³, s=v²,
v≥3, it gives v³+2v−1 in place of v³+v−1. The leading order is unchanged.
For s=b exactness is forced and the respective degrees are ab−1 and ab,
outside the joint formula here.

## Sharp scalar control at half error

At s=1 and degree at most two the first two branches give precisely
the lower bound in item 3. The trace of a nonzero linear form gives
the first cost a+b−2. To attain the other cost when it improves this,
write h=floor(b/2).

* For b=2h use the known trace of the norm to GF(2^h) from 060. Its
  success count is 2^(2h−1)+2^(h−1) and cost 2a+h−2. This is a change
  of norm split.
* For b=2h+1 use Tr_(E/2)(Y^(2^h+1)). The power map permutes E. A
  common divisor of 2^h+1 and 2^(2h+1)−1 would make 2^(2h) and 2^(2h+1)
  both congruent to 1, forcing that divisor to be one. Hence the trace
  succeeds on exactly 2^(b−1) nonzero seeds. The b rotations of the
  pair at distance h are distinct, with longest zero gap h, giving
  cost 2a+h−1. The degree-two trace is a classical monomial trace,
  and the count uses only the permutation and the balanced trace.

In the odd case exactly half the whole cube suffices since zero is
excluded from the error denominator and is never a success. The flags
1+G(N(x)) have degree 2a for these quadratic seeds. This fits whenever
the quadratic cost strictly improves on the linear one (b ≥ 2a+2).
In a tie take the linear construction, whose flag degree a always fits.
For b=2 the quadratic alone has an extra flag degree, irrelevant to
the minimum.

At b=2a+2 any seed of degree at least three already costs 3a−1.
The quadratic formula attains that number, so the degree restriction
can be removed here. In particular a=2,b=5 requires degree five at half
error, in agreement with 059 without using its exhaustive search.
Its stronger count of exactly 14 successes at cap four still needs
additional information. At a=2,b=6 the optimum is again five, now
strictly below the flat cost six.

## Scope of the change

For 1 ≤ s < b, the unrestricted optimum is now fixed throughout
b−s ≤ 2a. Just outside, a scalar gain exists at s=1. This is a sharp
uniform sufficient range, with no assertion that every larger split
permits a gain. An improvement using a genuinely nonscalar seed must
have degree at least s+2. At a=v, b=v³, s=v² the new range includes
v=2 but excludes v≥3. No improved full verifier or general circuit
bound follows. The next precision question can focus on scalar degree
s+1 and unrestricted degree s+2 at b−s=2a+1, s≥2.
