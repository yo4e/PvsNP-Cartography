# Barrier and scope audit

December 2, 2026 JST. Target: quantitative relations between Boolean
degree, structured-source error and the actual failure count of the
fixed 050 compiler. Status: written scoped deductions, novelty-unknown.

## Relativization

No complexity-class separation is asserted. The additive-code lemma is a
finite algebraic statement; the compiler consequences additionally use
the specified source reduction and its established soundness. No step is
shown to supply a separation valid relative to arbitrary common oracles.
Nothing here defeats the Baker--Gill--Solovay barrier. A future hierarchy
consequence must name its actual reduction and machine assumptions.

## Natural Proofs

The property under discussion can be tested from explicitly given truth
tables, at potentially exponential cost in the seed dimension. This does
not supply a large constructive property useful against unrestricted
polynomial-size circuits. Neither largeness nor unrestricted usefulness
is established. There is no claim to bypass the conditional
Razborov--Rudich obstruction, and no cryptographic assumption is removed.

## Algebrization

Finite differences, characteristic-two polynomials and root bounds are
algebraic tools. Merely using them is not a non-algebrizing step. No
Boolean/algebraic-oracle simulation establishing an escape is provided.
The Aaronson--Wigderson barrier remains unaddressed for any proposed
P-versus-NP separation; these local statements make no such proposal.

## Quantifiers and cost boundaries

- The all-proof lower bound requires `D<r_*`, the minimum over **all**
  satisfying source assignments. A difficult individual codeword is
  insufficient.
- The fixed-root result covers every continuation of that A root, but
  does not cover a minimization that also changes A. It cannot be
  substituted for the all-proof theorem.
- Source approximation is measured on the entire specified H0,
  including padding. RS proximity is full-field symbol distance.
- `V/N` is a sum of actual clause failure probabilities. Uniform
  clause sampling gives `V/(MN)` for the actual M. Source clause counts
  and their one-clause NO gap cannot inherit the full verifier's gap.
- The `3d-2` improvement uses Boolean idempotence. It does not apply to
  the canonical field-valued A polynomial off the source domain or to
  three unrelated proof rows.
- The direct exact source interface is already in BV14. A dense
  degree-d ANF has a separately charged coefficient list; it is not
  automatically a polynomial-size circuit description in BV14's
  circuit-class formulation.

## Evidence boundary

The proof texts, exact small-field/cube controls and internal attacks are
separate evidence. The finite controls do not enumerate arbitrary-depth
shared proofs. No external mathematical review, second kernel, new Lean
build, new CI result, optimality, novelty or P-versus-NP result is claimed.
The established barrier sources remain in [the map](../../map/BARRIERS.md).
