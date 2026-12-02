---
id: 051-degree-rigidity
status: candidate-survives
statement: Translation-stable code distance sharpens the fixed compiler's low-failure rounding to exact source degree; structured-source translates impose an exactness threshold; every continuation of a fixed nonsatisfying admissible A root retains a positive actual-failure floor.
dependencies:
  - Ben-Sasson and Viola TR14-017 Theorem 2.2 and source ACSP identities
  - Carlet Boolean Functions for Cryptography and Coding Theory, Boolean differences and Reed-Muller minimum distance
  - expeditions/038-recursive-query-fibers/source-compiler.md
  - expeditions/049-accepting-seed-degree/linearized-degree.md
  - expeditions/050-uniform-recursive-degree/full-degree-bridge.md
novelty: novelty-unknown
last_attacked: 2026-12-02
---

## Written claims

1. If a binary translation-stable linear code has minimum nonzero symbol
   support s, each codeword of Boolean degree greater than D differs
   from every degree-D word at at least `ceil(s/2^(D+1))` inputs. The
   alphabet may be any finite binary vector space. Translation closure,
   symbol distance and the strict degree-forcing threshold are essential.
2. For the fixed 050 compiler and `D<r_*`,
   `V_D/N >= max(2^(-min(3D,k)), min(tau,eta_D/kappa_A))`, where
   `eta_D=ceil((N-K_A+1)/2^(D+1))/N`. Both minima range over all
   satisfying source assignments and all shared proof tuples.
3. On the exact structured source H0 with J clause types, a nonsatisfying
   degree-d p has distance at least `2^(-min(t(d),ell1))/(3J)` from every
   satisfying assignment, with `t(0)=0`, `t(d)=3d-2` otherwise. Below
   this threshold p is already exact, and the existing Phi(d) compiler
   bound constructs a perfectly satisfying proof.
4. With any admissible nonsatisfying A root fixed, every full shared
   continuation has `V/N>3/[4(1+kappa_B)]` under the source single-B-read
   outer residual and strict ordinary-degree margin. The low-degree
   reciprocal word is still far from the B RS code.

## Scope and evidence

See the [conclusion and proof links](../expeditions/051-degree-rigidity/conclusion.md),
[exact finite controls](../expeditions/051-degree-rigidity/finite-controls.md)
and [internal attack](../attacks/051-degree-rigidity.md). These are
written scoped deductions with finite implementation controls, not
proofs inferred from experimental agreement. No Lean or independent
external acceptance is claimed. The sharp source residual degree/support
example does not establish optimality of the source-distance constant
or of the RS rigidity bound.

The general robust converse in Issue #40 is neither proved nor refuted.
In particular, the fixed-root result cannot be promoted to an all-A
statement, and the all-proof result requires a minimum over **all**
genuine witnesses. The degree-dependent thresholds do not contradict
all possible constant factors in `D=O(d+log k)`.
