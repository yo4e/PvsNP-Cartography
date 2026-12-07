# Allowing arbitrary wrong symbols

Use F of size 2^n, I(0)=0, and maximum binary coordinate degree. Let a deterministic word P have degree at most D, where 0≤D≤n−2. This comparison permits any field value on a miss. Its main bound even counts only disagreements at nonzero inputs.

## A flat-by-flat lower bound

Every affine binary flat A=a+H avoiding zero has a nonzero reciprocal sum. Indeed its vanisher L_H(X+a) is a translate of a monic linearized polynomial with nonzero constant derivative. The logarithmic derivative at zero is both the sum of reciprocals and L_H'(a)/L_H(a). This is a known identity in Carlet's work on sum-freedom. On a flat of dimension greater than D, the sum of P is zero: every monomial in affine binary coordinates omits a variable and cancels in pairs. Thus every (D+1)-flat avoiding zero contains a miss.

Put h=D+2 and partition F into cosets of any h-dimensional binary subspace. In each coset avoiding zero the misses affinely span the coset. Otherwise one of its affine hyperplanes contains all misses, and the complementary hyperplane has dimension D+1, avoids zero and contains none. At least h+1 misses are needed per such coset. In the coset through zero, the **nonzero** misses linearly span it, since otherwise they are contained in a linear hyperplane whose other coset gives the same contradiction. There are at least h. Consequently

    #{x ≠ 0 : P(x) ≠ I(x)} ≥ (D+3)·2^(n−D−2) − 1.

This holds for each fixed draw. If a distribution succeeds with probability at least 1−2^(−s) on each fixed nonzero input, its average number of nonzero misses is at most (2^n−1)2^(−s). Combining the inequalities gives, for s tending to infinity and D≤n−2, D ≥ s+log2(s)−O(1). For example the lower bound is at least (D+2)·2^(n−D−2); it first forces D≥s−O(1), after which the logarithmic term follows. This estimate permits arbitrary incorrect values and requires no Boolean success indicator.

On each h-coset avoiding zero, the local minimum is exactly h+1 when its approximant is allowed to be chosen locally. The parity checks on its table for degree ≤h−2 are the h+1 sums against the affine coordinate forms 1,z_1,...,z_h. Orthogonality follows by the same cancellation; sufficiency follows since these independent binary checks have the codimension 1+h of that Reed–Muller space. Apply them in every output coordinate. Prescribe correction symbols on any affine basis of h+1 sites, solving the invertible augmented-coordinate matrix against the measured syndromes. This does not produce a single global polynomial of degree D on independently chosen cosets.

## Exact endpoint over the full field

Expedition [053](../053-root-distance/field-distance.md) already obtained the inverse-only distance below. The trace calculation gives another proof and makes the pinned, joint-flag comparison explicit. For n≥2 and D=n−2, the fewest whole-field discrepancies with I is exactly n+1. The upper bound still holds with P(0)=0: take a translate of the standard affine basis that avoids zero (its size n+1 is less than 2^n). Correct on those sites by the parity checks above.

For the lower bound use the identity

    sum_x I(x) Tr(bx) = b   for all b in F.

Indeed the trace expansion on nonzero x has terms b^(2^j) x^(2^j−1), for 0≤j<n. Only j=0 survives the multiplicative-group sum. Also sum_x I(x)=0 for n≥2. P satisfies the same affine parity checks with zero right hand sides. Write E(x)=I(x)+P(x). The identity realizes the n-dimensional identity map b↦b as a sum of rank-one binary maps b↦E(x)Tr(bx), one per error site. With at most n sites, the rank forces exactly n linearly independent nonzero output vectors E(x). Their sum cannot vanish, contrary to the constant parity check. This proves the endpoint even if P is allowed to be incorrect at zero when total discrepancies are counted. For pinned words all discrepancies are nonzero-input discrepancies. Uniform random multiplicative rescaling P_c(x)=cP(cx), c≠0, makes the latter endpoint a pointwise error probability (n+1)/(2^n−1), and averaging gives the matching lower bound.

The bit-by-bit distance to a scalar trace of inversion and the joint-symbol distance here are different objectives. In particular the construction uses arbitrary field corrections; they need not erase the entire symbol to zero. See [the exact-or-zero comparator](finite.md) and [the bounded replay](unrestricted-results.json).
