# Testing a union of multiplicative cosets

Keep the pinned unrestricted inverse and Boolean zero-flag model in [the joint criterion](joint.md). Fix 1≤D≤k−2, q=2^k, R=k−D−1 and J={0≤j<q : wt(j)≤R}. Let H be a subgroup of F* of odd size L>1. Write T as a union of distinct cosets a_i H and put z_i=a_i^L. These z_i are distinct elements of the order-(q−1)/L subgroup. We ask for agreement outside T. This is a support-containment question, so a positive result gives an upper bound on the number of errors.

Average a feasible inverse correction E=I+U over H by summing h E(hx) over h in H. Multiplication by h is binary linear on both input and output, and h I(hx)=I(x). An odd sum therefore preserves the target outside T and the corresponding average of hU(hx) has degree bounded by the same cap. The averaged correction has the form c_i/x on a_i H. For the flag, average its corrections by summing E_flag(hx) with no output multiplier. This makes them constant bits b_i on each coset. Conversely such corrections can be checked directly.

Only exponent rows with j≡1 modulo L survive in the inverse checks, and only j≡0 modulo L in the flag checks. Writing J_1={m≥0 : 1+mL in J} and J_0={m≥0 : mL in J}, the reduced systems are

    sum_i c_i z_i^m = 1 for m=0 and 0 otherwise,   m in J_1, c_i in F;
    sum_i b_i z_i^m = 1 for m=0 and 0 otherwise,   m in J_0, b_i in {0,1}.

This follows by summing x^(j−1) or x^j around each coset. Both systems contain m=0 since R≥1. The constructions may choose different coefficients for U and the flag. Symmetrizing an erasure-only word can produce arbitrary wrong field values, so this argument applies to the unrestricted pair.

## Exactly two cosets

Let z=z_2/z_1≠1. The flag equation at zero forces exactly one of b_1,b_2 to be one. Consequently a flag exists precisely when J_0={0}. If J_1={0}, either coset alone carries the inverse correction. Otherwise the remaining inverse conditions reduce to c_1+c_2 z^m=0 for every positive m in J_1, together with c_1+c_2=1. They are soluble exactly when all these z^m have one common value A≠1. Then c_2=1/(1+A) and c_1=A/(1+A). Equivalently all the positive indices in J_1 have the same **nonzero** residue modulo the multiplicative order of z. This gives a complete criterion for two-coset containment, without enumerating arbitrary correction values.

One quick obstruction is geometric. If H is in a proper subfield of dimension b, the binary span of t cosets has dimension at most tb. The [through-zero hyperplane obstruction](unrestricted.md) requires tb≥k for D≤k−2. In particular two such cosets cannot work for b<k/2.

For k=8, D=6, take H of order five in GF(256). Here R=1 so J consists of zero and the eight binary powers. No positive power is divisible by five; of the powers congruent to one modulo five, only 1 and 16 occur. Thus J_0={0} and J_1={0,3}. Choose z of order 17. The inverse check at m=3 rules out either order-five coset by itself, and admits their union with the nonbinary coefficients above. The constructed pair has exactly ten misses (both coefficients are nonzero), each on a known site. In this same field at the same degree, **every** consistent erasure-only pair has at least eleven misses by [the parity and clique calculation](finite.md). Thus the union of two explicitly given cosets witnesses a strict advantage over all consistent erasures. The unrestricted global optimum at this endpoint is nine, so this particular support has a cost of one extra address. [Reproducible corrections](cosets-results.json)

The finite checker directly compares the two-coset test with the full binary syndrome-span test in fields with up to six input bits, for all nontrivial proper multiplicative subgroups, pairs of cosets up to common scaling, and indicated caps. It also constructs both GF(256) words, verifies their whole Boolean degrees by a Möbius transform and checks the exact ten missed sites. The general criterion rather than these finite checks justifies using the reduced systems for larger supports. At intermediate degrees the next question is whether small collections of cosets can meet both systems with exponentially small total density and substantially lower degree.
