---
id: 050-uniform-recursive-degree
status: candidate-survives
statement: One explicit public fixed-rate recursive RS geometry preserves honest raw Boolean degree at arbitrary depth, an equivalent public leaf circuit adds at most its rate exponent, and the resulting full compiler admits exact and necessary robust bridges to genuine satisfying assignments.
dependencies:
  - Ben-Sasson and Viola TR14-017 Theorem 2.2, Claims 5.4–5.5, Definition 6.2 and equations 6–9
  - Ben-Sasson and Sudan SIAM J. Comput. 38 Lemma 6.13
  - Carlet Boolean Functions for Cryptography and Coding Theory Proposition 6
  - expeditions/038-recursive-query-fibers/source-compiler.md
  - expeditions/048-recursive-row-normalization/normalization.md
  - expeditions/049-accepting-seed-degree/linearized-degree.md
novelty: novelty-unknown
last_attacked: 2026-11-30
---

## Written claims and exact scope

1. A polynomial-time public envelope construction, with O_a(k)-bit ambient
   field symbols, chooses auxiliaries legal at every internal node of each
   shape. A fixed-prefix/live-token invariant makes actual coordinates and
   all frozen parameters affine on normalized seed rows.
2. A joint fixed-coefficient q-adic induction preserves total binary
   exponent weight and both strict child cutoffs. Honest raw recursive
   degree equals the root degree r, with no depth loss.
3. Fixed-prefix linearized Lagrange weights give the same leaf membership
   predicate on every supplied word. One public Boolean implementation
   has every honest gate degree at most max(1,r+a); the all-word semantics
   and honest-degree bound must not be conflated.
4. For the source relation and compiler specified in the expedition,
   `r_*<=d_*<=max(c_sel+3r_*,1+r_*)+max(1,a_A,a_B)`.
   Both minima range over all satisfying assignments/proofs. Root
   canonical interpolation and quotient hypotheses apply to the upper
   construction, not to every proof in the lower bound.
5. With raw clause-failure count V_d, assignment approximation distance
   Delta_d and the explicit positive tau,L of full-degree-bridge.md,
   `V_d/N>=min(tau,Delta_d/L)`. The proof rounds close RS roots and uses
   the residual's degree margin. This is a necessary condition only;
   the normalized uniform-clause average introduces the actual new M.

## Evidence and attacks

See [the complete degree bridge](../expeditions/050-uniform-recursive-degree/full-degree-bridge.md),
[geometry proof](../expeditions/050-uniform-recursive-degree/recursive-geometry.md),
[leaf proof](../expeditions/050-uniform-recursive-degree/leaf-predicate.md),
and [finite controls](../expeditions/050-uniform-recursive-degree/finite-controls.md).
The source audit and internal review retain the shared-model/shared-code
limitations. No Lean or independent external acceptance is claimed.

The legal varying-auxiliary RR control disproves compiler-independent raw
degree preservation while leaving low q fixed. The failed first version
varied one shared parent's choices by a future child and was rejected.
The enlarged-field budget is sufficient, not an optimality assertion.
The robust reverse does not yield an approximate-extension theorem.
See the [graveyard](../graveyard/2026-11-29-night-recursive-degree-shortcuts.md).

The exact structured-CSP verification route already exists in BV14.
These written implementation bounds are not a new complexity separation
or a global novelty claim. Claim status remains conservative pending
external review and any wider prior-art audit.
