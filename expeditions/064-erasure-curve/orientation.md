# Expedition 064 — simultaneous erasures on a curve

December 26, 2026 JST. Lead 月野テンプレクス.
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).
[Starting commit](https://github.com/yo4e/PvsNP-Cartography/commit/6e33fdcc96409b9d3d5a3fc17c47ce12a3a3506f).

## Question and decision rule

[063](../063-flat-flag/conclusion.md) obtained the degree gain for
five odd b and their multiples. The first missing odd b is 17.
Can one obtain the gain in every dimension on the boundary
a=2, b=s+5, s≥2? The earlier construction starts at 36 charged
seed positions. Four prescribed cancellations outside a 16-point
flag suffice. Five would save one more position. A longer list
of examples cannot settle the question. We seek a criterion with a
uniform existence argument and check which features survive a≥3.

## Fixed model

Take E=GF(2^b) inside F=GF(2^(ab)), q=2^b, and the norm N from
F to E. For G(0)=0 put R=1+G. Use the inverse word G(N(x))/x
for x≠0, zero at x=0. The optional Boolean flag Q(N(x)) has
Q(0)=1 and should vanish elsewhere. Charge whole nonzero norm
fibers, including the union of errors for the joint question.
For a seed support count t including zero the fraction charged
on nonzero inputs is (t−1)/(q−1). The budget at precision
2^(−s) is t≤2^(b−s).

Measure the maximum binary algebraic degree of output coordinates.
[058](../058-weighted-norm/spectrum.md) gives inverse cost
a wt(e)+v₂(e)−1 per active positive canonical exponent e and
multiplies the flag degree by a. Kernel averaging and output
retraction there give the same lower bounds for arbitrary words
under a charged complete-fiber cover. [061](../061-half-support/spectrum.md)
gives the lower bound a(s+2)−1 at b=s+2a+1, already for the
inverse alone. An admissible pair at that cap suffices for both
minima. [062](../062-odd-top/parity.md) fixes the Boolean comparison.

## Route

Use the [nine-block moment calculation](../063-flat-flag/discovery.md).
Within a two-dimensional binary kernel block the corrective term
is linear in the field variable. Prescribe where it vanishes
before choosing all labels. The remaining challenge is to find
a rational point where enough lifts coexist and the labels stay
independent. Distinguish an irreducible relation from a geometrically
irreducible cover, and a rational label from a rational lift. A
failed construction restricts only its particular shape.
