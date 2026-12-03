# Barrier audit — a degree cost inside one verifier interface

December 3, 2026 JST. Target: necessary degree cost for a polynomial-loss
source-approximation lift through the specified 050 compiler. This is not a
claim about unrestricted Boolean circuit size.

## Relativization

The local ingredients are Boolean graph identities, translations, ANF parity,
code distance and the inherited verifier rounding. They do not establish a
P-versus-NP class relation and provide no identified non-relativizing step.
If a future hierarchy argument is attached, its machine reduction, oracle
access and simulation must be audited separately. No BGS barrier escape is
claimed; the present scoped statement does not itself collide with BGS.

## Natural Proofs

The examples have explicit coordinate, AND-chain and four-clause graph
descriptions. Large algebraic degree in these examples is compatible with
small circuits. No truth-table property is shown both large and useful
against general polynomial-size circuits. The necessary degree factor for
this one approximation interface therefore supplies neither the usefulness
nor largeness needed for a Natural-Proofs lower-bound route. Future circuit
claims would require their own property and cryptographic-assumption audit.

## Algebrization

The RS rounding and degree-rigidity inputs use finite-field algebra.
Nothing here identifies a step failing Aaronson--Wigderson's asymmetric
oracle-extension test. Algebraic notation is not evidence of an escape.
No complete class-separation argument is proposed.

## Additional boundaries that matter now

- The family satisfies the syntactic fixed-XOR source interface, but an
  image theorem for the specific BV14 machine reduction is absent.
- All proofs use the precise 050 compiler and actual failure sum V/N.
  Arbitrary compiler substitutions and nonuniform clause weights are outside
  this derivation.
- D>=3d-O(log k) is a necessary lower cost, not an achieved or optimal upper
  construction. General O(d+log k) robustness remains open.
- Source exactness, source Hamming distance and recursive verifier failure
  are different quantities. The affine chain separates exact repair from
  genuinely positive-error proof construction.
- The Horn orbit argument requires meet/join closure. Majority closure alone
  does not justify an invariant orbit solution.
- Written proofs and finite controls are not a new proof-kernel execution,
  external review or a novelty assessment.

Disposition: scoped interface deduction survives internal attack; the three
major P-versus-NP proof barriers remain unescaped and not resolved here.
