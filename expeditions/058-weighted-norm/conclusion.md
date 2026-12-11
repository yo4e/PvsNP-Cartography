# Changing the error values is insufficient on a norm-subspace cover

December 11, 2026 JST. This expedition tests whether the many-coset norm
construction of 057 can improve its degree by returning arbitrary
wrong symbols instead of zero. The answer is exact for a prescribed
linear seed failure space, and for an additional global parameter
region. Both exclude that proposed improvement. Nonlinear failure
geometry remains relevant outside the region, but a natural two-product
construction fails there as well.

The following are written internal deductions with bounded computational
controls. Novelty remains unknown; finite searches have separate scopes.

## An exact weighted cost, and a projection that does not preserve it

Let F=GF(2^k), E=GF(2^b), k=ab, a,b≥2, and let N be the norm to E.
For G:E→F with G(0)=0 define U(0)=0 and U(x)=G(N(x))/x away
from zero. If the canonical seed polynomial has coefficients c_e,
then its inverse has exact Boolean degree

    C_a(G)=max_(c_e≠0) [a wt_2(e)+ν_2(e)−1].

The degree bounds every output coordinate simultaneously. Each nonzero
seed failure G(y)≠1 corresponds to one entire norm fiber. An E-linear
projection F→E fixing 1 preserves the exponent set and all successes,
so ambient-field coefficients cannot improve the optimum over E-valued
coefficients. A binary projection is different: for G(Y)=Y the inverse
degree grows from a−1 to a+b−2 after such a projection. This attains
the universal possible additive increase b−1.

An associated zero flag can nevertheless be obtained at at most one
extra inverse degree by projecting 1+G(N(x)), without dividing by x.
That flag introduces no additional errors. The binary projection
therefore supplies a useful flag but does not turn every weighted
inverse into an equally low-degree erasure inverse.
[Exact spectrum, zero-input treatment, and projection proof](spectrum.md)

## Fixed linear failure spaces: the old construction is optimal

Fix any codimension-s binary linear subspace W of E, with 1≤s<b,
and require G=1 outside W. Allow arbitrary values on W except for
the pin G(0)=0. The exact minimum reciprocal degree is

    D_flat=(a−1)s+b−1.

This is the degree already attained by erasing precisely on W\{0}.
The attaining zero flag has degree as≤D_flat. Changing the wrong
values, or making some points of W correct, cannot lower the degree.

The proof uses the linearized vanishing polynomial
L_W(Y)=sum_(j=0)^(b−s) l_j Y^(2^j), whose linear coefficient l_0
is nonzero. Put R=1+G, supported inside W. Summing R L_W/Y on E,
with the polynomial value at zero retained, gives

    sum_(j=0)^(b−s) l_j c_(2^b−2^j)=l_0≠0.

At least one of those seed coefficients must survive, and each has
weighted cost at least D_flat. This covers all orientations of W and
coefficients anywhere in F. In particular the square-root-precision
family of 057 cannot be improved by reweighting its existing failure
subspace. [Derivation](spectrum.md#exact-optimality-on-every-prescribed-linear-failure-space)

## A global optimum in a specified parameter region

Now allow the seed failure set to vary, with at most a 2^(−s) fraction
of the nonzero seed values, for integer 1≤s<b. An ordinary polynomial
root count yields the inverse-only bound

    deg U ≥ as+min(a,b−s)−1.

The joint inverse and zero flag obey the stronger bound

    J ≥ as+min(a,b−s−1).

For the latter, if J<a(s+1), averaging the flag over the norm kernel
gives a Boolean seed flag of degree at most s. Its support, including
zero, is at most 2^(b−s). Equality in the Reed–Muller minimum-weight
bound forces this support to be a codimension-s linear subspace and
exhausts the entire error budget. The fixed-space bound then applies.

Consequently the exact global joint optimum is **D_flat** whenever

    a≥b−s−1.

The inverse-only optimum is D_flat under the slightly stronger
condition a≥b−s. These statements optimize all seed failure sets and
all wrong output values in the norm-cover family. They also cover
initially nonsymmetric words if their charged error allowance is a
complete union of norm fibers: weighted subgroup averaging puts the
inverse into the displayed norm form without increasing degree.

The charged object is the full allowed cover. An actual sparse error
set inside a much larger cover does not meet the same hypothesis.
A direct GF(16) control shows averaging increasing actual errors from
one to five inside the same allowed fiber. Expected full-cover budgets
and uniform nonzero scaling give the corresponding randomized statements.
[Quantifiers and elementary minimum-weight proof](spectrum.md)

## What the finite and nonlinear tests establish

The small-field solver determines exact inverse-only, joint, and
erasure minima for 39 parameter triples with b=2,3,4 and a=2,3.
Weighted values sometimes improve the number of correct fibers, but
every strict joint gain in that grid occurs below half success. None
is evidence for the intended high-precision improvement.

The first targeted gap is a=2,b=5,s=1: the proved joint lower bound
is four, while the erasure construction needs five. The checker
enumerates all 32,768 pinned quadratic seed flags. Among them, 23,622
have support size at most sixteen, in 762 multiplicative-scaling
orbits. **None supports a degree-four inverse whose errors are all
inside that flag's support.** A sixteen-point flag uses the full
budget and is therefore ruled out. Flags of size eight or twelve
could still coexist with additional inverse-only errors; such enlarged
covers were not enumerated. [Exact finite scopes](finite.md)

One concrete way to obtain nonlinear support also fails. Let the
residual be a weighted sum of r products of independent binary trace
forms, plus an arbitrary field-valued affine function. A Moore-matrix
and alternating-form argument forces

    deg U≥2a+b−r−2,       2r≤b.

For two products at a=2,b=5, the argument extends to dependent factors.
At inverse degree four the whole ansatz succeeds on at most 8/31
nonzero seed values. Its attractive 18/31-success support pattern
requires degree at least five. A checked example attains degree five
with a degree-four flag and thirteen bad fibers; a Boolean norm
construction at that same cap has only eleven. This is sharpness of
the restricted obstruction, not an improved global approximation.
[Construction attempt and proof](construction.md)

## Decision and next frontier

Park arbitrary reweighting of the fixed norm-subspace construction,
and park the two-product construction as a way to close the first
remaining degree gap. The binary-projection shortcut is also invalid.

The open region is a<b−s−1, which includes the square-root-precision
parameters a=u,b=u^3,s=u². A better construction there needs a different
failure geometry and must respect the flag as well as the weighted
inverse spectrum. In the first finite gap, a surviving degree-four
pair would need a smaller flag support plus additional inverse-only
error fibers, and a seed outside the tested two-product ansatz. That
is a precise next object to construct or rule out. The larger question
is whether such distinct error sets can produce a succinct family
below the existing O(sqrt(ks)) erasure degree scale.

The full aligned-chain bound from 055 and the general O(d+log k)
compiler converse in [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
retain their previous status. This session establishes no new full
verifier construction. [Sources and barrier scope](barrier-audit.md) ·
[Execution and internal review](log.md)
