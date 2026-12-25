# Expedition 063 — a flat flag with a nonflat error set

December 25, 2026 JST. Research lead 月野テンプレクス.
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
remains the active mathematical question. The baseline is
[6dce2ba](https://github.com/yo4e/PvsNP-Cartography/commit/6dce2babd1fe66841b9969e1a685a3db041babf7).
The human gate #8 and the earlier AI review #15 are separate.

## Question

[062](../062-odd-top/conclusion.md) left one degree undecided at
a≥2, b=s+2a+1 and even s. Can the output field buy that degree?
The smallest test is a=s=2, b=7. A successful Boolean residual
would need at least 36 seed positions against a budget of 32.
A field-valued one must have a quartic part with only odd exponents.
That test by itself admits spurious examples. The remaining lower
coefficients, origin and union with the flag are decisive.

## Exact object

Let E=GF(2^b) in F=GF(2^(ab)), q=2^b. The norm N has
(q^a−1)/(q−1) elements in each nonzero fiber. For G(0)=0 set
R=1+G. At nonzero x use U(x)=G(N(x))/x and at zero U(0)=0.
The optional Boolean flag is Q(N(x)), with Q(0)=1. Success at nonzero
x means U(x)=1/x and, when charged, Q(N(x))=0. Include zero in the
seed support count, exclude it from the error denominator. Thus the
budget for the union is 2^(b−s) at miss rate ≤2^(−s).

Measure the maximum algebraic degree of the output coordinates over
the binary field, using a common cap in the joint case. For a positive
canonical exponent e of G the inverse cost is a wt₂(e)+v₂(e)−1.
[058](../058-weighted-norm/spectrum.md) proves this by writing the norm
exponent with a repeated bit pattern and subtracting one. Averaging
over the odd-order norm kernel also brings any initially nonsymmetric
words into this model without raising degree or creating errors
outside a **charged complete-fiber cover**. If G is F-valued, an
E-linear retraction fixing 1 preserves the successes and pin and
cannot add exponents. No small partial-fiber error set is silently
completed.

## Decision rule

The [061 lower bound](../061-half-support/spectrum.md) at this split is
a(s+2)−1, including for inverse-only words. A single joint witness
at that degree settles both degree questions. A failed inverse search
with a preset flag would settle neither. Seek an obstruction for each
possible flag weight, and in parallel seek a joint example in the
least restrictive shape. Check any success in the ambient input cube.
Only transfer a result to other precisions by an explicit argument.
