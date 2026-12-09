# Few cosets force high degree; large implicit unions remain possible

December 9, 2026 JST. This session closes the small-union route suggested
by the finite improvement in 056, while preserving a larger-support
direction. The results below have written internal proofs and bounded
independent computational controls. Their novelty is unknown.

## The obstruction at the intended precision

Let F=GF(2^k), and let a reciprocal U and a Boolean zero flag P both
have Boolean degree at most D, with U(0)=0 and P(0)=1. Suppose all their
nonzero errors lie in a union of t whole cosets of a multiplicative
subgroup H. Write M=(2^k−1)/|H| and charge the **full cover density**
t/M≤2^(−s). For D>0,

    log2 t ≥ s (floor((k−1)/D)−1).

More precisely, for every integer r≥2, if t≤2^(s(r−1)) then
D≥ceil(k/r). Thus polynomially many cosets and s=floor(sqrt(k))
force D≥ceil(k/2) for sufficiently large k. If D≤C sqrt(k),
the support instead needs at least 2^(k/C−O_C(sqrt(k))) cosets.
For a reciprocal alone the same statements use D=deg U+1;
its corresponding half-degree lower bound is ceil(k/2)−1.

The proof uses the flag. Average it over H and let B be its nonzero
support in the quotient, of size b≤t. Whenever rD<k, the product of
any r multiplicative translates has degree below k and value one at
zero. The even-parity identity on the full binary cube forces those
translated supports to have an odd, nonempty intersection. Counting
ordered translates yields b^r−b+1≥M^(r−1); counting distinct translates
gives M binom(b,r)≥binom(M,r). The familiar pair bound is
b²−b+1≥M. [Proof, quantifiers, and boundary controls](obstruction.md)

This is an obstruction for small **complete coset covers**, including
arbitrary wrong field values inside them. A general word with a sparse
actual error set may need a much larger such cover. Averaging can
enlarge the actual support; a saved GF(64) control exhibits exactly
that effect. The conclusion therefore does not bound the degree of
every unrestricted approximate reciprocal. For equivariant inverses
and invariant flags, actual errors are whole cosets, so the cover can
be the exact error set. The proof also covers distributions when their
expected full-cover budget is bounded.

## An exact family and a smaller finite error count

For k=2h, h≥2, take H=GF(2^h)* and h≤D≤2h−2. The exact minimum
number of cosets in a feasible joint cover is

    t_min = 2^(2h−D−2)+1.

Every set of that many distinct cosets works, with nonzero inverse
correction coefficients supplied by Lagrange interpolation. No smaller
set can carry even the inverse syndrome. A flag on one chosen coset
suffices. For t_min≥3, an erasure construction reaches the same minimum
exactly when t_min divides 2^h+1; the qualifying supports are subgroup
cosets in the quotient. At high precision this family itself requires
D=h+s+O(1), so it does not approach square-root degree.
[All-size Vandermonde and erasure proofs](finite.md)

There is nevertheless a strict finite improvement at an intermediate
degree. At k=8,D=4, five cosets of the order-fifteen subgroup give a
pair with **75 actual nonzero errors**, compared with **85**, the global
minimum for a consistent exact-or-zero inverse at this degree. The
global erasure census from 056 was repeated, and both new words were
checked on all 256 inputs. This determines an upper bound of 75 for
the unrestricted joint problem; it does not determine its optimum.

The independent flag condition also matters. At k=12,D=7 with the
order-117 subgroup, the constrained minimum is five cosets or 585
sites, versus seven cosets or 819 sites for erasures. Of the 75
normalized five-coset sets supporting an inverse, only 15 support
both outputs. The complete six-case table, field encodings,
coefficient vectors and proof scopes are in [the finite record](finite.md).

## Exponentially many cosets can have a short description

For k=ab with a,b≥2, choose any codimension-s binary linear subspace
W of E=GF(2^b), with 1≤s<b. Let N be the norm from F to E. Erase the
inverse exactly when N(x) lies in W, and supply the consistent zero
flag. The exact degrees, for every orientation of W, are

    deg U=(a−1)s+b−1,        deg P=as,
    t=2^(b−s)−1,            error=t/(2^b−1)<2^(−s).

Taking k=u^4, a=u, b=u^3 and s=u² gives joint degree
2u³−u²−1=O(k^(3/4)) and 2^(u³−u²)−1 error cosets. The norm and
s trace functionals describe this exponential union in polynomial
space, without listing the cosets. Common random nonzero scaling
turns the density into the same error probability at each fixed
nonzero input and preserves the pinned origin.

This demonstrates that the coset-count hypothesis of the obstruction
is substantive. Using the actual flag degree u³, its r=u−1 bound
gives log2 t≥u³−2u² for u≥3, matching the leading exponent of
the displayed support count. Within this norm family the exact degree
is ks/b+b−s−1≥2 sqrt(ks)−s−1. Its leading constant does not improve
the sqrt(2) upper certificate in 056. Repeated norm lifts of a fixed
seed collapse to one lift by norm transitivity.
[Construction, exact-degree proof, and compact evaluation](construction.md)

## Decision and next target

Park the proposal to obtain square-root degree and square-root
precision with polynomially many multiplicative cosets. Keep the
finite weighted corrections as evidence that arbitrary wrong values
can outperform erasures, including at half the input dimension.
Continue the mathematical question with **succinct descriptions of
large unions**: can weighted corrections on such a union beat the
O(sqrt(ks)) erasure degree scale while retaining a compatible low-degree
zero flag? A non-erasure seed lifted through a norm is one concrete
test, but its exponent weights and origin value must be charged; merely
stacking norms cannot help. Neither an improved general construction
nor a general lower bound is supplied here.

The 055 full aligned-chain proof bound and the general O(d+log k)
converse in [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
keep their previous status. No shared-verifier degree improvement is
claimed from this primitive alone. The pair-count inequality has
classical duadic-code precedent; the source comparison and complexity
barrier scope are in [the audit](barrier-audit.md). The experiment
scopes and replay instructions are in [the execution log](log.md).
