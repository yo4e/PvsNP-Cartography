# Execution evidence — degree rigidity and source thresholds

Session: December 2, 2026 JST. Base commit:
`7789df43ae3664d577f28e67d92bc258864bbd6b`.

## Final local programs

The research lead inspected all three source files, their deterministic
outputs and their proof-to-quantity mappings. The six final local runs
completed with exit code zero, empty stderr and byte-identical archived
JSON output, under both ordinary Python and `python -O`.

| Program | Archived exact output | Normal seconds | Optimized seconds |
| --- | --- | ---: | ---: |
| `check_degree_rigidity.py` | `degree-rigidity-results.json` | 0.314366 | 0.494884 |
| `check_source_stability.py` | `source-stability-results.json` | 1.150929 | 1.260730 |
| `check_fixed_root.py` | `fixed-root-results.json` | 5.039493 | 4.916416 |

Commands, actual interpreter/version, start times, source/output SHA-256
digests and results are in [local-execution.json](local-execution.json).
Timings are concurrent execution observations, not benchmark claims.
The exact mathematical coverage is in [finite-controls.md](finite-controls.md).

The programs use no third-party package. Checks use explicit exceptions,
so the optimized runs do not silently disable the validation logic.
No Lean/Lake executable was available locally. No new Lean or GitHub
Actions execution is reported.

## Connected write check

The authenticated repository metadata reported push permission. A real
write stored the degree-rigidity JSON as Git blob
`c5520b8df6ce83dfb506184ad1808b9f1e2d25ad`. That object alone is not
a claim that a branch commit succeeded; the implementation commit and
immutable comparisons are recorded separately below.

## Immutable implementation replay

Implementation commit:
[`d6d5f21e493cb5c15367ded9cb663a55c6cf2852`](https://github.com/yo4e/PvsNP-Cartography/commit/d6d5f21e493cb5c15367ded9cb663a55c6cf2852).
Tree: `ca8a0960ebab3b6d3a4679c3bfea03836d5c1a71`.
Its sole parent is the starting commit above. The non-forced main update
used the expected old head and succeeded; main was then re-fetched at
this implementation SHA.

All **21** changed implementation files were independently retrieved
through immutable GitHub file URLs. Every text matched the submitted
UTF-8 bytes, and each returned Git blob SHA matched the locally computed
`SHA1("blob "+byte_length+NUL+content)`. The actual commit metadata
matched the parent and tree. [remote-readback.json](remote-readback.json)
preserves every path, byte count, SHA-256 and Git blob comparison.

Those retrieved bytes were written into an isolated replay directory,
then checked again against both hashes before execution. All six
ordinary/optimized executions passed with zero exits, empty stderr and
exact equality to the result JSON retrieved from the same immutable
commit. Their elapsed seconds were 0.297002/0.356510 for rigidity,
1.086825/1.246124 for source stability and 5.251028/5.062811 for the
fixed-root control. [remote-execution.json](remote-execution.json)
contains the actual commands, interpreter, times and output digests.

Across the local and immutable phases there were **12** successful
stored-output-equal executions. These are local replays of immutable
GitHub bytes, not GitHub Actions jobs or a new proof-kernel execution.

## Issue and record verification

Issue #40's body was updated with the three scoped results and the
noncanonical-A frontier. It remains open. Progress
[comment 7347602781](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7347602781)
was added. The issue and comments were then re-fetched: the open state,
entire replacement body, comment ID and entire comment body matched.
Issues #8 and #15 were not changed.

The following record commit changes evidence, logs and current-summary
documents only. It changes none of the three tested programs or their
result JSON. Its files and final main head are re-fetched before the
completion report. The implementation snapshot's pending-evidence text
is historical; the completed observations above supersede it.

## Independence and limits

All authors and the skeptical branch share a model family and exchanged
findings. The written proofs received an explicit adversarial pass;
finite calculations received separately written controls and actual
replays. Those are useful but do not constitute external mathematical
acceptance, a second proof kernel, a novelty assessment, or a general
proof from finite enumeration. The general Issue #40 converse remains open.
