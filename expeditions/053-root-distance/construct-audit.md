# A distance bracket for the chain and two checks on approximate roots

## What the source actually costs

Use the affine chain of [Expedition 052](../052-noncanonical-repair/constructive.md)
with m alpha bits, J=2^b type labels, and active rows 0 through m. The source
distance counts all J rows, including free padding. Write Delta_d for the
minimum distance between a degree-d (degree at most d) source candidate
and any satisfying Boolean assignment. Define, for 0 <= u <= m,

    L(u) = (2^(-u) - 2^(-m))/J.

First relax the degree constraint by allowing each type row a separate
degree-d candidate in its m alpha variables. The minimum distance in
this relaxation is exactly L(d) when 0 <= d <= m.

Indeed any satisfying assignment has D_1 ... D_i f_i=1, with D_j the
binary coordinate difference. For i>d, a row candidate p_i of degree at
most d has D_1 ... D_i p_i=0. On each fiber with the last m-i coordinates
fixed, the disagreement therefore has odd parity and contains at least one
point. This contributes at least 2^-i / J to the full distance for each
of the distinct rows i>d. Their sum gives L(d). For equality take the
satisfying rows f_i=alpha_1 ... alpha_i, use p_i=f_i through i=d, and use
zero on every later row and on the padding of both assignments. The later
rows have weight exactly 2^-i. This proves a minimum over *all* candidates
and witnesses of the relaxed problem.

Every degree-d global candidate is feasible in the relaxation. Conversely,
multiplying a row candidate by its beta-point indicator adds at most b to
the degree. The 052 candidate stopped at row d-b is therefore feasible
with full degree d. For b <= d < m this proves

    0 < L(d) <= Delta_d <= L(d-b) <= 2 J L(d).

The last estimate uses 2^(d-m) <= 1/2 and J=2^b. In particular, the
known candidate distance is within a polynomial factor of the true
minimum, including when the free padding is optimized. If t=floor(sqrt(m))
and d=t+b<m, then log2(1/Delta_d)=t+O(log m). The general 051
degree-three clause argument is unnecessary for this chain. At d=m the
relaxed optimum vanishes; the displayed positive lower bound is used only
at d<m.

## Sharing and clamps in translated interpolation

Let a perfect proof have physical Boolean rows f_j in seed coordinates.
For a center c, the Boolean ANF of x -> f_j(x+c), truncated after degree D
and translated back, defines a single degree-at-most-D row g_j. At the
point x all monomials of degree exceeding the weight of x+c vanish, so
g_j(x)=f_j(x) whenever that weight is at most D.

For each *fixed* seed and literal occurrence the compiler supplies an
address y and row j. Under a uniform center, y+c is uniform, even when y
came from a clamp of rank zero or from an address already used in another
clause. One may take the same center for all rows in a common k-bit domain.
The probability of a mismatch is at most the binomial upper tail. A failed
clause in a previously perfect proof requires a mismatching occurrence.
Linearity of expectation charges that clause against its occurrences without
assuming independence or distinct cells. Slots never gain separately chosen
values. Rows of smaller intrinsic dimension can first be represented in the
common seed domain *if the compiler uses those full rows*. If its storage
identifies cells by deleting coordinates, use the intrinsic row and an
intrinsic uniform center, or project the common center onto its coordinates.
The tail for any such dimension <=k is bounded by the k-dimensional tail.

A fixed center and a claim that a clamp itself preserves uniform measure
would be incorrect. For a k-bit row equal to one just at the all-ones point,
inspect one positive unit literal that clamps every read to that point. With
center zero and D=k-1 the truncation is the zero word, and the literal fails
on every seed. With a uniform center, exactly one of the 2^k centers fails.
The support tail is exactly 1/2^k. This example tests the proof of the
clamp charge, without claiming to constrain any optimized proof tuple.

## What the discrepancy of a necessary non-codeword must meet

Write K_A=2^ell, ell=k-a_A, with 1<=ell<k. A genuine code polynomial
A* of ordinary degree below K_A is determined by its restriction to
*every* affine ell-flat T, since a nonzero difference cannot have K_A
roots. Furthermore, the canonical interpolant from T of a degree-at-most-D
word on T has full-field Boolean degree at most D. This is the
dimension/injectivity argument from [049, Section 4](../049-accepting-seed-degree/linearized-degree.md):
the monomials X^e with e<K_A and binary weight at most D restrict
injectively into the space of bounded-degree functions on T, and their
number is its dimension over the field. This also works for affine T and
field-valued words. Consequently, if A* has Boolean degree >D, the error
set E of any degree-at-most-D field word v against A* meets every affine
ell-flat. Otherwise interpolation from a clean flat would give A*=I_T(v|T)
of degree at most D.

In every affine (ell+1)-flat S, E intersect S must affinely span S. If it
did not, a hyperplane of S could contain E intersect S and the parallel
complementary hyperplane would be a clean ell-flat. Thus a partition into
parallel (ell+1)-flats yields

    |E| >= 2^(k-ell-1) (ell+2).

For ell>=1 the affine span dimension of n nonempty points is at most n-1,
which accounts for the +2. If E is empty on a block the same contradiction
holds. This estimate supplements the 051 derivative bound and can be
smaller in its low-D range. Besides a count, it demands spatial spread.
No discrepancy confined to a proper affine hyperplane of the full field
can work. For example, all differences between the 052 named product
chain witness and its cut-off candidate occur with alpha_1=1 for t>=0.
Simply pulling that set back along a linear projection onto source
coordinates would leave a clean hyperplane. It cannot be the complete
discrepancy against any high-degree admissible root. This applies to
symbol disagreement with the rounded root, not directly to the location
of raw clause failures.

For the 050 verifier, rounding any tuple below tau supplies a satisfying
A* within kappa_A times the normalized actual failure count of the supplied
root. If r_*>D, A* has degree >D by restriction; the geometric necessary
condition therefore applies to every such tuple. The Hamming-ball
construction supplies one shared tuple by existence. Computing the
original honest rows or finding an optimal center efficiently is a
separate algorithmic question.

The finite script [construct_check.py](construct_check.py) exercises the
chain relaxation, common-center clause accounting and the clamped mutant.
It does not simulate the full recursive compiler, compute Delta_d for
the globally coupled type constraint, or prove the asymptotic statements.
