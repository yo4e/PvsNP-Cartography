# December 11, 2026 JST — weighted norm seeds

One fresh approval authorized this session. Explorer branches examined
the arbitrary seed spectrum, exact finite support feasibility, and
nonlinear trace-product constructions. The root derived the fixed-space
vanisher identity and reviewed all three implementations. Separate
same-model passes checked the joint minimum-weight argument and the
quadratic construction obstruction. These are internal semantic checks,
not external mathematical acceptance.

The adversarial passes corrected the wording of the quadratic ansatz
to exclude higher-degree summands, made the inverse averaging argument
explicit, and distinguished E-linear projection from binary projection.
The finite search records when an optimal level stops at its first
witness and which larger flag covers remain unsearched. A same-degree
Boolean comparator prevents mistaking a sharp restricted example for
an improved approximation.

Each program emits deterministic JSON. Run with Python 3 normally and
again with `python -O`; both outputs must match the archived bytes.
Explicit exceptions remain active under optimization.

| Program | Archived result | Finite scope |
| --- | --- | --- |
| [check_spectrum.py](check_spectrum.py) | [spectrum-results.json](spectrum-results.json) | 135 seed coefficient vectors, 328 arbitrary-amplitude examples on every proper nonzero seed subspace in the stated small dimensions, all 32,904 pinned Boolean flags through four seed bits, and 462 root-threshold parameter triples. Truth-table degree, projection, origin and weighted-averaging controls are separate. |
| [check_weighted.py](check_weighted.py) | [weighted-results.json](weighted-results.json) | Exact optima for 39 triples, independent GF(4) truth-table and GF(8) coefficient enumerations, 536 subspace orientations, the complete pinned quadratic-flag census at b=5 with its explicitly restricted cover test, and the 1,024-seed erasure comparator at degree five. |
| [check_construction.py](check_construction.py) | [construction-results.json](construction-results.json) | Three named r-pair examples and a sharp GF(1024) example; every nonzero ambient-field weight for three named factor configurations; rank-one functionals and scope counterexamples. Direct full-field ANF degrees are compared with recovered seed spectra. |

All-size statements have written deductions. The finite tables certify
only the enumerated parameter regions and supports. The coefficients
chosen for the arbitrary-amplitude controls use fixed recorded seeds;
those examples do not replace the unrestricted coefficient proofs.
No unbounded exhaustive computation or new proof-assistant acceptance
is claimed. Novelty remains unknown.

The inherited Python dependencies are `056-reciprocal-density/check_frontier.py`,
`056-reciprocal-density/check_joint.py`, `057-coset-obstruction/check_lift.py`,
`057-coset-obstruction/check_unions.py`, and
`050-uniform-recursive-degree/recursive_geometry.py` in sibling expedition
directories. They use only the standard library. Each new script also
disables bytecode generation before importing inherited modules.

The publishing check compares the immutable GitHub commit, parent and
tree with the submitted snapshot. A fresh checkout must reproduce every
changed file and all inherited code dependencies, then rerun all three
programs in ordinary and optimized modes with archived-output equality.
The completed replay outcome and current frontier are recorded on
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40), and its
body and progress comment are fetched again after writing. This session
does not authorize another nightly run.
