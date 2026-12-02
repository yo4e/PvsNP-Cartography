# Exact controls and what each can falsify

December 2, 2026 JST. All three programs use only the Python standard
library, deterministic enumeration or explicitly seeded controls, and
`require` checks that remain active with `python -O`. The general
mathematics is in the separate proof files. These outputs are not an
exhaustive proof about arbitrary dimensions or full recursive witnesses.

## Additive-code rigidity: GF(8)

Run `python expeditions/051-degree-rigidity/check_degree_rigidity.py`.
The output is [degree-rigidity-results.json](degree-rigidity-results.json).

The strict RS cutoff is four. All 4,096 codewords are enumerated, and
their minimum nonzero symbol support is five. Their vectorial Boolean
degrees are zero for eight words, one for 504, and two for 3,584.
The checker tests translation/difference closure under all three
generating directions for every codeword, and compares every codeword
with every constant function.

For affine approximation, all 4,096 vectorial affine functions are
enumerated. Subtracting the constant, linear and squared univariate
terms is a Boolean-affine isometry that preserves the RS code. The
checker verifies this decomposition for every codeword, then exhausts
all affine candidates for each of the seven nonzero cubic-coefficient
representatives. Thus this is an exact quotient of the stated search,
not a sample of promising affine candidates.

Every nonaffine codeword has nearest affine symbol distance **four**.
The derivative argument guarantees only `ceil(5/4)=2`; the calculation
therefore prevents an unjustified optimality claim. For each representative
the checker also evaluates the actual second derivatives and the union
of shifted error supports.

Two mutants preserve the hypotheses that matter. The linear code
`{0,1+delta_0}` is not translation-closed and violates the proposed
bound if that condition is omitted. Also, `X^4` over GF(8) is Boolean-
linear but lies outside RS(<4), so the candidate cannot silently be
treated as a codeword to use the full RS distance without derivatives.

## Structured source: exact shifts, signs and witness freedom

Run `python expeditions/051-degree-rigidity/check_source_stability.py`.
The output is [source-stability-results.json](source-stability-results.json).

The program exhausts dimensions zero through three, every split into
free/type coordinates, every Boolean function, every full-source shift
triple and every sign triple. This gives 4,219,408 residual cases and
262,848 finite-difference pair checks. It verifies the same-polynomial
factorization, the degree bound, the dimension cap and minimum support.

Seven named complete source systems have 29,970 polynomial/satisfying-
witness pairs. They test the actual incidence counts, strict exactness
threshold, integer rounding, minimum over all witnesses, type-only and
zero-dimensional cases, unused source rows and tautologies. A source
may have a chosen degree-three witness while also admitting a constant
witness; the minimum is kept at zero in that control.

The explicit sharp support family is checked through d=4. Its proof is
the symbolic identity in source-stability.md; these cases distinguish the
corrected formula from the preliminary excess-support construction.
An illegal constant-address query breaks the injectivity charge. A valid
many-type concentration example shows why the global incidence bound
cannot silently discard the type factor.

These are structured-template checks. They do not establish that every
template is an output of a specified machine reduction, or that the
source-distance constant is sharp.

## Fixed wrong A root: source residual over GF(16)

Run `python expeditions/051-degree-rigidity/check_fixed_root.py`.
The output is [fixed-root-results.json](fixed-root-results.json).

The source requires `w(a)=1` on `H0={0,1}`, and the separate range term
is retained on the other coset of `H={0,1,2,3}`. The canonical candidate
`A=1+X` gives source values `(1,0)` and fails one source clause. All
65,536 B-code polynomials of ordinary degree below four are evaluated.

| Quantity | Exact count out of 16 field sites |
| --- | ---: |
| Minimum outer residual failures among all B codewords | 9 |
| Ordinary-degree root-count lower bound | 9 |
| Canonical quotient outer failures | 13 |
| Off-H reciprocal word outer failures | 1 |
| Reciprocal word distance from the whole B code | 9 |

The inverse after Z_H has Boolean degree two on its rank-two image.
The numerator has Boolean degree two; the reciprocal word degree four.
An explicit nearest B-codeword is stored. A collection of 261 arbitrary
words, including all one-cell nonzero changes of the reciprocal and
16 words from `random.Random(20261202)`, satisfies the exact outer-failure
plus B-distance tradeoff. Packed symbol Hamming counts are checked against
direct scalar comparisons for every B codeword.

This tiny field has `D_max=7`, so its quarter-field margin is **false**.
It uses the actual positive margin `g=9/16`, not the general 050 constant
`g>3/4`. The checker does not execute the recursive verifier or enumerate
all B words, gate tuples or pin tuples. Its purpose is to separate outer
cancellation, Boolean degree and RS proximity with the actual source
residual formula.

## Execution provenance

The lead inspected all three programs and the proof-to-quantity mapping.
Ordinary and optimized executions from the final local source, with exact
stored-output comparisons and fingerprints, are recorded in
[local-execution.json](local-execution.json). Immutable GitHub retrieval
and replay are recorded separately in [execution-evidence.md](execution-evidence.md).
Repeated execution is replication of these computations, not independent
mathematical semantics, Lean acceptance or a new CI result.
