# Scope and proof barriers

The target is an optimum for a reciprocal approximation problem on complete
norm-fiber covers and a support classification for certain binary linear
codes. The [proof](spectrum.md) restricts the shape of a primitive used in
[055](../055-quotient-recursion/conclusion.md). The passage to a lower
bound for every shared verifier proof is still missing. No result here
forces a verifier to implement a given reciprocal or to have errors that
fit inside a small complete cover.

## Relativization

The argument quantifies over finite maps, their supports and field
coefficients. These identities persist if one also gives a machine an
oracle. There is no class inclusion or separation in the proof, and
no identified step contradicting the relativization barrier. A proposed
class-level inference would still need to address the two opposing
oracle outcomes in the [barrier map](../../map/BARRIERS.md).

## Natural Proofs

Membership in RM(d,b) and support size are checkable in time polynomial
in the length of an explicit binary truth table. Even in the quadratic
case the fraction of tables of degree at most two is only
2^(1+b+binom(b,2)−2^b). This is smaller than every inverse polynomial
in table length as b grows. The argument gives no property proved both
large and useful against unrestricted small circuits. Thus no
circumvention of the conditional Natural Proofs barrier follows.

## Algebrization

The field representations, spectral projection, and alternating
multilinear forms are algebraic. The argument supplies no assertion
about machines with asymmetric extension-oracle access and identifies
no step escaping algebrization. Changing affine coordinates is justified
only in the support proof. The spectral argument returns to the
original field and proves a uniform bound on all trace labels.

## Other boundaries

* The optimum concerns degree under one fixed split and precision.
  Using the norm transitively can change the best split. The example
  showing sharpness of the uniform range already appears in 060.
* Rank refers to the component code after averaging. Densities refer
  to all nonzero inputs. A pin is included only when converting a
  failure count to residual support.
* No verifier counting cost, asymptotic compiler improvement, machine
  image theorem, or P versus NP conclusion is inferred. The finite
  checks, source comparison and internal attacks are recorded separately.
