# Execution evidence — Expedition 050

## Local verification completed before the implementation commit

All three archived suites ran in ordinary Python and with `python3 -O`.
All six processes exited zero, emitted valid JSON, had empty stderr, and
matched their saved result bytes. Checks use explicit `require` functions;
optimization does not disable them. Exact commands, interpreter details,
source hashes, result hashes and elapsed times are in
[local-execution.json](local-execution.json).

| Program | Ordinary / optimized seconds | Saved result SHA-256 |
| --- | --- | --- |
| `check_leaf_predicate.py` | 5.94345 / 5.933306 | `94d942342af989c549377d7e9b2d950759736f507f425c7b7041c3ef030838fc` |
| `check_recursive_degree.py` | 19.256623 / 19.189253 | `33c93d597d105710099ea2ece9bc87344f4f27c457fd0134d7046b195e3ff7d7` |
| `check_recursive_geometry.py` | 23.890699 / 24.700123 | `84b93cc06a0b25d79091ce4367dbcc2f46d7c09edd0d90578912c5bec3d5b905` |

Run each check without arguments from this directory. The leaf checker
accepts optional `--repo-root` and `--output`; the geometry checker accepts
`--output`. The degree checker prints deterministic JSON. All programs use
the standard Python library. The geometry base-modulus search is explicitly
a finite fixture mechanism; the general field construction assumes the
source base-field representation is supplied.

The geometry module provides actual field arithmetic and public plans.
Numeric Euclidean and symbolic triangular q-adic expansions are separate
implementations but share that field/geometry. The leaf checker independently
implements the small GF(4) control and explicitly reuses Expedition041 for
the actual larger fixture. This is not an independent complete PCP compiler.
See finite-controls.md and internal-review.md for exact evidence boundaries.

## Immutable implementation readback and replay

The implementation commit is
[`4d8bb3c519be37d1c1956aa22acb2cefe9ee5d24`](https://github.com/yo4e/PvsNP-Cartography/commit/4d8bb3c519be37d1c1956aa22acb2cefe9ee5d24),
with tree `81fc069ef85aba210c7286c6e06d623a247ba6ca` and parent
`d56c9f3147b220afb4f5999b7e149c966d2017e2`. The branch update used that
expected parent and did not force the ref.

All 23 implementation files were fetched again at that exact commit through
the GitHub file API and matched to the intended UTF-8 content. A Git fetch
then supplied the actual objects: every blob's bytes matched the local file
and every computed Git blob SHA matched the API's SHA. Commit parent and
tree were checked separately.

A Git archive extracted from that immutable commit was executed outside
the working repository. All three suites again passed normal and optimized
Python, with empty stderr and byte-for-byte stored-output equality:

| Program | Immutable ordinary / optimized seconds |
| --- | --- |
| `check_leaf_predicate.py` | 6.089776 / 5.983435 |
| `check_recursive_degree.py` | 18.86323 / 18.720119 |
| `check_recursive_geometry.py` | 23.988031 / 23.327934 |

This gives 12 successful recorded executions across local and immutable
phases. [remote-readback.json](remote-readback.json) records the API checks,
Git blob/byte/SHA-256 checks, snapshot, source hashes and all six immutable
execution records. All recorded source hashes were compared again against
the current files before preparing this evidence update. The record commit
changes no program or saved mathematical result from the implementation.

[Issue #39](https://github.com/yo4e/PvsNP-Cartography/issues/39) is closed
as completed, with
[completion comment](https://github.com/yo4e/PvsNP-Cartography/issues/39#issuecomment-7257954749).
[Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40) records the
robust converse/actual-failure frontier. Both issue states and the exact
new issue/comment bodies were re-fetched and verified. The final record
commit and its file bytes are re-fetched before the completion report.

## Mathematical evidence boundary

The general claims have written arguments and internal adversarial passes.
The finite controls do not replace those arguments. There is no new Lean
acceptance, CI claim, independent external review, novelty claim or general
complexity separation.
