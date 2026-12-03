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

Pending in this implementation snapshot. Before reporting completion, the
lead will create the coherent implementation commit, update main with an
expected-head lease, retrieve the actual commit and all changed files by
immutable reference, compare UTF-8 contents and Git blob identities, and
execute the four programs from those retrieved bytes against their retrieved
result files. Actual outcomes will replace this paragraph in a subsequent
record commit. No successful remote replay is claimed here in advance.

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
