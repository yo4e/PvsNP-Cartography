# Barrier and scope audit

## Exact target

The objects are finite-field seeds `G:GF(2^b)->GF(2^(ab))`, pinned by
`G(0)=0`, and their norm reciprocals. The intended statements relate
Boolean degree to output-span dimension, scalar components, and a specified
quadratic product representation. Parameters may grow, but the model and
representation hypotheses remain part of every conclusion.

## Relativization

These are algebraic statements about explicitly represented finite functions,
not a separation between oracle complexity classes. They provide no step
converting the original verifier question into a conclusion valid for
arbitrary machines. No nonrelativizing step or escape from Baker–Gill–Solovay
is claimed. A future compiler consequence must still state its machine and
oracle conventions.

## Natural Proofs

The tests inspect explicit coefficient tables and binary product
representations. We have not defined and proved a constructive, large
property useful against general Boolean circuits. In particular, the number
of products of binary affine forms in a quadratic representation is not
automatically the unrestricted circuit size or multiplicative complexity of
an arbitrary circuit. No usefulness or largeness theorem, and no escape from
the conditional Razborov–Rudich barrier, is supplied.

## Algebrization

Subspace annihilators, Frobenius rotations, and alternating forms are
algebraic tools. Their use does not identify a nonalgebrizing step in the
Aaronson–Wigderson sense. No complete class-separation argument is present
to which their asymmetric oracle-access criterion could yet be applied.

## Other material boundaries

- Degree means the actual algebraic degree on the full binary cube, not
  ordinary univariate degree.
- Complete norm-fiber cover guarantees are preserved by weighted averaging;
  arbitrary actual-error cardinality and output rank of an original
  nonsymmetric word need not be preserved.
- Output rank is measured for the specified seed after any averaging or
  retraction. The seed and its residual have equal spans only under the
  stated additional condition, such as the existence of a success.
- The scalar-flat corollary requires an actual flat scalar component.
  Independent amplitudes suffice to expose a component; dependent amplitudes
  can merge or cancel flats.
- The quadratic-product theorem permits dependent amplitudes but requires
  a nonzero quadratic part and binary-valued factors. It does not count one
  multiplication of arbitrary field-valued functions as one permitted product.
- Finite certificates and bounded sampling corroborate the written arguments;
  they are not Lean verification, external review, or a general optimum search.

Disposition: a useful restricted-model investigation with its general
complexity bridge unresolved. Existing barrier obligations remain intact.
