# Eliminate all strict flag weights

Take a≥3 and even s≥2, with m=2a+1, N=2^m, b=s+m. Suppose a
[feasible pair at the lower cap](orientation.md) has Boolean
flag Q of weight strictly less than N. The [strict classification](source-audit.md)
applies at order s+1, since its minimum is N/2. It yields two
families.

1. A common product of s−1 affine factors times a quadratic. Here
   Q is supported in an (m+1)-space by the pin. By
   [the quadratic argument](flags.md) only a flat of size N/2
   could work, excluded in [flat.md](flat.md).
2. The symmetric difference of two (m−1)-flats A and B meeting
   in dimension m−1−l, where 3≤l≤min(s+1,m−1). Write L for
   their affine span, which is linear since Q is pinned. The
   intersection has size N/2^(l+1), so at most N/2^l extra
   points may be charged.

In case 2 there are no residual positions outside L. Otherwise
a hyperplane disjoint from L sees between one and N/8, violating
the [hyperplane observation](flags.md#a-hyperplane-observation)
since a nonempty cut missing zero would cost N/4.

Use affine coordinates i,j,t on L of lengths l,l,m−1−l, in
which the two flats are i=0 and j=0. Extend any two nonzero
binary linear tests λ(i), μ(j) to affine functions on E. The pair

    λ(i) μ(j) (R,YR)

has degree ≤s+4, hence k=b−(s+4)=2a−3≥3. Its support uses
only the extras outside A∪B. If nonempty it costs at least
M−1 with M=N/8, by the [gap](gap.md). For l≥4 the allowance
is ≤M/2, excluding this immediately. For l=3 there are 49 such
tests and their weights sum to at most 16M. At most 17 are
nonempty since M≥16. Two distinct occupied bins with i,j both
nonzero would activate at least 24 tests, since each activates
16 with overlap at most eight. A single bin contains just M/2
points. Thus all tests vanish. They cover every point outside
A∪B in L, proving supp R⊆A∪B.

The pin lies in exactly one flat, say A. Choose an affine cut
equal to one at the pin, zero on B and nonconstant on A. In
the displayed coordinates any test on j taking value one at
the pin works. The cut sees at most N/4 positions and contains
zero, contradicting the hyperplane observation. This also handles
the case where A∩B is a single point and no common nonzero
period can be used.
