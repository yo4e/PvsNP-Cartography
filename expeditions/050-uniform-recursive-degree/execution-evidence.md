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

## Immutable readback and replay

Pending the implementation commit at this stage. Commit identities, API
and Git blob checks, immutable replay and Issue readbacks are recorded in
the following evidence update only after those operations succeed.

## Mathematical evidence boundary

The general claims have written arguments and internal adversarial passes.
The finite controls do not replace those arguments. There is no new Lean
acceptance, CI claim, independent external review, novelty claim or general
complexity separation.
