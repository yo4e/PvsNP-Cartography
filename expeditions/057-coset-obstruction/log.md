# December 9, 2026 JST — one approved session

The explorer work split into a support obstruction, exact coset
frontiers, and norm constructions. The root reviewed the deductions
and scripts; separate bounded reviews checked the norm construction
and the unit-circle interpolation and erasure classification. This internal adversarial
pass led to explicit treatment of the zero mask, the degree range of
the moment equations, and the existential quantifier on optimal
erasure supports. The complete-coset-cover budget was retained
throughout, with a counterexample to replacing it by actual error
density before averaging.

Each script emits deterministic JSON. Run it from this directory with
Python 3, both normally and with `python -O`. The output must match the
named archived file byte for byte. Explicit exceptions, rather than
optimization-sensitive assertions, enforce the checks. The local
ordinary and optimized runs all completed successfully, with empty
standard error and exact archived-output equality.

| Program | Archived output | Scope |
| --- | --- | --- |
| [check_obstruction.py](check_obstruction.py) | [obstruction-results.json](obstruction-results.json) | 68,584 pinned invariant flag tables for dimensions 2 through 10 and odd quotient orders 3 through 15 that divide the field order. For the 65 tables below half degree, all applicable distinct-translate intersections are checked, including 17,241 nonconstant products. Separate controls test the strict degree boundary, sharp pair bounds, and enlargement of actual support under averaging. |
| [check_unions.py](check_unions.py) | [unions-results.json](unions-results.json) | Six complete support censuses through five cosets, all invariant erasure-mask spaces for those cases, 920 independent full additive-syndrome comparisons, the global GF(256) erasure census, 45 unit-circle row sets, and six full-field Lagrange constructions through 4096 inputs. |
| [check_lift.py](check_lift.py) | [lift-results.json](lift-results.json) | Every proper nontrivial subspace orientation for (k,b)=(4,2),(6,2),(6,3),(8,4), three named subspaces for (12,4), and an identity-extension control (4,4). Full-field ANF and spectral degrees, norm-fiber sizes, and a compact evaluation formula are compared. The formula is checked on all inputs for k≤8 and five named inputs at k=12. Boundary controls cover s=b and the subfield/full-field trace distinction. Large-dimension rows are symbolic parameter checks. |

The inherited code dependencies are
`056-reciprocal-density/check_frontier.py`,
`056-reciprocal-density/check_joint.py`, and
`050-uniform-recursive-degree/recursive_geometry.py` in the sibling
expedition directories. The first provides the field and cyclic-mask
implementation; the latter two provide a separately derived binary
syndrome-span test. No third-party numerical package is required.

Every all-size assertion in the [conclusion](conclusion.md) has a
written proof. Finite enumeration establishes only its stated finite
optima. The main lower bound is an internally reviewed deduction,
not a new proof-assistant result or external mathematical acceptance.
Novelty remains unknown. [Source and barrier audit](barrier-audit.md)

The publishing check re-fetches the immutable commit into a fresh
checkout, compares every changed file and all three inherited code
dependencies, and reruns the six ordinary/optimized executions there.
The resulting commit, replay outcome, and frontier update are recorded
on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40), with
the issue and comment read back after writing. Issues 8 and 15 retain
their separate external semantic-review remit. This session's approval
does not authorize another nightly session.
