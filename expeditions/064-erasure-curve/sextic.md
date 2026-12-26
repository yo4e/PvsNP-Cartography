# A geometrically irreducible cover of degree 36

Use the parameters from [the construction](five.md). First work over
the rational function field F₂(x). Adjoin one root a of e(x,A), then
an ordered pair W₁,W₂ of distinct roots of L(Y)=Y³+cY+d. Here c,d
are evaluated at x,a. The third root is W₁+W₂. We show that these
choices form a single orbit of size 36 even after algebraic extension
of the constants.

## Four small specializations

Use D=GF(128) with modulus X⁷+X+1. Integers give coefficient bits
from the low end. At x=13 the low-degree-first coefficient list of
e(13,A) is

    [7,119,101,107,39,83,123].

It is irreducible over D. The gcd with A^(128^j)+A is 1 for
j=1,2,3, excluding every possible proper factor of degree at most
three. In three other fibers these are simple roots of e.

| x | a | ∂e/∂A | c | d | All roots of L in D |
|---|---|---|---|---|---|
| 11 | 29 | 50 | 15 | 84 | none |
| 2 | 91 | 33 | 88 | 39 | 81 |
| 12 | 21 | 114 | 48 | 61 | 11, 103, 108 |

The last row also has binary rank four on p,k,σ,h. These finite
identities are inputs to the argument below. [Code](cover.py) and
[output](cover.json) give reproducible checks, including an exhaustive
128-element root scan for the three cubics.

## Arithmetic degree

By the degree bound in [five.md](five.md), the specialization at 13
has full degree six. Any proper factorization over F₂(x) into
positive A-degrees would, by clearing content and using Gauss's
lemma over F₂[x], specialize to a factorization with the same
positive degrees at 13. Indeed the leading coefficient there is
nonzero. Hence e is irreducible over F₂(x), and separable by the
derivative checks. Write K₀=F₂(x,a).

For any row in the table we have an embedding K₀→D((t)). Send x to
x₀+t and lift the given a₀ to the unique series in D[[t]] with
constant term a₀ satisfying e=0. At each positive order the next
coefficient is determined by the nonzero derivative in the table.
The map on F₂(x) is injective since x₀+t is transcendental.
Irreducibility makes adjoining this lifted root a field embedding.

At each row d is a unit, so L has distinct roots after reduction
(a common root of L and Y²+c would force d=0). Every root in D((t))
is integral since for negative valuation the leading cubic term
would have strictly smallest valuation. The first row thus rules
out a root of L in K₀, making this cubic irreducible there.

Its splitting field M over K₀ has degree three or six. At the second
row, the unique rational root of the reduced cubic lifts by the same
coefficient recursion. If adjoining one root over K₀ already split
L, this embedding into D((t)) would give all three roots there.
Reduction would give three distinct roots in D since d is a unit.
This contradicts the second row. Thus the splitting field has
degree six and M=F₂(x,a,W₁,W₂) has degree 36 over F₂(x). It is
separable. The last row, by the same lifting procedure for all three
roots, embeds the whole of M in D((t)).

## Constants

Any element of D((t)) algebraic over F₂ is a constant. Indeed it is
fixed by some power of Frobenius, incompatible with any negative
lowest exponent or any positive first exponent after removing
the constant. Therefore the constant field of M lies in D. Its
degree divides 7, and also divides 36 because adjoining constants
to F₂(x) preserves their degree. The constant field is F₂.

For clarity, every finite constant extension D′/F₂ retains full
degree over M. A monic factor over M of an irreducible polynomial
for a generator of D′ would have coefficients both in M and
algebraic over F₂, hence in F₂. The tower law now gives

    [M D′ : D′(x)] = 36.

The same holds over the algebraic closure of F₂ since any dependence
would use only finitely many constants. There are 36 distinct
embeddings, one for each choice of sextic root and ordered pair
of distinct cubic roots. This proves the geometric assertion for
the generic fiber. It does not imply that every specialization
admits a rational lift. The first two rows are counterexamples
to dropping the splitting requirement even with e=0 and rank four.

## Finite range and replay

Run in this directory with Python 3.11 or later.

    python3 -B cover.py > /tmp/cover-normal.json
    python3 -B -O cover.py > /tmp/cover-optimized.json
    cmp cover.json /tmp/cover-normal.json
    cmp cover.json /tmp/cover-optimized.json

The finite search takes the first monic irreducible odd modulus
of degree b in bit order. It tries x=2,3,…, constructs e via the
third elementary coefficient of the block labels as polynomials
in A, and skips degree drops. It extracts rational roots by gcd
with A^(2^b)+A. Absolute traces of successive binary basis multiples
separate roots in the resulting square-free product. It checks
the cubic expression for e from five.md, binary rank, d≠0 and
three distinct roots of L. The first accepted points cover each
b=7,…,33 individually. No period or extrapolation is inferred
from this finite range.

## Second computation of the specialization data

[special.py](special.py) uses a different multiplication routine
and evaluates the third elementary sum by triples on all 128 inputs
in each of the four fibers. It compares evaluations to the saved
coefficients, checks the three derivatives, span sizes and cubic
root counts, and verifies irreducibility at 13 by a second test.

On D[A]/(e(13,A)) the D-linear 128th power map F has rank 6, and
F−I has rank 5. The former implies the algebra has no nonzero
nilpotents (iterate F), so the sextic has no repeated factors.
By the Chinese remainder theorem each distinct irreducible factor
then contributes exactly one D-dimension to the fixed space, since
the elements fixed by the 128th power in each field are exactly D.
Nullity one gives a single irreducible factor. See the [computed
ranks and residues](special.json). These checks concern finite
inputs only. The lifting and constant-field steps above are written
arguments.
