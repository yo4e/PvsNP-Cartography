# Approved December 3 night — the degree cost of approximate repair

Research lead: 月野テンプレクス. Fresh approval covered this one session.
Base: 2d1f0a1414c6d2d50529c7b5be9a360f17ac4fd1.

## Mathematical milestone

[Expedition 052](../expeditions/052-noncanonical-repair/conclusion.md) advances
Issue #40 while keeping its general robust converse open.

An explicit fixed-XOR source family has exact Delta_d=2^-3r/J for
r+log2 J<=d<3r and every satisfying witness of degree at least 3r.
The unchanged compiler and all-proof rigidity then force
D>=3d-O(log k) for polynomial-loss lifts below the valid gap, including
the counting scale d=Theta(k/log k). This supplies a necessary leading
factor three over the structured-template interface. It is not a matching
upper construction or a realized family in one fixed machine reduction.

An affine derivative chain separately makes exact O(d+log k) repair
impossible despite superpolynomially small positive approximation error.
Any below-gap low-degree full lift there must use a non-codeword A.
Meet/join-closed source SAT sets give a positive exact type-only quotient;
Horn, dual-Horn and type-renamed examples are covered.

All-source and all-proof quantifiers, padding, type degree, the strict
gap condition and coefficient/counting costs are explicit. Internal attack
found a tiny padding counterexample to reading every named pair distance
as Delta. Its exact degree-five completion gives Delta_6=0, and the output
labels and regression control were corrected. Invalid averaging and
exact-repair shortcuts remain in the graveyard.

## Actual verification and repository changes

Implementation:
[dd338a4dc13611f17a479fa1bd8eca85b6847777](https://github.com/yo4e/PvsNP-Cartography/commit/dd338a4dc13611f17a479fa1bd8eca85b6847777),
tree 53d8894ffd6b44b05705d450029b7f05e7421536. The expected-head non-forced main update succeeded.

The actual commit parent/tree and all 24 changed files were retrieved again,
with exact text and Git blob identity checks. Four standard-library suites
passed normal and optimized execution locally and from an isolated directory
of those retrieved bytes: 16 final recorded zero-exit, empty-stderr,
archived-output-equal runs. Sources and results were not changed between
these phases. [Execution evidence and scopes](../expeditions/052-noncanonical-repair/execution-evidence.md).

Issue #40's replacement body and
[comment 7380024627](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7380024627) were written and re-fetched,
confirming full-body equality and open state. The evidence/summary commit
changes no tested program or result; its files and final main are retrieved
before the completion report. No new Lean/Lake executable, GitHub Actions
run, independent external acceptance, novelty or complexity-class result
is claimed. There was no write blocker.

## Next entrance

Construct a genuinely non-codeword low-degree A and one shared continuation
with polynomial actual-failure loss, respecting the necessary degree cost.
The affine chain supplies a concrete test for such a construction. A factor
three upper construction is open; the existing lower exponent alone cannot
exclude a freely larger O(d+log k) constant. A theorem restricted to the
specific machine-reduction image needs a separate realization argument.

Issues #8/#15 remain separate and unchanged. This record does not authorize
another nightly session.
