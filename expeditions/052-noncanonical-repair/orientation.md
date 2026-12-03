# Orientation — the degree cost of noncanonical repair

December 3, 2026 JST. Fresh user approval authorizes this one nightly session.
Base commit: `2d1f0a1414c6d2d50529c7b5be9a360f17ac4fd1`.

## Bounded question

Issue #40 asks whether a low-degree approximate satisfying source assignment
can yield one globally shared low-degree proof with few actual clause failures.
Expedition 051 shows that B-only repair of a wrong fixed A cannot reach the
established gap budget. Tonight therefore allows A to change.

The main target is a structured fixed-XOR 3-CSP family with an exact
approximation-distance profile and a lower bound on the degree required by
ANY polynomial-loss robust lift. Three disjoint degree-r monomials and the
width-three graph relation y=a(1+bc) are the candidate mechanism. Quantify over
all satisfying witnesses and all allowed raw/gate/pin tuples; retain source
padding and distinguish template scope from outputs of a specific machine
reduction. A useful result would price the leading degree constant, even if
the unrestricted O(d+log k) converse remains open.

Two adjacent branches test exact-repair shortcuts: translation averaging for
Horn/dual-Horn source relations, and derivative-chain affine relations that
may force high degree despite a very accurate low-degree approximation.

## Verification and limits

Use symbolic proofs, targeted exact finite controls, a same-model adversarial
pass, primary-source comparison, and immutable GitHub readback. Finite inputs
and shared-model agreement are not general proofs or independent acceptance.
No new Lean, external review, novelty, or complexity-class result is assumed.
The existing RS/actual-failure bridge is a named dependency, not a new run.
