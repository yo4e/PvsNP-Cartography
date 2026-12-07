# Using different spacings for successive reciprocal masks

**Claim.** Let F have size 2^r and let s tend to infinity with s=o(r).
There is a distribution of pairs (U,P), with U field-valued and P
Boolean-valued, of maximum Boolean degree at most
$(\sqrt{2}+o(1))\sqrt{rs}$. For each nonzero x the pair is (1/x,0)
with probability exactly 1−2^(-s), and otherwise (0,1). It is always
(0,1) at zero. The bound holds for all sufficiently large r, with no
divisibility condition. What improves over the homogeneous schedule of
054 is the leading constant in this upper estimate. The construction
does not give little-o of sqrt(rs).

## Charge a costly mask late in its own term

For any 2≤w<r choose the exponent E whose ones occur at positions
floor(jr/w) for 0≤j<w. Its largest cyclic spacing is a=ceil(r/w).
For a uniform independent field constant c put g(x)=Tr(c x^E) and
u(x)=g(x)/x away from zero, with u(0)=0. The trace expansion consists
of cyclic rotations of E (a repeated rotation may cancel). Every
participating positive exponent is at least three. Subtracting one
from such an exponent reduces its weight by one and adds at most a−1
trailing ones. Thus deg g≤w and deg u≤w+a−2, by the Frobenius-linear
power bound. At any nonzero x the trace is an unbiased bit as c varies.
These are the single-mask estimates of [054](../054-raw-lift/canonical-root.md).

Choose weights w_1,...,w_s independently of the input, and apply the
construction with independent uniform coefficients. Let S_i denote the
sum of the first i weights, S_0=0. Take the first successful mask:

    U = sum_i u_i product_(j<i) (1+g_j),
    P = product_i (1+g_i).

At every nonzero x, these masks fail together with probability 2^(-s).
At zero all u_i and g_i vanish. For fixed coefficients,

    deg P ≤ S_s,
    deg U ≤ D = max_(i≤s) [ S_i + ceil(r/w_i) − 2 ].               (1)

Because w_i<r, D also bounds S_s. This statement concerns a pair of
polynomials, including its value at zero. It is not an estimate obtained
by counting individual bit errors after a draw.

For i=1,...,s set j=s−i+1 and take w_i=ceil(sqrt(r/(2j))). These
weights are in the required range eventually. The sum estimate
sum_(l=j)^s l^(-1/2) ≤ j^(-1/2)+2(sqrt(s)−sqrt(j)) yields

    S_i ≤ s + sqrt(r/2)/sqrt(j) + sqrt(2r)(sqrt(s)−sqrt(j)),
    ceil(r/w_i) ≤ sqrt(2rj)+1.

Hence D≤sqrt(2rs)+sqrt(r/2)+s+1, proving the stated constant. A common
weight w has certificate sw+ceil(r/w)−2 ≥ 2sqrt(rs)−2, with an
integer choice attaining (2+o(1))sqrt(rs). Both comparisons use the
same first-success analysis. Each trace term has a polynomial-size
description in r,s, and the weights can be computed before drawing
coefficients. Randomness is fixed once per set of shared physical words.
Since the probability statement is pointwise, it also applies to the
nonuniform addresses that occur in 055. The O(log k) segment factor
and the affine substitution/Boolean gate factors of 055 are separate.

## Sharp constant for the prefix certificate

For any schedule with (1), (D+2−S_i)w_i≥r for each i. Sum the
inequalities and use the exact identity
2 sum_i S_i w_i = S_s²+sum_i w_i². Completing a square gives

    (D+2)² ≥ 2rs + sum_i w_i² + (D+2−S_s)².

The leading sqrt(2) cannot be lowered by choosing different w_i in
(1). Polynomial cancellations, other Boolean masks and other estimators
do not have to obey this certificate. Even when (1) exceeds r, the
actual degree never exceeds r.

One can optimize (1) over integers for named parameters. Fix a trial D.
At each step choose the smallest legal w with w+ceil(r/w)≤D+2−S_(i−1).
If any schedule succeeds, induction shows this choice keeps the prefix
sum no larger than the successful schedule's sum, so it succeeds too.
A bisection on D finds the minimum certificate. The [checker](check_construction.py)
also compares this algorithm to exhaustive small schedules. At r=4096,
s=64, the minimum is 753, while the best equal-weight certificate is
1022. These two numbers are upper bounds on polynomial degree.
[Source data](construction-results.json)

## Attack on concentrating all failures in a low-dimensional flat

For I(0)=0, I(x)=1/x otherwise, if an affine flat L does not contain
zero, the field sum of I over L is nonzero. Indeed its vanisher is a
translated linearized polynomial with a nonzero constant derivative;
its logarithmic derivative gives sum_(x in L) 1/x = Z'_L(0)/Z_L(0).
Equivalently the restriction of I has degree dim L, because the XOR
of all outputs is the top multilinear coefficient on that cube. This
nonvanishing fact already occurs in the inverse sum-freedom literature.
[Carlet, *On the vector subspaces ... over which the multiplicative inverse function sums to zero*](https://opencryptology.org/2024/1007/versions/20240828T100106Z.pdf)

Suppose all failures of any reciprocal approximation lie in a proper
**linear** subspace W. A hyperplane containing W has a parallel coset
disjoint from W and from zero. On this coset the approximation equals
I, so its degree is at least r−1. Orienting a codimension-s failure
flat through zero cannot produce a low-degree/high-density construction.
For the exact-or-zero approximation equal to zero on W and to I
elsewhere, the exact degree (r≥2) is r if sum_(x in W) I(x) is nonzero,
and r−1 otherwise. The XOR over all of F of I is zero because I permutes
F. Deleting the values on W therefore gives the stated top coefficient.
For example W={0} preserves exact inverse degree r−1, whereas at
W={0,a} for a≠0 the degree is r. A large miss penalty here depends on
the geometry of the misses; cardinality alone does not imply it.

The executable exhausts coefficient tuples over GF(16) and GF(32) for
a two-stage mixed-weight example, checks their field-output ANF degrees
and exact pointwise failure counts, and tests the flat-complement
dichotomy on every proper binary subspace through dimension five.
The asymptotic estimate follows from (1) and the sum argument, not an
extrapolation of these checks. The [054 antecedent comparison](../054-raw-lift/barrier-audit.md)
documents the relation of the single spaced-exponent mask to Nawaz,
Gong and Gupta. Priority of the schedule optimization is unassessed.

## An infinite family near degree r−2

For a contrasting regime let n=2^r−1 and let H be the multiplicative
subgroup of odd order L, where 1<L<n and L divides n. Erase the reciprocal
on H while retaining it on F* outside H. Put t=n/L. The polynomial
sum_(j=0)^(t−1) X^(jL) is 1 on H and zero on F* outside H, by the finite
geometric sum and oddness of t. The success bit and the supplied word
on all of F are therefore

    g = sum_(j=1)^(t−1) X^(jL),    U = sum_(j=1)^(t−1) X^(jL−1).

The exponents of U are positive and below n, hence these expressions
also give the required values zero at X=0. On complementing the r bits
of each exponent jL−1, the result is (t−j)L+1. The exact Boolean degree
from the canonical exponent weights is

    deg U = r − min_(1≤j<t) wt(jL+1).

In particular degree at most r−2 is equivalent to 2 having multiplicative
order r modulo L. A weight-one exponent in the minimum would be
2^i≡1 (mod L) for some 1≤i<r, and conversely any such i supplies one.

For every a≥2 take L=3^a and r=2·3^(a−1). The multiplicative order is
r. To see this directly, 2²=1+3. Whenever 2^d=1+3^j c with j≥1 and
3 not dividing c, cubing gives 2^(3d)=1+3^(j+1)c' with 3 not dividing
c'. This uses the binomial expansion; the other terms are multiples of
3^(j+2). Starting from order two modulo 3, the order at the next power
of 3 is a multiple of the previous order, divides three times it, and
does not equal it by that valuation. This proves the order claim by
induction. Moreover 2^(r/2) is −1 modulo 3^a: its square is one, its
value is not one, and the two factors of X²−1 cannot both be divisible
by 3. Thus 2^(r/2)+2 has weight two and is congruent to 1 modulo L.
It lies strictly between 1 and n here, so the displayed degree is
**exactly r−2**.

This gives 3r/2 nonzero misses. A uniformly random nonzero scalar
lambda turns lambda U(lambda x) into a shared degree-(r−2) word with
pointwise miss probability (3r/2)/(2^r−1). It is within a factor less
than 3/2 of the universal r+1 lower bound at this endpoint.
[Lower bound allowing arbitrary wrong symbols](unrestricted.md)
The construction requires no prime-distribution conjecture. The
checker tests the order and weight-two witness for a=2 through 10,
scans all exponents at a=2,3, and tests the full field-valued table
at a=2. It does not enumerate 2^r inputs at the large parameters.
