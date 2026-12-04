# Distance from a binary-degree bound to a full-field Reed–Solomon root

Write F = GF(2^k), N = 2^k, and RS(K) for evaluations on **all** of F
of polynomials of ordinary degree less than K. Distances count unequal
field symbols. The Boolean degree of a field-valued word is the largest
degree among its binary output coordinates. Fix an additive basis of F.
The statements below do not depend on that basis.

## A direct bound and an exact-root implication

Let v have Boolean degree at most D, with 0 ≤ D ≤ k. Every field word
has a unique univariate representative with degree at most N−1. Its
Boolean degree is the largest binary weight among exponents with nonzero
coefficients. One can see this by expanding powers into Frobenius-linear
factors, then comparing dimensions with the space of multilinear
polynomials. The zero word satisfies all the upper bounds. The
author's monograph gives this fact in Section 2.2, Proposition 6,
printed p. 63. [Carlet, *Boolean Functions for Cryptography and Coding Theory*](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=63)

The largest k-bit exponent with at most D ones is N−2^(k−D).
For any A in RS(K) with A ≠ v, the root count on A−v therefore gives

    |{z : A(z) ≠ v(z)}| ≥ min(N−K+1, 2^(k−D)).                 (1)

In particular, for K ≤ N/2 and 1 ≤ D ≤ k the lower bound is N/2^D,
with **no hypothesis on the Boolean degree of A**. For D=0, use
N−K+1. High Boolean degree of a target A is one way to ensure A ≠ v.
A noncode v also differs from every A.

At full-field cutoff K ≤ N/2, the noncodeword bound 2^(−D) is attained
for every 1 ≤ D ≤ k. Let v be the indicator of an affine flat of
codimension D, with values 0 and 1 in F, and take A=0. Its degree is D
and its support has N/2^D points. A nonzero RS(K) word has at least
N−K+1 > N/2 nonzero symbols, which excludes v from the code. This
example explains why high degree of the **satisfying** root matters
when looking for a larger universal bound.

In the fixed compiler, put ε = V(Π)/N, the sum of actual clause failure
probabilities. Under ε < τ the rounding proof gives a satisfying
A* in RS(K_A) with dist(v_A,A*) ≤ κ_A ε. Consequently, for
1 ≤ D ≤ k and K_A ≤ N/2,

    ε < min(τ, 2^(−D)/κ_A)  implies  v_A = A*.

In particular the supplied A itself restricts to a satisfying source
assignment. The analogous inequality with κ_B and K_B ≤ N/2 fixes B
as well if imposed simultaneously. This argument does not establish
honesty of every auxiliary row. A strict inequality is necessary for
the implication from (1).
[Compiler rounding](../050-uniform-recursive-degree/full-degree-bridge.md)

## When the rounded root has degree greater than D

Suppose K=2^s ≤ N/2 and write a=k−s. Every affine s-flat U⊂F is an
information set for RS(K). More precisely, every A in RS(K) has
exactly the same Boolean degree on U as on F. To verify this, let
t be the degree of A restricted to U. The powers X^e for e<K and
binary weight at most t restrict to functions of degree at most t.
These restrictions are independent over F by the ordinary root bound.
Their count is the dimension of all F-valued degree-at-most-t
functions on U, namely the number of s-bit monomials of weight at
most t. Their linear combination representing A on U is therefore
the unique ordinary-degree-below-K interpolant A and has global
Boolean degree at most t. The reverse inequality follows by affine
restriction. [Interpolation lemma, Section 4](../049-accepting-seed-degree/linearized-degree.md)

Let A have Boolean degree r>D and let E be its disagreement set with v.
The preceding equality forces E to meet **every affine s-flat**.
In any affine (s+1)-flat W, if E∩W failed to span W affinely, there
would be a hyperplane of W containing E∩W, whose parallel mate would
be an s-flat disjoint from E. Thus E∩W needs at least s+2 points.
Partition F into the 2^(a−1) translates of any (s+1)-dimensional
linear space. This gives

    |E| ≥ 2^(a−1)(s+2).                                      (2)

There is also a strict version of (1) when r>D≥2. Let T consist of
the directions h for which the additive difference ∂_h A has Boolean
degree ≤D−1. The identity
∂_(h+j)A(x)=∂_h A(x)+∂_j A(x+h) makes T a binary subspace.
In an input basis extending a basis of T, differentiation in a
coordinate from T deletes that coordinate from each ANF monomial
containing it, with distinct surviving monomials. Thus every term
of degree above D avoids all those coordinates, and r ≤ k−dim(T).
For h outside T, ∂_h A and ∂_h v are distinct. Translation preserves
the ordinary RS cutoff and the supplied difference has degree at
most D−1≥1. Applying (1) to the two differences gives at least
2N/2^D disagreements in E∪(E+h). If |E| were exactly N/2^D then
E and E+h would be disjoint for every h outside T. Every pair of
points of E would have its difference in T, so E would lie in a
single coset of size at most N/2^r < N/2^D, a contradiction. Hence

    |E| ≥ N/2^D + 1                 when r>D≥2.               (3)

For r_*(x)>D, under ε<τ the rounded word A* has Boolean degree
r≥r_* by its satisfying restriction and binary linear output
projection. Thus (2), (3) where applicable, and (1) all apply to
that same word, for any supplied tuple. With H the greatest of the
applicable integer bounds, V_D(x)/N ≥ min(τ, H/(N κ_A)).
For the fixed-rate derivative chain of Expedition 052, this still
allows D growing as an arbitrary constant times the input degree
at its sublinear test scale. The strict unit and fixed-rate
incidence bound alone do not decide the general robust converse.

## An exact half-rate family

Let k≥2, K=N/2 and D=k−2. Any A in RS(K) with Boolean degree k−1 has

    min_{deg(v)≤k−2} |{z : A(z)≠v(z)}| = k+1.               (4)

Indeed (2) gives k+1. For the upper bound, prescribe A on all
binary inputs of Hamming weight at most k−2. The evaluation matrix
on just these points, for multilinear monomials of degree at most
k−2, is triangular with diagonal one in inclusion order. It gives
a unique F-valued interpolant v at those points. Exactly k+1 points
remain. They form an affine basis (the all-ones word and its k
neighbors), and the lower bound forces an actual mismatch at every
one. An invertible affine change of input takes this omitted set
to any other affine basis, preserving the candidate degree. Conversely
any minimizing error set has k+1 points and spans F by (2), so it
is an affine basis. This characterizes **all** minimum error supports.
For each such basis the matching v is unique by the same interpolation.

The numerical worst-case radius k+1 for k simultaneous binary functions
at this order is known. Proposition 13 of Elimelech, Wei and Schwartz
proves the generalized covering radius R_t(m−2,m)=min(t,m)+1 using
the extended Hamming code parity-check matrix. Taking t=m=k gives
the vectorial symbol metric used here. Equation (4) identifies every
half-rate RS word of top Boolean degree as a target attaining that
radius and describes its minimum error supports. Novelty of this
specialization is unknown. [Elimelech, Wei and Schwartz, Proposition 13](https://www.ece.mcmaster.ca/~schwam10/publications/MSjrnl60.pdf#page=5)

A concrete A is X^(N/2−1). It has Boolean degree k−1, and its
pointwise square equals inversion on F* with value zero at zero.
Squaring the output permutes F by an invertible binary linear map,
so (4) also gives the vectorial symbol distance of this inverse map
from degree k−2. At k=3 this is distance four in eight points.
It shows directly why the strict improvement (3) needs D≥2.
Carlet, Feukoua and Sălăgean already identify this power-function
equivalence and give the inverse map's degree stability on all
hyperplanes in Corollary 37. Their Corollary 31(i) also gives the
corresponding information-flat degree stability for individual powers
with exponent below the flat size. The dimension argument above covers
an arbitrary ordinary-degree-bounded polynomial, including possible
coefficient cancellations. [Carlet, Feukoua and Sălăgean, §§3.1–3.2](https://arxiv.org/pdf/2504.03307#page=19)

Equation (4) uses half rate and near-maximum Boolean degree. It
shows that the information-set approximation upper bound can be
attained by a structured RS target in these parameters. It does
not transfer a prescribed root to all satisfying assignments of a
particular CSP without a separate forcing argument.

## Evidence and literature scope

The adjacent field control checks the attainable noncodeword floor,
the degree on every tested affine information set, and all possible
small disagreement supports for three half-rate fields. Its output
states which target and parameter pairs it exhausts. The formulas
above are written deductions. Carlet's Proposition 6 supplies the
classical univariate-degree ingredient. A targeted search for
higher-order nonlinearity of finite-field inversion returned work on
Boolean components and small orders. Those objectives need not equal
the whole-field symbol distance here. No priority claim is made for
the endpoint or the elementary consequences.
