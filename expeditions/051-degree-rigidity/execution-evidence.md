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
immutable comparisons are recorded separately below once performed.

## Immutable implementation replay

Pending at the implementation snapshot: commit creation, branch update,
re-fetch of every implementation file and Git blob hash, and replay from
those retrieved bytes. The subsequent evidence commit will replace this
paragraph with the observed commit, comparisons and replay outcomes.
No result is promoted on the basis of this pending step.

## Independence and limits

All authors and the skeptical branch share a model family and exchanged
findings. The written proofs received an explicit adversarial pass;
finite calculations received separately written controls and actual
replays. Those are useful but do not constitute external mathematical
acceptance, a second proof kernel, a novelty assessment, or a general
proof from finite enumeration. The general Issue #40 converse remains open.
