# Sources, quantifiers, and adversarial checks

The norm, trace, canonical field-polynomial representation, and equality
between Boolean degree and maximum binary exponent weight are standard
ingredients. Their role here is to assign an exact cost to a non-Boolean
seed, not to assume that projecting it to a bit preserves that cost.
[Carlet, Boolean Functions for Cryptography and Coding Theory,
Proposition 6](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=63)

The vanishing polynomial of a binary subspace is linearized and has a
nonzero coefficient of Y. These classical facts are stated explicitly
in Definition 2 and Lemma 1 of Ben-Sasson, Etzion, Gabizon and Raviv,
Subspace Polynomials and Cyclic Subspace Codes, arXiv:1404.7739v3,
printed page 3. The weighted support identity in this expedition
combines those facts with the Fourier coefficients of the seed.
[Primary paper](https://arxiv.org/pdf/1404.7739#page=3)

The minimum Hamming weight of a nonzero degree-at-most-s Boolean
function on b bits is 2^(b−s). Equality characterizes indicators of
affine subspaces; the pin at zero makes such a support linear.
Carlet's Theorem 8, printed page 177, supplies that characterization.
It is the classical input to the sharper joint bound, where the zero
flag reaches the minimum possible support size. The spectrum note
also gives the required argument directly.
[Primary monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=177)

Carlet's work on sums of the inverse over affine and linear subspaces
is a close predecessor to the earlier 056 flat-support obstruction.
The 2025 journal paper studies sum-freedom and subspace-polynomial
coefficients. Its target is not the weighted norm-fiber approximation
cost optimized here. The shared algebra should nevertheless prevent
the elementary subspace facts from being presented as discoveries.
[Carlet, Designs, Codes and Cryptography 93, 1237–1254](https://doi.org/10.1007/s10623-024-01531-6)

Searches covered subspace polynomials, weighted finite-field inversion,
higher-order nonlinearity of the inverse, and probabilistic degree of
inversion. Scalar trace nonlinearity measures the error of one output
bit, whereas the notebook charges simultaneous correctness of the
whole field symbol and the zero flag. Those objectives cannot be
interchanged without a reduction. The combined optimization results
and specific finite comparisons retain novelty-unknown status.

## Attacks that affect the statement

An E-linear map from F to E fixing 1 preserves the seed exponent set
and successes. A binary linear map need not preserve the weighted
cost after division by x: its trace expansion can introduce rotations
whose trailing zero counts are larger. A claimed Boolean reduction
must pay this difference. All output coordinates are sampled as one
shared word; input-dependent choices of coefficients are not allowed.

The norm extension degree is at least two. This makes all lifted
inverse exponents positive and avoids a correction at zero. The
case of zero errors has a separate flag of full degree; the stated
precision interval is 1≤s<b. Errors are measured on the nonzero
inputs, with the additional origin pin treated explicitly.

Subgroup averaging preserves a cover made from complete norm fibers,
but may enlarge a nonsymmetric word's actual error set inside it.
The lower bounds charge that full cover before averaging. The fixed
subspace theorem optimizes arbitrary wrong values on that prescribed
cover; the global precision theorem allows the seed cover to vary.
The finite experiments state separately whether all supports were
examined or a restricted flag-support family was tested.

The quadratic trace-product obstruction uses independent binary
linear forms. Diagonalizing a general field-valued quadratic form
over E does not guarantee such a binary factorization. It therefore
does not classify every field-valued quadratic seed.

## Relation to the complexity target

These are degree statements about an explicitly defined field-function
primitive. No step establishes a complexity-class relation for arbitrary
common oracles, a large constructive property useful against general
circuits, or a separation under algebraic oracle access. Relativization,
Natural Proofs and algebrization remain the broad constraints in the
[barrier map](../../map/BARRIERS.md). The analysis supplies neither a
barrier escape nor a new full proof tuple for the compiler in Issue 40.
Any improved primitive would still need its own shared-row construction,
actual-failure accounting and coefficient-description costs.
