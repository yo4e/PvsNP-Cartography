# Separating the odd top condition from the full cost

Internal derivations and a failed sufficient test. Novelty unknown.
Use the notation of [061](../061-half-support/spectrum.md), with
`m=2a+1, b=s+m, d=s+2` and `a,s ≥ 2`. Work over E after the
E-linear retraction of 058. This document uses binary degree on E and
canonical exponents between 0 and 2^b−1.

## The free summand

For a seed residual R of degree at most d the following are equivalent.

1. Every active weight-d exponent is odd.
2. The function YR has degree at most d.
3. R = A + YB for E-valued A,B of degree at most d−1.

An even weight-d exponent acquires an extra bit when multiplied by Y.
Distinct positive exponents remain distinct under this shift modulo
2^b−1. The exponent 2^b−1 is absent since d<b. An odd exponent
acquires a carry, so its weight cannot rise. This proves the equivalence
of the first two tests. To get the third, move each odd top term to YB,
subtracting one from its exponent. Conversely, YB can only make weight
d by adding a new lowest bit.

In fact every YB above meets the entire cap C = ad−1 on its positive
exponents. If the new exponent e is even, its predecessor has weight
`wt(e)−1+v₂(e)`, so `wt(e)+v₂(e) ≤ d`. An odd e has weight at most d.
Consequently R meets the cap if and only if A does. The pin is A(0)=1.
On the complement of the charged set S one only knows A(Y)=YB(Y).
Demanding that A and B vanish there separately needs justification.

In the special case R=(1+cY)H with H Boolean of degree ≤d−1 and
H(0)=1, erasing the factor preserves the cap. At most one point can
reappear in the support of H. Since H has degree less than b, its
weight is even by truth-table parity, so |supp R| ≤ 2^m implies
|supp H| ≤ 2^m. This whole ansatz offers no improvement over the
scalar optimum.

## Periods split the summands and force expansion

Write q=2^b and N=2^m. Suppose R is pinned to one and meets the
full cap ad−1. For every nonzero u in E set

    ΔᵤR(Y) = R(Y+u)+R(Y),
    Bᵤ = ΔᵤR/u,           Aᵤ = R + Y Bᵤ.

Both functions have period u. Clearly Bᵤ has degree at most d−1.
For Aᵤ, use any decomposition R=A+YB from above. Expanding gives

    Aᵤ = A + (Y/u) ΔᵤA + (Y²/u + Y) ΔᵤB.

Both differences have degree at most d−2, and Y² is binary linear.
Thus Aᵤ has degree at most d−1. It is pinned to one and inherits
the full cap by the free summand observation.

In fact |supp Aᵤ| ≥ N+2. Otherwise periodicity, which pairs points,
would give |supp Aᵤ| ≤ N. By [061](../061-half-support/spectrum.md)
any such improving residual of degree ≤s+1 is Boolean. But no
Boolean improving residual can have a nonzero additive period, by
the [translation argument](finite-scalar.md#countercheck-on-the-pin).
For clarity, its leading exponent must be q−N+2^a by root counting
and the two cyclic gaps. Translation by u puts a nonzero coefficient
at the forbidden exponent q−N, contradicting invariance.

Let S contain the support of R. Both Aᵤ and Bᵤ are supported on
S ∪ (S+u), so every improving residual requires

    2|S| − |S ∩ (S+u)| ≥ N+2        for every u ≠ 0.

In particular no periodic charged cover of size ≤N suffices, even
for the inverse alone. Every charged set of size N must lose at
least two of its own points under every nonzero translation.

A count over all u gives an additional restriction on the actual
weight t of R. For v ∈ E put nᵥ = #{y ∈ E* : R(y)/y=v}. The pair
{0,u} contributes two points to supp Aᵤ. For the other pairs,
u Aᵤ(y)=(y+u)R(y)+yR(y+u) is nonzero exactly for unequal slopes.
Every ordered pair of distinct nonzero arguments occurs for one u.
Therefore

    (q−1)(N+2) ≤ ∑_{u≠0} |supp Aᵤ|
                 = 2(q−1) + (q−1)² − ∑ᵥ nᵥ²
                 ≤ (2q−1)t − t²,

where n₀=q−t and ∑_{v≠0} nᵥ² ≥ t−1. For a=s=2 this gives t≥19,
since 18·237=4266 is below 127·34=4318. This is a necessary
condition. It does not decide the remaining aperiodic cases.

## A nonflat counterexample to using only the odd top condition

Use independent binary coordinates k₁,…,k_{s−1},x,y,z,w on E and put

    K = product of (1+kᵢ),
    H = K ((1+x)(1+y) + zw).

The weight on the last four displayed coordinates is 6 out of 16.
The six points include 0000, 0001, 0010, 0111 and 1011, which span
the four-space. The support of H therefore has size 3·2^(m−2) and
spans the full K=1 slice of dimension m+1. Choose c nonzero with
1/c outside the support of H. Then (1+cY)H has this same support,
is pinned to one, and has exact degree d. Indeed H is Boolean of
degree d−1 so a top exponent has a cyclic rotation missing bit zero,
and multiplication by Y takes that term to weight d. The values on
the support are distinct. This example meets the odd top and size
tests even with a degree-(s+1) flag H. It fails the full cap. Indeed,
H has degree s+1 and weight 3·2^(m−2), so the ordinary degree of its
canonical polynomial is at least 2^b−3·2^(m−2) by root counting. Its
leading exponent has s high bits set, and in order to meet that lower
bound with just one further bit, the further bit must lie at position
m−2 or higher. This exceeds the allowed trailing count a at weight
s+1 since m−2=2a−1>a. The free summand cannot change that coefficient.

## The obstruction to separating supports

Fix S and put k=m−2=b−d. Let Wⱼ be the E-span on S of restrictions
of all binary polynomials of degree ≤j. Pair words by summing their
pointwise products on S. On extending by zero, the degree ≤d words
supported on S are precisely W_{k−1}^⊥. Indeed on the full cube all
products of degrees at most d and k−1 have vanishing sum, and the
two spaces have complementary dimensions by binomial symmetry.
Restriction on one side of the pairing is extension by zero on the
other. The same argument gives W_k^⊥ for degree ≤d−1.

Before imposing the pin or the lower spectral restrictions, the
odd top words supported on S and the separately supported sums form,
respectively, the two spaces

    T = (W_{k−1} + Y W_{k−1})^⊥,
    U = W_k^⊥ + Y W_k^⊥ ⊆ T.

The dual of T/U is thus

    {f ∈ W_k : Yf ∈ W_k} / (W_{k−1} + Y W_{k−1}).

Equivalently this is the kernel modulo the incoming image at degree
k of multiplication by Y on the successive quotients Wⱼ/W_{j−1}.
The square of this map is zero there because Y² is binary linear.
The formula uses no division by Y, which would be invalid at the pin.
If S has any nonzero additive period u, then T=U. The decomposition
R=Aᵤ+YBᵤ above uses only the odd top condition to bound the degrees,
and the period of S places both summands inside S. This conclusion
does not require the pin, lower spectral constraints or size bound.

This obstruction can be nonzero. Let P be a binary (m−1)-space,
remove one nonzero point u and take S=P minus {u}. A function of
degree ≤s+1 supported in P is constant on P, since extension by zero
requires the product of the s+1 defining affine factors in adapted
coordinates. Hence U=0. But (1+Y/u) times the indicator of P is in T
and is pinned to one. This example fails the full cap by the
[058 flat obstruction](../058-weighted-norm/spectrum.md). If T=U
for a given S, any feasible R can be replaced by a supported A of
degree ≤s+1 with the same pin and no higher cap. By 061, any such
improving A is Boolean. Thus a genuinely stronger nonscalar result
requires a nonzero class here for its charged S. For a joint pair take
S to include the union of the inverse and flag supports. A supplied
Boolean flag Q of degree ≤s+1 and pin one is itself in W_k^⊥. It need
not describe the actual inverse failures. It can be kept under the
replacement, or the Boolean replacement A can itself supply a flag of
lifted degree at most a(s+1) ≤ ad−1. A nonzero class alone supplies
neither the missing spectral constraints nor a flag.
