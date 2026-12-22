# The one-degree boundary for Boolean residuals

Status: internal written deduction, **novelty-unknown**. The construction,
upper and lower bounds refer only to the complete norm-fiber model in
[061](../061-half-support/spectrum.md). The low-weight classification
used below is an imported result. See [source notes](source-audit.md).

## Statement

Fix integers a≥2 and s≥1, and write

    m=2a+1,  b=s+m,  q=2^b,  A=2^a,  r=a+1,  M=2^m,  H=2M=2^(2r).
    L=as+m−1=a(s+2).

For E=GF(q) inside F=GF(2^(ab)), let N be the field norm. A seed
G:E→F with G(0)=0 specifies the inverse word G(N(x))/x at nonzero
x and zero at zero. Put R=1+G. The allowed error at nonzero inputs
is at most 2^(−s). For a joint word charge the union with the errors
of a Boolean flag pinned to one at zero and intended to be zero
elsewhere. Complete fibers over at most M−1 nonzero seeds can be
charged. The residual support S includes the origin and has size ≤M.

| Seed restriction | Odd s | Even s |
|---|---|---|
| Boolean, or arbitrary output with binary seed degree ≤s+1 | L−1 | L |
| No seed restriction | L−1 | L−1 or L, unresolved |

Each exact entry holds for inverse-only and joint cost. The two open
minima need not coincide. In the row with a degree restriction the
degree is measured on the seed, not on the ambient flag. For arbitrary
initial words charged on complete fibers, apply [weighted averaging](../058-weighted-norm/spectrum.md)
first. It gives the unrestricted lower bound and, when appropriate,
a restriction on the **resulting** seed. Small actual error counts
without that cover do not suffice.

More precisely, every Boolean gain at s≥2 has support M−A inside a
binary (m+1)-space K, and has the form in [scalar.md](scalar.md).
Thus the scalar construction has a converse, including its sign and
its dependence on parity. This does not assert uniqueness of K across
all constructions.

## Reductions

The flat construction costs L. By 061, every gain costs L−1 and
requires Boolean output or degree s+2. The exact weighted condition
on each active positive exponent e of R is

    a wt₂(e)+v₂(e) ≤ L.

For odd s, [the construction](scalar.md) attains the lower bound,
with joint seed errors M−A−1 on E*. It also handles s=1 directly.
In the converse assume s≥2 and Boolean R. The [moment calculation](power-sums.md)
gives degree s+1, support of size M−A and no nonzero translation
period. In particular this weight is **strictly below** twice the
minimum of RM(s+1,b). The strict inequality is needed here.

Apply the Kasami–Tokura classification at order s+1. A sum of two
codimension-(s+1) flat indicators would have intersection size A/2,
so a common nonzero direction would be a period. This eliminates
that case. The other form has s−1 common affine factors multiplying
a quadratic. Hence S lies in a flat K of dimension b−(s−1)=m+1.
It is a linear subspace because 0 belongs to S. No affine change is
applied to the spectral condition.

## Interpolate on the original K

Let T(X)=∏_{z∈K}(X+z), a monic linearized polynomial of degree H
with nonzero constant derivative τ. Indeed adjoining a new basis
vector u replaces an old vanisher V by V²+V(u)V, starting at X.
Let W of degree below H interpolate R on K. Interpolation at the
distinct roots gives the ordinary polynomial

    W(X)=τ⁻¹ ∑_{z∈S} T(X)/(X+z).

Only the monomial X^H in T contributes to coefficients at degrees
≥M, since the next possible degree is M before division. For
0≤j<M the coefficient at H−1−j is therefore τ⁻¹ ∑_{z∈S} z^j,
using 0⁰=1. By the leading-exponent argument in power-sums.md,
the only nonzero such moment is at J=M−A−1. In particular

    W(X)=c X^(M+A) + terms of degree < M,    c≠0.

Here even the coefficient at M vanishes. It corresponds to the
forbidden exponent q−M, so it would be lost by a generic translation.
Booleanity on K gives divisibility of W²+W by T. The only term
of W²+W of degree at least H is c² X^(H+2A). Subtract c² X^(2A) T.
The remainder has degree below H since M+2A<H and still vanishes
on K. Thus, as ordinary polynomials,

    W²+W = c² X^(2^r) T.                                      (1)

## Why even s is impossible

Define the binary linear map D:E→E by D(x)^(2^r)=c² T(x).
Equation (1) gives Tr(x D(x))=0 for every x in E. The reason is
that trace is invariant under the 2^r power and the trace of
W(x)²+W(x) is zero even away from K. Thus (x,y)↦Tr(x D(y))
is alternating. Its radical is K by nondegeneracy of the trace
pairing. Its rank is b−2r=s−1, necessarily even. For example,
successively splitting off a pair with nonzero pairing removes
two dimensions of rank at a time. This forces s odd.

To see the structural converse, T has exponents with bit index
from 0 through 2r. After the inverse Frobenius shift, the indices
of D are between −r and r, distinct modulo b. Alternation makes
D self-adjoint, pairing opposite coefficients as in scalar.md.
The central coefficient vanishes by trace duality. Its outer
coefficient is nonzero since T is monic. The telescoping polynomial
Q in scalar.md associated with D has Q²+Q equal to the right
side of (1). In the polynomial ring W+Q must be constant zero
or one. The pin gives W=1+Q, recovering R=1_K(1+Q).
This argument characterizes the allowed maps D. It does not
require every such map to arise from the iterative recipe.

## Remaining obstruction

For even s a cheaper seed must have degree exactly s+2 with only
odd exponents at that weight. Its errors must satisfy the
[additional support tests](geometry.md). A joint cap L−1 also
requires a flag whose averaged seed degree is at most s+1,
since composition with N multiplies Boolean degree by a.
Its support may differ from S. No claim about the full verifier,
a general circuit lower bound, or a P versus NP separation follows.
