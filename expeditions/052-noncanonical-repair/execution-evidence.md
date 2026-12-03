# Execution evidence — noncanonical repair and the necessary degree cost

Session: December 3, 2026 JST. Base commit:
`2d1f0a1414c6d2d50529c7b5be9a360f17ac4fd1`.

## Final local validation

The research lead read all four programs and their proof-to-output mappings.
Eight final local executions, normal and python -O for each program, exited
zero with empty stderr and output byte-identical to the archived JSON.
Source hashes were checked unchanged across execution. The actual commands,
interpreter, platform, start times and all digests are in
[local-execution.json](local-execution.json).

| Program | Normal seconds | Optimized seconds |
| --- | ---: | ---: |
| check_obstruction.py | 1.442603 | 1.323506 |
| check_derivative_chain.py | 2.718069 | 2.917503 |
| check_source_closure.py | 0.036645 | 0.102049 |
| check_global_anf.py | 0.278703 | 0.469583 |

These are concurrent execution observations, not timing benchmarks. Earlier
exploratory and branch executions are additional runs, not included in this
final-validation count. [finite-controls.md](finite-controls.md) specifies the
exact mathematical coverage, including the small-case padding counterexample.

No Lean or Lake executable was available locally. No new Lean, proof-kernel,
or GitHub Actions run is reported. All finite checks use explicit exceptions;
optimization does not remove their checking logic.

## Actual write probe

The connected GitHub write stored the initial orientation in blob
`1cb6e4cdfbb3d98ed10f21dba854370203ed9968`. This demonstrated object writing;
it is not by itself a successful branch commit or completed publication.

## Immutable implementation verification

Implementation commit:
[dd338a4dc13611f17a479fa1bd8eca85b6847777](https://github.com/yo4e/PvsNP-Cartography/commit/dd338a4dc13611f17a479fa1bd8eca85b6847777).
Tree: `53d8894ffd6b44b05705d450029b7f05e7421536`. Its sole parent is the base commit above.
The non-forced main update used the expected old head and succeeded; main
was then retrieved at this implementation SHA.

All **24** changed implementation files were retrieved through the GitHub
connector at the immutable commit. Each content matched the submitted UTF-8
bytes and each returned Git blob SHA matched the locally computed
SHA1("blob "+byte_length+NUL+content). The actual commit metadata matched
its parent and tree. [remote-readback.json](remote-readback.json) preserves
paths, byte counts, SHA-256 and Git blob comparisons.

The retrieved contents were written to an isolated replay directory and
checked again against both hashes before execution. All eight normal/-O
runs from those retrieved bytes exited zero, emitted no stderr and matched
the result JSON from the same immutable commit exactly.

| Program | Normal seconds | Optimized seconds |
| --- | ---: | ---: |
| check_obstruction.py | 0.821057 | 2.190071 |
| check_derivative_chain.py | 3.434179 | 2.711763 |
| check_source_closure.py | 0.052297 | 0.094274 |
| check_global_anf.py | 0.466036 | 0.357648 |

[remote-execution.json](remote-execution.json) preserves the actual commands,
interpreter, timing and output digests. Combined with final local validation,
these are **16** recorded successful stored-output-equal executions. They are
local executions of retrieved GitHub content, not GitHub Actions jobs.

## Issue and final record verification

Issue #40's body was updated with the all-proof degree cost, affine-chain
limit, positive closed subcase and remaining frontier. It remains open.
[Progress comment 7380024627](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7380024627) was added.
The entire replacement body, open state, comment ID and entire comment body
were retrieved again and matched. Issues #8 and #15 were not changed.

The following record commit changes evidence, current summaries and logs
only. None of the four tested programs or four results changes. Its files,
the eight tested artifacts and final main head are retrieved before the
completion report. The pending text in the implementation snapshot is
historical and is superseded by these completed observations.

## Independence and result boundaries

The constructive, source and skeptical branches share a model family and
exchanged findings. The lead supplied the cubic graph refinement and an
independent coefficient implementation; source review found and corrected
its small-case output-label defect. This is useful internal semantic and
computational checking, not independent external acceptance.

The written claims are conditional on the specified source/compiler
hypotheses. Finite enumeration does not establish arbitrary-size quantifiers.
General robust repair, a matching factor-three upper construction, realization
inside a particular machine-reduction image and novelty remain unresolved.
