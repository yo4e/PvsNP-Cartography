---
id: 052-noncanonical-repair
status: candidate-survives
statement: "An explicit structured-source family forces D >= 3d - O(log k) for any polynomial-loss approximate-source lift through the fixed 050 compiler; affine-chain and Horn subcases separate exact and approximate repair."
dependencies:
  - expeditions/050-uniform-recursive-degree/full-degree-bridge.md
  - expeditions/051-degree-rigidity/degree-rigidity.md
  - expeditions/051-degree-rigidity/fixed-root-obstruction.md
  - "BV14 Theorem 2.2 source syntax and Section 5 reduction"
novelty: novelty-unknown
last_attacked: 2026-12-03
---

## Precise primary claim

Use the explicit fixed-XOR source family in
[obstruction.md](../expeditions/052-noncanonical-repair/obstruction.md).
For r+b<=d<3r, every candidate and every satisfying witness participate in

    Delta_d=2^(-3r)/J,       r_*>=3r.

Under the specified 050 compiler, C(k)>0 and C(k)Delta_d<tau, any globally
shared degree-D proof meeting V/N<=C(k)Delta_d must obey the displayed
logarithmic-loss degree lower bound. With polynomial C and the fixed-rate
counting-scale family this is D>=3d-O(log k). The minimum covers every A,
B, auxiliary, gate and pin row.

This constrains a converse uniform over the explicit structured-template
interface. Realization in the image of one fixed machine reduction is not
established. A factor-three upper construction and the general O(d+log k)
robust converse remain unresolved.

## Adjacent claims

The affine derivative chain has superpolynomially accurate low-degree
approximations but no degree-O(d+log k) exact repair. Any sufficiently
low-failure tuple below its exact degree must use an A root outside RS_A.

For a nonempty source SAT set closed under meet or join, an orbit operation
gives a type-only exact solution of degree at most log2 J. The fixed exact
bridge supplies an O(log k)-degree perfect full proof. Horn/dual-Horn and
type-renamed cases qualify, without an approximation premise.

## Evidence and boundaries

Written proofs, four exact finite suites and same-model adversarial review
are in Expedition 052 and [the attack](../attacks/052-noncanonical-repair.md).
The tiny free-padding counterexample is retained. Numerical agreement is
not substituted for all-witness or all-proof quantification. No new Lean,
external review, optimality, novelty or complexity-class conclusion.
