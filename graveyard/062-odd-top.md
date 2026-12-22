# Expedition 062 — three failed shortcuts

See the [parity result](../expeditions/062-odd-top/parity.md) and
[controls](../expeditions/062-odd-top/finite.md).

## Move any small Boolean support to the origin

**Claim and attraction.** Affine translation preserves ordinary Boolean
degree and weight, so a small unpinned residual might always be pinned.

**Failure.** At a=s=2 the word Tr(Y^19+Y^21+Y^9+Y) has weight 28
and misses the origin. At every nonzero shift t the coefficient of
Y^96 becomes nonzero, from Y^100 with multiplier t^4. That monomial
costs eight at cap seven. The complete pinned minimum is 36.
The [translation proof](../expeditions/062-odd-top/finite-scalar.md)
works for every small scalar candidate at this boundary.

**Salvage.** Scaling by a nonzero field element preserves all costs.
Use it for the census. Use affine equivalence for containment and
periods only.

## Odd exponents at top weight suffice

**Claim and attraction.** At degree s+2, odd exponents carry when
multiplied by Y. The two degree tests R and YR are easy to impose.

**Failure.** For K=1+k and H=K((1+x)(1+y)+zw) in five independent
bits on GF(128), (1+Y)H has the right pin and a compatible cubic
flag. In the basis of the finite test it has support 24 and inverse
cost nine. Lower-weight exponents can violate the cap. The
[general example](../expeditions/062-odd-top/geometry.md) gives a
family with the same defect.

**Salvage.** The tests give the decomposition A+YB with lower-degree
summands. The entire remaining cost test falls on A.

## Separate the supports for free

**Claim and attraction.** If A+YB vanishes off S, making both
summands vanish there would reduce every gain to 061.

**Failure.** Remove a nonzero u from a binary (m−1)-space P. The
word (1+Y/u)1_P meets the two degree tests and is supported on the
punctured space. Every lower-degree word supported there is zero,
by factoring the s+1 affine constraints of P. This example violates
the full cap. It only refutes separation from the degree tests.

**Salvage.** A nonzero additive period of the charged set does permit
separation by a difference. A separate quadratic-flag argument works
under additional rank and dimension hypotheses. Neither covers every
aperiodic set.
