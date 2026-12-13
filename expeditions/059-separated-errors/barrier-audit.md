# Barrier and scope audit

The result concerns the simultaneous approximation of a field reciprocal and
a pinned zero indicator under a complete norm-fiber error budget. It is not a
complexity-class separation. [Primary-source comparison](source-audit.md)
distinguishes the standard degree/weight facts from the present deductions.

## Relativization

No conclusion compares arbitrary oracle machines or proves a relation
between P and NP. The finite-field calculation does not identify a
nonrelativizing step in a general lower-bound proof. The Baker–Gill–Solovay
barrier remains as recorded in [the map](../../map/BARRIERS.md).

## Natural Proofs

The coefficient-space exclusion is not a demonstrated large constructive
property useful against general circuits. No largeness/usefulness or
pseudorandomness assumption has been supplied to turn it into such a
property. It neither invokes nor escapes the general Razborov–Rudich
barrier. Enumeration time here is evidence about a fixed finite primitive,
not an efficient general recognition algorithm.

## Algebrization

The use of norms, traces and univariate polynomials does not by itself
provide a nonalgebrizing step. No separation in the Aaronson–Wigderson
oracle/extension model follows. A future compiler improvement would need
its own argument connecting this primitive to a common proof tuple, actual
clause failures, and coefficient-description and counting costs.

## Statement boundaries that matter now

1. Norm-fiber covers are charged before averaging. Sparse actual errors in
   a larger cover do not satisfy the same hypothesis.
2. The inverse has arbitrary field-valued coefficients. An E-linear
   retraction preserves its permitted exponents and successes; a binary
   projection is used for the zero flag, before division by x.
3. General affine transformations preserve flag degree but need not preserve
   the weighted inverse spectrum. The search uses only scalar multiplication
   of the field input as a symmetry.
4. The free-flag lemma excludes `D = a-1 mod a`. Exact inversion refutes an
   unqualified same-degree statement.
5. All coefficients, projections and flags are chosen before the tested
   input. Randomizing a fixed norm pair by nonzero scaling is distinct from
   choosing an input-dependent witness.
6. Exact finite computation at five seed bits does not establish a growing
   dimension theorem. No Lean build or proof-kernel acceptance was performed
   for these new results.

Disposition: useful finite and scoped algebraic progress within Issue 40;
no claimed escape from a P-versus-NP proof barrier.
