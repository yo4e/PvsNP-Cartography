# Exact mask-density frontiers and two families determined by the spectrum

Write $F=\mathrm{GF}(2^k)$ and $M=2^k-1$. The word $v$ is zero at zero.
At every nonzero x it returns either zero or $x^{-1}$. A miss is a nonzero
input where it returns zero. We minimize the **number of misses** with
$\deg_2 v\le D$. Zero is always an admissible word. The corresponding
Boolean mask is $g=xv$, with $g(0)=0$; D bounds the word v. Dividing by
M gives a probability conditional on nonzero input, while dividing by
$M+1$ gives the uniform whole-field disagreement.

## Finite optima

The table gives exact best supports at the first nonzero degree for the
listed dimensions. It includes all codewords and all coefficients of every
admitted cyclotomic orbit, so optimizing over several orbits can improve
on testing one trace at a time.

| k | D | Binary dimension | Maximum successes among M | Minimum misses | Number attaining |
|---:|---:|---:|---:|---:|---:|
| 4 | 2 | 2 | 10 | 5 | 3 |
| 5 | 3 | 10 | 20 | 11 | 155 |
| 6 | 3 | 5 | 42 | 21 | 3 |
| 7 | 4 | 28 | 92 | 35 | 889 |
| 8 | 4 | 14 | 170 | 85 | 18 |
| 9 | 4 | 3 | 292 | 219 | 7 |
| 11 | 5 | 22 | 1088 | 959 | 22517 |
| 12 | 5 | 7 | 2340 | 1755 | 7 |
| 15 | 6 | 23 | 18724 | 14043 | 7 |
| 16 | 6 | 4 | 34952 | 30583 | 15 |

The following are the complete frontiers through k=6, listing minimum
miss counts at every cap from D=0 to k−1 (larger caps also attain zero).
The k=6, D=4 entry uses the independent endpoint argument below.

| k | Minimum misses in increasing degree order |
|---:|:---|
| 2 | 3, 0 |
| 3 | 7, 7, 0 |
| 4 | 15, 15, 5, 0 |
| 5 | 31, 31, 31, 11, 0 |
| 6 | 63, 63, 63, 21, 9, 0 |

**Enumeration.** Booleanity $g^2=g$ pairs coefficients along cyclic
rotations of their k-bit positive exponents, with the full all-ones
exponent M fixed. An orbit of length l contributes l freely chosen
binary coefficient bits. Equivalently its words are
$\mathrm{Tr}_{F/\mathrm{GF}(2)}(c x^e)$, with c running over F: the
induced coefficient at e is a relative trace onto $\mathrm{GF}(2^l)$.
Distinct orbits have disjoint Fourier supports. For every exponent
$j\ge2$ of g, v has that coefficient at $j-1$. If g contains exponent
one, v has its coefficient at M, because the constant on the nonzero
inputs must be extended by zero at the origin. The orbit qualifies if
all these exponents of v have binary weight at most D. This gives the
whole linear space by the univariate degree criterion. [054 mask lemma](../054-raw-lift/mask-limit.md)

The [standalone checker](check_frontier.py) constructs every orbit basis
in actual fields, verifies basis rank, and enumerates its sums in Gray
order. Cyclic index t denotes $x=\alpha^t$ for the fixture generator.
An entire admitted spectrum has period $M/\gcd(M,e_1,\ldots,e_j)$ in t.
For a length-k orbit coprime to M, multiplicative rescaling of x is a
weight-preserving bijection between its nonzero coefficient sectors.
One fixed nonzero sector therefore suffices if its weight histogram is
multiplied by M; the zero sector is enumerated separately. The counted
total equals two to the full dimension. At k=7 this prices all $2^{28}$
masks with 4,194,304 representatives. For every reported winner the
checker computes the vector Möbius transform on the entire additive
cube. At k=2,3,4 it also exhausts *all* subsets of nonzero inputs and
compares every degree-bounded weight histogram using independent Möbius
transforms. Fixture multiplication cycles, winner digests, exact
multiplicities, and parameters appear in [the results](frontier-results.json).

The onset values for the perfect-square dimensions 4, 9, 16 and the
rectangular dimensions 6, 12 agree with the norm-trace classification:
for $k=s^2$ or $s(s+1)$, exactly $2^s-1$ masks attain the
success fraction $2^{s-1}/(2^s-1)$. The [spectral lower
bound](lower.md) gives the all-dimension proofs and their scope.

## Degree k−2 and a reciprocal trace frame

Let U be the set of misses and r its size. The corresponding word v has degree at most
k−2 exactly when

    r is odd, and   sum_(u in U) u^(2^a−1) = 0   for 1 <= a < k.       (1)

Indeed the forbidden positive exponent orbits for g at this cap are
all cyclic strings with one run of ones, plus the full exponent M.
To see it, deleting one from an exponent must never produce a
weight-(k−1) word; the offending exponents are $2^k-2^j$ for
$0\le j<k$ and their rotations. Exponent one is already in the
forbidden singleton orbit. For positive $e<M$, Fourier inversion on
the odd-order group gives the coefficient $\sum_{u\in U}u^{-e}$
because g agrees with one everywhere else. For $e=M$ the coefficient
is the parity of $M-r$. The residues $e=1-2^a\bmod M$ represent the
proper single-run orbits, which proves (1).

Equivalently the following binary-linear identity holds on F:

    x = sum_(u in U) u Tr(x/u)    for all x.                         (2)

In its unique linearized-polynomial representation the coefficient of
$x^{2^j}$ on the right is $\sum_u u^{1-2^j}$. For $j>0$ this is the
$2^j$th power of the moment at $a=k-j$ in (1). At j=0 it is the
parity of r. This verifies both directions with the reciprocal
orientation fixed. In particular $\sum u=0$ and $\sum 1/u=0$:
the first is the moment at a=1 and the second its reciprocal-side
counterpart at j=1.

Fix any binary basis. Let A have the vectors u as columns, and let
the rows of B be the functionals $x\mapsto\mathrm{Tr}(x/u)$; these
are binary matrices of respective sizes $k\times r$ and $r\times k$.
Equation (2) is $AB=I_k$. Since $A\mathbf1=0$, there are at least
k+1 misses. A stronger obstruction holds in odd dimension $k\ge3$.
If $r=k+2$, put $Q=I_r+BA$ and $J=\mathbf1\mathbf1^T$. The
projection Q has rank 2; the oddness of r makes J a rank-one
projection. The two vanishing sums give $QJ=JQ=J$, using trace
linearity on the B side. Hence Q+J is a rank-one projection. Its
diagonal consists entirely of ones, since $(BA)_{ii}=\mathrm{Tr}(1)=1$.
Over the binary field a rank-one matrix with this diagonal must equal
J. That would force Q=0, a contradiction. By parity,

    r >= k+1 for even k,      r >= k+4 for odd k >= 3.

For even k and $r=k+1$, Q has rank one and diagonal all ones, hence
$Q=J$. In particular every distinct pair satisfies $\mathrm{Tr}(u/v)=1$
in both orders. Scaling U makes it contain 1, permitting a finite
clique obstruction: candidates are the x with both $\mathrm{Tr}(x)$
and $\mathrm{Tr}(1/x)$ equal to one, and pairwise compatibility is the
same two-way test. The checker rules out such a clique on the full
14-vertex candidate set at k=6 and on the 72-vertex set at k=8.
Thus these dimensions require at least 9 and 11 misses respectively.
This argument only needs the pair condition as a necessary test.

If an odd divisor r of M has $\operatorname{ord}_r(2)=k$, the
multiplicative subgroup of order r satisfies (1): none of the proper
powers $2^a-1$ is divisible by r and the character sums vanish.
This attains the sharp counts 5 at k=4, 9 at k=6 and 11 at k=10.
At k=9 the odd bound k+4 is sharp. In the polynomial basis with
modulus $X^9+X+1$, one minimizing U consists of the field elements
with packed binary coefficients

    1, 2, 219, 257, 258, 259, 271, 278, 287, 340, 418, 478, 502.

It was found by testing unions of reciprocal pairs with the singleton
1 against the moment conditions. The archived checker verifies every
input of (2) and the full vector Möbius degree of each displayed or
subgroup-derived endpoint witness. At k=8, D=6 the minimum lies in
$\{11,13\}$: the clique rules out nine, and the following 13-miss
example improves on the order-17 subgroup. In the polynomial basis
modulo $X^8+X^4+X^3+X+1$ the missing nonzero field elements are

    1, 6, 25, 51, 63, 72, 91, 108, 123, 157, 167, 220, 240.

The checker verifies degree six and the trace identity at all 256 inputs
for this example; the existence of an 11-miss word remains open here.
The related
[infinite subgroup construction](construction.md) quantifies what this
mechanism achieves in a family of dimensions.

At the same degree, removing the one-sided restriction gives the
unrestricted inverse-symbol distance k+1, including with the value at zero
pinned. [Direct rank proof](unrestricted.md) · [053 endpoint](../053-root-distance/field-distance.md)
Thus allowing wrong nonzero responses can strictly reduce the optimal
number of misses, in every odd dimension and also at k=6 and k=8.
All these statements concern the reciprocal primitive. Most other
intermediate (k,D) pairs, the near-unit-density asymptotic at
$D\ll k$, and the composite verifier optimum remain open here.
